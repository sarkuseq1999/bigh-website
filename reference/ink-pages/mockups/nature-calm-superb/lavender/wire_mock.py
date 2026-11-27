"""MOCKUP ONLY: wire (or unwire) the no-lavender pictures into nature-calm.ts. A backup is kept beside
the scratchpad and restored by `unwire`; nothing of this is committed."""
import shutil
import sys
from pathlib import Path

S = Path("C:/Users/mcbig/AppData/Local/Temp/claude/8fdf567df69d528a/4e383034-dfdc-4c6a-bde0-cb21875a0f24/scratchpad")
F = S / "wt/src/components/product/products/nature-calm.ts"
B = S / "nature-calm.ts.bak"
if sys.argv[1] == "wire":
    shutil.copyfile(F, B)
    s = F.read_text(encoding="utf-8")
    old = """      scene: {
        ...natureCalmArt.lavender,"""
    new = """      scene: {
        ...natureCalmArt.lavender,
        src: "/images/products/nature-calm/ink-mock/lavender-mock1.webp",
        front: "/images/products/nature-calm/ink-mock/lavender-front-mock1.webp","""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = "      art: questionsArt.natureCalm.studied,"
    new2 = '      art: { src: "/images/products/nature-calm/ink-mock/q-studied-mock1.webp", width: 1200, height: 800 },'
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    F.write_text(s, encoding="utf-8", newline="\n")
    print("wired")
else:
    shutil.copyfile(B, F)
    print("restored")
