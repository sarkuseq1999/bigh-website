"""Gather the review page's pictures (November 26, 2026): the live page's chapters (before-chapters/,
photographed from the public demo by shoot_chapters.py) and the final build's (after-chapters/),
both in scripts/qa/out/opc-superb/ (git-ignored: review/img/ is the kept copy), as JPEGs under
review/img/, and the two new question paintings.

usage: python -X utf8 reference/ink-pages/mockups/opc-superb/build_review.py
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SHOTS = HERE.parents[3] / "scripts/qa/out/opc-superb"
QUESTIONS = HERE.parents[1] / "questions" / "originals"
OUT = HERE / "review" / "img"
OUT.mkdir(parents=True, exist_ok=True)

PAIRS = [
    ("inside", 1440),
    ("inside", 390),
    ("daily", 1440),
    ("daily", 390),
    ("research", 1440),
    ("buy", 1440),
    ("questions", 1440),
]
MAX_HEIGHT = 3200  # the phone chapters are long; a review frame shows their top


def save(img: Image.Image, name: str) -> None:
    if img.height > MAX_HEIGHT:
        img = img.crop((0, 0, img.width, MAX_HEIGHT))
    if img.width > 1440:
        img = img.resize((img.width // 2, img.height // 2), Image.LANCZOS)
    path = OUT / name
    img.save(path, "JPEG", quality=80, optimize=True)
    print(path.name, img.size, path.stat().st_size // 1024, "KB")


for chapter, width in PAIRS:
    for kind in ("before", "after"):
        img = Image.open(SHOTS / f"{kind}-chapters" / f"{width}-{chapter}.jpg").convert("RGB")
        save(img, f"{chapter}-{width}-{kind}.jpg")
for key, take in (("made", "b"), ("refund", "a")):
    img = Image.open(QUESTIONS / f"opc-{key}-colour-{take}.png").convert("RGB")
    img = img.resize((768, 512), Image.LANCZOS)
    path = OUT / f"q-{key}.jpg"
    img.save(path, "JPEG", quality=84, optimize=True)
    print(path.name, img.size, path.stat().st_size // 1024, "KB")
