## 貼文說明（原文）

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

## 整理者查核（2026-12-27）

以 GitHub API 查 `google-gemini/demolab`：儲存庫存在，建立於 2026-10-20，授權 Apache-2.0，查詢當下 11,097 顆星（影片說截至 12-25 為 9,280）。只查了這幾項，技能內容、勝率與安裝方式未查證。
