# 03 watch_archive 路由與 ID 查找

Status: ready-for-agent
Blocked by: 01, 02

- watch_archive.py 先判斷圖文貼文（X／Threads，之後 IG／FB），是就走共用骨架並建報告；否則照舊。
- 以 video_id 與 share_ids 查既有資料夾，任一命中就更新同一份。
- 結尾印出 Claude 要補的項目（note、中譯、摘要、導圖、知識點）。
