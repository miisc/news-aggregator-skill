# 📰 News Aggregator Skill

**[English](#english) | [中文](#中文)**

---

<a name="english"></a>
## English

A [GitHub Copilot CLI](https://docs.github.com/copilot/concepts/agents/about-copilot-cli) skill that fetches real-time news from **28+ sources**, intelligently selects the most relevant ones, and generates **deep-analysis reports in Chinese**.

### ✨ Features

- **28 static sources** — Hacker News, GitHub Trending, WallStreetCN, Weibo, HuggingFace Papers, 36Kr, AI Newsletters, Podcasts, Essays and more
- **Dynamic source discovery** — LLM reasons about and discovers new RSS/API sources on the fly; successful sources are persisted for future use
- **Smart keyword expansion** — natural language input is automatically expanded into a rich keyword set before fetching
- **Unified deep-analysis template** — every news item gets a Summary + Insight section, not just a headline
- **Daily briefing profiles** — pre-configured profiles for General / Finance / Tech / Social / AI Daily
- **Platform-compatible** — scripts are standalone Python; instructions work with Copilot CLI, Claude Code, Cursor, Trae, and other AI agents

### 🚀 Quick Start

```bash
# Install as a personal skill (available across all projects)
git clone https://github.com/miisc/news-aggregator-skill \
  ~/.copilot/skills/news-aggregator-skill

cd ~/.copilot/skills/news-aggregator-skill
pip install -r requirements.txt

# Optional: Playwright for Hugging Face Papers & Ben's Bites
playwright install chromium
```

Then start Copilot CLI in any project and say:

```
今日简报          → Daily finance + military + politics briefing
今日AI            → Today's AI tech news
搜集关于比特币的新闻 → Fetch news about any topic
如意如意           → Open interactive source menu
```

### 📦 Skill Structure

```
news-aggregator-skill/
├── SKILL.md                          # Skill instructions (loaded by Copilot CLI)
├── requirements.txt                  # Python dependencies
├── scripts/                          # Standalone Python fetchers
│   ├── fetch_news.py                 # Main fetcher (28 sources)
│   ├── smart_select.py               # LLM-guided source selection
│   ├── dynamic_fetch.py              # Discover & test new sources
│   ├── daily_briefing.py             # Pre-configured briefing profiles
│   └── registry_manager.py           # Manage learned sources
└── references/                       # Loaded on demand (keeps context lean)
    ├── sources.md                    # Full source list & selection guide
    ├── keyword-expansion.md          # Keyword expansion prompt
    ├── report-template.md            # Unified report format
    ├── menu.md                       # Interactive source menu
    └── instructions/                 # Per-profile briefing instructions
        ├── briefing_general.md
        ├── briefing_finance.md
        ├── briefing_tech.md
        ├── briefing_social.md
        └── briefing_ai_daily.md
```

### 🗞️ Supported Sources

| Category | Sources |
|---|---|
| 📈 Finance | WallStreetCN (华尔街见闻) |
| 🇨🇳 China Tech | 36Kr, Tencent News, Weibo, V2EX |
| 🌐 Global Tech | Hacker News, GitHub Trending, Product Hunt |
| 🤖 AI / Research | HuggingFace Daily Papers, Latent Space AINews, Ben's Bites, Interconnects, One Useful Thing, ChinAI, Memia, AI to ROI, KDnuggets |
| 🎙️ Podcasts | Lex Fridman, 80,000 Hours, Latent Space |
| ✍️ Essays | Paul Graham, Wait But Why, James Clear, Farnam Street, Scott Young, Dan Koe |
| 🔍 Dynamic | Auto-discovered RSS/API sources (persisted in `data/learned_sources.json`) |

### ⌨️ Windows Quick Commands (PowerShell & CMD)

Set up one-word shortcuts so you never have to type a full prompt again.

**Step 1 — Create shortcut scripts** in a folder on your `PATH` (e.g. `C:\Users\<you>\bin\`):

`今日简报.bat`
```bat
@echo off
cd /d "C:\path\to\your\project"
powershell -NoProfile -ExecutionPolicy Bypass -Command "copilot --yolo -i '今日简报'"
```

`n.bat` — fetch any topic on demand
```bat
@echo off
cd /d "C:\path\to\your\project"
powershell -NoProfile -ExecutionPolicy Bypass -Command "copilot --yolo -i '搜集今日关于 %* 的最新新闻'"
```

**Step 2 — Add folder to PATH** (run once in PowerShell):
```powershell
[Environment]::SetEnvironmentVariable("PATH", $env:PATH + ";C:\Users\<you>\bin", "User")
```

**Step 3 — Use from CMD or PowerShell:**
```cmd
今日简报          ← launches Copilot CLI with full auto-approve
n 伊朗战争        ← any topic, no prompts needed
n 比特币 美联储   ← multi-keyword search
```

> `--yolo` enables `--allow-all-tools --allow-all-paths --allow-all-urls`, so no confirmation prompts appear during the session.

---

### ⏰ Automated Daily Report (Windows Task Scheduler)

Generate a report every morning at 9 AM without opening anything manually.

**Step 1 — Create `daily-report.bat`:**
```bat
@echo off
chcp 65001 >nul
for /f "tokens=2 delims==" %%I in ('wmic os get localdatetime /value') do set dt=%%I
set DATESTR=%dt:~0,4%-%dt:~4,2%-%dt:~6,2%
set REPORT_FILE=C:\path\to\your\project\Report\%DATESTR%-今日简报.md

cd /d "C:\path\to\your\project"
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "copilot --yolo -p '今日简报' --share '%REPORT_FILE%'"
```

**Step 2 — Register the scheduled task** (run once in PowerShell as Administrator):
```powershell
$action  = New-ScheduledTaskAction -Execute "C:\Users\<you>\bin\daily-report.bat"
$trigger = New-ScheduledTaskTrigger -Daily -At "09:00AM"
$settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 30) -StartWhenAvailable
Register-ScheduledTask -TaskName "DailyNewsReport" -Action $action -Trigger $trigger -Settings $settings -Force
```

**Step 3 — Manage the task:**
```cmd
:: Run immediately
schtasks /run /tn "DailyNewsReport"

:: Check status
schtasks /query /tn "DailyNewsReport"

:: Delete task
schtasks /delete /tn "DailyNewsReport" /f
```

Reports are saved to `<project>\Report\YYYY-MM-DD-今日简报.md`.

---

### 🔧 Direct Script Usage

```bash
# Fetch specific sources with keyword filter
python scripts/fetch_news.py --source wallstreetcn,hackernews --keyword "AI,LLM"

# Run daily briefing profile
python scripts/daily_briefing.py --profile finance

# List learned (dynamically discovered) sources
python scripts/registry_manager.py --list
```

Reports are saved to `<project-root>/Report/YYYY-MM-DD/` by default.

### 📋 Requirements

- Python 3.12+
- `pip install -r requirements.txt`
- Playwright (optional): `playwright install chromium`

---

<a name="中文"></a>
## 中文

一个为 [GitHub Copilot CLI](https://docs.github.com/copilot/concepts/agents/about-copilot-cli) 设计的 Skill，从 **28个以上信息源** 实时抓取新闻，智能筛选最相关的内容，生成**带深度分析的中文报告**。

### ✨ 功能特性

- **28个静态信息源** — Hacker News、GitHub Trending、华尔街见闻、微博、HuggingFace 论文、36氪、AI 内参、播客、深度文章等
- **动态源发现** — LLM 自主推断并尝试新的 RSS/API 源，成功的自动入库复用
- **智能关键词扩展** — 自然语言输入自动扩展为丰富关键词集合，再进行抓取
- **统一深度分析模板** — 每条新闻都有摘要 + 洞察分析，而不只是标题
- **每日早报 Profile** — 预配置综合/财经/科技/社会/AI 五种快捷模式
- **跨平台兼容** — Python 脚本独立运行；指令文件兼容 Copilot CLI、Claude Code、Cursor、Trae 等 AI 工具

### 🚀 快速安装

```bash
# 安装为个人 Skill（所有项目均可使用）
git clone https://github.com/miisc/news-aggregator-skill \
  ~/.copilot/skills/news-aggregator-skill

cd ~/.copilot/skills/news-aggregator-skill
pip install -r requirements.txt

# 可选：安装 Playwright（用于 HuggingFace 论文 & Ben's Bites）
playwright install chromium
```

启动 Copilot CLI 后，直接说：

```
今日简报          → 财经 + 军事 + 政治综合简报
今日AI            → 今日 AI 技术新闻
搜集关于比特币的新闻 → 任意话题新闻
如意如意           → 打开交互式源选择菜单
```

### 📦 目录结构

```
news-aggregator-skill/
├── SKILL.md                          # Skill 指令文件（Copilot CLI 自动加载）
├── requirements.txt                  # Python 依赖
├── scripts/                          # 独立 Python 抓取脚本
│   ├── fetch_news.py                 # 主抓取器（28个源）
│   ├── smart_select.py               # LLM 智能选源
│   ├── dynamic_fetch.py              # 动态发现并测试新信息源
│   ├── daily_briefing.py             # 每日早报预配置 Profile
│   └── registry_manager.py           # 管理已学习的动态源
└── references/                       # 按需加载（减少 context 占用）
    ├── sources.md                    # 完整信息源列表与选源指南
    ├── keyword-expansion.md          # 关键词扩展 Prompt
    ├── report-template.md            # 统一报告格式
    ├── menu.md                       # 交互式源选择菜单
    └── instructions/                 # 各 Profile 的生成指令
        ├── briefing_general.md
        ├── briefing_finance.md
        ├── briefing_tech.md
        ├── briefing_social.md
        └── briefing_ai_daily.md
```

### 🗞️ 支持的信息源

| 类别 | 信息源 |
|---|---|
| 📈 财经 | 华尔街见闻 |
| 🇨🇳 中国科技 | 36氪、腾讯新闻、微博热搜、V2EX |
| 🌐 全球科技 | Hacker News、GitHub Trending、Product Hunt |
| 🤖 AI / 学术 | HuggingFace 每日论文、Latent Space AINews、Ben's Bites、Interconnects、One Useful Thing、ChinAI、Memia、AI to ROI、KDnuggets |
| 🎙️ 播客 | Lex Fridman、80,000 Hours、Latent Space |
| ✍️ 深度文章 | Paul Graham、Wait But Why、James Clear、Farnam Street、Scott Young、Dan Koe |
| 🔍 动态发现 | 自动发现的 RSS/API 源（保存于 `data/learned_sources.json`） |

### ⌨️ Windows 快捷调用（PowerShell & CMD）

一次配置，一个词触发，CMD 和 PowerShell 均支持。

**第一步 — 在 PATH 目录（如 `C:\Users\你的用户名\bin\`）创建快捷脚本：**

`今日简报.bat`
```bat
@echo off
cd /d "C:\你的项目路径"
powershell -NoProfile -ExecutionPolicy Bypass -Command "copilot --yolo -i '今日简报'"
```

`n.bat` — 任意话题随时查询
```bat
@echo off
cd /d "C:\你的项目路径"
powershell -NoProfile -ExecutionPolicy Bypass -Command "copilot --yolo -i '搜集今日关于 %* 的最新新闻'"
```

**第二步 — 将目录加入 PATH（只需执行一次）：**
```powershell
[Environment]::SetEnvironmentVariable("PATH", $env:PATH + ";C:\Users\你的用户名\bin", "User")
```

**第三步 — 在任意 CMD 或 PowerShell 窗口直接使用：**
```cmd
今日简报          ← 自动启动 Copilot CLI，全程无需确认
n 伊朗战争        ← 任意话题，一行命令
n 比特币 美联储   ← 多关键词搜索
```

> `--yolo` 等价于 `--allow-all-tools --allow-all-paths --allow-all-urls`，运行全程自动授权，无需手动点确认。

---

### ⏰ 每日自动生成报告（Windows 任务计划程序）

每天早上 9 点自动抓取、生成报告、保存文件，无需打开任何窗口。

**第一步 — 创建 `daily-report.bat`：**
```bat
@echo off
chcp 65001 >nul
for /f "tokens=2 delims==" %%I in ('wmic os get localdatetime /value') do set dt=%%I
set DATESTR=%dt:~0,4%-%dt:~4,2%-%dt:~6,2%
set REPORT_FILE=C:\你的项目路径\Report\%DATESTR%-今日简报.md

cd /d "C:\你的项目路径"
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "copilot --yolo -p '今日简报' --share '%REPORT_FILE%'"
```

**第二步 — 注册计划任务（在 PowerShell 中执行一次即可）：**
```powershell
$action  = New-ScheduledTaskAction -Execute "C:\Users\你的用户名\bin\daily-report.bat"
$trigger = New-ScheduledTaskTrigger -Daily -At "09:00AM"
$settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 30) -StartWhenAvailable
Register-ScheduledTask -TaskName "DailyNewsReport" -Action $action -Trigger $trigger -Settings $settings -Force
```

**第三步 — 管理任务：**
```cmd
:: 立即手动触发一次
schtasks /run /tn "DailyNewsReport"

:: 查看任务状态
schtasks /query /tn "DailyNewsReport"

:: 删除任务
schtasks /delete /tn "DailyNewsReport" /f
```

报告保存至 `<项目根目录>\Report\YYYY-MM-DD-今日简报.md`。

---

### 🔧 直接调用脚本

```bash
# 指定源 + 关键词抓取
python scripts/fetch_news.py --source wallstreetcn,hackernews --keyword "AI,大模型"

# 运行每日早报 Profile
python scripts/daily_briefing.py --profile finance

# 查看已学习的动态源
python scripts/registry_manager.py --list
```

报告默认保存至 `<项目根目录>/Report/YYYY-MM-DD/`。

### 📋 环境要求

- Python 3.12+
- `pip install -r requirements.txt`
- Playwright（可选）：`playwright install chromium`

### 🤝 兼容其他 AI 工具

| 工具 | 使用方式 |
|---|---|
| **Copilot CLI** | 原生支持，自动触发 |
| **Claude Code** | 将 SKILL.md 内容加入 `CLAUDE.md` |
| **Cursor / Trae** | 将 SKILL.md 内容加入 `AGENTS.md` 或 `.cursorrules` |
| **豆包 / 通用 AI** | 粘贴 SKILL.md 内容作为 System Prompt |
