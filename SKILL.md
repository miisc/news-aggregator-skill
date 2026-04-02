---
name: news-aggregator-skill
description: "Comprehensive news aggregator that fetches, filters, and deeply analyzes real-time content from 28 sources including Hacker News, GitHub, Hugging Face Papers, AI Newsletters, WallStreetCN, Weibo, and Podcasts. Use when user requests 'daily scans', 'tech news', 'finance updates', 'AI briefings', 'deep analysis', says '今日简报' to trigger the finance/military/politics briefing, or says '如意如意' to open the interactive menu."
---

# News Aggregator Skill

Fetch real-time news from 28+ sources, generate deep analysis reports in Simplified Chinese.

- **Requirements**: Python 3.12+, `pip install -r requirements.txt`; Playwright for HF/Ben's Bites: `playwright install chromium`
- **Sources reference**: See `references/sources.md` for full source list and selection guide
- **Report format**: See `references/report-template.md` for unified template and source adaptations

---

## 🔄 Universal Workflow

### Step 0 — Keyword Expansion
Expand user input into a rich keyword set. See `references/keyword-expansion.md` for the full prompt and rules.
Skip if user already provided explicit keywords.

### Step B1 — Smart Source Selection (run first)
```bash
python scripts/smart_select.py --keywords "{{expanded_keywords}}"
```
Reason over the JSON output to select 3-6 relevant sources. See `references/sources.md` for selection rules.

### Step B2 — Dynamic Source Discovery (run in parallel with B1)
Reason about sources beyond the known 28 (arXiv, Reddit RSS, industry media, etc.).
```bash
python scripts/dynamic_fetch.py --candidates '{{candidates_json}}' --limit 5
```
Successes auto-saved to `data/learned_sources.json` and available in future Step B1 calls.

### Step 1 — Fetch
```bash
python scripts/fetch_news.py --source <key1,key2,...> --keyword "{{expanded_keywords}}" --no-save
# Add --deep for full article text
```
Merge results from B1 (known sources) + B2 (dynamic sources).

### Step 2 — Generate Report
Format every item using the unified template in `references/report-template.md`. Translate all content to Simplified Chinese.

### Step 3 — Save & Present
Reports are saved to `AiNewGo/Report/YYYY-MM-DD/<topic>_report.md` (project root, outside the skill directory).

---

## 🛠️ Tools

| Script | Key Args |
|---|---|
| `fetch_news.py` | `--source`, `--keyword`, `--limit`, `--deep`, `--outdir` |
| `smart_select.py` | `--keywords`, `--top N` |
| `dynamic_fetch.py` | `--candidates`, `--limit`, `--no-persist` |
| `daily_briefing.py` | `--profile general\|finance\|tech\|social\|ai_daily\|reading_list` |
| `registry_manager.py` | `--list`, `--list-all` |

For daily briefings: run `daily_briefing.py --profile <name>`, then read the corresponding `references/instructions/briefing_<name>.md` before generating the report.

---

## ⚠️ Rules

1. **Language**: ALL output in Simplified Chinese. Keep well-known English proper nouns (ChatGPT, Python, etc.).
2. **Time**: Mandatory field — never skip. Mark as "Unknown Time" if missing.
3. **Anti-Hallucination**: Only use data from fetched JSON. Never invent items.
4. **Smart Fill**: If results < 5 items, supplement from wider range and mark with ⚠️.
5. **Save**: Always save report to `reports/YYYY-MM-DD/` before displaying.

---

## 📋 Interactive Menu

When user says **"如意如意"**: read `references/menu.md`, display it, then execute the selection.
