# Google Gemini 團隊開源 demolab：讓 AI 寫網頁與研究報告不再像模板

- 來源：https://www.facebook.com/share/v/1Gz1aXJQLB/
- 平台 / 上傳者：Facebook / 10xboost AndyLin
- 長度：02:29 (149.5s)
- 逐字稿來源：whisper (groq)
- 更新日期：2026-12-27
- **關鍵字：** #Google Gemini #demolab #Agent Skills #deep-research #research-visuals #frontend design #視差網站 #Claude Code #開源專案 #Nano Banana

[摘要](#摘要與名詞說明)｜[總結圖表](#總結圖表)｜[思維導圖](#思維導圖)｜[圖文對照](#圖文對照畫面--逐字稿)｜[附錄：補充資料](#附錄補充資料影片未呈現的資訊)

## 摘要與名詞說明

## 一句話重點

Gemini 團隊開源 `google-gemini/demolab` 四套 Agent 技能檔（研究、畫圖、網頁設計、4K 視差），可裝進 Claude Code 等代理；效果數字全是團隊內部盲測。

## 四套技能

| 技能 | 做什麼 | 自評數字（未查證） |
|---|---|---|
| deep-research | 2–5 個子代理追一手來源，彙整報告 | 超過 90% 評審偏好 |
| research-visuals | HTML／SVG 數據圖，Nano Banana 3 剖面圖與地圖 | 80 次贏 78 次（97.5%） |
| gemini-frontend-design | 字級、配色、版面規矩 | 67%／75% 偏好 |
| nano-banana-parallax | 透明圖層做三層景深 4K 網站 | 無 |

## 安裝前注意

- 非 Google 官方支援產品，也不在漏洞懸賞範圍。
- 透明圖層與視差網站需付費 `GEMINI_API_KEY` 和 Node 22 以上；沒金鑰時畫圖退回純程式碼模式。

## 轉錄校正備註

逐字稿由 Groq Whisper 轉錄，依畫面燒入字幕校正（如「Cloud Code」→「Claude Code」、「Rimi」→「README」）。標題依內容自擬。

## 總結圖表

![總結圖表](Google-Gemini-團隊開源-d_總結圖.png)

- 原圖：[Google-Gemini-團隊開源-d_總結圖.png](Google-Gemini-團隊開源-d_總結圖.png)；圖表為整理者依影片歸納，用語不一定是影片原話；影片中的主張未查證。

## 思維導圖

![思維導圖](mindmap.png)

- 原圖：[mindmap.png](mindmap.png)；文字大綱：[mindmap.md](mindmap.md)（與本報告同資料夾）

## 圖文對照（畫面 + 逐字稿）

### 主題 1：Gemini 團隊開源四套技能（00:00–00:25）

![00:00](frames/slide_01.jpg)

**重點：** 講者說 Google 把 Gemini 團隊做示範用的四套技能開源，痛點是 AI 寫的網頁像模板、報告只有純文字。

Google把Gemini團隊做示範用的四套技能開源了，還能裝進Claude Code，這個技能庫叫DemoLab，截至2026年12月25日有9280顆星，平常教AI寫網頁總像同一個模板，做研究報告也常只有滿頁純文字，團隊把工作步驟寫成技能檔，給能執行任務的AI代理照著做，不用每次重貼長提示詞。

### 主題 2：Deep Research：派子代理查證（00:25–00:38）

![00:25](frames/slide_02.jpg)

**重點：** 派 2 到 5 個子代理分頭找一手來源再彙整；README 稱超過九成 AI 評審偏好（講者主張）。

第一套Deep Research，適合查證複雜題目，它派出子代理分頭搜尋一手來源，再彙整報告，README 說，團隊用Gemini 4做了數百次盲測，超過九成評審偏好這套產出。

### 主題 3：Research Visuals：把證據畫成圖（00:38–00:55）

![00:38](frames/slide_03.jpg)

**重點：** 數據圖用 HTML／SVG 程式碼畫，剖面圖和地圖用 Nano Banana 3；40 題盲測 80 次贏 78 次（內部評估）。

第二套，Research Visuals，把研究結果做成圖表或剖面圖，數據圖用程式碼繪製，剖面圖和地圖則用 Nano Banana 3，README 說，在40題的AI評審盲測中，它搭配研究技能，80次對比贏了78次，勝過搭配Mermaid。

### 主題 4：Gemini Frontend Design：網頁設計規矩（00:55–01:09）

![00:55](frames/slide_04.jpg)

**重點：** 內文最多三種字級，避開常見配色和首屏對半切版；內部評估偏好 67%／75%。

第三套，Gemini Frontend Design，替網頁排版和配色訂規則，它限制內文最多三種字級，避開常見的米白或霓虹套路，和首屏對半切版，README 說，內部評估中，對比不裝技能時它獲得67%的偏好對比第三方技能時獲得75%第四套Nano Banana Parallax做出畫面隨捲動產生景深效果的4K網站。

### 主題 5：Nano Banana Parallax：4K 視差網站（01:09–01:27）

![01:09](frames/slide_05.jpg)

**重點：** 用原生透明圖層疊三層景深，再自動開瀏覽器檢查文字對比度。

它用原生透明圖層疊出三層景深，再自動開瀏覽器檢查文字對比度。

### 主題 6：授權與安裝（01:27–01:41）

![01:27](frames/slide_06.jpg)

**重點：** Apache 2.0、1.3.0 版；支援 Antigravity、Codex、Cursor；Claude Code 兩行指令，也可用 npx 單獨挑技能。

專案採 Apache 2.0授權，外掛已更新到1.3.0版，不只Antigravity和Codex，Claude Code貼兩行指令就裝好，也能用NPX指令單獨挑選想裝的技能，同樣支援Cursor。

### 主題 7：動手前的三個限制（01:41–02:09）

![01:41](frames/slide_07.jpg)

**重點：** 非 Google 官方支援、不在漏洞懸賞範圍；勝率全是內部盲測；透明圖層和視差網站要付費金鑰與 Node 22 以上。

動手前還有三個限制要注意，要注意，README 明講，這不是Google官方支援產品，也不在漏洞懸賞範圍，第二，這些67%到97.5%高勝率，全是團隊內部盲測，沒有第三方獨立評測，透明圖層和4K 視差網站的生圖，需要付費Gemini API金鑰，視差網站還需要Node 22以上版本的執行環境，沒設金鑰時，畫圖技能會退回用程式碼製圖的模式。

### 主題 8：誰適合裝（02:09–02:29）

![02:09](frames/slide_08.jpg)

**重點：** 常用 Claude Code 或 Codex 做網頁和研究報告的人划算；只用 AI 聊天的人暫時用不到。

常用Claude Code或Codex做網頁和研究報告的人，裝這包很划算，若只用AI聊天問答，這些給代理讀的技能檔暫時用不到，這四個技能你最想先裝哪一個？留言告訴我，專案連結在說明欄，想學更多，我的所有AI教學都公開放在十倍學院，可以見描述欄位。

## 附錄：補充資料（影片未呈現的資訊）

### 貼文說明（原文）

叫 AI 寫網頁總像模板，研究報告也只有純文字？

截至 2026-12-25，Google Gemini 團隊開源的 `google-gemini/demolab` 上線 66 天破 9,280 顆星、單日新增 550 星，採 Apache-2.0 授權並更新至 1.3.0 版，直接支援 Claude Code、Codex、Cursor 與 Antigravity。

1️⃣ 研究與畫圖：`deep-research` 派 2 到 5 個子代理追一手來源，README 說 Gemini 4 盲測獲超過 90% 評審偏好。`research-visuals` 用 HTML／SVG 畫數據圖表，再用 Nano Banana 3 生成透明剖面圖；README 稱 40 題盲測在 80 次對比贏過 Mermaid 78 次（97.5%）。

2️⃣ 前端與 4K 視差：`gemini-frontend-design` 限制內文最多 3 種字級並避開常見模板，README 稱內部評估比無技能偏好 67%、勝過第三方技能 75%。`nano-banana-parallax` 用透明圖層與 Playwright 品管做出 4K 3 層 2.5D 視差網站。

3️⃣ 安裝與提醒：Claude Code 可兩步裝好，也能用 `npx` 單獨安裝。注意 README 明言非 Google 官方產品；勝率皆為內部評估；透明圖層與 4K 視差需付費 `GEMINI_API_KEY`，無金鑰時 `research-visuals` 會退回純 HTML／SVG。

專案：https://github.com/google-gemini/demolab
README：https://github.com/google-gemini/demolab/blob/main/README.md
研究視覺技能：https://github.com/google-gemini/demolab/blob/main/skills/research-visuals/SKILL.md
視差網站技能：https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md
畫面取自專案頁與 README，數據出自 GitHub 與專案文件（各項勝率依 README 揭露之內部評估結果）。

### 整理者查核（2026-12-27）

以 GitHub API 查 `google-gemini/demolab`：儲存庫存在，建立於 2026-10-20，授權 Apache-2.0，查詢當下 11,097 顆星（影片說截至 12-25 為 9,280）。只查了這幾項，技能內容、勝率與安裝方式未查證。

## 已知轉錄錯誤

| 時間 | 聽成 | 應為 |
|---|---|---|
| 00:03 | Cloud Code | Claude Code（來源：畫面字幕） |
| 00:22 | 長題詩詞 | 長提示詞（來源：畫面字幕） |
| 00:28 | 他派出子代理 | 它派出子代理（來源：畫面字幕） |
| 00:32 | Rimi說 | README 說（來源：畫面字幕） |
| 00:40 | 棚面圖 | 剖面圖（來源：畫面字幕） |
| 00:43 | 資料圖用 | 數據圖用（來源：畫面字幕） |
| 00:45 | 棚面圖和地圖則用NanoBanana 3 | 剖面圖和地圖則用 Nano Banana 3（來源：畫面字幕） |
| 00:47 | Rimi說 | README 說（來源：畫面字幕） |
| 00:50 | 他搭配研究技能 | 它搭配研究技能（來源：畫面字幕） |
| 00:56 | Gemini Front End Design | Gemini Frontend Design（來源：畫面字幕） |
| 00:57 | 定規則 | 訂規則（來源：畫面字幕） |
| 01:00 | 三種字集 | 三種字級（來源：畫面字幕） |
| 01:05 | 和手平對半切板 | 和首屏對半切版（來源：畫面字幕） |
| 01:06 | Rimi說 | README 說（來源：畫面字幕） |
| 01:21 | 透明塗層 | 透明圖層（來源：畫面字幕） |
| 01:27 | 裝暗材Apache | 專案採 Apache（來源：畫面字幕） |
| 01:31 | Anti-Gravity | Antigravity（來源：畫面字幕） |
| 01:33 | Cloud Code | Claude Code（來源：畫面字幕） |
| 01:44 | REME名獎 | README 明講（來源：畫面字幕） |
| 01:45 | 則不是 | 這不是（來源：畫面字幕） |
| 01:47 | 漏洞選賞 | 漏洞懸賞（來源：畫面字幕） |
| 01:56 | 4K 4X網站 | 4K 視差網站（來源：畫面字幕） |
| 02:01 | 4X網站 | 視差網站（來源：畫面字幕） |
| 02:05 | 沒設金鑰匙 | 沒設金鑰時（來源：畫面字幕） |
| 02:05 | 用成試碼 | 用程式碼（來源：畫面字幕） |
| 02:09 | Cloud Code | Claude Code（來源：畫面字幕） |
