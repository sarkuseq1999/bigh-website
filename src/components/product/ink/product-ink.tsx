"use client";

import { ProductPagesProvider } from "@/components/home/product-action";
import { SiteDialogs } from "@/components/ink/dialogs";
import { InkPage } from "@/components/ink/ink-page";
import type { InkProduct } from "../product-types";
import { After } from "./after";
import { Buy } from "./buy";
import { Daily } from "./daily";
import { Inside } from "./inside";
import natureCalmStyles from "./nature-calm.module.css";
import { isNuricell } from "./nuricell-layout";
import nuricellStyles from "./nuricell.module.css";
import { Opening } from "./opening";
import { openingPainting } from "./painted-opening";
import paintedStyles from "./painted-opening.module.css";
import { People } from "./people";
import styles from "./product-ink.module.css";
import { PropolisOpening } from "./propolis-opening";
import propolisStyles from "./propolis.module.css";
import { Research } from "./research";
import { Why } from "./why";

// The product page in Ink & Gold (NuriCell first, October 9, 2026; spec
// docs/superpowers/specs/2026-10-09-nuricell-ink-design.md; mockups
// reference/ink-pages/mockups/nuricell-ink/). The shared theme (paper, menu bar, crane footer,
// bloom); its own layout: seven chapters, each one painting beside its words, the lantern's light
// coming on in "Why it matters", then the questions, the other products and the notes. Every word
// of the product's data stays. Green Bee Propolis and NuriCell add their own stylesheets (NuriCell:
// each painting in its own place, October 19, 2026, nuricell-layout.ts).
export function ProductInkPage({ product }: { product: InkProduct }) {
  const isPropolis = product.slug === "green-bee-propolis";
  // Nature Calm adds its own few rules to the painted page (November 26, 2026).
  const natureCalm = product.slug === "nature-calm" ? ` ${natureCalmStyles.natureCalm}` : "";
  const own = isPropolis
    ? ` ${propolisStyles.propolis}`
    : isNuricell(product)
      ? ` ${nuricellStyles.nuricell}`
      : openingPainting(product.slug)
        ? ` ${paintedStyles.painted}${natureCalm}`
        : "";
  return (
    <InkPage current="products" className={`${styles.page}${own}`}>
      {(motion) => (
        <div data-product-ink={product.slug}>
          {isPropolis ? <PropolisOpening product={product} /> : <Opening product={product} />}
          <Why product={product} motion={motion} />
          <Inside product={product} motion={motion} />
          {product.studies.length > 0 ? <Research product={product} /> : null}
          {product.people.length > 0 ? <People product={product} /> : null}
          <Daily product={product} />
          <Buy product={product} />
          <After product={product} />
        </div>
      )}
    </InkPage>
  );
}

/** The ink page as the product route renders it: the shared header's sheets and the product links
 *  need the same providers as About (`pages`: product name → its page, read on the server). */
export function ProductInkRoute({
  product,
  pages,
}: {
  product: InkProduct;
  pages: Record<string, string>;
}) {
  return (
    <ProductPagesProvider pages={pages}>
      <SiteDialogs>
        <ProductInkPage product={product} />
      </SiteDialogs>
    </ProductPagesProvider>
  );
}
