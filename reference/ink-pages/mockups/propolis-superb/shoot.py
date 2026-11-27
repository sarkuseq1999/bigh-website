"""Scroll Green Bee Propolis like a visitor and photograph every screen (November 26, 2026).

A desktop window (1440x900, mouse wheel) and a phone (390x844, touch, 2x), one viewport shot per
step of about four fifths of the window, each taken after the page has settled, so the moving
parts (the gold in the bee tree, the blooms) are seen as a slow reader sees them.

usage: python -X utf8 reference/ink-pages/mockups/propolis-superb/shoot.py <base-url> <round> [path] [--only=desktop|phone]
Pictures: scripts/qa/out/propolis-superb/<round>/<desktop|phone>-NN.jpg (git-ignored)
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
BASE = ARGS[0] if ARGS else "http://localhost:3006"
ROUND = ARGS[1] if len(ARGS) > 1 else "before"
PATH = ARGS[2] if len(ARGS) > 2 else "/en/products/green-bee-propolis"
ONLY = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--only=")), None)
OUT = Path(__file__).resolve().parents[4] / "scripts/qa/out/propolis-superb" / ROUND
OUT.mkdir(parents=True, exist_ok=True)

KINDS = {
    "desktop": dict(viewport={"width": 1440, "height": 900}, device_scale_factor=1),
    "phone": dict(
        viewport={"width": 390, "height": 844},
        device_scale_factor=2,
        is_mobile=True,
        has_touch=True,
    ),
}

with sync_playwright() as p:
    browser = p.chromium.launch()
    for kind, options in KINDS.items():
        if ONLY and kind != ONLY:
            continue
        ctx = browser.new_context(**options)
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.goto(BASE + PATH, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(3500)
        height = options["viewport"]["height"]
        step = int(height * 0.8)
        shots = 0
        last = -1
        while shots < 60:
            page.screenshot(path=str(OUT / f"{kind}-{shots:02d}.jpg"), type="jpeg", quality=82)
            y = page.evaluate("Math.round(window.scrollY)")
            total = page.evaluate("document.documentElement.scrollHeight")
            print(f"{kind}-{shots:02d} y={y} of {total}", flush=True)
            shots += 1
            if y + height >= total - 2 or y == last:
                break
            last = y
            if kind == "desktop":
                page.mouse.move(720, 450)
                page.mouse.wheel(0, step)
            else:
                page.evaluate(f"window.scrollBy({{top: {step}, behavior: 'instant'}})")
            # Long enough for a bloom and for the bee tree's gold (two breaths) to finish.
            page.wait_for_timeout(5200)
        print({"kind": kind, "shots": shots, "errors": errors[:5]}, flush=True)
        ctx.close()
    browser.close()
