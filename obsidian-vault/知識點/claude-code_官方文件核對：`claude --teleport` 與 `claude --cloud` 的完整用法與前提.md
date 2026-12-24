---
title: "官方文件核對：`claude --teleport` 與 `claude --cloud` 的完整用法與前提"
aliases:
  - "官方文件核對：`claude --teleport` 與 `claude --cloud` 的完整用法與前提"
type: knowledge-point
video_id: "DeontLSj5Uj"
source_note: "[[Claude Code 雲端 session：筆電蓋上也能繼續跑]]"
origin: "00:34"
claim: "整理者補充（官方文件核對，影片本身未講；文件可能隨版本更新）"
category: "AI/claude-code"
date: "2026-10-21"
status: confirmed
generated_by: watch-archive
tags:
  - "knowledge-point"
  - "AI/claude-code"
  - "Claude-Code"
  - "雲端-session"
  - "Remote-Control"
  - "claude---cloud"
  - "claude---teleport"
  - "GitHub"
  - "Create-PR"
  - "diff"
  - "多-session-平行"
related:
  - "[[Claude Code 雲端 session：筆電蓋上也能繼續跑]]"
---

# 官方文件核對：`claude --teleport` 與 `claude --cloud` 的完整用法與前提

影片只唸了這兩條指令的名稱，以下是 2026-12-24 對照 Claude Code 官方文件（code.claude.com/docs/en/claude-code-on-the-web、cli-reference）的補充。`claude --teleport` 不帶參數會開互動式 session 選單；帶 `<session-id>`（`session_…` 或 `cse_…` 開頭，或 claude.ai/code 的網址）則直接恢復指定的雲端 session；編號可在 claude.ai/code 側欄該 session 的「⋯」選單選 Copy > Session ID 取得。已在 CLI 裡時，輸入 `/teleport`（或 `/tp`）會開同一個選單；在雲端 session 裡輸入 `/teleport`，會回你可直接執行的完整 `claude --teleport <session-id>`。拉回的前提有四項：git 狀態乾淨（先 commit 或 stash）、在同一個儲存庫的 checkout 內執行（不能是 fork）、雲端那條 branch 已推到遠端、登入同一個 claude.ai 帳號（需 claude.ai 訂閱驗證，API key 登入不行）。反向的 `claude --cloud "任務描述"` 會建立新的雲端 session，從目前目錄的 GitHub remote 與目前 branch 複製專案，所以本機有 commit 要先 push；需要 Anthropic 帳號，Bedrock 等第三方供應商不可用，組織的 allow_remote_sessions 政策也須開啟。

> 「終端機打 claude --teleport」
>
> — [[Claude Code 雲端 session：筆電蓋上也能繼續跑#主題 3：teleport 拉回電腦與多 session 並行（00:34–00:47）|00:34]]

> [!quote]- 前後文（00:25–00:43）
> - [00:25] 終端機打 claude --cloud 也行
> - [00:27] 第一次，先把GitHub接上
> - [00:29] 做完在手機上看diff
> - [00:30] 在程式碼旁邊留個言，它就照著改
> - [00:32] 沒問題就按Create PR
> - [00:33] 想回電腦接著做
> - **[00:34] 終端機打 claude --teleport**
> - [00:36] 對話跟Branch一起拉回來
> - [00:38] 最厲害的是，你可以一次開好幾個
> - [00:40] 每個都有自己的Branch
> - [00:41] 各跑各的，互不幹擾哦
> - [00:43] 追蹤AI懶人報

![出處圖](../_attachments/DeontLSj5Uj/frame_0023.jpg)

**標示：** 整理者補充（官方文件核對，影片本身未講；文件可能隨版本更新）

## 出處

- [[Claude Code 雲端 session：筆電蓋上也能繼續跑#主題 3：teleport 拉回電腦與多 session 並行（00:34–00:47）|Claude Code 雲端 session：筆電蓋上也能繼續跑]]（00:34）
