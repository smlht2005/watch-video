# 06 Instagram 實測與抓取器

Status: needs-info（等使用者提供 IG 多圖貼文 /p/ 樣本）
Blocked by: 02

- 先實測不登入可取得的內容（本文、全部圖片）。
- 可取得→寫抓取器＋測試；遇登入牆→錯誤訊息請使用者上傳圖片，走手動流程。不讀 cookies。

## 實測紀錄（2026-12-06）

- 使用者給的樣本 `instagram.com/reel/DgPKEnABrFy` 是 Reel（影片），yt-dlp 不登入即可下載與取得貼文說明，走影片流程即可。
- 該 Reel 其實是 8 秒的靜態資訊圖（只有背景音樂）：手動改成 1 頁 `carousel`，畫面文字人工抄錄。之後可考慮：影片無口說且畫面幾乎不變時，提示改用 carousel 流程。
- 仍缺：IG 多圖輪播（`/p/…`）樣本，才能測不登入能否取得全部頁面圖。

## 追蹤中（2026-12-07 使用者要求列入追蹤）

- [ ] 使用者提供 IG 多圖輪播貼文網址（`instagram.com/p/…`）。
- [ ] 收到後只用公開頁／yt-dlp 實測能否不登入取得本文與全部頁面圖（不讀 cookies、不冒充其他身分）；取得得到才寫 `instagram_fetch.py`，否則比照 FB 維持手動流程。
- [x] 影片無口說且畫面幾乎不變（如 DgPKEnABrFy）時，歸檔結尾印 HINT 建議改用 1 頁 carousel（2026-12-07，`watch_archive.static_post_hint`）。
