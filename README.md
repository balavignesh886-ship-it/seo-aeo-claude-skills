# SEO, AEO and GEO skills for Claude

Six practical Claude skills for SEO, answer-engine (AEO) and AI-search (GEO) work. Each one has a working helper script or written test prompts, and the repo includes worked before-and-after examples on a fictional store.

[Portfolio](https://balavignesh886-ship-it.github.io/) · [Live Content Quality Grader demo](https://balavignesh886-ship-it.github.io/grader.html) · [LinkedIn](https://www.linkedin.com/in/balavignesh-r-656035242/) · [Ahrefs AEO certificate](https://ahrefs.com/academy/certificate/2b30f83476764c27be0371d754030654) · [GitHub profile](https://github.com/balavignesh886-ship-it)

## Who built this

**Balavignesh R** (Bala), SEO Analyst at Luname Marketing Solutions from December 2024 to December 2026, based in Vellore, Tamil Nadu, India. I ran SEO and content for e-commerce and B2B client sites (in Google Search Console, 206 refreshed blog posts at a 2026 Inc. 5000 client grew from 3,734 to 6,789 clicks, and AI-search clicks there grew 6.5x, from 1,012 to 6,587, last 6 months vs previous 6), and I hold the Ahrefs Academy *Certified Specialist in Ahrefs' Answer Engine Optimization* certification (earned 13 Dec 2026, valid to 13 Dec 2027). I'm open to remote SEO, AEO/GEO and content-writing work: [LinkedIn](https://www.linkedin.com/in/balavignesh-r-656035242/).

**How these were made (honest version):** these six skills come from a larger private Claude skill suite (now v10.19.0: 104 modular skills in four focused packs covering US B2B content writing, editorial and brand-voice QA, page, brief and audit grading, and SEO, AEO and GEO visibility, plus a custom Content Quality Grader) that I built with Claude from SEO and AEO course material. I design and direct the skills, choose what they must do and what they must refuse to do, and fact-check them. Claude does the drafting. They are not a product and not independently audited. Everything below says what is and is not proven.

## Portfolio and Content Quality Grader

- **Portfolio:** [balavignesh886-ship-it.github.io](https://balavignesh886-ship-it.github.io/), with showcase samples (a blog refresh before and after, a B2B SaaS help-centre, FAQ and glossary pack, and an AEO/GEO article delivery bundle).
- **Content Quality Grader (live demo):** [balavignesh886-ship-it.github.io/grader.html](https://balavignesh886-ship-it.github.io/grader.html). It is a free offline browser app I designed and built with Claude. Paste a draft to get exact counts and leads such as unsourced numbers, conflicting percentages, FAQ answers that do not answer, missing meta descriptions and date problems, then export a QA report. Click **Load sample draft** to see it flag a flawed demo draft. Nothing is uploaded.

## Quick start

1. Pick the skill that matches your job from the table below.
2. Zip the skill folder (or run `python package.py`), then upload it in the Claude app under **Customize > Skills**.
3. Ask Claude for that job in plain words, for example: "Here is our link export and sitemap URLs. What should we fix about internal linking?"

## What a "skill" is

A Claude skill is a folder with a `SKILL.md` file (a short header with a name and a description, then step-by-step instructions) and optional `references/`, `scripts/` and `evals/` folders. Claude loads it when your request matches its description. These skills tell Claude how to do one SEO job properly: what to ask for, which checks to run, what it must never claim, and what to hand back.

## The six skills

| Skill | Use it when | Helper script | Needs from you |
|---|---|---|---|
| [`page-gap-analysis`](skills/page-gap-analysis) | A page isn't ranking and you want the exact content refresh brief: what to add, cut or change compared with the pages that win | `page_outline.py` (side-by-side page outlines) | The page and the top results saved as HTML |
| [`content-prioritization-ai-search`](skills/content-prioritization-ai-search) | You need to decide which pages to keep, refresh, merge (keyword cannibalisation) or remove, and in what order | none (a sample `inventory.csv` is included) | A content inventory with clicks, backlinks, conversions and update dates |
| [`internal-linking`](skills/internal-linking) | You want orphan pages, weak anchors and a sentence-by-sentence internal link plan | `link_graph.py` | A link export and a list of sitemap URLs |
| [`measured-geo-audit`](skills/measured-geo-audit) | You want an honest baseline of how visible a brand is in ChatGPT, Perplexity, Google AI Overviews and others, with repeated runs and no made-up scores | `geo_stats.py` (statistics helper) | A prompt panel and run results |
| [`ecommerce-category-product-pages`](skills/ecommerce-category-product-pages) | You are writing or fixing collection and product pages: intro copy, filters, variants, stock handling, markup | none | The category or product page and its data |
| [`structured-data-schema`](skills/structured-data-schema) | You are planning, writing and checking JSON-LD schema | `schema_lint.py` | A saved page with its JSON-LD |

Each skill also has an `evals/` folder with 5 to 8 written test prompts and the expected behaviour (33 in total), plus small sample data where a script needs it.

### Why these six
They are the most self-contained skills in the larger suite I use, they cover the jobs recruiters and clients ask about most (content refreshes, consolidation and cannibalisation, internal links, AI visibility, store pages, schema), and each can be understood on its own. The larger suite also contains lesson-by-lesson material from vendor courses, so I only published skills without it (the few course references in one skill were removed).

## Install in Claude

1. Zip each skill folder so the folder itself is at the root of the zip, for example `page-gap-analysis.zip` containing `page-gap-analysis/SKILL.md`. To do all six at once run `python package.py` (it writes a `dist/` folder).
2. In the Claude app go to **Customize > Skills > + > Create skill > Upload a skill** and upload one zip at a time.
3. Code execution must be turned on for the scripts to run.
4. Install only the skills you need. Installing many skills at once makes them compete for the same requests.

Claude Code users can copy the folders from `skills/` into `~/.claude/skills/`.

These are standalone copies taken from a larger suite. The "Hand-offs" section in each skill names other skills in that suite; if one isn't installed, Claude simply does that step inline.

## How to read the evidence labels

Every skill labels what it says, so you can tell a fact from a guess:

- **O / S / P**: the source is official documentation (O), a study (S, often with "vendor" if a tool vendor ran it), or practitioner practice (P).
- **PROVEN / LIKELY / UNPROVEN / RISKY**: the strength of the evidence behind a recommendation.
- **Observed / Own-data proxy / Platform-reported / Third-party proxy**: where a number came from.
- **NOT MEASURED** is never the same as zero. If data wasn't provided, the skill says so instead of guessing.
- **No promises**: none of the skills promise rankings, rich results, traffic or AI citations.

## Before and after

Same prompt, answered without and with the skill, on a **fictional store (`demo-store.example`)**. These examples are illustrative. They are not client work and show no real traffic or ranking result. In each, the script output is real (the scripts were run on the demo files in `examples/demo-data/`); the "without the skill" answer is a representative plain answer I wrote for contrast, not a recorded model run; the "with the skill" answer follows the skill's steps.

### 1. Internal linking ([full example](examples/01-internal-linking.md))

> *Prompt:* "Here is our internal link export and our sitemap URLs. What should we fix about internal linking?"

| Without the skill | With `internal-linking` |
|---|---|
| "Add 5 to 10 links per page, use exact-match keyword anchors, link products from the footer, make sure nothing is orphaned. This should improve rankings." | Runs the script: finds **2 orphans** (`/collections/seasonal`, `/blog/holiday-sale-2022`), **13 pages with one linking page**, **4 generic anchors** ("click here", "read more", "here") and a link to a **discontinued product**. Gives a sentence-by-sentence link plan with descriptive anchors, says donors are NOT MEASURED without Search Console data, plans untouched control pages, promises no ranking gain. |

### 2. Content triage: refresh, merge or remove ([full example](examples/02-content-prioritization.md))

> *Prompt:* "Which of these 10 pages should we delete, update or merge?"

| Without the skill | With `content-prioritization-ai-search` |
|---|---|
| "Delete the 5 pages with no traffic, update the old ones, merge the two sleep posts. Pruning will lift site quality." | Keeps 3 pages (including a seasonal guide with 41 referring domains), **refreshes 2**, **consolidates 4** (cannibalising sleep posts, a page with 22 backlinks, a discontinued product with a backlink, with 301s and owner approval), flags **1 prune candidate**, refuses to score without business-value data and lists what it needs. |

### 3. Schema check ([full example](examples/03-structured-data-schema.md))

> *Prompt:* "Check the structured data on this product page and fix it so we get rich results."

| Without the skill | With `structured-data-schema` |
|---|---|
| "Add a price, add reviewCount 127, keep the FAQ block for FAQ rich results. You should see stars within weeks." | Runs the linter: **broken JSON** in the FAQ block, missing price, rating count and breadcrumb level. Takes the price from the visible page, **refuses to invent a review count**, says FAQ rich results no longer appear, and reports the Google validators as **not run** rather than calling the markup valid. |

## About testing (please read)

- The six skills here each ship with written test prompts (`evals/evals.json`, 33 in total). **I have not published a score for these six.**
- The larger suite they come from has **internal checks**: Claude answered the test prompts with and without each skill, and a separate Claude instance graded the answers blind (answer order hidden) against written expectations. These checks measure how closely answers follow each skill's method and rules, compared with answers given without the skill. They are **not an accuracy rate, an independent benchmark or evidence of SEO results**, and I don't quote them as accuracy. The checks covered 15 skills added or changed in an earlier release, and **none of the six skills in this repo is among those 15**. The checks were also not re-run after the suite's latest round of fact corrections.
- Limits: there was no live web data, the expectations were written by me from the skills' own content, and failures were fixed and then re-tested on the same prompts.
- There is **no live proof on a real site yet**, and this repository contains no real traffic or ranking data. When I have a dated before-and-after from real work (with the client's permission), it will be added as a separate case study.

## Check it yourself

```bash
python skills/internal-linking/scripts/link_graph.py examples/demo-data/internal-linking/links.csv examples/demo-data/internal-linking/urls.txt
python skills/structured-data-schema/scripts/schema_lint.py examples/demo-data/structured-data/product-page.html
python skills/page-gap-analysis/scripts/page_outline.py skills/page-gap-analysis/evals/files/our_page.html skills/page-gap-analysis/evals/files/competitor.html
```

The scripts use only the Python standard library (Python 3.9 or newer).

## Limits

- Facts in the skills carry baseline dates between 2026-12-03 and 2026-12-14 (when the suite was written). Search features change quickly; re-check anything dated before you rely on it. Items marked `[verify]` could not be confirmed from an official page.
- The scripts are heuristics for small exports. They show that the method runs, not that it suits every site.
- No skill here edits a site, publishes, or sends outreach. Approval comes before any change.

## License

MIT, see [LICENSE](LICENSE).

## About the author and contact

Balavignesh R, SEO analyst and content writer, Vellore, Tamil Nadu, India.

- LinkedIn: [balavignesh-r-656035242](https://www.linkedin.com/in/balavignesh-r-656035242/)
- Certification: [Ahrefs Academy, Certified Specialist in Ahrefs' Answer Engine Optimization (AEO)](https://ahrefs.com/academy/certificate/2b30f83476764c27be0371d754030654), 13 Dec 2026, valid to 13 Dec 2027
- Email: balavignesh886@gmail.com
