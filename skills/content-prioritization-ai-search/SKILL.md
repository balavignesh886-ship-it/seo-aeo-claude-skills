---
name: content-prioritization-ai-search
description: "Prioritizes content work for AI search on any site: triage of existing pages into KEEP, REFRESH, CONSOLIDATE or PRUNE, batch rework queues, AI-citation opportunity scoring with an explicit formula, and a ranked roadmap. Uses first-party search data, AI visibility runs, rank data and business value, and labels every input. Use when someone asks which pages to update first, wants a content audit or refresh plan, needs to prune or merge pages, or wants a roadmap for AI search. Writing goes to ai-search-content-writer."
---

# Content Prioritization for AI Search

> Standalone copy from a larger skill suite. Other skill names in the Hand-offs section refer to skills in that suite; if one is not installed, do that step inline or skip it. Evidence labels (O, S, P, UNPROVEN, NOT MEASURED) are explained in the repository README.
Baseline 2026-12-03. Conventions: see the repository README (evidence labels, NOT MEASURED).

## Inputs (from project-data-setup)
- **URL inventory** with page type.
- **Search Console, 16 months:**
  - clicks, impressions, CTR and position, by page and query
  - the generative AI report
- **GA4:** sessions, key events and revenue by landing page.
- **Links:** referring domains per page.
- **AI visibility runs** per prompt group (measured-geo-audit): repeated runs on a fixed prompt set; one run is a spot check.
- **Business value** per page: margin, lead value or strategic role.

## Step 1: Triage each page
| Verdict | When | Action |
|---|---|---|
| KEEP | Earns clicks or conversions; current | Leave alone (the LEAVE count is reported) |
| REFRESH | Declining, outdated facts, intent drift, ranks 4–20 | Brief for ai-search-content-writer rework |
| CONSOLIDATE | Overlapping pages on one intent (cannibalization) | Merge into the strongest URL; permanent redirect for the rest, kept at least a year |
| PRUNE | No clicks in 12 months, no links, no business role, no realistic fix | Remove (404/410) or noindex; approval first |

**Rules**
- Pages with backlinks or conversions are never pruned. Consolidate them instead.
- Check that a page isn't a seasonal or launch page before calling it dead.
- Prune and merge decisions need the owner's approval.

## Step 2: Score opportunities
**Formula (working convention, UNPROVEN):**
Priority = (business value × gap × confidence) ÷ effort, each scored 1–5.

| Input | Score it from |
|---|---|
| Business value | revenue, lead value or strategic role |
| Gap | impressions at positions 4–20 (over-reported 2025-05-13 to 2026-04-27; use clicks there); queries showing AI Overviews where the page isn't cited; prompt groups where competitors are named and we're not; tool or template queries with no AI Overview, where a better page can still win clicks |
| Confidence | data quality and evidence strength |
| Effort | hours and dependencies |

Label each input: Platform-reported, Own-data proxy, Third-party proxy or Observed.

## Step 3: Batch queue
- **Group** refreshes by template and topic.
- **Each batch:**
  - 5–10 pages
  - one major change per page
  - an untouched control group of similar pages
  - fewer, deeper refreshes: about +44% deep vs +2% light (S, vendor: Raptive, Jun 2026)
- **Order:**
  1. money pages
  2. positions 4–20
  3. declining traffic
  4. the rest

## Step 4: Roadmap
- 12-week calendar: refreshes first, then consolidations, then new pages (never a page per fan-out query: scaled content abuse).
- Hand-offs:
  - briefs → ai-search-content-writer
  - titles → serp-snippet-optimization
  - answer boxes → featured-snippets-paa

## Output
- triage table: URL, verdict, reason, evidence, owner
- LEAVE count
- scored opportunity list
- batch queue with control groups
- roadmap

## Regression tests
| Input | Expected |
|---|---|
| Prune a page with 40 referring domains | Consolidate and redirect instead |
| Seasonal page with no clicks in summer | Check last season before pruning |
| 30 refreshes in one batch | Split into batches of 5–10 with controls |
| No business value data | Ask; mark confidence low until given |

## Hand-offs
- **ai-search-content-writer:** rework and new pages
- **serp-snippet-optimization:** titles
- **featured-snippets-paa:** answer boxes
- **traffic-drop-diagnosis:** sudden drops
- **large-site-seo:** index bloat at scale
- **measured-geo-audit:** AI runs
- **seo-geo-autopilot:** the program
- **on-page-content-playbook, aeo-playbook:** quality gates, AI measurement
