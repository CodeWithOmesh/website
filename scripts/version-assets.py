"""Stamp CSS/JS links with a short hash of each file, e.g. /assets/site.css?v=6029cd6c.

Run after editing anything in assets/ (python3 scripts/version-assets.py). When a file
changes, its link changes, so browsers fetch the new file instead of a cached copy.
"""
import hashlib, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ["site.css", "site.js", "theme-init.js"]
PAGES = ["index.html", "tools/index.html", "books/index.html", "thanks/index.html", "404.html"]

hashes = {f: hashlib.sha1((ROOT / "assets" / f).read_bytes()).hexdigest()[:8] for f in ASSETS}
for page in PAGES:
    path = ROOT / page
    html = path.read_text()
    for f, h in hashes.items():
        html = re.sub(rf'/assets/{re.escape(f)}(\?v=[0-9a-f]+)?"', f'/assets/{f}?v={h}"', html)
    path.write_text(html)
print("versioned:", ", ".join(f"{f}?v={h}" for f, h in hashes.items()))
