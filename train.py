import json
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, StratifiedKFold
from sklearn.metrics import accuracy_score, roc_auc_score

rng = np.random.default_rng(42)
# Features: rainfall last 24h (mm), river level (m), soil saturation (%),
# drainage capacity (0-10, higher is better), elevation (m),
# rainfall last 7 days (mm), embankment present (0/1)
# Educational synthetic data only -- not an official flood warning system.
archetypes = {
    "Low Risk":   dict(rain=(55, 45), river=(3.0, 1.5), soil=(48, 20), drain=(5.8, 2.2),
                       elev=(38, 25), rain7=(140, 95), emb=0.60),
    "Flood Risk": dict(rain=(130, 65), river=(5.8, 1.8), soil=(72, 18), drain=(3.8, 2.0),
                       elev=(20, 16), rain7=(260, 115), emb=0.35),
}
classes = list(archetypes)
rows, labels = [], []
for ci, cls in enumerate(classes):
    a = archetypes[cls]
    n = 500
    X = np.column_stack([
        rng.normal(*a["rain"], n),
        rng.normal(*a["river"], n),
        rng.normal(*a["soil"], n),
        rng.normal(*a["drain"], n),
        rng.normal(*a["elev"], n),
        rng.normal(*a["rain7"], n),
        (rng.random(n) < a["emb"]).astype(float),
    ])
    rows.append(X); labels += [ci] * n
X = np.vstack(rows).astype(float)
y = np.array(labels)
lo = np.array([0, 0, 0, 0, 0, 0, 0]); hi = np.array([300, 10, 100, 10, 100, 500, 1])
X = np.clip(X, lo, hi)
names = ["rainfall_24h_mm", "river_level_m", "soil_saturation_pct", "drainage_capacity",
         "elevation_m", "rainfall_7d_mm", "embankment_present"]
mu, sd = X.mean(0), X.std(0)
Xs = (X - mu) / sd
model = LogisticRegression(C=1.0, max_iter=1000).fit(Xs, y)
kf = StratifiedKFold(5, shuffle=True, random_state=42)
pred_cv = cross_val_predict(LogisticRegression(C=1.0, max_iter=1000), Xs, y, cv=kf)
proba_cv = cross_val_predict(LogisticRegression(C=1.0, max_iter=1000), Xs, y, cv=kf,
                             method="predict_proba")[:, 1]
acc = float(accuracy_score(y, pred_cv))
auc = float(roc_auc_score(y, proba_cv))
print(f"CV accuracy={acc:.3f} AUC={auc:.3f} baseline=0.500 n={len(y)} classes={classes}")
coef2 = np.vstack([np.zeros(len(names)), model.coef_[0]])
intercept2 = np.array([0.0, model.intercept_[0]])
mj = {"features": names, "classes": classes, "means": mu.tolist(), "stds": sd.tolist(),
      "coef": coef2.tolist(), "intercept": intercept2.tolist(),
      "metrics": {"cv_accuracy": acc, "cv_auc": auc, "baseline_accuracy": 0.5, "n": int(len(y))}}
with open("model.json", "w") as f:
    json.dump(mj, f, indent=1)

def predict_raw(*v):
    v = np.array(v, dtype=float)
    z = (v - mu) / sd
    logits = coef2 @ z + intercept2
    e = np.exp(logits - logits.max())
    return (e / e.sum()).tolist()

samples = [[20, 1.5, 30, 8, 60, 60, 1], [220, 8.5, 95, 2, 5, 450, 0],
           [90, 4.5, 60, 5, 25, 200, 1], [60, 3, 50, 4, 15, 150, 0],
           [140, 6, 75, 6, 40, 280, 1]]
out = [{"inputs": s, "probs": predict_raw(*s)} for s in samples]
with open("parity_samples.json", "w") as f:
    json.dump(out, f, indent=1)
for s in out:
    print(s["inputs"], "->", [round(p, 4) for p in s["probs"]])
