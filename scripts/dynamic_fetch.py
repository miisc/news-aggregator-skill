"""
dynamic_fetch.py — Fetch LLM-discovered candidate URLs using generic strategies.

Usage:
  python3 scripts/dynamic_fetch.py --candidates '[{"url":"...","name":"...","type":"rss","reason":"..."}]' --limit 5

Each candidate is tried with strategies in this order:
  rss     → rss_parser.fetch_rss_feed()
  api     → requests.get() + json.loads(), extract title/url fields heuristically
  webpage → requests + BeautifulSoup, extract <a> links from article/list containers

On success, results are persisted to learned_sources.json via registry_manager.
On total failure, failure is recorded so repeated dead sources are auto-retired.

Output: JSON array to stdout (same schema as fetch_news.py output).
"""

import argparse
import json
import sys
import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Allow imports from the same scripts/ directory
sys.path.insert(0, os.path.dirname(__file__))

from rss_parser import fetch_rss_feed, parse_rss_content
import registry_manager

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

FETCH_TIMEOUT = 8  # seconds per attempt


# ── Strategy implementations ──────────────────────────────────────────────────

def _try_rss(url: str, name: str, limit: int) -> list:
    """Try to parse URL as an RSS/Atom feed."""
    return fetch_rss_feed(url, name, limit)


def _try_api(url: str, name: str, limit: int) -> list:
    """
    Try to GET the URL and parse as JSON.
    Heuristically extracts items that have title + url fields.
    Handles common patterns: top-level list, {"items": [...]}, {"data": [...]},
    {"results": [...]}, {"articles": [...]}.
    """
    try:
        resp = requests.get(url, headers=HEADERS, timeout=FETCH_TIMEOUT)
        resp.raise_for_status()
        data = resp.json()
    except Exception:
        return []

    # Unwrap common wrapper keys
    if isinstance(data, dict):
        for wrapper_key in ("items", "data", "results", "articles", "posts", "entries"):
            if wrapper_key in data and isinstance(data[wrapper_key], list):
                data = data[wrapper_key]
                break

    if not isinstance(data, list):
        return []

    items = []
    for entry in data[:limit]:
        if not isinstance(entry, dict):
            continue
        title = (
            entry.get("title")
            or entry.get("name")
            or entry.get("headline")
            or ""
        )
        link = (
            entry.get("url")
            or entry.get("link")
            or entry.get("href")
            or ""
        )
        if not title or not link:
            continue

        pub = entry.get("published_at") or entry.get("pubDate") or entry.get("date") or ""
        items.append({
            "source": name,
            "title": str(title),
            "url": str(link),
            "time": str(pub),
            "heat": "",
            "llm_discovered": True,
        })

    return items


def _try_webpage(url: str, name: str, limit: int) -> list:
    """
    Scrape the URL as an HTML page.
    Looks for article/list containers and extracts headline links.
    """
    try:
        resp = requests.get(url, headers=HEADERS, timeout=FETCH_TIMEOUT)
        resp.raise_for_status()
        resp.encoding = resp.apparent_encoding or "utf-8"
    except Exception:
        return []

    soup = BeautifulSoup(resp.text, "html.parser")

    # Remove noise elements
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    items = []
    seen_urls = set()

    # Strategy: find links inside likely article/list containers
    containers = soup.select(
        "article, .post, .entry, .item, li.news, li.post, "
        "h2 a, h3 a, .title a, .headline a"
    )

    # Fallback: all <a> tags with meaningful text
    if not containers:
        containers = soup.find_all("a", href=True)

    for el in containers:
        if len(items) >= limit:
            break

        # If the element itself is an <a>, use it directly
        if el.name == "a":
            link_tag = el
        else:
            link_tag = el.find("a", href=True)

        if not link_tag:
            continue

        title = link_tag.get_text(strip=True)
        href = link_tag.get("href", "")

        # Normalise relative URLs
        if href.startswith("/"):
            from urllib.parse import urlparse
            parsed = urlparse(url)
            href = f"{parsed.scheme}://{parsed.netloc}{href}"

        if not title or not href.startswith("http") or href in seen_urls:
            continue
        if len(title) < 10:  # skip nav links / single words
            continue

        seen_urls.add(href)
        items.append({
            "source": name,
            "title": title,
            "url": href,
            "time": datetime.now().strftime("%Y-%m-%d"),
            "heat": "",
            "llm_discovered": True,
        })

    return items


# ── Ordered strategy chain ────────────────────────────────────────────────────

_STRATEGY_CHAIN = {
    "rss":     _try_rss,
    "api":     _try_api,
    "webpage": _try_webpage,
}

# When a candidate declares its type, try that first, then fall back to others
_FALLBACK_ORDER = ["rss", "api", "webpage"]


def fetch_candidate(candidate: dict, limit: int) -> tuple[list, str | None]:
    """
    Attempt to fetch a single LLM-discovered candidate.
    Returns (items, successful_strategy) or ([], None) on total failure.
    """
    url = candidate.get("url", "")
    name = candidate.get("name", url)
    hint = candidate.get("type", "")  # LLM hint: rss | api | webpage

    # Build ordered strategy list: hint first, then remaining fallbacks
    order = [hint] if hint in _STRATEGY_CHAIN else []
    for s in _FALLBACK_ORDER:
        if s not in order:
            order.append(s)

    for strategy in order:
        try:
            fn = _STRATEGY_CHAIN[strategy]
            items = fn(url, name, limit)
            if items:
                return items, strategy
        except Exception as e:
            print(f"  [{strategy}] failed for {url}: {e}", file=sys.stderr)
            continue

    return [], None


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Fetch LLM-discovered candidate URLs and persist successful ones."
    )
    parser.add_argument(
        "--candidates",
        required=True,
        help='JSON array: [{"url":"...","name":"...","type":"rss|api|webpage","reason":"...","categories":[...]}]',
    )
    parser.add_argument("--limit", type=int, default=5, help="Max items per source (default 5)")
    parser.add_argument(
        "--no-persist",
        action="store_true",
        help="Skip writing results to learned_sources.json",
    )
    args = parser.parse_args()

    try:
        candidates = json.loads(args.candidates)
    except json.JSONDecodeError as e:
        print(f"Invalid --candidates JSON: {e}", file=sys.stderr)
        sys.exit(1)

    if not isinstance(candidates, list):
        print("--candidates must be a JSON array", file=sys.stderr)
        sys.exit(1)

    all_items = []

    for candidate in candidates:
        url = candidate.get("url", "")
        name = candidate.get("name", url)
        reason = candidate.get("reason", "")
        categories = candidate.get("categories", [])

        if not url:
            continue

        print(f"Trying: {name} ({url})", file=sys.stderr)
        items, strategy = fetch_candidate(candidate, args.limit)

        if items:
            print(f"  ✓ {strategy} → {len(items)} items", file=sys.stderr)
            # Tag items with discovery metadata
            for item in items:
                item["llm_discovered"] = True
                item["discovery_reason"] = reason

            if not args.no_persist:
                registry_manager.record_success(
                    url=url,
                    name=name,
                    fetch_strategy=strategy,
                    categories=categories,
                    item_count=len(items),
                    discovery_reason=reason,
                )

            all_items.extend(items)
        else:
            print(f"  ✗ all strategies failed", file=sys.stderr)
            if not args.no_persist:
                registry_manager.record_failure(url)

    print(json.dumps(all_items, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
