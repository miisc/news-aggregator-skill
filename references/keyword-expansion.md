# Keyword Expansion (Step 0)

Run this mental step before every fetch to derive a rich keyword set from user input.

## Prompt

```
用户输入：「{{user_prompt}}」

请完成以下三步，仅输出 JSON：

步骤一——提取关键词：
从用户输入中提取所有显式关键词，标注类型（topic / time / location / intent）。

步骤二——自主扩展 topic 关键词：
对每个 topic 关键词，自主联想相关的子领域、同义词、常用资产/工具/机构名称，最多扩展 6 个词。
例："财经" → ["金融","股市","期货","黄金","外汇","债券"]
例："AI" → ["LLM","大模型","GPT","Claude","Agent","RAG"]
例："气候" → ["碳中和","新能源","ESG","碳排放","光伏","风电"]

步骤三——汇总输出：
返回一个合并后的最终关键词列表（去重，置信度 ≥ 0.7）以及时间维度说明。

输出格式：
{
  "time_scope": "今日 | 本周 | 近期 | 无限制",
  "expanded_keywords": ["关键词1", "关键词2", ...],
  "reasoning": "一句话解释扩展逻辑"
}
```

## Rules

- Skip if user input is purely time/location-based (no topic)
- Skip if user already provided explicit `--keyword` list or quoted keyword set
- Show expanded keywords to user for confirmation (one line, comma-separated) before proceeding
- Pass confirmed `expanded_keywords` as `--keyword` to fetch scripts
