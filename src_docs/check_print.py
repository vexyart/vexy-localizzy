# this_file: src_docs/check_print.py
"""Check the assembled print edition after the strict documentation build."""

import json
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

from selectolax.lexbor import LexborHTMLParser


def check_print(site: Path) -> None:
    page = site / "print_page" / "index.html"
    dom = LexborHTMLParser(page.read_bytes())
    chapters = dom.css(
        "#print-site-page section.print-page[heading-number]:not(.md-section)"
    )
    urls = [
        loc.text for loc in ElementTree.parse(site / "sitemap.xml").findall(".//{*}loc")
    ]
    assert sum(url.endswith("/print_page/") for url in urls) == 1, (
        "Missing or duplicate print route"
    )
    assert len({chapter.id for chapter in chapters}) == len(chapters) == len(urls) - 1
    ids = {node.id for node in dom.css("[id]")}
    for link in dom.css(".md-sidebar--secondary a[href], section#topics li a[href]"):
        href = link.attributes["href"]
        assert not href.startswith("#") or href[1:] in ids, (
            f"Broken print TOC link {href}"
        )
    for node in dom.css('link[rel="stylesheet"], script[src], a[href$=".png"]'):
        url = urlsplit(node.attributes.get("href") or node.attributes["src"])
        assert url.netloc or (page.parent / url.path).is_file(), (
            f"Missing print asset {url.path}"
        )
    index = json.loads((site / "search" / "search_index.json").read_bytes())
    assert all(
        not entry["location"].startswith("print_page/") for entry in index["docs"]
    )
    print(f"Print guide checked: {len(chapters)} chapters")


if __name__ == "__main__":
    check_print(Path(__file__).resolve().parent.parent / "docs")
