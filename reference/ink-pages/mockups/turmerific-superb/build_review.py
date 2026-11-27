"""Gather the review page's pictures (November 26, 2026): the live page's chapters (before-chapters/,
photographed from the public demo by shoot_chapters.py), the final build's (after-chapters/) and
the two new questions opened (questions-after/, shoot_questions.py), all in
scripts/qa/out/turmerific-superb/ (git-ignored: review/img/ is the kept copy), as JPEGs.

usage: python -X utf8 reference/ink-pages/mockups/turmerific-superb/build_review.py
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SHOTS = HERE.parents[3] / "scripts/qa/out/turmerific-superb"
OUT = HERE / "review" / "img"
OUT.mkdir(parents=True, exist_ok=True)


def save(img: Image.Image, name: str, quality: int = 82) -> None:
    path = OUT / name
    img.convert("RGB").save(path, "JPEG", quality=quality, optimize=True)
    print(path.name, img.size, path.stat().st_size // 1024, "KB")


for chapter, width in [("inside", 390), ("inside", 1440), ("daily", 390), ("daily", 1440), ("research", 1440), ("buy", 1440), ("why", 1440)]:
    for kind in ("before", "after"):
        save(Image.open(SHOTS / f"{kind}-chapters" / f"{width}-{chapter}.jpg"), f"{chapter}-{width}-{kind}.jpg")
# On a phone a whole chapter is too tall to read in a frame, so the small changes (a heading, a line
# under a button) are cuts from the phone chapters, found by the shooter (cuts.txt: rows per kind).
cuts = {}
for line in (SHOTS / "cuts.txt").read_text(encoding="utf-8").splitlines():
    kind, chapter, top, bottom = line.split()
    cuts[(kind, chapter)] = (int(top), int(bottom))
for (kind, chapter), (top, bottom) in cuts.items():
    img = Image.open(SHOTS / f"{kind}-chapters" / f"390-{chapter}.jpg")
    save(img.crop((0, top, img.width, min(bottom, img.height))), f"{chapter}-390-{kind}.jpg", 84)
for name in ("made-1440", "refund-1440", "made-390", "refund-390"):
    save(Image.open(SHOTS / "questions-after" / f"{name}.jpg"), f"q-{name}.jpg")
