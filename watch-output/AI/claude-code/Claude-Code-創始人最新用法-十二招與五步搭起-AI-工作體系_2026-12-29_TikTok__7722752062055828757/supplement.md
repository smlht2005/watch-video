# 補充資料

## 影片中的示範指令（逐字）

- 專案工作區：「把這個資料夾裡過去三個月的業務資料全部讀完，幫我梳理出下個月的核心重點和風險清單，缺什麼背景自己先去查，拿不準的關鍵決定再列出來問我。」
- 一年前寫法：「把某個資料夾裡的每個測試都檢查一遍，每個連跑五次，把結果記進文件，再開一個新幫手逐條複查，最後把名單交給我確認，我再告訴你修哪幾個。」
- 今年寫法：「把所有不穩定的測試從根上修好，數據自己去流水線裡找，排查要徹底，以後每個星期自動做一次。」
- 反向訪談：「請圍繞我這個專案的產品原則、設計標準和安全底線，每次只向我提一個關鍵問題，等我答完，自動整理成三份標準原則文件，存進當前專案裡。」
- 雲端班表三行：每天七點巡檢網站與連結；每週一彙整客戶留言成待辦決策表；每月一號核對報價單與說明書。

## 畫面上的原文（逐字）

原推文 6（06:36）：
- Bad prompt: "audit every unit test in tests/unit/ and run them 5 times to find flaky tests. record results in results.txt. then start a new agent to check each result. then give me the list so I can confirm and tell you which tests to fix."
- Good prompt: "fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly."

原推文 8（09:42）：三個檔名 `docs/PRODUCT.md`、`docs/DESIGN.md`、`docs/SECURITY.md`；"Threat models are especially useful, since without them, Claude can assume the worst and be overly conservative."

原推文 4（11:12）："create a skill called \"verify\" with instructions. Put the skill in the relevant .claude/skills/ folder. You can have as many of these as you want in your codebase, and they can even nest."

畫面上的 `.claude/skills/verify/SKILL.md` 開頭：

```
---
name: verify
description: "Check a change to the Claude Code CLI by running the built CLI and trying to break it. Use before shipping any change to what the CLI does, but not for docs or tests alone."
user-invocable: true
---

Run everything from apps/cli.
```

## 整理者查核（2026-12-29）

原串：[Boris Cherny 2026-12-23](https://x.com/bcherny/status/2135821781680509089)（未直接開啟 X，內容依[粉絲整理站](https://howborisusesclaudecode.com/)與[第三方文章](https://www.testmuai.com/blog/boris-cherny-claude-code/)，兩者條號一致）。

- 12 條順序：1 Projects／Tag、2 雲端、3 自動放行、4 自我驗收、5 例行任務、6 講要什麼、7 接工具、8 原則文件、9 自動審查、10 持續優化、11 講解影片與互動圖、12 派看似太難的事。影片重新分成五類。
- [權限模式官方文件](https://code.claude.com/docs/en/permission-modes)：分類模型在動作前審查，但原文寫明 "Auto mode reduces permission prompts but does not guarantee safety."，敏感操作仍要人工檢視；deny 規則在所有模式都有效。影片「真有風險的當場攔下」講得太滿。
- 影片「越用越懂你的邊界」：文件描述的是權限規則與對話中講明的界線；未看到「自行學習」的說明。
- 預設放行包含安裝鎖檔內的相依套件，以及推送到目前儲存庫的任何分支（部署用名稱的分支除外，所以可能含 main）；要人工把關就加 ask 規則。deny 規則擋不住所有外傳或付款途徑，開之前要實測。
- 雲端排程（官方文件）：已連接的 connectors 預設帶入，執行中可寫入，建立時不能選權限模式。建排程時移除不需要的連接器；指令裡寫「只讀」不是技術保證。
- [排程任務官方文件](https://code.claude.com/docs/en/routines)：雲端排程標研究預覽；Pro 以上方案；用量與一般工作階段共用；每帳號每小時 100 次上限。
- 未查證：300 萬瀏覽、7 萬收藏、「不額外收費」、講者贈送的 Skill 內容。
- 講者提供的 Skill 是第三方檔案，安裝前先讀內容。
