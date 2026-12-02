# 07: 搬移既有影片並補 video_type

**What to build:** 既有身體類影片歸入新體系：瑜伽改名為 `養生健身/瑜伽`、呼吸五步法搬到 `養生健身/呼吸`，四支動作類影片補 `video_type: "exercise"` 後重建並匯出。需要使用者在 dry-run 後說「搬」。

**Blocked by:** 01, 05

**Status:** ready-for-human

- [ ] `move_category.py --from 瑜伽 --to 養生健身/瑜伽` dry-run 給使用者看，說「搬」才 `--apply`；白名單移除第一層 `瑜伽`
- [ ] `move_category.py --video <養生功法-呼吸五步法> --to 養生健身/呼吸` 同樣 dry-run → 確認 → apply
- [ ] 瑜伽 1、呼吸 1、游泳/自由式 2 支 `meta.json` 補 `video_type: "exercise"`（保留結尾換行），不補 `section_label`、不改 `slides`
- [ ] 重建報告後 diff 只多安全提醒一行；`obsidian_export.py` 重匯
- [ ] 搬移的壞連結掃描無新壞連結；回覆搬了哪些、知識點筆記改名幾篇
- [ ] `CLAUDE.md`／`params.md` 移除第一層瑜伽的文字

**Spec:** `.scratch/exercise-domain/spec.md`
