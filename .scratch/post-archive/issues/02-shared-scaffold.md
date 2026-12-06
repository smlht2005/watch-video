# 02 共用骨架＋Threads 搬遷

Status: ready-for-agent
Blocked by: —

- 把 threads_fetch.scaffold 一般化為共用骨架（PostInfo → meta.json、frames/、frames.json、transcript.md、supplement.md、slides 標題）。
- 支援 media_type article／carousel、封面圖規則（第一章節無圖才放）、重跑只更新來源欄位、原文變動印警告。
- Threads 改用共用骨架，既有行為與測試不變。
