"""QA for Turmerific's ink page (Mo, October 16, 2026; picks and paintings in
reference/ink-pages/turmerific/README.md). The template is NuriCell's (qa_nuricell_ink.py) with Green
Bee Propolis's additions (qa_propolis_ink.py); this checks what Turmerific brings: its one-word name
split round the bottle, the gold soaking into the paper, one ingredient, the painted 2 × 30 = 60,
the real bottle inside the painted turmeric plant.

Sections (all, or --only=a,b):
  shell       200 in the ink look, one h1 (Turmerific), the real bottle, no canvas, no console
              errors (1440x900, 390x844)
  name        1920 to 360: both halves inside the wrap; from 960px on one row clear of the bottle's
              glass, below it one word over the bottle; vi too
  field       the opening's painting, the turmeric field (Mo picked A, November 16, 2026), 2560 to
              360: drawn and multiplied behind the name, the window's width and up to its top, the
              bottle's foot on its ground with its own earth in front, the name over the land from
              960px, the words under the painting, no sideways scroll; without scripts too; Green
              Bee Propolis keeps its own opening
  chapters    overview, why, inside, research, daily, buy (no people); each its own painting;
              "In every serving, one main ingredient."; 1,000 mg; the painted sum; all six studies; the
              questions, with no liver answer yet (Mo's research); the paintings in colour. The
              launch pass (November 26, 2026): the label card, the research heading's number
              agreeing with the studies, the daily lead in ink, the 45 days under the last Add to
              cart, seven questions each with its own painting, the chapter lines on the heading's
              left edge (no leftover indent)
  soak        the gold waits, then soaks in layer by layer from the slice, the gold area growing;
              ends whole with its glint; reduced motion and no script: whole from the first paint
  multiply    every painting multiplies onto the paper with no box
  buy         the real bottle (turmerific.png) stands inside the scene, centred; the front layer
              multiplies over its foot and changes nothing beside it; captioned; Add to cart
  size        both bottles exactly NuriCell's size (1440, 1024, 390)
  layout      sizes 1536 to 360: no sideways scroll, painting on its own side of its words from 960px (alternating) and above
              them below, text 15px+
  deep_links  #chapter-<id> lands its heading under the menu bar
  languages   kr, jp, cns, vn: 200, no console errors, the new strings translated
Pictures: scripts/qa/out/turmerific-ink/.

usage: python -X utf8 scripts/qa/qa_turmerific_ink.py [base-url] [--only=shell,name,...]
"""

import io
import re
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
import stall_guard  # noqa: E402,F401  (ends a frozen run; see stall_guard.py)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
BASE = ARGS[0] if ARGS else "http://localhost:3054"
ONLY = next((a.split("=", 1)[1].split(",") for a in sys.argv[1:] if a.startswith("--only=")), None)
REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "scripts/qa/out/turmerific-ink"
OUT.mkdir(parents=True, exist_ok=True)
PATH = "/en/products/turmerific"
CHAPTERS = ["overview", "why", "inside", "research", "daily", "buy"]
PAINTED = ["why", "inside", "research", "daily"]
PREFETCH_CSS = re.compile(r"was preloaded using link preload but not used")
SIZES = [(1920, 1080), (1536, 864), (1440, 900), (1280, 800), (1024, 768), (960, 800), (900, 900), (768, 1024), (390, 844), (360, 780)]
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail else ""), flush=True)


def opened(browser, w, h, path=PATH, reduced=False, js=True):
    ctx = browser.new_context(
        viewport={"width": w, "height": h},
        reduced_motion="reduce" if reduced else "no-preference",
        java_script_enabled=js,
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


def gold_share(img):
    """The share of a picture's pixels that are clearly golden (saturated and warm)."""
    hsv = img.convert("RGB").convert("HSV")
    h, s, v = hsv.split()
    hb, sb, vb = h.tobytes(), s.tobytes(), v.tobytes()
    n = sum(1 for i in range(len(sb)) if sb[i] > 70 and vb[i] > 120 and 15 <= hb[i] <= 45)
    return n / len(sb)


def shell(browser):
    for w, h in [(1440, 900), (390, 844)]:
        ctx, page, response, errors = opened(browser, w, h)
        tag = f"shell {w}x{h}"
        check(f"{tag}: 200", response is not None and response.status == 200)
        check(f"{tag}: the ink look", page.locator('[data-look="ink"][data-page="products"]').count() == 1)
        check(f"{tag}: the ink page for Turmerific", page.locator('[data-product-ink="turmerific"]').count() == 1)
        check(f"{tag}: one h1", page.locator("h1").count() == 1)
        check(
            f"{tag}: the h1's accessible name is Turmerific",
            page.get_by_role("heading", level=1, name="Turmerific", exact=True).count() == 1,
        )
        check(f"{tag}: the real bottle in the opening", page.locator('[data-chapter="overview"] img[src*="turmerific.png"]').count() >= 1)
        check(f"{tag}: no canvas", page.locator("canvas").count() == 0)
        check(f"{tag}: no console errors", not errors, "; ".join(errors[:3]))
        page.wait_for_timeout(2500)
        page.screenshot(path=str(OUT / f"shell-{w}.png"))
        ctx.close()


NAME_BOXES = """() => {
  const h = document.querySelector('h1#product-name');
  const wrap = h.parentElement.getBoundingClientRect();
  const style = getComputedStyle(h.parentElement);
  const inner = [wrap.left + parseFloat(style.paddingLeft), wrap.right - parseFloat(style.paddingRight)];
  const box = (el) => { const r = el.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom }; };
  const first = h.querySelector('[class*=first]'), second = h.querySelector('[class*=second]');
  // The bottle photo itself: since November 16, 2026 the bottle's box also holds the field painting
  // and its front earth (painted-opening.tsx).
  const bottle = h.querySelector('[class*=stand] img[class*=bottle]');
  // The bottle's glass: the photo has a wide transparent margin (its visible part is about 52% of
  // its width, centred).
  const b = box(bottle), mid = (b.l + b.r) / 2, half = (b.r - b.l) * 0.52 / 2;
  return { inner, first: box(first), second: box(second), glass: { l: mid - half, r: mid + half, t: b.t, b: b.b } };
}"""


def name(browser):
    for locale in ["en", "vn"]:
        for w, h in SIZES:
            if locale == "vn" and w not in (1440, 1024, 390):
                continue
            ctx, page, _, _ = opened(browser, w, h, f"/{locale}/products/turmerific", reduced=True)
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(300)
            m = page.evaluate(NAME_BOXES)
            tag = f"name {locale} {w}x{h}"
            lo, hi = m["inner"]
            inside = m["first"]["l"] >= lo - 1 and m["second"]["r"] <= hi + 1 and m["first"]["r"] <= hi + 1 and m["second"]["l"] >= lo - 1
            check(f"{tag}: both halves inside the wrap", inside, f"wrap {lo:.0f}-{hi:.0f}, first {m['first']['l']:.0f}-{m['first']['r']:.0f}, second {m['second']['l']:.0f}-{m['second']['r']:.0f}")
            row = abs(m["first"]["t"] - m["second"]["t"]) < 2
            if w >= 960:
                clear = m["first"]["r"] <= m["glass"]["l"] + 1 and m["second"]["l"] >= m["glass"]["r"] - 1
                check(f"{tag}: one row, clear of the bottle's glass", row and clear,
                      f"first ends {m['first']['r']:.0f}, glass {m['glass']['l']:.0f}-{m['glass']['r']:.0f}, second starts {m['second']['l']:.0f}")
            else:
                # One word: "Turm" and "erific" touch on one row, over the bottle.
                joined = abs(m["second"]["l"] - m["first"]["r"]) < 3
                over = m["glass"]["t"] >= m["first"]["b"] - 30
                check(f"{tag}: one word over the bottle", row and joined and over,
                      f"first {m['first']['l']:.0f}-{m['first']['r']:.0f} top {m['first']['t']:.0f}, second {m['second']['l']:.0f} top {m['second']['t']:.0f}, bottle top {m['glass']['t']:.0f}")
            if locale == "en" and w in (1440, 1024, 390):
                page.screenshot(path=str(OUT / f"name-{w}.png"))
            ctx.close()


GONE = ['Why the form matters', 'What’s inside']

EXPECT = [
    "A golden compound.",
    "A hard one to absorb.",
    "Curcumin is the compound that gives turmeric its golden color.",
    "Longvida® carries curcumin in tiny particles of fat, designed to help your body absorb it.",
    "In every serving, one main ingredient.",
    "Longvida® curcumin",
    "Amount per serving of 2 capsules, as printed on the Turmerific label.",
    "Five of these studies gave people Longvida®, the curcumin extract in Turmerific",
    "One bottle, one to two months.",
    "Take 1 to 2 capsules a day, or as your healthcare professional advises.",
    "Developed under the direction and guidance of Dr.",
    "Is the 1,000 mg all curcumin?",
    "These statements have not been evaluated by the Food and Drug Administration.",
    # The launch pass (November 26, 2026).
    "Also on the label",
    "Rice flour, vegetable oil powder, sunflower lecithin",
    "Vegetarian: vegetable cellulose",
    "Non-GMO Project Verified",
    "Six studies, in plain words.",
    "400 mg of the Longvida curcumin preparation a day, or a placebo",
    "12 weeks of 2,000 mg of Longvida a day",
    "The 2015 trial, partly repeated",
    "45 days to decide. Not right for you? Send it back for a refund.",
    "Each capsule holds 500 mg of Longvida® curcumin extract.",
    "Where is Turmerific made?",
    "In California, by a GMP-certified manufacturer.",
    "No. The studies we share gave people Longvida®",
    "What if Turmerific isn’t right for me?",
    "You have 45 days to decide.",
    # Round two (November 27, 2026).
    "Two capsules make a full serving. At one a day, a bottle lasts two months.",
    "Each capsule holds 500 mg of Longvida® curcumin extract. Take 1 or 2 a day",
    # Round three (November 27, 2026, after a second outside review).
    "the label doesn’t say how much of it is curcumin. In the 2020 trial on this page, 400 mg of Longvida® held 80 mg of curcumin: about a fifth.",
    # The third review's polish (the final build, scored 8): the sources name both journals.
    "Gota and colleagues, J Agric Food Chem 2010.",
    "Less than one Turmerific capsule a day; a small study.",
    "The same preparation Turmerific uses, at less than one of its capsules a day",
    "Shown here beside the studies that found changes.",
]
# Gone since the launch pass: the grey notes the label card replaced, the heading for many
# ingredients, the line that called every study a Longvida study, the 2020 trial as a follow-up.
GONE_NOW = [
    "Other ingredients: rice flour",
    "This line describes the ingredient in general.",
    "The research on the ingredients",
    "These studies are about Longvida®",
    "A 12-week follow-up",
    # Round two: the heading that read as 1,000 mg a capsule, the sixth study behind a button.
    "Inside every capsule, one ingredient.",
    "Show all 6 studies",
    # Round three: the heading that held for 2 a day only, the second "on purpose".
    "One bottle, one month.",
    "Shown on purpose",
    "A second trial in older adults",
    "and say who took part",
]
NUMBER_WORDS = {"Five": 5, "Six": 6, "Seven": 7, "Eight": 8}


def chapters(browser):
    ctx, page, _, _ = opened(browser, 1440, 900, reduced=True)
    found = page.evaluate("() => [...document.querySelectorAll('[data-chapter]')].map(c => c.dataset.chapter)")
    check("chapters: in order, no people", found == CHAPTERS, ", ".join(found))
    srcs = page.evaluate(
        """(ids) => ids.map(id => { const i = document.querySelector(`[data-chapter="${id}"] figure[data-picture] img`);
             return i ? decodeURIComponent(i.currentSrc || i.src) : null; })""",
        PAINTED + ["buy"],
    )
    check("chapters: each its own painting", all(srcs) and len(set(srcs)) == len(srcs), "; ".join(s or "none" for s in srcs))
    check("chapters: Turmerific's own paintings", all("turmerific/ink/" in s for s in srcs if s), "")
    check("chapters: 1,000 mg", page.locator('[data-chapter="inside"]').get_by_text("1,000").count() >= 1)
    sum_kind = page.evaluate("() => document.querySelector('[data-sum]')?.dataset.sumKind ?? null")
    sum_src = page.evaluate("() => decodeURIComponent(document.querySelector('[data-sum] img')?.currentSrc ?? '')")
    check("chapters: the painted 2 × 30 = 60", sum_kind == "painted" and "turmerific/ink/sum" in sum_src, f"{sum_kind} {sum_src[:80]}")
    sum_text = page.evaluate("() => document.querySelector('[data-sum-text]')?.textContent.trim()")
    check("chapters: the sum read aloud", sum_text == "2 capsules a day for 30 days: 60 capsules in each bottle.", str(sum_text))
    page.evaluate("""() => { document.querySelector('[data-chapter="research"] button[aria-expanded="false"]')?.click();
                         document.querySelectorAll('main details').forEach(d => { d.open = true; }); }""")
    page.wait_for_timeout(300)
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
    # The paintings in colour (Mo, November 17, 2026: the same pictures in color, page by page): the
    # Why root's two layers and the notebook are the colour takes, the five questions v2.
    srcs = page.evaluate("""() => [...document.querySelectorAll('main img')].map((i) => decodeURIComponent(i.currentSrc || i.src).split('/').pop().split('&')[0])""")
    colour = [n for n in ["root-plain-colour-v1.webp", "root-gold-colour-v1.webp", "notebook-colour-v1.webp", "glass-colour-v1.webp"] if n not in srcs]
    check("chapters: the Why root, the notebook and the glass in colour", not colour, "missing " + ", ".join(colour))
    qs = page.evaluate("""() => [...document.querySelectorAll('#questions img')].map((i) => decodeURIComponent(i.currentSrc || i.src).split('/').pop().split('&')[0])""")
    old_q = [q for q in qs if not q.endswith("-v2.webp")]
    check("chapters: the question paintings in colour", len(set(qs)) == 7 and not old_q, ", ".join(sorted(set(qs))))
    # The launch pass (November 26, 2026).
    asked = page.locator("#questions ol > li > h3 button").count()
    check("launch: seven questions, each with its own painting", asked == 7 and len(set(qs)) == asked, f"{asked} questions, {len(set(qs))} paintings")
    new_q = [n for n in ["q-made-v2.webp", "q-refund-v2.webp"] if n not in qs]
    check("launch: the made-in and 45-days questions painted", not new_q, "missing " + ", ".join(new_q))
    card = page.evaluate("""() => { const c = document.querySelector('[data-chapter="inside"] [data-label-card]');
             return c ? [...c.querySelectorAll('dt')].map((d) => d.textContent.trim()) : null; }""")
    check("launch: the label card, three lines", card == ["Other ingredients", "Capsule", "Seal"], str(card))
    heading = page.locator("#chapter-research-title").inner_text().strip()
    first = heading.split()[0] if heading else ""
    check("launch: the research heading's number is the studies' count", NUMBER_WORDS.get(first) == page.locator("[data-study]").count(),
          f"{heading!r} vs {page.locator('[data-study]').count()} studies")
    promise = page.evaluate("""() => document.querySelector('[data-chapter="buy"] [data-buy-promise]')?.textContent.trim() ?? null""")
    check("launch: the 45 days under the last Add to cart", promise == "45 days to decide. Not right for you? Send it back for a refund.", str(promise))
    lead = page.evaluate("""() => { const p = document.querySelector('[data-chapter="daily"] p[class*="chapterLead"]');
             return p ? p.textContent.replace(/\\s+/g, ' ').trim() : null; }""")
    check("launch: the daily lead in ink", lead == "Two capsules make a full serving. At one a day, a bottle lasts two months.", str(lead))
    # The opening card gives the label's range ("2 a day" there read as another direction), and the
    # supply beside it keeps "60 vegetarian capsules" on one line on a desktop.
    per_day = page.evaluate("""() => document.querySelector('p[class*="bottleCardDaily"]')?.textContent.trim() ?? null""")
    check("launch: the opening card says 1 to 2 a day", per_day == "1 to 2 a day", str(per_day))
    supply_lines = page.evaluate("""() => { const p = document.querySelector('p[class*="bottleCardSupply"]');
             return p ? Math.round(p.getBoundingClientRect().height / parseFloat(getComputedStyle(p).lineHeight)) : null; }""")
    check("launch: the card's supply on two lines (1440)", supply_lines == 2, str(supply_lines))
    # Round two (November 27, 2026): every study in view under "Six studies", no button.
    shown = page.evaluate("""() => [...document.querySelectorAll('[data-study]')].filter(e => e.getBoundingClientRect().height > 0).length""")
    # No show/hide button at all (an earlier check may have opened the list, turning "Show all"
    # into "Show fewer"), and no study marked as an extra one.
    buttons = page.evaluate("""() => document.querySelectorAll('[data-chapter="research"] button').length""")
    extra = page.locator("[data-study][data-extra]").count()
    check("round two: all six studies in view, no Show all", shown == 6 and buttons == 0 and extra == 0,
          f"{shown} shown, {buttons} buttons, {extra} extra")
    sources = page.evaluate("""() => [...document.querySelectorAll('[data-chapter="why"] p')].map(p => p.textContent).find(t => t.startsWith('Sources')) ?? null""")
    check("round two: the journal kept whole", sources is not None and "J Med Chem" in sources, repr(sources))
    heading = page.evaluate("""() => document.querySelector('#chapter-inside-title')?.textContent.replace(/\\s+/g, ' ').trim() ?? null""")
    check("round two: the inside heading", heading == "In every serving, one main ingredient.", str(heading))
    # The why lines start on the heading's left edge (the 22px indent was a leftover).
    edges = page.evaluate("""() => { const h = document.querySelector('#chapter-why-title');
             const ps = [...document.querySelectorAll('[data-chapter="why"] p[class*="text"]')];
             const inner = (e) => e.getBoundingClientRect().left + parseFloat(getComputedStyle(e).paddingLeft);
             return { h: h.getBoundingClientRect().left, ps: ps.map(inner) }; }""")
    off = [round(x - edges["h"], 1) for x in edges["ps"]]
    check("launch: the why lines on the heading's edge", edges["ps"] and all(abs(o) <= 1 for o in off), f"offsets {off}")
    stale = [g for g in GONE_NOW if g in text]
    check("launch: the replaced lines are gone", not stale, "; ".join(stale))
    # No small label over a chapter's heading (Mo, November 16, 2026; NuriCell's since October 26):
    # each chapter starts with its heading; the buy chapter's line is the product's tagline.
    labels = page.evaluate("""() => [...document.querySelectorAll('[data-chapter]:not([data-chapter="overview"]):not([data-chapter="buy"]) [data-words] > p[class*="label"]')].map((p) => p.textContent.trim())""")
    check("chapters: no small label over the chapters' headings", not labels, "; ".join(labels))
    gone = [g for g in GONE if g in text]
    check("chapters: the old labels are gone", not gone, "; ".join(gone))
    main_text = page.evaluate("() => document.querySelector('main').innerText")
    # A whole word: "delivery" (the purpose's "delivery system") holds the letters too.
    check("chapters: no liver answer yet (Mo's research first)", not re.search(r"\bliver\b", main_text, re.I))
    studies = page.locator("[data-study]").count()
    check("chapters: all six studies", studies == 6, f"{studies}")
    alts = page.evaluate("() => [...document.querySelectorAll('main figure img[alt]')].map(i => i.alt).filter(Boolean)")
    check("chapters: every painting described", len(alts) >= 5, "; ".join(a[:30] for a in alts))
    ctx.close()


SOAK = """() => { const f = document.querySelector('[data-chapter="why"] figure[data-soak]');
  if (!f) return null;
  const lit = f.querySelector('img[data-lit]'), gold = f.querySelector('[class*=litGold]');
  const layers = [...f.querySelectorAll('img[data-soak-layer]')];
  const cs = (e) => getComputedStyle(e);
  return { light: f.dataset.light, bloom: f.querySelector('img:not([data-lit]):not([data-soak-layer])').dataset.bloom,
           lit: Number(cs(lit).opacity), layers: layers.map(l => Number(cs(l).opacity)),
           masks: layers.map(l => (cs(l).maskImage || cs(l).webkitMaskImage || '')),
           positions: layers.map(l => (cs(l).maskPosition || cs(l).webkitMaskPosition || '')),
           glint: gold ? Number(cs(gold).opacity) : null }; }"""


def soak(browser):
    ctx, page, _, _ = opened(browser, 1440, 900)
    first = page.evaluate(SOAK)
    check("soak: the Why figure soaks its gold in (not the lantern, not the spread)",
          first is not None and page.locator("[data-lantern], [data-spread]").count() == 0)
    if first is None:
        ctx.close()
        return
    check("soak: nine layers, each through the soak sprite", len(first["layers"]) == 9 and all("turmerific/ink/soak" in m for m in first["masks"]),
          f"{len(first['layers'])} layers; {first['masks'][:1]}")
    check("soak: each layer its own mask of the sprite", len(set(first["positions"])) == 9, "; ".join(first["positions"][:3]))
    check("soak: off before the chapter is seen", first["light"] == "off" and first["lit"] == 0 and max(first["layers"]) == 0, str(first["layers"]))
    bring(page, '[data-chapter="why"] figure', 120)
    fig = page.locator('[data-chapter="why"] figure [class*=body]').first
    seen, golds = [], []
    for _ in range(18):
        page.wait_for_timeout(400)
        state = page.evaluate(SOAK)
        seen.append(state)
        if state["light"] == "on":
            golds.append(gold_share(Image.open(io.BytesIO(fig.screenshot()))))
    check("soak: comes on once seen", seen[-1]["light"] == "on", str(seen[-1]["light"]))
    partial = [s for s in seen if s["light"] == "on" and 0 < sum(1 for o in s["layers"] if o > 0.99) < 9]
    check("soak: passes through partly soaked (some layers in, some still to come)", len(partial) >= 2, f"{len(partial)} samples")
    rising = len(golds) >= 4 and golds[-1] > golds[0] * 2 and all(b >= a - 0.004 for a, b in zip(golds, golds[1:]))
    check("soak: the gold area grows as it soaks in", rising, ", ".join(f"{g:.3f}" for g in golds[:10]))
    end = seen[-1]
    check("soak: ends whole", end["lit"] == 1 and min(end["layers"]) == 1, f"lit {end['lit']}, layers {end['layers']}")
    page.wait_for_timeout(2500)
    glint = page.evaluate(SOAK)["glint"]
    check("soak: the gold's glint after the soak", glint == 1, str(glint))
    page.screenshot(path=str(OUT / "soak-1440.png"))
    ctx.close()
    for label, kwargs in [("reduced motion", {"reduced": True}), ("no script", {"js": False})]:
        ctx, page, _, _ = opened(browser, 1440, 900, **kwargs)
        page.locator('[data-chapter="why"] figure').scroll_into_view_if_needed()
        page.wait_for_timeout(300)
        if kwargs.get("js", True):
            state = page.evaluate(SOAK)
            check(f"soak {label}: whole from the first paint", state["lit"] == 1, str(state["lit"]))
        shot = OUT / f"soak-{label.replace(' ', '-')}.png"
        page.locator('[data-chapter="why"] figure').screenshot(path=str(shot))
        share = gold_share(Image.open(shot))
        check(f"soak {label}: the gold shows", share > 0.05, f"{share:.3f} of pixels gold")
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
        check(f"{tag}: the real bottle photo", "turmerific.png" in m["src"], m["src"][:90])
        check(f"{tag}: the bottle named", "Turmerific" in m["alt"], m["alt"])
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


SIZE = """() => { const w = (s) => Math.round(document.querySelector(s)?.getBoundingClientRect().width ?? -1);
  return [w('[data-chapter=overview] img[class*=bottle]'), w('[data-chapter=buy] img[class*=buyBottle]')]; }"""


def bottle_size(browser):
    """Both bottles exactly NuriCell's size (Mo, October 14, for Propolis; October 16 for
    Turmerific: "both bottles as big as NuriCell's"), at a laptop, a tablet and a phone."""
    for w, h in [(1440, 900), (1024, 768), (390, 844)]:
        sizes = {}
        for slug in ["nuricell", "turmerific"]:
            ctx, page, _, _ = opened(browser, w, h, f"/en/products/{slug}", reduced=True)
            sizes[slug] = page.evaluate(SIZE)
            ctx.close()
        a, b = sizes["nuricell"], sizes["turmerific"]
        check(f"size {w}x{h}: the opening bottle as big as NuriCell's", abs(a[0] - b[0]) <= 2, f"{b[0]} vs {a[0]}")
        check(f"size {w}x{h}: the Buy bottle as big as NuriCell's", abs(a[1] - b[1]) <= 2, f"{b[1]} vs {a[1]}")


# From 960px the chapters alternate sides (November 18, 2026; AGENTS.md "Even rhythm"): these
# have their painting right of their words, the others left.
RIGHT_SIDE = ['inside', 'daily']


def layout(browser):
    for w, h in SIZES[1:]:
        ctx, page, _, _ = opened(browser, w, h, reduced=True)
        tag = f"layout {w}x{h}"
        wide = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
        check(f"{tag}: no sideways scroll", wide <= 0, f"{wide}px")
        bad = page.evaluate(
            """([two, right]) => [...document.querySelectorAll('[data-chapter]:not([data-chapter="overview"])')].map(c => {
                 const f = c.querySelector('figure[data-picture]').getBoundingClientRect();
                 const t = c.querySelector('[data-words]').getBoundingClientRect();
                 const ok = !two ? f.bottom <= t.top + 1
                   : right.includes(c.dataset.chapter) ? t.right <= f.left + 1 : f.right <= t.left + 1;
                 return ok ? null : c.dataset.chapter; }).filter(Boolean)""",
            [w >= 960, RIGHT_SIDE],
        )
        check(f"{tag}: each painting {'on its own side of' if w >= 960 else 'above'} its words", not bad, ", ".join(bad))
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


# "In every serving, one main ingredient." (m750, round two, November 27, 2026; draft translations).
NEW = {
    "kr": "1회분에 주성분 하나.",
    "jp": "1回分に、主成分はひとつ。",
    "cns": "每份用量，只有一种主要成分。",
    "vn": "Mỗi khẩu phần, một thành phần chính.",
}


def languages(browser):
    for locale, heading in NEW.items():
        ctx, page, response, errors = opened(browser, 1440, 900, f"/{locale}/products/turmerific", reduced=True)
        tag = f"languages {locale}"
        check(f"{tag}: 200", response is not None and response.status == 200)
        check(f"{tag}: no console errors", not errors, "; ".join(errors[:2]))
        check(f"{tag}: the one-ingredient heading translated", page.locator("#chapter-inside-title").inner_text().strip() == heading,
              page.locator("#chapter-inside-title").inner_text().strip())
        english = page.evaluate("() => [...document.querySelectorAll('main figure img[alt]')].map(i => i.alt).filter(a => /painted in|turmeric plant/.test(a))")
        check(f"{tag}: the paintings described in {locale}", not english, "; ".join(english[:2]))
        ctx.close()


FIELD = """() => {
  const sec = document.querySelector('[data-chapter="overview"]');
  const v = sec.querySelector('[data-opening-painting]');
  if (!v) return null;
  const css = getComputedStyle(sec);
  const num = (n) => parseFloat(css.getPropertyValue(n));
  const box = (el) => { const r = el.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom }; };
  const img = v.querySelector('picture img');
  const bottle = sec.querySelector('h1 img[class*=bottle]'), b = box(bottle), bh = b.b - b.t;
  const front = sec.querySelector('img[class*=paintingFront]');
  const second = sec.querySelector('h1 [class*=second]');
  const probe = document.createElement('span');
  Object.assign(probe.style, { display: 'inline-block', width: '0', height: '0', verticalAlign: 'baseline' });
  second.append(probe); const baseline = probe.getBoundingClientRect().top; probe.remove();
  const p = box(v), rows = num('--paint-rows');
  const at = (row) => p.t + (row / rows) * (p.b - p.t);
  return { src: decodeURIComponent(img.currentSrc || img.src), decoded: img.complete && img.naturalWidth > 1,
           blend: getComputedStyle(v).mixBlendMode, z: getComputedStyle(v).zIndex,
           painting: p, W: document.documentElement.clientWidth,
           sideways: document.documentElement.scrollWidth - document.documentElement.clientWidth,
           hills: at(num('--paint-hills')), ground: at(num('--paint-ground')), end: at(num('--paint-end')),
           foot: b.t + (1242 / 1278) * bh, bottleH: bh, glassMid: (b.l + b.r) / 2,
           front: front ? { ...box(front), z: getComputedStyle(front).zIndex, decoded: front.complete && front.naturalWidth > 1 } : null,
           baseline, size: parseFloat(getComputedStyle(sec.querySelector('h1')).fontSize),
           words: sec.querySelector('h1 + div').getBoundingClientRect().top };
}"""

FIELD_SIZES = [(2560, 1300), (1920, 1080), (1536, 864), (1440, 900), (1440, 700), (1280, 800), (1024, 768), (960, 800), (768, 1024), (390, 844), (360, 780)]


def field(browser):
    """The opening's turmeric field (Mo picked A, November 16, 2026; painted-opening.tsx, shared
    with Advanced OPC Formula's vineyard): one painting behind the name and the bottle,
    multiplied, the window's width and up to the window's top, the bottle's foot on its ground with
    the painting's own earth in front, the name over the land from 960px, the words on bare paper
    under the last of the painting."""
    for w, h in FIELD_SIZES:
        ctx, page, _, errors = opened(browser, w, h, reduced=True)
        page.wait_for_function("() => [...document.querySelectorAll('[data-chapter=\"overview\"] img')].every((i) => i.complete)")
        page.wait_for_timeout(300)
        m = page.evaluate(FIELD)
        tag = f"field {w}x{h}"
        if m is None:
            check(f"{tag}: the painting is there", False)
            ctx.close()
            continue
        wide = w >= 960
        want = "opening-field-v1" if wide else "opening-field-phone-v1"
        check(f"{tag}: the painting ({'whole' if wide else 'its closer middle'}) is drawn", m["decoded"] and want in m["src"], m["src"][-70:])
        check(f"{tag}: it multiplies behind the name and the bottle", m["blend"] == "multiply" and m["z"] == "-1", f"{m['blend']}, z {m['z']}")
        left, right = m["painting"]["l"], m["painting"]["r"]
        check(f"{tag}: it spans the window's width", left <= 0.5 and right >= m["W"] - 0.5, f"{left:.0f} to {right:.0f} of {m['W']}")
        check(f"{tag}: its sky reaches the window's top", m["painting"]["t"] <= 0, f"top {m['painting']['t']:.0f}")
        sink = (m["foot"] - m["ground"]) / m["bottleH"]
        check(f"{tag}: the bottle's foot stands on its ground", 0 <= sink <= 0.03, f"foot {sink * 100:.1f}% of the bottle under the ground")
        f = m["front"]
        check(f"{tag}: its own earth lies over the bottle's foot", f is not None and f["decoded"] and f["z"] == "1"
              and f["t"] < m["foot"] < f["b"] and f["l"] < m["glassMid"] < f["r"],
              f"earth {f['t']:.0f}-{f['b']:.0f}, foot {m['foot']:.0f}" if f else "no earth")
        if wide:
            # Where the painting is drawn at the name's size (wider than the window) the name's foot
            # rests over the hills with a strip of sky; where it is drawn as wide as the window (a
            # window wider than about 1600px, or a short one) it stands on the bottle's foot and its
            # land rises a little behind the name, but the name stays above the field (its baseline
            # in the upper half between the hills' row and the ground).
            at_name = m["painting"]["r"] - m["painting"]["l"] > m["W"] + 20
            if at_name:
                check(f"{tag}: the name's foot over the land (a strip of sky)", m["baseline"] <= m["hills"] - 0.05 * m["size"],
                      f"baseline {m['baseline']:.0f}, hills {m['hills']:.0f}")
            else:
                check(f"{tag}: the name above the field (the painting as wide as the window)",
                      m["baseline"] <= m["hills"] + 0.5 * (m["ground"] - m["hills"]),
                      f"baseline {m['baseline']:.0f}, hills {m['hills']:.0f}, ground {m['ground']:.0f}")
        check(f"{tag}: the words on bare paper under the painting", m["words"] >= m["end"] + 8, f"words {m['words']:.0f}, painting ends {m['end']:.0f}")
        check(f"{tag}: no sideways scroll", m["sideways"] <= 0, f"{m['sideways']}px")
        check(f"{tag}: no console errors", not errors, "; ".join(errors[:2]))
        if w in (1440, 390, 2560):
            page.screenshot(path=str(OUT / f"field-{w}x{h}.png"))
        ctx.close()
    # Without scripts the painting is there all the same (it is the page's markup, not a script's).
    for w, h in [(1440, 900), (390, 844)]:
        ctx, page, _, _ = opened(browser, w, h, js=False)
        page.wait_for_timeout(800)
        shown = page.evaluate("() => { const i = document.querySelector('[data-opening-painting] picture img'); return !!i && i.complete && i.naturalWidth > 1; }")
        check(f"field {w}x{h} no script: the painting is drawn", shown)
        ctx.close()
    # Green Bee Propolis keeps its own opening (Mo's approved lockup, its own painting since
    # November 18, 2026: qa_propolis_ink `opening`), never the shared painted opening.
    ctx, page, _, _ = opened(browser, 1440, 900, "/en/products/green-bee-propolis")
    check("field: Green Bee Propolis keeps its own opening", page.locator("[data-name-left]").count() == 1 and page.locator("h1 [data-half]").count() == 0 and page.locator("[data-opening-painting] picture").count() == 0)
    ctx.close()


def phone_inside(browser):
    # Round three (November 27, 2026): on a phone the one ingredient's amount sits over its name and
    # words, which use the full width (beside "1,000 mg" they had ten short lines).
    ctx, page, _, _ = opened(browser, 390, 844, reduced=True)
    boxes = page.evaluate("""() => { const r = (s) => { const e = document.querySelector(s); return e ? e.getBoundingClientRect() : null; };
             const a = r('[data-chapter="inside"] td[class*="amount"]'), n = r('[data-chapter="inside"] th[class*="ingredient"]'),
                   t = r('[data-chapter="inside"] td[class*="about"]'), h = r('#chapter-inside-title');
             return a && n && t && h ? { a: [a.left, a.bottom], n: [n.left, n.top], t: [t.left, t.width], h: [h.left, h.width] } : null; }""")
    ok = (boxes is not None and boxes["n"][1] >= boxes["a"][1] - 1 and abs(boxes["n"][0] - boxes["a"][0]) <= 1
          and abs(boxes["t"][0] - boxes["h"][0]) <= 1 and boxes["t"][1] >= boxes["h"][1] * 0.9)
    check("round three: phone, the amount over the name, the words full width", ok, str(boxes))
    title = page.locator("#chapter-daily-title").inner_text().replace(" ", " ").strip()
    check("round three: the daily heading", title == "One bottle, one to two months.", title)
    ctx.close()
    # The question open as the page opens is where it is made (the direction was said just above
    # it, in the buy chapter). A fresh page each width: other checks pick other questions.
    for w, h in [(1440, 900), (390, 844)]:
        ctx, page, _, _ = opened(browser, w, h, reduced=True)
        first_q = page.evaluate("""() => { const b = document.querySelector('#questions ol > li > h3 button');
                 return b ? [b.textContent.replace(/[+−-]\\s*$/, '').trim(), b.getAttribute('aria-expanded')] : null; }""")
        check(f"round three: {w}, the first question, open, is where it is made", first_q == ["Where is Turmerific made?", "true"], str(first_q))
        ctx.close()


SECTIONS = {
    "shell": shell,
    "phone_inside": phone_inside,
    "name": name,
    "field": field,
    "chapters": chapters,
    "soak": soak,
    "multiply": multiply,
    "buy": buy,
    "size": bottle_size,
    "layout": layout,
    "deep_links": deep_links,
    "languages": languages,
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
