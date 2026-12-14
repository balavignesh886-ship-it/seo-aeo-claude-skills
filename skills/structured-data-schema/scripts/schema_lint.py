#!/usr/bin/env python3
"""Lint JSON-LD structured data in an HTML file.

Usage: python schema_lint.py PAGE.html

Reads every script type="application/ld+json" block (data only, nothing is
executed or fetched) and reports:
  1. JSON parse errors (block number and position).
  2. The @type values found, including nodes inside @graph and nested nodes.
  3. Missing required properties, from the small built-in table below.
     The table is a SNAPSHOT of Google's documentation as read on 2026-12-14
     (gallery updated 2026-10-16). Re-check the live docs before relying on it.
     A missing recommended property is never reported here.
  4. FAQPage and HowTo, with a note: Google shows no rich result for them.
  5. Self-serving review warning: AggregateRating or Review on a LocalBusiness
     or Organization node (Google's review snippet doc, 2026-09-08).
Exit code: 1 if any parse error or missing required property, else 0.
A pass is not a promise of a rich result: confirm in the Rich Results Test.
"""
import json
import re
import sys
from html.parser import HTMLParser

if __name__ == "__main__" and any(a in ("-h", "--help") for a in sys.argv[1:]):
    print(__doc__)
    sys.exit(0)

SNAPSHOT = "2026-12-14"
# type -> (required all, [any-of groups]); "|" inside a name means either one.
RULES = {
    "WebSite": (["name", "url"], []),
    "LocalBusiness": (["name", "address"], []),
    "Product": (["name"], [["review", "aggregateRating", "offers"]]),
    "Offer": (["price|priceSpecification"], []),
    "Review": (["author", "reviewRating"], []),
    "AggregateRating": (["ratingValue"], [["ratingCount", "reviewCount"]]),
    "BreadcrumbList": (["itemListElement"], []),
    "ListItem": (["position"], []),
    "Event": (["name", "startDate", "location"], []),
    "JobPosting": (["title", "description", "datePosted", "hiringOrganization"], []),
    "Recipe": (["name", "image"], []),
    "VideoObject": (["name", "thumbnailUrl", "uploadDate"], []),
    "Course": (["name", "description"], []),
    "SoftwareApplication": (["name", "offers"], [["aggregateRating", "review"]]),
    "Dataset": (["name", "description"], []),
    "ProfilePage": (["mainEntity"], []),
    "DiscussionForumPosting": (["author", "datePublished"], [["text", "image", "video"]]),
    "QAPage": (["mainEntity"], []),
}
ALIASES = {  # subtype -> rule key (small list; extend as needed)
    "Restaurant": "LocalBusiness", "Store": "LocalBusiness", "Dentist": "LocalBusiness",
    "Physician": "LocalBusiness", "HealthAndBeautyBusiness": "LocalBusiness",
    "HomeAndConstructionBusiness": "LocalBusiness", "ProfessionalService": "LocalBusiness",
    "AutoRepair": "LocalBusiness", "LegalService": "LocalBusiness", "Hotel": "LocalBusiness",
    "Bakery": "LocalBusiness", "CafeOrCoffeeShop": "LocalBusiness", "BarOrPub": "LocalBusiness",
    "FoodEstablishment": "LocalBusiness", "Plumber": "LocalBusiness", "Electrician": "LocalBusiness",
    "RealEstateAgent": "LocalBusiness", "HairSalon": "LocalBusiness", "Attorney": "LocalBusiness",
    "MobileApplication": "SoftwareApplication", "WebApplication": "SoftwareApplication",
}
NO_RICH = {"FAQPage", "HowTo"}
SELF = {"LocalBusiness", "Organization"}


class Blocks(HTMLParser):
    def __init__(self):
        HTMLParser.__init__(self)
        self.on, self.blocks = False, []

    def handle_starttag(self, tag, attrs):
        if tag == "script" and (dict(attrs).get("type") or "").lower() == "application/ld+json":
            self.on = True
            self.blocks.append("")

    def handle_endtag(self, tag):
        if tag == "script":
            self.on = False

    def handle_data(self, data):
        if self.on:
            self.blocks[-1] += data


def types_of(node):
    t = node.get("@type")
    return [t] if isinstance(t, str) else [x for x in (t or []) if isinstance(x, str)]


def walk(obj):
    if isinstance(obj, dict):
        yield obj
        for v in obj.values():
            for n in walk(v):
                yield n
    elif isinstance(obj, list):
        for v in obj:
            for n in walk(v):
                yield n


def has(node, name):
    return any(k in node and node[k] not in (None, "", [], {}) for k in name.split("|"))


def lint(path):
    html = open(path, encoding="utf-8", errors="replace").read()
    p = Blocks()
    p.feed(html)
    found, issues, notes, errors = [], [], [], 0
    for i, raw in enumerate(p.blocks, 1):
        try:
            data = json.loads(raw)
        except ValueError as exc:
            errors += 1
            print("PARSE ERROR block %d: %s" % (i, exc))
            continue
        for node in walk(data):
            for t in types_of(node):
                found.append(t)
                label = "%s (block %d)" % (t, i)
                if t in NO_RICH:
                    notes.append("%s: no Google rich result (FAQ stopped 2026-05-07; HowTo ended 2023). Keep only if accurate and wanted." % label)
                key = t if t in RULES else ALIASES.get(t)
                if key:
                    need, anyof = RULES[key]
                    miss = [n for n in need if not has(node, n)]
                    miss += ["one of " + "/".join(g) for g in anyof if not any(has(node, n) for n in g)]
                    if key == "JobPosting" and not has(node, "jobLocation") and node.get("jobLocationType") != "TELECOMMUTE":
                        miss.append("jobLocation")
                    if key == "BreadcrumbList" and isinstance(node.get("itemListElement"), list) and len(node["itemListElement"]) < 2:
                        miss.append("at least 2 ListItem entries")
                    if miss:
                        issues.append("%s: missing %s" % (label, ", ".join(miss)))
                if (t in SELF or key == "LocalBusiness") and (has(node, "aggregateRating") or has(node, "review")):
                    notes.append("%s: review markup on the business's own page is not eligible for stars (self-serving); check the doc." % label)
    return p.blocks, found, issues, notes, errors


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    blocks, found, issues, notes, errors = lint(sys.argv[1])
    print("JSON-LD blocks: %d" % len(blocks))
    counts = {}
    for t in found:
        counts[t] = counts.get(t, 0) + 1
    print("@type found: " + (", ".join("%s x%d" % (t, c) for t, c in sorted(counts.items())) or "none"))
    print("Required-property table: snapshot of %s (re-check live docs)." % SNAPSHOT)
    skipped = sorted(t for t in counts if t not in RULES and t not in ALIASES)
    if skipped:
        print("Not checked (not in the table): " + ", ".join(skipped))
    for x in issues:
        print("MISSING " + x)
    for x in notes:
        print("NOTE " + x)
    if not issues and not errors:
        print("No missing required properties in the types the table covers (not a rich-result promise).")
    sys.exit(1 if (issues or errors) else 0)


if __name__ == "__main__":
    main()
