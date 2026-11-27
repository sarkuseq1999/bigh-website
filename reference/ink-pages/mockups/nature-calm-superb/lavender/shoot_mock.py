"""MOCKUP shots: the buy chapter and the clinical-trial question, computer and phone.
usage: python -X utf8 shoot_mock.py <base> <out-dir> <tag>"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE, OUT, TAG = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, phone in [(1440, 900, False), (390, 844, True)]:
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if phone else 1,
                            is_mobile=phone, has_touch=phone)
        pg = ctx.new_page()
        pg.goto(BASE + "/en/products/nature-calm", wait_until="networkidle")
        pg.add_style_tag(content="header, [data-site-header] { visibility: hidden !important; }")
        for sel in ['[data-chapter="buy"]', '[id="questions"]']:
            el = pg.locator(sel).first
            el.evaluate("e => window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 40, behavior: 'instant'})")
            pg.wait_for_timeout(2500)
            if sel == '[id="questions"]':
                pg.locator('[id="questions"] h3 button', has_text="tested in a clinical trial").first.click(timeout=15000)
                pg.wait_for_timeout(1500)
            # Only the chapter's own pictures, each given at most 4 s (a lazy picture elsewhere on
            # the page never loads, and waiting for it hangs).
            el.evaluate("e => Promise.all([...e.querySelectorAll('img')].map(i => i.complete ? null : new Promise(r => { i.addEventListener('load', r); i.addEventListener('error', r); setTimeout(r, 4000); })))")
            pg.wait_for_timeout(1200)
            name = "buy" if "buy" in sel else "studied"
            el.screenshot(path=str(OUT / f"{TAG}-{name}-{w}.jpg"), type="jpeg", quality=84)
            print(TAG, name, w, flush=True)
        ctx.close()
    b.close()
