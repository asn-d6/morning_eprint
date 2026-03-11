#!/usr/bin/env python3
"""Fetch new ePrint papers from RSS, filter out seen IDs, output JSON."""

import json
import sys
import xml.etree.ElementTree as ET
from urllib.error import URLError
from urllib.request import Request, urlopen

RSS_URL = "https://eprint.iacr.org/rss/rss.xml"
DC_NS = "{http://purl.org/dc/elements/1.1/}"
DEFAULT_SEEN = "seen_papers.txt"


def load_seen(path):
    seen = set()
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    seen.add(line)
    except FileNotFoundError:
        pass
    return seen


def fetch_papers(seen):
    req = Request(RSS_URL, headers={"User-Agent": "morning-eprint/1.0"})
    with urlopen(req, timeout=30) as resp:
        tree = ET.parse(resp)

    papers = []
    for item in tree.findall(".//item"):
        link = item.findtext("link", "").strip()
        paper_id = "/".join(link.rstrip("/").split("/")[-2:])
        if paper_id in seen:
            continue
        authors = [c.text.strip() for c in item.findall(f"{DC_NS}creator") if c.text]
        abstract = item.findtext("description", "").replace("\r", "").strip()
        papers.append({
            "id": paper_id,
            "title": item.findtext("title", "").strip(),
            "authors": authors,
            "abstract": abstract,
            "category": item.findtext("category", "").strip(),
            "url": link,
        })
    return papers


def main():
    seen_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SEEN
    try:
        seen = load_seen(seen_path)
        papers = fetch_papers(seen)
    except (URLError, ET.ParseError) as e:
        print(f"Error fetching ePrint RSS: {e}", file=sys.stderr)
        sys.exit(1)
    json.dump(papers, sys.stdout, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
