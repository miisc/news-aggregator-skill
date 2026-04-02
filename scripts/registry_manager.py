"""
Registry manager for dynamically discovered sources.

Persists to data/learned_sources.json (relative to the skill root).
Merges with static SOURCE_REGISTRY in source_registry.py to form
the full source pool used by smart_select.py.

Schema per entry (keyed by URL):
{
  "https://arxiv.org/rss/quant-ph": {
    "name": "arXiv Quantum Physics",
    "fetch_strategy": "rss",          # the strategy that succeeded
    "categories": ["research", "physics", "quantum"],
    "regions": ["global"],
    "languages": ["en"],
    "strengths": "量子计算相关arXiv分类",
    "discovery_reason": "LLM discovery for keywords: 量子计算",
    "first_seen": "2026-04-01",
    "last_success": "2026-04-01T03:10:00",
    "success_count": 3,
    "fail_count": 0,
    "avg_items": 8.0,
    "status": "active"               # active | unreliable
  }
}
"""

import json
import os
from datetime import datetime

# Path relative to this file: ../data/learned_sources.json
_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
_REGISTRY_PATH = os.path.join(_DATA_DIR, "learned_sources.json")

# A source is marked unreliable after this many consecutive failures
FAIL_THRESHOLD = 3


def _load() -> dict:
    if not os.path.exists(_REGISTRY_PATH):
        return {}
    try:
        with open(_REGISTRY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def _save(data: dict) -> None:
    os.makedirs(_DATA_DIR, exist_ok=True)
    with open(_REGISTRY_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def record_success(
    url: str,
    name: str,
    fetch_strategy: str,
    categories: list,
    item_count: int,
    discovery_reason: str = "",
    regions: list = None,
    languages: list = None,
) -> None:
    """
    Called by dynamic_fetch.py after a candidate URL is successfully fetched.
    Creates a new entry or updates an existing one.
    """
    data = _load()
    now = datetime.now().isoformat(timespec="seconds")
    today = datetime.now().strftime("%Y-%m-%d")

    if url in data:
        entry = data[url]
        prev_avg = entry.get("avg_items", item_count)
        prev_count = entry.get("success_count", 0)
        entry["last_success"] = now
        entry["success_count"] = prev_count + 1
        entry["fail_count"] = 0  # reset on success
        entry["avg_items"] = round((prev_avg * prev_count + item_count) / (prev_count + 1), 1)
        entry["status"] = "active"
        # Update strategy if a better one succeeded
        entry["fetch_strategy"] = fetch_strategy
    else:
        data[url] = {
            "name": name,
            "fetch_strategy": fetch_strategy,
            "categories": categories,
            "regions": regions or ["global"],
            "languages": languages or ["en"],
            "strengths": discovery_reason,
            "discovery_reason": discovery_reason,
            "first_seen": today,
            "last_success": now,
            "success_count": 1,
            "fail_count": 0,
            "avg_items": float(item_count),
            "status": "active",
        }

    _save(data)


def record_failure(url: str) -> None:
    """
    Called by dynamic_fetch.py when all strategies fail for a candidate URL.
    Increments fail_count; marks unreliable after FAIL_THRESHOLD.
    """
    data = _load()
    if url not in data:
        # Never succeeded before — don't bother persisting
        return

    entry = data[url]
    entry["fail_count"] = entry.get("fail_count", 0) + 1
    if entry["fail_count"] >= FAIL_THRESHOLD:
        entry["status"] = "unreliable"

    _save(data)


def get_all_active() -> dict:
    """Return all active (non-unreliable) learned sources, keyed by URL."""
    return {url: meta for url, meta in _load().items() if meta.get("status") != "unreliable"}


def get_summary_for_llm() -> list:
    """
    Return compact list of active learned sources for LLM consumption.
    Each dict uses the same schema as source_registry.get_summary_for_llm().
    """
    summary = []
    for url, meta in get_all_active().items():
        summary.append({
            "key": url,                       # URL used as key for learned sources
            "name": meta["name"],
            "categories": meta.get("categories", []),
            "regions": meta.get("regions", ["global"]),
            "strengths": meta.get("strengths", meta.get("discovery_reason", "")),
            "weaknesses": "",
            "source_type": "learned",         # distinguish from static registry
            "success_count": meta.get("success_count", 0),
            "avg_items": meta.get("avg_items", 0),
        })
    # Sort by success_count descending so most reliable sources appear first
    summary.sort(key=lambda x: x["success_count"], reverse=True)
    return summary


def get_entry(url: str) -> dict | None:
    """Return a single learned source entry by URL."""
    return _load().get(url)


def list_all(include_unreliable: bool = False) -> list:
    """Print-friendly listing of all learned sources."""
    data = _load()
    result = []
    for url, meta in data.items():
        if not include_unreliable and meta.get("status") == "unreliable":
            continue
        result.append({
            "url": url,
            **meta,
        })
    result.sort(key=lambda x: x.get("success_count", 0), reverse=True)
    return result


if __name__ == "__main__":
    # CLI: python registry_manager.py --list
    import argparse, sys
    parser = argparse.ArgumentParser(description="Manage learned source registry")
    parser.add_argument("--list", action="store_true", help="List all learned sources")
    parser.add_argument("--list-all", action="store_true", help="List including unreliable")
    args = parser.parse_args()

    if args.list or args.list_all:
        entries = list_all(include_unreliable=args.list_all)
        if not entries:
            print("No learned sources yet.")
        else:
            print(json.dumps(entries, indent=2, ensure_ascii=False))
    else:
        parser.print_help()
