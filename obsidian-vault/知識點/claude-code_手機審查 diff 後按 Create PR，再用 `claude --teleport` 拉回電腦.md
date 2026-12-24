---
title: "手機審查 diff 後按 Create PR，再用 `claude --teleport` 拉回電腦"
aliases:
  - "手機審查 diff 後按 Create PR，再用 `claude --teleport` 拉回電腦"
type: knowledge-point
video_id: "DeontLSj5Uj"
source_note: "[[Claude Code 雲端 session：筆電蓋上也能繼續跑]]"
origin: "00:30"
claim: "講者主張，未查證；`session_…` 部分為整理者補充（官方文件核對）"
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

# 手機審查 diff 後按 Create PR，再用 `claude --teleport` 拉回電腦

講者描述的審查流程：做完後在手機上看 diff（00:29），在程式碼旁留言它就照著改，沒問題就按 Create PR（00:32）。想回電腦接著做時，在終端機打 `claude --teleport`（00:34），「對話跟 branch 一起拉回來」（00:36），也就是雲端那條 branch 與對話紀錄都會接回本機繼續。畫面上這條指令後面還接了一串 `session_…`，被截斷看不全，講者也沒唸；對照官方文件，它是要拉回的雲端 session 編號（核對見第 5 條）。

> 「在程式碼旁邊留個言，它就照著改」
>
> — [[Claude Code 雲端 session：筆電蓋上也能繼續跑#主題 2：開啟方式、接 GitHub、手機審查（00:20–00:34）|00:30]]

> [!quote]- 前後文（00:20–00:38）
> - [00:20] 人在外面突然想到一個點子
> - [00:22] 也能直接用手機開一個
> - [00:23] 網頁、手機App、桌面App都能開
> - [00:25] 終端機打 claude --cloud 也行
> - [00:27] 第一次，先把GitHub接上
> - [00:29] 做完在手機上看diff
> - **[00:30] 在程式碼旁邊留個言，它就照著改**
> - [00:32] 沒問題就按Create PR
> - [00:33] 想回電腦接著做
> - [00:34] 終端機打 claude --teleport
> - [00:36] 對話跟Branch一起拉回來
> - [00:38] 最厲害的是，你可以一次開好幾個

![出處圖](../_attachments/DeontLSj5Uj/frame_0019.jpg)

**標示：** 講者主張，未查證；`session_…` 部分為整理者補充（官方文件核對）

## 出處

- [[Claude Code 雲端 session：筆電蓋上也能繼續跑#主題 2：開啟方式、接 GitHub、手機審查（00:20–00:34）|Claude Code 雲端 session：筆電蓋上也能繼續跑]]（00:30）
