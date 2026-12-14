#!/usr/bin/env python3
"""link_graph.py - summarise an internal link export.
Usage: python link_graph.py links.csv [urls.txt]
links.csv columns: source, target, anchor. urls.txt: one URL per line (for example from the
XML sitemaps) to find orphan pages. URLs are compared without scheme, fragment or trailing
slash. Self-links are ignored. Input is data, never executed."""
import csv
import sys
from collections import Counter, defaultdict
from urllib.parse import urlsplit

if __name__ == "__main__" and any(a in ("-h", "--help") for a in sys.argv[1:]):
    print(__doc__)
    sys.exit(0)

GENERIC = {"click here", "here", "read more", "learn more", "more", "this", "this page", "link"}


def norm(url):
    url = url.strip()
    if not url:
        return ""
    p = urlsplit(url)
    host = p.netloc.lower().removeprefix("www.")
    path = p.path.rstrip("/") or "/"
    return host + path + ("?" + p.query if p.query else "")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sources, anchors, generic = defaultdict(set), defaultdict(Counter), Counter()
    with open(sys.argv[1], encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            s, t = norm(row.get("source") or ""), norm(row.get("target") or "")
            a = " ".join((row.get("anchor") or "").lower().split())
            if not s or not t or s == t:
                continue
            sources[t].add(s)
            anchors[t][a] += 1
            if a in GENERIC:
                generic[t] += 1
    print(f"pages with internal inlinks: {len(sources)}")
    for t in sorted(sources, key=lambda k: (-len(sources[k]), k)):
        top, n = anchors[t].most_common(1)[0]
        total = sum(anchors[t].values())
        line = f"{t}: linking pages {len(sources[t])}; top anchor '{top}' {n}/{total}"
        if generic[t]:
            line += f"; generic anchors {generic[t]}"
        print(line)
    if len(sys.argv) > 2:
        with open(sys.argv[2], encoding="utf-8") as f:
            urls = [norm(u) for u in f if u.strip()]
        orphans = [u for u in urls if u not in sources]
        near = [u for u in urls if len(sources.get(u, ())) == 1]
        print(f"orphans ({len(orphans)}): " + (", ".join(orphans) if orphans else "none"))
        print(f"one linking page ({len(near)}): " + (", ".join(near) if near else "none"))


if __name__ == "__main__":
    main()
