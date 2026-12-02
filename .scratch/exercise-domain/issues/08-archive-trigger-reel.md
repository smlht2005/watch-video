# 08: 歸檔觸發影片（FB Reel）到養生健身/伸展肌力

**What to build:** 把 https://www.facebook.com/share/r/1AGZ3ajXbi/ 以新規則歸檔成依動作分解分段的圖文報告。

**Blocked by:** 02, 03, 04, 05, 06

**Status:** ready-for-agent

- [ ] `watch_archive.py <URL> --category 養生健身/伸展肌力`，不加 `--lang`，用 Groq
- [ ] meta 自動為 exercise／動作／SOP off
- [ ] 依 content.md 動作類小節寫 slides（kind、cues、到位姿勢截圖經 pick_frames 看圖確認）、summary、mindmap、supplement
- [ ] 第二輪校稿完成並 `--mark-done`
- [ ] knowledge.md 候選 2–4 則
- [ ] 重建報告、Obsidian 匯出、commit、push、貼 `review_links.py --reply` 整份骨架
- [ ] 內容若屬別的子領域，在回覆提出，不自行搬

**Spec:** `.scratch/exercise-domain/spec.md`
