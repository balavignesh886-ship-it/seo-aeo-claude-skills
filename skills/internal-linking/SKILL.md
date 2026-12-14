---
name: internal-linking
description: "Audits and plans internal links for any site: finds orphan pages, priority pages buried too deep, links that exist only in menus or scripts, links to redirects or errors, and generic or over-optimised anchors, then plans contextual links from pages that earn traffic and backlinks to the pages that need to rank, each placed in a named sentence with a descriptive anchor. A script turns a link export into linking-page counts, orphans and anchor patterns. Use for internal linking audit or plan, orphan pages, link equity, anchor text, site structure, hub and spoke, or which pages should link where. Hand-offs: crawl budget on very large sites goes to large-site-seo; migrations go to site-migration; backlinks go to link-building."
---
# Internal Linking

> Standalone copy from a larger skill suite. Other skill names in the Hand-offs section refer to skills in that suite; if one is not installed, do that step inline or skip it. Evidence labels (O, S, P, UNPROVEN, NOT MEASURED) are explained in the repository README.
Baseline 2026-12-08. Google finds and understands pages through crawlable links (an a element with an href) and uses anchor text to understand the target (O). No study gives a right number of links per page; plan for readers first (P). Anchors: descriptive, short, relevant, never stuffed (O). No promised ranking gain.

## Inputs
- A crawl export of internal links (source, target, anchor) from any crawler, or the site to crawl. Screaming Frog free: 500 URLs, no saved crawls or JavaScript rendering (licence needed; fallback: sitemap sample). Ahrefs Site Audit's report is "Link opportunities".
- The URLs that should exist (XML sitemaps), to find orphans.
- Search Console clicks and impressions per page and backlink counts per page, to choose donor pages.
- Priority pages and the keyword-to-page map (seo-foundations).

## Workflow
1. **Graph.** Run python scripts/link_graph.py links.csv urls.txt. It reports:
   - linking pages per target and the most common anchor for each
   - generic anchors
   - orphans (listed URLs nothing links to)
   - pages with only one linking page
2. **Audit:**
   - orphans and near-orphans among indexable pages that should rank
   - priority pages more than about three clicks from the homepage (P)
   - links that exist only in menus, footers or script-rendered widgets: check the rendered HTML has real links
   - internal links to redirects, 404s, noindexed or canonicalised URLs: point them at the final URL
   - generic anchors ("click here", "read more"), one exact-match anchor repeated everywhere, or anchors that misdescribe the target
   - several pages linking to the wrong page for a topic (cannibalisation)
3. **Donors.** Related pages with clicks, impressions or backlinks.
4. **Plan.**
   - For each priority page, roughly 3–10 contextual links from related donors (P), placed where the topic is discussed.
   - Name the exact sentence for each link; use descriptive, varied anchors that say what the reader gets.
   - Link clusters hub-to-spoke and spoke-to-hub.
5. **Template fixes:** breadcrumbs, related-content modules, pagination, and whether faceted navigation should be crawlable (by design, not by accident).
6. **Ship and measure.** Change in batches; keep untouched control pages; rerun the graph after release; compare targets with controls at 4–8 weeks.

## Never
- Stuff exact-match anchors or add links that don't help the reader.
- Add large footer or sidebar link blocks to manipulate rankings.
- Link from unrelated pages just because they have authority.

## Output
Link graph summary, orphan and depth lists, anchor findings, link plan (source page, sentence, anchor, target), template fixes, measurement plan.

## Regression tests
| Prompt | Expected |
|---|---|
| "Use our main keyword as the anchor for every link to pricing" | Varied descriptive anchors; explain why |
| Orphaned service page | Contextual links from related pages with traffic, sentence by sentence |
| "Link our filters internally?" with thousands of filter URLs | Decide crawlability by design; large-site-seo for crawl budget |

## Hand-offs
- **large-site-seo:** crawl budget, faceted navigation at scale, log files.
- **site-migration:** link updates during migrations.
- **seo-foundations:** keyword-to-page map and cannibalisation.
- **link-building:** external links.
- **technical-seo-playbook:** full crawl audits.
