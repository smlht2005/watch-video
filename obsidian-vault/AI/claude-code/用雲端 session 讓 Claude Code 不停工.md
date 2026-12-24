---
title: "用雲端 session 讓 Claude Code 不停工"
type: video-note
source: "https://www.instagram.com/reel/DeontLSj5Uj/?cplk=MTFkZDN3c3dtY2tmaQ=="
platform: "Instagram"
video_id: "DeontLSj5Uj"
uploader: "AI懶人報"
category: "AI/claude-code"
date: "2026-10-21"
status: reviewed
origin_folder: "watch-output/AI/claude-code/用雲端-session-讓-Claude-Code-不停工_2026-10-21_Instagram__DeontLSj5Uj"
generated_by: watch-archive
aliases:
  - "用雲端 session 讓 Claude Code 不停工"
  - "Video by ai.lanrenbao"
tags:
  - "watch-archive"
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
  - "[[claude-code_本機 Claude Code 與遙控都依賴電腦開機]]"
  - "[[claude-code_雲端 session：專案複製到雲端虛擬機器，每個 session 各有獨立 branch，可同時開多個]]"
  - "[[claude-code_開雲端 session：先接 GitHub，再用網頁、App 或 `claude --cloud`]]"
  - "[[claude-code_手機審查 diff 後按 Create PR，再用 `claude --teleport` 拉回電腦]]"
  - "[[claude-code_官方文件核對：`claude --teleport` 與 `claude --cloud` 的完整用法與前提]]"
---

# 用雲端 session 讓 Claude Code 不停工

## 思維導圖

- 用雲端 session 讓 Claude Code 不停工
  - 本機 vs 雲端 sessi…
    - Remote Control
    - 雲端虛擬機器
    - branch
  - 開啟方式、接 GitHub、…
    - claude --cloud
    - GitHub
    - diff
  - teleport 拉回電腦與…
    - claude --telep…
    - 多 session

## 圖文對照（畫面 + 逐字稿）

### 主題 1：本機 vs 雲端 session（00:00–00:20）

![00:00](../../_attachments/DeontLSj5Uj/slide_01.jpg)

**重點：** 本機 Claude Code 電腦睡著就停、手機遙控也要電腦開著；雲端 session 把 GitHub 專案複製到雲端虛擬機器，開自己的 branch 做事，可下班前丟大重構、隔天看結果。

**標籤：** #Remote Control #雲端虛擬機器 #branch

筆電蓋起來，Claude 還在幫你寫，拿起手機，欸？他還在跑，還跑來問你問題，這是Claude Code的雲端 session，平常Claude Code跑在你自己的電腦上，電腦一睡，它就跟著停，就算用手機遙控，電腦也得一直開著，雲端 session不一樣，它把你的專案從GitHub複製到雲端一臺虛擬機器，開一條自己的Branch做事，下班前丟一個大重構給它，隔天早上起來看結果就好。

### 主題 2：開啟方式、接 GitHub、手機審查（00:20–00:34）

![00:20](../../_attachments/DeontLSj5Uj/slide_02.jpg)

**重點：** 網頁、手機 App、桌面 App 都能開，終端機用 claude --cloud；第一次先接 GitHub；完成後在手機看 diff、程式碼旁留言讓它改，沒問題按 Create PR。

**標籤：** #claude --cloud #GitHub #diff #Create PR

人在外面突然想到一個點子，也能直接用手機開一個，網頁、手機App、桌面App都能開，終端機打 claude --cloud 也行，第一次，先把GitHub接上，做完在手機上看diff，在程式碼旁邊留個言，它就照著改，沒問題就按Create PR，想回電腦接著做。

### 主題 3：teleport 拉回電腦與多 session 並行（00:34–00:47）

![00:34](../../_attachments/DeontLSj5Uj/slide_03.jpg)

**重點：** 終端機打 claude --teleport 把對話與 branch 一起拉回本機；可同時開多個雲端 session，各有自己的 branch、互不干擾。

**標籤：** #claude --teleport #多 session

終端機打 claude --teleport，對話跟Branch一起拉回來，最厲害的是，你可以一次開好幾個，每個都有自己的Branch，各跑各的，互不幹擾哦，追蹤AI懶人報，每天帶你看一個值得用的AI工具。


## 知識點

- [[claude-code_本機 Claude Code 與遙控都依賴電腦開機]]
- [[claude-code_雲端 session：專案複製到雲端虛擬機器，每個 session 各有獨立 branch，可同時開多個]]
- [[claude-code_開雲端 session：先接 GitHub，再用網頁、App 或 `claude --cloud`]]
- [[claude-code_手機審查 diff 後按 Create PR，再用 `claude --teleport` 拉回電腦]]
- [[claude-code_官方文件核對：`claude --teleport` 與 `claude --cloud` 的完整用法與前提]]

## 來源

- 原始資料夾：`watch-output/AI/claude-code/用雲端-session-讓-Claude-Code-不停工_2026-10-21_Instagram__DeontLSj5Uj`
- 逐字稿來源：whisper (groq)
