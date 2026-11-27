"""Before/after pictures of NuriCell's parts, taken on the real page.

python parts.py <base-url> <out-dir> <tag>     tag: before | after
Each part is photographed as its own element once its moment has settled: <out>/<part>-<tag>.jpg.
"""

import io
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

base, out, tag = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
out.mkdir(parents=True, exist_ok=True)

CENTER = """sel => { const e = document.querySelector(sel); if (!e) return false;
  const r = e.getBoundingClientRect(); const y = r.top + scrollY + r.height / 2 - innerHeight / 2;
  const from = scrollY; const hops = 14;
  return new Promise(res => { let i = 0; const t = setInterval(() => { i++; scrollTo(0, from + (y - from) * i / hops);
    if (i >= hops) { clearInterval(t); res(true); } }, 40); }); }"""

# name, the element photographed, the element brought to the middle first, wait (ms), max width
PARTS = [
    ("why", '[data-chapter="why"] figure[data-picture] > span', '[data-chapter="why"] figure[data-picture]', 5200, 620),
    ("inside", '[data-chapter="inside"] figure[data-picture] > span', '[data-chapter="inside"] figure[data-picture]', 7800, 620),
    ("stove", 'li[data-scene="lights"] [class*="stage"]', 'li[data-scene="lights"]', 6000, 620),
    ("windmill", 'li[data-scene="stores"] [class*="stage"]', 'li[data-scene="stores"]', 6500, 620),
    ("rider", 'li[data-scene="joins"] [class*="stage"]', 'li[data-scene="joins"]', 5000, 620),
    ("liu", '[data-chapter="people"] figure[data-picture]', '[data-chapter="people"] figure[data-picture]', 2500, 1100),
    ("rings", '[data-chapter="daily"] figure[data-picture] > span', '[data-chapter="daily"] figure[data-picture]', 4500, 620),
    ("buy", '[data-chapter="buy"] > div', '[data-chapter="buy"] > div', 3000, 1100),
]


def save(png, name, width):
    im = Image.open(io.BytesIO(png)).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(out / f"{name}-{tag}.jpg", quality=86)
    print(name, im.size)


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist"])
    ctx = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    page = ctx.new_page()
    page.goto(base + "/products/nuricell", wait_until="networkidle")
    page.wait_for_timeout(3500)
    for name, shot, bring, wait, width in PARTS:
        if not page.evaluate(CENTER, bring):
            print("missing", name)
            continue
        page.wait_for_timeout(wait)
        save(page.locator(shot).first.screenshot(), name, width)
    if tag == "after":
        for key, question in (("made", "Where is NuriCell made?"), ("refund", "What if NuriCell isn’t right for me?")):
            button = page.locator("#questions button[aria-controls]", has_text=question)
            button.scroll_into_view_if_needed()
            button.click()
            page.wait_for_timeout(1200)
            page.evaluate(CENTER, "#questions")
            page.wait_for_timeout(900)
            save(page.locator("#questions > div").first.screenshot(), f"q-{key}", 1100)
    ctx.close()
    # The phone: the buy part and the two new answers as a visitor's phone shows them.
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page()
    page.goto(base + "/products/nuricell", wait_until="networkidle")
    page.wait_for_timeout(3000)
    for name, bring, wait in (("phone-why", '[data-chapter="why"] figure[data-picture]', 5200), ("phone-inside", '[data-chapter="inside"] figure[data-picture]', 7800),
                              ("phone-liu", '[data-chapter="people"] figure[data-picture]', 2500), ("phone-buy", '[data-chapter="buy"] figure', 3000)):
        page.evaluate(CENTER, bring)
        page.wait_for_timeout(wait)
        save(page.screenshot(), name, 520)
    browser.close()
