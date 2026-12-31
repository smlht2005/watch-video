# watch-video

把影片網址轉成圖文報告並歸檔到 `watch-output/`。完整流程見 `.claude/skills/watch-archive/SKILL.md`（只有骨架；各步驟細節在 `.claude/skills/watch-archive/references/`，開工前先讀對應檔），說明見 `README.md`。回覆一律使用繁體中文（zh-TW）。

## 硬規則

- 絕不印出或複述任何 API key（只可說「有／沒有」與長度）；key 不寫進任何檔案或指令。
- 歸檔時**不要加 `--lang`**，讓 Whisper 自動偵測語言；強制語言會把外語硬轉成該語言。使用者明確指定，或已確認整支同一語言而自動偵測不準時（例如本地 WhisperX 把中文講座判成日文）才加，如 `--lang zh`。
- 轉錄後看 `meta.json.detected_language`（`language_source` 說明來源）：任何已知的非中文語言（`en`／`ja`／`ko`／`es`…）一律寫繁體中文中譯 `transcript.zh.md`；`other`（混雜）與 `unknown`（太短或缺失）先讀逐字稿確認，非中文才翻譯。
- 先看截圖核對逐字稿；穩定的校正進 `glossary/domains/`，只對單支影片成立或不確定的記在 `known_asr_errors`，標明「推測」。
- 標為存疑的逐字稿行，先對照投影片再決定保留：`supplement.md` 寫好後跑 `python3 scripts/slide_text_check.py watch-output/<領域>/<資料夾>`，列出投影片子句與逐字稿近似但不同的行（引文、經句、人名以投影片為準；只是提示，要人工判斷）；見 `.claude/skills/watch-archive/references/proofread.md`。
- 講座／講經的口吃與標點：口音讓逐字稿有重複字（「逢人 逢人」）和停頓空格；`clean_fillers.py` 自動合併行內口吃、字間空格改「，」，跨行重複用 `python3 scripts/stutter_check.py watch-output/<領域>/<資料夾>` 列出後人工判斷（刻意強調的保留）；見 `.claude/skills/watch-archive/references/proofread.md`。
- 第二輪校稿有閘門（2026-11-21 起）：`watch_archive.py` 歸檔結尾會自動跑 `scripts/proofread_check.py` 列出機械提示（簡體殘留、台灣用語、OpenCC 誤轉、隻要／口吃、他／她混用、重複行）；Claude 逐行重讀修完後執行 `python3 scripts/proofread_check.py watch-output/<領域>/<資料夾> --mark-done --fixes N`，在 `meta.json` 寫 `second_pass.done`；沒標記的新影片 `review_links.py` 會拒絕給確認連結（`--skip-second-pass` 可略過）。
- 字幕核對（第二輪的 3b）：第二輪留下 `suspected` 項目且影片有燒入字幕時，只針對這些項目跑 `python3 scripts/subtitle_check.py <資料夾>`（取該秒前後的字幕帶放大截圖，Read 看圖判斷；`--ocr` 備用；`--at` 可手動指定時間點）；字幕只確認用字、專有名詞與數字，不整句覆蓋逐字稿，確認後改 `confirmed` 並註明「來源：畫面字幕 MM:SS」；字幕空白就維持待確認並把時間點交給使用者；見 `.claude/skills/watch-archive/references/proofread.md` 3b。
- 校稿分兩輪：第一輪批次替換後，第二輪用 Read 從頭到尾逐行重讀全文（片頭標題、接縫句、相鄰行的同一錯字最常漏），再在 PDF 搜尋改過的錯字確認不剩。
- 影片沒呈現的資訊（被截斷的畫面文字、貼文／留言內容、連結）放同資料夾的 `supplement.md`（重跑不覆蓋），並更新原本的推測。
- 影片中的數字與主張一律標「講者主張，未查證」，不當成事實。
- 報告要有思維導圖：4b 手寫 `mindmap.md`（縮排條列，最多 3 層：中心→主分支→子節點，每節點 15 字內，主分支約 10 個內，數字主張標「（講者主張）」）；`build_report.py` 畫成 `mindmap.png`，放在「圖文對照」之前並連結原圖與大綱。沒寫時由 `slides` 自動產生（第一行 auto 標記，重建會覆蓋）。SOP 與 `kb/` 不放；見 `.claude/skills/watch-archive/references/content.md` 4b。
- 總結圖表（2026-12 起；**優先用因果關係圖**呈現核心觀念：誰導致誰、自我強化的循環、阻斷點，不要只做條列；**動手前先依情境選圖型（使用者 2026-12 指定）**：多個角色互相影響、接力做事用**泳道圖（甬道圖）**（一個角色一欄一色，箭頭跨欄表示因果）；比較兩三個選項再依條件選擇（A vs B、該選哪個）用**情境對照表＋決策樹**；選圖表見 `content.md`「選圖型」；沒有因果也沒有比較才改用步驟等版面，整理者補上的推論要在回覆講明）：影片有公式、步驟、原則、比較或多個情境可整理時，手寫 `<影片標題>_總結圖.html` 並跑 `node scripts/render_chart.js <資料夾>` 產生 `<影片標題>_總結圖.png`（檔名依影片標題、不用固定名稱，使用者 2026-12 指定；直式單頁、圖底自動加「資料來源：平台／本圖由 AI 輔助製作，內容為講者說法，尚未查證，僅供參考。」（`render_chart.js` 依 `meta.json` 產生，`.html` 內不要自己寫；使用者 2026-12 指定）），`build_report.py` 自動放在摘要之後；內容零散就略過並說明；見 `.claude/skills/watch-archive/references/content.md`。
- 報告分段：每段 2–4 分鐘、不超過約 5 分鐘，每段都要有一張屬於該段內容的截圖。**例外：影片明說步驟（第一輪…第六輪、1、2、3…點、「三招」）時，一個步驟＝一段＝一張圖＋一段完整說明（`note` 2–4 句），不受 2–4 分鐘限制；步驟前的開場／原理、步驟後的結語各自成段（結語約 10 秒內可併進最後一步）；見 `.claude/skills/watch-archive/references/content.md` 4a。**
- 動作類影片（養生健身、游泳與其子領域；`video_type: "exercise"` 自動帶入，`general` 可退出）：不管講者有沒有說序數，一個動作＝一段＝一張到位姿勢截圖；開場／結語寫 `kind: intro/outro` 不編號，其他段「動作 N」；每段 `cues` 固定六欄（起始姿勢／動作要領／呼吸／次數・秒數・組數／注意事項・常見錯誤／目標部位），沒講寫「影片未說明」；無口說影片依畫面切段、字幕抄進 `supplement.md`；知識點候選 2–4 則；不產 SOP；見 `.claude/skills/watch-archive/references/content.md` 4a「動作類影片」。
- 長的螢幕錄影／notebook／投影片影片（自動抽圖會跳過緩慢捲動的畫面）：先歸檔一次、讀逐字稿找出各主題開始時間，在每個時間點後約 20–40 秒放 cue（避開標題卡與轉場），以 `--timestamps "MM:SS,…,H:MM:SS" --resolution 1024` 重跑；兩值記在 `meta.json`，`slides` 的圖檔會依時間自動對應。重跑後先拼縮圖檢查每張 cue 截圖都有內容。
- 轉錄完先驗收再校稿：語言對不對、有沒有重複幻覺、有沒有約 30 秒的整段漏轉（`whisper.py` 已自動補漏，看 `[watch] refilled` 訊息）、有沒有提示詞外洩。要重跑時，先保存舊稿以便互補。
- 報告截圖只放乾淨的畫面：講者與投影片交疊的轉場不要用，改挑投影片全螢幕的畫面（做法見 `.claude/skills/watch-archive/references/content.md` 4a）。
- 每段截圖要對到該段重點：用 `scripts/pick_frames.py sheet` 逐秒產生縮圖表與建議，**自己看圖確認對到 `note`** 再 `apply`；畫面上講者沒唸的提示詞／程式碼／對照表，用 `pick_frames.py text` 取原始解析度截圖與同時段逐字稿比對後，逐字抄進 `supplement.md`（`.claude/skills/watch-archive/references/content.md` 4a、`.claude/skills/watch-archive/references/supplement-4c.md`）。
- 影片在帶讀某份講稿時，用原講稿做二次校對；原稿沒有的內容是影片主講者的延伸，不能用原稿去改。
- 講座／講經（口語演講）：歸檔時加 `--clean-fillers`（`--glossary pure-land` 自動開啟，`meta.json.video_type: "lecture"` 重跑也會開），自動去除逐字稿的「呢」「啊」等語助詞；`--keep-fillers` 保留，`transcript.raw.md` 保留原話；見 `.claude/skills/watch-archive/references/proofread.md`。
- 電腦工具教學影片（螢幕操作示範）：消化報告後另寫 `sop.md`（依任務分章、編號步驟、按鈕名稱照畫面原文、截圖寫 `![說明](frame@MM:SS)`、沒示範的標「影片未示範」／「推測」），重建後有 `*_操作SOP.md`（加 `--docx` 另有 `.docx`）與可放進 Obsidian／Notion 的 `kb/`；見 `.claude/skills/watch-archive/references/sop-4d.md`。
- 知識點候選（預設必做，2026-11 起）：每次歸檔完，Claude 一律先寫 `knowledge.md` 的 `## 候選`（**寧缺勿濫，通常 3–6 則，不湊數**；先過「列入候選的五道關卡」：脫離影片能成立／會改變判斷或做法、不是常識口號／推論站得住（寫得出「因為 A，所以 B；在 C 情況下不成立」）／與公開資料不衝突／不與同片或既有筆記重複，標示欄分清講者主張・已查證・整理者補充，時效數字附日期，淘汰的寫進 `## 未列入` 並附理由，見 `obsidian-4e.md` 4f，使用者 2026-12 指定；引文須是逐字稿原文、單行內找得到），回覆貼 `review_links.py` 印出的 `knowledge.md` 連結與編號候選清單，請使用者用編號確認（「確認 1,3,5／刪 2／改 4」）；確認前不移到已確認、不匯出知識點筆記。**例外（使用者 2026-12-29 指定）：改由 `.claude/skills/qa-review/SKILL.md` 的獨立品管員驗收**，通過的知識點直接移到已確認並匯出（標示欄註明「品管員確認（日期）」），只有該 skill「一定要本人決定」的項目才問使用者；開 PR／merge 仍要使用者明說。只有內容過少才可略過並說明。
- Obsidian 知識庫：每次重建報告後都跑 `python3 scripts/obsidian_export.py watch-output/<領域>/<資料夾>` 匯進 `obsidian-vault/`（`--vault <路徑>` 只寫進該 vault 的 `watch-archive/`），`obsidian-vault/` 變更一併 commit；知識點筆記檔名＝「子領域（沒有就用領域）_知識點標題」（如 `harness-engineering_…`、`投資理財_…`），原標題存在 `aliases`。影片筆記本文是思維導圖（文字）＋圖文對照（截圖＋說明＋逐字稿），不放摘要與思維導圖 PNG。可另寫 `links.md`（概念連結）與 `knowledge.md`（知識點）。兩個檔都分 `## 已確認`／`## 候選`：Claude 只寫候選，使用者確認或 `qa-review` 品管員通過後才移到已確認，匯出只取已確認；連結每條要有關係類型與說明，**不用相似度自動產生**；知識點引文要是原文，影片主張一律標「講者／作者主張，未查證」；重匯只覆蓋帶 `generated_by: watch-archive` 的檔案。Threads 圖文貼文網址會自動歸檔成 `meta.json.media_type: "carousel"`（本文＋全部頁面圖），頁面文字仍由 Claude 看圖抄錄；見 `.claude/skills/watch-archive/references/obsidian-4e.md`。
- 圖文貼文／文章（沒有影片、沒有音檔，2026-12 起）：X（Article、帶圖推文、純文字推文、引用推文）與 Threads 網址直接給 `watch_archive.py`，自動走共用骨架（`scripts/x_fetch.py`／`threads_fetch.py` → `post_fetch.scaffold`）；有影片才走 yt-dlp。X 用 fxtwitter 公開介面（不登入、不讀 cookies），抓取失敗會印錯誤種類（network／gone／changed），請使用者貼原文或上傳圖。文章是 `media_type: "article"`（段落標題「章節 N」、表頭「章節數」、時間碼＝段落順序、知識點出處寫「第 N 章」），帶圖推文與 Threads 是 `carousel`（「第 N 頁」）；外語照常寫 `transcript.zh.md`（逐行對照原文時間碼）。資料夾 ID＝內容所在的貼文，你貼的導流／引用推文 ID 存 `meta.json.share_ids`、本文放 `supplement.md`。骨架只產章節標題；note、中譯、摘要、導圖、知識點仍由 Claude 寫。重跑只更新來源欄位，原文變動會印 WARNING。Instagram／Facebook 圖文尚待實測（`.scratch/post-archive/`）。
- 字幕 OCR 很費時（74 分鐘的影片約一小時），**只用在佛經講解／講經座，且畫面有逐句燒入字幕**的影片，其他影片不用（先 `probe` 確認有字幕才 `run`）。用 OCR 抽字幕與逐字稿逐行比對校稿，專有名詞（人名、書名、術語）以字幕為準，不靠上下文推測；字幕是書面語、不是原話，只取差異處用字，不整句覆蓋（**例外**：佛學字幕經編修，涵蓋 ≥ 95%、簡體雜訊 < 1%、Whisper 可對齊 ≥ 90% 時整份以字幕為底稿，Whisper 借時間戳並留 `transcript.whisper.md`；條件與做法見 `docs/subtitle-ocr-vs-whisper.md`「字幕為底稿」）；預設 `--model v5`（PP-OCRv5 mobile，讀得出繁體且快；`v5-server` 較慢；舊 v4 會把繁體字認成相似字），OCR 仍有同音雜訊，每處人工判斷。先 `scripts/subtitle_ocr.py probe` 確認有字幕，再 `run`／`compare`；影片超過 30 分鐘時 `run` 自動每 10 分鐘分段、可續跑，建議加 `--background --workers 1 --every 3`，用 `status` 看進度；用法與比較見 `docs/subtitle-ocr-vs-whisper.md`。
- 佛學／講經的推測詞：`known_asr_errors` 標「推測」的項目要寫 `status: "suspected"`，校稿後跑 `python3 scripts/clip_check.py watch-output/<領域>/<資料夾> --wait-confirm` 剪出待確認音檔（`waitConfirm/`，不入庫），請使用者點 `index.md` 聽音確認；定案後改 `status: "confirmed"`；見 `.claude/skills/watch-archive/references/proofread.md`、用語見 `GLOSSARY.md`。
- 報告預設只產 Markdown（`*_report.md`、SOP 的 md、`kb/`）；要 Word 檔才在 `watch_archive.py`／`build_report.py` 加 `--docx`；資料夾已有 docx 時，不加旗標重建也會一併更新（不會被刪），要移除才加 `--no-docx`。交付前看報告 md 與 `mindmap.png`；有 `--docx` 時再轉 PDF 目視檢查（中文、截圖、頁數）。
- 歸檔完成並 push 到分支後，跑 `python3 scripts/review_links.py watch-output/<領域>/<資料夾> --reply`，把輸出的**固定格式回覆骨架整份貼進回覆**（六段：這次做了什麼／連結／知識點候選／存疑校正／需要你確認的判斷／目前狀態；連結第一個一定是「報告（report.md）」，第三個是「校正記錄（meta.json 的 known_asr_errors）」，存疑校正段由腳本列出 status 為 suspected 的項目），只填兩處 `<<Claude 填…>>`；**不得用 sed／head／cut 截取輸出、不得手寫連結**（曾因此漏報告連結）。使用者確認前不開 PR、不 merge；確認並合併後的回覆固定三行（PR 與 merge commit／知識點筆記數與分支狀態／`--ref main` 的報告連結），見 `.claude/skills/watch-archive/references/deliver.md` 步驟 7。
- `transcript.raw.md` 只在轉換（簡轉繁、詞典替換、去語助詞）改了標點以外的字時才產生；中文口說多半只有 `transcript.md`，它是唯一給腳本用的逐字稿。
- 他人影片檔不入庫，只存報告與截圖（`media/` 已 gitignore）。

- 標題一律中文（2026-12 起）：影片標題是外語（英／日／越／俄…）或沒有意義的佔位標題（`Video by …`、`videoplayback (2).mp4`）時，歸檔就加 `--title "中文標題"`（專有名詞可保留英文；用繁體；依內容自擬的標「（自擬）」記在回覆），原標題自動存進 `meta.json.original_title`（報告表頭多一行「原標題」、Obsidian aliases 保留）；回覆「需要你確認的判斷」要列出譯名。**已歸檔影片改標題一律用 `python3 scripts/rename_title.py`**（先 dry-run 列「舊標題 → 新標題」給使用者看、說「改」才 `--apply`；不要用 `--title` 重跑 `watch_archive.py`，會清掉截圖與覆蓋逐字稿）；見 `.claude/skills/watch-archive/references/params.md`「改標題」。
- 同一支影片有兩份（不同來源歸檔兩次）：先比對差異並問使用者，不要直接刪；預設留有來源網址的那份當主體，把另一份獨有的截圖、分段、導圖併進來；逐字稿以 Whisper 為主（字幕版另存 `transcript.captions.md`）；併完重新核對 `knowledge.md` 引文，再刪另一份（含 Obsidian 筆記、附件、manifest 條目）；步驟見 `.claude/skills/watch-archive/references/params.md`「重複影片」。
- 既有影片要依新規則重做分段時，不要重跑 `watch_archive.py`（會清掉截圖、覆蓋逐字稿）：下載影片到暫存區、用 `pick_frames.py --video` 挑圖、改 `meta.json` 的 `slides`／`section_label`、重建；見 `.claude/skills/watch-archive/references/content.md` 4a「動作類影片」第 7 點。
- 改領域（搬單支影片、領域改名、合併）一律用 `python3 scripts/move_category.py`（先 dry-run 給使用者看、說「搬」才 `--apply`；不自動開 PR；不要用 `organize.py` 或手動搬）；見 `.claude/skills/watch-archive/references/params.md`「改領域」。
- 歸檔結果在 `watch-output/<領域>/<資料夾>/`；新影片歸檔時用 `--category` 指定領域，只能用白名單 `glossary/categories.json` 的值（AI／AI/claude-code／AI/claude／AI/提示詞／AI/TTS／AI/harness-engineering／AI/Agent／AI/GrokBot／AI/Gemini／AI/Muse／AI/外掛／AI/github／AI/英語口說／佛學／佛學/臨終關懷助念／佛學/布施行善／佛學/改習氣／感應公案／感應公案/佛水感應／商業理財／投資理財／投資理財/期貨／投資理財/0050／投資理財/ETF比較／投資理財/高股息／投資理財/主動ETF／投資理財/選股／投資理財/ABF／投資理財/五日均線／投資理財/均線／投資理財/量價／投資理財/解套／投資理財/空倉／投資理財/買賣點／投資理財/風險收益／投資理財/週線／投資理財/RSI／身心生活／身心生活/買二手車／溝通技巧／溝通技巧/高情商接話／養生健身／養生健身/伸展肌力／養生健身/重訓／養生健身/瑜伽／養生健身/運動／養生健身/呼吸／養生健身/登山／養生健身/引體向上／養生健身/俯臥撐／保健養生／保健養生/中醫養生／保健養生/飲食營養／游泳／游泳/自由式／攝影拍照／攝影拍照/流水／資訊安全／資訊安全/Agent／Windows工具／電子／雲端／未分類；收錄範圍、子領域與新增領域門檻見 `.claude/skills/watch-archive/references/params.md`）；沒指定會依詞典檔的 `category` 推測或落入「未分類」（印 WARNING），交付前確認。新增領域要先改白名單；領域名稱有中文時一律用繁體，不用簡體（輸入簡體會自動轉繁）。
- 回報前先確認使用者在不在（使用者 2026-12-30 指定）：背景工作或複查有結果時，先只問一句「濤哥，在嗎？結果出來了」，等回應才講內容；語音回報也一樣。使用者正在對話中直接提問時照常回答。

## 已知限制（細節見 README「限制與風險」）

- YouTube 在雲端環境常被擋（429／要求登入）；Google Drive 影片須公開分享才抓得到，歸檔後提醒使用者改回私人。
- 語言優先採用 Whisper 回報的語言；平台字幕與強制 `--lang` 時才用字元比例啟發式（`en` 含其他拉丁字母語言）；`other`／`unknown` 要自己讀逐字稿確認；`ja`／`ko`／`other` 不做簡轉繁，確定是中文時手動轉；漢字為主的日文與太短的 `unknown` 仍可能被誤轉。
- `watch_archive.py` 預設以本機引擎執行（`WATCH_ENGINE` 未設時為 `local`），因為歸檔需要截圖與逐字稿，Gemini 引擎只回傳文字答案、會產生空報告。要改用 Gemini 才設 `WATCH_ENGINE=gemini`；Gemini 失敗（503／模型停用）不自動降級，先問使用者。
- 轉錄方式：有 Groq key（環境變數或 `~/.config/watch/.env`）預設用 Groq；`--local` 改用本地 WhisperX，並記在 `meta.json.whisper_choice`，重跑會沿用。雲端只能用 Groq：容器沒有 WhisperX，不要加 `--local`。WhisperX 收不到詞典提示詞，專有名詞要在校稿時多留意。
- 本地 WhisperX（`small`）自動偵測語言不可靠：曾把中文講座判成日文並翻成日文，還有大量重複幻覺。中文影片優先用 Groq，或加 `--lang zh`。
- Windows 本機：要設 `PYTHONUTF8=1`（否則 `watch_archive.py` 解碼中文輸出失敗）；YouTube 擋下載時只能用 Firefox cookies（Chrome／Edge 的 App-Bound 加密 yt-dlp 解不開）；使用者開著 Word 時 `build_report.py` 會 `PermissionError`，請使用者關掉。
- 重跑 `watch_archive.py` 會清空 `frames/`，手動加的 `slide_NN.jpg` 會消失，要重做；也會覆蓋手動補回的逐字稿，補漏後先備份。
- Groq 補漏遇 HTTP 429 限流會整段漏轉（曾漏約 17 分鐘）：歸檔後做字數密度掃描；漏了就把缺漏段切成每 30 秒，用 `whisper._transcribe_file('groq', key, path)` 單獨重送補回，再套簡轉繁、詞典、去語助詞。
- 詞典 `claude-code` 假設講者在談 Claude，講雲端的影片不要載入；佛學講座用 `pure-land`，楞嚴經講經用 `lengyan`（耳根圓通、十四無畏、四不思議）。
- Word 預覽缺字型會出現方框（僅預覽問題）；尚未在真正的 Word 逐份驗證。

## Agent skills

（`to-spec`／`to-tickets`／`implement` 等 mattpocock 技能的設定，由 `/setup-matt-pocock-skills` 產生；已設定好，新 session 不必重跑。）

### 第三方技能：ppt-master

`.claude/skills/ppt-master/`：自 https://github.com/hugohe3/ppt-master（MIT，v6.8.0，commit `82468e8`）原樣複製的 `skills/ppt-master`，產生可編輯 PPTX 簡報；新 session 用 `/ppt-master` 或說「做簡報」即可觸發。使用前在 session 內先 `pip install -r .claude/skills/ppt-master/requirements.txt`。不要修改此資料夾（技能內建 `attribution_guard.py` 完整性檢查）；升級時重新複製。注意使用者偏好簡報產生為 Google Slides，此技能產出 .pptx，使用前先確認。

### 第三方技能：archify

`.claude/skills/archify/`：自 https://github.com/tt-a1i/archify（Apache-2.0，v3.4.0，commit `8db6e47`）原樣複製的 `archify/` 技能資料夾（2026-12 依使用者要求安裝；官方安裝法是 `npx skills add … --copy`，這裡改用複製同一資料夾；未裝配套的 `archify-pr`），用來把需求、Mermaid 或程式碼畫成離線互動式 HTML 架構圖／流程圖等。新 session 用 `/archify` 或說「畫架構圖」即可；需要 Node 18 以上，驗證指令 `node .claude/skills/archify/bin/archify.mjs doctor`。不要修改此資料夾；升級時重新複製。產出放工作目錄的 `.archify/`，不要 commit 他人專案的圖。

### Issue tracker

工作項目以本機 markdown 存在 `.scratch/<feature>/`（spec.md、issues/NN-*.md），隨 repo commit。See `docs/agents/issue-tracker.md`.

### Domain docs

single-context：根目錄 `GLOSSARY.md` + `docs/adr/`（需要時才建立）。See `docs/agents/domain.md`.

## Git

- 在指定的 `claude/...` 分支開發，完成後 commit 並 push；不主動開 PR，合併後的分支不重用。
- **GitHub 操作一律用 `gh api` REST**（2026-12 起 GitHub MCP 已退役、GraphQL 被拒，`gh pr`／`gh issue` 等 porcelain 會失敗）：建 PR `gh api repos/<owner>/<repo>/pulls -f title=… -f head=<分支> -f base=main -F body=@<檔案> --jq '.number,.html_url'`；合併 `gh api -X PUT repos/<owner>/<repo>/pulls/<n>/merge -f merge_method=merge`。`gh` 找不到（`command not found`）就是 session 沒有 GitHub API，告訴使用者，不要另找路徑。建 PR 逾時時先查有沒有建成（`gh api repos/<owner>/<repo>/pulls -f head=<owner>:<分支> -f state=open`）再重試，避免重複。
- **合併方式預設一般 merge commit**（`merge_method=merge`），不 squash、不 rebase；使用者另有指示才改。使用者只說「確認」時只確認知識點並匯出、push，**不**開 PR；說「merge」（或「PR & merge」）才開 PR 並合併，PR 本文照 `.github` 範本（沒有就用「變更／備註」兩段）。
- **合併後的分支**：環境指定的分支名（如 `ccr-…`）可在合併後從最新 main 重開同名分支：`git fetch origin main && git checkout -B <分支> origin/main`，再正常 `git push -u origin <分支>`（遠端舊分支是新分支的祖先，可直接推；**不要 force push**，會被權限規則擋下）。
- **TikTok 連結 yt-dlp 回 `status code 10231`**（影片被刪、私人或地區限制）時不繞過、不重試超過一次；請使用者上傳 mp4，直接 `python3 scripts/watch_archive.py "<mp4 路徑>" --category …`，歸檔後把 `meta.json` 的 `url`／`platform`／`video_id` 改回原連結與原影片 ID（資料夾同步改名，見 `build_report.make_folder_name`），並註明來源是使用者上傳檔。
- 同一個 repo 可能有多個 session 同時切分支：commit、合併、切分支前先 `git branch --show-current`；Word 開著產生的 `~$*.docx` 鎖檔不要 commit。
- 長時間背景工作（轉錄、OCR、下載）每約 10 分鐘主動回報一次進度。
- Commit 訊息結尾加 Co-Authored-By 與 Claude-Session 兩行。

## 常用指令

```bash
python3 scripts/watch_archive.py "<URL>" [--glossary <領域>] [--category <領域>] [--title "..."] [--timestamps "MM:SS,..."] [--resolution 1024] [--local] [--sop|--no-sop] [--clean-fillers|--keep-fillers]   # 歸檔
python3 scripts/build_report.py watch-output/<領域>/<資料夾>                           # 重建報告
```
