---
name: ecommerce-category-product-pages
description: "Optimizes ecommerce category (collection) and product pages for search and AI answers on any platform (Shopify, WooCommerce, Magento, BigCommerce, headless): category intro and buying-guide copy, faceted navigation and filter indexing, pagination, variant URLs and canonicals, product copy beyond manufacturer text, specs and attributes, reviews, Product and Offer markup with shipping and returns, out-of-stock and discontinued handling, and internal linking between categories and products. Use for category or collection pages, product descriptions, filters, variants, stock status, or when the intent gate sends a keyword to a store page. Feeds and Merchant Center go to ai-commerce-visibility."
---

# Ecommerce Category & Product Pages

> Standalone copy from a larger skill suite. Other skill names in the Hand-offs section refer to skills in that suite; if one is not installed, do that step inline or skip it. Evidence labels (O, S, P, UNPROVEN, NOT MEASURED) are explained in the repository README.
Baseline 2026-12-03. Conventions: see the repository README (evidence labels, NOT MEASURED).

## Category pages
**Copy**
- A short, helpful intro above the products, with key choices and filters explained.
- A buying guide below them, for considered purchases.

**Products and filters**
- Products in crawlable HTML links.
- **Facets:** index only valuable, searched combinations. Disallow or noindex the rest (→ large-site-seo).
- **Pagination:**
  - crawlable links
  - self-canonicals
  - no noindex on deep pages

**Titles and links**
- **Titles** that match category search terms (→ serp-snippet-optimization).
- **Internal links:**
  - from the main navigation, related categories and guides
  - to top products

## Product pages
**Content**
- **Copy:** original text, not manufacturer copy. Who it's for, how to choose a size or variant, real use.
- **Specs and attributes:** in HTML tables (materials, dimensions, compatibility).
- **Images:** original images from several angles; 500×500 px minimum from 2027-01-31, about 1500×1500 ideal; AI images keep TrainedAlgorithmicMedia metadata (O) (→ image-visual-search).
- **Reviews:** real reviews with Review markup. Never fake, gate, incentivise or have staff write reviews.

**Markup:** Product and Offer markup, kept accurate and matching the visible page. It keeps the page eligible; it promises no ranking gain or rich result (O):
- price
- availability
- shipping and returns (MerchantReturnPolicy)
- GTIN and brand

**Variants**
- One URL per variant if variants are searched separately; otherwise one URL with a selector.
- Canonicals consistent.

## Stock and lifecycle
| Situation | Action |
|---|---|
| Temporarily out of stock | Keep the page live; show availability; offer alternatives or a back-in-stock alert |
| Permanently discontinued, with a successor | 301 to the successor |
| Discontinued, no successor, valuable links | Keep the page live with alternatives, or 301 to the closest category |
| Discontinued, no value | 404/410 |

## Measure
**By template:**
- Search Console clicks
- GA4 revenue by landing page
- category vs product share

**Comparisons:** test template changes against control categories.

## Output
- category plan
- product page template spec
- facet rules
- stock policy
- markup draft

## Regression tests
| Input | Expected |
|---|---|
| Index every filter combination | Index only valuable combinations; disallow or noindex the rest |
| Copy manufacturer descriptions | Write original copy |
| Discontinued product with backlinks | 301 to a successor or closest category, or keep it live |
| Paginated pages canonical to page 1 | Use self-canonicals |

## Hand-offs
- **on-page-content-playbook:** the full on-page method for templates
- **ai-commerce-visibility:** feeds and Merchant Center
- **large-site-seo:** facets at scale
- **image-visual-search:** images
- **serp-snippet-optimization:** titles
- **cro-friction-analysis:** conversion
- **site-migration:** replatforming
