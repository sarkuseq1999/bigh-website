"""Gather the review page's pictures (November 26, 2026): the live page's chapters (before-chapters/,
photographed from the public demo by shoot_chapters.py) and the final build's (after-chapters/),
both in scripts/qa/out/propolis-superb/ (git-ignored: review/img/ is the kept copy), and the two
cards of the capsule mockup, as JPEGs under review/img/.

usage: python -X utf8 reference/ink-pages/mockups/propolis-superb/build_review.py
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SHOTS = HERE.parents[3] / "scripts/qa/out/propolis-superb"
OUT = HERE / "review" / "img"
OUT.mkdir(parents=True, exist_ok=True)

PAIRS = [("inside", 390), ("inside", 1440), ("daily", 390), ("daily", 1440), ("research", 1440), ("buy", 1440)]
for chapter, width in PAIRS:
    for kind in ("before", "after"):
        img = Image.open(SHOTS / f"{kind}-chapters" / f"{width}-{chapter}.jpg").convert("RGB")
        path = OUT / f"{chapter}-{width}-{kind}.jpg"
        img.save(path, "JPEG", quality=82, optimize=True)
        print(path.name, img.size, path.stat().st_size // 1024, "KB")
# On a phone a whole computer screen is too small to read, so the two small changes (a heading, a
# line under a button) are also shown as cuts from the phone chapters, at the same rows in both.
CUTS = {"research": (880, 1720), "buy": (1800, 2480)}
for chapter, (top, bottom) in CUTS.items():
    for kind in ("before", "after"):
        img = Image.open(SHOTS / f"{kind}-chapters" / f"390-{chapter}.jpg").convert("RGB")
        img = img.crop((0, top, img.width, min(bottom, img.height)))
        path = OUT / f"{chapter}-390-{kind}.jpg"
        img.save(path, "JPEG", quality=84, optimize=True)
        print(path.name, img.size, path.stat().st_size // 1024, "KB")
for letter, name in (("a", "a-pale"), ("b", "b-yellow")):
    img = Image.open(HERE / "capsule" / f"{name}-390.jpg").convert("RGB")
    path = OUT / f"capsule-{letter}-390.jpg"
    img.save(path, "JPEG", quality=86, optimize=True)
    print(path.name, img.size, path.stat().st_size // 1024, "KB")
