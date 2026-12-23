<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>BUTT DA — All‑in‑One Calculator</title>
<style>
 body { font-family: Arial, sans-serif; background:#f6f6f9; margin:0; }
 header { background:#111; color:#fff; padding:18px; text-align:center; font-size:26px; font-weight:bold; }
 nav { background:#222; padding:12px; display:flex; gap:18px; justify-content:center; }
 nav a { color:#fff; text-decoration:none; font-size:15px; }
 .container { max-width:900px; margin:25px auto; background:#fff; padding:25px; border-radius:10px; box-shadow:0 0 10px rgba(0,0,0,0.1); }
 h2 { margin-top:0; }
 input, select { width:100%; padding:10px; margin:8px 0; font-size:15px; }
 button { padding:12px 18px; background:#111; color:white; border:none; cursor:pointer; border-radius:6px; margin-top:10px; }
 button:hover { opacity:.85; }
 .row { display:flex; gap:20px; }
 .row div { flex:1; }
 textarea { width:100%; height:140px; padding:10px; font-size:14px; }
 .section { margin-top:40px; }
 .dash-box { background:#fafafa; padding:15px; border-radius:8px; }
</style>
</head>
<body>
<header>BUTT DA — All‑in‑One Calculator</header>
[![MCPize](https://mcpize.com/badge/@alyanhashmi302/crypto-research-tool)](https://mcpize.com/mcp/crypto-research-tool)

<nav>
 <a href="#basic">Basic</a>
 <a href="#scientific">Scientific</a>
 <a href="#converter">Unit Converter</a>
 <a href="#programmer">Programmer</a>
 <a href="#dashboard">Dashboard</a>
 <a href="#links">Links</a>
</nav>

<div class="container">

<section id="connect" class="section">
<h2>Connect via MCPize</h2>
<p>Connect this MCP server to Claude Code using the MCPize CLI.</p>
<pre><code>npx mcpize install crypto-research-tool --client claude-code</code></pre>
<p>Or connect at: <strong>https://mcpize.com/mcp/crypto-research-tool</strong></p>
</section>

<!-- BASIC CALC -->
<section id="basic" class="section">
<h2>Basic Calculator</h2>
<input type="text" id="basicInput" placeholder="Enter expression e.g. 5+5*2" />
<button onclick="calcBasic()">Calculate</button>
<p><b>Result:</b> <span id="basicResult">—</span></p>
</section>

<!-- SCIENTIFIC -->
<section id="scientific" class="section">
<h2>Scientific Calculator</h2>
<input type="number" id="sciNum" placeholder="Enter number" />
<select id="sciOp">
 <option value="sin">sin</option>
 <option value="cos">cos</option>
 <option value="tan">tan</option>
 <option value="sqrt">√ square root</option>
 <option value="log">log10</option>
</select>
<button onclick="calcSci()">Calculate</button>
<p><b>Result:</b> <span id="sciResult">—</span></p>
</section>

<!-- UNIT CONVERTER -->
<section id="converter" class="section">
<h2>Unit Converter</h2>
<div class="row">
 <div>
   <h4>Length (Meters ↔ Kilometers)</h4>
   <input type="number" id="lenVal" placeholder="Value" />
   <select id="lenType">
     <option value="m2km">Meters → KM</option>
     <option value="km2m">KM → Meters</option>
   </select>
   <button onclick="convertLength()">Convert</button>
   <p><b>Result:</b> <span id="lenResult">—</span></p>
 </div>
 <div>
   <h4>Temperature (C ↔ F)</h4>
   <input type="number" id="tempVal" placeholder="Value" />
   <select id="tempType">
     <option value="c2f">C → F</option>
     <option value="f2c">F → C</option>
   </select>
   <button onclick="convertTemp()">Convert</button>
   <p><b>Result:</b> <span id="tempResult">—</span></p>
 </div>
</div>
</section>

<!-- PROGRAMMER CALC -->
<section id="programmer" class="section">
<h2>Programmer (Binary / Hex)</h2>
<input type="text" id="progInput" placeholder="Enter decimal" />
<button onclick="progConvert()">Convert</button>
<p><b>Binary:</b> <span id="binRes">—</span></p>
<p><b>Hex:</b> <span id="hexRes">—</span></p>
</section>

<!-- DASHBOARD -->
<section id="dashboard" class="section">
<h2>Dashboard</h2>
<div class="dash-box">
<p>Total Calculations Done: <b id="dashCount">0</b></p>
<p>Last Result: <b id="dashLast">—</b></p>
</div>
</section>

<!-- LINKS -->
<section id="links" class="section">
<h2>Hyperlinks</h2>
<ul>
 <li><a href="#" onclick="alert('Help Online — Use any section to calculate.')">Help</a></li>
 <li><a href="#" onclick="alert('Docs Coming Soon!')">Docs</a></li>
 <li><a href="https://google.com" target="_blank">Visit Google</a></li>
</ul>
</section>

</div>

<script>
let count = 0;
function updateDashboard(result){ count++; document.getElementById('dashCount').textContent=count; document.getElementById('dashLast').textContent=result; }

function calcBasic(){ try{ let v=document.getElementById('basicInput').value; let r=eval(v); document.getElementById('basicResult').textContent=r; updateDashboard(r);}catch(e){alert("Invalid Expression");}}

function calcSci(){ let n=parseFloat(document.getElementById('sciNum').value); let op=document.getElementById('sciOp').value; let r;
 if(op==='sin') r=Math.sin(n); else if(op==='cos') r=Math.cos(n); else if(op==='tan') r=Math.tan(n); else if(op==='sqrt') r=Math.sqrt(n); else if(op==='log') r=Math.log10(n);
 document.getElementById('sciResult').textContent=r; updateDashboard(r); }

function convertLength(){ let v=parseFloat(document.getElementById('lenVal').value); let t=document.getElementById('lenType').value; let r;
 if(t==='m2km') r=v/1000; else r=v*1000;
 document.getElementById('lenResult').textContent=r; updateDashboard(r); }

function convertTemp(){ let v=parseFloat(document.getElementById('tempVal').value); let t=document.getElementById('tempType').value; let r;
 if(t==='c2f') r=(v*9/5)+32; else r=(v-32)*5/9;
 document.getElementById('tempResult').textContent=r; updateDashboard(r); }

function progConvert(){ let v=parseInt(document.getElementById('progInput').value); if(isNaN(v)) return alert('Enter valid number');
 document.getElementById('binRes').textContent=v.toString(2);
 document.getElementById('hexRes').textContent=v.toString(16).toUpperCase();
 updateDashboard(v);
}
</script>

</body>
</html>