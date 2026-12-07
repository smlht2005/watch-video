---
title: "Claude Code 專案結構：10 個檔案與資料夾"
type: carousel-note
source: "https://www.instagram.com/reel/DgPKEnABrFy/?dmpr=N295NDcybWF4Ym0x"
platform: "Instagram"
video_id: "DgPKEnABrFy"
uploader: "QA_Map"
category: "AI/claude-code"
date: "2026-12-06"
status: reviewed
origin_folder: "watch-output/AI/claude-code/Claude-Code-專案結構-10-個檔案與資料夾_2026-12-06_Instagram__DgPKEnABrFy"
generated_by: watch-archive
aliases:
  - "Claude Code 專案結構：10 個檔案與資料夾"
  - "Video by qa_map"
tags:
  - "watch-archive"
  - "AI/claude-code"
  - "Claude-Code"
  - "專案結構"
  - "CLAUDE-md"
  - "mcp-json"
  - "settings-json"
  - "rules"
  - "commands"
  - "skills"
  - "agents"
  - "hooks"
related:
  - "[[claude-code_CLAUDE.md 在工作階段開始時載入]]"
  - "[[claude-code_規則依主題拆成多個 .md 檔]]"
  - "[[claude-code_技能依任務情境自動觸發、用到才載入]]"
  - "[[claude-code_子代理各自有獨立的 context 視窗]]"
  - "[[claude-code_hooks 是工具使用前後觸發的事件腳本]]"
  - "[[claude-code_MCP 設定放 .mcp.json，透過 git 與團隊共用]]"
---

# Claude Code 專案結構：10 個檔案與資料夾

## 思維導圖

- Claude Code 專案結構
  - CLAUDE.md
    - 開工時載入
    - 專案概觀與慣例
    - local 版可覆寫
  - .mcp.json
    - MCP 整合設定
    - 隨 git 團隊共用
  - settings.json
    - 權限與工具存取
    - 模型與 hooks
  - rules/
    - 依主題拆規則
    - 可指定檔案路徑
  - commands/
    - 自訂斜線指令
    - 重複工作流程
  - skills/
    - 依情境自動觸發
    - 用到才載入
  - agents/
    - 角色化子代理
    - 獨立 context
  - hooks/
    - 工具前後觸發
    - 擋不安全操作

## 圖文對照（畫面 + 逐字稿＋中譯）

### 第 1 頁：Claude Code 專案結構：10 個檔案與資料夾

![00:01](../../_attachments/DgPKEnABrFy/slide_01.jpg)

**重點：** 一張資訊圖：專案根目錄放 CLAUDE.md（工作階段開始載入的專案說明，可用 CLAUDE.local.md 覆寫）與 .mcp.json（MCP 整合設定，隨 git 共用）；.claude/ 底下有 settings.json（權限、模型、hooks）、rules/（依主題的規則檔）、commands/（自訂斜線指令）、skills/（依情境自動載入）、agents/（獨立 context 的子代理）、hooks/（工具使用前後的事件腳本）。各項功能說明為作者主張，未查證。

**標籤：** #CLAUDE.md #.claude/ #skills #agents #hooks

Claude Code Project Structure

my-project/

- CLAUDE.md
- CLAUDE.local.md
- .mcp.json
- .claude/
  - settings.json
  - settings.local.json
  - rules/：code-style.md、testing.md、api-conventions.md
  - commands/：review.md、fix-issue.md
  - skills/：deploy/（SKILL.md、deploy-config.md）
  - agents/：code-reviewer.md、security-auditor.md
  - hooks/：validate-bash.sh

CLAUDE.md

- Loaded at session start
- Defines project overview, tech stack
- Contains coding conventions & architecture
- Supports CLAUDE.local.md overrides

.mcp.json

- Stores MCP integration configs
- Connects to GitHub, Jira, Slack, DBs
- Shared across team via git

settings.json

- Controls permissions & tool access
- Defines model selection and hooks
- Supports settings.local.json overrides

rules/

- Modular .md files by topic
- Covers style, testing, API design
- Can target specific files/paths

commands/

- Custom slash commands like /review
- Used for repeatable workflows
- Supports shell execution

skills/

- Auto-triggered based on task context
- Loads only when needed
- Keeps context lightweight

agents/

- Specialized sub-agents with roles
- Isolated context windows
- Custom tools and model preferences

hooks/

- Event-driven scripts (pre/post tool use)
- Automates validation, linting, formatting
- Blocks unsafe operations

**中譯：**

Claude Code 專案結構

my-project/（專案資料夾）

- CLAUDE.md
- CLAUDE.local.md
- .mcp.json
- .claude/
  - settings.json
  - settings.local.json
  - rules/：code-style.md、testing.md、api-conventions.md
  - commands/：review.md、fix-issue.md
  - skills/：deploy/（SKILL.md、deploy-config.md）
  - agents/：code-reviewer.md、security-auditor.md
  - hooks/：validate-bash.sh

CLAUDE.md

- 工作階段開始時載入
- 說明專案概觀、技術棧
- 寫入程式碼慣例與架構
- 可用 CLAUDE.local.md 覆寫

.mcp.json

- 存放 MCP 整合設定
- 連接 GitHub、Jira、Slack、資料庫
- 透過 git 在團隊間共用

settings.json

- 控制權限與工具存取
- 設定模型選擇與 hooks
- 可用 settings.local.json 覆寫

rules/

- 依主題分開的模組化 .md 檔
- 涵蓋程式風格、測試、API 設計
- 可只套用到特定檔案／路徑

commands/

- 自訂斜線指令，例如 /review
- 用於重複的工作流程
- 支援執行 shell 指令

skills/

- 依任務情境自動觸發
- 需要時才載入
- 讓 context 保持精簡

agents/

- 有各自角色的專門子代理（sub-agent）
- 各自獨立的 context 視窗
- 可自訂工具與偏好的模型

hooks/

- 事件驅動的腳本（工具使用前／後）
- 自動做驗證、lint、格式化
- 擋下不安全的操作


## 知識點

- [[claude-code_CLAUDE.md 在工作階段開始時載入]]
- [[claude-code_規則依主題拆成多個 .md 檔]]
- [[claude-code_技能依任務情境自動觸發、用到才載入]]
- [[claude-code_子代理各自有獨立的 context 視窗]]
- [[claude-code_hooks 是工具使用前後觸發的事件腳本]]
- [[claude-code_MCP 設定放 .mcp.json，透過 git 與團隊共用]]

## 補充資料

### S1｜貼文說明（Instagram 貼文文字，逐字；作者主張，未查證）
- 來源：https://www.instagram.com/reel/DgPKEnABrFy/（@qa_map，2026-11-27 發布）；取得日期：2026-12-06；取得方式：yt-dlp 讀公開貼文資料，未登入。
- 為何需要補充：影片只有畫面與背景音樂，貼文說明不在影片裡。

```
Building projects with Claude Code? Understand its folder structure first! 

This visual breaks down 10 important files and folders that help organize your AI-powered development workflow:

📁 CLAUDE.md & CLAUDE.local.md
⚙️ .mcp.json & settings files
📋 rules/
⌨️ commands/
🧠 skills/
🤖 agents/
🔗 hooks/

From project instructions and MCP integrations to custom commands, specialized agents, and automation hooks.

Save this reference for your next Claude Code project!

Follow for more AI and developer tutorials.

@qa_map | @QAMap

#ClaudeCode #AIDevelopment #Coding #AITools #QAMap
```

### S2｜貼文數據（取得當日，平台顯示，未查證）
- 喜歡 5222、留言 159

### 備註
- 圖說稱「10 important files and folders」；圖上實際列出 CLAUDE.md、CLAUDE.local.md、.mcp.json、.claude/、settings.json、settings.local.json、rules/、commands/、skills/、agents/、hooks/ 共 11 項（是否把 .claude/ 本身算在內，作者未說明）。
- 圖上的子檔名（code-style.md、review.md、deploy/、code-reviewer.md、validate-bash.sh 等）是範例，不是 Claude Code 規定的檔名。

## 來源

- 原始資料夾：`watch-output/AI/claude-code/Claude-Code-專案結構-10-個檔案與資料夾_2026-12-06_Instagram__DgPKEnABrFy`
- 逐字稿來源：畫面文字（人工抄錄自影片畫面；Whisper 只產生無聲幻覺句，已捨棄）
