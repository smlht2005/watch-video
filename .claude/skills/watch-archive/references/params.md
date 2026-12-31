# 呼叫參數、領域判斷與步驟 1 選參數

> 領域判斷（`AI/claude-code`、新增領域門檻）與 `watch_archive.py` 旗標選擇。

- **第一個參數**：影片網址（必填）。
- **第二個參數（選填）**：先對照白名單 `glossary/categories.json`（目前 AI／AI/claude-code／AI/claude／AI/提示詞／AI/TTS／AI/harness-engineering／AI/Agent／AI/GrokBot／AI/Gemini／AI/Muse／AI/外掛／AI/github／AI/英語口說／佛學／佛學/臨終關懷助念／佛學/布施行善／感應公案／感應公案/佛水感應／商業理財／投資理財／投資理財/期貨／投資理財/0050／投資理財/ETF比較／投資理財/高股息／投資理財/主動ETF／投資理財/選股／投資理財/ABF／投資理財/五日均線／投資理財/均線／投資理財/量價／投資理財/解套／投資理財/空倉／投資理財/買賣點／投資理財/風險收益／投資理財/週線／投資理財/RSI／身心生活／身心生活/買二手車／溝通技巧／溝通技巧/高情商接話／養生健身／養生健身/伸展肌力／養生健身/重訓／養生健身/瑜伽／養生健身/運動／養生健身/呼吸／養生健身/登山／養生健身/引體向上／養生健身/俯臥撐／保健養生／保健養生/中醫養生／游泳／游泳/自由式／攝影拍照／攝影拍照/流水／資訊安全／資訊安全/Agent／電子／雲端／未分類；寫簡體會自動轉繁體，英文只差大小寫會校正）：
  - **對得上白名單 → 當成領域**：傳給 `watch_archive.py --category <領域>`，不必再推測。
  - **對不上 → 當成主題詞（例如「自律」）**：不報錯、不中斷。把它存進這支影片的 `meta.json.keywords`（步驟 4b 補內容時一起寫），領域則改由詞典或影片內容判斷（見下一點）。**回覆必須明講三件事**：這個詞沒有對應到任何領域；實際歸到哪個領域、依據是什麼；想指定領域時可用的值有哪些（這樣領域打錯字也不會悄悄歸錯，使用者看得出來）。
- **沒有指定領域時**：先看影片內容與所選詞典（`--glossary`）能否明確判斷（詞典檔的 `category` 欄位會自動推測）。能明確判斷就照該領域歸檔，並在回覆註明是推測；**沒把握就不要自行決定，建議使用者先跑 `/grill-me`** 釐清領域，不要悄悄放進「未分類」。
- **子領域 `AI/claude-code`（使用者的學習主題）**：只收以 Claude Code 為主角的影片（用法、額度／token、CLAUDE.md、MCP、Agent 工具）；只是提到 Claude 的影片（例：ComfyUI 接 Claude）仍歸 `AI`。載入 `--glossary claude-code` 會自動歸入，也可明講 `--category AI/claude-code`。巢狀領域只限一層，寫成「父/子」；`index.md` 小節顯示為「AI／claude-code」。
- **子領域 `AI/TTS`（語音合成，使用者 2026-11 指定）**：收文字轉語音、語音克隆、聲音生成模型與工具的影片；歸檔用 `--category AI/TTS`。
- **子領域 `AI/harness-engineering`（使用者 2026-11 指定）**：收 AI 代理的 harness 工程（代理外圍的工具、記憶、上下文、評測與迴圈設計）；歸檔用 `--category AI/harness-engineering`。
- **子領域 `AI/Agent`（使用者 2026-11 指定）**：收如何建立、設計與部署 AI Agent 的影片（框架、工作流程、工具接入）；代理外圍的 harness 工程歸 `AI/harness-engineering`，只用 Claude Code 的歸 `AI/claude-code`；歸檔用 `--category AI/Agent`。
- **子領域 `AI/GrokBot`（使用者 2026-11 指定）**：收 xAI 的 Grok／GrokBot 相關影片（產品、功能、使用與討論）；一般性的建立 Agent 方法歸 `AI/Agent`；歸檔用 `--category AI/GrokBot`。
- **子領域 `投資理財/高股息`（使用者 2026-12 指定）**：收以高股息 ETF／個股的配息、填息、存股組合為主的內容；以兩檔以上 ETF 優劣比較為主的仍歸 `投資理財/ETF比較`。
- **子領域 `AI/Muse`（使用者 2026-12 指定）**：收以 Meta Muse 為主的影片（功能、用法、與其他代理搭配）；歸檔用 `--category AI/Muse`。
- **子領域 `AI/Gemini`（使用者 2026-12 指定）**：收 Google Gemini 相關影片（模型、產品、功能、使用與討論）；一般性的建立 Agent 方法歸 `AI/Agent`；歸檔用 `--category AI/Gemini`。
- **溝通技巧（第一層，使用者 2026-12 指定）與子領域 `溝通技巧/高情商接話`**：說話、傾聽、應對與人際溝通的方法放 `溝通技巧`；聊天時如何高情商地接住對方的話、延續話題放 `溝通技巧/高情商接話`（2026-12-24 由「接話」改名）。心態、習慣類仍歸 `身心生活`。
- **子領域 `身心生活/買二手車`（使用者 2026-12 指定）**：收買二手車的驗車、議價、避坑與過戶等知識；歸檔用 `--category 身心生活/買二手車`；沒有專屬詞典。
- **養生健身（第一層，使用者 2026-12 指定）與子領域**：身體類影片集中在這裡；不屬於任何子領域的放第一層 `養生健身`，之後子領域由使用者指定可提前開。
  - `養生健身/伸展肌力`：伸展、拉筋、徒手肌力、核心、矯正與放鬆（肩頸、下背、髖）、暖身收操。
  - `養生健身/重訓`：器材負重訓練（啞鈴、槓鈴、壺鈴、機械）。
  - `養生健身/瑜伽`：以瑜伽體位法或瑜伽課程為主（內容是伸展也歸這裡）。
  - `養生健身/運動`：特定運動項目的技巧與訓練（跑步、健走、球類、單車）。
  - `養生健身/呼吸`：呼吸法、氣功、養生功法。
  - `養生健身/登山`：登山、健行、步道與山徑（技巧、體能、裝備、路線）；平地健走歸 `運動`。
  - `養生健身/引體向上`（使用者 2026-12-31 指定）：引體向上的動作技巧與訓練。
  - `養生健身/俯臥撐`（使用者 2026-12-31 指定）：俯臥撐（伏地挺身）的動作技巧與訓練。
  - `身心生活` 只收心態、習慣、學習等非身體類。`游泳`、`游泳/自由式` 維持第一層（巢狀只限一層，無法變成 `養生健身/游泳/自由式`）。
  - **動作類領域**：`glossary/categories.json` 的 `exercise_categories`（目前 `養生健身`、`游泳`，含子領域）；歸到這些領域的影片是動作類（`video_type: "exercise"`），報告依動作分解分段，見 `.claude/skills/watch-archive/references/content.md` 4a「動作類影片」。
- **`佛學/改習氣`（使用者 2026-12-30 指定）**：改習氣、修心、對治煩惱與壞毛病的開示；詞典沿用 `pure-land`。
- **`Windows工具`（使用者 2026-12-30 指定）**：Windows 電腦的軟體工具、設定與操作技巧；以 AI 工具為主角的仍歸 `AI`。
- **保健養生（第一層，使用者 2026-12 指定）與子領域 `保健養生/中醫養生`**：飲食、作息、體質調理等保健知識放 `保健養生`；中醫觀點（經絡、穴位、食療、節氣、體質）放 `保健養生/中醫養生`。以身體動作訓練為主的影片仍歸 `養生健身`（氣功、養生功法歸 `養生健身/呼吸`）。不是動作類領域。飲食內容、營養素、攝取量與飲食型態放子領域 `保健養生/飲食營養`（使用者 2026-12-30 指定）。
- **資訊安全（第一層，使用者 2026-12 指定）與子領域 `資訊安全/Agent`**：資安威脅、防護、漏洞與攻防放 `資訊安全`；AI Agent 的資安風險與防護（提示注入、權限、金鑰外洩、沙箱）放 `資訊安全/Agent`；以建立 Agent 為主的仍歸 `AI/Agent`。
- **新增領域的規則**：同時符合 (a) 至少 5 支影片屬於同一個新主題、(b) 放在現有領域裡找不到合適位置，才新增；沒達標前，主題只用 `keywords` 標記，不開新資料夾（例：自律 → 歸 `身心生活`＋關鍵字「自律」；同一關鍵字累積到 5 支且有需要時再討論是否獨立）。要新增領域、或不確定新影片該歸哪個領域時，用 `/grill-me <要決定的事>`，結論寫進 `glossary/categories.json`（必要時再補詞典檔的 `category`）。
- **按關鍵字找影片**：目前不另建索引，搜尋各 `meta.json` 的 `keywords` 欄位即可。

## 改領域（搬影片、領域改名、合併）

用 `scripts/move_category.py`，不要手動搬、也不要用 `organize.py`（會改到別支影片 `meta.json` 的結尾換行）：

```bash
python3 scripts/move_category.py --video watch-output/<領域>/<資料夾> --to <領域>      # (a) 搬單支；目標必須已在白名單
python3 scripts/move_category.py --from <舊領域> --to <新領域>                          # (b) 整個領域改名；目標已存在則 (c) 合併
# 以上都是 dry-run（只列清單）；使用者說「搬」之後才加 --apply
```

- **dry-run 先給使用者看**：會列出每支影片的 `舊領域 → 新領域`、已確認知識點數、白名單怎麼變、哪些文件仍寫著舊名。
- **`--apply` 做的事**：改 `meta.json.category`（只動被搬的影片，保留原本結尾換行）、搬資料夾、更新 `glossary/categories.json`（改名：舊名換新名；合併：移除舊名；搬單支：目標必須已在白名單，不在就拒絕，請先走新增領域）、重建 `watch-output/index.md`、重匯 Obsidian（影片筆記移位、知識點檔名前綴隨領域改變、舊檔由 manifest 清掉），並掃描搬移造成的新壞連結。
- **不自動做**：`CLAUDE.md`／`.claude/skills/watch-archive/references/params.md` 的領域清單文字（腳本只提醒，請手動改）、使用者自己的筆記裡指向舊檔名的連結（只列出）、commit 之外的動作（不自動開 PR）。
- **空掉的舊領域**：改名／合併時舊名從白名單移除；搬單支造成舊領域變空時預設保留在白名單，並提醒使用者是否移除。
- **完成後回覆三件事**：搬了哪些影片、Obsidian 知識點筆記改名幾篇、有沒有新壞連結。

## 改標題（外語／佔位標題 → 中文標題）

用 `scripts/rename_title.py`，**不要用 `--title` 重跑 `watch_archive.py`**（重跑會重新下載、清空 `frames/` 的手挑截圖、覆蓋逐字稿）：

```bash
python3 scripts/rename_title.py --video <資料夾或影片ID> --title "中文標題"          # 單支；dry-run
python3 scripts/rename_title.py --map titles.json                                    # 多支：{"<資料夾或影片ID>": "<中文標題>"}
# 以上都是 dry-run（只列「舊標題 → 新標題」對照表）；使用者說「改」之後才加 --apply
```

- **新標題規則**：必須含中文、用繁體、不含 `\ / : * ? " < > |`；專有名詞可保留英文（Codex、Kubernetes、Anthropic…）；沒有意義的佔位標題（`Video by …`）依內容自擬並標「（自擬）」。壞標題或資料夾名稱衝突時整批都不改。
- **`--apply` 做的事**：改 `meta.json` 的 `title`／`title_override`／`original_title`（原標題，第二次改名仍保留第一個）、資料夾改名（標題最多 40 字、標點改連字號）、本機 `media/` 影片檔同步改名、重建報告（舊檔名的報告與 SOP 自動清掉；表頭多一行「原標題」）、重建 `watch-output/index.md`、重匯 Obsidian（影片筆記改檔名、`aliases` 保留原標題）、掃新壞連結。知識點筆記以知識點標題命名，不受影響。
- **回覆三件事**：改了哪些影片（舊 → 新）、新壞連結幾條、有沒有被略過；commit 但**不自動開 PR**。

## 重複影片（同一支影片有兩份）

同一支影片因來源不同歸檔了兩次（例：YouTube 網址那份被擋、只有字幕；另一份是 Drive／上傳的 mp4，有截圖）。**不要直接刪其中一份**，也不要自己決定留哪份：

1. **先比對再問使用者**：兩份的 `meta.json`（來源網址、`transcript_source`、`slides`、`frames/`）、手寫檔（`knowledge.md`、`supplement.md`、`mindmap.md`）、報告與 Obsidian 筆記有沒有一邊獨有的內容；列出差異與建議，由使用者決定留哪份。
2. **預設留有來源網址（`video_id` 為平台 ID）的那份當主體**，把另一份獨有的內容併進來：`frames/` 與 `frames.json`、`slides`、`section_label`、手寫導圖；移除主體的 `no_frames_reason`；在主體 `supplement.md` 註明「畫面截圖來源：同一支影片的 XX 副本」。
3. **逐字稿以 Whisper 為主**（時間戳較細、和投影片分段、中譯對得上）：字幕版改存 `transcript.captions.md` 留作對照，Whisper 版成為 `transcript.md`，中譯 `transcript.zh.md` 換成對應 Whisper 的那份；`transcript_source`、`known_asr_errors`、`glossaries`、`glossary_applied`、`whisper_hints` 跟著換成 Whisper 版的；字幕版的誤聽記錄寫進 `supplement.md`。換完逐字稿要重新檢查 `knowledge.md` 的引文（必須是 `transcript.md` 單行內找得到的原文，出處時間取該行時間）。
4. **刪另一份**：`git rm` 資料夾、Obsidian 影片筆記與 `_attachments/<影片ID>/`、`obsidian-vault/.watch-archive.json` 的條目（`obsidian_export.drop_stale(vault, vid, set(), manifest)` 後 `save_manifest`），再 `wa.update_index()`、重建並重匯主體。刪的資料夾仍可從 git 歷史還原（例：`git show <commit>:<路徑>`）。
5. 兩份若都有已確認知識點，先合併到主體的 `knowledge.md`（引文與出處重新對照）再刪。

## 步驟 1：選參數

**沒有把握就用預設**，以下各項只在條件符合時才加：

   - **語言：預設不加 `--lang`，讓 Whisper 自動偵測。** 強制 `--lang` 會讓任何語言都被硬轉成該語言（英文影片加 `--lang zh` 會得到不通順的中文，且無法事後偵測）。只有使用者明確指定、或已確認整支影片是同一種語言且自動偵測不準時才加；腳本會對強制語言印警告。
   - 語言優先採用 **Whisper 回報的語言**（報告表頭 `Whisper language`）；平台字幕來源與強制 `--lang` 時才從輸出文字判斷。寫入 `meta.json.detected_language`（`zh`／`ja`／`ko`／`en`／`es`…／`other`／`unknown`；每次重跑重新判斷）、`language_source`、`forced_lang` 與 `needs_zh_translation`（任何已知的非中文語言為 true；`other`／`unknown` 為 false），並在結尾印出 `language: …`。中文夾雜英文術語仍會判為 `zh`；`other`（混雜）與 `unknown`（逐字稿太短）要自己讀逐字稿確認：`other` 為避免改壞日韓文，**不會做簡轉繁**（`ja`／`ko` 同樣不轉），確定是中文時請手動轉繁體；`unknown` 仍照常轉換。平台有字幕時直接採用字幕，語言以字幕為準。
   - **轉錄方式**：預設不加。有 Groq key 時用 Groq；使用者要求本地轉錄（不上傳音訊）時加 `--local`（本地 WhisperX，雲端不可用）；要指定其他後端用 `--whisper groq|openai|whisperx`（不可與 `--local` 同時用）。選擇會記在 `meta.json.whisper_choice`，重跑自動沿用（用過 `--local` 的影片重跑不會改上傳 Groq；要改回加 `--whisper groq`）。影片有平台字幕時不轉錄，這個參數不影響結果。
   - **WhisperX 不支援提示詞**：`--glossary`／`--terms` 的術語提示不會送給 WhisperX（腳本會印警告），詞典只在轉錄後做固定替換，所以本地轉錄的專有名詞錯誤會比較多，步驟 3 校稿（`.claude/skills/watch-archive/references/proofread.md`）要多留意。`--lang` 只接受兩個小寫字母（例如 `zh`）。
   - **領域（`--category`）**：網址後第二個參數對得上白名單就照用；對不上則當主題關鍵字（見上方「呼叫參數」）；沒指定時依詞典推測，沒把握就建議 `/grill-me`。
   - 依主題 → `--glossary <領域>`，領域在 `glossary/domains/`（目前 `ai-chips`、`ai-video`、`plugins`、`futures`、`etf-0050`、`five-day-ma`、`electronics`、`kubernetes`、`claude-code`、`neo4j`、`pure-land`、`lengyan`；`common` 一律載入）。找不到合適領域就不加，並在 `.claude/skills/watch-archive/references/content.md` 的「校正去哪裡」考慮新增。
   - 標題只有 #標籤或很雜亂 → `--title "描述性標題"`（可用影片開頭標題卡文字）。
   - **標題是外語或沒有意義的佔位標題** → 一律加 `--title "中文標題"`（繁體、專有名詞可保留英文；自擬的在回覆標「（自擬）」）。原標題會自動存進 `meta.json.original_title`；回覆的「需要你確認的判斷」列出譯名。已歸檔的影片見下方「改標題」。
   - 人名、術語只在這支影片出現 → `--terms "詞1,詞2"`。
   - **講座／講經／演講（口語、有大量「呢」「啊」等語助詞）**：看標題或上傳者判斷是不是講座類影片，是的話歸檔時加 `--clean-fillers`（用 `--glossary pure-land` 的佛學講座會自動開啟，不必加）；之後可在 `meta.json` 寫 `"video_type": "lecture"`，重跑歸檔時 `auto` 模式也會去語助詞。不想去除加 `--keep-fillers`。選擇記在 `meta.json.clean_fillers`（`auto`／`on`／`off`），重跑沿用。
   - **電腦工具教學影片**（螢幕示範軟體／網頁／CLI／App 操作）→ 步驟 4d 會另寫操作 SOP；不想要時加 `--no-sop`，想強制時加 `--sop`（兩者擇一，記在 `meta.json.sop_mode`）。
   - **Word 檔（`--docx`）**：預設只產 Markdown 報告；使用者要 Word 檔（給別人、印出）才加 `--docx`，同時產出報告與 SOP 的 docx。不記進 `meta.json`：資料夾已有 docx 時，不加旗標也會沿用並更新；要移除 docx 加 `--no-docx`。
   - **長的螢幕錄影／notebook／投影片影片** → 加 `--timestamps "MM:SS,…,H:MM:SS" --resolution 1024`。自動抽圖依畫面變化挑圖，緩慢捲動的 notebook 會被當成重複畫面丟掉，結果一段十幾分鐘只剩標題卡。做法：先跑一次讀逐字稿，找出各主題開始的時間，在每個時間點後約 20–40 秒放一個 cue（避開標題卡與轉場），再重跑；1024px 讓程式碼與小字可讀。兩個值會記在 `meta.json`（`cue_timestamps`、`resolution`），之後重跑自動沿用；重跑時 `slides` 的圖檔會依時間自動對到新截圖。
