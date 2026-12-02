"""Prepare the approved California porch for the site's rice paper."""

import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "about"))
from build_about import divided, feathered, levelled


if __name__ == "__main__":
    art = HERE.parents[2] / "public/images/support"
    with Image.open(art / "porch-california-v1.webp") as original:
        porch = feathered(levelled(divided(original.convert("RGB"))), 0.065)
    porch.save(art / "porch-california-v2.webp", quality=89, method=6)
