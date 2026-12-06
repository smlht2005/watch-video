# Spec：圖文貼文／文章歸檔（post-archive）

Status: ready-for-agent（規劃已與使用者確認，2026-12-06 grill 兩輪）

## 問題

`watch_archive.py` 只有 Threads 走圖文流程（`threads_fetch.py`），其他網址一律當影片丟給 yt-dlp。X、Instagram、Facebook 上沒有影片／音訊的貼文（X Article 長文、帶圖推文、圖文輪播、相片貼文）都會失敗，只能手動建骨架（2026-12-05 的 X Article〈如何把 AI Agent 用到極致〉就是手動做的）。

## 目標

把「沒有影片的貼文」統一成一條流程：抓原文與圖片 → 建好跟影片相同的資料夾骨架 → 由 Claude 補說明、中譯、摘要、導圖、知識點 → 同樣的報告、Obsidian 匯出、確認連結。

## 決定（Q1–Q15）

1. **範圍**：X（Article、帶圖推文、引用推文）、Threads（既有，整合）、Instagram（單圖／多圖）、Facebook（相片貼文）。IG、FB 沒有樣本，列「待實測」。
2. **架構**：共用模組＋各平台抓取器。每個抓取器回傳同一種 `PostInfo`（作者、網址、本文段落、章節標題、圖片網址、互動數、引用來源）；共用骨架函式由 `threads_fetch.scaffold` 一般化而來；`watch_archive.py` 先判斷是不是圖文貼文。`x_fetch.py` 是第一個抓取器，Threads 搬進共用骨架、行為不變。
3. **X 內容**：先做 (a) Article、(b) 帶圖推文、(d) 引用推文：你貼的推文只是引用時，自動歸檔被引用的那篇，你貼的推文寫進 `supplement.md`。(c) 作者自串 thread 之後再做。
4. **X 資料來源**：第三方公開介面 fxtwitter（`api.fxtwitter.com`），不用登入、不讀 cookies、不用官方付費 API。失敗時印錯誤類別（網路／改版／刪文或私人）並請使用者手動提供。
5. **有影片的貼文**一律走影片流程，本文與圖片放 `supplement.md`。
6. **新 `media_type: article`**（有章節標題的長文）：段落標題「章節 N：…」、表頭「章節數」、知識點出處「第 N 章」。多圖貼文維持 `carousel`、「第 N 頁」。要改 `build_report.py`、`obsidian_export.py` 並補測試。
7. **分工**：抓取器自動抓原文、下載圖、依章節標題切 `slides`（只填標題）、寫導流推文到補充資料；Claude 寫 `note`、`transcript.zh.md`、圖上文字抄錄、摘要、導圖、知識點候選。不接翻譯 API、不跑 OCR。
8. **流程**：spec → 工單 → 依序 TDD 實作、各自 commit；CLAUDE.md、`.claude/skills/watch-archive/references/obsidian-4e.md`、README 一併更新。
9. **抓取失敗**：沿用現有手動圖文流程（使用者上傳圖片或貼全文，Claude 照 obsidian-4e.md 手動建骨架），不另做 CLI 參數；錯誤訊息要說清楚需要什麼。
10. **ID**：資料夾 ID＝實際內容那則（Article 的推文 ID）；使用者貼的其他網址 ID 記在 `meta.json.share_ids`；貼哪個網址都找到同一資料夾。
11. **重跑**：只更新來源欄位（網址、作者、互動數、補充資料的推文原文）；不覆蓋 `transcript.md`、`transcript.zh.md`、`slides[].note`、摘要、導圖、知識點；原文變動時印警告。
12. **純文字短推文**：照樣歸檔成一段；知識點可少於 5 則或略過（回覆說明）。
13. **封面圖**：只在第一章節沒有其他圖時放進去。
14. **轉換既有手動歸檔**：`article` 類型完成後，把 2026-12-05 的 X Article 轉成 `media_type: article`、重建、重匯 Obsidian。
15. **IG／FB**：spec 先定介面與「登入牆→請使用者上傳」退路；有樣本時先實測不登入能拿到什麼，再決定寫不寫抓取器。不讀 cookies、不繞過登入。

## 資料格式

- 逐字稿：`transcript.md` 一行＝一個段落；提示詞／程式碼區塊每行一個 `• ` 條列；時間碼＝段落順序（`MM:SS` 依序遞增，非時間），章節開始的行即 `slides[].start`。
- `meta.json`：`platform`（X／Threads／Instagram／Facebook）、`media_type`（`article`／`carousel`）、`video_id`、`share_ids`、`url`、`share_url`、`uploader`、`duration`（「N 章節（約 X 字）」或「N 頁」）、`transcript_source`、`detected_language`（依原文判斷）、`needs_zh_translation`、`original_title`。
- 圖片：`frames/slide_NN.jpg`（NN＝章節或頁序號），`frames.json` 的 `reason` 為 `article-image`／`carousel-page`。

## 不做

- X 作者自串 thread（之後再做）、OCR、翻譯 API、官方 X API、cookies／登入。

## 參考

- 手動做法範例：`watch-output/AI/Agent/如何把-AI-Agent-用到極致-七部分實戰指南-Greg-Isenberg_2026-12-05_X__2128546860163879229/`
- 既有：`scripts/threads_fetch.py`、`tests/test_build_report_carousel.py`
