#!/usr/bin/env python3
"""page_outline.py - show the outline and structure of saved HTML pages side by side.
Usage: python page_outline.py page1.html [page2.html ...]
For each file prints the title, H1-H3 headings, visible word count, list, table and image
counts, and schema.org types found in JSON-LD. Script, style and template contents are
skipped. Input is data, never executed."""
import json
import re
import sys
from html.parser import HTMLParser

if __name__ == "__main__" and any(a in ("-h", "--help") for a in sys.argv[1:]):
    print(__doc__)
    sys.exit(0)

SKIP = {"script", "style", "noscript", "template"}
WORD_RE = re.compile(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?")


class Outline(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.heads, self.text, self.ld = "", [], [], []
        self.counts = {"ul": 0, "ol": 0, "table": 0, "img": 0}
        self.skip, self.cur = [], None

    def handle_starttag(self, tag, attrs):
        if tag in self.counts:
            self.counts[tag] += 1
        if tag == "script" and (dict(attrs).get("type") or "").lower() == "application/ld+json":
            self.cur = ["ld", []]
        elif tag in ("title", "h1", "h2", "h3"):
            self.cur = [tag, []]
        if tag in SKIP:
            self.skip.append(tag)

    def handle_endtag(self, tag):
        if self.skip and tag == self.skip[-1]:
            self.skip.pop()
        if self.cur and tag == ("script" if self.cur[0] == "ld" else self.cur[0]):
            text = " ".join("".join(self.cur[1]).split())
            if self.cur[0] == "ld":
                self.ld.append(text)
            elif self.cur[0] == "title":
                self.title = text
            else:
                self.heads.append((self.cur[0], text))
            self.cur = None

    def handle_data(self, data):
        if self.cur:
            self.cur[1].append(data)
        if not self.skip and not (self.cur and self.cur[0] == "title"):
            self.text.append(data)


def schema_types(blob):
    try:
        data = json.loads(blob)
    except ValueError:
        return ["invalid JSON-LD"]
    found, items = [], data if isinstance(data, list) else [data]
    while items:
        item = items.pop(0)
        if isinstance(item, dict):
            t = item.get("@type")
            if t:
                found.extend(t if isinstance(t, list) else [t])
            items.extend(v for v in item.get("@graph", []) if isinstance(v, dict))
    return found


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for path in sys.argv[1:]:
        page = Outline()
        with open(path, encoding="utf-8", errors="replace") as f:
            page.feed(f.read())
        words = len(WORD_RE.findall(" ".join(page.text)))
        schema = [t for blob in page.ld for t in schema_types(blob)]
        c = page.counts
        print(f"== {path}")
        print(f"title: {page.title}")
        for tag, text in page.heads:
            print(f"  {tag}: {text}")
        print(f"words: {words}; lists: {c['ul'] + c['ol']}; tables: {c['table']}; "
              f"images: {c['img']}; schema: {', '.join(schema) if schema else 'none'}")


if __name__ == "__main__":
    main()
