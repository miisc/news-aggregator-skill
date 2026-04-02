"""
Static source registry for all 28 known news sources.
Each entry defines metadata used by smart_select.py for LLM-driven source selection,
and fetch_chain for ordered fallback fetching strategies.

fetch_chain strategy names map to STRATEGY_MAP in fetch_news.py:
  algolia_api  - HN Algolia search API
  ajax_api     - Weibo AJAX hot-search endpoint
  public_api   - Non-official JSON endpoints (V2EX, WallStreetCN, Tencent)
  html_scrape  - BeautifulSoup HTML scraping
  rss          - RSS/Atom feed via rss_parser
  playwright   - Headless browser (slowest, used only when necessary)
"""

SOURCE_REGISTRY = {
    # ── Global / Tech News ────────────────────────────────────────────
    "hackernews": {
        "name": "Hacker News",
        "categories": ["tech", "ai", "startup", "global", "programming"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["algolia_api", "html_scrape"],
        "strengths": "深度技术讨论、AI前沿、创业、开源项目",
        "weaknesses": "中文内容极少，娱乐/社会话题覆盖弱",
    },
    "github": {
        "name": "GitHub Trending",
        "categories": ["tech", "opensource", "programming", "ai"],
        "regions": ["global"],
        "languages": ["en", "zh"],
        "fetch_chain": ["html_scrape"],
        "strengths": "最新开源项目趋势、代码工具、框架",
        "weaknesses": "仅项目维度，无新闻/分析内容",
    },
    "producthunt": {
        "name": "Product Hunt",
        "categories": ["startup", "product", "tech", "global"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "最新产品发布、SaaS工具、创业项目",
        "weaknesses": "偏西方产品，缺乏深度分析",
    },
    "v2ex": {
        "name": "V2EX",
        "categories": ["tech", "china", "programming", "dev"],
        "regions": ["cn"],
        "languages": ["zh"],
        "fetch_chain": ["public_api"],
        "strengths": "中国开发者社区热点、工具讨论",
        "weaknesses": "内容偏个人经验，新闻时效性一般",
    },

    # ── China News ────────────────────────────────────────────────────
    "36kr": {
        "name": "36氪",
        "categories": ["startup", "china", "finance", "tech", "investment"],
        "regions": ["cn"],
        "languages": ["zh"],
        "fetch_chain": ["html_scrape"],
        "strengths": "中国创投、融资、科技公司新闻",
        "weaknesses": "部分内容需付费，更新频率中等",
    },
    "wallstreetcn": {
        "name": "华尔街见闻",
        "categories": ["finance", "market", "china", "global", "economy"],
        "regions": ["cn", "global"],
        "languages": ["zh"],
        "fetch_chain": ["public_api"],
        "strengths": "全球金融市场实时资讯、宏观经济、A股港股美股",
        "weaknesses": "技术/AI内容较少",
    },
    "tencent": {
        "name": "腾讯新闻",
        "categories": ["news", "china", "social", "entertainment", "politics"],
        "regions": ["cn"],
        "languages": ["zh"],
        "fetch_chain": ["public_api"],
        "strengths": "中国综合新闻、社会事件、政策动态",
        "weaknesses": "内容广泛但深度有限",
    },
    "weibo": {
        "name": "微博热搜",
        "categories": ["social", "china", "entertainment", "trending", "politics"],
        "regions": ["cn"],
        "languages": ["zh"],
        "fetch_chain": ["ajax_api"],
        "strengths": "中国实时舆论、社会热点、娱乐八卦",
        "weaknesses": "内容碎片化，真实性参差不齐",
    },

    # ── AI / Research ─────────────────────────────────────────────────
    "huggingface": {
        "name": "Hugging Face Daily Papers",
        "categories": ["ai", "research", "ml", "deep_learning", "nlp"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["playwright"],
        "strengths": "最新AI学术论文、模型发布、研究进展",
        "weaknesses": "纯学术，需要专业背景理解",
    },
    "ai_newsletters": {
        "name": "AI Newsletters (Aggregate)",
        "categories": ["ai", "newsletter", "tech", "llm"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "AI行业综合内参，多角度观点",
        "weaknesses": "更新频率低（日/周），时效性差",
    },
    "bensbites": {
        "name": "Ben's Bites",
        "categories": ["ai", "newsletter", "llm", "startup"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["playwright", "rss"],
        "strengths": "每日AI产品和研究精选",
        "weaknesses": "受Cloudflare保护，抓取不稳定",
    },
    "interconnects": {
        "name": "Interconnects (Nathan Lambert)",
        "categories": ["ai", "newsletter", "rlhf", "research"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "RLHF/对齐领域深度分析",
        "weaknesses": "更新不频繁，内容较专业",
    },
    "oneusefulthing": {
        "name": "One Useful Thing (Ethan Mollick)",
        "categories": ["ai", "newsletter", "education", "productivity"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "AI实用应用、教育影响、工作效率",
        "weaknesses": "视角单一（学术视角）",
    },
    "chinai": {
        "name": "ChinAI (Jeffrey Ding)",
        "categories": ["ai", "china", "policy", "newsletter"],
        "regions": ["cn", "global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "中国AI政策、研究、产业分析（英文）",
        "weaknesses": "更新频率低",
    },
    "memia": {
        "name": "Memia",
        "categories": ["ai", "newsletter", "tech"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "AI技术趋势追踪",
        "weaknesses": "影响力相对较小",
    },
    "aitoroi": {
        "name": "AI to ROI",
        "categories": ["ai", "newsletter", "business", "enterprise"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "AI商业落地、企业应用案例",
        "weaknesses": "偏商业，技术深度有限",
    },
    "kdnuggets": {
        "name": "KDnuggets",
        "categories": ["ai", "data_science", "ml", "tutorial"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "数据科学/ML教程和新闻，受众广",
        "weaknesses": "内容偏入门，前沿性不足",
    },
    "latentspace_ainews": {
        "name": "Latent Space AINews",
        "categories": ["ai", "newsletter", "research", "llm"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "每日AI新闻汇总（swyx出品），覆盖面广",
        "weaknesses": "内容密度高，需要筛选",
    },

    # ── Podcasts ──────────────────────────────────────────────────────
    "podcasts": {
        "name": "Podcasts (Aggregate)",
        "categories": ["podcast", "deep_read", "tech", "ai", "philosophy"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "深度对话、长篇思考",
        "weaknesses": "无文字内容，仅标题/摘要",
    },
    "lexfridman": {
        "name": "Lex Fridman Podcast",
        "categories": ["podcast", "ai", "science", "philosophy", "tech"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "顶级嘉宾深度访谈（AI、科学、人文）",
        "weaknesses": "更新不规律，单集时长极长",
    },
    "80000hours": {
        "name": "80,000 Hours Podcast",
        "categories": ["podcast", "philosophy", "career", "existential_risk"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "职业选择、AI风险、长期主义思考",
        "weaknesses": "内容偏哲学/伦理，与新闻时效性无关",
    },
    "latentspace": {
        "name": "Latent Space Podcast",
        "categories": ["podcast", "ai", "research", "engineering"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "AI工程师/研究者访谈，技术深度强",
        "weaknesses": "受众偏专业，更新不频繁",
    },

    # ── Essays ────────────────────────────────────────────────────────
    "essays": {
        "name": "Essays (Aggregate)",
        "categories": ["essay", "deep_read", "philosophy", "productivity"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "深度长文、思想性强",
        "weaknesses": "更新极慢，与时事新闻无关",
    },
    "paulgraham": {
        "name": "Paul Graham Essays",
        "categories": ["essay", "startup", "philosophy", "programming"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "创业、编程、思维方式经典长文",
        "weaknesses": "更新极少（年/篇），内容偏长",
    },
    "waitbutwhy": {
        "name": "Wait But Why",
        "categories": ["essay", "philosophy", "science", "deep_read"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "深度科普长文，覆盖AI、人类未来等话题",
        "weaknesses": "更新极慢",
    },
    "jamesclear": {
        "name": "James Clear",
        "categories": ["essay", "productivity", "habits", "self_improvement"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "习惯养成、个人成长实用文章",
        "weaknesses": "与新闻/时事无关",
    },
    "farnamstreet": {
        "name": "Farnam Street",
        "categories": ["essay", "mental_models", "decision_making", "deep_read"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "决策框架、心智模型、深度阅读",
        "weaknesses": "与新闻/时事无关",
    },
    "scottyoung": {
        "name": "Scott Young",
        "categories": ["essay", "learning", "productivity", "self_improvement"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "学习方法、技能提升",
        "weaknesses": "与新闻/时事无关",
    },
    "dankoe": {
        "name": "Dan Koe",
        "categories": ["essay", "creator_economy", "productivity", "philosophy"],
        "regions": ["global"],
        "languages": ["en"],
        "fetch_chain": ["rss"],
        "strengths": "创作者经济、个人品牌思考",
        "weaknesses": "与新闻/时事无关",
    },
}


def get_source(key: str) -> dict:
    """Return metadata for a single source key, or None if not found."""
    return SOURCE_REGISTRY.get(key)


def get_all_keys() -> list:
    return list(SOURCE_REGISTRY.keys())


def get_sources_by_category(category: str) -> dict:
    """Return all sources that include the given category."""
    return {k: v for k, v in SOURCE_REGISTRY.items() if category in v.get("categories", [])}


def get_summary_for_llm() -> list:
    """
    Return a compact list of source metadata dicts for LLM consumption.
    Omits fetch_chain (internal detail) to keep prompt concise.
    """
    summary = []
    for key, meta in SOURCE_REGISTRY.items():
        summary.append({
            "key": key,
            "name": meta["name"],
            "categories": meta["categories"],
            "regions": meta.get("regions", []),
            "strengths": meta.get("strengths", ""),
            "weaknesses": meta.get("weaknesses", ""),
        })
    return summary
