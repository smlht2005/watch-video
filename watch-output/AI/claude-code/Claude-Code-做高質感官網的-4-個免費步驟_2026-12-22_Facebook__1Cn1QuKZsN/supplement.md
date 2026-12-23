# 補充資料

## S1｜畫面遺漏：四個步驟的指令與網站文字
- 來源：影片畫面 00:17、00:21、00:25、00:36、00:39、00:53、01:00；取得日期：2026-12-22；取得方式：Claude 從原始解析度截圖抄錄
- 為何需要補充：講者只說「貼上這一行指令」，沒有唸出指令、網址與使用限制
### 原文（逐字）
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
### Claude 的對照分析
- 與影片一致：四個工具名稱與順序；「30 秒內」對應畫面的 28 秒。
- 畫面直接寫明（講者沒說）：Framer Motion 已改名 Motion；21st.dev 免費帳號一天可複製兩個提示詞；Motion 另有付費方案。
- 據此推定（非畫面直接寫明）：成品只在本機預覽，因為網址是 localhost:3000。
### 備註
- 「← 後面未顯示」是 Claude 加的註記。
- 元件數、風格數與星數（畫面標 161.4k）是網站或影片當時的數字，未查證。

## S2｜連結：套件的安裝說明
- 來源：npm 套件頁（uipro-cli、ui-ux-pro-max-cli、motion-ai、motion）；取得日期：2026-12-22；取得方式：Claude 查詢 npm registry
- 為何需要補充：影片 00:36 的安裝指令只露出前半段，照著打無法完成
### 原文（逐字）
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
### Claude 的對照分析
- 與影片一致：指令同為 uipro init --ai。
- 補充直接寫明（影片沒有的）：Claude Code 使用者要接 claude；npx motion-ai 會另外安裝 Motion 技能並連接 Motion 的 MCP 伺服器。
- 據此推定（非補充直接寫明）：兩個 CLI 套件指令相同，ui-ux-pro-max-cli 版本較新，可能是後繼套件。
### 備註
- 兩個 CLI 套件在 npm 上都沒有填原始碼連結，無法由此確認是否為官方；安裝前請到 uupm.cc 核對。
- Claude 沒有實際執行這些安裝指令。

## S3｜貼文：影片說明欄
- 來源：Facebook 貼文說明欄；取得日期：2026-12-22；取得方式：yt-dlp 讀取公開貼文
- 為何需要補充：說明欄列出留言領取的內容
### 原文（逐字）
```
💬 底下留言「官網」，我把這 4 步的一鍵安裝指令、開源技能包連結、21st.dev 精選提示詞範例、還有新手排錯教學全部整理成一份實戰手冊了 👇，我直接发你！ （怕忘記記得先 收藏＋追蹤 @airi_aimagic，下一支繼續分享更多一人公司 AI 魔法 🪄）

外面報價 30 萬的高質感官網，我剛剛用 1 行指令就讓 AI 做出來了 🤯

不用會寫程式 不用懂 UI/UX 設計 更不用等外包一個月

只要這 4 個免費步驟，一杯咖啡的時間直接上線

#AI工具 #ClaudeCode #網站設計 #一人公司 #AI自動化 #網頁開發
```
### 備註
- 實戰手冊需留言後私訊領取，本次沒有取得內容。
