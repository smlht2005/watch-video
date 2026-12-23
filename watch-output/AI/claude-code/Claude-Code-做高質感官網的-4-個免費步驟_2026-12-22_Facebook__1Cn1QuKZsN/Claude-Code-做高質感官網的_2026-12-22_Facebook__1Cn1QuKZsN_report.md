# Claude Code 做高質感官網的 4 個免費步驟

- 來源：https://www.facebook.com/share/r/1Cn1QuKZsN/
- 平台 / 上傳者：Facebook / AI小魔女Airi - 數位事業打造
- 長度：01:19 (78.6s)
- 逐字稿來源：whisper (groq)
- 更新日期：2026-12-22
- **關鍵字：** #Claude Code #官網製作 #Framer Motion #Motion #UI/UX Pro Max #21st.dev #設計技能包 #React 元件庫 #Next.js #一人公司

[摘要](#摘要與名詞說明)｜[思維導圖](#思維導圖)｜[圖文對照](#圖文對照畫面--逐字稿)｜[附錄：補充資料](#附錄補充資料影片未呈現的資訊)

## 摘要與名詞說明

**一句話重點**：用 Claude Code 寫程式，再補上動畫套件、設計技能包與現成元件提示詞，讓 AI 做的網頁不再有「塑膠感」。

以下價格、時間與效果皆為講者主張，未查證。

| 時間 | 重點 |
|---|---|
| 00:00 | 講者稱外面報價 30 萬的官網，用 4 個免費步驟、5 分鐘就能上線 |
| 00:14 | 第一步：終端機貼一行指令安裝 Claude Code，由 AI 建專案、寫程式 |
| 00:21 | 第二步：加上 Framer Motion 動畫套件，做出懸停與滾動的微動效 |
| 00:34 | 第三步：裝 UI/UX Pro Max 開源設計技能包，提供排版、配色、留白標準 |
| 00:47 | 第四步：在 21st.dev 挑區塊、複製提示詞、貼給 Claude Code |
| 01:01 | 結語：留言「官網」領取指令與教學 |

## 看影片時要留意

- **「一行指令」只裝好 Claude Code**，做出官網還要後面三步與自己下的提示詞；影片沒有示範建站的提示詞。
- **「上線」沒有示範**：畫面成品跑在 localhost:3000（本機預覽），沒有網域與部署步驟。
- **「免費」有限制**：21st.dev 畫面寫免費帳號一天可複製兩個提示詞；motion.dev 畫面有付費的 Motion+（詳見附錄 S1）。Claude Code 本身的使用費用影片沒有說明。
- 畫面是動畫重製的示意，不是完整的實機錄影。

## 名詞說明

- **Framer Motion**：網頁動畫套件，現名 Motion（motion.dev 畫面寫「Previously Framer Motion」）。
- **UI/UX Pro Max**：給 AI 編碼工具用的設計技能包，內含風格、配色、字體搭配等資料。
- **21st.dev**：React 元件庫，元件可複製成給 AI 的提示詞。

## 轉錄校正備註

逐字稿由 Groq Whisper 轉錄後轉繁體，並用畫面字幕核對；刪除片尾一行幻覺文字。

## 操作 SOP（依影片整理，照著做）


指令以影片畫面為準；影片沒示範的步驟另外標明。Claude 沒有實際執行這些指令。

### 1. 安裝 Claude Code

**前置條件**
- 一台能開終端機的電腦，以及可使用 Claude Code 的帳號（推測；影片未說明帳號與費用）

**步驟**
1. 打開終端機。（00:14）
2. 貼上對應系統的安裝指令並執行（00:17）：
   - macOS／Linux／WSL：`curl -fsSL https://claude.ai/install.sh | bash`
   - Windows PowerShell：`irm https://claude.ai/install.ps1 | iex`

   ![官方快速入門頁的安裝指令](frames/frame_0014.jpg)
3. 看到安裝完成後，在專案資料夾啟動 `claude`（影片未示範；推測）。
4. 請 Claude 建立網站專案。畫面卡片寫的技術是 Next.js + Tailwind（00:20）；實際提示詞影片未示範。

**注意事項**
- 指令出自畫面上的 code.claude.com/docs/en/quickstart，執行前請到該頁核對。

### 2. 加上 Motion（原 Framer Motion）

**前置條件**
- 已完成第 1 章，並在網站專案資料夾內（推測）

**步驟**
1. 開啟 motion.dev，複製首頁的安裝指令。（00:22）
2. 在專案內執行 `npm install motion && npx motion-ai`。（00:25）

   ![motion.dev 的安裝指令](frames/frame_0020.jpg)
3. 在 motion.dev 的 Examples 頁挑選想要的效果，例如懸停或滾動。（00:28）
4. 請 Claude 把效果加進網頁（影片未示範提示詞）。

**注意事項**
- `npx motion-ai` 會另外安裝技能並連接 Motion 的 MCP 伺服器（見附錄 S2）；只要動畫套件的話，執行前半段即可。
- 部分範例屬付費的 Motion+。

### 3. 安裝 UI/UX Pro Max 設計技能包

**前置條件**
- 已安裝 Node.js 與 npm（推測）

**步驟**
1. 開啟 uupm.cc，確認目前的安裝方式。（00:36）

   ![UI/UX Pro Max 首頁](frames/frame_0028.jpg)
2. 安裝 CLI：`npm install -g ui-ux-pro-max-cli`（影片未示範；依 npm 套件說明，見附錄 S2）。
3. 在專案內執行 `uipro init --ai claude`。畫面只顯示到 `uipro init --ai`，`claude` 依套件說明補上。（00:36）

**注意事項**
- npm 上另有 `uipro-cli`，兩者都沒有填原始碼連結，安裝前請到 uupm.cc 核對套件名稱。

### 4. 從 21st.dev 加入現成元件

**前置條件**
- 已完成第 1 章，網站可在本機預覽（推測）

**步驟**
1. 開啟 21st.dev/community/components。（00:48）

   ![21st.dev 元件庫](frames/frame_0038.jpg)
2. 挑一個喜歡的區塊。（00:52）
3. 點一下複製提示詞（畫面標籤「COPY PROMPT」）。（00:55）
4. 貼給 Claude Code，並說明要放在哪裡。畫面範例：「把這個 3D 光球元件無縫拼進我的首頁！」（00:59）
5. 在 localhost:3000 檢查結果。（01:00）

   ![元件拼入完成](frames/frame_0047.jpg)

**注意事項**
- 畫面寫免費帳號一天可複製兩個提示詞。
- 30 秒完成是講者主張，未查證。

### 5. 部署上線

影片未示範。影片提到「直接上線」，但畫面只到本機預覽。

## 思維導圖

![思維導圖](mindmap.png)

- 原圖：[mindmap.png](mindmap.png)；文字大綱：[mindmap.md](mindmap.md)（與本報告同資料夾）

## 圖文對照（畫面 + 逐字稿）

### 開場：花 0 元做出 30 萬等級官網（00:00–00:14）

![00:00](frames/slide_01.jpg)

**重點：** 講者稱外面報價 30 萬的高質感官網，用 AI 就能做出來，不用會寫程式、不用懂設計、不用等外包一個月。畫面列出四個工具：Claude Code、Framer Motion、UI/UX Pro Max、21st.dev，並標示皆為 FREE。金額與「5 分鐘上線」為講者主張，未查證。

**標籤：** #30 萬官網 #4 個免費工具

一個外面報價30萬的高質感官網，我剛剛用一行指令就讓AI幫我做出來了，不用會寫程式、不用懂設計、更不用等外包一個月，只要4個免費步驟，5分鐘直接上線。

### 步驟 1：安裝 Claude Code（00:14–00:21）

![00:14](frames/slide_02.jpg)

**重點：** 打開終端機，貼上官方快速入門頁的一行安裝指令，裝好 Claude Code，之後由 AI 建專案、寫程式碼。畫面指令是 macOS／Linux／WSL 版；同一頁另有 Windows PowerShell 版（見附錄 S1）。畫面卡片寫會用 Next.js + Tailwind 搭好專案，但影片沒有示範實際下的提示詞。

**標籤：** #Claude Code #安裝指令 #終端機

第一步，打開終端機，貼上這一行指令，裝好Claude Code，讓AI直接幫你建專案，寫程式碼。

### 步驟 2：加上 Framer Motion 動畫套件（00:21–00:34）

![00:21](frames/slide_03.jpg)

**重點：** 講者認為以前 AI 做的網頁死板又廉價，加上動畫套件後，滑鼠移過去、往下滑動都有蘋果官網那種絲滑微動效（講者主張，未查證）。畫面的 motion.dev 註明此套件已改名：「Previously Framer Motion」，安裝指令是 npm install motion。畫面也出現付費方案 Motion+，並非所有範例都免費。

**標籤：** #Framer Motion #Motion #微動效

第二步，加上Framer Motion動畫套件，以前AI做出來的網頁死板又廉價，加上它，滑鼠移過去，往下滑動，全部都有蘋果官網那種絲滑微動效。

### 步驟 3：裝上 UI/UX Pro Max 設計技能包（00:34–00:47）

![00:34](frames/slide_04.jpg)

**重點：** 安裝開源設計技能包，把排版、配色與留白標準交給 Claude 參考，減少廉價的「AI 塑膠感」（講者主張，未查證）。畫面顯示內容有 57 種風格、95 組配色、56 組字體搭配，支援 8 種技術棧；安裝指令 uipro init --ai 只露出前半段，完整寫法見附錄 S2。

**標籤：** #UI/UX Pro Max #設計技能包 #AI 塑膠感

第三步，裝上UI/UX Pro Max 這個開源設計技能包，直接把頂級設計師的排版、配色跟留白標準灌進 Claude 腦袋裡，從此徹底告別廉價的AI塑膠感。

### 步驟 4：從 21st.dev 複製元件提示詞，貼給 Claude Code（00:47–01:01）

![00:47](frames/slide_05.jpg)

**重點：** 打開 21st.dev 元件庫，挑一個喜歡的區塊，點一下複製提示詞，直接貼給 Claude Code，講者稱 30 秒內就會拼進網站（講者主張，未查證）。畫面動畫顯示 Claude 讀取 app/page.tsx、寫入元件檔、對齊配色與動效。注意畫面上的網站原文：免費帳號一天只能複製兩個提示詞。

**標籤：** #21st.dev #複製提示詞 #元件庫

第四步最作弊，打開 21st.dev 這個免費高級元件庫，挑一個你最愛的區塊，點一下複製提示詞，直接貼給Claude Code，30秒內它就會無縫拼進你的網站。

### 結語：一杯咖啡的時間，留言領教學（01:01–01:19）

![01:01](frames/slide_06.jpg)

**重點：** 講者總結外面收 10 萬、30 萬的官網，現在一個人喝杯咖啡的時間就能搞定（講者主張，未查證），並邀請留言「官網」領取安裝指令與教學。畫面成品只跑在 localhost:3000，影片沒有示範網域與部署上線。

**標籤：** #成本對比 #留言領取

外面收你10萬、30萬的官網，現在你一個人喝杯咖啡的時間就能搞定，我把這四步的一鍵安裝指令、技能包連結，跟完整教學全部整理好了，留言「官網」，我直接私訊發給你。

## 附錄：補充資料（影片未呈現的資訊）


### S1｜畫面遺漏：四個步驟的指令與網站文字
- 來源：影片畫面 00:17、00:21、00:25、00:36、00:39、00:53、01:00；取得日期：2026-12-22；取得方式：Claude 從原始解析度截圖抄錄
- 為何需要補充：講者只說「貼上這一行指令」，沒有唸出指令、網址與使用限制
**原文（逐字）**
```
【步驟 1】https://code.claude.com/docs/en/quickstart
macOS, Linux, WSL:
curl -fsSL https://claude.ai/install.sh | bash
Windows PowerShell:
irm https://claude.ai/install.ps1 | iex
（卡片）自動建置專案：Next.js + Tailwind 一鍵搭好
（卡片）全自動寫程式碼：自然語言下指令直接改檔案

【步驟 2】https://motion.dev
Free and open source. Previously Framer Motion.
npm install motion && npx motion-ai
（範例頁）Unlock 580+ premium examples, Motion UI, AI Kit and private community access.

【步驟 3】https://www.uupm.cc
UI UX Pro Max Design Intelligence
$ uipro init --ai            ← 後面未顯示
57 UI Styles／95 Color Palettes／56 Font Pairings／8 Tech Stacks／24 Chart Types／29 Landing Patterns

【步驟 4】https://21st.dev/community/components
React components made by design engineers. Every piece runs live, has an author and copies as a prompt for your coding agent
Keep browsing with a free account
See all 12,000+ components, 517 templates, 1,066 themes and 138 apps, save favourites and copy two prompts a day for free. No card needed

（Claude Code 示意畫面）
YOU · 21st.dev Prompt
把這個 3D 光球元件無縫拼進我的首頁！
✓ 讀取 app/page.tsx
✓ 寫入 AuroraOrb3D.tsx
✓ 對齊配色＋Framer 動效
✨ 28 秒拼入完成！
localhost:3000 · LIVE
```
**Claude 的對照分析**
- 與影片一致：四個工具名稱與順序；「30 秒內」對應畫面的 28 秒。
- 畫面直接寫明（講者沒說）：Framer Motion 已改名 Motion；21st.dev 免費帳號一天可複製兩個提示詞；Motion 另有付費方案。
- 據此推定（非畫面直接寫明）：成品只在本機預覽，因為網址是 localhost:3000。
**備註**
- 「← 後面未顯示」是 Claude 加的註記。
- 元件數、風格數與星數（畫面標 161.4k）是網站或影片當時的數字，未查證。

### S2｜連結：套件的安裝說明
- 來源：npm 套件頁（uipro-cli、ui-ux-pro-max-cli、motion-ai、motion）；取得日期：2026-12-22；取得方式：Claude 查詢 npm registry
- 為何需要補充：影片 00:36 的安裝指令只露出前半段，照著打無法完成
**原文（逐字）**
```
（uipro-cli 2.2.3，2026-01-29 發布）
npm install -g uipro-cli
uipro init --ai claude      # Claude Code

（ui-ux-pro-max-cli 2.15.0，2026-08-13 發布）
npm install -g ui-ux-pro-max-cli
uipro init --ai claude      # Claude Code

（motion-ai 14.5.0）
One command installs the Motion skills and connects your agent to Motion's hosted MCP servers. There is no API key.

（motion 15.0.3）
Note: Framer Motion is now Motion. Import from `motion/react` instead of `framer-motion`.
```
**Claude 的對照分析**
- 與影片一致：指令同為 uipro init --ai。
- 補充直接寫明（影片沒有的）：Claude Code 使用者要接 claude；npx motion-ai 會另外安裝 Motion 技能並連接 Motion 的 MCP 伺服器。
- 據此推定（非補充直接寫明）：兩個 CLI 套件指令相同，ui-ux-pro-max-cli 版本較新，可能是後繼套件。
**備註**
- 兩個 CLI 套件在 npm 上都沒有填原始碼連結，無法由此確認是否為官方；安裝前請到 uupm.cc 核對。
- Claude 沒有實際執行這些安裝指令。

### S3｜貼文：影片說明欄
- 來源：Facebook 貼文說明欄；取得日期：2026-12-22；取得方式：yt-dlp 讀取公開貼文
- 為何需要補充：說明欄列出留言領取的內容
**原文（逐字）**
```
💬 底下留言「官網」，我把這 4 步的一鍵安裝指令、開源技能包連結、21st.dev 精選提示詞範例、還有新手排錯教學全部整理成一份實戰手冊了 👇，我直接发你！ （怕忘記記得先 收藏＋追蹤 @airi_aimagic，下一支繼續分享更多一人公司 AI 魔法 🪄）

外面報價 30 萬的高質感官網，我剛剛用 1 行指令就讓 AI 做出來了 🤯

不用會寫程式 不用懂 UI/UX 設計 更不用等外包一個月

只要這 4 個免費步驟，一杯咖啡的時間直接上線

#AI工具 #ClaudeCode #網站設計 #一人公司 #AI自動化 #網頁開發
```
**備註**
- 實戰手冊需留言後私訊領取，本次沒有取得內容。

## 已知轉錄錯誤

| 時間 | 聽成 | 應為 |
|---|---|---|
| 00:14 | 開啟終端機 | 打開終端機 |
| 00:34 | UIUX Pro Max／CLAUDE | UI/UX Pro Max／Claude |
| 00:48 | 開啟21st.dev | 打開 21st.dev |
| 00:48 | 高階元件庫 | 高級元件庫 |
| 01:17 | MING PAO CANADA // MING PAO TORONTO | （刪除） |
