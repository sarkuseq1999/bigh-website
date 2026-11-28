"use client";

import { useLocale } from "next-intl";
import { useId, useMemo, useState } from "react";
import base from "@/components/ink/ink.module.css";
import { useCopy } from "@/i18n/use-copy";
import type { InkProduct } from "../product-types";
import { byYear, WORDS } from "../template-chapters-model";
import { showsChapterLabels } from "./chapter-labels";
import { InkChapter, InkFigure, titleId } from "./ink-chapter";
import { isNuricell, nuricellSizes } from "./nuricell-layout";
import { NuricellResearch } from "./nuricell-research";
import styles from "./product-ink.module.css";

/** Studies shown before "Show all": the list stays about as tall as its painting. A button never
 *  hides a single study (Turmerific's six, November 27, 2026: "Six studies" over five rows, the
 *  sixth behind a button, read as a slip). */
const FIRST = 5;
const shownFirst = (count: number) => (count <= FIRST + 1 ? count : FIRST);

// Each study opens to its findings and a link to the paper.
export function Research({ product }: { product: InkProduct }) {
  // NuriCell's books are buttons and its studies plain questions (Mo picked A, October 26, 2026).
  if (isNuricell(product)) return <NuricellResearch product={product} />;
  return <TemplateResearch product={product} />;
}

function TemplateResearch({ product }: { product: InkProduct }) {
  const copy = useCopy();
  const locale = useLocale();
  const [all, setAll] = useState(false);
  const listId = useId();
  const studies = useMemo(() => byYear(product.studies), [product.studies]);
  const first = shownFirst(studies.length);
  return (
    <InkChapter
      id="research"
      picture={
        <InkFigure
          art={product.ink.research}
          alt={product.ink.research.alt}
          sizes={nuricellSizes(product, "research", product.ink.research)}
        />
      }
    >
      {showsChapterLabels(product) ? (
        <p className={`${base.label} ${styles.label}`}>{copy("The research")}</p>
      ) : null}
      <h2 id={titleId("research")} className={`${base.display} ${styles.heading}`}>
        {copy(product.researchTitle ?? "The research on the ingredients")}
      </h2>
      <p className={styles.small}>{copy(product.notes.research)}</p>
      <ul id={listId} className={styles.studies} data-studies="" data-all={all ? "" : undefined}>
        {studies.map((study, i) => (
          <li key={study.url} data-study="" data-extra={i >= first ? "" : undefined}>
            <details>
              <summary className={styles.summary}>
                <span className={styles.year}>{study.year}</span>
                <span>
                  <span className={styles.studyTitle}>{copy(study.title)}</span>
                  <span className={styles.meta}>
                    {copy(study.kind)}
                    <span className={styles.metaDot}> · </span>
                    <span className={styles.journal}>{study.journal}</span>
                  </span>
                </span>
                <span className={styles.toggle} aria-hidden="true">
                  +
                </span>
              </summary>
              <div className={styles.open}>
                <p className={styles.small}>{copy(study.note)}</p>
                <a
                  href={study.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className={base.textLink}
                >
                  {copy("Read the study")}
                  <span className={base.visuallyHidden}> {copy("(opens in a new tab)")}</span>
                </a>
              </div>
            </details>
          </li>
        ))}
      </ul>
      {studies.length > first ? (
        <button
          type="button"
          className={`${base.pill} ${base.pillGhost} ${styles.showAll}`}
          aria-expanded={all}
          aria-controls={listId}
          onClick={() => setAll((open) => !open)}
        >
          {copy(all ? "Show fewer studies" : "Show all {count} studies", {
            // In English, one to nine in words (AGENTS.md; November 26, 2026: "Show all 7 studies"
            // stood under "Seven studies..."); the other languages keep the figure.
            count: locale === "en" && studies.length < 10 ? WORDS[studies.length] : studies.length,
          })}
        </button>
      ) : null}
    </InkChapter>
  );
}
