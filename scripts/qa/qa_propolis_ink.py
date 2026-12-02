"""QA for Green Bee Propolis's ink page (Mo, October 13-14, 2026; picks and paintings in
reference/ink-pages/propolis/README.md). The template is NuriCell's (qa_nuricell_ink.py); this
checks what Propolis brings: its name fitted round the bottle, the gold running into the hive's
cracks, one ingredient, no painted sum, the real bottle inside a painted scene.

Sections (all, or --only=a,b):
  shell       200 in the ink look, one h1 (Green Bee Propolis), the real bottle, no canvas, no console
              errors (1440x900, 390x844)
  name        1920 to 360: readable bold Switzer title, clear of the real bottle; Vietnamese too.
              Keyboard chapter navigation and the honest checkout preview.
  chapters    overview, why, inside, research, daily, buy (no people, no sum); each its own painting;
              "Inside every capsule, one ingredient."; 200 mg; every study; the questions; the
              paintings in colour (November 18; the dish November 26); since November 26: the
              research heading counts its studies, the label's other lines in one card, the day's
              cost worked out from the shown price, the promise under the last Add to cart
  spread      the gold waits, then fills the cracks from their middle; reduced motion and no script:
              filled from the first paint; its glint mask follows
  opening     the hills of Minas Gerais behind the name and bottle (November 18, 2026): the painting
              loads, multiplies, reaches both window edges and above the window's top; the bottle's
              foot stands on it; no land rises over the name's baselines (a strip of sky under the
              letters); the front ground lies on the foot; the words start under the last paint
  multiply    every painting multiplies onto the paper with no box
  buy         the real bottle (green-bee-propolis.png) stands inside the scene, centred; the front layer
              multiplies over its foot and changes nothing beside it; captioned; Add to cart
  size        both original bottles undistorted and uncropped (1440, 1024, 390)
  layout      sizes 1536 to 360: no sideways scroll, paintings alternate beside their words from 960px and above
              them below, text 15px+
  deep_links  #chapter-<id> lands its heading under the menu bar
  languages   kr, jp, cns, vn: 200, no console errors, the new strings translated
Pictures: scripts/qa/out/propolis-ink/.

usage: python -X utf8 scripts/qa/qa_propolis_ink.py [base-url] [--only=shell,name,...]
"""

import re
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
import stall_guard  # noqa: E402,F401  (ends a frozen run; see stall_guard.py)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
BASE = ARGS[0] if ARGS else "http://localhost:3046"
ONLY = next((a.split("=", 1)[1].split(",") for a in sys.argv[1:] if a.startswith("--only=")), None)
REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "scripts/qa/out/propolis-ink"
OUT.mkdir(parents=True, exist_ok=True)
PATH = "/en/products/green-bee-propolis"
CHAPTERS = ["overview", "why", "inside", "research", "daily", "buy"]
PAINTED = ["why", "inside", "research", "daily"]
PREFETCH_CSS = re.compile(r"was preloaded using link preload but not used")
BOTTLE_PATH = REPO / "public/images/products/green-bee-propolis.png"
with Image.open(BOTTLE_PATH) as bottle_source:
    visible = bottle_source.getchannel("A").point(lambda a: 255 if a > 32 else 0).getbbox()
    BOTTLE_BOUNDS = [visible[0]/bottle_source.width, visible[1]/bottle_source.height,
                     visible[2]/bottle_source.width, visible[3]/bottle_source.height]
SIZES = [(1920, 1080), (1536, 864), (1440, 900), (1280, 800), (1024, 768), (960, 800), (900, 900), (768, 1024), (390, 844), (360, 780)]
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail else ""), flush=True)


def opened(browser, w, h, path=PATH, reduced=False, js=True, touch=False):
    ctx = browser.new_context(
        viewport={"width": w, "height": h},
        reduced_motion="reduce" if reduced else "no-preference",
        java_script_enabled=js,
        is_mobile=touch,
        has_touch=touch,
    )
    page = ctx.new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" and not PREFETCH_CSS.search(m.text) else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    response = page.goto(BASE + path, wait_until="networkidle")
    if js:
        page.evaluate("document.documentElement.style.scrollBehavior = 'auto'")
    return ctx, page, response, errors


def bring(page, selector, top=140):
    page.evaluate(
        "([s, t]) => { const e = document.querySelector(s); window.scrollBy(0, e.getBoundingClientRect().top - t); }",
        [selector, top],
    )


def patch(img, x, y, n=10):
    px = [img.getpixel((min(xx, img.width - 1), min(yy, img.height - 1))) for xx in range(x, x + n) for yy in range(y, y + n)]
    return tuple(round(sum(c[i] for c in px) / len(px), 1) for i in range(3))


def shell(browser):
    for w, h in [(1440, 900), (390, 844)]:
        ctx, page, response, errors = opened(browser, w, h)
        tag = f"shell {w}x{h}"
        check(f"{tag}: 200", response is not None and response.status == 200)
        check(f"{tag}: the ink look", page.locator('[data-look="ink"][data-page="products"]').count() == 1)
        check(f"{tag}: the ink page for Propolis", page.locator('[data-product-ink="green-bee-propolis"]').count() == 1)
        check(f"{tag}: one h1", page.locator("h1").count() == 1)
        check(
            f"{tag}: the h1's accessible name is Green Bee Propolis",
            page.get_by_role("heading", level=1, name="Green Bee Propolis", exact=True).count() == 1,
        )
        check(f"{tag}: the real bottle in the opening", page.locator('[data-chapter="overview"] img[src*="green-bee-propolis.png"]').count() >= 1)
        check(f"{tag}: no canvas", page.locator("canvas").count() == 0)
        check(f"{tag}: supply visible in the opening", "60-day supply" in page.locator('[data-chapter="overview"]').inner_text())
        check(f"{tag}: no console errors", not errors, "; ".join(errors[:3]))
        page.wait_for_timeout(2500)
        page.screenshot(path=str(OUT / f"shell-{w}.png"))
        ctx.close()


def name(browser):
    """Keep desktop intact and the selected mobile Editorial pair readable and uncropped."""
    for locale in ["en", "vn"]:
        for w, h in SIZES:
            if locale == "vn" and w not in (1440, 1024, 390):
                continue
            ctx, page, _, _ = opened(browser, w, h, f"/{locale}/products/green-bee-propolis", reduced=True)
            page.evaluate("document.fonts.ready")
            m = page.evaluate("""bounds => {
              const h = document.querySelector('#product-name');
              const image = document.querySelector('[data-chapter=overview] img');
              const box = e => { const r=e.getBoundingClientRect(); return {l:r.left,r:r.right,t:r.top,b:r.bottom}; };
              const left = document.querySelector('[data-name-left]');
              const right = document.querySelector('[data-name-right]');
              const ir=image.getBoundingClientRect();
              const product={l:ir.left+ir.width*bounds[0],t:ir.top+ir.height*bounds[1],r:ir.left+ir.width*bounds[2],b:ir.top+ir.height*bounds[3]};
              return {left:box(left), right:box(right), mobile:box(document.querySelector('[data-mobile-name]')),
                stand:box(image.parentElement),product,bottle:box(image),font:getComputedStyle(h).fontFamily,weight:getComputedStyle(h).fontWeight};
            }""", BOTTLE_BOUNDS)
            tag = f"name {locale} {w}x{h}"
            title_boxes = [m["left"],m["right"]] if w >= 960 else [m["mobile"]]
            check(f"{tag}: title fits the window", all(15 <= r["l"] and r["r"] <= w-15 for r in title_boxes))
            check(f"{tag}: title font loaded", "Switzer" in m["font"] and int(m["weight"]) >= 700 and page.evaluate("document.fonts.check('750 64px Switzer')"))
            left, right, b = m["left"], m["right"], m["bottle"]
            # The transparent margins of the PNG are part of the desktop title's spacing.
            glass = m["product"]
            clear = left["r"] + 12 <= glass["l"] and glass["r"] + 12 <= right["l"] if w >= 960 else m["mobile"]["r"] <= glass["l"]
            check(f"{tag}: desktop composition or selected mobile pair stays clear", clear, str(m))
            centered = abs((b["l"]+b["r"])/2-w/2) <= 1 if w >= 960 else abs((m["product"]["l"]+m["product"]["r"]-m["stand"]["l"]-m["stand"]["r"])/2) <= 3
            check(f"{tag}: bottle centered in its approved placement", centered)
            product, stand = m["product"], m["stand"]
            whole = product["l"] >= max(0,stand["l"]) and product["r"] <= min(w,stand["r"]) and product["t"] >= stand["t"]-1 and product["b"] <= stand["b"]+1
            check(f"{tag}: actual bottle stays whole inside its visible frame", whole)
            if locale == "en" and w in (360,390):
                button = page.locator('[data-chapter=overview] button').bounding_box()
                check(f"{tag}: full purchase button on the first screen", button["y"]+button["height"] <= h)
                story = page.locator('[data-mobile-story]').bounding_box()
                check(f"{tag}: longer explanation follows the purchase controls", story["y"] >= button["y"]+button["height"])
                # November 28, 2026: the scientists' credit closes the purchase controls.
                credit = page.locator('[data-opening-credit]').bounding_box()
                check(f"{tag}: the scientists' credit between the button and the longer explanation",
                      credit is not None and button["y"]+button["height"] <= credit["y"] and credit["y"]+credit["height"] <= story["y"])
            if locale == "en" and w in (1440, 390):
                nav = page.get_by_role("navigation", name="Green Bee Propolis", exact=True)
                check(f"{tag}: four chapter links", nav.get_by_role("link").count() == 4)
                link = nav.get_by_role("link").nth(1)
                link.focus()
                page.keyboard.press("Enter")
                page.wait_for_timeout(1000)
                top = page.locator("#chapter-inside-title").bounding_box()["y"]
                bottom = page.locator("header").bounding_box()
                check(f"{tag}: keyboard chapter link lands below the header", bottom["y"] + bottom["height"] <= top < h - 60, f"{top:.0f}px")
                page.locator('[data-chapter=overview] button').click()
                check(f"{tag}: checkout remains an honest preview", page.get_by_text("Our online shop opens soon. Until then, call us at 800-919-2089 and we’ll help.", exact=True).is_visible())
            card = page.locator('[data-purchase-card]')
            check(f"{tag}: original One bottle card restored", card.count() == 1 and card.locator('img[src*="capsule-v3.webp"]').count() == 1)
            check(f"{tag}: refund promise badge restored", card.locator('[data-purchase-promise] svg').count() == 1)
            checkout = page.locator('[data-chapter=overview] button')
            check(f"{tag}: centered Add to cart without arrow", checkout.locator('svg,span').count() == 0 and checkout.evaluate("e=>getComputedStyle(e).textAlign") == "center")
            ctx.close()


EXPECT = [
    "Why green propolis",
    "Gathered by bees, from one Brazilian shrub.",
    "Bees make propolis from the resin they gather from plants. They line their hive with it and seal its cracks.",
    "Inside every capsule, one main ingredient.",
    "Green propolis extract",
    "Amount per serving of 1 capsule, as printed on the Green Bee Propolis label.",
    "Also on the label",
    "Rice flour, silicon dioxide and magnesium stearate",
    "Vegetarian: hypromellose, titanium dioxide and yellow iron oxide",
    "Non-GMO and gluten free",
    "U.S.A., with propolis from Brazil",
    "bees snip it from the shoot tips of one shrub, alecrim-do-campo,",
    # November 27, 2026: "Why green propolis" says why it is green and how it differs.
    "In Europe, that resin comes mostly from poplar buds.",
    "The tips they take are young and still green, which is why this propolis is green.",
    "a plant compound green propolis is known for.",
    "Seven studies, in plain words.",
    "These studies are about propolis, not the finished product.",
    "One bottle, two months.",
    "Take 1 capsule a day, or as your healthcare professional advises.",
    "Store in a cool, dry place.",
    "Take 1 capsule a day.",
    "45 days to decide. Not right for you? Send it back for a refund.",
    "Developed under the direction and guidance of Dr.",
    "I’m allergic to bee products. Can I take it?",
    "These statements have not been evaluated by the Food and Drug Administration.",
]


def chapters(browser):
    ctx, page, _, _ = opened(browser, 1440, 900, reduced=True)
    found = page.evaluate("() => [...document.querySelectorAll('[data-chapter]')].map(c => c.dataset.chapter)")
    check("chapters: in order, no people", found == CHAPTERS, ", ".join(found))
    check("chapters: no painted or typed sum", page.locator("[data-sum]").count() == 0)
    srcs = page.evaluate(
        """(ids) => ids.map(id => { const i = document.querySelector(`[data-chapter="${id}"] figure[data-picture] img`);
             return i ? decodeURIComponent(i.currentSrc || i.src) : null; })""",
        PAINTED + ["buy"],
    )
    check("chapters: each its own painting", all(srcs) and len(set(srcs)) == len(srcs), "; ".join(s or "none" for s in srcs))
    check("chapters: Propolis's own paintings", all("green-bee-propolis/ink/" in s for s in srcs if s), "")
    check("chapters: 200 mg", page.locator('[data-chapter="inside"]').get_by_text("200").count() >= 1)
    page.evaluate("""() => { document.querySelector('[data-chapter="research"] button[aria-expanded="false"]')?.click();
                         document.querySelectorAll('main details').forEach(d => { d.open = true; }); }""")
    page.wait_for_timeout(300)
    # The FDA statement is in the site footer (every page since October 13), outside main.
    # The questions show one answer at a time: each is one click away, so pick each and read it.
    text = page.evaluate(
        """async () => { const answers = [];
             for (const b of document.querySelectorAll('#questions ol > li > h3 button')) {
               if (b.getAttribute('aria-expanded') !== 'true') b.click();
               await new Promise((r) => setTimeout(r, 60));
               answers.push(b.closest('li').querySelector('[role=region]').innerText); }
             return (document.body.innerText + ' ' + answers.join(' ')).replace(/\\s+/g, ' '); }"""
    )
    missing = [e for e in EXPECT if e not in text]
    check("chapters: the page's words", not missing, "; ".join(missing))
    # The paintings in colour (Mo, November 17-18, 2026: the same pictures in color, page by page):
    # the hive's two layers, the specimen and the mug are the colour takes, the questions v2 (four
    # of them since November 28, 2026).
    srcs = page.evaluate("""() => [...document.querySelectorAll('main img')].map((i) => decodeURIComponent(i.currentSrc || i.src).split('/').pop().split('&')[0])""")
    # The dish of raw propolis too since November 26, 2026 (its black ink rim was the page's last).
    colour = [n for n in ["hive-open-colour-v1.webp", "hive-gold-colour-v1.webp", "resin-colour-v1.webp", "specimen-colour-v1.webp", "mug-colour2-v1.webp"] if n not in srcs]
    check("chapters: the hive, the dish, the specimen and the mug in colour", not colour, "missing " + ", ".join(colour))
    qs = page.evaluate("""() => [...document.querySelectorAll('#questions img')].map((i) => decodeURIComponent(i.currentSrc || i.src).split('/').pop().split('&')[0])""")
    old_q = [q for q in qs if not q.endswith("-v2.webp")]
    check("chapters: the question paintings in colour", len(set(qs)) == 4 and not old_q, ", ".join(sorted(set(qs))))
    studies = page.locator("[data-study]").count()
    check("chapters: all seven studies", studies == 7, f"{studies}")
    # November 26, 2026: one ingredient, so the heading counts its studies instead of saying "the
    # ingredients"; the count is typed in the product's data, so it is held to the list here.
    title = " ".join(page.locator("#chapter-research-title").inner_text().split())
    words = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
    check("chapters: the research heading counts the studies shown", studies < 10 and title.startswith(words[studies] + " studies"), title)
    check("chapters: no 'the ingredients' on a one-ingredient page", "the ingredients" not in title, title)
    # The label's other lines as one card under the ingredient (no loose grey sentence).
    card = page.locator('[data-chapter="inside"] [data-label-card]')
    rows = card.locator("dt").all_inner_texts() if card.count() == 1 else []
    check("chapters: the label card's four lines", rows == ["Other ingredients", "Capsule", "Dietary", "Made in"], ", ".join(rows))
    check("chapters: no loose 'Other ingredients:' sentence", "Other ingredients: rice flour" not in text)
    said = card.inner_text() if card.count() == 1 else ""
    check("chapters: the card leaves out the label's vegan and no-artificial-color marks", bool(said) and not any(w in said.lower() for w in ["vegan", "artificial", "natural"]), said[:80])
    # November 27, 2026 (an outside review): the heading over that card does not say "one
    # ingredient"; the ingredient's line does not turn the Why chapter's last line round; the
    # opening card's "a day" cannot be read as a price; a trial's amount stands beside the capsule's.
    heading = " ".join(page.locator("#chapter-inside-title").inner_text().split())
    check("chapters: 'one main ingredient' over the other ingredients", heading == "Inside every capsule, one main ingredient.", heading)
    inside = page.locator('[data-chapter="inside"]').inner_text()
    check("chapters: artepillin C is not said again under the ingredient", "artepillin" not in inside.lower(), "")
    daily_line = page.locator('[data-chapter="overview"] [class*="bottleCardDaily"]')
    said = " ".join(daily_line.inner_text().split()) if daily_line.count() == 1 else ""
    check("chapters: the card says '1 capsule a day', not '1 a day' under the price", said == "1 capsule a day", said)
    notes = page.evaluate("() => [...document.querySelectorAll('[data-study]')].map((s) => s.textContent)")
    dosed = [n for n in notes if "mg of Brazilian green propolis a day" in n]
    check("chapters: a trial's amount stands beside one capsule's 200 mg", len(dosed) == 2 and all("capsule holds 200 mg" in n for n in dosed), f"{len(dosed)} of {len(notes)}")
    # How to take it: what a day costs is worked out from the price the buy chapter shows.
    price = page.evaluate("""() => { const d = [...document.querySelectorAll('[data-chapter="buy"] dl div')].find((r) => r.querySelector('dt').textContent.trim() === 'Price');
                                 return d ? d.querySelector('dd').textContent.trim() : null; }""")
    cost = page.locator('[data-chapter="daily"] [data-day-cost] dt')
    shown = cost.inner_text().strip() if cost.count() == 1 else None
    # The price row also says the day's cost since the same day ("$36 · 60¢ a day").
    dollars = re.match(r"\$(\d+(?:\.\d+)?)", price or "")
    cents = round(float(dollars.group(1)) * 100 / 60) if dollars else None
    price = dollars.group(0) if dollars else None
    beside = page.locator('[data-chapter="buy"] [data-buy-day-cost]')
    check("chapters: the day's cost beside the price at the last button", beside.count() == 1 and f"{cents}\u00a2 a day" in beside.inner_text(), beside.inner_text() if beside.count() else "")
    check("chapters: the day's cost is the shown price over 60 days", shown == f"{cents}\u00a2", f"{shown} for {price}")
    line = page.locator('[data-chapter="daily"] [data-day-cost] dd')
    check("chapters: the day's cost names its price", line.count() == 1 and price is not None and price in line.inner_text(), line.inner_text() if line.count() else "")
    # The promise again at the last Add to cart: after the button, before the credit.
    order = page.evaluate("""() => { const w = document.querySelector('[data-chapter="buy"] [data-words]');
                                 const kids = [...w.children]; const at = (s) => kids.findIndex((k) => k.matches(s));
                                 return [at('dl'), at('[data-buy-promise]'), kids.length - 1]; }""")
    check("chapters: the promise under the last Add to cart, over the credit", order[0] >= 0 and order[0] < order[1] < order[2], str(order))
    # The questions open on an answer the page has not already given (the bee allergy), not on
    # "Take 1 capsule a day", which the daily chapter and the buy row say just above.
    first = page.evaluate("() => document.querySelector('#questions ol > li > h3 button')?.textContent.trim()")
    check("chapters: the questions open on the bee allergy", bool(first) and "allergic to bee products" in first, str(first))
    # November 28, 2026 (Mo: "Your picks"): four questions. The two that only repeated the opening
    # card, "How to take it" and the buy row are gone.
    asked = page.evaluate("() => [...document.querySelectorAll('#questions ol > li > h3 button')].map((b) => b.textContent.trim())")
    check("chapters: four questions, none repeats the page",
          len(asked) == 4 and not any("How do I take" in q or "How long does one bottle" in q for q in asked), "; ".join(asked))
    # The same day (Mo: "Yes"): the clinical-trial answer starts with a plain "No", as on Nature
    # Calm and Turmerific. The question asks yes or no.
    trial = page.evaluate("""async () => { const b = [...document.querySelectorAll('#questions ol > li > h3 button')].find((x) => x.textContent.includes('clinical trial'));
                                       if (!b) return null; if (b.getAttribute('aria-expanded') !== 'true') b.click();
                                       await new Promise((r) => setTimeout(r, 120));
                                       return b.closest('li').querySelector('[role=region]').innerText.trim(); }""")
    check("chapters: the clinical-trial answer starts with a plain No",
          (trial or "").startswith("No. The research we share is about propolis"), str(trial)[:80])
    # The same day: the scientists' credit by the first Add to cart too, right after the refund
    # line, in ink (the refund line is grey), on no more than two lines.
    credit = page.evaluate("""() => { const c = document.querySelector('[data-chapter="overview"] [data-opening-credit]');
                                  if (!c) return null;
                                  const prev = c.previousElementSibling; const range = document.createRange(); range.selectNodeContents(c);
                                  const tops = new Set([...range.getClientRects()].map((r) => Math.round(r.top)));
                                  const title = document.querySelector('#chapter-inside-title');
                                  return { text: c.textContent, after: prev ? prev.textContent : '', lines: tops.size,
                                           color: getComputedStyle(c).color, grey: prev ? getComputedStyle(prev).color : '',
                                           ink: title ? getComputedStyle(title).color : '', size: parseFloat(getComputedStyle(c).fontSize) }; }""")
    check("chapters: the scientists' credit under the first Add to cart's refund line",
          bool(credit) and "Dr. Jiankang Liu and Dr. Iris Wang" in credit["text"] and "Send it back" in credit["after"], str(credit))
    check("chapters: that credit in ink, 15px or more, on at most two lines",
          bool(credit) and credit["color"] == credit["ink"] and credit["color"] != credit["grey"] and credit["size"] >= 15 and credit["lines"] <= 2, str(credit))
    # Each citation stays on one line (no "Park et" / "al. 2004.").
    source = page.evaluate("""() => { const p = [...document.querySelectorAll('[data-chapter="why"] p')].find((e) => e.textContent.trim().startsWith('Sources:'));
                                  return p ? p.textContent : null; }""")
    check("chapters: no citation can break inside", bool(source) and "et\u00a0al.\u00a0" in source and "et al." not in source, str(source)[:80])
    # Why it is green has its source in that line (Salatino et al. 2005).
    check("chapters: the green's source is named", bool(source) and "Salatino et\u00a0al.\u00a02005" in source, str(source)[:120])
    # The index row: each arrow stands nearer its own label than the next chapter's number.
    arrows = page.evaluate("""() => [...document.querySelectorAll('nav[aria-label="Green Bee Propolis"] a')].map((a, i, all) => {
                                  const kids = [...a.children].map((c) => c.getBoundingClientRect());
                                  const next = all[i + 1] ? all[i + 1].getBoundingClientRect().left : null;
                                  return [Math.round(kids[2].left - kids[1].right), next === null ? null : Math.round(next - kids[2].right)]; })""")
    check("chapters: each index arrow beside its own label", bool(arrows) and all(own <= 24 and (to_next is None or to_next > own) for own, to_next in arrows), str(arrows))
    alts = page.evaluate("() => [...document.querySelectorAll('main figure img[alt]')].map(i => i.alt).filter(Boolean)")
    check("chapters: every painting described", len(alts) >= 5, "; ".join(a[:30] for a in alts))
    ctx.close()


SPREAD = """() => { const f = document.querySelector('[data-chapter="why"] figure[data-spread]');
  const lit = f && f.querySelector('img[data-lit]'); const gold = f && f.querySelector('[class*=litGold]');
  return f ? { light: f.dataset.light, spread: getComputedStyle(lit).getPropertyValue('--spread').trim(),
               bloom: f.querySelector('img:not([data-lit])').dataset.bloom,
               mask: getComputedStyle(lit).maskImage || getComputedStyle(lit).webkitMaskImage,
               glint: gold ? Number(getComputedStyle(gold).opacity) : null } : null; }"""


def spread(browser):
    ctx, page, _, _ = opened(browser, 1440, 900)
    first = page.evaluate(SPREAD)
    check("spread: the Why figure spreads its gold (not the lantern)", first is not None and page.locator("[data-lantern]").count() == 0)
    if first is None:
        ctx.close()
        return
    check("spread: off before the chapter is seen", first["light"] == "off" and first["spread"] == "-14%", str(first))
    check("spread: radial from the cracks' middle", "radial-gradient" in (first["mask"] or ""), (first["mask"] or "")[:80])
    bring(page, '[data-chapter="why"] figure', 120)
    seen = []
    for _ in range(14):
        page.wait_for_timeout(500)
        seen.append(page.evaluate(SPREAD))
    mids = [s["spread"] for s in seen if s["light"] == "on"]
    partial = [m for m in mids if m not in ("-14%", "115%")]
    check("spread: comes on once seen", seen[-1]["light"] == "on", str(seen[-1]))
    check("spread: passes through partly filled", len(partial) >= 2, ", ".join(mids[:8]))
    check("spread: ends filled", seen[-1]["spread"] == "115%", seen[-1]["spread"])
    # The glint fades in a breath and a half after the light comes on, over one breath.
    page.wait_for_timeout(3000)
    glint = page.evaluate(SPREAD)["glint"]
    check("spread: the gold's glint after the fill", glint == 1, str(glint))
    page.screenshot(path=str(OUT / "spread-1440.png"))
    ctx.close()
    for label, kwargs in [("reduced motion", {"reduced": True}), ("no script", {"js": False})]:
        ctx, page, _, _ = opened(browser, 1440, 900, **kwargs)
        page.locator('[data-chapter="why"] figure').scroll_into_view_if_needed()
        page.wait_for_timeout(300)
        state = page.evaluate(SPREAD) if kwargs.get("js", True) else None
        if state is not None:
            check(f"spread {label}: filled from the first paint", state["spread"] == "115%", str(state))
        else:
            shot = OUT / "spread-nojs.png"
            page.locator('[data-chapter="why"] figure').screenshot(path=str(shot))
            img = Image.open(shot).convert("RGB").convert("HSV")
            sat = img.tobytes()[1::3]
            gold = sum(1 for s in sat if s > 90) / len(sat)
            check(f"spread {label}: the gold shows", gold > 0.002, f"{gold:.4f} of pixels gold")
        ctx.close()


# Land in the opening painting: green or earth (green or red well above blue), never the pale warm sky
# over the hills, and not near-white paper.
OPENING_JS = """() => {
  const q = s => document.querySelector(s);
  const sec = q('[data-chapter=overview]');
  const paint = q('[data-opening-painting]');
  const front = q('[data-opening-front]');
  const bottle = sec.querySelector('img[src*="green-bee-propolis.png"]');
  const rect = e => { const r = e.getBoundingClientRect(); return {l: r.left, t: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height}; };
  // The baseline of a line of the name: a zero-size inline-block set on it.
  const baseline = el => { const m = document.createElement('span'); m.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
    el.appendChild(m); const y = m.getBoundingClientRect().top; m.remove(); return y; };
  const wide = innerWidth >= 960;
  const lines = wide ? [q('[data-name-left]'), q('[data-name-right]').lastElementChild] : [q('[data-mobile-name]').lastElementChild];
  const words = lines.map(el => { const r = rect(el); return {l: r.l, r: r.r, base: baseline(el), size: parseFloat(getComputedStyle(el).fontSize)}; });
  // Read the painting's own pixels (same origin) where each line's letters stand, from 0.35 of
  // the letters' size over their baseline down to the baseline.
  const c = document.createElement('canvas'); c.width = paint.naturalWidth; c.height = paint.naturalHeight;
  const g = c.getContext('2d'); g.drawImage(paint, 0, 0);
  const pr = rect(paint); const kx = paint.naturalWidth / pr.w, ky = paint.naturalHeight / pr.h;
  const land = words.map(wd => {
    const x0 = Math.max(0, Math.round((wd.l - pr.l) * kx)), x1 = Math.min(c.width, Math.round((wd.r - pr.l) * kx));
    const y0 = Math.max(0, Math.round((wd.base - 0.35 * wd.size - pr.t) * ky)), y1 = Math.min(c.height, Math.round((wd.base - pr.t) * ky));
    if (x1 <= x0 || y1 <= y0) return 0;
    const d = g.getImageData(x0, y0, x1 - x0, y1 - y0).data; let n = 0, all = 0;
    for (let i = 0; i < d.length; i += 4) { all++; const [r, gr, b] = [d[i], d[i + 1], d[i + 2]]; if ((gr - b > 22 || r - b > 34) && Math.min(r, gr, b) < 215) n++; }
    return n / all;
  });
  const br = rect(bottle);
  const words2 = rect(sec.querySelector('h1 + div'));
  const ground = Number(getComputedStyle(sec).getPropertyValue('--paint-ground'));
  const end = Number(getComputedStyle(sec).getPropertyValue('--paint-end'));
  const sc = pr.h / Number(paint.getAttribute('height'));
  // The golden canopy occupies columns 908–978 of the original 1536px plate.
  const tree = [908, 978].map(x => pr.l + pr.w * x / Number(paint.getAttribute('width')));
  return {paint: pr, bottle: br, tree, loaded: paint.complete && paint.naturalWidth > 0, blend: getComputedStyle(paint).mixBlendMode,
    z: getComputedStyle(paint).zIndex, foot: br.t + br.h * 0.962, ground: pr.t + ground * sc, last: pr.t + end * sc,
    land, front: front ? {...rect(front), loaded: front.complete && front.naturalWidth > 0} : null, words: words2.t,
    scroll: document.documentElement.scrollWidth - innerWidth};
}"""


def opening(browser):
    """The quiet hills in option B, including narrow phones and wide desktops."""
    for w, h in [*SIZES, (320, 740), (2560, 1440)]:
        ctx, page, _, _ = opened(browser, w, h, reduced=True)
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(400)
        m = page.evaluate(OPENING_JS)
        tag = f"opening {w}x{h}"
        p = m["paint"]
        check(f"{tag}: the painting loads and multiplies behind the page", m["loaded"] and m["blend"] == "multiply" and m["z"] == "-1", f"{m['blend']} z {m['z']}")
        check(f"{tag}: it reaches both window edges and above the window's top", p["l"] <= 0 and p["r"] >= w and p["t"] < 0, f"{p['l']:.0f}..{p['r']:.0f}, top {p['t']:.0f}")
        check(f"{tag}: the bottle's foot stands on its ground row", abs(m["foot"] - m["ground"]) <= 1.5, f"foot {m['foot']:.1f}, ground {m['ground']:.1f}")
        check(f"{tag}: a strip of sky under the name (no land over its baselines)", all(f < 0.01 for f in m["land"]), ", ".join(f"{f:.3f}" for f in m["land"]))
        f = m["front"]
        br = m["bottle"]
        glass_left = br["l"] + br["w"] * BOTTLE_BOUNDS[0]
        glass_right = br["l"] + br["w"] * BOTTLE_BOUNDS[2]
        check(f"{tag}: the whole yellow canopy sits behind the glass", glass_left <= m["tree"][0] < m["tree"][1] <= glass_right)
        check(f"{tag}: the front ground lies on the bottle's foot", f is not None and f["loaded"] and f["t"] <= m["foot"] <= f["b"], str(f)[:120])
        check(f"{tag}: the words start under the last paint", m["words"] >= m["last"] + 8, f"words {m['words']:.0f}, last paint {m['last']:.0f}")
        check(f"{tag}: no sideways scroll", m["scroll"] <= 0, f"{m['scroll']}px")
        if w in (1440, 390):
            page.screenshot(path=str(OUT / f"opening-{w}.png"))
        ctx.close()


def multiply(browser):
    ctx, page, _, _ = opened(browser, 1440, 900, reduced=True)
    for chapter in PAINTED + ["buy"]:
        sel = f'[data-chapter="{chapter}"] figure[data-picture]'
        bring(page, sel, 160)
        page.wait_for_timeout(300)
        box = page.locator(sel).bounding_box()
        shot = OUT / f"multiply-{chapter}.png"
        page.screenshot(path=str(shot))
        img = Image.open(shot).convert("RGB")
        x, y = int(box["x"]), int(box["y"])
        inside, outside = patch(img, x + 2, y + 2), patch(img, max(0, x - 14), y + 2)
        diff = max(abs(a - b) for a, b in zip(inside, outside))
        check(f"multiply {chapter}: no box at its corner", diff <= 6, f"{inside} vs {outside}")
    ctx.close()


BUY = """() => { const f = document.querySelector('[data-chapter="buy"] figure[data-scene]');
  if (!f) return null;
  const stage = f.querySelector('[class*=sceneStage]'), fr = stage.getBoundingClientRect();
  const bottle = f.querySelector('img[class*=buyBottle]'), b = bottle.getBoundingClientRect();
  const front = f.querySelector('[data-scene-front]');
  return { src: decodeURIComponent(bottle.currentSrc || bottle.src), alt: bottle.alt,
           figure: [fr.left, fr.right, fr.top, fr.bottom], bottle: [b.left, b.right, b.top, b.bottom],
           front: front ? { blend: getComputedStyle(front).mixBlendMode, after: !!(bottle.compareDocumentPosition(front) & Node.DOCUMENT_POSITION_FOLLOWING),
                            hidden: front.getAttribute('aria-hidden') === 'true' && front.alt === '' } : null,
           caption: f.querySelector('figcaption')?.textContent.trim(),
           button: !!document.querySelector('[data-chapter="buy"] button') }; }"""


def front_only_on_bottle(page, m, tag):
    """The front layer changes the picture only over the bottle (it is cut to the bottle's shape):
    the stage drawn with and without it, every changed pixel inside the bottle's box."""
    import io

    fl, fr, ft, fb = m["figure"]
    clip = {"x": fl, "y": ft, "width": fr - fl, "height": fb - ft}
    with_front = Image.open(io.BytesIO(page.screenshot(clip=clip))).convert("RGB")
    page.evaluate("() => { document.querySelector('[data-scene-front]').style.visibility = 'hidden'; }")
    page.wait_for_timeout(200)
    without = Image.open(io.BytesIO(page.screenshot(clip=clip))).convert("RGB")
    page.evaluate("() => { document.querySelector('[data-scene-front]').style.visibility = ''; }")
    bl, br, bt, bb = m["bottle"]
    a, b = with_front.load(), without.load()
    outside = inside = 0
    for y in range(with_front.height):
        for x in range(with_front.width):
            if max(abs(c1 - c2) for c1, c2 in zip(a[x, y], b[x, y])) > 10:
                px, py = fl + x, ft + y
                if bl - 3 <= px <= br + 3 and bt - 3 <= py <= bb + 3:
                    inside += 1
                else:
                    outside += 1
    check(f"{tag}: the front layer touches only the bottle", outside == 0 and inside > 0, f"{inside} px on the bottle, {outside} beside it")


def buy(browser):
    for w, h in [(1440, 900), (1024, 768), (390, 844)]:
        ctx, page, _, _ = opened(browser, w, h, reduced=True)
        bring(page, '[data-chapter="buy"]', 100)
        page.wait_for_timeout(300)
        m = page.evaluate(BUY)
        tag = f"buy {w}x{h}"
        check(f"{tag}: a painted scene", m is not None)
        if m is None:
            ctx.close()
            continue
        check(f"{tag}: the real bottle photo", m["src"].split("?")[0].endswith("green-bee-propolis.png") or "green-bee-propolis.png" in m["src"], m["src"][:90])
        check(f"{tag}: the bottle named", "Green Bee Propolis" in m["alt"], m["alt"])
        fl, fr, ft, fb = m["figure"]
        bl, br, bt, bb = m["bottle"]
        centre = ((bl + br) / 2 - (fl + fr) / 2) / (fr - fl)
        check(f"{tag}: the bottle centred in the scene", abs(centre) < 0.02, f"{centre:+.3f}")
        check(f"{tag}: the bottle inside the scene", bt >= ft - 1 and bb <= fb + 1, f"bottle {bt:.0f}-{bb:.0f}, figure {ft:.0f}-{fb:.0f}")
        front = m["front"]
        check(f"{tag}: the front layer multiplies, over the bottle, unannounced", front is not None and front["blend"] == "multiply" and front["after"] and front["hidden"],
              str(front))
        front_only_on_bottle(page, m, tag)
        check(f"{tag}: captioned Illustration", m["caption"] == "Illustration", str(m["caption"]))
        check(f"{tag}: Add to cart", m["button"])
        page.locator('[data-chapter="buy"]').screenshot(path=str(OUT / f"buy-{w}.png"))
        ctx.close()


def bottle_size(browser):
    """The approved image keeps its natural proportions and stays uncropped at both placements."""
    for w, h in [(1440, 900), (1024, 768), (390, 844)]:
        ctx, page, _, _ = opened(browser, w, h, reduced=True)
        for chapter in ["overview", "buy"]:
            image = page.locator(f'[data-chapter="{chapter}"] img[src*="green-bee-propolis.png"]').first
            image.scroll_into_view_if_needed()
            image.evaluate("i => i.decode()")
            m = image.evaluate("""i => {const r=i.getBoundingClientRect(); return {w:r.width,h:r.height,nw:i.naturalWidth,nh:i.naturalHeight,l:r.left,r:r.right};}""")
            check(f"bottle {w} {chapter}: original proportions", abs(m["w"]/m["h"] - m["nw"]/m["nh"]) < 0.01)
            actual_left = m["l"] + m["w"]*BOTTLE_BOUNDS[0]
            actual_right = m["l"] + m["w"]*BOTTLE_BOUNDS[2]
            check(f"bottle {w} {chapter}: actual bottle fully within the page", actual_left >= 0 and actual_right <= w)
        ctx.close()


def layout(browser):
    for w, h in SIZES[1:]:
        ctx, page, _, _ = opened(browser, w, h, reduced=True)
        tag = f"layout {w}x{h}"
        wide = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
        check(f"{tag}: no sideways scroll", wide <= 0, f"{wide}px")
        bad = page.evaluate(
            """(two) => [...document.querySelectorAll('[data-chapter]:not([data-chapter="overview"])')].map(c => {
                 const f = c.querySelector('figure[data-picture]').getBoundingClientRect();
                 const t = c.querySelector('[data-words]').getBoundingClientRect();
                 const reverse = ['inside', 'daily'].includes(c.dataset.chapter);
                 const ok = two ? (reverse ? t.right <= f.left + 1 : f.right <= t.left + 1) : f.bottom <= t.top + 1;
                 return ok ? null : c.dataset.chapter; }).filter(Boolean)""",
            w >= 960,
        )
        check(f"{tag}: each painting {'alternates beside' if w >= 960 else 'sits above'} its words", not bad, ", ".join(bad))
        small = page.evaluate(
            """() => [...document.querySelectorAll('main p, main li, main dd, main dt, main td, main th, main figcaption')]
                 .filter(e => e.offsetParent && e.textContent.trim() && parseFloat(getComputedStyle(e).fontSize) < 15)
                 .map(e => e.textContent.trim().slice(0, 30))"""
        )
        check(f"{tag}: text 15px or larger", not small, "; ".join(small[:3]))
        ctx.close()


def deep_links(browser):
    for w, h in [(1440, 900), (390, 844)]:
        for chapter in CHAPTERS[1:]:
            ctx, page, _, _ = opened(browser, w, h, f"{PATH}#chapter-{chapter}", reduced=True)
            page.wait_for_timeout(400)
            top = page.evaluate(f"() => document.getElementById('chapter-{chapter}-title').getBoundingClientRect().top")
            bar = page.evaluate("() => document.querySelector('header').getBoundingClientRect().bottom")
            check(f"deep link {w} #{chapter}: heading under the bar, in the window", bar <= top <= h - 80, f"top {top:.0f}, bar {bar:.0f}")
            ctx.close()


# "One main ingredient" since November 27, 2026 (translations-propolis-round3.cjs, drafts).
NEW = {
    "kr": "캡슐 하나에 주성분 하나.",
    "jp": "1カプセルに、主成分はひとつ。",
    "cns": "每粒胶囊，只有一种主要成分。",
    "vn": "Mỗi viên nang, một thành phần chính.",
}
# November 26, 2026: the research heading (translations-propolis-superb.cjs, drafts).
NEW_RESEARCH = {
    "kr": "일곱 편의 연구, 쉬운 말로.",
    "jp": "7つの研究を、わかりやすい言葉で。",
    "cns": "七项研究，用平实的话讲。",
    "vn": "Bảy nghiên cứu, bằng lời giản dị.",
}


def languages(browser):
    for locale, heading in NEW.items():
        ctx, page, response, errors = opened(browser, 1440, 900, f"/{locale}/products/green-bee-propolis", reduced=True)
        tag = f"languages {locale}"
        check(f"{tag}: 200", response is not None and response.status == 200)
        check(f"{tag}: no console errors", not errors, "; ".join(errors[:2]))
        check(f"{tag}: the one-ingredient heading translated", page.locator("#chapter-inside-title").inner_text().strip() == heading,
              page.locator("#chapter-inside-title").inner_text().strip())
        research = "".join(page.locator("#chapter-research-title").inner_text().split())
        check(f"{tag}: the research heading translated", research == "".join(NEW_RESEARCH[locale].split()), research)
        left = page.evaluate("""() => [...document.querySelectorAll('[data-label-card] dt, [data-label-card] dd, [data-day-cost] dd, [data-chapter="daily"] [data-words] > p')]
                                  .map((e) => e.textContent.trim()).filter((t) => /^(Other ingredients|Capsule|Dietary|Made in|Rice flour|Vegetarian|Non-GMO and|A day|Store in|Take 1)/.test(t))""")
        check(f"{tag}: the label card and the daily lines translated", not left, "; ".join(left[:3]))
        english = page.evaluate("() => [...document.querySelectorAll('main figure img[alt]')].map(i => i.alt).filter(a => /painted in|bee flying/.test(a))")
        check(f"{tag}: the paintings described in {locale}", not english, "; ".join(english[:2]))
        # November 28, 2026: the scientists' credit has its translation (m1293), in the opening
        # and under the last Add to cart.
        credits = page.evaluate("""() => [document.querySelector('[data-chapter="overview"] [data-opening-credit]'),
                                          document.querySelector('[data-chapter="buy"] [data-words]')?.lastElementChild]
                                         .map((e) => (e ? e.textContent.replace(/\\u00a0/g, ' ').trim() : ''))""")
        check(f"{tag}: the scientists' credit translated, twice",
              len(credits) == 2 and all(c and "Iris Wang" in c and "Developed under" not in c for c in credits), "; ".join(credits))
        ctx.close()


def navigation(browser):
    """Native focus/auto-scroll must not leave the smooth-scroll clock behind the link target."""
    for w, h, touch in [(1440, 900, False), (390, 844, False), (390, 844, True)]:
        ctx, page, _, errors = opened(browser, w, h, touch=touch)
        page.wait_for_timeout(2200)
        nav = page.get_by_role("navigation", name="Green Bee Propolis", exact=True)
        for index, chapter in enumerate(["why", "inside", "research", "daily"]):
            link = nav.get_by_role("link").nth(index)
            link.focus()
            page.keyboard.press("Enter")
            page.wait_for_timeout(1800)
            target = page.locator(f"#chapter-{chapter}-title")
            top = target.bounding_box()["y"]
            header = page.locator("header").bounding_box()
            check(f"navigation {w} {chapter}: heading near the top, below the menu", header["y"] + header["height"] <= top <= h / 2, f"{top:.0f}px")
            check(f"navigation {w} {chapter}: focus and address follow the chapter", target.evaluate("e => e === document.activeElement") and page.url.endswith(f"#chapter-{chapter}"))
        check(f"navigation {w}: no page errors", not errors, str(errors))
        ctx.close()


SECTIONS = {
    "shell": shell,
    "name": name,
    "chapters": chapters,
    "spread": spread,
    "opening": opening,
    "multiply": multiply,
    "buy": buy,
    "size": bottle_size,
    "layout": layout,
    "deep_links": deep_links,
    "languages": languages,
    "navigation": navigation,
}

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for section, run in SECTIONS.items():
            if ONLY is None or section in ONLY:
                run(browser)
        browser.close()
    failed = [r for r in results if not r[1]]
    print(f"\n{len(results) - len(failed)}/{len(results)} passed")
    sys.exit(1 if failed else 0)
