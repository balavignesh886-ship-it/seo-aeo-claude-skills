# Validation, entity linking and tool recipes

UI names change; check in your account. Pages read 2026-12-14 are named with their update date.

## 1. Google's general guidelines (O: general structured data guidelines, updated 2026-07-10)
- Format: JSON-LD recommended; Microdata and RDFa also work.
- Do not block pages with markup from Googlebot (robots.txt, noindex).
- Mark up only content readers can see on that page. Markup must represent the page truly: broadcasts are not local events, woodworking steps are not recipes.
- Keep it accurate, current and original. All required properties present; recommended ones raise quality.
- Reviews and ratings must come from real users. No fake reviews, impersonation, or misrepresenting ownership or purpose.
- Images in markup must be relevant, crawlable and indexable.
- Duplicate pages carry the same markup.
- Spam: markup must also meet Google's content and spam policies. A structured-data manual action removes rich-result eligibility but does not change web ranking (O, same page). Check the Manual Actions report. The spam definition is on Google's spammy structured markup help section (linked from the policies page, updated 2026-07-10); it was not opened, so [verify: the definition at support.google.com/webmasters/answer/9044175].
- Valid markup guarantees no rich result (O, same page).

## 2. Validation workflow
1. **Syntax and logic offline:** `python scripts/schema_lint.py PAGE.html` (parse errors, types, missing required properties from a 2026-12-14 snapshot, FAQPage and HowTo note, self-serving review note). It reads a saved page file; for a live URL save the rendered HTML first (Chrome: View Source for raw HTML, or DevTools for rendered). Confirm that markup injected by JavaScript appears in the rendered page.
2. **Rich Results Test:** Google-specific eligibility for supported features, for a URL or pasted code (O: intro to structured data, updated 2025-12-10). FAQ rich results stopped showing in Search from 2026-05-07 and Google removed the docs (O: Google FAQ page changelog, 2026-05-08 and 2026-06-15); whether the Rich Results Test still reports FAQ was not seen [verify: run the test on an FAQ page]. Errors block eligibility; warnings are recommended properties.
3. **Schema Markup Validator** (validator.schema.org): generic schema.org syntax for any type, including types Google gives no feature for. It does not check Google's feature rules. (Not named on Google's intro page; known from Schema.org's own navigation, read 2026-12-14.)
4. **URL Inspection** in Search Console: the live test shows what Googlebot fetches and whether markup is seen; use it for pages the tests cannot reach (O: general guidelines name it for access and image checks).
5. **Search Console rich result status reports** after release: one report per detected feature, with error, warning and valid counts and a validate-fix flow. Report names vary with the features found; check in the property. Never read zero as success if the feature is simply not detected.
6. **Manual Actions report**: confirm no structured-data action.
- The Structured Data Testing Tool is retired (Google, Dec 2020); the Structured Data Markup Helper shows no local-business support: do not use either.

## 3. Entity linking
- **@id:** a stable, unique identifier per entity within your site, written `https://host/path/#fragment`. The same value on every page where the entity appears; refer to it with `{"@id": "..."}` rather than repeating the full node. It is not a promise that Google merges entities.
- **sameAs:** URLs of pages on other sites that describe the same entity: official social and review profiles, a registry or encyclopedia entry that really exists. Google's Organization page lists sameAs as recommended (O, 2026-09-08). Link only profiles you control or that are about you; no invented or paid-for profiles.
- **Identifiers:** Organization accepts iso6523Code, taxID, vatID, legalName (O, 2026-09-08). Use real values only.
- Keep name, address, phone, logo and profile links identical to visible text, the Business Profile and the social profiles; contradictions are the common fault.
- Knowledge panels are not controlled by markup. Entity strategy, Wikidata and panel claims go to brand-serp-entity.

## 4. Schema and AI answers
- Google: no special schema.org markup is needed for AI Overviews or AI Mode, and structured data is not required for them (O: Google AI features page, updated 2026-12-02). AEO and GEO are still SEO.
- Evidence is mixed: some SEO tool vendors rate schema low priority for AI answers; others say it helps AI understand type, author, date and ratings. None gives a measured effect. Label any visibility or citation boost UNPROVEN.
- Defensible reasons to keep schema: accuracy (the machine-readable facts equal the visible facts), rich-result eligibility where a feature exists, and Merchant Center and Business Profile consistency.

## 5. Tool recipes (tool, report, setting, what to look for, label)
- **Search Console:** Enhancements or Shopping rich result status reports -> per feature -> open an error or warning type, inspect the example URLs, fix the template, validate. Counts are Platform-reported. Performance report filter by search appearance for supported rich results: name and availability vary [verify in the property]. Mark the impressions over-reporting window 2025-05-13 to 2026-04-27 on any trend that spans it; clicks were unaffected (O: Search Console data anomalies page). The branded-query classification changed on 2026-12-05: treat it as a break in branded trends.
- **Rich Results Test and Schema Markup Validator:** free, one URL at a time; label Observed (tool output, dated).
- **Semrush Site Audit:** Markup thematic report -> structured data by page, invalid items, pages with no markup, items chart. Vendor tool; Third-party proxy; use to find templates, not to judge them.
- **Ahrefs Site Audit:** no structured-data report was confirmed; use crawl data (page types, status) to list templates and check names in your account [verify].
- **Screaming Frog (paid licence, £199 a year per user, O: vendor FAQ, checked 2026-12-14):** structured data extraction and validation sit behind the licence and a configuration setting (Configuration, Spider, Extraction; exact path [verify]). Free version: 500 URLs per crawl, no configuration, no custom extraction, no structured-data tab. Free fallback: view-source, the lint script on saved pages for a sample per template, Rich Results Test per template.
- **Browser console snippet (free):** in DevTools run `document.querySelectorAll('script[type="application/ld+json"]')` and read the text of each; this shows rendered JSON-LD.
- **GA4:** no schema report. Use it only for before-and-after traffic on changed pages, with control pages, labelled Observed; never attribute a change to markup alone.
- **Cost of a bad run:** a plugin emitting duplicate Organization or Product nodes, conflicting prices, or ratings the page does not show. Find them with view-source or the lint script before adding anything.
