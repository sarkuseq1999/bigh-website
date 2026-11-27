"""MOCKUP ONLY (November 26, 2026): Nature Calm without lavender, for Mo's choice. Builds the buy
scene from a meadow take and the capsule question's picture from a no-flower take into
public/images/products/nature-calm/ink-mock/ (never committed), and prints the art to wire in
temporarily. usage: python -X utf8 mock_nolavender.py <worktree> <meadow take> <capsule take>"""

import importlib.util
import json
import sys
from pathlib import Path

from PIL import Image

WT = Path(sys.argv[1])
MEADOW, CAPSULE = sys.argv[2], sys.argv[3]
sys.path.insert(0, str(WT / "reference/ink-pages/nature-calm"))
sys.path.insert(0, str(WT / "reference/ink-pages/about"))
import build_nature_calm as nc  # noqa: E402

MOCK = WT / "public/images/products/nature-calm/ink-mock"
MOCK.mkdir(parents=True, exist_ok=True)
nc.OUT = MOCK
nc.ba.OUT = MOCK
nc.URL = "/images/products/nature-calm/ink-mock"
nc.bd.URL = nc.URL
nc.V = "mock1"
nc.bd.V = "mock1"
orig_load = nc.bd.load
nc.bd.load = lambda name: Image.open(WT / "reference/ink-pages/nature-calm/originals" / f"{MEADOW}.png").convert("RGB")
art = nc.scene()
print("SCENE", json.dumps(art))

spec = importlib.util.spec_from_file_location("bq_ink", WT / "reference/ink-pages/questions/build_questions.py")
src = (WT / "reference/ink-pages/questions/build_questions.py").read_text(encoding="utf-8")
head = src.split("\nlines = [")[0]  # the helpers only, not the build loop
ns = {"__file__": str(WT / "reference/ink-pages/questions/build_questions.py"), "__name__": "bq"}
exec(compile(head, "build_questions_head", "exec"), ns)
pic = ns["ink"](WT / "reference/ink-pages/questions/originals" / f"{CAPSULE}.png")
path = MOCK / "q-studied-mock1.webp"
pic.save(path, quality=82, method=6)
print("STUDIED", json.dumps({"src": "/images/products/nature-calm/ink-mock/q-studied-mock1.webp", "width": pic.width, "height": pic.height}))
