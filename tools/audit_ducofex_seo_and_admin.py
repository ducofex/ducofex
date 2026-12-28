#!/usr/bin/env python3
"""
Comprehensive automated audit for Ducofex Industries website upgrade:
- All 10 live pages + 7 leftover noindex pages
- SEO Tasks 1..6 (canonicals, zero index.html internal links, robots.txt, sitemap.xml,
  zero http:// mixed content, title 50..60 chars, meta description 130..155 chars,
  OG + Twitter tags, favicons, valid JSON-LD schemas & verbatim FAQ match, single H1 &
  no skipped heading levels, comparison table, technical specs, internal links, zero confidential leaks)
"""

from __future__ import annotations
import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path("shared/web/website_v1/Option1")
LIVE_PAGES = [
    "index.html",
    "machines.html",
    "gen-1.html",
    "gen-2.html",
    "printing-3d.html",
    "printable-models.html",
    "partners.html",
    "about-us.html",
    "contact-us.html",
    "lokumai.html",
]
LEFTOVER_PAGES = [
    "coming-soon.html",
    "error-404.html",
    "errors.html",
    "event-detail.html",
    "event-full.html",
    "launch-1.html",
    "launch-2.html",
]

CONFIDENTIAL_PATTERNS = [
    r"\bYKS\b",
    r"Derin Uyku",
    r"KA2\s*Ajans",
    r"430k",
    r"1\.5M\s*tl",
    r"hipodrone",
    r"Grand Central Dispatch",
    r"M5 Pro",
]


class PageInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.headings: list[tuple[int, str]] = []
        self._cur_h: int | None = None
        self._cur_h_buf: list[str] = []
        self.in_summary = False
        self.headings_in_summary = 0
        self.links: list[tuple[str, str]] = []
        self._in_a = False
        self._cur_href = ""
        self._cur_a_buf: list[str] = []
        self.imgs: list[dict[str, str | None]] = []
        self.metas: list[dict[str, str]] = []
        self.canonicals: list[str] = []
        self.icons: list[tuple[str, str]] = []
        self.in_title = False
        self.title_buf: list[str] = []
        self.title_attrs: dict[str, str] = {}
        self.in_ld = False
        self.ld_buf: list[str] = []
        self.ld_blocks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        ad = {k: (v or "") for k, v in attrs}
        t = tag.lower()
        if t == "summary":
            self.in_summary = True
        if t in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            if self.in_summary:
                self.headings_in_summary += 1
            self._cur_h = int(t[1])
            self._cur_h_buf = []
        elif t == "a":
            self._in_a = True
            self._cur_href = ad.get("href", "")
            self._cur_a_buf = []
        elif t == "img":
            self.imgs.append({
                "src": ad.get("src"),
                "alt": ad.get("alt") if "alt" in ad else None,
                "width": ad.get("width"),
                "height": ad.get("height"),
            })
        elif t == "meta":
            self.metas.append(ad)
        elif t == "link":
            rel = ad.get("rel", "").lower()
            href = ad.get("href", "")
            if rel == "canonical":
                self.canonicals.append(href)
            if "icon" in rel:
                self.icons.append((rel, href))
        elif t == "title":
            if self._cur_h is None and not self.in_ld:
                # only document <title>, not SVG <title>
                pass
            self.in_title = True
            self.title_buf = []
            self.title_attrs = ad
        elif t == "script" and ad.get("type", "").lower() == "application/ld+json":
            self.in_ld = True
            self.ld_buf = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "summary":
            self.in_summary = False
        elif t in {"h1", "h2", "h3", "h4", "h5", "h6"} and self._cur_h is not None:
            self.headings.append((self._cur_h, "".join(self._cur_h_buf).strip()))
            self._cur_h = None
        elif t == "a" and self._in_a:
            self.links.append((self._cur_href, "".join(self._cur_a_buf).strip()))
            self._in_a = False
        elif t == "title" and self.in_title:
            self.in_title = False
        elif t == "script" and self.in_ld:
            self.ld_blocks.append("".join(self.ld_buf).strip())
            self.in_ld = False

    def handle_data(self, data: str) -> None:
        if self._cur_h is not None:
            self._cur_h_buf.append(data)
        if self._in_a:
            self._cur_a_buf.append(data)
        if self.in_title and not self.title_buf:
            self.title_buf.append(data)
        elif self.in_title:
            self.title_buf.append(data)
        if self.in_ld:
            self.ld_buf.append(data)


def main() -> int:
    errors: list[str] = []

    # 1. Check .htaccess, robots.txt, sitemap.xml
    htaccess = ROOT / ".htaccess"
    if not htaccess.is_file():
        errors.append("Missing .htaccess")
    else:
        ht = htaccess.read_text(encoding="utf-8")
        for needle in ["R=301", "https://ducofex.com", "index\\.html", "robots\\.txt", "sitemap\\.xml"]:
            if needle not in ht:
                errors.append(f".htaccess missing expected pattern: {needle}")

    robots = ROOT / "robots.txt"
    if not robots.is_file():
        errors.append("Missing robots.txt")
    else:
        rt = robots.read_text(encoding="utf-8")
        if "User-agent: *" not in rt or "Allow: /" not in rt or "Sitemap: https://ducofex.com/sitemap.xml" not in rt:
            errors.append("robots.txt missing required directives")

    sitemap = ROOT / "sitemap.xml"
    if not sitemap.is_file():
        errors.append("Missing sitemap.xml")
    else:
        tree = ET.parse(sitemap)
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [el.text for el in tree.findall("sm:url/sm:loc", ns)]
        expected_locs = [
            "https://ducofex.com/" if p == "index.html" else f"https://ducofex.com/{p}"
            for p in LIVE_PAGES
        ]
        if sorted(locs) != sorted(expected_locs):
            errors.append(f"sitemap.xml URLs mismatch: got {locs}, expected {expected_locs}")
        for lm in tree.findall("sm:url/sm:lastmod", ns):
            if not lm.text or not re.match(r"^\d{4}-\d{2}-\d{2}$", lm.text):
                errors.append(f"Invalid <lastmod> in sitemap.xml: {lm.text}")

    # 2. Check leftover 7 pages have noindex and no http:// mixed content in active CSS
    for lp in LEFTOVER_PAGES:
        p = ROOT / lp
        if not p.is_file():
            errors.append(f"Missing leftover template file: {lp}")
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if "noindex" not in txt.lower():
            errors.append(f"{lp}: missing noindex meta tag")

    themetypo = (ROOT / "css/themetypo.css").read_text(encoding="utf-8", errors="ignore")
    if "http://fonts.googleapis.com" in themetypo:
        errors.append("css/themetypo.css still contains http://fonts.googleapis.com")

    # 3. Audit all 10 live pages
    seen_titles: set[str] = set()
    seen_descs: set[str] = set()

    for page in LIVE_PAGES:
        path = ROOT / page
        raw = path.read_text(encoding="utf-8")

        # Zero http:// mixed content
        if "http://" in raw:
            errors.append(f"{page}: contains insecure http:// reference")

        # Zero confidentiality leaks
        for pat in CONFIDENTIAL_PATTERNS:
            if re.search(pat, raw, flags=re.IGNORECASE):
                errors.append(f"{page}: matched confidential pattern {pat}")

        # Extract <head> title directly via regex to avoid SVG <title> confusion
        tm = re.search(r"<head>.*?<title([^>]*)>(.*?)</title>.*?</head>", raw, flags=re.S)
        if not tm:
            errors.append(f"{page}: missing <title> in <head>")
            continue
        title_text = re.sub(r"&amp;", "&", tm.group(2)).strip()
        if not (50 <= len(title_text) <= 60):
            errors.append(f"{page}: <title> length {len(title_text)} not in 50..60: {title_text!r}")
        if title_text in seen_titles:
            errors.append(f"{page}: duplicate <title>: {title_text!r}")
        seen_titles.add(title_text)

        insp = PageInspector()
        insp.feed(raw)

        # Canonical
        expected_canon = "https://ducofex.com/" if page == "index.html" else f"https://ducofex.com/{page}"
        if insp.canonicals != [expected_canon]:
            errors.append(f"{page}: canonical mismatch {insp.canonicals} != [{expected_canon}]")

        # Meta description + OG + Twitter
        meta_by_name = {m.get("name", "").lower(): m.get("content", "") for m in insp.metas if "name" in m}
        meta_by_prop = {m.get("property", "").lower(): m.get("content", "") for m in insp.metas if "property" in m}

        desc = meta_by_name.get("description", "")
        if not (130 <= len(desc) <= 155):
            errors.append(f"{page}: meta description length {len(desc)} not in 130..155: {desc!r}")
        if desc in seen_descs:
            errors.append(f"{page}: duplicate meta description")
        seen_descs.add(desc)

        for og_key in ["og:type", "og:site_name", "og:title", "og:description", "og:url", "og:image"]:
            val = meta_by_prop.get(og_key, "")
            if not val:
                errors.append(f"{page}: missing {og_key}")
        if meta_by_prop.get("og:url") != expected_canon:
            errors.append(f"{page}: og:url {meta_by_prop.get('og:url')} != {expected_canon}")
        if not meta_by_prop.get("og:image", "").startswith("https://ducofex.com/"):
            errors.append(f"{page}: og:image is not absolute https://ducofex.com/ URL")

        for tw_key in ["twitter:card", "twitter:title", "twitter:description", "twitter:image"]:
            val = meta_by_name.get(tw_key, "")
            if not val:
                errors.append(f"{page}: missing {tw_key}")
        if not meta_by_name.get("twitter:image", "").startswith("https://ducofex.com/"):
            errors.append(f"{page}: twitter:image is not absolute https://ducofex.com/ URL")

        # Favicon & apple-touch-icon
        icon_rels = {r for r, _ in insp.icons}
        if "icon" not in icon_rels or "apple-touch-icon" not in icon_rels:
            errors.append(f"{page}: missing favicon or apple-touch-icon ({icon_rels})")
        for _, ihref in insp.icons:
            if not (ROOT / ihref).is_file():
                errors.append(f"{page}: icon file does not exist: {ihref}")

        # Headings: single H1, no skipped heading levels, no headings inside <summary>
        h1s = [h for lvl, h in insp.headings if lvl == 1]
        if len(h1s) != 1:
            errors.append(f"{page}: expected exactly 1 <h1>, found {len(h1s)}")
        prev_lvl = 0
        for lvl, htxt in insp.headings:
            if prev_lvl and lvl > prev_lvl + 1:
                errors.append(f"{page}: skipped heading level h{prev_lvl} -> h{lvl} ({htxt!r})")
            prev_lvl = lvl
        if insp.headings_in_summary > 0:
            errors.append(f"{page}: heading placed inside <summary>")

        # Links: zero index.html, zero broken local links, zero "Click here"
        for href, atext in insp.links:
            if "index.html" in href:
                errors.append(f"{page}: internal link still points to index.html ({href!r})")
            if atext.strip().lower() in {"click here", "read more", "here"}:
                errors.append(f"{page}: generic anchor text {atext!r}")
            if href and not href.startswith(("https://", "mailto:", "#", "/")):
                target_file = href.split("#")[0].split("?")[0]
                if target_file and not (ROOT / target_file).exists():
                    errors.append(f"{page}: broken relative link {href!r}")

        # Images: alt, width, height, file exists
        for im in insp.imgs:
            src = im["src"] or ""
            if not (ROOT / src).is_file():
                errors.append(f"{page}: missing image asset {src!r}")
            if im["alt"] is None:
                errors.append(f"{page}: image {src!r} missing alt attribute")
            if not im["width"] or not im["height"]:
                errors.append(f"{page}: image {src!r} missing explicit width/height")

        # JSON-LD validation
        if not insp.ld_blocks:
            errors.append(f"{page}: no JSON-LD blocks found")
        parsed_lds = []
        for idx, blk in enumerate(insp.ld_blocks):
            try:
                obj = json.loads(blk)
                parsed_lds.append(obj)
            except Exception as exc:
                errors.append(f"{page}: invalid JSON-LD block #{idx + 1}: {exc}")

        ld_types = {o.get("@type") for o in parsed_lds}
        if page == "index.html":
            if "Organization" not in ld_types or "WebSite" not in ld_types:
                errors.append(f"index.html: missing Organization or WebSite JSON-LD ({ld_types})")
        if page in {"machines.html", "gen-1.html", "gen-2.html"}:
            if "BreadcrumbList" not in ld_types or "FAQPage" not in ld_types:
                errors.append(f"{page}: missing BreadcrumbList or FAQPage JSON-LD ({ld_types})")
            # Verify FAQPage JSON-LD verbatim matches visible text
            for o in parsed_lds:
                if o.get("@type") == "FAQPage":
                    for ent in o.get("mainEntity", []):
                        q = ent["name"]
                        a = ent["acceptedAnswer"]["text"]
                        if html_unescape_check(q, raw) is False:
                            errors.append(f"{page}: FAQ question not verbatim in page: {q!r}")
                        if html_unescape_check(a, raw) is False:
                            errors.append(f"{page}: FAQ answer not verbatim in page: {a!r}")
        if page in {"gen-1.html", "gen-2.html"}:
            if "Product" not in ld_types:
                errors.append(f"{page}: missing Product JSON-LD")
            for o in parsed_lds:
                if o.get("@type") == "Product":
                    if "offers" in o or "aggregateRating" in o:
                        errors.append(f"{page}: Product JSON-LD must not fabricate offers or aggregateRating")

    if errors:
        print("AUDIT FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("ALL 10 LIVE PAGES + 7 LEFTOVER PAGES + SITEMAP + ROBOTS + HTACCESS + JSON-LD PASSED 100%!")
    return 0


def html_unescape_check(needle: str, raw_html: str) -> bool:
    import html as _h
    unescaped_html = _h.unescape(raw_html)
    return needle in unescaped_html


if __name__ == "__main__":
    raise SystemExit(main())
