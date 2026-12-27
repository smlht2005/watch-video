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
