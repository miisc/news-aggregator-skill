# Source Registry (28 Static Sources)

## Selection Guide

| Topic | Recommended Sources |
|---|---|
| 中文社会/娱乐/热点 | `weibo`, `tencent` |
| 中国科技/创投/金融 | `36kr`, `wallstreetcn` |
| 全球金融市场 | `wallstreetcn`, `hackernews` |
| AI学术论文/模型 | `huggingface`, `ai_newsletters`, `latentspace_ainews` |
| 开源项目/代码工具 | `github`, `hackernews` |
| 产品发布/创业 | `producthunt`, `36kr` |
| 中国开发者社区 | `v2ex` |
| 深度阅读/播客 | `essays`, `podcasts` |

Prefer learned sources (`source_type=learned`) when available — already verified as fetchable.

## Full Source Table

| Category | Key | Name |
|---|---|---|
| **Global News** | `hackernews` | Hacker News |
| | `36kr` | 36氪 |
| | `wallstreetcn` | 华尔街见闻 |
| | `tencent` | 腾讯新闻 |
| | `weibo` | 微博热搜 |
| | `v2ex` | V2EX |
| | `producthunt` | Product Hunt |
| | `github` | GitHub Trending |
| **AI/Tech** | `huggingface` | HF Daily Papers |
| | `ai_newsletters` | All AI Newsletters (aggregate) |
| | `bensbites` | Ben's Bites |
| | `interconnects` | Interconnects (Nathan Lambert) |
| | `oneusefulthing` | One Useful Thing (Ethan Mollick) |
| | `chinai` | ChinAI (Jeffrey Ding) |
| | `memia` | Memia |
| | `aitoroi` | AI to ROI |
| | `kdnuggets` | KDnuggets |
| | `latentspace_ainews` | Latent Space AINews |
| **Podcasts** | `podcasts` | All Podcasts (aggregate) |
| | `lexfridman` | Lex Fridman |
| | `80000hours` | 80,000 Hours |
| | `latentspace` | Latent Space |
| **Essays** | `essays` | All Essays (aggregate) |
| | `paulgraham` | Paul Graham |
| | `waitbutwhy` | Wait But Why |
| | `jamesclear` | James Clear |
| | `farnamstreet` | Farnam Street |
| | `scottyoung` | Scott Young |
| | `dankoe` | Dan Koe |

## Dynamic Source Discovery (Step B2)

Reason about additional sources beyond the 28 above. Candidates:
- Academic RSS (arXiv, PubMed, SSRN)
- Reddit subreddit RSS (`reddit.com/r/<topic>/.rss`)
- Official institution sites (government, standards bodies)
- Industry media RSS (IEEE Spectrum, MIT Tech Review)
- Data/statistics APIs (official bureaus, central banks)

Rules: only output URLs you are confident exist; prefer RSS > API > webpage; output `{"candidates": []}` if unsure.
