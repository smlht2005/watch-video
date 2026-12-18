# 01: 重複的 Padmasana 影片

**What to build:** 同一支影片（FB `19wM8h9Hdy`，Padmasana-is-not-painful-if-you-do-this）只留一份在正確領域，Obsidian 與 index 不重複。

**Blocked by:** `.scratch/exercise-domain` #07（瑜伽改名為 養生健身/瑜伽）

**Status:** done

現況（2026-12-02 查）：同時存在 `瑜伽/` 與 `身心生活/`，兩份的 report.md、report.docx、meta.json 內容不同。待釐清：哪一份較新／較完整、需不需要把另一份的手寫內容（slides、knowledge、supplement）合併過去、Obsidian 已匯出的知識點筆記如何處理。處理時走 `move_category.py` 流程（先 dry-run 給使用者看）或刪除前先比對差異並讓使用者確認。

來源：`/grill-me` Q15（2026-12-02）。

## Comments

- 2026-12-02（exercise-domain #07 之後）：`瑜伽/` 那份已搬到 `watch-output/養生健身/瑜伽/`。兩份同 video_id，Obsidian manifest 以 video_id 為鍵，所以影片筆記已從 `obsidian-vault/身心生活/` 移到 `obsidian-vault/養生健身/瑜伽/`，附件改用養生健身/瑜伽那份的截圖；`watch-output/身心生活/` 那份目前沒有對應的 Obsidian 筆記。兩份 knowledge.md 都只有候選（瑜伽那份 5 則）。
- 2026-12-05：比對兩份（`身心生活/` 與 `養生健身/瑜伽/`）：逐字稿、summary、knowledge、supplement、mindmap.md、frames 清單完全相同；只差 `meta.json`（category、video_type）、報告（安全提醒、每段說明文字與截圖挑選，瑜伽那份為較新版）、mindmap.png 重畫。結論：刪除 `身心生活/` 那份（65 檔、3.3 MB，git 歷史可還原），保留 `養生健身/瑜伽/`；`watch-output/index.md` 重建（身心生活 10 → 9 支）；Obsidian 筆記只對 `養生健身/瑜伽/` 那份，無壞連結。已由使用者確認後執行。
