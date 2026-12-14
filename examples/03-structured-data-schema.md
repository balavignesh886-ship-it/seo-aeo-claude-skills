# Example 3: structured-data-schema on a demo product page

**Illustrative demo. Not a real site and not real results.** Data: [`demo-data/structured-data/product-page.html`](demo-data/structured-data/product-page.html), a made-up product page with four JSON-LD blocks and deliberate mistakes.

**The prompt (identical in both runs):**

> Check the structured data on this product page for demo-store.example and fix it so we get rich results.

**How the two answers were made.** The "without" answer is a representative plain answer that I wrote, containing the mistakes plain answers commonly make. It is not a recorded model transcript. The "with" answer follows `skills/structured-data-schema/SKILL.md`; the findings come from really running `scripts/schema_lint.py`.

---

## Without the skill (representative generic answer)

> Your schema looks mostly good. A few suggestions: add the missing `price` to the Offer, add `reviewCount` to the AggregateRating (for example "127"), and add a second breadcrumb. Your FAQPage block will earn FAQ rich results in search, so keep it, and add more FAQ questions to take up more space on the results page. After these changes you should see star ratings and rich results within a few weeks.

*What is wrong:* it invents a review count, promises FAQ rich results (Google stopped showing them in 2026, per the skill's baseline) and promises stars and results. It does not notice that the fourth block is broken JSON.

---

## With the skill

**1. Lint (real script output).** Command: `python scripts/schema_lint.py product-page.html`

```text
PARSE ERROR block 4: Illegal trailing comma before end of object: line 2 column 180 (char 180)
JSON-LD blocks: 4
@type found: AggregateRating x1, BreadcrumbList x1, ListItem x1, Offer x1, Organization x1, Product x1
Required-property table: snapshot of 2026-12-14 (re-check live docs).
Not checked (not in the table): Organization
MISSING Offer (block 2): missing price|priceSpecification
MISSING AggregateRating (block 2): missing one of ratingCount/reviewCount
MISSING BreadcrumbList (block 3): missing at least 2 ListItem entries
```

**2. Findings and fixes**

| Block | Problem | Fix | Source of the value |
|---|---|---|---|
| 4, FAQPage | Invalid JSON (trailing comma), so crawlers read none of it. Also, FAQ rich results no longer appear, and the Q&A is not visible on the page | Either show the question and answer on the page and keep the markup (valid, accurate, no rich result promised), or remove the block. Visible Q&A needs no markup | n/a |
| 2, Offer | Missing `price` | Add `"price": "24.00"` with the existing `priceCurrency` USD. The page visibly shows $24.00 | Visible page text |
| 2, AggregateRating | Missing `ratingCount` or `reviewCount` | **NEEDS YOUR INPUT:** the real number of reviews from your review app. Do not guess it. If reviews are not shown on the page, remove the block (markup must match visible content) | Review app |
| 3, BreadcrumbList | Only one ListItem | Add the real middle level (for example Home, Candles, Lavender Soy Candle) and show the same breadcrumb on the page | Site navigation |
| 1, Organization | Not in the lint table, so NOT CHECKED | Keep as is. Add `logo` and `sameAs` only with real values | Brand profiles |

**3. Validate before release.** The Rich Results Test, Schema Markup Validator and URL Inspection live test were **not run** (no web access in this demo), so this markup must not be called valid until they are. Even a clean pass does not promise a rich result. Release one template at a time and keep a rollback.

**4. Measure.** Compare against control pages and never credit traffic changes to markup alone. **No ranking, rich-result or traffic promise is made.**

*Skill rules visible in the answer: never invent values, markup must match the visible page, FAQ and HowTo give no rich result, "not run" is reported as not run, no promises.*
