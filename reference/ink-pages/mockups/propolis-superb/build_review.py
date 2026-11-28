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

# Round two (the same day, after an independent reviewer's look at the live page): the small fixes
# before and after, cut from the visitor's screens and the chapter pictures, and the two ideas
# left to Mo as mockups (mock_round2.py).
R2 = HERE / "round2"


def cut(source, name, box=None, quality=84):
    img = Image.open(source).convert("RGB")
    if box:
        img = img.crop(box)
    path = OUT / name
    img.save(path, "JPEG", quality=quality, optimize=True)
    print(path.name, img.size, path.stat().st_size // 1024, "KB")


# Before: the live first screen (1x), from the two facts down to the button, shown at the
# mockup's size.
before = Image.open(SHOTS / "after" / "desktop-00.jpg").convert("RGB").crop((888, 644, 1383, 900))
before = before.resize((before.width * 2, before.height * 2), Image.LANCZOS)
before.save(OUT / "r2-opening-before.jpg", "JPEG", quality=86, optimize=True)
print("r2-opening-before.jpg", before.size)
cut(R2 / "opening-a-1440.jpg", "r2-opening-after.jpg")
cut(SHOTS / "after" / "desktop-01.jpg", "r2-index-before.jpg", (60, 228, 1380, 348))
cut(SHOTS / "round2-visitor" / "desktop-01.jpg", "r2-index-after.jpg", (60, 240, 1380, 360))
cut(SHOTS / "after-chapters" / "1440-buy.jpg", "r2-buy-before.jpg", (720, 90, 1440, 830))
cut(SHOTS / "round2" / "1440-buy.jpg", "r2-buy-after.jpg", (720, 90, 1440, 830))
cut(SHOTS / "after" / "desktop-08.jpg", "r2-questions-before.jpg", (60, 88, 1380, 720))
cut(SHOTS / "round2" / "1440-questions.jpg", "r2-questions-after.jpg", (60, 60, 1380, 720))
for part in ("opening", "why"):
    for letter in ("a", "c"):
        cut(R2 / f"{part}-{letter}-390.jpg", f"r2-{part}-{letter}-390.jpg", quality=86)

# Round three (November 27, 2026, after a second outside review of the live page): four small
# word slips, before (the live page, `round3-before/` and the visitor's first screen in
# `live-nov27/`) and after (the build, `round3/`), cut at the same rows (shoot_round3.py).
R3 = SHOTS / "round3"
R3B = SHOTS / "round3-before"
for kind, source in (("before", SHOTS / "live-nov27" / "desktop-00.jpg"), ("after", R3 / "card-1440.jpg")):
    img = Image.open(source).convert("RGB").crop((888, 644, 1383, 900))
    img = img.resize((img.width * 2, img.height * 2), Image.LANCZOS)
    img.save(OUT / f"r3-card-{kind}.jpg", "JPEG", quality=86, optimize=True)
    print(f"r3-card-{kind}.jpg", img.size)
for kind, folder in (("before", R3B), ("after", R3)):
    cut(folder / "inside-1440.jpg", f"r3-inside-{kind}.jpg", (60, 110, 720, 480), quality=86)
    cut(folder / "trials-1440.jpg", f"r3-trials-{kind}.jpg", (720, 560, 1380, 1090), quality=86)
# The fifth fix of round three: "Why green propolis" says why it is green (the words column).
for kind, folder in (("before", R3B), ("after", R3)):
    cut(folder / "why-1440.jpg", f"r3-why-{kind}.jpg", (740, 120, 1360, 830), quality=86)
