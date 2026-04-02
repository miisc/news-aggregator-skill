---
description: 今日简报 — 财经、军事、政治深度简报（由"今日简报"触发，无需用户指定话题）
---

## 固定领域与关键词

本 workflow 固定聚焦三大领域，**无需用户输入关键词**。LLM 使用以下基础词集，并可结合当日热点自主补充 1–3 个高相关词（需在输出中注明理由）：

| 领域 | 基础扩展关键词 |
|---|---|
| 💰 财经 | 金融、股市、期货、黄金、外汇、债券、央行、通胀、利率 |
| ⚔️ 军事 | 军事、国防、武器、战争、冲突、军演、导弹、海军、空军 |
| 🏛️ 政治 | 政治、外交、制裁、选举、峰会、地缘、国际关系、政策 |

---

## 执行步骤

1. 抓取财经源：
   // turbo
   `python3 scripts/daily_briefing.py --profile finance`

2. 抓取军事与政治内容：
   // turbo
   `python3 scripts/fetch_news.py --source hackernews,36kr,wallstreetcn,tencent,weibo --keyword "军事,国防,冲突,外交,制裁,政治,选举,峰会,地缘" --limit 15 --deep --no-save`

3. 合并两次输出的 JSON 数据。

4. 按 SKILL.md 统一模板生成报告，分三个版块呈现：
   - **💰 财经** — 市场、宏观、资产动态
   - **⚔️ 军事** — 冲突、国防、装备动态
   - **🏛️ 政治** — 外交、地缘、政策动态

5. 保存至 `reports/YYYY-MM-DD/daily_briefing_report.md` 并展示给用户。
