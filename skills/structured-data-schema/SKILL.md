---
name: structured-data-schema
description: "Plans, writes, validates and maintains JSON-LD structured data for every page type: Organization, WebSite, LocalBusiness, Product and Offer, Review and AggregateRating rules, Article, BreadcrumbList, Event, JobPosting, Recipe, VideoObject, Course, SoftwareApplication, Dataset, ProfilePage, DiscussionForumPosting and Q&A. Covers required vs recommended properties, @id and sameAs entity linking, Google guidelines and spam-markup rules, Rich Results Test, Schema Markup Validator and Search Console reports, with a lint script. FAQPage and HowTo earn no rich results; schema is for accuracy and eligibility, never a promised AI boost. Use for schema markup, JSON-LD, rich results not showing, structured data errors, review stars. Not for knowledge panels (brand-serp-entity), full audits (technical-seo-playbook), product copy (ecommerce-category-product-pages), local profiles (local-seo-playbook)."
---

# Structured Data and Schema

> Standalone copy from a larger skill suite. Other skill names in the Hand-offs section refer to skills in that suite; if one is not installed, do that step inline or skip it. Evidence labels (O, S, P, UNPROVEN, NOT MEASURED) are explained in the repository README.

Version 9.9 · baseline 2026-12-14 · sources: Google structured data docs (gallery 2026-10-16, general guidelines 2026-07-10, feature pages 2025-12-10 to 2026-09-24) and Schema.org V30.1 (2026-09-16), read 2026-12-14.

- **References:**
  - `references/type-guide.md`: per-type required and recommended properties with doc dates, FAQPage and HowTo position, how to choose a type.
  - `references/json-ld-examples.md`: JSON-LD patterns (Organization and WebSite graph, LocalBusiness, Product and Offer, Article and BreadcrumbList), `@id` rules.
  - `references/validation-tools.md`: Google's general guidelines, validation workflow, entity linking, schema and AI answers, tool recipes with free fallbacks.
  - `scripts/schema_lint.py`: reads JSON-LD from a saved HTML file; reports parse errors, `@type` values, missing required properties (snapshot 2026-12-14), FAQPage and HowTo notes. Run `python scripts/schema_lint.py PAGE.html`.

## When to use
Planning, writing, checking or fixing structured data: template plans, JSON-LD for given pages, schema audits, Search Console errors, "why no stars", duplicate plugin markup, "does schema help AI answers". Output is markup plus a validation record, never a promise of a rich result, ranking or citation. Narrow requests: Hand-offs.

## Run start
Every run starts the same way. If seo-run-kickoff already ran for this project in this session, reuse its intake, update check and DATA MAP and go to Phase 0.
1. **Project intake** (one numbered message; proceed with defaults and list the gaps): project name and website; business model and what it sells; goal and KPIs; markets and languages; 3-5 competitors; history (launches, migrations, penalties, big content or link changes in the last 12 months, with dates); tool access per source (connector, browser sign-in, export, none). Skill-specific: CMS and theme or plugins that emit markup; page types and templates; current markup source (hand, plugin, tag manager, feed); who can edit templates; Search Console access to rich result reports; whether the site collects its own reviews; any manual action history.
2. **Live update check** (dated; before any analysis). With no web access, do not hand it to the user silently: write "Update check not run", list the pages and dashboard to check, and mark every conclusion unchecked.
   - Google Search Status Dashboard first (ranking history: status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history): core, spam and other ranking updates in the last 6 months, and any open incident.
   - Google Search Central blog and documentation updates; AI search changes (AI Overviews, AI Mode, ChatGPT search, Perplexity, Copilot); changes to the tools in use (Ahrefs, Semrush, Search Console, GA4, Screaming Frog). Skill-specific: the structured data gallery and its changelog (features added or retired), the general guidelines, the feature pages in scope, Rich Results Test and Search Console report changes, Schema.org releases.
   - Core-update rules: draw no conclusions while an update is rolling out. Google: after the dashboard marks a rollout complete, wait at least one full week, then compare against a period before the rollout began (O: Google Search Central, core updates page, updated 2026-12-01). Suite convention (stricter): post-update read windows start at least 7 days after completion. Mark every rollout window on comparisons.
   - Report in 10 lines or fewer, each with date and source. Baseline at release: this skill's references; anything that contradicts this skill goes to step 3.
3. **Self-update.** If the check finds something that changes this skill (a retired tool, a renamed report, a new threshold or policy), write a dated **Proposed skill update** block: file · section · old line · new line · source and date · bump (PATCH for a fact, date or URL; MINOR for a new step; MAJOR for a rule change). In Claude Code with write access, apply it only after the user approves, then bump the version line and add a changelog line. In the Claude app, skills are read-only: show the block so the user can paste it into the bundle.

A change that coincides with a core-update rollout is tied to no markup change; offer traffic-drop-diagnosis after the read window.

## Workflow phases

### Phase 0: Data map and baseline
- Sources in order: connector; Claude in Chrome, read-only, on the user's sign-in (no passwords; stop before changing, submitting, sending or paying); user exports (report, filters, dates, format); free data. Anything else is NOT MEASURED, never zero. Procedure: project-data-setup.
- Use Search Console rich result reports and URL Inspection, saved pages per template, CMS and plugin settings, Merchant Center and Business Profile for facts to match, GA4 only for before-and-after.
- DATA MAP rows: source | route | account or property | date range | file | rows | label | gaps.
- Save `baseline_structured-data-schema_YYYYMMDD` (types per template, error and warning counts per report, duplicate nodes) and log predictions with re-check dates.

### Phase 1: Inventory by template
- List page types and one sample URL each; extract current JSON-LD (view-source, rendered DOM, crawl) and run `python scripts/schema_lint.py` on saved samples.
- Record the source of each node (theme, plugin, hand-coded, tag manager) and flag duplicates and conflicts (two Organization nodes, two prices). LIKELY (P).

### Phase 2: Choose types (eligibility and accuracy)
Rules in `references/type-guide.md`.
- Mark up what the page is and shows, with the most specific true type. Add feature types only if the feature is in the gallery (O: gallery, updated 2026-10-16).
- Required properties first, then recommended where the data is real; never invent values.
- **FAQPage and HowTo: no rich result.** FAQ rich results stopped on 2026-05-07 and HowTo ended in 2023; neither is in the gallery. Keep existing, accurate markup if the user wants it; never promise a rich result; visible Q&A needs no markup. Real user Q&A pages use Q&A or DiscussionForumPosting. PROVEN (O).

### Phase 3: Write the JSON-LD
Patterns: `references/json-ld-examples.md`.
- JSON-LD in the page head or body, generated from the same CMS fields as the visible content (one source of truth). Hand-coding or a generator is fine; the Structured Data Markup Helper shows no local-business support, so skip it.
- Visible content must match: price, availability, dates, hours, names, ratings. Hidden or absent content is a guidelines breach (O: general guidelines, updated 2026-07-10). PROVEN (O).
- Markup on the page it describes; duplicates carry the same markup; images crawlable.
- LocalBusiness: name and address required; telephone, url, geo, openingHours recommended (D4; O: Google LocalBusiness, updated 2026-09-08). One block per location, same details as the Business Profile.
- Product and Offer: snippets need name plus review, aggregateRating or offers; merchant listings need name, image, offers with price and currency (O: product pages, 2026-09-08). Feed values must agree (shopping-feed-audit).
- Time-bound types (Event, JobPosting): update or remove markup when the item expires.

### Phase 4: Reviews and ratings
- Ratings come from real users on the page; no fake, copied or editor-compiled ratings (O: general guidelines; review snippet, 2026-09-08).
- A business's own reviews on its own LocalBusiness or Organization page, including via a third-party widget, are not eligible for stars (O: review snippet, updated 2026-09-08). Eligible parents (Product, Recipe, Course, Software app, Event, Book, Movie and others) need ratingValue plus ratingCount or reviewCount.
- Mark up only reviews shown on the page. RISKY: self-serving or invented ratings (manual action risk).

### Phase 5: Entity linking
Details: `references/validation-tools.md` section 3.
- One `@id` per entity (`https://host/#org`), reused across pages; reference it from WebSite publisher, Article author and publisher, LocalBusiness parentOrganization.
- `sameAs` only to real profiles of the same entity (O: Google Organization, updated 2026-09-08). Keep name, logo, address and phone identical everywhere.
- Knowledge panels and brand entity work: brand-serp-entity. Markup alone controls no panel.

### Phase 6: Validate before release
Workflow: `references/validation-tools.md` section 2.
- Lint the saved page; Rich Results Test for Google eligibility; Schema Markup Validator for syntax; URL Inspection live test. Fix errors, then review warnings.
- Passing never promises a rich result (O: general guidelines). Record tool, date, URL and result per template (Observed).
- No web or no tool access: report "not run" with what to check; do not call markup valid without a test.

### Phase 7: Deploy, monitor, maintain
- Release one template at a time with a rollback; re-crawl after.
- Watch Search Console rich result reports and Manual Actions (Platform-reported). Mark the impressions over-reporting window 2025-05-13 to 2026-04-27 on any trend that spans it (clicks unaffected) and the 2026-12-05 branded-query break.
- Re-run Phases 1 and 6 after theme, plugin or CMS updates and each quarter; check the gallery for changes.
- Measure any effect with control pages; never attribute traffic changes to markup alone. LIKELY at best (P).

### Phase 8: Schema and AI answers
- Google: no special schema.org markup and no AI-specific optimization needed; structured data is not required for AI Overviews or AI Mode (O: Google AI features page, updated 2026-12-02).
- Claims that schema helps AI understand content are vendor opinion without a measured effect, and at least one major SEO tool vendor rates it low priority for AI visibility. Any visibility or citation boost: UNPROVEN.
- Justify schema by accuracy (facts equal visible facts), eligibility and consistency with Merchant Center and Business Profile, not by AI.

## Project-type adjustments
- **Local:** LocalBusiness subtype per location, name and address required; no self-serving review stars; local-seo-playbook, gbp-local-visibility.
- **Multi-location:** one node per location page with its own `@id` and a shared parent Organization.
- **E-commerce:** Product, Offer, merchant listing and review rules; templates from the CMS; ecommerce-category-product-pages, shopping-feed-audit, platform-seo-playbooks for theme and app output.
- **SaaS/B2B:** Organization, SoftwareApplication (needs rating or review), Article, Course where real; saas-b2b-ai-visibility.
- **Publisher/affiliate:** Article, BreadcrumbList, ProfilePage for authors, paywall markup; publisher-ai-strategy, news-discover-seo.
- **Lead-gen:** Organization or LocalBusiness plus Breadcrumb; no own-review stars.
- **Large or programmatic:** template-level generation, sample audits, no mass-produced value-free pages; programmatic-seo, large-site-seo.
- **International:** one node per language version, matching visible language; hreflang: international-ai-search.
- **New site:** Organization and WebSite on the home page, Breadcrumb, then only features that truly apply.
- **YMYL:** accuracy over eligibility; no unsupported claims in markup; claims-compliance-checker.

## Output
- `schema_plan_<site>_<YYYYMMDD>`: template map (page type, schema types, source, owner), required and recommended properties per type with doc dates, decisions with tier and O/S/P label.
- `schema_jsonld_<site>_<YYYYMMDD>`: JSON-LD per template with field mapping to CMS data.
- `schema_validation_<site>_<YYYYMMDD>`: tool, date, URL, result per template; open errors; lint output verbatim; report counts.
- Prediction and re-check log; any Proposed skill update.
- STATE/DATA MAP: DATA MAP rows, baseline file, update check, rollout windows, tools run or "not run".

## Quality gates
- **Run start done:** dated update check, or "Update check not run" with what to check; no conclusions during a rollout or before its read window.
- **DATA MAP complete:** missing sources are NOT MEASURED, never 0.
- **Visible match:** every marked-up value is on the page; no invented or copied ratings.
- **Required properties** present per the type guide; snapshot date stated; live doc re-checked or marked [verify].
- **FAQPage and HowTo:** no rich result promised; stated as valid but not shown in Google results.
- **Tested:** Rich Results Test, Schema Markup Validator and lint output recorded with dates.
- **Every recommendation** carries a tier (PROVEN, LIKELY, UNPROVEN, RISKY) and an O, S or P label; vendor figures carry source and date.
- **AI claims:** any schema-to-AI boost is UNPROVEN.
- **No promises** of rankings, rich results, traffic or citations.
- Regression: re-run evals/evals.json (8) after edits.

## Hand-offs
- **brand-serp-entity:** knowledge panels, brand entity and sameAs strategy beyond markup.
- **technical-seo-playbook:** crawl, render and index checks; JavaScript-injected markup.
- **ecommerce-category-product-pages:** product and category content behind Product markup.
- **local-seo-playbook:** location pages, profile facts and LocalBusiness decisions.
- **gbp-local-visibility:** profile audits and map ranking.
- **shopping-feed-audit:** Merchant Center feed values that must match Offer markup.
- **platform-seo-playbooks:** theme and app markup quirks per platform.
- **technical-fix-pipeline:** lint and crawl errors into developer tickets.
- **project-data-setup:** collecting the data behind the DATA MAP.
- **traffic-drop-diagnosis:** a rich-result or traffic drop, after the read window.
- **featured-snippets-paa:** snippet and PAA targeting without schema promises.
- **programmatic-seo:** schema on large template-generated sets.
