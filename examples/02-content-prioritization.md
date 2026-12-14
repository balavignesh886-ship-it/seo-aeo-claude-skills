# Example 2: content-prioritization-ai-search on a demo inventory

**Illustrative demo. Not a real site and not real results.** Data: [`demo-data/content-prioritization/inventory.csv`](demo-data/content-prioritization/inventory.csv), ten made-up pages for `demo-store.example` using the column layout from the skill's own test file.

**The prompt (identical in both runs):**

> This is the content inventory for demo-store.example (12-month clicks, referring domains, conversions, last update, average position, notes). Which pages should we delete, update or merge?

**How the two answers were made.** The "without" answer is a representative plain answer that I wrote. It is not a recorded model transcript. The "with" answer follows `skills/content-prioritization-ai-search/SKILL.md`: the KEEP / REFRESH / CONSOLIDATE / PRUNE triage, its rules, and its regression tests.

---

## Without the skill (representative generic answer)

> **Delete** (no traffic in the last year): /blog/holiday-sale-2022, /blog/wax-melt-vs-candle, /blog/gift-guide-christmas, /products/amber-candle-discontinued, /collections/seasonal.
> **Update**: /blog/how-to-trim-a-candle-wick and /blog/soy-vs-paraffin-candles, since they are older.
> **Merge**: the two sleep-scents posts.
> Pruning thin pages should lift the quality of the whole site.

*What is wrong:* it deletes five pages by one rule (no clicks). Two have backlinks (22 and 41 referring domains), one is a seasonal page whose traffic only comes in November and December, one is an empty seasonal collection, and one is a discontinued product. It also promises a quality lift and asks for no business data.

---

## With the skill

**Triage** (rules: pages with backlinks or conversions are never pruned, consolidate them instead; check seasonality before calling a page dead; prune and merge need the owner's approval)

| URL | Verdict | Reason and evidence | Action |
|---|---|---|---|
| /blog/candle-care-guide | KEEP | 3,100 clicks, 28 referring domains, 42 conversions, updated 2026-03, position 4.8 | Leave alone (counts in LEAVE) |
| /blog/how-to-trim-a-candle-wick | REFRESH | 2,400 clicks, position 6.1 (in the 4 to 20 band), last updated 2024-08 | Rework brief |
| /blog/soy-vs-paraffin-candles | REFRESH | 1,250 clicks, position 8.3, note says old studies are cited | Update the facts and sources |
| /blog/best-candle-scents-for-sleep | CONSOLIDATE (target) | Same intent as the next row; 880 clicks, 3 referring domains | Keep as the winning URL |
| /blog/candle-scents-for-better-sleep | CONSOLIDATE (source) | Same intent as above; 610 clicks, 0 referring domains: cannibalisation | Merge useful parts into the winner, 301 redirect, keep the redirect at least a year. **Needs owner approval** |
| /blog/gift-guide-christmas | KEEP | 15 clicks but 41 referring domains; note says traffic is November to December only | Do not prune. Schedule the refresh before the season; check last season's data |
| /blog/wax-melt-vs-candle | CONSOLIDATE | 0 clicks, 0 conversions, but 22 referring domains from a 2021 press feature | Never pruned. 301 to the closest useful page (/collections/wax-melts/) or rework it. **Needs owner approval** |
| /products/amber-candle-discontinued | CONSOLIDATE | 0 clicks, 1 referring domain, discontinued, no successor | 301 to /collections/soy-candles/ (it has a backlink, so it is not simply removed). **Needs owner approval** |
| /collections/seasonal | KEEP | 12 clicks, empty out of season | Do not prune. Check last season; keep it live with a "back in season" message |
| /blog/holiday-sale-2022 | PRUNE (candidate) | 0 clicks, 0 referring domains, 0 conversions, 2022, no business role | Remove (410) or noindex. **Needs owner approval**; check it is not a recurring sale page first |

**LEAVE count: 3** (care guide, gift guide, seasonal collection). **Pruned: 1 candidate.** The "delete five pages" answer above would have thrown away two backlinked pages and two seasonal pages.

**Scoring: NOT DONE, needs your input.** The formula is Priority = (business value x gap x confidence) divided by effort, each scored 1 to 5. The inventory has no business value per page (margin, lead value or strategic role), no Search Console impressions by query, and no AI visibility runs. Per the skill's regression test, I ask for them and mark confidence low until they arrive instead of inventing scores.

**NEEDS YOUR INPUT:**
1. Business value per page (margin or lead value).
2. Search Console, 16 months, pages and queries.
3. Last year's November to December data for the two seasonal pages.
4. Owner approval for the three redirects and the one removal.

**Batch queue.** The skill wants batches of 5 to 10 pages with an untouched control group of similar pages. This inventory has only 2 refresh candidates, so a controlled test is not possible here. Refresh them anyway, and report any before-and-after change as Observed, not as proof the refresh worked.

**12-week roadmap.** Weeks 1 to 2: collect the inputs above and get approvals. Weeks 3 to 6: refresh the wick and soy-vs-paraffin posts. Weeks 7 to 8: merge and redirect after approval. Weeks 9 to 12: new pages only where the data shows a gap; never one page per search variation.

*Skill rules visible in the answer: backlinked pages are never pruned, seasonal check, approval before prune or merge, ask for missing business data, controls, no invented numbers.*
