# 01 X 抓取器（x_fetch.py）

Status: ready-for-agent
Blocked by: —

- 以 fxtwitter 取推文；回傳 PostInfo。
- 支援：Article（blocks → 段落、header-two 章節、blockquote 每行條列、atomic 圖片位置）、帶圖推文、純文字推文、引用推文（內容在被引用那則時改抓那則，原推文進補充資料、ID 進 share_ids）。
- 有影片時回傳「是影片」讓呼叫端改走影片流程。
- 錯誤分類：網路／介面改版／刪文或私人。
- 測試：用縮減過的 JSON fixture（自寫，不放整篇他人文章），涵蓋四種內容與錯誤分類。
