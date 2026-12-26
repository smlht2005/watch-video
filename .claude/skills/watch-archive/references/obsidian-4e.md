# 步驟 4e／4f／5b：Obsidian 知識庫（連結、知識點 → 匯出）

> 歸檔結果除了 Word／Markdown 報告，也可匯成同一個 Obsidian vault，讓每支影片變成一篇筆記，並把使用者確認過的「知識點」各存成一篇原子筆記。Spec：`.scratch/obsidian-vault-export/spec.md`。

## 流程圖

![獨立知識流程：歸檔 → 人確認 → Obsidian 知識庫](../../../../docs/obsidian-knowledge-flow.png)

圖源 `docs/obsidian-knowledge-flow.svg`；改圖後用 Playwright 重新截圖（視窗 1600×900）：`node -e "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900}});await p.goto('file://'+process.cwd()+'/docs/obsidian-knowledge-flow.svg');await p.screenshot({path:'docs/obsidian-knowledge-flow.png'});await b.close()})()"`。

## 原則

- **只放使用者確認過的**：連結與知識點都分 `## 已確認`／`## 候選` 兩區。Claude 只能寫進候選區，使用者確認後才移到已確認區；匯出只取已確認區。檔案沒有這兩個標題時，整份視為候選（警告、不匯出）。
- **連結由人選，不靠相似度**：不用 `keywords` 或語義相似度自動產生連結。每條概念連結要寫關係類型與說明；缺說明的行會被拒絕並警告。
- **出處連結是機械的，自動產生**：知識點 ↔ 影片筆記、影片筆記 → SOP 筆記。
- **影片筆記的本文**：思維導圖（`mindmap.md` 的文字條列）→ 圖文對照（與報告相同：每段截圖、標題、說明、該段逐字稿與中譯；截圖縮到 1024 px 放 `_attachments/`）→ 知識點、已確認連結、操作 SOP、補充資料。不放〈摘要〉與思維導圖 PNG（摘要與思維導圖重複，PNG 在 Obsidian 搜尋不到）；逐字稿只在圖文對照裡，不另開檔。

## 4e 寫 `links.md`（選填，影片整體的概念連結；重跑歸檔不覆蓋）

```
# 連結
## 已確認
- [[知識管理]]｜上位概念：本篇討論的是個人知識管理方法
## 候選
- [[原子習慣]]｜舉例：用同一本書示範不同背景連出不同網路
```

- 關係類型建議用：上位概念、舉例、互補、反例與侷限、歷史脈絡、實際應用、另一個學科（不強制白名單，但一定要有類型與說明）。
- 先看 `obsidian-vault/` 既有筆記名稱，能連到既有筆記就用原名；新概念照寫，Obsidian 會顯示為「待建立節點」，索引也會列出。
- 一篇約 3–7 條；說不出關係的就不要連。提問清單：背後證據？牽涉哪些前提？跟人類行為有什麼關係？可應用在哪些決策？在更大的脈絡代表什麼？哪裡不適用？
- 回覆使用者時列出候選，請使用者確認或刪改；使用者確認後才移到「已確認」。

## 4f 寫 `knowledge.md`（每次歸檔後預設先寫候選；重跑歸檔不覆蓋）

> 2026-11 起：不再等使用者開口，歸檔完 Claude 一律先寫「候選」並列給使用者確認（先前只在被要求時才寫，導致多支影片沒有知識點）。引文用腳本確認逐字稿單行內找得到，出處時間取該行時間。

> **動作類短片**（`video_type: "exercise"`，2026-12 起）：30–90 秒的短片內容少，以 **2–4 則**為度，只取通用原則（例：伸展時不憋氣、到緊繃不到痛），不把單一動作拆成知識點；引文規則相同。

```
# 知識點
## 已確認
### 連結是在定義關係
- 出處：第 5 頁            （影片寫時間，如 03:12）
- 引文：「真正的連結，不是把東西湊在一起」
- 說明：link 要有方向、有脈絡，不是排版。
- 標示：作者主張，未查證      （省略時自動補「講者／作者主張，未查證」）
- 連結：[[知識管理]]｜上位概念：說明   （可多條）
## 候選
### …
```

- **列入候選的五道關卡（使用者 2026-12 指定，要更嚴謹）**：先列出影片所有可能的點，逐一過關，**五關都過才列入**；寧缺勿濫，通常 3–6 則，不為了湊數放水。

  | 關卡 | 問自己 | 不過關怎麼辦 |
  |---|---|---|
  | 1 獨立 | 脫離這支影片，一句話還說得通嗎？ | 改寫標題；改不了就淘汰 |
  | 2 有用 | 知道之後，會改變哪個判斷或做法？說得出來嗎？ | 常識或口號（「紀律最重要」「回測不等於未來」）淘汰，或找出影片特有的條件、機制再寫 |
  | 3 有據 | 影片有給理由、機制或例子嗎？還是只丟結論或數字？ | 沒交代依據的數字、比例不單獨成則，只當別則的例子 |
  | 4 相符 | 數字與可查的事實，和公開資料一致嗎？（投資、醫療、法規類必查；沒查就寫「未查證」） | 核心主張不符就淘汰；只有細節不符可保留，但標示欄要寫明哪裡不符 |
  | 5 不重複 | 同片有沒有講同一件事的？`obsidian-vault/知識點/` 有沒有同義的？（用關鍵字 grep） | 同片合併；既有筆記同義就淘汰，有新角度才寫並加「連結」 |

  - **標示欄分清來源**：「講者主張，未查證」／「已查證（日期、出處）」／「整理者補充」或「整理者歸納」，一則混有多種時逐項寫明，讓人分得出哪句不是講者說的。
  - **有時效的數字**（權重、費用、價格、法規、版本）一律附資料日期。
  - **淘汰的寫進 `## 未列入`**（放在「候選」後面，每條一行「主張：淘汰理由」；腳本不匯出、不編號），回覆時簡短列出，使用者可以要求救回。
- **什麼算知識點**：可獨立成立的概念、方法、判斷標準或主張，一句話說得完，脫離原影片仍看得懂。不要：開場、廣告、轉場、重複的話、個人敘事、純口號。
- **`說明` 寫 2–4 句並交代情境**：誰在什麼脈絡下說的（例：「被問到現在要買什麼時」）、理由、影片舉的例子或數字；脫離影片也讀得懂。只寫影片有的內容，先讀匯出筆記的「前後文」與該段逐字稿再寫；非加不可的歸納最多一句，並在標示欄註明是整理者歸納。一句話的說明會被使用者退回（2026-11-16）。
- **出處與前後文是自動的**：出處時間（或「第 N 頁」）會連到影片筆記中包含它的那一段，YouTube 另附 `&t=` 原影片連結；引文下方自動加折疊的「前後文」（±30 秒、最多 12 行，引文行加粗；有中譯用中譯；引文只在 `supplement.md` 時不放）。所以出處時間要寫引文實際出現的那一秒。
- 標題要唯一（同影片重名會互相覆蓋，匯出時警告）；引文必須是原文，找不到會警告，轉述不要放進「引文」。
- 影片中的數字與主張一律標「講者／作者主張，未查證」；整理者自己的補充才可標「整理者補充」。
- 每個已確認知識點會自帶出處圖：出處是 `第 N 頁` 取該頁圖，是時間就取最接近的截圖，縮成 1024 px。
- 流程：Claude 先把候選列給使用者（`review_links.py` 會印 `knowledge.md` 連結與編號清單），使用者確認哪些後才移到已確認區。
- **確認的操作方式**：使用者用編號回覆（「確認 1,3,5／刪 2／改 4」）。Claude 依編號把確認的整則移到「## 已確認」、刪掉要刪的、依指示修改要改的；再跑 `python3 scripts/obsidian_export.py <資料夾>` 重匯、commit、push，並回覆 vault 筆記與知識點檔案的連結。

## 5b 匯出

重建報告（步驟 5）之後：

```bash
python3 scripts/obsidian_export.py watch-output/<領域>/<資料夾>      # 寫進 repo 內專用 vault：obsidian-vault/
python3 scripts/obsidian_export.py --all                              # 全部重匯
python3 scripts/obsidian_export.py <資料夾> --vault <你的 vault>       # 只寫進 <你的 vault>/watch-archive/
```

| 檔案 | 內容 |
|---|---|
| `<領域>/<標題>.md` | 屬性（title／type／source／platform／video_id／category／date／status／origin_folder／aliases／tags／related）、思維導圖（文字）、圖文對照（截圖＋說明＋逐字稿）、知識點清單、已確認連結、SOP 連結、補充資料 |
| `知識點/<子領域或領域>_<知識點>.md` | 說明、引文與出處、出處圖、標示、連結（含關係）、指回影片筆記 |
| `<領域>/<標題>_操作SOP.md` | 有 SOP 時由 `kb/` 複製，圖片路徑改指向 `_attachments/` |
| `_attachments/<video_id>/` | 圖文對照截圖與知識點出處圖（縮到 1024 px）、SOP 步驟圖（相對路徑；原圖只保存在 `frames/`）；每次匯出整個資料夾重建 |
| `00-索引.md` | 依領域列筆記、知識點（同名者標示）、待建立節點、來源資料夾已不存在的筆記 |

- `status`：有已確認連結或知識點才是 `reviewed`，否則 `unreviewed`。
- 重匯只覆蓋帶 `generated_by: watch-archive` 且 `video_id` 相符的檔案；使用者自己的筆記與圖片不動；同名但不是我們產生的筆記不覆蓋（另存加 ID 後綴）；改標題或領域時清掉舊的產生檔。不同影片的同名知識點各存一份，不自動合併；來源資料夾被刪除的筆記不自動刪，只在索引列出。
- 傳輸：匯出的 `obsidian-vault/` 會 commit；使用者在本機 `git pull`，用 Obsidian「Open folder as vault」開啟。雲端 session 碰不到本機 vault，所以 `--vault` 只在本機執行時用。
- 回覆使用者時列出匯出警告（候選未匯出、引文找不到、連結缺關係）。

## 圖文貼文與文章（非影片）

- **共用流程（2026-12 起）**：`watch_archive.py` 先判斷網址是不是圖文貼文；是就由平台抓取器（`scripts/x_fetch.py`、`scripts/threads_fetch.py`）回傳共用的 PostInfo，交給 `scripts/post_fetch.py` 的 `scaffold` 建好骨架（`meta.json`、`frames/slide_NN.jpg`、`frames.json`、`transcript.md`、`summary.md`、`supplement.md`）並建報告；貼文有影片時回到 yt-dlp 影片流程。骨架只產 `slides` 的標題；note、中譯、摘要、導圖、知識點仍由 Claude 寫（不用 OCR、不用翻譯 API）。
- **兩種 `media_type`**：`article`（X Article、純文字推文）一個章節＝一段，`header-two` 開新章，第一個標題前的文字是「前言」；原文每段一行進 `transcript.md`，時間碼＝段落順序（第 k 段在第 k 秒），引言（blockquote）與清單每行加「• 」，`---` 寫「（檔頭分隔線）」；章節第一張圖當該章截圖，第一章沒圖才用封面；報告標題「章節 N：…」、表頭「章節數」，知識點出處寫「第 N 章」。`carousel`（帶圖推文、Threads）一頁＝一段，推文文字放第 1 頁，出處寫「第 N 頁」。
- **X**：用 fxtwitter 公開介面（`api.fxtwitter.com/<帳號>/status/<ID>`），不登入、不讀 cookies。你貼的推文只是引用別則（導流推文）而內容在被引用那則時，改歸檔被引用那則：資料夾 ID 用內容所在的推文，導流推文 ID 存 `meta.json.share_ids`、本文存 `supplement.md`；同一篇再被別的推文引用時 `share_ids` 累加、不重建。錯誤分三種：`network`（稍後再試）、`gone`（刪文／私人／404）、`changed`（介面改版或不是推文網址）；失敗時請使用者貼原文或上傳圖片，走下方手動流程。
- **重跑**：只更新來源欄位（網址、作者、章節數、`post_stats`、`share_ids`），手寫檔與 `slides` 不動；原文跟上次不同（`source_hash`）會印 WARNING，請比對後手動更新。
- 外語文章照常寫 `transcript.zh.md`，每行對照原文時間碼；報告的中譯也逐段排版。標題外語時歸檔加 `--title "中文標題"`，原標題自動存 `original_title`。
- **影片其實是一張圖**（2026-12 起）：沒有口說（逐字稿空白或只有 Whisper 無聲幻覺句，如「Thank you for watching.」「請不吝點贊訂閱…」）且截圖都是同一個畫面的影片（例：配背景音樂的資訊圖 Reel），`watch_archive.py` 結尾會印 `HINT:`。照著改成 1 頁 `carousel`：從影片取原始解析度畫面存成 `frames/slide_01.jpg`、改寫 `frames.json`，畫面文字逐行抄進 `transcript.md`（外語另寫 `transcript.zh.md`），幻覺句記進 `known_asr_errors` 後刪除，`duration` 寫「1 頁（N 秒影片，畫面靜態…）」，貼文說明放 `supplement.md`。改完不要再重跑 `watch_archive.py`（會改回影片格式並覆蓋手寫內容）。範例：`AI/claude-code` 的 Claude Code 專案結構（IG DgPKEnABrFy）。
- **Threads 貼文自動歸檔**：`/watch-archive <Threads 貼文或分享連結>` 會自動取得貼文本文（存進 `supplement.md`）與全部頁面圖（`frames/slide_NN.jpg`），建好 `carousel` 骨架（`scripts/threads_fetch.py`）。貼文是影片時自動走原本的影片流程；抓取失敗（網路／頁面改版或需登入／沒有圖片）會印警告，此時請使用者上傳圖片，照下方手動流程。
- 取圖原理：主頁 HTML 只有 `og:image`（第 1 張）與 `og:description`（本文）；`<貼文網址>/embed` 含全部頁面圖（只收 Meta CDN 的 https 圖，第一個 `t51.2885-19` 是頭像會略過）。不要只看主頁就說缺頁（2026-10-27 教訓：曾因此誤報第 9–10 頁無法取得）。只讀公開頁，不用 cookies。
- **之後仍由 Claude 做**：看圖逐頁抄錄到 `transcript.md`（每行 `[00:0N] 文字`，圖上筆誤照抄並在摘要註明）、寫 `meta.json` 的 `slides`（title／note／keywords）、`summary.md`、`mindmap.md`，再 `build_report.py`、4e／4f、5b。
- **手動流程（使用者只給圖片，或其他平台）**：`meta.json` 加 `"media_type": "carousel"`，`platform` 填實際平台或 `Image`，`duration` 寫頁數，`transcript_source` 寫「圖片文字（逐頁人工抄錄，非語音轉錄）」；`slides` 每頁一筆，`start` 用 `00:0N`（第 N 頁），`frame` 指向 `frames/slide_0N.jpg`，同時寫 `frames.json`；缺頁寫進 `supplement.md`，不推測內容。報告會顯示「第 N 頁」與「頁數」。 **逐字稿照原圖分段**：`transcript.md` 一行＝原圖一個段落或條列（標題單獨一行、第一層條列行首加「• 」、第二層加「○ 」，不標粗體，圖上被遮住的字寫「□」）；報告與 Obsidian 對圖文貼文（`media_type: carousel`）把每一行輸出成獨立段落或條列，不再接成一整段。
