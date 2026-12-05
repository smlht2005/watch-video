# 知識點

## 已確認

## 候選

### 好的提示詞多半就是好的任務說明（brief）
- 出處：第 3 頁
- 引文：「Good prompting is mostly writing a good brief.」
- 說明：作者說，有人只打一行字得到普通答案就怪模型，但模型其實只拿到一行字可用；他建議把任務像交給新進員工一樣寫清楚：目標與原因、背景、完成的樣子、要避免的事、如何自我檢查，並要求 agent 開工前先問最多五個問題，在漏洞還便宜好補時就找出缺口（作者主張，未查證）。
- 標示：作者主張，未查證

### AGENTS.md 是記憶資料夾裡最重要的檔案
- 出處：第 4 頁
- 引文：「The file that matters most is AGENTS.md, because it tells the agent how to use everything else.」
- 說明：作者把「記憶」定義成一個純文字資料夾（me.md、voice.md、facts.md、decisions.md、people/、projects/），由 agent 在每個任務前先讀；其中最重要的是 AGENTS.md，因為它規定 agent 如何使用其他檔案。Claude Code 叫它 CLAUDE.md，許多其他工具用 AGENTS.md（作者主張，未查證）。
- 標示：作者主張，未查證

### 比感覺上更常開新的工作階段，並用交接檔接續
- 出處：第 4 頁
- 引文：「The fix is to start fresh sessions far more often than feels natural」
- 說明：作者說工作階段越長，舊指示、死胡同與工具輸出越堆積，答案越差，這叫 context rot；解法是更常開新的工作階段，前提是新階段能接續上一階段，所以每次結束前請 agent 寫一份不超過一頁的 handoff.md（決定與原因、已完成與剩餘、重要檔案、試過沒用的做法）（作者主張，未查證）。
- 標示：作者主張，未查證

### 技能（skill）是一頁、一項工作、用白話寫的指示
- 出處：第 5 頁
- 引文：「A skill is a one page set of instructions for one job, written in plain English.」
- 說明：作者建議不要從空白頁開始，而是先和 agent 把工作做一次、修正到對，再請它寫成 SKILL.md；最上面的 description 最重要，因為 agent 只憑那一行決定要不要用這個技能；每次出錯就把糾正寫成新的一行，跑五、六次後就像你自己做的一樣（作者主張，未查證）。
- 標示：作者主張，未查證

### 評測用是非題，不用 1 到 5 分量表
- 出處：第 6 頁
- 引文：「I'd use pass or fail and skip the 1 to 5 scale.」
- 說明：作者說評測是對 agent 的測試，給它已知好答案的案例並評分。他建議用通過／失敗的是非題（三到六題，每題來自讀工作階段時看到的失敗），因為「五分裡的三分」沒說該修什麼，且兩個評審對三分的看法很少一致；分數就是通過檢查的百分比（作者主張，未查證）。
- 標示：作者主張，未查證

### 評審要用和做事不同的模型
- 出處：第 6 頁
- 引文：「I'd use a different model for the judge than the one that did the work, because models tend to go easy on their own output.」
- 說明：作者的理由是模型對自己的輸出往往比較寬鬆；他還建議在信任評審前，先手動為十個結果評分、和評審比較，不一致就改寫評分標準。這句話出現在說明如何為評測評分的段落（作者主張，未查證）。
- 標示：作者主張，未查證

### 留幾個調整時不看的案例，檢查技能是真的進步
- 出處：第 6 頁
- 引文：「the held-back cases at the end tell you whether the skill really improved or only learned your examples」
- 說明：作者在介紹讓 agent 自動優化技能的迴圈時說，agent 只能改技能檔、不得碰案例與評分器（否則可能把測試弄簡單）；並留五個調整期間不看的案例，每隔幾週跑一次，檢查技能是真的更會做這項工作，而不只是更擅長你那二十個範例（作者主張，未查證）。
- 標示：作者主張，未查證

### 每一部分都是同一個動作：把腦中的東西寫下來
- 出處：第 11 頁
- 引文：「What strikes me is that every part of this guide is the same move.」
- 說明：在結語，作者總結整份指南的共通點：把原本只存在你腦中的東西（你想要什麼、你知道什麼、怎麼做一項工作、好的標準是什麼）寫下來放在 agent 讀得到的地方；他說這越做越容易，而且檔案比工具活得久；若只做一件事，今天就建立記憶資料夾（作者主張，未查證）。
- 標示：作者主張，未查證
