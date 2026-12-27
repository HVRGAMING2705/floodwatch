import json, sys
DOMAIN = sys.argv[1] if len(sys.argv) > 1 else "floodwatch.vercel.app"
m = json.load(open("model.json")); met = m["metrics"]
acc = met["cv_accuracy"]; auc = met["cv_auc"]
W = json.dumps({"means": m["means"], "stds": m["stds"], "coef": m["coef"],
                "intercept": m["intercept"], "classes": m["classes"]})
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>FloodWatch — Flood Risk Predictor | AI/ML Project</title><meta name="description" content="FloodWatch predicts flood risk from rainfall, river level, soil saturation, drainage capacity, elevation, weekly rainfall and embankment presence. Logistic regression trained on 1,000 synthetic records, running live in your browser.">
<link rel="canonical" href="https://{DOMAIN}/"><meta property="og:title" content="FloodWatch — Flood Risk Predictor">
<meta property="og:description" content="Low risk or flood risk? Predict it with a real trained ML model in your browser.">
<meta property="og:type" content="website"><meta property="og:url" content="https://{DOMAIN}/">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="FloodWatch — Flood Risk Predictor">
<meta name="twitter:description" content="Logistic regression flood risk predictor. Try the live demo.">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebApplication","name":"FloodWatch","applicationCategory":"EducationalApplication","description":"Flood risk predictor using logistic regression.","url":"https://{DOMAIN}/"}}</script>
<style>body{{font-family:Arial,Helvetica,sans-serif;color:#000;background:#fff;max-width:720px;margin:0 auto;padding:24px;line-height:1.5}}label{{display:block;margin:12px 0 4px;font-weight:bold}}input,select{{width:100%;padding:10px;font-size:16px;border:1px solid #000;border-radius:4px;box-sizing:border-box}}button{{margin:16px 8px 0 0;padding:12px 24px;font-size:17px;background:#000;color:#fff;border:none;border-radius:4px;cursor:pointer}}#result{{margin-top:24px;padding:20px;border:2px solid #000;border-radius:8px;display:none}}#result b{{font-size:1.6em}}.note{{color:#333;font-size:.95em}}.warn{{border:2px solid #000;padding:12px;border-radius:8px;font-weight:bold}}code{{background:#f2f2f2;padding:2px 5px}}.grid{{display:grid;grid-template-columns:1fr 1fr;gap:0 20px}}.bar{{height:18px;background:#000;border-radius:4px;margin:4px 0 10px}}</style></head><body>
<h1>&#127754; FloodWatch — Flood Risk Predictor</h1>
<p class="note">A 2nd-year B.Tech AI/ML project by Vikranth Reddy. Logistic regression trained on 1,000 synthetic weather-and-terrain records predicts <b>Low Risk</b> or <b>Flood Risk</b> from rainfall, river level, soil saturation, drainage, elevation, weekly rainfall and embankment presence. 5-fold CV accuracy: <b>{acc*100:.1f}%</b> (AUC {auc:.3f}) vs a 50% coin-flip baseline.</p>
<p class="warn">Educational demo only — training data is synthetic. This is not an official flood warning. Always follow local authorities and weather alerts.</p>
<div class="grid"><label>Rainfall last 24h (0&ndash;300 mm)<input type="number" min="0" max="300" step="1" id="f0" value="20"></label><label>River level (0&ndash;10 m)<input type="number" min="0" max="10" step="0.1" id="f1" value="1.5"></label><label>Soil saturation (0&ndash;100%)<input type="number" min="0" max="100" step="1" id="f2" value="30"></label><label>Drainage capacity (0 poor &ndash; 10 excellent)<input type="number" min="0" max="10" step="0.1" id="f3" value="8"></label><label>Elevation (0&ndash;100 m)<input type="number" min="0" max="100" step="1" id="f4" value="60"></label><label>Rainfall last 7 days (0&ndash;500 mm)<input type="number" min="0" max="500" step="1" id="f5" value="60"></label><label>Embankment / levee present?<select id="f6"><option value="1">Yes</option><option value="0">No</option></select></label></div>
<button onclick="show()">Predict Flood Risk</button><button onclick="preset([20,1.5,30,8,60,60,1])">Try dry &amp; high</button><button onclick="preset([220,8.5,95,2,5,450,0])">Try storm &amp; low</button><button onclick="preset([90,4.5,60,5,25,200,1])">Try in-between</button>
<div id="result"></div>
<p class="note">How it works: inputs are standardised, the model computes one learned score, and a sigmoid turns it into a probability. Heavy rain, a high river, saturated soil and low elevation push towards Flood Risk; good drainage, high ground and an embankment push towards Low Risk. The same weights run here and in <code>train.py</code> — browser predictions match Python exactly.</p>
<p class="note">Source: <a href="https://github.com/HVRGAMING2705/floodwatch">github.com/HVRGAMING2705/floodwatch</a></p>
<script>const M={W};
function predict(v){{const z=v.map((x,i)=>(x-M.means[i])/M.stds[i]);const logits=M.coef.map((row,c)=>M.intercept[c]+row.reduce((s,w,i)=>s+w*z[i],0));const mx=Math.max(...logits);const e=logits.map(l=>Math.exp(l-mx));const t=e.reduce((a,b)=>a+b,0);return e.map(x=>x/t);}}
function vals(){{return [0,1,2,3,4,5,6].map(i=>parseFloat(document.getElementById('f'+i).value));}}
function preset(v){{v.forEach((x,i)=>document.getElementById('f'+i).value=x);show();}}
function show(){{const p=predict(vals());const best=p.indexOf(Math.max(...p));const r=document.getElementById('result');r.style.display='block';
const verdict=['Conditions look calm — light rain, low river, ground can still absorb water. Keep watching official alerts.','Danger pattern — heavy rain, high river and saturated low ground. Move to higher ground and follow official alerts.'][best];
let bars='';M.classes.forEach((c,i)=>{{bars+='<div>'+c+': '+(p[i]*100).toFixed(1)+'%</div><div class="bar" style="width:'+Math.max(1,p[i]*100)+'%"></div>';}});
r.innerHTML='<b>'+M.classes[best]+'</b> — '+(p[best]*100).toFixed(1)+'% confident<p>'+verdict+'</p>'+bars;}}
</script></body></html>"""
open("index.html", "w").write(html)
headers = [{"key": k, "value": v} for k, v in [
    ("Strict-Transport-Security", "max-age=63072000; includeSubDomains; preload"),
    ("X-Content-Type-Options", "nosniff"), ("X-Frame-Options", "SAMEORIGIN"),
    ("Referrer-Policy", "strict-origin-when-cross-origin"),
    ("Permissions-Policy", "camera=(), microphone=(), geolocation=()"),
    ("Cross-Origin-Opener-Policy", "same-origin"),
    ("Access-Control-Allow-Origin", f"https://{DOMAIN}"),
    ("Content-Security-Policy", "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; base-uri 'self'; frame-ancestors 'self'")]]
json.dump({"headers": [{"headers": headers, "source": "/(.*)"}]}, open("vercel.json", "w"), indent=1)
open("404.html", "w").write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>404 — FloodWatch</title><meta name="robots" content="noindex"><link rel="canonical" href="https://{DOMAIN}/404"></head><body style="font-family:Arial,sans-serif;color:#000;background:#fff;max-width:720px;margin:0 auto;padding:24px"><h1>404 — Page not found</h1><p><a href="https://{DOMAIN}/">Back to FloodWatch</a></p></body></html>')
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: https://{DOMAIN}/sitemap.xml\n")
open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://{DOMAIN}/</loc></url></urlset>\n')
open("README.md", "w").write(f"""# FloodWatch — Flood Risk Predictor

A 2nd-year B.Tech AI/ML project by Vikranth Reddy (Woxsen University).

Logistic regression (C=1.0) on standardized features — rainfall last 24h (0-300 mm), river level (0-10 m), soil saturation (0-100%), drainage capacity (0-10), elevation (0-100 m), rainfall last 7 days (0-500 mm), embankment present (0/1) — trained on 1,000 synthetic records (500 Low Risk, 500 Flood Risk).

- 5-fold CV accuracy: {acc*100:.1f}% (AUC {auc:.3f}; coin-flip baseline: 50%)
- Live demo: https://{DOMAIN} (runs fully in the browser — no backend)
- `train.py` trains the model and writes `model.json`; `index.html` applies the same weights in JavaScript.

**Educational demo only.** Training data is synthetic. This is not an official flood warning — always follow local authorities and weather alerts.
""")
print("site files written for", DOMAIN)
