#!/usr/bin/env python3
"""Copy simulation figures and write showcase/data/results.js from results.json."""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_FIG = ROOT / "simulation" / "figures"
SRC_JSON = ROOT / "simulation" / "results" / "results.json"
DST_FIG = ROOT / "showcase" / "figures"
DST_DATA = ROOT / "showcase" / "data"
ASSET_FIG = ROOT / "assets" / "figures"

DST_FIG.mkdir(parents=True, exist_ok=True)
DST_DATA.mkdir(parents=True, exist_ok=True)
ASSET_FIG.mkdir(parents=True, exist_ok=True)
(ROOT / "showcase" / "brand").mkdir(parents=True, exist_ok=True)
for name in ("hero-art-web.jpg", "hero-art.webp", "banner-dark.jpg"):
    src = ROOT / "assets" / "brand" / name
    if src.exists():
        shutil.copy2(src, ROOT / "showcase" / "brand" / name)

if not SRC_JSON.exists():
    raise SystemExit("Run simulation/run_all.py first")

for fig in sorted(SRC_FIG.glob("fig*.png")):
    shutil.copy2(fig, DST_FIG / fig.name)
    shutil.copy2(fig, ASSET_FIG / fig.name)

payload = json.loads(SRC_JSON.read_text())
(DST_DATA / "results.js").write_text(
    "window.CT_RESULTS = " + json.dumps(payload) + ";\n", encoding="utf-8"
)
print(f"showcase data written from {SRC_JSON}")
