# 07 Facebook 實測與抓取器

Status: needs-info（等使用者上傳圖片與本文；自動抓取不做）
Blocked by: 02

- 同 06；Facebook 相片貼文多半需要登入，預期以手動流程為主。

## 實測紀錄（2026-12-06）

- 樣本 `facebook.com/share/1CYP7Dhii1`（轉址到 `/<id>/posts/<id>`，粉專「影攝」的相片貼文）：yt-dlp 回「No video found」。
- 一般瀏覽器身分讀公開頁：只回約 1.5 KB 的錯誤頁，沒有本文也沒有圖；嵌入端點 `plugins/post.php` 同樣回錯誤頁。
- 改用其他身分（冒充 FB 自家爬蟲等）屬繞過登入牆，不做（2026-12-06 被權限規則擋下，也符合「不讀 cookies、不繞過登入」的原則）。
- 結論：FB 圖文貼文不做自動抓取器；請使用者上傳全部頁面圖並貼上本文，走 obsidian-4e.md 的手動流程（`platform: Facebook`、`media_type: carousel`）。

## 追蹤中（2026-12-07 使用者要求列入追蹤）

- [ ] 使用者上傳「影攝」貼文（`facebook.com/share/1CYP7Dhii1` → `/100077419175063/posts/1225168726740422/`，〈6種超實用拍照公式〉）的全部圖片與完整本文。
- [ ] 收到後照 obsidian-4e.md 手動流程歸檔：`platform: Facebook`、`media_type: carousel`，`url` 填原分享連結。
- [ ] 領域：使用者要「攝影拍照」。白名單已有「攝影」（1 支：馬丁攝影班外拍杉林溪），使用者說「原攝影改成攝影拍照」＝領域改名；
      `move_category.py --from 攝影 --to 攝影拍照` dry-run：1 支影片、5 則知識點改前綴，另需手改 CLAUDE.md／params.md 清單。等使用者說「搬」才 `--apply`。
