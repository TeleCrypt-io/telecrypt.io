#!/usr/bin/env python3
"""Validate the exact generated route and metadata set used by Pages."""

from __future__ import annotations

import argparse
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


REQUIRED_FILES = (
    "404.html",
    "llms.txt",
    "logo-mark.png",
    "favicon-32x32.png",
    "privacy.txt",
    "robots.txt",
    "sitemap-index.xml",
    "sitemap-0.xml",
    "CNAME",
    "export/index.html",
    "export.txt",
)
REQUIRED_ROUTES = (
    "index.html",
    "about/index.html",
    "price/index.html",
    "privacy/index.html",
    "support/index.html",
    "technology/index.html",
    "llms/index.html",
)
SITE_URL = "https://www.telecrypt.io/"
CSS_URL = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.IGNORECASE)


class AssetReferences(HTMLParser):
    """Collect resource URLs without treating navigation links as assets."""

    def __init__(self) -> None:
        super().__init__()
        self.urls: list[str] = []
        self.in_style = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag in ("img", "script", "source") and attributes.get("src"):
            self.urls.append(attributes["src"])
        if tag == "link" and attributes.get("href"):
            rel = (attributes.get("rel") or "").lower().split()
            if set(rel) & {"stylesheet", "icon", "apple-touch-icon", "manifest", "preload", "modulepreload"}:
                self.urls.append(attributes["href"])
        if tag == "meta" and (
            attributes.get("property") == "og:image" or attributes.get("name") == "twitter:image"
        ) and attributes.get("content"):
            self.urls.append(attributes["content"])
        self.urls.extend(match[1] for match in CSS_URL.findall(attributes.get("style") or ""))
        if tag == "style":
            self.in_style = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "style":
            self.in_style = False

    def handle_data(self, data: str) -> None:
        if self.in_style:
            self.urls.extend(match[1] for match in CSS_URL.findall(data))


def fail(message: str) -> None:
    raise SystemExit(f"generated site: {message}")


def validate_assets(root: Path) -> None:
    checked_stylesheets: set[Path] = set()

    def check_reference(source: Path, reference: str) -> None:
        if not reference.strip() or reference.startswith("#"):
            return
        base = urljoin(SITE_URL, source.relative_to(root).as_posix())
        url = urlsplit(urljoin(base, reference))
        if url.scheme not in ("http", "https") or url.netloc != urlsplit(SITE_URL).netloc:
            return
        asset = root / unquote(url.path).lstrip("/")
        if not asset.is_file() or asset.stat().st_size == 0:
            fail(f"{source.relative_to(root)} references missing or empty asset: {reference}")
        if asset.suffix.lower() == ".css" and asset not in checked_stylesheets:
            checked_stylesheets.add(asset)
            for _, css_reference in CSS_URL.findall(asset.read_text(encoding="utf-8")):
                check_reference(asset, css_reference)

    for page in sorted(root.rglob("*.html")):
        parser = AssetReferences()
        parser.feed(page.read_text(encoding="utf-8"))
        parser.close()
        for reference in parser.urls:
            check_reference(page, reference)


def validate(root: Path) -> None:
    if not root.is_dir():
        fail(f"site root is not a directory: {root}")
    for relative in (*REQUIRED_ROUTES, *REQUIRED_FILES):
        path = root / relative
        if not path.is_file() or path.stat().st_size == 0:
            fail(f"required non-empty file is missing: {relative}")
    robots_lines = (root / "robots.txt").read_text(encoding="utf-8").splitlines()
    if "Sitemap: https://www.telecrypt.io/sitemap-index.xml" not in robots_lines:
        fail("robots.txt does not contain the canonical sitemap line")
    if (root / "CNAME").read_text(encoding="utf-8").strip() != "www.telecrypt.io":
        fail("CNAME is not www.telecrypt.io")
    about_html = (root / "about/index.html").read_text(encoding="utf-8")
    if not about_html.lstrip().lower().startswith("<!doctype html>"):
        fail("about page must begin with a doctype")
    schema_marker = 'type="application/ld+json"'
    if about_html.count(schema_marker) != 1:
        fail("about page must contain exactly one JSON-LD document")
    head_start = about_html.find("<head")
    head_end = about_html.find("</head>")
    schema = about_html.find(schema_marker)
    if head_start < 0 or head_end < 0 or not head_start < schema < head_end:
        fail("about JSON-LD must be inside the document head")
    if '"@type":"AboutPage"' not in about_html or '"@type":"Organization"' not in about_html:
        fail("about JSON-LD is missing its page or organization type")
    validate_assets(root)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    validate(parser.parse_args().root)
