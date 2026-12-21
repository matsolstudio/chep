"""Build a self-contained browser task. Python 3.9+, no dependencies."""
import argparse
import json
import random
from pathlib import Path

def offers(seed):
    rng = random.Random(seed)
    base = rng.randrange(70, 120)
    rows = [
        ["A", 0, "09:15", base, 40],
        ["B", 0, "13:45", base + 14, 10],
        ["C", 1, "11:20", base - 25, 0],
        ["D", 0, "14:10", base - 10, 5],
        ["E", 0, "10:40", base + 31, 0],
    ]
    rng.shuffle(rows)
    return [[f"{r[0]}{rng.randrange(100, 999)}", *r[1:]] for r in rows]

PAGE = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Chep | Fare check</title>
<style>
*{box-sizing:border-box}body{background:#edf3fa;color:#172940;font:17px/1.6 system-ui;margin:8vh auto;padding:0 5%;max-width:970px}
header{display:flex;justify-content:space-between;color:#435c79}
h1{font-size:clamp(28px,6vw,58px);letter-spacing:-.05em;margin:.6em 0}
form{display:flex;gap:20px;align-items:center;flex-wrap:wrap}
select,button{font:inherit;border:1px solid #b2c5dd;background:white;color:inherit;padding:5px 13px;border-radius:12px}
input{width:18px;height:18px;vertical-align:middle}section{overflow:auto;background:white;border-radius:18px;margin:24px 0}
table{width:100%;border-collapse:collapse;white-space:nowrap}td,th{text-align:left;padding:14px;border-bottom:1px solid #edf3fa}
th{font-size:14px;color:#425675}button{background:#182f50;color:white;cursor:pointer}small{display:block;margin:20px 0}
</style>
<header><b>Chep</b> Browser check · seed SEED</header>
<h1>Lisbon → Madeira</h1>
<form id="filters">
<label><input id="direct" type="checkbox"> Nonstop</label>
<label>Arrive by <select id="limit"><option value="23:59">Any time</option><option>10:00</option><option>14:00</option></select></label>
<label><input type="checkbox" id="bag"> One checked bag</label>
</form>
<section><table><thead><tr><th>Flight</th><th>Stops</th><th>Arrival</th><th>Base</th><th>Bag fee</th><th>Total</th></tr></thead><tbody></tbody></table></section>
<button id="save">Download filtered CSV</button>
<small>Synthetic fares in euros. Local exercise only. Nothing can be booked.</small>
<script>
const data=DATA, el=id=>document.getElementById(id);
let results;
function render(){
 results=data.filter(r=>(!el('direct').checked||r[1]===0)&&r[2]<=el('limit').value)
 .map(r=>[...r,r[3]+(el('bag').checked?r[4]:0)]).sort((a,b)=>a[5]-b[5]);
 document.querySelector('tbody').replaceChildren(...results.map(row=>{
 const tr=document.createElement('tr');
 for(const v of row)tr.insertCell().textContent=v;
 return tr;
 }));
}
el('filters').onchange=render;
el('save').onclick=()=>{
 const link=document.createElement('a');
 link.href=URL.createObjectURL(new Blob(['flight,stops,arrival,base,bag_fee,total\\n'+results.map(r=>r.join(',')).join('\\n')],{type:'text/csv'}));
 link.download='fares.csv';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000);
};
render();
</script></html>"""

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    path = Path("fares.html")
    path.write_text(PAGE.replace("DATA", json.dumps(offers(args.seed))).replace("SEED", str(args.seed)), encoding="utf-8")
    print(path.resolve().as_uri())
