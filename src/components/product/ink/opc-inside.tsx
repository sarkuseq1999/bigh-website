"use client";

import Image from "next/image";
import { Fragment } from "react";
import base from "@/components/ink/ink.module.css";
import { useCopy } from "@/i18n/use-copy";
import type { InkProduct } from "../product-types";
import { WORDS } from "../template-chapters-model";
import { InkChapter, titleId } from "./ink-chapter";
import styles from "./opc-inside.module.css";
import ink from "./product-ink.module.css";

const imageRoot = "/images/products/advanced-opc/ink/field-v1/";
const plates: Record<string, readonly [number, number]> = {
  "grape-seed": [253, 203],
  "pine-bark": [310, 271],
  "red-wine": [280, 285],
  bilberry: [257, 241],
  tea: [272, 246],
  citrus: [271, 261],
  noni: [280, 314],
  lutein: [284, 318],
  melilotus: [269, 336],
};
type Item = InkProduct["ingredients"][number];
const amount = (item: Item) => item.amount.toLocaleString("en-US") + " " + item.unit;

// The ingredients as a field guide (November 19, 2026): the nine plants on plates, then the
// vitamins and selenium as rows, then the label. Its launch pass (November 26, 2026) took off what
// broke the site's rules: the small typewriter line over the heading (Mo, November 16: no labels
// over product chapter headings), the "In this chapter" index, and a third bunch of grapes beside the
// heading (the Why chapter's and the red wine plate's grapes are a screen away); then, after an
// independent review, its type joined the site's (Switzer at 400 to 500, the chapters' heading
// style, figures and controls in ink, the studies' round toggle) and the label's other lines
// became rows on the chapter's hairlines.
export function OpcInside({ product }: { product: InkProduct }) {
  const copy = useCopy();
  const count = product.ingredients.length;
  const heading = copy("Inside every capsule, {count} ingredients.", {
    count: copy(WORDS[count] ?? String(count)),
  });
  const prefix = "Inside every capsule, ";
  return (
    <InkChapter id="inside" picture={null} className={styles.chapter}>
      <div className={styles.opener}>
        <h2 id={titleId("inside")} className={`${base.display} ${ink.heading} ${styles.heading}`}>
          {heading.startsWith(prefix) ? (
            <>
              <span>{prefix.trim()}</span>{" "}
              <span className={styles.gold}>{heading.slice(prefix.length)}</span>
            </>
          ) : (
            heading
          )}
        </h2>
        <p className={styles.intro}>{copy(product.notes.label)}</p>
      </div>
      <section className={styles.group} id="opc-botanicals" aria-labelledby="opc-botanicals-title">
        <h3 className={styles.groupHeading} id="opc-botanicals-title">
          <i aria-hidden="true">I.</i>
          {copy("Botanicals")}
        </h3>
        <ol className={styles.plates} role="list">
          {product.ingredients
            .filter((item) => Object.hasOwn(plates, item.key))
            .map((item) => {
              const [width, height] = plates[item.key];
              return (
                <li key={item.key} className={styles.plate}>
                  <div className={styles.stage}>
                    <Image
                      src={imageRoot + item.key + ".webp"}
                      alt=""
                      width={width}
                      height={height}
                      sizes="(max-width: 680px) 110px, 240px"
                    />
                  </div>
                  <div>
                    <h4 className={styles.itemName}>{copy(item.name)}</h4>
                    <p className={styles.amount}>{amount(item)}</p>
                    {item.role && <p className={styles.itemNote}>{copy(item.role)}</p>}
                  </div>
                </li>
              );
            })}
        </ol>
      </section>
      <section
        className={styles.group + " " + styles.nutrients}
        id="opc-nutrients"
        aria-labelledby="opc-nutrients-title"
      >
        <h3 className={styles.groupHeading} id="opc-nutrients-title">
          <i aria-hidden="true">II.</i>
          {copy("Vitamins & selenium")}
        </h3>
        <ol className={styles.vitamins} start={10} role="list">
          {product.ingredients
            .filter((item) => !Object.hasOwn(plates, item.key))
            .map((item) => (
              <li key={item.key} className={styles.vit}>
                <h4 className={styles.itemName}>{copy(item.name)}</h4>
                <p className={styles.amount}>{amount(item)}</p>
                {item.role && <p className={styles.itemNote}>{copy(item.role)}</p>}
              </li>
            ))}
        </ol>
        {/* Said once, under the lines it speaks of (under the card it read as if it spoke of the
            card, as on Green Bee Propolis). */}
        <p className={styles.small}>{copy(product.notes.science)}</p>
      </section>
      <section className={styles.label} id="opc-label" aria-label={copy("Label notes")}>
        <details className={styles.labelBlock}>
          <summary>
            {copy("Read the complete ingredient list")}
            <span className={ink.toggle} aria-hidden="true">
              +
            </span>
          </summary>
          <table className={styles.labelTable}>
            <caption>{copy(product.notes.label)}</caption>
            <thead>
              <tr>
                <th scope="col">{copy("Ingredient")}</th>
                <th scope="col">{copy("Per serving")}</th>
                <th scope="col">{copy("On the label")}</th>
              </tr>
            </thead>
            <tbody>
              {product.ingredients.map((item) => (
                <tr key={item.key}>
                  <th scope="row">{copy(item.name)}</th>
                  <td className={styles.qty}>{amount(item)}</td>
                  <td>{copy(item.form)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </details>
        {product.labelCard ? (
          <div className={styles.card} data-label-card="">
            <h3 className={styles.cardTitle}>{copy("Also on the label")}</h3>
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
      </section>
    </InkChapter>
  );
}
