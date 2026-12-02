# 03: 段落標題：開場／結語不編號（slides[].kind）

**What to build:** `slides` 某段寫 `kind: "intro"`／`"outro"` 時，報告與 Obsidian 影片筆記的標題為「開場：…」／「結語：…」不帶編號；其他段連號（如「動作 1…N」）。通用機制，任何 `section_label` 都適用。

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] `kind: intro/outro` → 「開場：標題（時間）」「結語：標題（時間）」
- [ ] 編號只數沒有 `kind` 的段，從 1 連號
- [ ] 沒有 `kind` 的既有 fixture 輸出逐字不變
- [ ] Obsidian `section_anchors` 與知識點出處連結指向新標題仍可解析
- [ ] carousel（第 N 頁）行為不變

**Spec:** `.scratch/exercise-domain/spec.md`
