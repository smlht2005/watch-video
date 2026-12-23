---
generated_by: watch-archive
title: "Claude Code 做高質感官網的 4 個免費步驟：操作 SOP"
type: sop
source: "https://www.facebook.com/share/r/1Cn1QuKZsN/"
platform: "Facebook"
video_id: "1Cn1QuKZsN"
date: "2026-12-22"
tags:
  - "sop"
  - "tutorial"
  - "Claude-Code"
  - "官網製作"
  - "Framer-Motion"
  - "Motion"
  - "UI/UX-Pro-Max"
  - "21st-dev"
  - "設計技能包"
  - "React-元件庫"
  - "Next-js"
  - "一人公司"
---
# Claude Code 做高質感官網的 4 個免費步驟：操作 SOP

- 來源：https://www.facebook.com/share/r/1Cn1QuKZsN/（步驟後標註影片時間）
- 更新日期：2026-12-22
- 說明：本文由影片整理；影片中的價格、硬體需求與效果為講者主張，未查證。


指令以影片畫面為準；影片沒示範的步驟另外標明。Claude 沒有實際執行這些指令。

## 1. 安裝 Claude Code

**前置條件**
- 一台能開終端機的電腦，以及可使用 Claude Code 的帳號（推測；影片未說明帳號與費用）

**步驟**
1. 打開終端機。（00:14）
2. 貼上對應系統的安裝指令並執行（00:17）：
   - macOS／Linux／WSL：`curl -fsSL https://claude.ai/install.sh | bash`
   - Windows PowerShell：`irm https://claude.ai/install.ps1 | iex`

   ![官方快速入門頁的安裝指令](../../_attachments/1Cn1QuKZsN/step-0017.jpg)
3. 看到安裝完成後，在專案資料夾啟動 `claude`（影片未示範；推測）。
4. 請 Claude 建立網站專案。畫面卡片寫的技術是 Next.js + Tailwind（00:20）；實際提示詞影片未示範。

**注意事項**
- 指令出自畫面上的 code.claude.com/docs/en/quickstart，執行前請到該頁核對。

## 2. 加上 Motion（原 Framer Motion）

**前置條件**
- 已完成第 1 章，並在網站專案資料夾內（推測）

**步驟**
1. 開啟 motion.dev，複製首頁的安裝指令。（00:22）
2. 在專案內執行 `npm install motion && npx motion-ai`。（00:25）

   ![motion.dev 的安裝指令](../../_attachments/1Cn1QuKZsN/step-0025.jpg)
3. 在 motion.dev 的 Examples 頁挑選想要的效果，例如懸停或滾動。（00:28）
4. 請 Claude 把效果加進網頁（影片未示範提示詞）。

**注意事項**
- `npx motion-ai` 會另外安裝技能並連接 Motion 的 MCP 伺服器（見附錄 S2）；只要動畫套件的話，執行前半段即可。
- 部分範例屬付費的 Motion+。

## 3. 安裝 UI/UX Pro Max 設計技能包

**前置條件**
- 已安裝 Node.js 與 npm（推測）

**步驟**
1. 開啟 uupm.cc，確認目前的安裝方式。（00:36）

   ![UI/UX Pro Max 首頁](../../_attachments/1Cn1QuKZsN/step-0035.jpg)
2. 安裝 CLI：`npm install -g ui-ux-pro-max-cli`（影片未示範；依 npm 套件說明，見附錄 S2）。
3. 在專案內執行 `uipro init --ai claude`。畫面只顯示到 `uipro init --ai`，`claude` 依套件說明補上。（00:36）

**注意事項**
- npm 上另有 `uipro-cli`，兩者都沒有填原始碼連結，安裝前請到 uupm.cc 核對套件名稱。

## 4. 從 21st.dev 加入現成元件

**前置條件**
- 已完成第 1 章，網站可在本機預覽（推測）

**步驟**
1. 開啟 21st.dev/community/components。（00:48）

   ![21st.dev 元件庫](../../_attachments/1Cn1QuKZsN/step-0048.jpg)
2. 挑一個喜歡的區塊。（00:52）
3. 點一下複製提示詞（畫面標籤「COPY PROMPT」）。（00:55）
4. 貼給 Claude Code，並說明要放在哪裡。畫面範例：「把這個 3D 光球元件無縫拼進我的首頁！」（00:59）
5. 在 localhost:3000 檢查結果。（01:00）

   ![元件拼入完成](../../_attachments/1Cn1QuKZsN/step-0100.jpg)

**注意事項**
- 畫面寫免費帳號一天可複製兩個提示詞。
- 30 秒完成是講者主張，未查證。

## 5. 部署上線

影片未示範。影片提到「直接上線」，但畫面只到本機預覽。

