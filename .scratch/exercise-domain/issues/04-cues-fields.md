# 04: 每段固定欄位（slides[].cues）

**What to build:** `slides` 每段可寫有序的 `cues`（欄位名→內容），報告與 Obsidian 影片筆記在「重點」之後列成 `- **欄位名：** 內容` 條列；欄位名不寫死在程式。

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] `cues` 依 JSON 順序渲染成粗體欄位名條列
- [ ] `note` 與 `cues` 可並存，`note` 在前
- [ ] 沒有 `cues` 時輸出不變
- [ ] Obsidian 影片筆記帶出同樣條列；docx 正常轉換

**Spec:** `.scratch/exercise-domain/spec.md`
