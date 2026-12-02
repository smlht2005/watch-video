# 02: 動作類影片自動判定（video_type／section_label／SOP）

**What to build:** 歸到動作類領域（`exercise_categories` 的值或其子領域）的影片，歸檔時 `meta.json` 自動帶入 `video_type: "exercise"`、`section_label: "動作"`、`sop_mode: "off"`；手動值重跑不覆蓋，`--sop` 仍可強制開。

**Blocked by:** 01

**Status:** ready-for-agent

- [ ] `養生健身`、`養生健身/伸展肌力`、`養生健身/呼吸`、`游泳/自由式` → `exercise`；`身心生活`、`AI`、`養生健身X` → 空字串
- [ ] 已記住的 `video_type`（`lecture`／`tutorial`／`general`）不被覆蓋；`general` 為退出動作類的方式
- [ ] `categories.json` 沒有 `exercise_categories` 時不報錯（視為空清單）
- [ ] 動作類且無旗標 → `sop_mode` 為 `off`；`--sop` → `on`；非動作類維持 `auto`
- [ ] 已有 `section_label` 時不覆蓋
- [ ] 純函式測試加在既有 watch_archive 測試檔

**Spec:** `.scratch/exercise-domain/spec.md`
