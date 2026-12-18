---
title: "MCP 設定放 .mcp.json，透過 git 與團隊共用"
aliases:
  - "MCP 設定放 .mcp.json，透過 git 與團隊共用"
type: knowledge-point
video_id: "DgPKEnABrFy"
source_note: "[[Claude Code 專案結構：10 個檔案與資料夾]]"
origin: "第 1 頁"
claim: "講者／作者主張，未查證"
category: "AI/claude-code"
date: "2026-12-06"
status: confirmed
generated_by: watch-archive
tags:
  - "knowledge-point"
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
  - "[[Claude Code 專案結構：10 個檔案與資料夾]]"
---

# MCP 設定放 .mcp.json，透過 git 與團隊共用

作者說專案根目錄的 .mcp.json 存放 MCP 整合設定（連 GitHub、Jira、Slack、資料庫），因為放在專案裡、進 git，所以整個團隊共用同一份設定。

> 「Shared across team via git」
>
> — [[Claude Code 專案結構：10 個檔案與資料夾#第 1 頁：Claude Code 專案結構：10 個檔案與資料夾|第 1 頁]]

> [!quote]- 前後文（中譯）（第 1 頁）
> - [00:01] Claude Code 專案結構
> - [00:01] my-project/（專案資料夾）
> - [00:01] • CLAUDE.md
> - [00:01] • CLAUDE.local.md
> - [00:01] • .mcp.json
> - [00:01] • .claude/
> - [00:01] ○ settings.json
> - [00:01] ○ settings.local.json
> - [00:01] ○ rules/：code-style.md、testing.md、api-conventions.md
> - [00:01] ○ commands/：review.md、fix-issue.md
> - [00:01] ○ skills/：deploy/（SKILL.md、deploy-config.md）
> - [00:01] ○ agents/：code-reviewer.md、security-auditor.md
> - [00:01] ○ hooks/：validate-bash.sh
> - [00:01] CLAUDE.md
> - [00:01] • 工作階段開始時載入
> - [00:01] • 說明專案概觀、技術棧
> - [00:01] • 寫入程式碼慣例與架構
> - [00:01] • 可用 CLAUDE.local.md 覆寫
> - [00:01] .mcp.json
> - [00:01] • 存放 MCP 整合設定
> - [00:01] • 連接 GitHub、Jira、Slack、資料庫
> - [00:01] • 透過 git 在團隊間共用
> - [00:01] settings.json
> - [00:01] • 控制權限與工具存取
> - [00:01] • 設定模型選擇與 hooks
> - [00:01] • 可用 settings.local.json 覆寫
> - [00:01] rules/
> - [00:01] • 依主題分開的模組化 .md 檔
> - [00:01] • 涵蓋程式風格、測試、API 設計
> - [00:01] • 可只套用到特定檔案／路徑
> - [00:01] commands/
> - [00:01] • 自訂斜線指令，例如 /review
> - [00:01] • 用於重複的工作流程
> - [00:01] • 支援執行 shell 指令
> - [00:01] skills/
> - [00:01] • 依任務情境自動觸發
> - [00:01] • 需要時才載入
> - [00:01] • 讓 context 保持精簡
> - [00:01] agents/
> - [00:01] • 有各自角色的專門子代理（sub-agent）
> - [00:01] • 各自獨立的 context 視窗
> - [00:01] • 可自訂工具與偏好的模型
> - [00:01] hooks/
> - [00:01] • 事件驅動的腳本（工具使用前／後）
> - [00:01] • 自動做驗證、lint、格式化
> - [00:01] • 擋下不安全的操作

![出處圖](../_attachments/DgPKEnABrFy/slide_01.jpg)

**標示：** 講者／作者主張，未查證

## 出處

- [[Claude Code 專案結構：10 個檔案與資料夾#第 1 頁：Claude Code 專案結構：10 個檔案與資料夾|Claude Code 專案結構：10 個檔案與資料夾]]（第 1 頁）
