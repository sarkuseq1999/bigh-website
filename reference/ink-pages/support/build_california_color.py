"""Prepare the four California watercolor illustrations for the Support page's rice paper."""

import sys
from pathlib import Path

from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "about"))
from build_about import divided, feathered, levelled


if __name__ == "__main__":
    art = HERE.parents[2] / "public/images/support"
    # The cup shares its canvas with the existing animated steam.
    for name, size, version in (
        ("book", (1100, 733), 2),
        ("parcel", (1100, 1009), 2),
        ("mailbox", (984, 1598), 2),
        ("cup", (550, 1052), 1),
    ):
        with Image.open(HERE / "originals" / f"{name}-california-color.png") as original:
            flat = feathered(levelled(divided(original.convert("RGB"))), 0.025)
            plate = ImageOps.pad(flat, size, method=Image.Resampling.LANCZOS, color="white")
        plate.save(art / f"{name}-california-v{version}.webp", quality=89, method=6)
