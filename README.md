# FloodWatch — Flood Risk Predictor

A 2nd-year B.Tech AI/ML project by Vikranth Reddy (Woxsen University).

Logistic regression (C=1.0) on standardized features — rainfall last 24h (0-300 mm), river level (0-10 m), soil saturation (0-100%), drainage capacity (0-10), elevation (0-100 m), rainfall last 7 days (0-500 mm), embankment present (0/1) — trained on 1,000 synthetic records (500 Low Risk, 500 Flood Risk).

- 5-fold CV accuracy: 93.5% (AUC 0.979; coin-flip baseline: 50%)
- Live demo: https://floodwatch-jade.vercel.app (runs fully in the browser — no backend)
- `train.py` trains the model and writes `model.json`; `index.html` applies the same weights in JavaScript.

**Educational demo only.** Training data is synthetic. This is not an official flood warning — always follow local authorities and weather alerts.
