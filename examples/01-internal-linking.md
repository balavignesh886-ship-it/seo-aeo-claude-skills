# Example 1: internal-linking on a demo store

**Illustrative demo. Not a real site and not real results.** The store (`demo-store.example`) and its link export are made up. Data: [`demo-data/internal-linking/links.csv`](demo-data/internal-linking/links.csv) (24 links) and [`urls.txt`](demo-data/internal-linking/urls.txt) (19 URLs, as if from the XML sitemap).

**The prompt (identical in both runs):**

> Here is our internal link export and our sitemap URLs for demo-store.example, a small candle shop. What should we fix about internal linking?

**How the two answers were made.** The "without" answer is a representative plain answer that I wrote to show what a generic reply to this prompt typically looks like. It is not a recorded model transcript. The "with" answer follows `skills/internal-linking/SKILL.md` step by step; the numbers come from really running `scripts/link_graph.py` on the demo files.

---

## Without the skill (representative generic answer)

> Internal linking is important for SEO because it passes link equity and helps Google crawl your site. Here are some tips:
>
> - Add more internal links across your site, aiming for 5 to 10 per page.
> - Use keyword-rich, exact-match anchor text for your important pages, such as "soy candles" and "lavender candle".
> - Link to your product pages from the homepage and the footer so they get more authority.
> - Make sure no pages are orphaned.
> - Fix broken links.
> - Add related-posts sections to your blog.
>
> Doing this should improve your rankings and traffic.

*What is wrong or missing:* it never looked at the export. It gives a link count with no basis, tells you to use exact-match anchors everywhere, suggests footer link blocks, finds no actual orphan or bad anchor, and promises a ranking gain. The skill's own rules say the opposite on each of these.

---

## With the skill (followed step by step)

**1. Link graph (real script output).** Command: `python scripts/link_graph.py links.csv urls.txt`

```text
pages with internal inlinks: 17
demo-store.example/collections/soy-candles: linking pages 5; top anchor 'soy candles' 4/5; generic anchors 1
demo-store.example/blog/candle-care-guide: linking pages 2; top anchor 'candle care guide' 1/2
demo-store.example/blog/how-to-trim-a-candle-wick: linking pages 2; top anchor 'how to trim a candle wick' 1/2; generic anchors 1
demo-store.example/products/lavender-soy-candle: linking pages 2; top anchor 'lavender soy candle' 1/2; generic anchors 1
... (13 pages with a single linking page, listed in the full output)
orphans (2): demo-store.example/collections/seasonal, demo-store.example/blog/holiday-sale-2022
one linking page (13): demo-store.example/, demo-store.example/collections, ... demo-store.example/products/cedar-soy-candle, demo-store.example/products/vanilla-wax-melt, demo-store.example/products/starter-gift-set, demo-store.example/products/amber-candle-discontinued, ...
```

**2. Audit findings**

| # | Finding | Evidence from the export | Fix |
|---|---|---|---|
| 1 | Two orphans | `/collections/seasonal` and `/blog/holiday-sale-2022` are in the sitemap list; nothing links to them | Seasonal collection: link from `/collections/` and the homepage while in season. Old sale post: decide in the content audit (see example 2) before adding links |
| 2 | Generic anchors on 4 links | "click here" (candle care guide to the wick post; soy vs paraffin to the soy collection), "read more" (sleep scents post to the lavender candle), "here" (care guide to the amber candle) | Replace with descriptive anchors that say what the reader gets (plan below) |
| 3 | A link to a discontinued product | `/blog/candle-care-guide` links to `/products/amber-candle-discontinued` with the anchor "here" | Point it at the final URL: a live successor, or the soy candle collection, not a dead end. Check the live status code first (not in this export, so NOT MEASURED) |
| 4 | Thin linking to money pages | `cedar-soy-candle`, `vanilla-wax-melt` and `starter-gift-set` each have one linking page, the collection page | Add contextual links from related guides (plan below) and a related-products module on product templates |
| 5 | Menu-only dependence | `/about`, `/shipping` and `/blog` have one linking page each, probably the main navigation | Not a problem for utility pages. Confirm the menu links are real `<a href>` elements in the rendered HTML (not in this export, so NOT MEASURED) |

No priority page is more than three clicks from the homepage (homepage to collections to soy candles to product), so depth is not the issue here.

**3. Link plan** (sentences are proposals for the demo; placement is the point)

| Source page | Where (named sentence) | Anchor | Target |
|---|---|---|---|
| /blog/candle-care-guide | "A tidy wick burns cleaner, so [trim it to about 5 mm before every burn]." | trim it to about 5 mm before every burn | /blog/how-to-trim-a-candle-wick |
| /blog/soy-vs-paraffin-candles | "If you decide on soy, [browse our soy candles]." | browse our soy candles | /collections/soy-candles |
| /blog/best-candle-scents-for-sleep | "Lavender is the classic choice; [our hand-poured lavender soy candle] is a good example." | our hand-poured lavender soy candle | /products/lavender-soy-candle |
| /blog/best-candle-scents-for-sleep | "For a woodier bedtime scent, try [the cedar soy candle]." | the cedar soy candle | /products/cedar-soy-candle |
| /blog/candle-care-guide | "Wax melts need different care, see [wax melts]." | wax melts | /collections/wax-melts |
| /blog/candle-care-guide | replace the "here" link to the discontinued amber candle | soy candles | /collections/soy-candles |
| /collections/ and homepage | add a seasonal block while in season | Seasonal candles | /collections/seasonal |

**4. Template fixes:** a related-products module on product pages (cedar, vanilla and the gift set have no sibling links), and breadcrumbs on products and posts.

**5. Donors: NOT MEASURED.** The skill picks donor pages by clicks, impressions and backlinks. The demo has no Search Console or backlink export, so the donors above are chosen only by topical relevance and should be re-ranked once real data exists.

**6. Ship and measure.** Release in batches. Keep similar pages untouched as controls. Re-run the graph after release and compare targets with controls at 4 to 8 weeks. **No ranking gain is promised.**

*Skill rules visible in the answer: never exact-match every anchor, no footer link blocks, name the sentence for each link, label what was not measured, keep controls, no promises.*
