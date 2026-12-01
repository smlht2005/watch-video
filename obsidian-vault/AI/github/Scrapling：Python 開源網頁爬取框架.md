---
title: "Scrapling：Python 開源網頁爬取框架"
type: video-note
source: "https://www.facebook.com/share/r/19rAaXNSaQ/"
platform: "Facebook"
video_id: "19rAaXNSaQ"
uploader: "小礦工挖挖礦"
category: "AI/github"
date: "2026-12-01"
status: reviewed
origin_folder: "watch-output/AI/github/Scrapling-Python-開源網頁爬取框架_2026-12-01_Facebook__19rAaXNSaQ"
generated_by: watch-archive
aliases:
  - "Scrapling：Python 開源網頁爬取框架"
tags:
  - "watch-archive"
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
  - "[[github_Scrapling：整合請求、隱形瀏覽器與解析的 Python 爬取框架]]"
  - "[[github_網站改版時用相似度演算法找回元素]]"
  - "[[github_整站爬取：爬蟲類別、自動節流、暫停續爬]]"
  - "[[github_一行程式把網頁轉成 Markdown 餵給 AI]]"
  - "[[github_MCP 伺服器與技能：讓 AI 代理直接抓資料]]"
  - "[[github_效能比較：文字擷取比 BeautifulSoup＋lxml 快約 785 倍（專案自測）]]"
  - "[[github_抓資料前先看使用條款，別抓個資、別灌爆伺服器]]"
---

# Scrapling：Python 開源網頁爬取框架

## 思維導圖

- Scrapling 網頁爬取框架
  - 是什麼
    - Python 爬取框架
    - 9.7萬顆星（作者說法）
  - 怎麼抓
    - 靜態與JS渲染網頁
    - 隱形瀏覽器、Cloudflare
  - 取資料
    - CSS選擇器、XPath
    - 改版用相似度找回元素
  - 整站爬取
    - 爬蟲類別像Scrapy
    - 自動節流、robots.txt
    - 暫停續爬、JSON／CSV
  - 進階
    - 代理輪替與重試
    - 一行轉成Markdown
  - 搭配AI
    - MCP伺服器與技能
    - 終端機一行指令
  - 效能與授權
    - 快785倍（專案自測）
    - BSD三條款開源
  - 使用前提
    - 看網站使用條款
    - 別抓個資、別灌爆

## 圖文對照（畫面 + 逐字稿）

### 投影片 1：開源專案 Scrapling：從抓一頁到整站爬取（00:00–00:07）

![00:00](../../_attachments/19rAaXNSaQ/slide_01.jpg)

**重點：** 作者（頻道「小礦工挖挖礦」，Facebook Reel）介紹一個開源的網頁爬取專案 Scrapling，GitHub 上有 9.7 萬多顆星（貼文說明同為九萬七千多顆；星數為作者說法，未查證）。

**標籤：** #Scrapling #GitHub星數

這個開源專案能幫你把網頁資料爬下來，從抓一頁到整站爬取都能做，它叫Scrapling，GitHub上有97000多顆星。

### 投影片 2：它是什麼：Python 的爬取框架（00:07–00:13）

![00:07](../../_attachments/19rAaXNSaQ/slide_02.jpg)

**重點：** Scrapling 是 Python 的網頁爬取框架，把快速請求、隱形瀏覽器和解析功能整合在同一個函式庫裡（作者說法）。

**標籤：** #Python #爬取框架

簡單說它是Python的網頁爬取框架，把快速請求、隱形瀏覽器和解析功能，整合在同一個函式庫裡。

### 投影片 3：網頁怎麼抓：靜態、JS 渲染，內建隱形瀏覽器（00:13–00:21）

![00:13](../../_attachments/19rAaXNSaQ/slide_03.jpg)

**重點：** 靜態網頁和需要 JavaScript 渲染的網頁都能抓，還能和網站互動；內建隱形瀏覽器，Cloudflare 驗證頁面也能自動處理（作者說法，未查證）。

**標籤：** #隱形瀏覽器 #Cloudflare

靜態網頁能抓，需要JavaScript渲染的網頁也能抓，還能跟網站互動，它內建隱形瀏覽器Cloudflare的驗證頁面。

### 投影片 4：取出資料：CSS 選擇器、XPath 或文字搜尋（00:21–00:27）

![00:21](../../_attachments/19rAaXNSaQ/slide_04.jpg)

**重點：** 抓到頁面後可以用 CSS 選擇器、XPath 或文字搜尋取出需要的資料。

**標籤：** #CSS選擇器 #XPath

也能自動處理，抓到以後可以用CSS選擇器，XPath或是文字搜尋，來取出你要的資料。

### 投影片 5：網站改版也不怕：相似度演算法找回元素（00:27–00:31）

![00:27](../../_attachments/19rAaXNSaQ/slide_05.jpg)

**重點：** 網站改版時，靠相似度演算法比對元素特徵，重新找回要的那個元素（作者說法，未查證）。

**標籤：** #改版 #相似度演算法

網站改版的時候，它還能靠相似度演算法，重新找回你要的那個元素。

### 投影片 6：整站爬取：寫一個爬蟲類別，用法像 Scrapy（00:31–00:38）

![00:31](../../_attachments/19rAaXNSaQ/slide_06.jpg)

**重點：** 想爬整個網站就寫一個爬蟲類別，用法與 Scrapy 很像，可同時爬很多頁、同時請求數可設定。

**標籤：** #整站爬取 #爬蟲類別

想爬整個網站，就寫一個爬蟲類別，用法跟Scrapy很像，可以同時爬很多頁，再來同時請求數可以設定。

### 投影片 7：自動節流：回應變慢或被擋就放慢，可遵守 robots.txt（00:38–00:43）

![00:38](../../_attachments/19rAaXNSaQ/slide_07.jpg)

**重點：** 網站回應變慢或開始擋你時會自動放慢速度，並可選擇遵守 robots.txt。

**標籤：** #自動節流 #robots.txt

網站回應變慢或開始擋你，它會自動放慢速度，還能選擇遵守robots.txt。

### 投影片 8：暫停與續爬、輸出 JSON／CSV（00:43–00:48）

![00:43](../../_attachments/19rAaXNSaQ/slide_08.jpg)

**重點：** 爬到一半可以暫停，下次從原本的進度接著爬；結果可輸出成 JSON、CSV 等格式。

**標籤：** #暫停續爬 #JSON #CSV

爬到一半可以暫停，下次從原本的進度接著爬，結果能輸出成JSON CSV這些格式。

### 投影片 9：代理輪替與重試，一行程式把網頁轉成 Markdown（00:48–00:58）

![00:48](../../_attachments/19rAaXNSaQ/slide_09.jpg)

**重點：** 內建代理輪替，請求被擋時會自動偵測並重試；一行程式（page.markdown()）可把網頁轉成乾淨的 Markdown，直接餵給大型語言模型。

**標籤：** #代理輪替 #Markdown

再來它還內建了代理輪替功能，請求被擋的時候會自動偵測，然後重試，一行程式就能把網頁轉成乾淨的Markdown，直接餵給大型語言模型。

### 投影片 10：AI 代理也能用：MCP 伺服器與技能（00:58–01:04）

![00:58](../../_attachments/19rAaXNSaQ/slide_10.jpg)

**重點：** 提供 MCP 伺服器和技能，讓 Claude、Cursor 這類 AI 代理直接用它去抓資料，不寫程式也行。

**標籤：** #MCP #AI代理

它還有MCP伺服器和技能，讓Claude Cursor這類AI代理，直接用它去抓資料，不寫程式也行。

### 投影片 11：終端機一行指令把網頁存成文字、Markdown 或 HTML（01:04–01:08）

![01:04](../../_attachments/19rAaXNSaQ/slide_11.jpg)

**重點：** 在終端機下一行指令，就能把網頁存成文字、Markdown 或 HTML 檔。

**標籤：** #命令列

終端機下一行指令，就能把網頁存成文字，Markdown或HTML檔。

### 投影片 12：速度：文字擷取比 BeautifulSoup＋lxml 快約 785 倍（01:08–01:14）

![01:08](../../_attachments/19rAaXNSaQ/slide_12.jpg)

**重點：** 作者說 README 裡的測試顯示，文字擷取速度比 BeautifulSoup 搭 lxml 快約 785 倍；畫面表格為 5000 個巢狀元素的文字擷取測試（數字為專案自家測試，未查證，細節見補充資料）。

**標籤：** #效能 #785倍

README裡的測試 文字擷取速度比BeautifulSoup搭lxml 快了約785倍.

### 投影片 13：完整開源：BSD 三條款，程式碼公開在 GitHub（01:14–01:18）

![01:14](../../_attachments/19rAaXNSaQ/slide_13.jpg)

**重點：** 整個專案開源，授權是 BSD 三條款，程式碼公開在 GitHub。

**標籤：** #BSD三條款 #開源

整個專案開源，授權是BSD三條款，程式碼公開在GitHub上。

### 投影片 14：使用前提與領取方式（01:18–01:27）

![01:18](../../_attachments/19rAaXNSaQ/slide_14.jpg)

**重點：** 作者提醒抓資料前要先看網站的使用條款、別抓個資、也別一次灌爆別人的伺服器；結尾是導流：留言「爬蟲」就私訊傳工具連結（與內容無關的導流）。

**標籤：** #使用條款 #導流

先說前提，抓資料之前，要先看該網站的使用條款，別抓個資，也別一次灌爆別人的伺服器，想要這個工具嗎，留言爬蟲，我傳給你。


## 知識點

- [[github_Scrapling：整合請求、隱形瀏覽器與解析的 Python 爬取框架]]
- [[github_網站改版時用相似度演算法找回元素]]
- [[github_整站爬取：爬蟲類別、自動節流、暫停續爬]]
- [[github_一行程式把網頁轉成 Markdown 餵給 AI]]
- [[github_MCP 伺服器與技能：讓 AI 代理直接抓資料]]
- [[github_效能比較：文字擷取比 BeautifulSoup＋lxml 快約 785 倍（專案自測）]]
- [[github_抓資料前先看使用條款，別抓個資、別灌爆伺服器]]

## 補充資料

### S1｜貼文：Facebook 貼文說明欄（完整文字）
- 來源：影片所在的 Facebook Reel 貼文說明欄（頻道「小礦工挖挖礦」）；取得日期：2026-12-01；取得方式：歸檔時由 `meta.json.title_raw` 取得（腳本抓取的貼文標題欄，結尾被平台截斷在「讓 Clau…」）。
- 為何需要補充：影片只有口語與字卡，貼文說明欄有完整的專案名稱與字詞寫法，可用來核對逐字稿（Scrapling、XPath、Scrapy、Markdown、Claude、Cursor、BSD 三條款）。
### 原文（逐字）
```text
這個開源專案，能幫你把網頁資料爬下來，從抓一頁到整站爬取都能做。 它叫 Scrapling，GitHub 上有九萬七千多顆星。它是 Python 的網頁爬取框架，把快速請求、隱形瀏覽器和解析功能整合在同一個函式庫裡：能抓需要 JavaScript 渲染的網頁，Cloudflare 驗證頁面也能自動處理，網站改版時還能用相似度演算法找回元素。 想爬整站，就寫一個類似 Scrapy 的爬蟲類別，支援自動節流、暫停續爬、代理輪替，結果可輸出成 JSON、CSV；一行程式能把網頁轉成 Markdown 餵給 AI，也有 MCP 伺服器讓 Clau
```
### Claude 的對照分析
- 與影片一致：貼文說明與旁白逐項對得上（九萬七千多顆星＝「97000多顆星」、相似度演算法、MCP 伺服器、Markdown）。
- 貼文結尾被截斷；影片旁白最後的「先說前提…留言『爬蟲』我傳給你」是導流，與專案內容無關。
### 備註
- 星數、功能與效能皆為作者與專案自述，未查證。

### S2｜畫面遺漏：README 效能測試表（01:08–01:14 畫面）
- 來源：影片畫面（「README 效能測試」卡片，截圖 `frames/slide_12.jpg`，原始解析度取自 01:12）；取得日期：2026-12-01；取得方式：從影片取原始解析度畫面逐字抄錄。
- 為何需要補充：旁白只說「文字擷取速度比 BeautifulSoup 搭 lxml 快約 785 倍」，畫面是完整對照表。
### 原文（逐字）
```text
Text Extraction Speed Test (5000 nested elements)
### | Library          | Time (ms) | vs Scrapling
1 | Scrapling        | 1.99      | 1.0x
2 | Parsel/Scrapy    | 2.06      | 1.035
3 | Raw Lxml         | 2.56      | 1.286
4 | PyQuery          | 23.98     | ~12x
5 | Selectolax       | 197.02    | ~99x
6 | MechanicalSoup   | 1545.15   | ~776.5x
7 | BS4 with Lxml    | 1562.1    | ~785.0x
8 | BS4 with html5lib| 3412.73   | ~1714.9x
```
### Claude 的對照分析
- 補充直接寫明：影片的「約 785 倍」對應第 7 列「BS4 with Lxml」。
- 據此推定（非補充直接寫明）：「vs Scrapling」欄是各函式庫相對 Scrapling 的耗時倍數（耗時越短越好）；Parsel/Scrapy 與 Raw Lxml 其實與 Scrapling 接近（1.0x～1.3x），明顯的差距主要是對 BeautifulSoup 類函式庫。
### 備註
- 這是專案 README 的自家基準測試（5000 個巢狀元素的文字擷取），測試條件與可重現性未查證；「785 倍」只適用於該測試，不是所有爬取情境的整體速度。

## 來源

- 原始資料夾：`watch-output/AI/github/Scrapling-Python-開源網頁爬取框架_2026-12-01_Facebook__19rAaXNSaQ`
- 逐字稿來源：whisper (groq)
