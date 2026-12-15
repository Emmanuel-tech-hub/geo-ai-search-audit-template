"""GEO quick check: can AI search engines reach and understand this website?

Checks, for one URL:
  * robots.txt rules for the main AI crawlers (ChatGPT, Claude, Perplexity, Google, Bing...)
  * whether /llms.txt and a sitemap exist
  * homepage basics AI systems rely on: title, meta description, H1, canonical,
    Open Graph, structured data (JSON-LD) types, and the amount of readable text

Standard library only. Output is Markdown you can paste into TEMPLATE.md.

    python scripts/geo_check.py https://example.com
    python scripts/geo_check.py https://example.com --out audit-example.md
"""
from __future__ import annotations

import argparse
import json
import re
import ssl
import sys
import urllib.error
import urllib.request
import urllib.robotparser
from datetime import date
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

UA = "Mozilla/5.0 (compatible; GEO-Audit-Template/1.0; +https://github.com/Emmanuel-tech-hub/geo-ai-search-audit-template)"

AI_CRAWLERS = {
    "GPTBot": "OpenAI training",
    "OAI-SearchBot": "ChatGPT search",
    "ChatGPT-User": "ChatGPT browsing",
    "ClaudeBot": "Anthropic / Claude",
    "Claude-SearchBot": "Claude search",
    "PerplexityBot": "Perplexity",
    "Google-Extended": "Gemini / Google AI",
    "Googlebot": "Google Search & AI Overviews",
    "Bingbot": "Bing / Copilot",
    "Applebot-Extended": "Apple Intelligence",
    "CCBot": "Common Crawl (feeds many models)",
}


def _ssl_context() -> ssl.SSLContext:
    """Use certifi's CA bundle when installed (fixes CERTIFICATE_VERIFY_FAILED on some Windows/macOS Pythons)."""
    try:
        import certifi

        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


SSL_CTX = _ssl_context()
LAST_ERROR = ""


def fetch(url: str, timeout: int = 15) -> tuple[int, str]:
    global LAST_ERROR
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as r:
            return r.status, r.read(2_000_000).decode(r.headers.get_content_charset() or "utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        LAST_ERROR = str(getattr(e, "reason", e))
        return 0, ""


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.meta, self.links, self.h1 = "", {}, {}, []
        self.jsonld, self.text = [], []
        self._in = None
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag in ("script", "style", "noscript"):
            self._skip += 1
            if tag == "script" and a.get("type", "").lower() == "application/ld+json":
                self._in = "jsonld"
                self.jsonld.append("")
        elif tag == "title":
            self._in = "title"
        elif tag == "h1":
            self._in = "h1"
            self.h1.append("")
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "link" and a.get("rel"):
            self.links[a["rel"].lower()] = a.get("href", "")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"):
            self._skip = max(0, self._skip - 1)
        if tag in ("script", "title", "h1"):
            self._in = None

    def handle_data(self, data):
        if self._in == "jsonld":
            self.jsonld[-1] += data
        elif self._in == "title":
            self.title += data
        elif self._in == "h1":
            self.h1[-1] += data
        if not self._skip:
            self.text.append(data)


def schema_types(blocks: list[str]) -> list[str]:
    found = set()

    def walk(node):
        if isinstance(node, dict):
            t = node.get("@type")
            if isinstance(t, str):
                found.add(t)
            elif isinstance(t, list):
                found.update(x for x in t if isinstance(x, str))
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    for b in blocks:
        try:
            walk(json.loads(b))
        except json.JSONDecodeError:
            found.add("(invalid JSON-LD)")
    return sorted(found)


def audit(url: str) -> dict:
    if not urlparse(url).scheme:
        url = "https://" + url
    base = f"{urlparse(url).scheme}://{urlparse(url).netloc}"

    status, html = fetch(url)
    r_status, robots_txt = fetch(base + "/robots.txt")
    l_status, llms = fetch(base + "/llms.txt")

    rp = urllib.robotparser.RobotFileParser()
    rp.parse(robots_txt.splitlines() if r_status == 200 else [])
    crawlers = {bot: rp.can_fetch(bot, url) for bot in AI_CRAWLERS}

    sitemaps = rp.site_maps() or []
    if not sitemaps:
        s_status, _ = fetch(base + "/sitemap.xml")
        sitemaps = [base + "/sitemap.xml"] if s_status == 200 else []

    p = PageParser()
    p.feed(html)
    words = len(re.findall(r"\w+", " ".join(p.text)))

    return {
        "url": url,
        "date": date.today().isoformat(),
        "status": status,
        "https": url.startswith("https://"),
        "robots_found": r_status == 200,
        "crawlers": crawlers,
        "llms_txt": l_status == 200 and len(llms.strip()) > 0,
        "sitemaps": sitemaps,
        "title": p.title.strip(),
        "description": p.meta.get("description", "").strip(),
        "h1": [h.strip() for h in p.h1 if h.strip()],
        "canonical": p.links.get("canonical", ""),
        "og": all(k in p.meta for k in ("og:title", "og:description")),
        "schema": schema_types(p.jsonld),
        "words": words,
    }


def score(r: dict) -> tuple[int, list[str]]:
    """Technical GEO score out of 100, plus the list of fixes."""
    pts, fixes = 0, []

    def check(ok, weight, fix):
        nonlocal pts
        if ok:
            pts += weight
        else:
            fixes.append(fix)

    allowed = sum(r["crawlers"].values())
    pts += round(30 * allowed / len(r["crawlers"]))
    blocked = [b for b, ok in r["crawlers"].items() if not ok]
    if blocked:
        fixes.append(f"Unblock AI crawlers in robots.txt: {', '.join(blocked)}")

    check(r["status"] == 200, 10, f"Homepage returned HTTP {r['status']}, fix so it loads with 200")
    check(r["https"], 5, "Serve the site over HTTPS")
    check(r["llms_txt"], 10, "Add an /llms.txt file that summarises the business for AI systems")
    check(bool(r["sitemaps"]), 5, "Publish a sitemap.xml and reference it in robots.txt")
    check(10 <= len(r["title"]) <= 65, 5, "Write a clear page title (10-65 characters)")
    check(50 <= len(r["description"]) <= 170, 5, "Write a meta description (50-170 characters) that says what you do and where")
    check(len(r["h1"]) == 1, 5, "Use exactly one H1 that names the main service")
    check(bool(r["canonical"]), 5, "Add a canonical link tag")
    check(r["og"], 5, "Add Open Graph title and description")
    check(any(t in r["schema"] for t in ("Organization", "LocalBusiness", "ProfessionalService")) or any("Business" in t for t in r["schema"]), 10,
          "Add Organization or LocalBusiness JSON-LD (name, address, phone, sameAs links)")
    check(r["words"] >= 300, 5, "Add more readable text (300+ words) answering what customers ask")
    return min(pts, 100), fixes


def to_markdown(r: dict) -> str:
    s, fixes = score(r)
    yes = lambda b: "✅" if b else "❌"  # noqa: E731
    rows = "\n".join(f"| {bot} | {AI_CRAWLERS[bot]} | {yes(ok)} {'Allowed' if ok else 'Blocked'} |" for bot, ok in r["crawlers"].items())
    fix_list = "\n".join(f"{i}. {f}" for i, f in enumerate(fixes, 1)) or "No technical blockers found."
    return f"""## Technical GEO check: {r['url']}

*Run on {r['date']} with `scripts/geo_check.py`*

**Technical GEO score: {s}/100**

### AI crawler access (robots.txt {'found' if r['robots_found'] else 'not found, so everything is allowed by default'})

| Crawler | Used by | Access |
| --- | --- | --- |
{rows}

### Page signals

| Check | Result |
| --- | --- |
| Homepage status | {r['status']} |
| HTTPS | {yes(r['https'])} |
| llms.txt | {yes(r['llms_txt'])} |
| Sitemap | {yes(bool(r['sitemaps']))} {', '.join(r['sitemaps'][:2])} |
| Title | {r['title'][:80] or '❌ missing'} |
| Meta description | {(r['description'][:100] + '…') if len(r['description']) > 100 else (r['description'] or '❌ missing')} |
| H1 count | {len(r['h1'])} |
| Canonical | {yes(bool(r['canonical']))} |
| Open Graph | {yes(r['og'])} |
| Structured data | {', '.join(r['schema']) or '❌ none'} |
| Readable words | {r['words']} |

### Priority fixes

{fix_list}
"""


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--out", help="write the Markdown to this file")
    ap.add_argument("--json", action="store_true", help="print raw results as JSON")
    a = ap.parse_args(argv)

    r = audit(a.url)
    if r["status"] == 0:
        hint = "\nTip: run `pip install certifi` and try again." if "CERTIFICATE_VERIFY_FAILED" in LAST_ERROR else ""
        sys.exit(f"Could not reach {r['url']}: {LAST_ERROR}{hint}")
    out = json.dumps(r, indent=2) if a.json else to_markdown(r)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"Saved to {a.out}")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(out)


if __name__ == "__main__":
    main()
