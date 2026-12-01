---
title: "效能比較：文字擷取比 BeautifulSoup＋lxml 快約 785 倍（專案自測）"
aliases:
  - "效能比較：文字擷取比 BeautifulSoup＋lxml 快約 785 倍（專案自測）"
type: knowledge-point
video_id: "19rAaXNSaQ"
source_note: "[[Scrapling：Python 開源網頁爬取框架]]"
origin: "01:09"
claim: "作者主張，未查證"
category: "AI/github"
date: "2026-12-01"
status: confirmed
generated_by: watch-archive
tags:
  - "knowledge-point"
  - "AI/github"
  - "Scrapling"
  - "網頁爬取"
  - "Python"
  - "隱形瀏覽器"
  - "Cloudflare"
  - "CSS選擇器"
  - "XPath"
  - "Scrapy"
  - "robots-txt"
  - "代理輪替"
  - "Markdown"
  - "MCP"
  - "BSD三條款"
  - "GitHub"
related:
  - "[[Scrapling：Python 開源網頁爬取框架]]"
---

# 效能比較：文字擷取比 BeautifulSoup＋lxml 快約 785 倍（專案自測）

作者說 README 裡的測試顯示，文字擷取速度比 BeautifulSoup 搭 lxml 快約 785 倍；畫面表格是 5000 個巢狀元素的文字擷取測試（補充資料 S2），其中 Parsel/Scrapy、Raw Lxml 與 Scrapling 只差 1.0～1.3 倍。這是專案自家基準，條件未驗證。

> 「文字擷取速度比BeautifulSoup」
>
> — [[Scrapling：Python 開源網頁爬取框架#投影片 12：速度：文字擷取比 BeautifulSoup＋lxml 快約 785 倍（01:08–01:14）|01:09]]

> [!quote]- 前後文（01:01–01:18）
> - [01:01] 直接用它去抓資料
> - [01:02] 不寫程式也行
> - [01:04] 終端機下一行指令
> - [01:05] 就能把網頁存成文字
> - [01:06] Markdown或HTML檔
> - [01:08] README裡的測試
> - **[01:09] 文字擷取速度比BeautifulSoup搭lxml**
> - [01:12] 快了約785倍
> - [01:14] 整個專案開源
> - [01:15] 授權是BSD三條款
> - [01:16] 程式碼公開在GitHub上
> - [01:18] 先說前提

![出處圖](../_attachments/19rAaXNSaQ/frame_0015.jpg)

**標示：** 作者主張，未查證

## 出處

- [[Scrapling：Python 開源網頁爬取框架#投影片 12：速度：文字擷取比 BeautifulSoup＋lxml 快約 785 倍（01:08–01:14）|Scrapling：Python 開源網頁爬取框架]]（01:09）
