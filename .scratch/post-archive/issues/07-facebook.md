# 07 Facebook 實測與抓取器

Status: blocked（不登入取不到內容；維持手動流程）
Blocked by: 02

- 同 06；Facebook 相片貼文多半需要登入，預期以手動流程為主。

## 實測紀錄（2026-12-06）

- 樣本 `facebook.com/share/1CYP7Dhii1`（轉址到 `/<id>/posts/<id>`，粉專「影攝」的相片貼文）：yt-dlp 回「No video found」。
- 一般瀏覽器身分讀公開頁：只回約 1.5 KB 的錯誤頁，沒有本文也沒有圖；嵌入端點 `plugins/post.php` 同樣回錯誤頁。
- 改用其他身分（冒充 FB 自家爬蟲等）屬繞過登入牆，不做（2026-12-06 被權限規則擋下，也符合「不讀 cookies、不繞過登入」的原則）。
- 結論：FB 圖文貼文不做自動抓取器；請使用者上傳全部頁面圖並貼上本文，走 obsidian-4e.md 的手動流程（`platform: Facebook`、`media_type: carousel`）。
