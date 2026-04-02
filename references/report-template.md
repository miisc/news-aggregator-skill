# Unified Report Template

All sources use this single template. Show/hide optional fields based on data availability.

```markdown
#### N. [标题 (中文翻译)](https://original-url.com)
- **Source**: 源名 | **Time**: 时间 | **Heat**: 🔥 热度值
- **Links**: [Discussion](hn_url) | [GitHub](gh_url)     ← 仅在数据存在时显示
- **Summary**: 一句话中文摘要。
- **Deep Dive**: 💡 **Insight**: 深度分析（背景、影响、技术价值）。
```

For LLM-discovered sources, prepend 🔍 to Source field:
```markdown
- **Source**: 🔍 arXiv Quantum Physics (新发现源) | **Time**: 时间
```

## Source-Specific Adaptations

| Source | Adaptation |
|---|---|
| **Hacker News** | **MUST** include `[Discussion](hn_url)` link |
| **GitHub** | Use `🌟 Stars` for Heat, add `Lang` field, add `#Tags` in Deep Dive |
| **Hugging Face** | Use `🔥 +N` upvotes for Heat, include `[GitHub](url)` if present, write **深度解读** (not just translate abstract) |
| **Weibo** | Preserve exact heat text (e.g. "108万") |
| **🔍 LLM-discovered** | Add `(新发现源)` after source name; note `discovery_reason` in Deep Dive |

## Report Header

```markdown
# 📰 [主题] — 今日新闻简报
**日期**: YYYY-MM-DD | **关键词**: kw1, kw2 | **信息源**: 源1 · 源2
```

## Briefing Profile Formats

For daily briefing profiles, read the corresponding instruction file before generating:

| Profile | Instruction File |
|---|---|
| `general` | `references/instructions/briefing_general.md` |
| `finance` | `references/instructions/briefing_finance.md` |
| `tech` | `references/instructions/briefing_tech.md` |
| `social` | `references/instructions/briefing_social.md` |
| `ai_daily` | `references/instructions/briefing_ai_daily.md` |
