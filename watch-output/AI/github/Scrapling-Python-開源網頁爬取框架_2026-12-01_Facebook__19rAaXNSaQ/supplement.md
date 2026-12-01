# 補充資料

## S1｜貼文：Facebook 貼文說明欄（完整文字）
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

## S2｜畫面遺漏：README 效能測試表（01:08–01:14 畫面）
- 來源：影片畫面（「README 效能測試」卡片，截圖 `frames/slide_12.jpg`，原始解析度取自 01:12）；取得日期：2026-12-01；取得方式：從影片取原始解析度畫面逐字抄錄。
- 為何需要補充：旁白只說「文字擷取速度比 BeautifulSoup 搭 lxml 快約 785 倍」，畫面是完整對照表。
### 原文（逐字）
```text
Text Extraction Speed Test (5000 nested elements)
# | Library          | Time (ms) | vs Scrapling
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
