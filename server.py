#!/usr/bin/env python3
"""Crypto Research MCP Tool - Intermarket AI Tools
MCP server (stdio, JSON-RPC) with 3 paid tools for AI agents:
  coin_price    - live price, 24h high/low/volume for a coin
  fear_greed    - Crypto Fear & Greed Index
  market_summary- BTC + ETH + Fear/Greed in one call
Monetization: list on MCPize with x402 per-call USDC pricing ($0.05/call)
so payout goes straight to a crypto wallet (no Stripe needed).
"""
import json, sys, urllib.request, urllib.parse

PAIRS = {"BTC": "XBTUSD", "ETH": "ETHUSD", "SOL": "SOLUSD", "XRP": "XRPUSD",
         "DOGE": "XDGUSD", "ADA": "ADAUSD", "LINK": "LINKUSD", "LTC": "LTCUSD"}

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "IntermarketAITools/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)

def coin_price(coin="BTC"):
    coin = coin.upper().replace("USDT", "").replace("USD", "")
    pair = PAIRS.get(coin)
    if not pair:
        return {"error": f"Unsupported coin {coin}", "supported": sorted(PAIRS)}
    data = fetch(f"https://api.kraken.com/0/public/Ticker?pair={pair}")["result"]
    t = next(iter(data.values()))
    price, open_p = float(t["c"][0]), float(t["o"])
    return {"coin": coin, "price_usd": price,
            "change_24h_pct": round((price - open_p) / open_p * 100, 2),
            "high_24h": float(t["h"][1]), "low_24h": float(t["l"][1]),
            "volume_24h": float(t["v"][1])}

def fear_greed():
    d = fetch("https://api.alternative.me/fng/?limit=1")["data"][0]
    return {"value": int(d["value"]), "classification": d["value_classification"]}

def market_summary():
    return {"btc": coin_price("BTC"), "eth": coin_price("ETH"),
            "fear_greed": fear_greed()}

def best_pair(query):
    data = fetch("https://api.dexscreener.com/latest/dex/search?q=" +
                 urllib.parse.quote(query))
    pairs = data.get("pairs") or []
    if not pairs:
        return None
    return max(pairs, key=lambda p: (p.get("liquidity") or {}).get("usd") or 0)

def summarize(p):
    liq = (p.get("liquidity") or {}).get("usd") or 0
    vol = (p.get("volume") or {}).get("h24") or 0
    tx = (p.get("txns") or {}).get("h24") or {}
    return {"token": p["baseToken"]["symbol"], "name": p["baseToken"]["name"],
            "chain": p.get("chainId"), "dex": p.get("dexId"),
            "price_usd": p.get("priceUsd"), "liquidity_usd": liq,
            "volume_24h_usd": vol, "buys_24h": tx.get("buys"),
            "sells_24h": tx.get("sells"),
            "change_24h_pct": (p.get("priceChange") or {}).get("h24"),
            "pair_url": p.get("url")}

def token_verdict(token=""):
    p = best_pair(token)
    if not p:
        return {"token": token, "verdict": "NOT_FOUND", "score": 0}
    s = summarize(p)
    score = 0
    score += 40 if s["liquidity_usd"] > 500000 else 30 if s["liquidity_usd"] > 100000 else 18 if s["liquidity_usd"] > 20000 else 5
    score += 30 if s["volume_24h_usd"] > 1000000 else 22 if s["volume_24h_usd"] > 100000 else 12 if s["volume_24h_usd"] > 10000 else 3
    buys, sells = s["buys_24h"] or 0, s["sells_24h"] or 0
    score += 30 if buys + sells > 1000 else 20 if buys + sells > 200 else 10 if buys + sells > 20 else 2
    verdict = "STRONG" if score >= 75 else "OK" if score >= 50 else "RISKY" if score >= 30 else "DANGER"
    return {**s, "safety_score": score, "verdict": verdict,
            "note": "Liquidity/volume/activity based score, not financial advice."}

def pair_info(token=""):
    p = best_pair(token)
    return summarize(p) if p else {"token": token, "error": "No pair found"}

def trending_tokens():
    data = fetch("https://api.dexscreener.com/token-boosts/top/v1")
    out = []
    for t in (data or [])[:10]:
        out.append({"chain": t.get("chainId"), "token_address": t.get("tokenAddress"),
                    "url": t.get("url")})
    return {"trending": out}

TOOLS = [
    {"name": "coin_price", "description": "Live crypto price with 24h change, high, low and volume. Supports BTC, ETH, SOL, XRP, DOGE, ADA, LINK, LTC.",
     "inputSchema": {"type": "object", "properties": {"coin": {"type": "string"}}, "required": ["coin"]}},
    {"name": "fear_greed", "description": "Current Crypto Fear and Greed Index value and classification.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "market_summary", "description": "BTC price, ETH price and Fear/Greed Index in one call.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "token_verdict", "description": "Token safety verdict and score out of 100 from liquidity, 24h volume and trade activity. Give a token symbol or contract address.",
     "inputSchema": {"type": "object", "properties": {"token": {"type": "string"}}, "required": ["token"]}},
    {"name": "pair_info", "description": "Best trading pair for a token: price, liquidity, 24h volume, buys/sells and price change.",
     "inputSchema": {"type": "object", "properties": {"token": {"type": "string"}}, "required": ["token"]}},
    {"name": "trending_tokens", "description": "Top boosted/trending tokens across chains right now.",
     "inputSchema": {"type": "object", "properties": {}}},
]
FUNCS = {"coin_price": lambda a: coin_price(a.get("coin", "BTC")),
         "fear_greed": lambda a: fear_greed(),
         "market_summary": lambda a: market_summary(),
         "token_verdict": lambda a: token_verdict(a.get("token", "")),
         "pair_info": lambda a: pair_info(a.get("token", "")),
         "trending_tokens": lambda a: trending_tokens()}

def handle(msg):
    method, mid = msg.get("method"), msg.get("id")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": mid, "result": {
            "protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
            "serverInfo": {"name": "crypto-research-tool", "version": "1.0.0"}}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        p = msg.get("params", {})
        try:
            out = FUNCS[p["name"]](p.get("arguments", {}))
            return {"jsonrpc": "2.0", "id": mid, "result": {
                "content": [{"type": "text", "text": json.dumps(out)}]}}
        except Exception as e:
            return {"jsonrpc": "2.0", "id": mid, "result": {
                "content": [{"type": "text", "text": f"Error: {e}"}], "isError": True}}
    if mid is not None:
        return {"jsonrpc": "2.0", "id": mid,
                "error": {"code": -32601, "message": f"Unknown method {method}"}}

if __name__ == "__main__":
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        resp = handle(json.loads(line))
        if resp:
            print(json.dumps(resp), flush=True)
