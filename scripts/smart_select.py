"""
smart_select.py — Merge static + learned source registries and output a
metadata summary for LLM-driven source selection (Step B1).

Usage:
  # Output full source summary as JSON (for LLM to reason over):
  python3 scripts/smart_select.py --keywords "AI,LLM,量子计算"

  # Show only sources relevant to given categories:
  python3 scripts/smart_select.py --keywords "比特币,加密货币" --top 6

Output (stdout): JSON object with two keys:
  {
    "keywords": ["AI", "LLM", "量子计算"],
    "available_sources": [
      {
        "key": "hackernews",
        "name": "Hacker News",
        "categories": ["tech", "ai", ...],
        "regions": ["global"],
        "strengths": "...",
        "weaknesses": "...",
        "source_type": "static"     // or "learned"
        // learned sources also include: success_count, avg_items
      },
      ...
    ],
    "total": 35
  }

The LLM reads this output and performs Step B1 reasoning:
  - Select 3-6 most relevant source keys for the given keywords
  - Output {"selected": [...], "skip": [...], "reasoning": "..."}
  - Pass selected keys to fetch_news.py --source <key1,key2,...>
"""

import argparse
import json
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

import source_registry
import registry_manager


def build_merged_summary(keywords: list[str] | None = None, top: int | None = None) -> dict:
    """
    Merge static registry + active learned sources into a single list.
    Optionally pre-filter by keyword relevance to reduce LLM context size.
    """
    static_sources = source_registry.get_summary_for_llm()
    for s in static_sources:
        s["source_type"] = "static"

    learned_sources = registry_manager.get_summary_for_llm()
    # learned entries already have source_type = "learned"

    all_sources = static_sources + learned_sources

    # Optional: pre-filter by keyword overlap with categories/strengths
    # This reduces noise in the LLM prompt when the keyword set is narrow.
    if keywords:
        kw_lower = [k.lower() for k in keywords]

        def relevance_score(source: dict) -> int:
            score = 0
            cats = " ".join(source.get("categories", [])).lower()
            strengths = source.get("strengths", "").lower()
            name = source.get("name", "").lower()
            combined = cats + " " + strengths + " " + name
            for kw in kw_lower:
                if kw in combined:
                    score += 2
                # Partial match on word stem (naive: first 4 chars)
                elif any(kw[:4] in word for word in combined.split() if len(word) >= 4):
                    score += 1
            return score

        # Always include all static sources (28 is manageable for LLM context)
        # For learned sources, only include those with relevance_score > 0
        filtered_learned = [s for s in learned_sources if relevance_score(s) > 0]
        all_sources = static_sources + filtered_learned

    # If --top requested, sort by relevance and truncate
    if top and keywords:
        kw_lower = [k.lower() for k in keywords]

        def score(source):
            cats = " ".join(source.get("categories", [])).lower()
            strengths = source.get("strengths", "").lower()
            count = sum(1 for kw in kw_lower if kw in cats or kw in strengths)
            # Boost learned sources by success_count
            if source.get("source_type") == "learned":
                count += source.get("success_count", 0) * 0.1
            return count

        all_sources = sorted(all_sources, key=score, reverse=True)[:top]

    return {
        "keywords": keywords or [],
        "available_sources": all_sources,
        "total": len(all_sources),
        "learned_count": len(learned_sources),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Output merged source metadata summary for LLM source selection."
    )
    parser.add_argument(
        "--keywords",
        default="",
        help="Comma-separated expanded keywords (output of Step 0)",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=None,
        help="If set, return only top-N most relevant sources (sorted by keyword match)",
    )
    parser.add_argument(
        "--categories",
        default="",
        help="Comma-separated category filter (e.g. 'finance,china')",
    )
    args = parser.parse_args()

    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()] if args.keywords else []

    summary = build_merged_summary(keywords=keywords or None, top=args.top)

    # Apply category filter if requested
    if args.categories:
        cats = [c.strip().lower() for c in args.categories.split(",") if c.strip()]
        summary["available_sources"] = [
            s for s in summary["available_sources"]
            if any(c in [x.lower() for x in s.get("categories", [])] for c in cats)
        ]
        summary["total"] = len(summary["available_sources"])

    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
