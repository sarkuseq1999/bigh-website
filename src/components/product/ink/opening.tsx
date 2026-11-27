"use client";

import Image from "next/image";
import type { CSSProperties, ReactNode } from "react";
import base from "@/components/ink/ink.module.css";
import { useCopy } from "@/i18n/use-copy";
import { formatPrice, priceOf } from "@/components/shop/shop";
import { AddToCart } from "../add-to-cart";
import type { ProductPage } from "../product-types";
import { anchorId, splitName } from "../template-chapters-model";
import { keepTogether } from "./ink-chapter";
import { isNuricell } from "./nuricell-layout";
import { ClearDay, clearDayVars } from "./nuricell-opening";
import { openingPainting, PaintedOpening, paintedVars } from "./painted-opening";
import styles from "./product-ink.module.css";

// The promise from the About page ("What you can count on"), shown as a badge: its catalogs end it
// with a full stop, which a badge drops.
const PROMISE = "45 days to decide.";
const REFUND = "Not right for you? Send it back for a refund.";

/** A dash stays with the words either side of it ("mitochondria—the"), so no line of the purpose
 *  starts with one; the words themselves are unchanged. */
function dashWithWord(text: string): ReactNode {
  const parts = text.split(/(\S+—\S+)/u);
  if (parts.length === 1) return text;
  return parts.map((part, i) =>
    i % 2 === 1 ? (
      <span key={i} className={styles.nowrap}>
        {part}
      </span>
    ) : (
      part
    ),
  );
}

const seal = (
  <svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false">
    <circle cx="10" cy="10" r="8.2" fill="none" stroke="currentColor" strokeWidth="1.6" />
    <path
      d="M6.2 10.3l2.5 2.5 5-5.4"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
    />
  </svg>
);

/**
 * Switzer's advance widths at the name's weight (650) and tracking (-0.045em), in ems, measured in
 * the browser on October 14, 2026. The opening was set for "Nuri" and "Cell" (1.76 and 1.60 ems);
 * a longer name ("Green Bee" 4.46) has to be set smaller to fit. Measured, not read from the page,
 * so the name is the right size from the first paint, with nothing moving once the page loads.
 */
// prettier-ignore
const EMS: Record<string, number> = {
  " ": 0.145, A: 0.655, B: 0.603, C: 0.649, D: 0.663, E: 0.541, F: 0.534, G: 0.669, H: 0.662,
  I: 0.231, J: 0.515, K: 0.622, L: 0.499, M: 0.842, N: 0.662, O: 0.712, P: 0.578, Q: 0.712,
  R: 0.598, S: 0.579, T: 0.584, U: 0.644, V: 0.655, W: 1.01, X: 0.627, Y: 0.589, Z: 0.577,
  a: 0.539, b: 0.546, c: 0.514, d: 0.546, e: 0.539, f: 0.266, g: 0.546, h: 0.544, i: 0.206,
  j: 0.206, k: 0.52, l: 0.206, m: 0.836, n: 0.544, o: 0.539, p: 0.546, q: 0.546, r: 0.356,
  s: 0.492, t: 0.298, u: 0.538, v: 0.517, w: 0.821, x: 0.509, y: 0.518, z: 0.481,
};
const ems = (text: string) => [...text].reduce((sum, c) => sum + (EMS[c] ?? 0.6), 0);

/** The word space between two halves set side by side on a phone, in ems (product-ink.module.css,
 *  `[data-lead] h1.name`). */
const PHONE_GAP = 0.18;

/** NuriCell's halves and bottle column, in name-sizes: the opening as approved (scale 1). */
const NURI = { half: 1.762, stand: 1.66 };

/**
 * How a name of these halves is set. The bottle stays exactly NuriCell's size (Mo, October 14:
 * "the bottle bigger, use NuriCell for reference"), and the name shrinks until its longer half fits
 * the column NuriCell's "Nuri" fills (the columns are equal), with 3% to spare: its scale against
 * NuriCell's size, and the bottle's column in the smaller name-sizes. On a phone, the size that
 * fits the column (84.6vw, with 3% to spare): the longer half for a two-word name, which stacks its
 * halves, the whole word for one that stays one word. NuriCell's own name needs none of it (null;
 * the small tolerance keeps it so whatever the sum's last digit).
 */
export function nameFit(first: string, second: string, spaced: boolean, gap = 0) {
  const half = Math.max(ems(first), ems(second));
  if (half <= NURI.half + 0.005) return null;
  const scale = NURI.half / (half * 1.03);
  const stand = NURI.stand / scale;
  // Two words that stay side by side on a phone ("OPC Formula", with a lead word) keep a word
  // space between them (`gap`, in ems; product-ink.module.css), which the line must fit too.
  const line = spaced ? half : ems(first) + ems(second) + gap;
  return { scale, stand, phone: 84.6 / (line * 1.03) };
}

/** The lockup's right lines against its left word, and how far each side may reach into the bottle
 *  photo's empty margins (in NuriCell name-sizes; the glass starts 0.4 in), and the gap between
 *  the left word and the stack on a phone (in left-word sizes). Chosen on the page (October 16; the
 *  stack from 0.62 to 0.72 at Mo's "a little bigger"). */
const LOCKUP = { right: 0.72, tuck: 0.2, phoneGap: 0.14 };

/**
 * How a lockup is set (Mo, October 16, 2026: "Green" large on the bottle's left, "Bee" over
 * "Propolis" on its right): the bottle stays NuriCell's size; the left word as large as its column
 * allows, reaching LOCKUP.tuck into the photo's empty margin beside the glass, with 3% to spare;
 * the stacked lines LOCKUP.right of it, smaller still if the longest would not fit its column. On a
 * phone, the word and the stack side by side over the bottle, as large as the column allows.
 */
export function lockupFit(left: string, right: readonly string[]) {
  const room = NURI.half + LOCKUP.tuck;
  const scale = room / (ems(left) * 1.03);
  const widest = Math.max(...right.map(ems));
  const ratio = Math.min(LOCKUP.right, room / (widest * scale * 1.03));
  const phone = 84.6 / ((ems(left) + LOCKUP.phoneGap + widest * ratio) * 1.03);
  return { scale, stand: NURI.stand / scale, ratio, tuck: LOCKUP.tuck, phone };
}

// Chapter 1: the giant name parts round the real bottle, centred on the letters, on bare paper (Mo,
// October 10: no eyebrow over the name, no ink pool under the bottle). Phones stack the name over
// the bottle. Under it (Mo, October 12-13, after Timeline's and Seed's buy boxes): under "Nuri" the
// headline in the title face and the purpose as a large lead (October 26, "C"), ending where Add
// to cart ends; under "Cell", the highlights either side of one ink line, a "One bottle" card with
// the supply and the About page's promise, a wide Add to cart and the refund line.
// NuriCell's bottle stands in a painting, "A clear day" (Mo picked A, November 10, 2026): the sky,
// the sea and the bluff behind the name and the bottle (nuricell-opening.tsx). Advanced OPC
// Formula's stands in a vineyard at harvest and Turmerific's in a turmeric field (Mo's picks,
// November 16, 2026; painted-opening.tsx).
export function Opening({ product }: { product: ProductPage }) {
  const copy = useCopy();
  const price = priceOf(product.slug);
  const lockup = product.nameLockup;
  const [first, second] = lockup
    ? [lockup.left, lockup.right.join(" ")]
    : (product.nameHalves ?? splitName(product.name));
  // A two-word name ("Green Bee Propolis") stacks its halves on a phone; one word ("NuriCell")
  // stays one word. A lockup keeps its own shape on a phone.
  const spaced = !lockup && product.name.startsWith(`${first} `);
  const stacked = lockup ? lockupFit(lockup.left, lockup.right) : null;
  // The lead word ("Advanced") is set as wide as the first half ("OPC"), so it sits over it like a
  // line of the same block; it adds only the phone's word space to the fit, which the halves set.
  const lead = lockup ? undefined : product.nameLead;
  const leadScale = lead ? Math.min(1, ems(first) / ems(lead)) : null;
  const fit = stacked ?? nameFit(first, second, spaced, lead ? PHONE_GAP : 0);
  const clearDay = isNuricell(product);
  const painting = openingPainting(product.slug);
  return (
    <section
      id={anchorId("overview")}
      className={styles.opening}
      data-chapter="overview"
      aria-labelledby="product-name"
      data-name-fit={fit ? "long" : undefined}
      data-name-lockup={lockup ? "" : undefined}
      data-spaced={spaced || undefined}
      data-lead={lead ? "" : undefined}
      style={
        fit || leadScale || clearDay || painting
          ? ({
              ...(clearDay ? clearDayVars : {}),
              ...(painting ? paintedVars(painting) : {}),
              ...(fit
                ? {
                    ["--name-scale" as string]: fit.scale.toFixed(4),
                    ["--stand-ratio" as string]: fit.stand.toFixed(3),
                    ["--phone-name" as string]: `${fit.phone.toFixed(2)}vw`,
                  }
                : {}),
              ...(stacked
                ? {
                    ["--stack-ratio" as string]: stacked.ratio.toFixed(3),
                    ["--tuck" as string]: stacked.tuck.toFixed(3),
                  }
                : {}),
              ...(leadScale ? { ["--lead-scale" as string]: leadScale.toFixed(4) } : {}),
            } as CSSProperties)
          : undefined
      }
    >
      <div className={base.wrap}>
        {/* The name as one word for assistive tech: the two visible halves sit in separate grid
            cells, which Chrome reads as "Nuri Cell". */}
        <h1 id="product-name" className={styles.name}>
          <span className={base.visuallyHidden}>{product.name}</span>
          <span className={styles.first} data-half="first" aria-hidden="true">
            {lead ? <span className={styles.lead}>{lead}</span> : null}
            {first}
          </span>
          <span className={styles.stand} aria-hidden="true">
            {clearDay ? <ClearDay /> : null}
            {painting ? <PaintedOpening art={painting} /> : null}
            {/* The largest picture on a phone or tablet (on a wide screen it is the menu bar's
                paper): loaded at once and first. Next 16's docs prefer loading="eager" with
                fetchPriority to `preload`, which they advise against when the largest picture
                changes with the window and alongside fetchPriority. */}
            <Image
              className={styles.bottle}
              src={product.bottle.src}
              alt=""
              width={product.bottle.width}
              height={product.bottle.height}
              sizes="(max-width: 959px) 64vw, 29vw"
              loading="eager"
              fetchPriority="high"
            />
          </span>
          <span className={styles.second} data-half="second" aria-hidden="true">
            {lockup
              ? lockup.right.map((line) => (
                  <span key={line} className={styles.stackLine}>
                    {line}
                  </span>
                ))
              : second}
          </span>
        </h1>
        <div className={styles.openingWords}>
          <div>
            <p className={styles.headline}>
              {product.headlineLines.map((line) => (
                <span key={line}>{copy(line)}</span>
              ))}
            </p>
            <p className={styles.text}>{dashWithWord(copy(product.purpose))}</p>
          </div>
          <div className={styles.openingBuy}>
            <div className={styles.buyMain}>
              <ul className={styles.highlights}>
                {product.highlights.map((item) => (
                  <li key={item}>{copy(item)}</li>
                ))}
              </ul>
              <div className={styles.bottleCard}>
                {product.ink?.supply ? (
                  <Image
                    className={styles.bottleCardPicture}
                    src={product.ink.supply.src}
                    alt=""
                    width={product.ink.supply.width}
                    height={product.ink.supply.height}
                    sizes="96px"
                  />
                ) : null}
                <p className={styles.bottleCardName}>{copy("One bottle")}</p>
                {price !== null ? (
                  <p className={styles.bottleCardPrice}>{formatPrice(price)}</p>
                ) : null}
                <p className={styles.bottleCardSupply}>
                  {keepTogether(copy(product.serving.supply))}
                </p>
                <p className={styles.bottleCardDaily}>
                  {product.serving.perDay
                    ? copy(product.serving.perDay)
                    : copy("{count} a day", { count: product.serving.capsules })}
                </p>
                <p className={styles.promise}>
                  {seal}
                  {copy(PROMISE).replace(/[.。]$/, "")}
                </p>
              </div>
              <AddToCart slug={product.slug} wide />
            </div>
            <p className={styles.refund}>{copy(REFUND)}</p>
          </div>
        </div>
      </div>
    </section>
  );
}
