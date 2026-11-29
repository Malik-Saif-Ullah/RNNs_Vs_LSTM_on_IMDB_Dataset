"""Replace the placeholder GitHub username (and optionally the repo name) in README.md and the notebook.

Usage:
    python scripts/set_github_username.py <github_username> [repo_name]
"""
import sys
from pathlib import Path

PLACEHOLDER_USER = "YOUR_GITHUB_USERNAME"
DEFAULT_REPO = "CSE848-Assignment2-RNN-vs-LSTM"

if len(sys.argv) < 2:
    sys.exit(__doc__)

user = sys.argv[1]
repo = sys.argv[2] if len(sys.argv) > 2 else None
root = Path(__file__).resolve().parents[1]
targets = [root / "README.md", *sorted((root / "notebooks").glob("*.ipynb"))]

for path in targets:
    text = path.read_text(encoding="utf-8")
    new = text.replace(PLACEHOLDER_USER, user)
    if repo:
        new = new.replace(DEFAULT_REPO, repo)
    path.write_text(new, encoding="utf-8")
    print(f"updated {path.relative_to(root)}")
