---
name: watch-archive
description: 看影片並歸檔成圖文報告。使用者給影片網址（Facebook/YouTube/TikTok 等），要求「看影片、摘要、逐字稿、轉 Word、歸檔」時使用。網址後可加第二個參數：白名單內的領域（如 `/watch-archive <網址> 身心生活`）當領域，其他詞當主題關鍵字；沒指定領域時依詞典推測，沒把握建議先 /grill-me。產出 watch-output/<領域>/<資料夾>/ 內的 report.docx、report.md、截圖與 meta.json；逐字稿預設繁體中文，並用詞典校正。
---

# watch-archive：影片 → 圖文報告（Word / Markdown）

回覆一律使用繁體中文（zh-TW）。**絕不印出或複述任何 API key**（只可說「有/沒有」與長度）。

**這份檔案只放骨架。每個步驟開工前，先用 Read 讀下表對應的參考檔**：長 session 壓縮後 skill 本文會被截斷，參考檔不會，不要憑記憶做。步驟編號（0–8、4a–4d）在骨架與參考檔一致。

| 步驟 | 參考檔（`.claude/skills/watch-archive/references/`） |
|---|---|
| 呼叫參數、領域判斷、1 選參數 | `params.md` |
| 0 環境（含 Windows） | `setup.md` |
| 2 歸檔 | `archive.md` |
| 3 校稿 | `proofread.md` |
| 4a／4b 分段、截圖、補內容、中譯 | `content.md` |
| 4c 補充資料 | `supplement-4c.md` |
| 4d 操作 SOP | `sop-4d.md` |
| 4e 連結、4f 知識點、5b Obsidian 匯出、圖文貼文（Threads） | `obsidian-4e.md` |
| 5–8 重建、交付、確認連結、PR | `deliver.md` |
| 注意事項、流程圖維護 | `notes.md` |

## 呼叫參數：`/watch-archive <影片網址> [領域或主題]`

第二個參數對得上白名單 `glossary/categories.json` 就當領域（`--category`），對不上就當主題關鍵字；沒把握的領域不要自行決定，建議先 `/grill-me`。完整規則（回覆要講明的三件事、子領域 `AI/claude-code`、新增領域門檻）見 `.claude/skills/watch-archive/references/params.md`。

## 流程總覽

![watch-archive 流程鳥瞰圖](../../../docs/watch-archive-flow.png)

藍＝腳本自動、橘＝Claude 判斷、綠＝交付；兩條重跑回圈：截圖不足補 cue（4a→2）、語言錯／整段漏轉（3→2）。文字版見 `.claude/skills/watch-archive/references/notes.md`。

## 步驟要點

0. **環境**：確認 Groq key 有／沒有（只報長度）；**雲端 session 只能用 Groq，不加 `--local`**；從最新 `main` 開新 `claude/...` 分支，不重用已合併的分支；`pip install -r requirements.txt pymupdf`（`pymupdf` 供步驟 5 把 PDF 轉圖目視檢查、在 PDF 搜尋校稿錯字）。
1. **選參數**：**預設不加 `--lang`**（讓 Whisper 自動偵測）；有 Groq key 預設 Groq；`--category`、`--glossary`、`--title`、`--terms`；講座／講經加 `--clean-fillers`；教學影片的 SOP 用 `--sop`／`--no-sop`；長螢幕錄影加 `--timestamps "MM:SS,…" --resolution 1024`。
2. **歸檔**：`python3 scripts/watch_archive.py "<URL>" [旗標]`；重跑會清空 `frames/` 與覆蓋 `transcript.md`。
3. **校稿**：先驗收（語言錯、重複幻覺、整段漏轉、提示詞外洩、片頭尾幻覺；Groq／OpenAI 轉錄由 `whisper.py` 自動補漏並做字數密度掃描，看 `[watch] refilled` 訊息與 `meta.json` 缺漏清單；**`--local` 沒有自動補漏，要自己檢查約 30 秒的整段漏轉**，可用 `whisper._transcribe_file` 每 30 秒重送音訊比對），要重跑先保存舊稿；再兩輪校稿，**第二輪必做：先看 `watch_archive.py` 結尾自動印出的 `proofread_check.py` 提示（也可手動跑 `python3 scripts/proofread_check.py <資料夾>`），再用 Read 從頭到尾逐行重讀，留下疑問項目且影片有燒入字幕時，先跑 `python3 scripts/subtitle_check.py <資料夾>` 用字幕核對（見 `.claude/skills/watch-archive/references/proofread.md` 3b），修完跑 `proofread_check.py <資料夾> --mark-done --fixes N` 寫入 `meta.json.second_pass`；2026-11-21 起歸檔的影片沒標記，`review_links.py` 不給確認連結**；講座／講經另做口吃與標點整理（`scripts/stutter_check.py`）與投影片文字交叉比對（`scripts/slide_text_check.py`）。**佛經講解／講經座且畫面有燒入字幕**才加做字幕 OCR 比對（費時，其他影片不用；`scripts/subtitle_ocr.py`，超過 30 分鐘自動分段、可續跑，建議 `--background`；見 `.claude/skills/watch-archive/references/proofread.md`）；佛學字幕經編修、涵蓋 ≥95%、簡體雜訊 <1%、Whisper 可對齊 ≥90% 時，整份改以字幕為底稿（`docs/subtitle-ocr-vs-whisper.md`「字幕為底稿」）。**佛學／講經**的推測詞（`known_asr_errors` 的 `status: "suspected"`）另跑 `scripts/clip_check.py <資料夾> --wait-confirm` 剪音檔給使用者聽音確認（見 `.claude/skills/watch-archive/references/proofread.md`）。
4. **補內容**：
   - 4a／4b：寫 `slides`（每段 2–4 分鐘、不超過約 5 分鐘，每段一張對到重點的截圖；**影片明說步驟時改為一步驟一段一張圖一段說明**；**動作類影片（養生健身、游泳，`video_type: exercise` 自動帶入）不論有無序數一動作一段、`cues` 六欄、開場／結語 `kind` 不編號**，見 `.claude/skills/watch-archive/references/content.md` 4a）、`summary.md`、`meta.json`；截圖用 `pick_frames.py sheet` 逐秒挑、**自己看圖確認**再 `apply`；外語影片寫 `transcript.zh.md`；手寫 `mindmap.md`（思維導圖，放在圖文對照之前）；有公式／步驟／原則／多情境時另做總結圖表（先依情境選圖型：因果用因果圖、多角色互動用泳道圖、比較後做選擇用情境對照表＋決策樹；`<影片標題>_總結圖.html` → `node scripts/render_chart.js <資料夾>` → `<標題>_總結圖.png`，報告摘要後自動顯示，見 `.claude/skills/watch-archive/references/content.md`）。
   - 4c：畫面有、講者沒唸的原文，逐字抄進 `supplement.md`；影片數字與主張一律標「講者主張，未查證」。
   - 4d：電腦工具教學影片另寫 `sop.md`。
   - 4e／4f：**每次歸檔後，4f 一律先寫 `knowledge.md` 的「候選」**（先過 4f 的五道關卡，寧缺勿濫、通常 3–6 則，淘汰的寫進「未列入」附理由；內容太少可略過並在回覆說明理由；用腳本比對引文與出處時間），回覆列出候選請使用者確認，確認後才移到「已確認」再匯出；`links.md`（概念連結）仍選填。兩個檔都分「已確認／候選」兩區，Claude 只寫候選；連結要寫關係，不靠相似度自動產生。見 `.claude/skills/watch-archive/references/obsidian-4e.md`。
5. **重建與檢查**：`python3 scripts/build_report.py watch-output/<領域>/<資料夾>`；預設只產 md，要 Word 檔加 `--docx`（已有 docx 的資料夾重建會沿用），此時再轉 PDF 目視檢查（中文、截圖、頁數）。
   - 5b：`python3 scripts/obsidian_export.py watch-output/<領域>/<資料夾>` 匯成 `obsidian-vault/` 的筆記（影片筆記＋已確認知識點的原子筆記＋索引；`--vault <路徑>` 只寫進該 vault 的 `watch-archive/`）。Threads 圖文貼文網址會自動抓本文與全部頁面圖；其他圖文貼文的手動歸檔方式也在該參考檔。
6. **交付**：貼報告 md 連結；有 `--docx` 時 SendUserFile 傳 `*_report.docx`；回覆說明逐字稿來源（`meta.json.transcript_source`）與外語中譯。
7. **提交並給確認連結**（含 `knowledge.md` 連結與編號的知識點候選清單，請使用者用編號確認）：commit、push 到 `claude/...` 分支，跑 `python3 scripts/review_links.py watch-output/<領域>/<資料夾> --reply`，把固定格式骨架整份貼進回覆（報告連結第一個，不得 sed／head 截取、不得手寫連結）（有 `waitConfirm/` 時會多印本機 `index.md` 路徑），並列出需使用者確認的判斷。**使用者確認前不開 PR、不 merge。**
9. **改領域（搬單支影片、領域改名、合併）**：不要手動搬資料夾或用 `organize.py`（它會改到別支 `meta.json` 的換行）。用 `python3 scripts/move_category.py --video <資料夾> --to <領域>` 或 `--from <舊領域> --to <新領域>`：**先 dry-run 列清單給使用者看**，使用者說「搬」之後才加 `--apply`；完成後回覆三件事（搬了哪些影片、Obsidian 知識點筆記改名幾篇、有沒有新壞連結），commit 但**不自動開 PR**。細節見 `.claude/skills/watch-archive/references/params.md`「改領域」。
8. **確認後才開 PR 並 merge**：預設一般 merge commit（`gh api` REST，見 `CLAUDE.md`「Git」）；使用者只說「確認」時只確認知識點並匯出、push，不開 PR，說「merge」才開 PR 並合併。

**標題是外語或佔位標題**：歸檔加 `--title "中文標題"`；已歸檔的改用 `python3 scripts/rename_title.py`（dry-run → 使用者說「改」才 `--apply`），見 `.claude/skills/watch-archive/references/params.md`「改標題」。**同一支影片有兩份**：先比對並問使用者，再把較完整的內容併進有來源網址的那份、刪另一份，見 `.claude/skills/watch-archive/references/params.md`「重複影片」。**既有影片依新規則重做分段**：不要重跑歸檔，見 `.claude/skills/watch-archive/references/content.md` 4a「動作類影片」第 7 點。

失敗時回報錯誤類別與原因（網路／下載／轉錄／權限），不要印出 key。
