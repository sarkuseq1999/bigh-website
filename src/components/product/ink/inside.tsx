"use client";

import { Fragment } from "react";
import base from "@/components/ink/ink.module.css";
import { useCopy } from "@/i18n/use-copy";
import type { InkProduct, ProductIngredient, ProductSynergy } from "../product-types";
import { WORDS } from "../template-chapters-model";
import { showsChapterLabels } from "./chapter-labels";
import groups from "./ingredient-groups.module.css";
import { InkChapter, InkFigure, titleId } from "./ink-chapter";
import { nuricellGold } from "./nuricell-gold";
import inside from "./nuricell-inside.module.css";
import { isNuricell } from "./nuricell-layout";
import { NuricellLeaf } from "./nuricell-leaf";
import { NuricellScenes } from "./nuricell-scenes";
import styles from "./product-ink.module.css";
import { OpcInside } from "./opc-inside";

// Chapter 3: the capsule open, its four heaps sized by amount, beside the ingredients (amount,
// name, what it does, the label's form when it differs) and how they work together. A
// single-ingredient formula (Green Bee Propolis) says so in the singular. NuriCell's (Mo picked 1A,
// October 26, 2026): no label over the heading (it said what the heading says), the amounts' "per
// serving of 3 capsules" right under the heading, its gold leaf moving (nuricell-leaf.tsx), the
// label's other lines as a card, and the pairs as scenes (nuricell-scenes.tsx), whose note at the
// chapter's end now also says what notes.science said.
export function Inside({ product, motion }: { product: InkProduct; motion: boolean }) {
  const copy = useCopy();
  if (product.slug === "advanced-opc") return <OpcInside product={product} />;
  const count = product.ingredients.length;
  const names = Object.fromEntries(product.ingredients.map((item) => [item.key, item.name]));
  const own = isNuricell(product);
  // NuriCell's picture is the painting without its leaf; the leaf is laid over it, and moves.
  const art = own
    ? { ...product.ink.inside, src: nuricellGold.capsule.ink.src, gold: undefined }
    : product.ink.inside;
  return (
    <InkChapter
      id="inside"
      picture={
        <InkFigure art={art} alt={product.ink.inside.alt}>
          {own ? <NuricellLeaf motion={motion} /> : null}
        </InkFigure>
      }
    >
      {showsChapterLabels(product) ? (
        <p className={`${base.label} ${styles.label}`}>{copy("What’s inside")}</p>
      ) : null}
      <h2 id={titleId("inside")} className={`${base.display} ${styles.heading}`}>
        {product.insideTitle
          ? copy(product.insideTitle)
          : count === 1
            ? copy("Inside every capsule, one ingredient.")
            : copy("Inside every capsule, {count} ingredients.", {
                count: copy(WORDS[count] ?? String(count)),
              })}
      </h2>
      {/* The rows are laid out as a grid (the amount beside the name, what it does under the
          name), which some browsers treat as the end of the table's meaning, so the table's parts
          name their own roles; NuriCell's table itself is laid out away (display: contents, its rows
          placed round the capsule: nuricell.module.css), so it names its role too. */}
      {product.ingredientGroups ? (
        <IngredientGroups product={product} />
      ) : (
        <table className={styles.ingredients} role="table">
          <caption className={`${base.caption} ${styles.tableNote}`}>
            {copy(product.notes.label)}
          </caption>
          <ColumnHeads />
          <tbody role="rowgroup">
            <IngredientRows items={product.ingredients} />
          </tbody>
        </table>
      )}
      {/* The label's other lines as a card: NuriCell's, and Green Bee Propolis's since November 26,
          2026 (three grey notes under its one ingredient read as loose ends). */}
      {product.labelCard ? (
        <div className={inside.labelCard} data-label-card="">
          <p className={inside.cardTitle}>{copy("Also on the label")}</p>
          <dl>
            {product.labelCard.map((line) => (
              <Fragment key={line.term}>
                <dt>{copy(line.term)}</dt>
                <dd>{copy(line.value)}</dd>
              </Fragment>
            ))}
          </dl>
        </div>
      ) : (
        <p className={styles.small}>{copy(product.otherIngredients)}</p>
      )}
      {own ? null : <p className={styles.small}>{copy(product.notes.science)}</p>}
      {product.synergy && own ? (
        <NuricellScenes synergy={product.synergy} names={names} motion={motion} />
      ) : product.synergy ? (
        <Synergy synergy={product.synergy} names={names} />
      ) : null}
    </InkChapter>
  );
}

/** The table's column names, for screen readers (the grid shows what each column is). */
function ColumnHeads() {
  const copy = useCopy();
  return (
    <thead className={base.visuallyHidden} role="rowgroup">
      <tr role="row">
        <th scope="col" role="columnheader">
          {copy("Per serving")}
        </th>
        <th scope="col" role="columnheader">
          {copy("Ingredient")}
        </th>
        <th scope="col" role="columnheader">
          {copy("About it")}
        </th>
      </tr>
    </thead>
  );
}

/** The label's "(as calcium ascorbate)" part of a form, when it has one. */
const AS_FORM = /\((as [^)]+)\)/;

/**
 * One row an ingredient. In a compact group (Nature Calm's vitamins and calcium, November 26,
 * 2026) a form the label gives as "Vitamin C (as calcium ascorbate)" is said after the name, "as
 * calcium ascorbate", in place of a third line that repeated the name ("On the label: Vitamin C
 * (as calcium ascorbate)"); every row says the same, in two lines in place of three.
 */
function IngredientRows({
  items,
  compact = false,
}: {
  items: ProductIngredient[];
  compact?: boolean;
}) {
  const copy = useCopy();
  return items.map((item) => {
    const as = compact ? AS_FORM.exec(item.form)?.[1] : undefined;
    return (
      <tr key={item.key} role="row">
        <td className={styles.amount} role="cell">
          {item.amount.toLocaleString("en-US")}
          <span className={styles.unit}> {item.unit}</span>
        </td>
        <th scope="row" role="rowheader" className={styles.ingredient}>
          {copy(item.name)}
          {as ? (
            <>
              {" "}
              <span className={groups.as}>{as}</span>
            </>
          ) : null}
        </th>
        <td className={styles.about} role="cell">
          {item.role ? <span className={styles.role}>{copy(item.role)}</span> : null}
          {item.form !== item.name && !as ? (
            <span className={styles.form}>
              {copy("On the label: {form}", { form: copy(item.form) })}
            </span>
          ) : null}
        </td>
      </tr>
    );
  });
}

/**
 * The ingredients in groups (Nature Calm, November 26, 2026): what the amounts are per, once, right
 * under the chapter's heading, then each group under its own small heading, one table each (named
 * by its heading). A compact group's rows are smaller, so the group before it leads; with a summary
 * the group names its ingredients in one line and its rows open under "Show their amounts" (a
 * <details>: no script needed, and closed it keeps the chapter about two screens on a computer).
 */
function IngredientGroups({ product }: { product: InkProduct }) {
  const copy = useCopy();
  const byKey = new Map(product.ingredients.map((item) => [item.key, item]));
  return (
    <div className={groups.groups} data-ingredient-groups="">
      <p className={groups.serving}>{copy(product.notes.label)}</p>
      {(product.ingredientGroups ?? []).map((group, index) => {
        const id = `${titleId("inside")}-group-${index + 1}`;
        const items = group.keys.flatMap((key) => byKey.get(key) ?? []);
        const table = (
          <table
            className={`${styles.ingredients} ${group.compact ? groups.compact : ""}`}
            role="table"
            aria-labelledby={id}
          >
            <ColumnHeads />
            <tbody role="rowgroup">
              <IngredientRows items={items} compact={group.compact} />
            </tbody>
          </table>
        );
        return (
          <section
            key={group.title}
            className={groups.group}
            aria-labelledby={id}
            data-ingredient-group={group.compact ? "compact" : "full"}
          >
            <h3 id={id} className={groups.title}>
              {copy(group.title)}
            </h3>
            {group.summary ? (
              <>
                <p className={groups.summary}>{copy(group.summary)}</p>
                <details className={groups.more} data-ingredient-more="">
                  <summary className={`${base.pill} ${base.pillGhost} ${groups.show}`}>
                    <span className={groups.whenClosed}>{copy("Show their amounts")}</span>
                    <span className={groups.whenOpen}>{copy("Hide their amounts")}</span>
                  </summary>
                  {table}
                </details>
              </>
            ) : (
              table
            )}
          </section>
        );
      })}
    </div>
  );
}

function Synergy({ synergy, names }: { synergy: ProductSynergy; names: Record<string, string> }) {
  const copy = useCopy();
  return (
    <div className={styles.synergy} data-synergy="">
      <h3 className={styles.subheading}>{copy(synergy.title)}</h3>
      <ul className={styles.pairs}>
        {synergy.links.map((link) => (
          <li key={link.title}>
            <p className={styles.pairOf}>
              {copy(names[link.from] ?? link.from)} + {copy(names[link.to] ?? link.to)}
            </p>
            <h4 className={styles.pairTitle}>{copy(link.title)}</h4>
            <p className={styles.pairLine}>{copy(link.line)}</p>
            {link.evidence ? <p className={styles.small}>{copy(link.evidence)}</p> : null}
          </li>
        ))}
      </ul>
      <p className={`${base.caption} ${styles.note}`}>{copy(synergy.note)}</p>
    </div>
  );
}
