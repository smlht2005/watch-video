---
title: "整站爬取：爬蟲類別、自動節流、暫停續爬"
aliases:
  - "整站爬取：爬蟲類別、自動節流、暫停續爬"
type: knowledge-point
video_id: "19rAaXNSaQ"
source_note: "[[Scrapling：Python 開源網頁爬取框架]]"
origin: "00:40"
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

# 整站爬取：爬蟲類別、自動節流、暫停續爬

想爬整站就寫一個爬蟲類別（用法像 Scrapy）；網站回應變慢或開始擋你時會自動放慢速度，並可選擇遵守 robots.txt；爬到一半可暫停、下次從原本進度接著爬，結果可輸出成 JSON、CSV。

> 「它會自動放慢速度」
>
> — [[Scrapling：Python 開源網頁爬取框架#投影片 7：自動節流：回應變慢或被擋就放慢，可遵守 robots.txt（00:38–00:43）|00:40]]

> [!quote]- 前後文（00:31–00:48）
> - [00:31] 想爬整個網站
> - [00:32] 就寫一個爬蟲類別
> - [00:34] 用法跟Scrapy很像
> - [00:35] 可以同時爬很多頁
> - [00:36] 再來同時請求數可以設定
> - [00:38] 網站回應變慢或開始擋你
> - **[00:40] 它會自動放慢速度**
> - [00:41] 還能選擇遵守robots.txt
> - [00:43] 爬到一半可以暫停
> - [00:44] 下次從原本的進度接著爬
> - [00:46] 結果能輸出成JSON CSV這些格式
> - [00:48] 再來它還內建了代理輪替功能

![出處圖](../_attachments/19rAaXNSaQ/slide_07.jpg)

**標示：** 作者主張，未查證

## 出處

- [[Scrapling：Python 開源網頁爬取框架#投影片 7：自動節流：回應變慢或被擋就放慢，可遵守 robots.txt（00:38–00:43）|Scrapling：Python 開源網頁爬取框架]]（00:40）
