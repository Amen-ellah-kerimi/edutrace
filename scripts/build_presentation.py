#!/usr/bin/env python3
"""Build the eight-slide EduTrace course presentation from repository evidence."""
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "presentation" / "EduTrace_8_Slide_Presentation.pptx"
FIG = ROOT / "reports" / "figures"

NAVY = RGBColor(11, 18, 32)
PANEL = RGBColor(21, 34, 54)
PANEL2 = RGBColor(28, 45, 68)
WHITE = RGBColor(245, 247, 250)
MUTED = RGBColor(174, 188, 205)
TEAL = RGBColor(67, 211, 192)
GOLD = RGBColor(245, 184, 96)
RED = RGBColor(239, 122, 122)
FONT = "Aptos"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

def rect(slide, x, y, w, h, fill=PANEL, line=None, radius=True):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.fill.background() if line is None else None
    if line is not None:
        shape.line.color.rgb = line
        shape.line.width = Pt(1)
    return shape

def text(slide, x, y, w, h, value, size=18, color=WHITE, bold=False,
         align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, margin=0.08):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(margin)
    tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin)
    tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    for i, line in enumerate(value.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.alignment = align
        p.space_after = Pt(5)
        p.font.name = FONT
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = color
    return shape

def card(slide, x, y, w, h, title, body, accent=TEAL, body_size=15):
    rect(slide, x, y, w, h)
    rect(slide, x, y, 0.07, h, accent, radius=False)
    text(slide, x+0.2, y+0.12, w-0.35, 0.35, title, 16, accent, True)
    text(slide, x+0.2, y+0.55, w-0.38, h-0.62, body, body_size, WHITE)

def add_image(slide, path, x, y, w, h):
    path = Path(path)
    if not path.exists():
        text(slide, x, y, w, h, f"Missing figure: {path.name}", 12, RED)
        return
    with Image.open(path) as im:
        iw, ih = im.size
    scale = min(w / iw, h / ih)
    ww, hh = iw * scale, ih * scale
    slide.shapes.add_picture(str(path), Inches(x + (w-ww)/2), Inches(y + (h-hh)/2),
                             width=Inches(ww), height=Inches(hh))

def base_slide(number, section, title, subtitle=None):
    slide = prs.slides.add_slide(blank)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = NAVY
    text(slide, 0.55, 0.25, 10.7, 0.28, f"{number:02d}  /  {section.upper()}", 10, TEAL, True)
    text(slide, 0.55, 0.58, 12.2, 0.62, title, 27, WHITE, True)
    if subtitle:
        text(slide, 0.58, 1.18, 12.1, 0.35, subtitle, 12, MUTED)
    rect(slide, 0.55, 7.12, 12.2, 0.012, PANEL2, radius=False)
    text(slide, 0.58, 7.18, 8.8, 0.18, "EduTrace  •  Introduction to Artificial Intelligence  •  UCI Student Performance", 8, MUTED)
    text(slide, 12.05, 7.16, 0.65, 0.2, f"{number}/8", 8, MUTED, align=PP_ALIGN.RIGHT)
    return slide

# 1 — Problem and objective
s = prs.slides.add_slide(blank)
s.background.fill.solid(); s.background.fill.fore_color.rgb = NAVY
text(s, 0.75, 0.55, 5.0, 0.3, "INTRODUCTION TO ARTIFICIAL INTELLIGENCE  •  PROJECT 4", 11, TEAL, True)
text(s, 0.75, 1.2, 7.1, 1.0, "EduTrace", 42, WHITE, True)
text(s, 0.78, 2.15, 7.0, 0.7, "Student Academic Performance\nPrediction and Analysis", 23, MUTED, True)
rect(s, 8.35, 0.8, 4.15, 3.6, PANEL)
text(s, 8.7, 1.1, 3.5, 0.35, "THE TARGET", 12, TEAL, True)
text(s, 8.7, 1.7, 3.3, 0.75, "G3", 44, WHITE, True)
text(s, 8.7, 2.55, 3.3, 0.55, "Final Mathematics grade", 17, WHITE, True)
text(s, 8.7, 3.15, 3.3, 0.7, "Numeric regression\n0–20 grade points", 14, MUTED)
card(s, 0.75, 3.55, 6.9, 1.55, "RESEARCH QUESTION",
     "Can we estimate a student's final Mathematics grade from information available at a defined point in the school year?", GOLD, 17)
text(s, 0.8, 5.55, 11.8, 0.35, "WHY REGRESSION?", 12, TEAL, True)
text(s, 0.8, 5.95, 11.7, 0.65,
     "It preserves the numeric grade and the size of prediction errors. A pass/fail task would require an extra threshold and discard grade-level detail.",
     16, WHITE)
text(s, 0.8, 6.68, 11.5, 0.25, "Team: Amen Ellah Kerimi  •  Med Amine Trabelsi  •  Jaouher Hajri", 10, MUTED)

# 2 — Data
s = base_slide(2, "Data", "A small, documented school-performance dataset",
               "Source: UCI Student Performance (Mathematics) — Cortez & Silva (2008)")
card(s, 0.65, 1.75, 3.2, 1.1, "395 INSTANCES", "Student records", TEAL, 16)
card(s, 4.0, 1.75, 3.2, 1.1, "33 ATTRIBUTES", "32 candidate predictors + G3", GOLD, 15)
card(s, 7.35, 1.75, 2.35, 1.1, "0 MISSING", "Cells detected", TEAL, 15)
card(s, 9.85, 1.75, 2.75, 1.1, "0 DUPLICATES", "Exact duplicate rows", TEAL, 15)
rect(s, 0.65, 3.1, 5.25, 3.55, PANEL)
text(s, 0.9, 3.35, 4.7, 0.35, "WHAT IS IN THE DATA?", 13, TEAL, True)
text(s, 0.9, 3.85, 4.6, 1.65,
     "• School and demographic context\n• Family and school-support attributes\n• Study, lifestyle and health indicators\n• G1, G2: intermediate grades\n• G3: final Mathematics grade (0–20)",
     15, WHITE)
text(s, 0.9, 5.9, 4.6, 0.5, "38 records have G3 = 0 (9.6%); all were retained.", 13, GOLD, True)
add_image(s, FIG / "g3_distribution.png", 6.1, 3.0, 6.4, 3.7)

# 3 — Preparation
s = base_slide(3, "Preparation", "Audit first; transform only what is necessary",
               "The same audited source is used to create three prediction-time datasets.")
steps = [
    ("01  SOURCE CSV", "Semicolon-delimited\nstudent-mat.csv"),
    ("02  AUDIT", "395 × 33\n0 missing • 0 duplicates"),
    ("03  ARFF", "Nominal fields stay nominal\nGrades stay numeric"),
    ("04  STAGE FILTER", "Remove unavailable G1/G2\nKeep G3 as class")
]
for i, (head, body) in enumerate(steps):
    x = 0.65 + i*3.15
    card(s, x, 1.85, 2.85, 1.3, head, body, [TEAL,GOLD,TEAL,GOLD][i], 13)
    if i < 3:
        text(s, x+2.86, 2.28, 0.28, 0.3, "→", 22, TEAL, True, align=PP_ALIGN.CENTER)
rect(s, 0.65, 3.45, 7.35, 2.75, PANEL)
text(s, 0.9, 3.7, 6.7, 0.35, "FEATURE AVAILABILITY", 13, TEAL, True)
text(s, 0.95, 4.25, 6.6, 1.5,
     "EARLY          30 predictors   •   no G1 or G2\nINTERMEDIATE   31 predictors   •   G1 available, G2 excluded\nLATE           32 predictors   •   G1 and G2 available",
     15, WHITE)
text(s, 0.95, 5.72, 6.7, 0.42, "No imputation (0 missing), scaling or row removal; G3 is never an input.", 11, GOLD, True)
add_image(s, FIG / "g3_numeric_feature_associations.png", 8.2, 3.45, 4.45, 2.75)
text(s, 8.25, 6.22, 4.2, 0.3, "G1/G2 are strongly associated with G3.", 11, MUTED)

# 4 — Methods
s = base_slide(4, "Methods", "Three regression models, three different learning strategies",
               "All models are Weka 3.8.7 regressors; baseline configurations, no hyperparameter tuning.")
card(s, 0.65, 1.9, 3.85, 3.7, "LINEAR REGRESSION",
     "Linear baseline\n\nLearns a weighted sum of input attributes. Simple and useful as a reference, but limited for nonlinear patterns.\n\nConfiguration: Weka defaults.",
     TEAL, 15)
card(s, 4.75, 1.9, 3.85, 3.7, "REPTREE",
     "Single decision tree\n\nBuilds numeric prediction rules by splitting the feature space. Can represent thresholds and interactions; one tree may be sensitive to data changes.\n\nConfiguration: Weka defaults; seed matched to CV.",
     GOLD, 15)
card(s, 8.85, 1.9, 3.85, 3.7, "RANDOM FOREST",
     "Ensemble of trees\n\nAverages randomized trees to capture nonlinear patterns and reduce variance. More complex and less directly interpretable.\n\nConfiguration: 100 trees; K=0; seed matched.",
     TEAL, 15)
text(s, 0.8, 6.0, 11.8, 0.55,
     "Why these? They are appropriate for numeric G3 and are the regression methods suggested in Project 4. Greater complexity does not guarantee better results.",
     14, MUTED)

# 5 — Protocol
s = base_slide(5, "Protocol", "A controlled repeated 10-fold cross-validation",
               "Weka 3.8.7  •  OpenJDK 21  •  395 Mathematics records")
rect(s, 0.65, 1.8, 5.6, 3.9, PANEL)
text(s, 0.95, 2.05, 4.9, 0.35, "ONE RUN = 10 FOLDS", 14, TEAL, True)
for i in range(10):
    x = 0.98 + (i%5)*0.95
    y = 2.7 + (i//5)*0.9
    rect(s, x, y, 0.72, 0.55, TEAL if i==0 else PANEL2, radius=True)
    text(s, x, y+0.08, 0.72, 0.3, f"{i+1}", 13, NAVY if i==0 else WHITE, True, align=PP_ALIGN.CENTER)
text(s, 0.95, 4.65, 4.9, 0.7, "Train on 9 folds; evaluate on the held-out fold. Repeat until every fold has been held out.",
     14, WHITE)
rect(s, 6.55, 1.8, 6.0, 1.2, PANEL)
text(s, 6.85, 2.0, 5.3, 0.7, "3 STAGES  ×  3 MODELS  ×  3 SEEDS  =  27 EVALUATIONS", 17, GOLD, True, align=PP_ALIGN.CENTER)
card(s, 6.55, 3.25, 2.85, 1.55, "SEEDS", "1  •  7  •  42", TEAL, 17)
card(s, 9.7, 3.25, 2.85, 1.55, "FAIRNESS", "Same fold seed across models within each stage", GOLD, 13)
text(s, 6.75, 5.15, 5.55, 1.15,
     "MAE: average absolute grade-point error (lower is better).\nRMSE: penalizes large errors more (lower is better).\nCorrelation: association only; not an accuracy percentage.",
     14, WHITE)

# 6 — Results
s = base_slide(6, "Results", "REPTree leads on MAE; RMSE rankings depend on stage",
               "Mean ± sample standard deviation across seeds 1, 7 and 42.")
add_image(s, FIG / "weka_mae.png", 0.55, 1.65, 6.05, 3.75)
add_image(s, FIG / "weka_rmse.png", 6.75, 1.65, 6.05, 3.75)
rect(s, 0.75, 5.55, 11.85, 1.1, PANEL)
text(s, 1.0, 5.75, 11.3, 0.75,
     "MAE winner: REPTree at all stages (3.115 → 1.971 → 1.165).\nRMSE winner: RF → REPTree → LinearRegression. RF has highest correlation, not lowest error.",
     13, WHITE, True, align=PP_ALIGN.CENTER)

# 7 — Critical analysis
s = base_slide(7, "Critical analysis", "Read the errors — and be honest about the limits",
               "Out-of-fold Weka predictions are used for the diagnostic figures.")
add_image(s, FIG / "weka_predictions_late.png", 0.55, 1.65, 6.25, 4.85)
rect(s, 7.0, 1.75, 5.55, 4.8, PANEL)
text(s, 7.3, 2.0, 4.9, 0.35, "WHAT THE DIAGNOSTICS SHOW", 13, TEAL, True)
text(s, 7.3, 2.45, 4.9, 1.2,
     "Residual = prediction − observed grade. Above zero: over-prediction. Below zero: under-prediction. The diagonal is perfect prediction.",
     13, WHITE)
text(s, 7.3, 3.75, 4.9, 0.35, "REPTREE MISSING OUTPUTS", 13, GOLD, True)
text(s, 7.3, 4.15, 4.9, 0.9,
     "54 / 10,665 predictions (0.506%) were printed as missing. Late REPTree: 45 / 1,185 (3.80%). They are marked and scored consistently with Weka's logged metrics.",
     12, WHITE)
text(s, 7.3, 5.2, 4.9, 0.35, "LIMITATIONS", 13, RED, True)
text(s, 7.3, 5.6, 4.9, 0.75,
     "395 records • two Portuguese schools • observational data • no Tunisian external test • no tuning or subgroup fairness audit.",
     12, WHITE)

# 8 — Conclusion and demo
s = base_slide(8, "Conclusion & demo", "Prediction timing matters more than model complexity",
               "Three conclusions and a short reproducibility demonstration.")
card(s, 0.7, 1.9, 3.85, 1.55, "01  TIMING", "G1/G2 improve estimates only after they exist; late-stage is not early warning.", TEAL, 15)
card(s, 4.75, 1.9, 3.85, 1.55, "02  MAE", "REPTree has the lowest mean MAE in all three scenarios.", GOLD, 15)
card(s, 8.8, 1.9, 3.85, 1.55, "03  TRADE-OFF", "RMSE and correlation give different model rankings.", TEAL, 15)
rect(s, 0.7, 3.85, 5.65, 2.35, PANEL)
text(s, 1.0, 4.1, 4.9, 0.35, "WEKA DEMONSTRATION", 13, TEAL, True)
text(s, 1.0, 4.6, 4.95, 1.25,
     "1. Open student-mat-late.arff.\n2. Set G3 as the class attribute.\n3. Show a classifier configuration.\n4. Open the saved CV result/log and compare metrics.",
     14, WHITE)
rect(s, 6.65, 3.85, 5.9, 2.35, PANEL)
text(s, 6.95, 4.1, 5.1, 0.35, "NEXT STEPS", 13, GOLD, True)
text(s, 6.95, 4.6, 5.1, 1.2,
     "Validate on larger, recent and locally representative school data; use an external school/year test; assess subgroup errors and uncertainty before any real-world use.",
     14, WHITE)
text(s, 0.8, 6.55, 11.8, 0.25, "This is an offline academic prediction study — not a deployed student decision system.", 11, MUTED, True)

OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUT)
print(f"Created {OUT} with {len(prs.slides)} slides.")
