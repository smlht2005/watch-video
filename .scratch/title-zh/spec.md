Status: done（10 支：9 支改名；videoplayback (2).mp4 併入 KIND 教學 YouTube 版後刪除）

# 外語／佔位標題改成中文標題

（2026-12-05 由 `/grill-me` 定案 Q1–Q7，全照建議）

- 範圍：現有 10 支（外語標題 6 支＋佔位標題 4 支）＋以後新歸檔的非中文標題一律歸檔時加 `--title "中文標題"`。
- 寫法：純中文標題（繁體），專有名詞保留英文；原標題存 `meta.json.original_title`，報告表頭多「原標題」（佔位標題註明「新標題為依內容自擬」），Obsidian `aliases` 保留。
- 做法：`scripts/rename_title.py`（dry-run → 使用者說「改」→ `--apply`），不重跑 `watch_archive.py`。對照表在 `titles.json`：`python3 scripts/rename_title.py --map .scratch/title-zh/titles.json`。
- 順序：先等使用者確認 Padmasana／呼吸五步法的知識點，再 `--apply`，與知識點確認合併同一個 PR。
- 已完成：rename_title.py、測試、文件、9 支改名、重複的 KIND 影片（Drive 副本）併入 YouTube 版（截圖、11 段分段、手寫導圖）後刪除。
