"""The review page's rounds two and three (November 27, 2026): the live page (round one, photographed
from the public demo by shoot.py into scripts/qa/out/turmerific-superb/live2/) beside the build
(each changed spot in view, photographed into scripts/qa/out/turmerific-superb/after-r3/), as
JPEGs in review/img/ (the kept copy; scripts/qa/out is git-ignored).

usage: python -X utf8 reference/ink-pages/mockups/turmerific-superb/build_review_r3.py
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SHOTS = HERE.parents[3] / "scripts/qa/out/turmerific-superb"
OUT = HERE / "review" / "img"
OUT.mkdir(parents=True, exist_ok=True)

# (name, before in live2/, after in after-r3/)
PAIRS = [
    ("inside-1440", "desktop-02.jpg", "inside-1440.png"),
    ("inside-390", "phone-03.jpg", "inside-390.png"),
    ("daily-390", "phone-07.jpg", "daily-390.png"),
    ("daily-1440", "desktop-05.jpg", "daily-1440.png"),
    ("research-1440", "desktop-04.jpg", "research-1440.png"),
    ("questions-1440", "desktop-07.jpg", "faq-1440.png"),
    ("sources-390", "phone-02.jpg", "sources-390.png"),
]


def save(img: Image.Image, name: str) -> None:
    # Full size: a computer shot's small type must stay legible on a phone held sideways; a phone
    # shot (390 px at 2x) is already a phone's own pixels.
    path = OUT / name
    img.convert("RGB").save(path, "JPEG", quality=80, optimize=True)
    print(path.name, img.size, path.stat().st_size // 1024, "KB")


for name, before, after in PAIRS:
    save(Image.open(SHOTS / "live2" / before), f"r3-{name}-before.jpg")
    save(Image.open(SHOTS / "after-r3" / after), f"r3-{name}-after.jpg")
