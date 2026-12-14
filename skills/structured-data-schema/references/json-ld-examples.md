# JSON-LD examples (invented data, example.com only)

Patterns, not templates to paste. Replace every value with what is visible on the page, keep one source of truth (CMS fields), and check against `references/type-guide.md`. Run `python scripts/schema_lint.py PAGE.html` and the Rich Results Test before release.

## 1. Home page: Organization and WebSite in one graph
~~~
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#org",
      "name": "Example Co",
      "url": "https://example.com/",
      "logo": "https://example.com/img/logo-512.png",
      "sameAs": ["https://www.example.org/in/exampleco", "https://www.example.net/exampleco"]
    },
    {
      "@type": "WebSite",
      "@id": "https://example.com/#website",
      "url": "https://example.com/",
      "name": "Example Co",
      "alternateName": "Example",
      "publisher": {"@id": "https://example.com/#org"}
    }
  ]
}
</script>
~~~
- The `@id` is a stable name for the entity, not a page to fetch. Use `https://host/#fragment`, keep it identical on every page that mentions the entity, and reference it as `{"@id": "..."}` elsewhere (author, publisher, provider).
- Site name rules: home page only, one name per domain or subdomain (O: Google site names, updated 2025-12-10).

## 2. One location: LocalBusiness subtype
~~~
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "@id": "https://example.com/locations/riverside/#place",
  "name": "Example Dental Riverside",
  "url": "https://example.com/locations/riverside/",
  "telephone": "+1-555-0100",
  "address": {"@type": "PostalAddress", "streetAddress": "12 Example Street", "addressLocality": "Exampleville", "postalCode": "00000", "addressCountry": "US"},
  "geo": {"@type": "GeoCoordinates", "latitude": 40.12345, "longitude": -74.12345},
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "17:00"}
  ],
  "parentOrganization": {"@id": "https://example.com/#org"}
}
~~~
- Required: name and address. Recommended: telephone, url, geo, openingHoursSpecification (O: Google LocalBusiness, updated 2026-09-08). Use the same name, address and phone as the Business Profile and the visible page.
- No aggregateRating or review here: reviews about the business itself on its own page are ineligible for stars.
- Service-area business that hides its address on the Business Profile: the Google feature needs an address, so do not invent or borrow one; decide with local-seo-playbook whether to mark up at all, or show only the real address the business uses [verify on the live doc].

## 3. Product with Offer and brand
~~~
{
  "@context": "https://schema.org",
  "@type": "Product",
  "@id": "https://example.com/p/trail-shoe/#product",
  "name": "Trail shoe",
  "image": ["https://example.com/img/trail-shoe-1x1.jpg"],
  "sku": "TS-100",
  "brand": {"@type": "Brand", "name": "Example"},
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/p/trail-shoe/",
    "price": "89.00",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition"
  }
}
~~~
- Price, currency and availability must match the visible page and the Merchant Center feed. Generate them from the same data the page uses.
- Add aggregateRating or review only when real customer reviews are shown on the page and collected on your site; never copy a rating from another site.

## 4. Article with author and breadcrumb
~~~
[
  {
    "@context": "https://schema.org",
    "@type": "BlogPosting",
    "headline": "How to choose a trail shoe",
    "datePublished": "2026-11-02T09:00:00+00:00",
    "dateModified": "2026-12-01T09:00:00+00:00",
    "author": {"@type": "Person", "@id": "https://example.com/team/sam/#person", "name": "Sam Example", "url": "https://example.com/team/sam/"},
    "publisher": {"@id": "https://example.com/#org"},
    "image": ["https://example.com/img/guide-16x9.jpg"]
  },
  {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://example.com/"},
      {"@type": "ListItem", "position": 2, "name": "Guides", "item": "https://example.com/guides/"},
      {"@type": "ListItem", "position": 3, "name": "How to choose a trail shoe"}
    ]
  }
]
~~~
- dateModified moves only for real edits; it must agree with any visible "updated" date.
- A real author with a real profile page: link `author` to that Person by `@id`; the profile page can use ProfilePage with mainEntity.

## 5. Pattern checks
- Several blocks or one `@graph` both work. One `@graph` per page makes `@id` references easy to audit.
- Plugins and themes often emit their own Organization or Product: find duplicates before adding yours (view-source or the lint script) and keep one source.
- An FAQPage example is deliberately not shown: it earns no Google rich result. If the user insists, mark up only questions and answers visible on the page.
