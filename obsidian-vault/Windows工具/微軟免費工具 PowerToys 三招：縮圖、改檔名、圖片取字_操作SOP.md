---
generated_by: watch-archive
title: "微軟免費工具 PowerToys 三招：縮圖、改檔名、圖片取字：操作 SOP"
type: sop
source: "https://vt.tiktok.com/YSJYu5Sbdr/"
platform: "TikTok"
video_id: "7724600072763198727"
date: "2026-12-30"
tags:
  - "sop"
  - "tutorial"
  - "PowerToys"
  - "批次縮圖"
  - "批次改檔名"
  - "圖片取字"
---
# 微軟免費工具 PowerToys 三招：縮圖、改檔名、圖片取字：操作 SOP

- 來源：https://vt.tiktok.com/YSJYu5Sbdr/（步驟後標註影片時間）
- 更新日期：2026-12-30
- 說明：本文由影片整理；影片中的價格、硬體需求與效果為講者主張，未查證。

## 安裝 PowerToys

**前置條件**
- Windows 11，或 Windows 10 版本 2004 以上；64 位元 x64 或 ARM64（整理者查 Microsoft Learn，影片未提）。免費。

1. 安裝 PowerToys（影片未示範）。整理者補充：可從 Microsoft Store，或執行 `winget install --id Microsoft.PowerToys --source winget`。

## 一次縮小很多照片（Image Resizer）

1. 選好要縮的照片（作者示範 12 張）（00:20）。
2. 按右鍵，選「Resize with Image Resizer」（影片未示範；整理者查 [Microsoft Learn](https://learn.microsoft.com/en-us/windows/powertoys/image-resizer)）。
3. 作者示範結果：1.3 秒完成，10 MB → 1.5 MB（未查證）（00:23）。

![縮圖示範結果](../_attachments/7724600072763198727/step-0025.jpg)

## 一次改很多檔名（PowerRename）

1. 把照片全部選起來（00:33），按右鍵選「Rename with PowerRename」（影片未示範；整理者查 [Microsoft Learn](https://learn.microsoft.com/en-us/windows/powertoys/powerrename)）。
2. 在「Search for（搜尋）」欄打原本的字，例如 `IMG`（影片未示範；整理者查證）。
3. 在「Replace with（取代為）」欄打上想換的字（00:35）。
4. 先看改完的樣子（00:36），沒問題再套用。改錯可按 Ctrl+Z 復原（整理者查證）。

![改名前後對照（示意畫面）](../_attachments/7724600072763198727/step-0038.jpg)

## 複製圖片裡的字（Text Extractor）

1. 到設定打開「Text Extractor」（00:49）。
2. 按 `Win`＋`Shift`＋`T`（00:45）。
3. 框住要的字，字就複製好了（00:47）。

![快捷鍵與設定開關](../_attachments/7724600072763198727/step-0050.jpg)

**注意事項**
- 整理者查證：只能辨識已安裝 OCR 語言套件的語言；中文辨識不出時先檢查語言套件。

