# 03: 全部報告重建、Obsidian 重匯與文件更新

**What to build:** 用新格式重建全部報告（約 168 個資料夾，含已有 docx 的資料夾），全部重匯 Obsidian；撰寫規範加「補充資料修正摘要推測時，摘要寫『詳見附錄 S1』」，並更新說明報告段落順序的文件。

**Blocked by:** 01, 02

**Status:** done

- [ ] 每個資料夾都重建成功；失敗的列出原因
- [ ] 抽查 3 份（一般影片、圖文貼文 carousel、文章 article／有 SOP 的各至少一份）：段落順序、索引、附錄正確
- [ ] diff 只含報告 md／docx 與 vault 變更，手寫檔（summary、supplement、transcript、meta）不變
- [ ] Obsidian 全部重匯無新增警告
- [ ] 參考文件（content／supplement 撰寫說明、README 報告結構）寫明附錄位置與「詳見附錄 SN」規範
- [ ] 同一個 commit 提交重建結果

## Comments

- 2026-12-07：實際有 meta.json 的資料夾 110 個（spec 的 168 是目錄數估計），全部重建成功、0 失敗；變更為 109 份報告 md、54 份報告 docx（1 份報告內容未變）。
- 重建時 32 張 mindmap.png 因字型環境不同寬度差幾像素（內容相同），2 份 SOP docx 內容未變只是重新產生；與本工單無關，已還原不提交。
- Obsidian `--all` 重匯：vault 無任何變更（筆記本來就把補充資料放最後），警告皆為既有。
- 抽查一般影片、圖文貼文、文章、有 SOP 各一份：段落順序與索引正確。
