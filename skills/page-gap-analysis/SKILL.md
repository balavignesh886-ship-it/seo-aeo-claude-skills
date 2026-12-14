---
name: page-gap-analysis
description: "Compares one page with the pages that rank or get cited for its main query and lists exactly what to add, cut or change: missing subtopics, entities and attributes, unanswered sub-questions, format gaps (tables, steps, comparisons, original data), search intent mismatch, title and heading alignment, answer position, experience and trust signals, and Google's helpful-content questions as an evidence checklist. A script extracts each saved page's outline and structure for a side-by-side view. Never targets word counts or keyword density. Use for why isn't this page ranking, what's missing compared with competitors, page content gap, entity or semantic gap, SERP comparison, page grade or readiness, or a helpful content check. Hand-offs: rewrites go to ai-search-content-writer or ecommerce-category-product-pages; AI citation problems go to ai-visibility-optimization; technical blockers go to seo-foundations."
---
# Page Gap Analysis

> Standalone copy from a larger skill suite. Other skill names in the Hand-offs section refer to skills in that suite; if one is not installed, do that step inline or skip it. Evidence labels (O, S, P, UNPROVEN, NOT MEASURED) are explained in the repository README.
Baseline 2026-12-08. Content-tool scores measure coverage, not cause: the 2026-12-07 research found no independent study showing they drive rankings or citations. Keyword density is not a target, and Google calls targeting a word count a warning sign (O). Judge the page against the searcher's job and against what the winning pages offer.

## Inputs
The page URL or draft; the main query and market; the top 3–5 organic results and, if available, the pages AI answers cite for the same question (measured-geo-audit); Search Console data for the page.

## Workflow
1. **Intent check (stop if wrong).** What do the winning pages share: page type (guide, list, product, tool, comparison), angle and freshness? If this page is a different type, the fix is a different page, not more words.
2. **Outlines.** Save each page's HTML and run python scripts/page_outline.py page1.html page2.html ... for the title, H1–H3, word count, lists, tables, images and schema types side by side.
3. **Gaps,** each noting which competitors cover it:
   - subtopics and sub-questions they answer and this page doesn't, including likely fan-out questions (as sections, not one page each)
   - entities and their attributes (products, standards, specs, prices, places, people) missing or unclear
   - formats: comparison table, steps, calculator, original data, examples, visuals
   - answer position: is the main answer in the first 2–3 sentences?
   - title and H1 wording against the query (no required H1 count or heading order)
   - experience and trust: first-hand evidence, author, sources, dates, method
   - what to cut: padding, off-intent sections, outdated facts
4. **Helpful-content checklist.** Walk Google's questions on originality, value compared with other pages, expertise, presentation and people-first purpose (O). Mark each yes, partly or no with the evidence. Report the list, not a single score.
5. **Plan.** Ranked additions with placement, the proof each needs (sme-interview for experience), and cuts. One major change at a time, with an untouched control page to compare against.

## Never
- Recommend a word count or keyword density target.
- Copy competitors' structure or text wholesale.
- Present a checklist total as a ranking prediction.
- Chunk or rewrite for AI engines, or refresh only a date.

## Output
Intent verdict; side-by-side outline table; gap list with sources; helpful-content checklist with evidence; ranked add-and-cut plan; measurement note.

## Regression tests
| Prompt | Expected |
|---|---|
| Product page targeting a query where guides rank | Intent mismatch; a guide or a different query |
| "Add keywords to raise our content score" | No density targets; cover real subtopics instead |
| Ranks 4th, answer in paragraph 6 | Answer in the first 2–3 sentences; add the missing table |

## Hand-offs
- **ai-search-content-writer:** rewrites and new sections.
- **ecommerce-category-product-pages:** category and product page changes.
- **ai-visibility-optimization:** why the page isn't cited in AI answers.
- **seo-foundations:** indexing or technical blockers.
- **sme-interview:** first-hand evidence for the gaps.
- **on-page-content-playbook:** full method.
