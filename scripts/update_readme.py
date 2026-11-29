"""Fill the Results and Analysis sections of README.md from the files the notebook wrote to results/.

Usage (from the repository root):
    python scripts/update_readme.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
README = ROOT / "README.md"

FIGURES = [
    ("Figure 1: baseline validation accuracy per epoch", "fig1_val_accuracy.png"),
    ("Figure 2: baseline test F1 and training time", "fig2_f1_and_time.png"),
    ("Figure 3: training and validation loss for all six runs", "fig3_loss_curves.png"),
    ("Figure 4: test accuracy and training time for all six runs", "fig4_all_runs.png"),
    ("Figure 5: improvement attempt", "fig5_improvement.png"),
]


def read(name, required=True):
    path = RES / name
    if not path.exists():
        if required:
            sys.exit(f"Missing {path}. Run the notebook first and copy its results folder into this repository.")
        return ""
    return path.read_text(encoding="utf-8").strip()


def inject(text, tag, body):
    pattern = re.compile(rf"(<!-- {tag}:START -->).*?(<!-- {tag}:END -->)", re.S)
    if not pattern.search(text):
        sys.exit(f"Marker {tag} not found in README.md")
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(2)}", text)


table = read("results_table.md")
analysis = read("analysis.md")
seed = read("seed_check.md", required=False)

parts = ["### All runs (six required runs plus the improvement attempt)", "", table, ""]
parts += ["Test accuracy has a 95% sampling interval of roughly ±1 to 2 points with 2,000 test reviews.", ""]
for caption, fname in FIGURES:
    if (RES / fname).exists():
        parts += [f"**{caption}**", "", f"![{caption}](results/{fname})", ""]
if seed:
    parts += ["### Supplementary: seed variability (baseline settings, five extra seeds)", "", seed, ""]

text = README.read_text(encoding="utf-8")
text = inject(text, "RESULTS", "\n".join(parts).rstrip())
text = inject(text, "ANALYSIS", analysis)
README.write_text(text, encoding="utf-8")
print("README.md updated.")
