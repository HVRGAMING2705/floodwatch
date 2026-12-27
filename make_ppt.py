import json, sys
from pptx import Presentation
from pptx.util import Inches, Pt
DOMAIN = sys.argv[1] if len(sys.argv) > 1 else "floodwatch.vercel.app"
met = json.load(open("model.json"))["metrics"]
acc = met["cv_accuracy"]; auc = met["cv_auc"]
prs = Presentation(); prs.slide_width = Inches(13.33); prs.slide_height = Inches(7.5)
def add(title, lines):
    s = prs.slides.add_slide(prs.slide_layouts[1])
    s.shapes.title.text = title
    tf = s.placeholders[1].text_frame; tf.word_wrap = True
    for j, ln in enumerate(lines):
        p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
        p.text = ln; p.font.size = Pt(20); p.space_after = Pt(10)
add("FloodWatch — Flood Risk Predictor", ["An AI/ML project by Vikranth Reddy", "B.Tech CSE (AI & ML), 2nd Year — Woxsen University", "A model that predicts Low Risk or Flood Risk — from rainfall, river level, soil saturation, drainage, elevation, weekly rainfall and embankment presence"])
add("The Problem", ["Floods give little warning, yet the signals are measurable: rain, river height, saturated soil, low ground", "One signal alone misleads — a high river is safer behind an embankment on high ground", "Can a small, explainable model weigh all the signals together?", "Educational demo only: synthetic data, not an official flood warning"])
add("The Solution — FloodWatch", ["Enter 7 inputs: 24h rainfall, river level, soil saturation, drainage capacity, elevation, 7-day rainfall, embankment", "The model returns Low Risk / Flood Risk with a confidence for each class", "Dry, high and well-drained -> Low Risk; storm, swollen river, saturated low ground -> Flood Risk", "Runs fully in the browser — no backend, no waiting"])
add("Tech Stack", ["Python + scikit-learn: synthetic data generation and model training", "Logistic regression (C = 1.0) on 7 standardised features", "HTML, CSS and vanilla JavaScript for the interactive demo", "GitHub for source control, Vercel for free hosting"])
add("Architecture", ["Dataset: 1,000 synthetic records, 500 per class, built from common flood-risk signals", "Inputs -> standardisation -> one learned score -> sigmoid probability", "model.json ships with the site; JavaScript applies the same formula", "Training script: train.py; site generator: gen_site.py"])
add("Live Demo", ["Try it: set the conditions, then press Predict Flood Risk", "Dry and high — 20 mm rain, river 1.5 m, elevation 60 m -> Low Risk", "Storm and low — 220 mm rain, river 8.5 m, elevation 5 m, no embankment -> Flood Risk", "In-between — 90 mm rain, river 4.5 m, embankment present -> model weighs every signal", f"Demo: https://{DOMAIN}"])
add("Results", [f"5-fold cross-validation accuracy: {acc*100:.1f}% (AUC {auc:.3f})", "vs a 50% coin-flip baseline — about 1.9x better", "Rainfall, river level and soil saturation carry the biggest weights", "Browser demo matches Python probabilities exactly on all test samples"])
add("Future Scope", ["Train on real IMD rainfall and river-gauge data for a chosen district", "Live weather API input instead of manual entry", "Map view: risk by locality, updated hourly", "Alert thresholds tuned per area with local authorities"])
add("Thank You", ["FloodWatch — Flood Risk Predictor", "Vikranth Reddy, B.Tech CSE (AI & ML), Woxsen University", "Source: github.com/HVRGAMING2705/floodwatch", "Questions welcome!"])
prs.save("/home/hatch/workspace/goals/daily-ai-ml-project-factory/files/AIML_FloodWatch_2026-12-27.pptx")
print("slides:", len(prs.slides._sldIdLst))
