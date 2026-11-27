"""Gather the review page's pictures (November 26, 2026): the live page's chapters (before-chapters/,
photographed from the public demo by shoot_chapters.py) and the final build's (after-chapters/),
both in scripts/qa/out/nature-calm-superb/ (git-ignored: review/img/ is the kept copy), as JPEGs
under review/img/, and the two new question paintings.

usage: python -X utf8 reference/ink-pages/mockups/nature-calm-superb/build_review.py
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
SHOTS = REPO / "scripts/qa/out/nature-calm-superb"
OUT = HERE / "review" / "img"
OUT.mkdir(parents=True, exist_ok=True)


def save(img, name, quality=82, width=None):
    if width and img.width > width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    path = OUT / name
    img.save(path, "JPEG", quality=quality, optimize=True)
    print(path.name, img.size, path.stat().st_size // 1024, "KB")


# Whole chapters, before and after. The computer's are shown at most 1100px wide (the review page's
# column is 760px), the phone's at 600px (sharp on a phone).
PAIRS = [
    ("why", 1440), ("why", 390),
    ("inside", 1440), ("inside", 390),
    ("research", 1440),
    ("people", 1440),
    ("daily", 1440), ("daily", 390),
    ("buy", 1440),
    ("questions", 1440),
]
for chapter, width in PAIRS:
    for kind in ("before", "after"):
        img = Image.open(SHOTS / f"{kind}-chapters" / f"{width}-{chapter}.jpg").convert("RGB")
        save(img, f"{chapter}-{width}-{kind}.jpg", width=1100 if width > 600 else 600)

# The two new question paintings, as they ship.
for key in ("made", "refund"):
    img = Image.open(REPO / f"public/images/products/nature-calm/ink/q-{key}-v2.webp").convert("RGB")
    save(img, f"q-{key}.jpg", quality=86, width=900)

# The opening's "One bottle" card, cut from the first computer screen (its capsules picture had a
# corner of the glass in it), shown at twice its size.
for kind in ("before", "after"):
    img = Image.open(SHOTS / kind / "desktop-00.jpg").convert("RGB").crop((916, 620, 1330, 745))
    save(img.resize((img.width * 2, img.height * 2), Image.LANCZOS), f"card-{kind}.jpg", quality=86)
