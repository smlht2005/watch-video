---
title: "如何把 AI Agent 用到極致：七部分實戰指南（Greg Isenberg）"
type: article-note
source: "https://x.com/gregisenberg/status/2128546860163879229"
platform: "X"
video_id: "2128546860163879229"
uploader: "Greg Isenberg（@gregisenberg）"
category: "AI/Agent"
date: "2026-12-05"
status: reviewed
origin_folder: "watch-output/AI/Agent/如何把-AI-Agent-用到極致-七部分實戰指南-Greg-Isenberg_2026-12-05_X__2128546860163879229"
generated_by: watch-archive
aliases:
  - "如何把 AI Agent 用到極致：七部分實戰指南（Greg Isenberg）"
  - "How to get dangerously good with AI agents (Claude, Grok Bot, Gemini etc)"
tags:
  - "watch-archive"
  - "AI/Agent"
  - "AI-Agent"
  - "Claude-Code"
  - "Grok-Bot"
  - "AGENTS-md"
  - "記憶"
  - "技能-skills"
  - "評測-evals"
  - "品味-taste"
  - "多-agent-並行"
  - "routine-排程"
related:
  - "[[Agent_好的提示詞多半就是好的任務說明（brief）]]"
  - "[[Agent_AGENTS.md 是記憶資料夾裡最重要的檔案]]"
  - "[[Agent_比感覺上更常開新的工作階段，並用交接檔接續]]"
  - "[[Agent_技能（skill）是一頁、一項工作、用白話寫的指示]]"
  - "[[Agent_評測用是非題，不用 1 到 5 分量表]]"
  - "[[Agent_評審要用和做事不同的模型]]"
  - "[[Agent_留幾個調整時不看的案例，檢查技能是真的進步]]"
  - "[[Agent_每一部分都是同一個動作：把腦中的東西寫下來]]"
---

# 如何把 AI Agent 用到極致：七部分實戰指南（Greg Isenberg）

## 思維導圖

- AI Agent 用到極致：七部分
  - 前言與選工具
    - 優勢在模型周圍的設置
    - 本機型 vs 雲端型
    - 一律存成純檔案
  - 1. 任務說明（brief）
    - 目標／背景／完成／避免／檢查
    - 先問最多五個問題
  - 2. 記憶
    - brain 資料夾與 AGENTS.md
    - 結束時更新、每週清理
  - 3. 技能
    - 一頁一工作
    - 先做一次再寫成技能
  - 4. 評測
    - 20 案例、是非題評分
    - 不同模型當評審
    - 自動優化迴圈
  - 5. 品味與主動性
    - taste.md
    - 煩惱清單
  - 6. 多 agent 並行
    - worktree 各自工作
    - 另一模型審查
  - 7. 工具與排程
    - 唯讀連接、先草稿
    - 夜間回顧提出修改
  - 結語
    - 把腦中的東西寫下來

## 圖文對照（畫面 + 逐字稿＋中譯）

### 章節 1：前言：優勢來自模型周圍的設置

![00:00](../../_attachments/2128546860163879229/slide_01.jpg)

**重點：** 作者主張：多數人只用到 AI 一小部分能力；拉開差距的是模型周圍的設置——任務說明（briefs）、記憶、技能、評測、品味。全文七個部分都附可複製的提示詞，圖中五個方塊對應前五部分（作者主張，未查證）。

**標籤：** #設置 #briefs #記憶 #技能 #評測 #品味

The defacto guide for using AI agents and getting more out of 'em. Probably the most important skill to learn right now if you're starting a company, wanting to get hired or want to get a raise.

If you stick around to the end of this article, you'll probably be able to use AI better than 99.9% of people.

Most people use AI every day and still get a fraction of what it can do. They open a chat, type a question, get a decent answer and move on.

The people getting a real edge are using the same models but  what they have is a setup around the model: a way of briefing it, a memory it can read, written instructions for the jobs they repeat, and a way to test whether any of it is working.

What I find strange is how little this gets explained, like you hear that you should build a memory system, write your own skills and run evals, and then nobody shows you how!!

So I wrote the guide I'd want if I were starting from zero. It has seven parts, and each one comes with prompts and files you can copy.

Everyone starts with the same model in the middle. The five boxes under it are the first five parts of this guide, and the last two parts are about running more of it.

**中譯：**

這份指南是使用 AI agent、讓它們發揮更大價值的權威教學。如果你正在創業、想被錄用或想加薪，這大概是現在最重要的技能。

如果你讀到文末，你大概就能比 99.9% 的人更會用 AI。

多數人每天都在用 AI，卻只發揮了它一小部分能力。他們開啟對話、打一個問題、得到還不錯的答案，然後就繼續做別的事。

真正拉開差距的人用的是同樣的模型，但他們在模型周圍建了一套設置：交辦任務的方式、模型能讀取的記憶、針對重複工作寫好的指示，以及檢驗這一切是否有效的方法。

我覺得奇怪的是，這些很少有人講清楚：你聽說要建立記憶系統、寫自己的技能、跑評測，然後卻沒有人教你怎麼做！！

所以我寫了這份「如果我從零開始，我會想要的指南」。共有七個部分，每一部分都附有可以直接複製的提示詞和檔案。

每個人都從中間同一個模型出發。下面的五個方塊是本指南的前五個部分，最後兩個部分講的是如何同時運行更多 agent。

### 章節 2：先選 agent 住在哪：本機型或雲端型

**重點：** 兩種工具：本機型（Claude Code、Codex、自架開源如 Hermes Agent、OpenClaw）在電腦資料夾運行，可用 git；雲端型（作者偏好 Grok Bot）闔上筆電仍運作，每個 bot 有自己的記憶、技能共用。不必在此糾結，無論選哪個都把記憶、技能、評測存成純檔案。

**標籤：** #本機型 #雲端型 #Grok Bot

First, pick where your agents live

There are 2 kinds of agent tools (this guide works with either).

The first kind runs on your own computer inside a folder of files. Claude Code and Codex work this way, and so do open source options you host yourself, like Hermes Agent and OpenClaw. You see every file, you can keep it all in git, and you can point different models at the same folder. Most of the examples in this guide are written for this kind.

The second kind runs in the cloud and stays on when your laptop is closed. Grok Bot is the one most people are talking about right now (and is my personal fav!!). You give each bot a role and it keeps its own memory, the bots work on a cloud computer, and you can put several of them in a group chat where they hand work to each other.

If you go the Grok Bot route, the parts of this guide map over cleanly. The rules I put in AGENTS.md go in the bot's description. The memory folder becomes the bot's memory, and it's worth knowing that each bot keeps its own memory while skills are shared across all of your bots. That means facts about you and the business have to be given to every bot that needs them, or kept in a shared file they all read. A schedule is called a routine. And the parallel setup in part six becomes a group chat, with one bot that routes the work and one whose only job is to check it.

I wouldn't spend long on this decision. I'd pick the one you'll open every day, and if you're not technical, a cloud bot is the easier place to start. Whichever you choose, I'd still keep a copy of your memory, skills and evals as plain files, so you can move when something better comes along.

**中譯：**

首先，選定你的 agent 住在哪裡

agent 工具有兩種（本指南兩種都適用）。

第一種在你自己的電腦上、在一個檔案資料夾裡運行。Claude Code 和 Codex 就是這樣，自己架設的開源選項（如 Hermes Agent 與 OpenClaw）也是。你看得到每個檔案，可以全部放進 git，也能讓不同模型指向同一個資料夾。本指南大多數範例是為這一種寫的。

第二種在雲端運行，即使你闔上筆電也持續運作。Grok Bot 是目前最多人談論的一個（也是我個人的最愛！！）。你給每個 bot 一個角色，它有自己的記憶，bot 們在雲端電腦上工作，你也可以把幾個 bot 放進群組聊天，讓它們互相交接工作。

如果你走 Grok Bot 路線，本指南的各部分可以乾淨地對應過去。我放在 AGENTS.md 的規則，放進 bot 的描述；記憶資料夾變成 bot 的記憶，要知道的是每個 bot 各自保有記憶，而技能是在你所有 bot 之間共用的。這表示關於你與公司的事實，必須提供給每個需要的 bot，或放在一個大家都讀的共用檔案。排程叫做 routine（例行任務）。第六部分的平行設置則變成群組聊天，其中一個 bot 負責分派工作，另一個 bot 唯一的工作是檢查。

我不會在這個決定上花太久。我會選你每天都會打開的那一個；如果你不懂技術，雲端 bot 是較容易的起點。不論選哪個，我仍會把記憶、技能和評測保存為純檔案，這樣有更好的東西出現時你才能搬家。

### 章節 3：1. 像對新進員工一樣寫任務說明（brief）

**重點：** 好的提示詞多半就是好的任務說明：目標、背景、完成的樣子、避免、自我檢查，最後要求 agent 先問最多五個問題。補充習慣：口述、把試過沒用的放進「避免」、刻意要求它反對、結果不好就修說明再重跑、存下每份說明。

**標籤：** #brief #提問 #口述

1. Brief it like a new hire

Good prompting is mostly writing a good brief. When someone types one line and gets an average answer, they usually blame the model, but the model only had one line to work with.

Think about how you'd hand a project to a smart person on their first day. You'd tell them what you want and why it matters, what finished looks like, and what to stay away from. An agent needs the same things, and it helps to write them down the same way every time.

- Goal: [what I want, and why it matters]
- Context: [who this is for, what already exists, files to read first]
- Done looks like: [the exact output, the format, the length]
- Avoid: [mistakes I've seen before, things I don't want]
- Check your work: [how to test it before you show me]
- Before you start, ask me up to five questions about anything unclear.

The last line of that brief does more work than the rest of it. When the agent asks you questions before it starts, it finds the holes in your thinking while they're still cheap to fix.

Here's what the template looks like filled in for a real task.

- Goal: Write the November investor update. Two investors are deciding on the bridge round this month, so it needs to be clear and accurate.
- Context: Read brain/projects/fundraise.md and the last three updates in updates/. The numbers are in metrics/november.csv.
- Done looks like: One email under 300 words. Numbers first, then two wins, one problem and one ask.
- Avoid: Adjectives about growth. Any number that isn't in the CSV. The "exciting month" opening I rejected last time.
- Check your work: Every number matches the CSV. Then read it once as a skeptical investor and tell me what they'd push back on.
- Before you start, ask me up to five questions about anything unclear.

For anything big, I'd also ask for a plan and approve it before any work begins. And when you care about style, show it one example you love and one you can't stand, because examples teach faster than adjectives do.

If you're not sure a brief is clear enough, imagine handing it to a smart intern who has no other context. If they could do the job from that page alone, an agent can too.

There are a few things I'd add once the template feels natural.

I'd dictate briefs instead of typing them. Most people write one line when they type and talk for two minutes when they speak, and those two minutes hold the context the agent was missing. The brief can come out messy, because you can ask the agent to sort what you said into the template and show it back to you.

The most useful thing to put under Avoid is whatever you already tried that didn't work. It saves the agent from handing you the same idea you rejected last week.

Agents also agree with you by default, so I'd ask for disagreement on purpose. After it shows you the plan, ask what it would do differently if the project were its own, and what you're missing. The answer is often better than the plan.

When a result misses, it's tempting to fix the output by hand and move on. I'd go back and fix the brief, then run it again. It takes a few more minutes, and the improved brief is still there the next time you need it.

I'd save every brief in a folder as well. The ones you keep reusing are telling you which skills to write, and we'll get to those in part three.

**中譯：**

1. 像對待新進員工一樣交辦任務

好的提示詞多半就是寫一份好的任務說明（brief）。有人只打一行字、得到普通答案時，通常會怪模型，但模型其實只拿到一行字可以用。

想想你在新人第一天會怎麼把專案交給一個聰明人：你會告訴他你要什麼、為什麼重要、完成長什麼樣子，以及什麼不要碰。agent 需要同樣的東西，而且每次都用同樣方式寫下來會有幫助。

【範本】目標：[我要什麼，以及為什麼重要]；背景：[這是給誰的、已經有什麼、要先讀哪些檔案]；完成的樣子：[確切的產出、格式、長度]；避免：[我以前見過的錯誤、我不想要的東西]；自我檢查：[在給我看之前如何測試]；開始之前，針對任何不清楚的地方問我最多五個問題。

這份任務說明的最後一行，作用比其他全部加起來還大。當 agent 在開始前先問你問題，它會在漏洞還便宜好補的時候，就找出你思考中的缺口。

這是把範本套用在真實任務上的樣子。

【範例】目標：寫十一月的投資人更新。本月有兩位投資人要決定過橋輪，所以必須清楚且準確。背景：讀 brain/projects/fundraise.md 和 updates/ 裡最近三份更新。數字在 metrics/november.csv。完成的樣子：一封 300 字內的電子郵件。先講數字，再講兩個好消息、一個問題、一個請求。避免：形容成長的形容詞；任何不在 CSV 裡的數字；上次我否決的「令人興奮的一個月」開場。自我檢查：每個數字都與 CSV 相符。然後以懷疑的投資人角度讀一遍，告訴我他們會質疑什麼。開始之前，針對任何不清楚的地方問我最多五個問題。

遇到大型任務，我還會要求先給計畫、核准後才開始工作。而且當你在意風格時，給它一個你愛的範例和一個你受不了的範例，因為範例比形容詞教得更快。

如果你不確定任務說明夠不夠清楚，就想像把它交給一個沒有其他背景的聰明實習生。如果對方光靠那一頁就能完成工作，agent 也可以。

當範本用順手之後，我還會再加幾件事。

我會用口述而不是打字來寫任務說明。多數人打字時只寫一行，開口講卻能講兩分鐘，而那兩分鐘裡就有 agent 缺少的背景。說明可以講得很亂，因為你可以請 agent 把你說的內容整理進範本再給你看。

「避免」欄最有用的內容，是你已經試過但沒用的東西。這樣可以避免 agent 又把你上週否決的點子再給你一次。

agent 預設也會同意你，所以我會刻意要求它反對。在它給你計畫之後，問它如果這個專案是它自己的，它會怎麼做不同，以及你漏掉了什麼。這個答案常常比計畫本身更好。

結果不如預期時，很容易手動修正輸出就算了。我會回頭修正任務說明，然後重跑一次。這要多花幾分鐘，但改進後的說明會留著，下次需要時還在。

我也會把每份任務說明存進一個資料夾。你一再重複使用的那些，就是在告訴你該寫哪些技能，我們在第三部分會談到。

### 章節 4：2. 給它記憶：brain 資料夾與 AGENTS.md

**重點：** 記憶就是一個純文字資料夾（AGENTS.md、me.md、voice.md、facts.md、decisions.md、people/、projects/），agent 每次先讀。最重要的是 AGENTS.md；用口述與訪談填滿、結束任務時要求更新；每檔約一頁、每週清理；用 handoff.md 與 subagent 避免 context rot。

**標籤：** #AGENTS.md #context rot #handoff

2. Give it a memory

Without a memory, every session starts from zero and you spend a surprising part of your day explaining yourself again. A memory system sounds complicated, but it's a folder of plain text files that your agent reads before it does anything.

You can start with a handful of files.

- brain/
- AGENTS.md: the rules (read these files first, never overwrite, always add the date)
- me.md: who I am, how I make decisions, what I care about
- voice.md: how I write, with examples I love and examples I hate
- facts.md: true things about me and the company that agents may say
- decisions.md: what I decided, when, and why
- people/: one page per person I work with
- projects/: one page per project (the goal, the status, what we've tried)

The file that matters most is AGENTS.md, because it tells the agent how to use everything else. Most agent tools look for a file like this at the start of every session. Claude Code calls it CLAUDE.md and many others use AGENTS.md, so check which name yours expects.

- Before any task, read me.md, voice.md and facts.md.
- If the task names a person or a project, read their page too.
- Never delete anything in this folder. Add new facts with today's date.
- If two files disagree, tell me and ask which one is right.
- If you're unsure whether something is true, ask me instead of guessing.

I'd keep the folder in git so every change has a history, and you can open it in Obsidian if you like reading it as notes.

The quickest way to fill it is to talk. Spend twenty minutes answering questions out loud about yourself and your business, and have the agent sort what you said into the right files.

If you don't know where to begin, let the agent run the conversation.

- Interview me so you can fill in me.md, voice.md and facts.md.
- Ask one question at a time and wait for my answer.
- Start with what the business does and who it's for, then how I make decisions, then what I never want said about us.
- Stop after 25 questions and write the files.

You also have years of material sitting around that already describes you. I'd point the agent at my sent emails and ask it to write voice.md from them, quoting real sentences as the examples. Call transcripts, old proposals and past posts work the same way.

After that, the folder has to keep growing or it goes stale, so I'd end every task with the same request.

- Before you finish, update the brain. What did you learn about me, this project or this person that you'd want to know next time? Add it to the right file with today's date. If something in there is now wrong, fix it and say what changed.

You'll know it's working when you stop repeating yourself. If you ever have to tell an agent the same thing twice, that's a sign something is missing from the folder.

Two habits keep the folder healthy over time. The first is keeping each file to about a page. The agent reads these files on every task, and the longer a file gets, the more likely it is that something in it gets missed. When one runs past a page, I'd split it in two.

The second is a weekly cleanup, because facts go out of date and files start to disagree with each other.

- Read every file in brain/. List anything that looks out of date, anything two files disagree about, and anything that's written down twice.
- Ask me about each one before you change it.

I'd also add a file called inbox.md for thoughts that come up during the day. You talk into it whenever something occurs to you, and at the end of the day the agent sorts the new lines into the right files.

Memory matters inside a single session too. The longer a session runs, the more old instructions, dead ends and tool output pile up in it, and the answers get worse. People call this context rot. The fix is to start fresh sessions far more often than feels natural, and that only works if the new session can pick up where the last one stopped.

- We're going to continue this in a new session. Write handoff.md with:
- - what we decided, and why
- - what's finished and what's left
- - the files that matter
- - what we tried that didn't work
- Keep it under one page.

I'd use one session per task, and open a new one whenever the agent starts repeating itself or forgetting something you told it earlier. For research in the middle of a task, I'd ask the agent to send a subagent to do the reading and come back with a short report. Everything it read stays out of your main session, and only the summary comes back.

**中譯：**

2. 給它記憶

沒有記憶，每次對話都從零開始，你一天裡會花上驚人的時間重新解釋自己。記憶系統聽起來很複雜，其實就是一個純文字檔案資料夾，由你的 agent 在做任何事之前先讀。

你可以從幾個檔案開始。

【資料夾結構】brain/：AGENTS.md：規則（先讀這些檔案、絕不覆寫、一律加上日期）；me.md：我是誰、我如何做決定、我在意什麼；voice.md：我怎麼寫作，附上我喜歡和討厭的範例；facts.md：關於我和公司、agent 可以說的真實資訊；decisions.md：我決定了什麼、何時、為什麼；people/：每位共事的人一頁；projects/：每個專案一頁（目標、狀態、試過什麼）。

最重要的檔案是 AGENTS.md，因為它告訴 agent 如何使用其他所有檔案。多數 agent 工具在每次工作階段開始時都會找這樣的檔案。Claude Code 叫它 CLAUDE.md，許多其他工具用 AGENTS.md，所以請確認你的工具預期哪個名稱。

【AGENTS.md 範例】任何任務之前，先讀 me.md、voice.md 和 facts.md。如果任務提到某個人或專案，也讀他們的頁面。絕不刪除這個資料夾裡的任何東西。新增事實時加上今天的日期。如果兩個檔案互相矛盾，告訴我並問我哪個才對。如果你不確定某件事是否為真，問我而不是猜。

我會把這個資料夾放進 git，讓每次變更都有歷史紀錄；如果你喜歡像筆記一樣閱讀，也可以用 Obsidian 開啟。

填滿它最快的方法是開口講。花二十分鐘大聲回答關於你自己和你事業的問題，然後讓 agent 把你說的內容整理進正確的檔案。

如果你不知道從哪開始，就讓 agent 主持這場對話。

【訪談提示詞】訪問我，好填寫 me.md、voice.md 和 facts.md。一次問一個問題，等我回答。先從公司做什麼、為誰而做開始，接著是我如何做決定，再來是我絕對不要別人對我們說的話。問滿 25 個問題後停止，然後寫入檔案。

你手邊還有多年已經在描述你的素材。我會讓 agent 讀我寄出的電子郵件，並請它從中寫出 voice.md，引用真實句子作為範例。通話逐字稿、舊提案和過去的貼文也是同樣的用法。

之後，這個資料夾必須持續成長，否則就會過時，所以我會在每個任務結束時都提出同一個要求。

【收尾提示詞】結束之前，更新 brain。關於我、這個專案或這個人，你學到了什麼是下次想知道的？用今天的日期把它加進正確的檔案。如果裡面有什麼現在是錯的，修正它並說明改了什麼。

當你不再重複自己的話，你就知道它有在運作。如果你得對 agent 說同一件事兩次，就表示資料夾裡缺了什麼。

有兩個習慣能讓資料夾長期保持健康。第一個是每個檔案控制在大約一頁。agent 每個任務都會讀這些檔案，檔案越長，其中某些內容被漏掉的可能性就越高。當某個檔案超過一頁，我會把它拆成兩個。

第二個是每週清理，因為事實會過時，檔案之間也會開始互相矛盾。

【每週清理提示詞】讀 brain/ 裡的每個檔案。列出任何看起來過時的內容、任何兩個檔案不一致的地方，以及任何重複寫了兩次的內容。更改任何一項之前都要先問我。

我還會新增一個叫 inbox.md 的檔案，放一天中冒出的想法。你有想法時就對著它講，到了一天結束，agent 會把新的幾行整理進正確的檔案。

記憶在單一工作階段內也很重要。工作階段越長，舊指示、死胡同和工具輸出就越堆積，答案就越差。大家稱這種現象為 context rot（上下文腐爛）。解法是比感覺上自然的頻率更常開新的工作階段，而這只有在新工作階段能接續上一個停下的地方時才行得通。

【交接提示詞】我們要在新的工作階段繼續這件事。寫一份 handoff.md，內容包括：我們決定了什麼與原因；已完成什麼與還剩什麼；重要的檔案；我們試過但沒用的做法。控制在一頁以內。

我會一個任務用一個工作階段，每當 agent 開始重複自己或忘記你先前說過的事，就開新的。至於任務中途的研究，我會請 agent 派出一個 subagent 去閱讀並帶回一份簡短報告。它讀過的一切都留在你的主工作階段之外，只有摘要回來。

### 章節 5：3. 寫自己的技能（skills）

**重點：** 技能是一頁、一項工作的白話指示。作法：先和 agent 做一次、修正到對，再請它寫成 SKILL.md；description 最重要；錯誤會變成新的一行；一技能一工作、說明完成的樣子、寫出理由；用全新工作階段驗證技能是否完成。

**標籤：** #SKILL.md #description #驗證

3. Write your own skills

A skill is a one page set of instructions for one job, written in plain English. If you can explain a task to a coworker, you can write one.

I wouldn't start from a blank page, though. It's much easier to do the job once with your agent, correct it until the result is right, and then ask it to write down what it learned.

- Turn what we just did into a skill. Include:
- - when to use it
- - the steps, in order
- - the checks to run before calling it finished
- - every mistake I corrected you on today
- Keep it to one page and save it as skills/[name]/SKILL.md.

Here's roughly what comes back, using a weekly team update as the example.

- （檔頭分隔線）
- name: weekly-update
- description: Write the weekly team update. Use when I ask for "the weekly update" or "Friday's update".
- （檔頭分隔線）
- 1. Read projects/ for anything that changed this week.
- 2. Pull the numbers from metrics/this-week.csv. Never estimate a number, because people forward this email.
- 3. Write it in this order: numbers, wins, problems, what I need.
- 4. Keep it under 250 words and follow voice.md.
- Before you finish:
- - Every number matches the CSV.
- - No sentence starts with "Excited to share".
- Mistakes to avoid:
- - Nov 14: listed a deal as closed when it was only verbal. Count signed deals only.
- - Nov 21: used last week's CSV. Check the date on the file first.

The description at the top deserves the most care. The agent decides whether to use a skill from that line alone, so I'd write it with the phrases you say out loud when you ask for the job.

The first version will get things wrong, and that's fine. Each time it does, you correct it and the correction becomes a new line in the file. After five or six runs it does the job the way you would.

A good first skill is the weekly task you like least, since you'll feel the difference right away. From there I'd add the task you do every day and the task only you know how to do.

It helps to keep each skill to a single job, because a skill that writes the weekly update and also sends invoices tends to do both badly. It also helps if every skill says what finished looks like, so the agent knows when to stop.

A skill can also be a folder, and the extra files are often what make it good. Three examples of output you loved will teach the agent more than another paragraph of rules, and a template or a short script can sit in there too.

I'd write the reasons into the steps as well. "Never estimate a number" is a rule the agent can follow. "Never estimate a number, because people forward this email" lets it make a good call in a situation you didn't think of.

To find out whether a skill is finished, open a fresh session that has none of your earlier conversation and ask for the job. If it comes back right with only the skill to go on, it's ready. If you find yourself adding context in the chat, that context belongs in the file.

It's also worth reading skills that other people have published. I wouldn't copy what they say, since their job is different from yours, but you can learn a lot from how they lay a skill out.

**中譯：**

3. 寫你自己的技能

技能（skill）是針對一項工作、用白話寫的一頁指示。如果你能向同事解釋一項任務，你就能寫出一個技能。

不過我不會從空白頁開始。比較容易的做法是和你的 agent 一起把工作做一次，修正到結果正確，然後請它把學到的寫下來。

【轉成技能的提示詞】把我們剛剛做的事變成一個技能。包含：何時使用；依序的步驟；宣告完成前要執行的檢查；今天我糾正過你的每一個錯誤。控制在一頁，並存成 skills/[名稱]/SKILL.md。

以每週團隊更新為例，大致會得到這樣的內容。

【技能檔範例】name: weekly-update；description: 撰寫每週團隊更新。當我要求「每週更新」或「週五的更新」時使用。步驟：1. 讀 projects/ 裡本週有變動的內容。2. 從 metrics/this-week.csv 取數字。絕不估算數字，因為大家會轉寄這封信。3. 依序寫：數字、好消息、問題、我需要什麼。4. 控制在 250 字內並遵循 voice.md。完成前：每個數字都與 CSV 相符；沒有句子以「很高興與大家分享」開頭。要避免的錯誤：11 月 14 日：把只是口頭承諾的交易列為已成交，只計算已簽約的交易；11 月 21 日：用了上週的 CSV，先檢查檔案日期。

最上面的 description 最值得用心寫。agent 光憑那一行就決定要不要用某個技能，所以我會用你請它做這件事時會大聲說出口的詞句來寫。

第一版會出錯，這沒關係。每次出錯，你就糾正它，而糾正的內容就成為檔案裡新的一行。跑五、六次之後，它就會像你一樣把工作做好。

好的第一個技能是你最不喜歡的每週任務，因為你會立刻感受到差別。接著我會加上你每天做的任務，以及只有你知道怎麼做的任務。

每個技能只做一件事會有幫助，因為一個既寫每週更新又寄發票的技能，往往兩樣都做不好。每個技能都說明「完成的樣子」也有幫助，這樣 agent 才知道何時停下來。

技能也可以是一個資料夾，而額外的檔案往往是讓它變好的原因。三個你喜歡的輸出範例，比再多寫一段規則更能教會 agent；範本或簡短的腳本也可以放在裡面。

我也會把理由寫進步驟裡。「絕不估算數字」是 agent 可以遵循的規則；「絕不估算數字，因為大家會轉寄這封信」則讓它在你沒想到的情況下也能做出好的判斷。

要知道一個技能是否完成，開一個沒有你先前任何對話的全新工作階段，然後請它做這項工作。如果只靠技能就做對了，它就準備好了。如果你發現自己在聊天中補充背景，那些背景就該寫進檔案。

閱讀別人發布的技能也值得做。我不會照抄他們寫的內容，因為他們的工作和你的不同，但你可以從他們如何編排技能學到很多。

### 章節 6：4. 用評測（evals）測試，並讓 agent 自動優化技能

![01:51](../../_attachments/2128546860163879229/slide_06.jpg)

**重點：** 評測是對 agent 的測試：先讀最近 30 次紀錄、收集約 20 個真實案例（三分之一要難）、用是非題評分、評審用不同模型、先和人工評分校準；每案跑三次、記錄成本與時間、留 5 個不看的案例；最後讓 agent 在只改技能檔的迴圈裡自動優化（圖：通過率上升才保留）。

**標籤：** #evals #評審模型 #通過率 #自動迴圈

4. Test it with evals

This is the part that matters most, and it's also the part people skip because the word sounds technical.

An eval is a test for your agent. You give it a job where you already know what a great answer looks like, and you score what comes back. Then you change one thing about your setup, run the test again, and keep the change only if the score went up.

Most of us skip this and judge our agents by feel. We run a prompt, the answer seems fine, and we move on. That works until you change something and can't tell whether you made things better or worse.

You can build your first eval in an afternoon, and I'd build it around a single skill.

Before you write a single test, read what your agent has been doing. Open the last thirty times it ran that job and look at the whole session, including the steps it took along the way. For each one, write pass or fail and a line about what went wrong.

This is the least glamorous step, and the people who are best at evals will tell you it's the most important one. After thirty sessions you'll see the same four or five failures repeating, and those failures tell you what your test has to catch.

Start by collecting about twenty real cases from work you've already done, like emails you answered, bugs you fixed or posts that performed well. For each one, save the input and what a great result looked like.

Each case can be a small folder.

- evals/weekly-update/cases/2026-10-17/
- input.md: what I asked for, plus the files it needed
- great.md: the version I ended up sending
- notes.md: why this one was good

I'd make sure at least a third of the cases are hard ones, including a few where the agent got it wrong in the past. If every case is easy, everything passes and you learn nothing.

Next you need a way to grade the results. Some checks are simple enough for a script, such as length, required facts or whether the code passes its tests. For everything else you can use a second model as the judge.

- You are grading [type of work].
- Here is the input, the output, and an example of a great answer.
- Answer each question with PASS or FAIL and one sentence of reasoning:
- 1. Is every fact and number correct?
- 2. Does it follow voice.md?
- 3. Does it avoid [the failure I see most often]?
- 4. Would I send this without editing it?
- Be strict. If you're unsure, it's a FAIL.

I'd use pass or fail and skip the 1 to 5 scale. A three out of five doesn't tell you what to fix, and two judges rarely agree on what a three means. Somewhere between three and six yes-or-no questions works well, and each one should come from a failure you saw when you read the sessions. The score for a run is the percentage of checks that passed.

I'd use a different model for the judge than the one that did the work, because models tend to go easy on their own output.

Before you trust the judge, check it against yourself. Grade ten results by hand and compare your scores with the judge's. Where the two of you disagree, rewrite the rubric until you mostly match.

There's a second way to grade that works well for writing and design. You hand the judge the old output and the new output without saying which is which, and you ask which one is better and why. Picking between two things is easier than scoring one, for models and for people.

With the cases and the grader in place, one prompt can run the whole thing.

- Run the [name] skill on every case in evals/[name]/cases.
- Grade each result with evals/[name]/grader.md, using a different model.
- Write a table of scores to evals/[name]/results/[today].md.
- List the three worst cases and explain why each one failed.
- Then suggest one change to the skill that would fix the most failures.

From there the routine is simple. You change one thing in the skill, run it again, and keep the change if the score goes up. When the agent gets something wrong in real work, you add that example to the cases so it gets caught next time. Once it's running smoothly, you can schedule it to run every night.

A few details make the numbers easier to trust. Agents don't give the same answer twice, so I'd run each case three times and look at the spread. A skill that passes on one run and fails on the next has a problem that an average would hide.

I'd write down the cost and the time next to every score. A change that lifts the score a little and doubles the bill may not be worth keeping.

And I'd set aside five cases that you never look at while you're tuning. Every few weeks you run them to check that the skill got better at the job, and didn't only get better at your twenty examples.

The same test is also good at telling you what to delete. Setups collect extra steps over time, like a second review pass or a long rules file someone added months ago. If you run the eval with a step turned on and then turned off, you find out quickly whether it's earning its place.

And when a new model comes out, you can rerun the test and see for yourself whether it's better for your work.

Once you trust the test, you can hand the whole loop to the agent. This is the step that changes how the work feels, because the skill keeps getting better without you in the chair. The pattern got popular after Andrej Karpathy used it to let an agent improve a model's training code, and it works just as well on a skill file.

The setup is narrow on purpose. The agent may edit one file, which is the skill. It has one number to improve, which is the pass rate. It makes one change at a time, runs the eval, keeps the change if the number went up and undoes it if it didn't.

The agent goes around this loop without you, and the only thing it's allowed to change is the skill.

- Your job is to improve skills/weekly-update/SKILL.md.
- That is the only file you may edit. Never touch the cases or the grader.
- Repeat this up to 20 times:
- 1. Run the eval and record the pass rate.
- 2. Read the failures and pick the most common one.
- 3. Make one small change to the skill that should fix it.
- 4. Run the eval again. If the pass rate went up, commit the change. If it didn't, undo it.
- 5. Add a line to evals/weekly-update/log.md saying what you tried and what happened.
- Stop early if the pass rate reaches 95 percent. Then run the five held-back cases once and report the result.

I'd start it before I leave for the day and read the log the next morning. Two rules in that prompt keep it honest. If the agent can edit the cases or the grader, it may make the test easier when it should be making the skill better, so those stay locked. And the held-back cases at the end tell you whether the skill really improved or only learned your examples.

**中譯：**

4. 用評測（evals）測試它

這是最重要的部分，也是人們跳過的部分，因為這個詞聽起來很技術。

評測就是對你的 agent 的測試。你給它一項你已經知道好答案長什麼樣子的工作，然後為它的回傳結果評分。接著你改動設置中的一件事、再跑一次測試，只有分數上升時才保留這個改動。

我們多數人都跳過這步，憑感覺評斷 agent。我們跑一個提示詞，答案看起來還行，就繼續往前。這在你改動某些東西之前都行得通，一旦改了，就分不出是變好還是變差。

你可以在一個下午建出第一個評測，我會把它建立在單一技能上。

在寫任何一個測試之前，先讀你的 agent 一直在做什麼。打開它最近三十次執行該工作的紀錄，看完整的工作階段，包括它途中的每一步。對每一次，寫下通過或失敗，以及一行說明哪裡出了問題。

這是最不起眼的一步，而最擅長評測的人會告訴你這是最重要的一步。看完三十個工作階段後，你會看到同樣的四、五種失敗一再出現，而這些失敗就告訴你測試必須抓出什麼。

先從你已經做過的工作中收集大約二十個真實案例，像是你回覆過的電子郵件、修好的 bug，或表現好的貼文。每一個案例都存下輸入，以及好的結果長什麼樣子。

每個案例可以是一個小資料夾。

【案例資料夾】evals/weekly-update/cases/2026-10-17/：input.md：我提出的要求，加上所需的檔案；great.md：我最後實際寄出的版本；notes.md：為什麼這份很好。

我會確保至少三分之一的案例是困難的，包括幾個 agent 過去做錯的案例。如果每個案例都很簡單，一切都會通過，你什麼也學不到。

接下來你需要一個為結果評分的方法。有些檢查簡單到可以用腳本，例如長度、必要事實，或程式碼是否通過測試。其他的一切都可以用第二個模型當評審。

【評審提示詞】你正在為[工作類型]評分。這是輸入、輸出，以及一個好答案的範例。請對每個問題回答 PASS 或 FAIL，並附一句理由：1. 每個事實與數字都正確嗎？2. 有遵循 voice.md 嗎？3. 有避開[我最常見到的失敗]嗎？4. 我會不經編輯就寄出這個嗎？要嚴格。如果不確定，就是 FAIL。

我會用通過或失敗，不用 1 到 5 分的量表。五分裡的三分並不能告訴你該修什麼，而且兩個評審很少對「三分」的意思看法一致。三到六個是非題效果不錯，每一題都應來自你讀工作階段時看到的失敗。一次執行的分數就是通過檢查的百分比。

我會用和做事的模型不同的模型當評審，因為模型往往對自己的輸出比較寬鬆。

在信任評審之前，先用你自己來驗證它。手動為十個結果評分，並把你的分數和評審的比較。兩者不一致之處，就改寫評分標準，直到大致吻合。

還有第二種評分方式，對寫作和設計效果很好。你把舊輸出和新輸出交給評審、不說哪個是哪個，然後問哪個比較好、為什麼。在兩者之間選擇比為單一個評分更容易，對模型和對人都是如此。

有了案例和評分器，一個提示詞就能跑完整個流程。

【執行評測提示詞】對 evals/[名稱]/cases 裡的每個案例執行 [名稱] 技能。用不同的模型，依 evals/[名稱]/grader.md 為每個結果評分。把分數表寫到 evals/[名稱]/results/[今天].md。列出最差的三個案例並說明各自為何失敗。然後建議對技能做一項改動，能修正最多的失敗。

從這裡開始，流程很簡單。你改動技能中的一件事、再跑一次，分數上升就保留。當 agent 在實際工作中做錯時，你就把那個例子加進案例，下次就會被抓到。一旦運作順暢，你可以排程讓它每晚執行。

有幾個細節讓數字更值得信任。agent 不會兩次給出同樣的答案，所以我會每個案例跑三次並看分布。一個這次通過、下次失敗的技能，有一個平均數會掩蓋的問題。

我會在每個分數旁寫下成本和時間。一個只小幅提升分數卻讓帳單加倍的改動，可能不值得保留。

我還會留五個你在調整期間絕不去看的案例。每隔幾週跑一次，檢查技能是真的更會做這項工作，而不只是更擅長你那二十個範例。

同一個測試也很適合告訴你該刪掉什麼。設置會隨時間累積額外的步驟，像是第二輪審查，或幾個月前有人加的一份很長的規則檔。如果你在開啟某個步驟與關閉它時各跑一次評測，很快就能知道它值不值得留。

而且當新模型發布時，你可以重跑測試，親眼看看它對你的工作是否更好。

一旦你信任這個測試，就可以把整個迴圈交給 agent。這一步會改變工作的感覺，因為技能會在沒有你坐在椅子上的情況下持續變好。這個模式在 Andrej Karpathy 用它讓 agent 改進模型的訓練程式碼之後流行起來，而它用在技能檔上同樣有效。

這個設置刻意設得很窄。agent 只能編輯一個檔案，也就是技能。它只有一個要改進的數字，也就是通過率。它一次只做一個改動、跑評測，數字上升就保留，沒上升就復原。

agent 在沒有你的情況下繞著這個迴圈運行，而它唯一被允許更改的就是技能。

【自動優化迴圈提示詞】你的工作是改進 skills/weekly-update/SKILL.md。那是你唯一可以編輯的檔案。絕不碰案例或評分器。最多重複 20 次：1. 跑評測並記錄通過率。2. 讀失敗案例，挑出最常見的一種。3. 對技能做一個應該能修正它的小改動。4. 再跑一次評測。如果通過率上升，就提交（commit）這個改動；如果沒有，就復原。5. 在 evals/weekly-update/log.md 加一行，說明你試了什麼、結果如何。如果通過率達到 95%，提前停止。然後把保留的五個案例跑一次並回報結果。

我會在下班前啟動它，隔天早上讀紀錄。那個提示詞中有兩條規則能讓它保持誠實。如果 agent 能編輯案例或評分器，它可能在該改進技能的時候把測試弄得更簡單，所以這些保持鎖定。結尾保留的案例則告訴你，技能是真的進步了，還是只學會了你的範例。

### 章節 7：5. 培養品味（taste.md）與主動性（agency）

**重點：** 品味靠拒絕累積：taste.md 列喜歡／討厭的作品、一律要／絕不要，每次否決寫一句原因，並用比較與審查用 agent 協助。主動性：列出工作中讓你煩的事、每週挑最花時間的一項讓 agent 修；拒絕第一個「不行」；預先列出 agent 可自行決定與一律要問的事。

**標籤：** #taste.md #agency #煩惱清單

5. Work on your taste and your agency

When everyone has access to the same models, a lot of the output starts to look alike. What still separates people is whether they can tell great work from average work, and which problems they decide to go after.

Taste is the easier one to work on, because you can write it down.

- taste.md
- Work I love: five examples, with one line each on why
- Work I hate: five examples, with one line each on why
- Always: [things I want in everything]
- Never: [things I cut every time]
- The bar: I'd put my name on this and send it to someone I respect

The file gets good through rejection. Every time you turn something down, write one sentence about why and add it to the file. After a month it holds a few dozen of your real opinions, and your agents read all of them before they start.

Describing your taste from scratch is hard, so I'd let comparisons do the work. Ask the agent for five versions of the same thing, pick the one you'd send, and say in a sentence why the others lost. Those sentences go into the file.

I'd also keep a folder of things other people made that you wish you'd made. A screenshot and one line about what's good in it is enough, and the agent can read the whole folder before it starts.

Once the file has some history, you can ask the agent what it sees.

- Read taste.md and the last 20 things I approved or rejected.
- Tell me what my rules seem to be, including any I haven't written down.
- Show me the evidence for each one.

You'll usually find a rule or two you didn't know you had.

I'd also hand that file to a reviewer agent, so you aren't the only one holding the standard.

- You are my editor. Read taste.md first.
- Review this work against it and give me a verdict: ship, fix, or start over.
- For each thing that misses the bar, quote the line and name the rule it breaks.
- Do not rewrite anything. Just tell me what's wrong.

Agency is harder to put in a file, but you can practice it. The habit I'd start with is keeping a running list of everything that annoys you at work. Whenever something is slow, manual or broken, you add a line. Then once a week you pick the one that cost you the most time and have an agent build a fix that afternoon.

That list matters more than it sounds. Plenty of people have great tools and run out of things to point them at, and someone with forty real annoyances written down doesn't have that problem.

The other habit is refusing the first no. When an agent tells you something can't be done, ask it for three other ways to get there before you accept the answer.

One more thing helps here, which is deciding in advance what an agent may do without asking. I'd keep a short list in AGENTS.md of the decisions it can make alone, like anything that's easy to undo, and the ones that always come to you, like anything that spends money or gets sent to a customer. An agent with no list tends to ask about everything, and that slows you down more than the model ever will.

**中譯：**

5. 培養你的品味與你的主動性（agency）

當每個人都能用同樣的模型，大量輸出就開始看起來雷同。仍然讓人們拉開差距的，是你能不能分辨出色的作品與平庸的作品，以及你決定去解決哪些問題。

品味比較容易下功夫，因為你可以把它寫下來。

【taste.md 範本】我喜歡的作品：五個範例，各用一行說明原因；我討厭的作品：五個範例，各用一行說明原因；一律要：[我希望所有東西都有的]；絕不要：[我每次都會刪掉的]；標準：我願意署名並寄給我尊敬的人。

這個檔案是靠拒絕變好的。每次你否決某樣東西，就寫一句原因加進檔案。一個月後，它會有幾十條你真實的意見，而你的 agent 在開始之前會全部讀過。

從零描述你的品味很難，所以我會讓比較來完成這件事。請 agent 針對同一件事給五個版本，挑出你會寄出的那個，並用一句話說其他的為什麼輸了。這些句子就放進檔案。

我還會保留一個資料夾，放別人做出來、讓你希望是自己做的東西。一張截圖加一行說明它哪裡好就夠了，而 agent 在開始前可以讀完整個資料夾。

當檔案累積了一些歷史，你可以問 agent 它看出了什麼。

【分析品味規則的提示詞】讀 taste.md 和我最近核准或否決的 20 件事。告訴我我的規則似乎是什麼，包括我沒寫下來的。把每一條的證據給我看。

你通常會發現一兩條自己不知道有的規則。

我也會把那個檔案交給一個審查用的 agent，這樣你就不是唯一持有標準的人。

【編輯審查提示詞】你是我的編輯。先讀 taste.md。依它審查這份作品，給我一個結論：上線、修改，或重來。對每個未達標準的地方，引用那一行並指出它違反的規則。不要改寫任何東西。只告訴我哪裡有問題。

agency（主動性）比較難放進檔案，但可以練習。我會先養成的習慣，是持續列出工作中所有讓你煩的事。每當某件事很慢、要手動或壞掉，就加一行。然後每週挑出花你最多時間的那一項，讓 agent 當天下午就做出修正。

這份清單比聽起來更重要。很多人有很棒的工具，卻沒有東西可以對準它們，而寫下四十件真實困擾的人沒有這個問題。

另一個習慣是拒絕第一個「不行」。當 agent 告訴你某件事做不到，在接受答案之前，先請它提出另外三種達成的方法。

這裡還有一件事有幫助，就是事先決定 agent 可以不問就做的事。我會在 AGENTS.md 放一份簡短清單，列出它可以自己決定的事（例如任何容易復原的事），以及一律要交給你的事（例如任何要花錢或要寄給客戶的事）。沒有清單的 agent 往往什麼都問，而那比模型本身更會拖慢你。

### 章節 8：6. 同時運行多個 agent

![03:09](../../_attachments/2128546860163879229/slide_08.jpg)

**重點：** 先寫三份互不依賴的任務說明，各用獨立 git worktree，由另一家模型當審查者，你只讀一份摘要（圖）。建議從二到三個 agent 開始、批次審查、保留 backlog、最強模型用於規劃與審查；先分辨 agent 是在等用量上限還是等你，再決定要不要加訂閱。

**標籤：** #worktree #審查者 #backlog

6. Run more than one agent

By this point your setup knows your business, does the work the way you would, and can show you when it's improving. The natural next step is to run more than one agent at a time.

For a first try, I'd write three briefs for three tasks that don't depend on each other. Each agent gets its own space to work in, which means a separate git worktree if it's code and a separate folder for anything else. A reviewer running on a different lab's model checks each result against your taste file and your evals before you see it. Your part is reading the summary and deciding what to approve, send back or cancel.

The manager hands out the work, a different model checks it, and the only thing that reaches you is one summary.

If you haven't used worktrees before, each one is a separate copy of the project on its own branch, so three agents can edit at once without touching each other's files.

- git worktree add ../myapp-pricing-page -b pricing-page
- git worktree add ../myapp-onboarding -b onboarding
- git worktree add ../myapp-bug-412 -b bug-412

The tasks that work best in parallel are the ones with a clear finish line and an eval behind them. I'd keep the fuzzy, judgment-heavy task for the session you're sitting in.

You can give one agent the job of managing the others.

- Read brain/AGENTS.md and the three briefs in briefs/today/.
- Start one agent per brief, each in its own worktree.
- When an agent finishes, run the matching eval and the taste review.
- Send me one summary: what shipped, what failed, and what needs my decision.
- Do not ask me anything until all three are finished or stuck.

I'd start with two or three agents. Once they're running, the thing that runs short is your own time to review what they made, and you only find your limit by adding one at a time.

Reviewing in batches helps a lot. If you check on agents every time one finishes, you never get to think, so I'd have each one write its progress to a log file and look at everything twice a day.

It also helps to keep a backlog folder of briefs you've already written. Agents finish at odd times, and with a backlog the manager can hand out the next job without waiting for you. A good moment to fill it is the end of the day, by voice, while the work is still in your head.

You don't need your best model on every task either. I'd use the strongest one for planning and review, and a faster, cheaper one for the bulk of the work in between.

Sooner or later you'll hit your usage limit before lunch, and you'll wonder whether to pay for more. The question I'd ask is whether your agents are waiting on the limit or waiting on you. If they're waiting on you, another subscription won't change anything, and better briefs will.

If they really are waiting on the limit, I'd add a plan from a second lab first, so your reviewer is a different model from your builder. After that I'd add more seats of whichever one does most of the work. The top plans run a couple hundred dollars a month each, so stacking a dozen of them is a real bill, and it only pays off when you have that much clearly written work ready to hand out.

Whatever you end up paying for, I'd keep the memory, the skills and the evals in plain files in your own folder. The best model keeps changing, and plain files let you point whichever one is best at everything you've built.

**中譯：**

6. 同時運行多個 agent

到這一步，你的設置已經了解你的事業、用你的方式做事，也能讓你看到它是否在進步。自然的下一步就是同時運行不只一個 agent。

初次嘗試，我會為三個互不依賴的任務寫三份任務說明。每個 agent 有自己的工作空間，如果是程式碼就是獨立的 git worktree，其他的就是獨立的資料夾。由另一家實驗室的模型擔任審查者，在你看到之前，依你的品味檔和評測檢查每個結果。你的部分是讀摘要，並決定要核准、退回還是取消。

管理者分派工作，另一個模型負責檢查，傳到你手上的只有一份摘要。

如果你還沒用過 worktree：每個 worktree 是專案在自己分支上的一份獨立副本，所以三個 agent 可以同時編輯而不會碰到彼此的檔案。

【worktree 指令】git worktree add ../myapp-pricing-page -b pricing-page；git worktree add ../myapp-onboarding -b onboarding；git worktree add ../myapp-bug-412 -b bug-412

最適合平行處理的任務，是有明確終點線、背後有評測支持的任務。我會把模糊、需要大量判斷的任務留給你正坐著處理的那個工作階段。

你可以讓一個 agent 負責管理其他 agent。

【管理者提示詞】讀 brain/AGENTS.md 和 briefs/today/ 裡的三份任務說明。每份說明啟動一個 agent，各在自己的 worktree 裡。每個 agent 完成後，執行對應的評測和品味審查。給我一份摘要：交付了什麼、失敗了什麼、需要我決定什麼。在三個都完成或卡住之前，不要問我任何事。

我會從兩、三個 agent 開始。一旦它們跑起來，不夠用的是你自己審查它們成果的時間，而你只有一次加一個才能找到自己的極限。

批次審查很有幫助。如果每次有一個 agent 完成你就去查看，你永遠沒時間思考，所以我會讓每個 agent 把進度寫進紀錄檔，並一天看兩次全部內容。

保留一個資料夾放你已經寫好的任務說明（backlog）也有幫助。agent 完成的時間參差不齊，有了 backlog，管理者就能不必等你就分派下一件工作。填滿它的好時機是一天結束時，趁工作還在腦中，用語音輸入。

你也不需要在每個任務上都用最強的模型。我會把最強的用於規劃與審查，中間大部分的工作用更快、更便宜的。

遲早你會在午餐前就用完用量上限，並想著要不要多付錢。我會問的問題是：你的 agent 是在等上限，還是在等你？如果它們在等你，再多一個訂閱也沒用，更好的任務說明才有用。

如果它們真的是在等上限，我會先加購第二家實驗室的方案，讓你的審查者和建造者是不同的模型。之後再為做最多工作的那一個加更多席位。頂級方案每個月大約幾百美元，疊上十幾個是一筆真實的帳單，而且只有在你有那麼多寫得清楚、可以分派的工作時才划算。

不論最後你付費買了什麼，我都會把記憶、技能和評測以純檔案存在你自己的資料夾。最好的模型一直在變，而純檔案讓你可以把當下最好的模型指向你建立的一切。

### 章節 9：7. 連接工具並設定排程

![03:31](../../_attachments/2128546860163879229/slide_09.jpg)

**重點：** 一次連接一個工具，從唯讀的電子郵件與行事曆開始（多用 MCP 標準）；先手動做一次、存成技能、再排程（如晨間簡報，只寫草稿）；再設夜間回顧，讓 agent 讀當天工作階段並提出記憶與技能的修改建議，由你早上核准（圖）。密碼不放聊天，不可逆的事要先問；新 routine 先草稿模式。

**標籤：** #MCP #routine #夜間回顧

7. Connect your tools and put it on a schedule

Up to here, the agent only works when you ask it to, and it only knows what's in its folder. The last step is letting it reach the places where your work lives and start on its own.

I'd connect tools one at a time, starting with read-only access to email and calendar. Most agent tools have a list of plugins or connectors for this, and many of them use a standard called MCP, so you rarely have to build anything. After each connection, give the agent a small test task and check the result before you add the next one.

Then pick one job that should happen without you. A morning briefing is a good first one.

- Every weekday at 7:30, read my inbox and my calendar.
- Send me a briefing with:
- - the three emails that need a reply from me, with a draft for each
- - today's meetings, with one line of prep for each
- - anything from yesterday that's still open
- Draft only. Do not send anything.

The pattern that works is to do a task by hand once, save it as a skill, and then put the skill on a schedule. Grok Bot calls these routines. It can also watch you do a task in the browser once and draft the skill from what it saw, which is a nice shortcut if writing instructions isn't your thing.

The second routine I'd set up is a nightly review, and it's the one that makes the whole setup improve over time. At the end of each day, an agent reads that day's sessions and looks for things you corrected, things you asked for twice, and jobs you did by hand that could be a skill. Then it proposes changes to your memory and your skills.

- Every night at 11, read today's sessions.
- List every correction I made, anything I had to ask for twice, and any job I did more than once.
- For each one, propose an exact change to a memory file or a skill.
- Put the proposals in brain/proposed/[date].md. Do not change the real files. I'll approve them in the morning.

Some people call this dreaming. Reading the proposals takes a few minutes in the morning, and it means you no longer have to remember to update everything yourself.

The loop runs once a day, and your part in it is a few minutes of approving or rejecting what it proposes.

Two rules matter more once agents can act on their own. Passwords and card numbers go in the tool's vault or your password manager, and never in the chat. And anything that can't be undone, like sending, paying or deleting, gets an "ask me first" rule in the agent's instructions.

I'd keep every new routine in draft mode for the first couple of weeks, where the agent prepares the work and you press send. Once you've agreed with its drafts ten times in a row, you can let that one run without you.

**中譯：**

7. 連接你的工具並設定排程

到目前為止，agent 只在你要求時才工作，也只知道它資料夾裡的內容。最後一步，是讓它能觸及你工作所在的地方，並自己開始做事。

我會一次連接一個工具，從唯讀存取電子郵件和行事曆開始。多數 agent 工具有外掛或連接器清單，其中許多使用一個叫 MCP 的標準，所以你很少需要自己建。每連接一個之後，給 agent 一個小的測試任務，確認結果後再加下一個。

接著挑一件應該在沒有你的情況下發生的工作。晨間簡報是很好的第一個。

【晨間簡報提示詞】每個工作日 7:30，讀我的收件匣和行事曆。寄給我一份簡報，包含：三封需要我回覆的郵件，各附草稿；今天的會議，每個附一行準備重點；昨天仍未結案的事項。只寫草稿。不要寄出任何東西。

有效的模式是：先手動做一次任務、存成技能，然後把技能排進排程。Grok Bot 把這些叫做 routine。它也能看你在瀏覽器裡做一次任務，並依它看到的草擬出技能，如果你不擅長寫指示，這是個不錯的捷徑。

我會設定的第二個 routine 是夜間回顧，它是讓整套設置隨時間進步的那一個。每天結束時，agent 讀當天的工作階段，找出你糾正過的事、你要求過兩次的事，以及你手動做的、可以變成技能的工作。然後它對你的記憶和技能提出修改建議。

【夜間回顧提示詞】每晚 11 點，讀今天的工作階段。列出我做過的每一次糾正、任何我得要求兩次的事，以及任何我做超過一次的工作。對每一項，提出對記憶檔或技能的確切修改。把建議放到 brain/proposed/[日期].md。不要更改真正的檔案。我會在早上核准。

有些人把這叫做「做夢」（dreaming）。早上讀這些建議只要幾分鐘，這代表你不必再自己記得去更新一切。

這個迴圈一天跑一次，而你在其中的角色，是花幾分鐘核准或否決它提出的建議。

當 agent 能自己行動時，有兩條規則更重要。密碼和信用卡號放在工具的保險庫或你的密碼管理器，絕不放在聊天裡。而任何無法復原的事，像是寄出、付款或刪除，都在 agent 的指示中加上「先問我」的規則。

我會讓每個新的 routine 在前幾週保持草稿模式：agent 準備工作，你按下寄出。一旦你連續十次都同意它的草稿，就可以讓那個 routine 不靠你自己運行。

### 章節 10：捷徑：讓 agent 帶你一步步設定

**重點：** 作者提供一段一次貼上的提示詞，請 agent 逐步建立 brain/ 資料夾、AGENTS.md、訪談填檔、做第一個技能與評測、寫 taste.md、設定排程；並建議把整份指南貼在提示詞前面，讓 agent 知道每步的理由。

**標籤：** #一鍵設定

The shortcut: have your agent set this up

You can build everything above by hand, and you'll understand it better if you do. But the fastest way to start is to let the agent do the setup with you. Paste this into whichever tool you picked.

- I want to set up a working system for my agents. Do it with me one step at a time, and wait for my answer before you move on.
- 1. Create a folder called brain/ with AGENTS.md, me.md, voice.md, facts.md, decisions.md, taste.md and inbox.md, plus the folders people/, projects/, skills/, evals/ and briefs/.
- 2. Write AGENTS.md with these rules: read me.md, voice.md and facts.md before any task. Never delete anything. Date every new fact. Ask me before doing anything that can't be undone.
- 3. Interview me to fill in me.md, voice.md and facts.md. Ask one question at a time, 25 at most.
- 4. Ask me which weekly task I like least. Do it with me once, then save it as a skill in skills/.
- 5. Ask me for ten past examples of that task. Build an eval for it in evals/, with a folder per case and a grader made of pass or fail questions.
- 6. Run the eval once and show me the pass rate.
- 7. Ask me for five things I love and five I can't stand, and write taste.md from my answers.
- 8. If this tool can schedule work, set up a morning briefing that only drafts, and a nightly review that writes its proposals to brain/proposed/.
- After each step, tell me what you made and where it is. If you can't do a step in this tool, say so and tell me how to do it by hand.

It helps to paste this whole guide in ahead of that prompt, so the agent has the reasoning behind each step and can explain it when you ask why.

**中譯：**

捷徑：讓你的 agent 幫你設定這一切

你可以用手動方式建出以上所有東西，這樣你會理解得更好。但最快的起步方式，是讓 agent 和你一起做設定。把下面這段貼進你選的工具。

【一鍵設定提示詞】我想為我的 agent 建立一套可運作的系統。請和我一次一步地做，每一步等我回答後再繼續。1. 建立一個叫 brain/ 的資料夾，內含 AGENTS.md、me.md、voice.md、facts.md、decisions.md、taste.md 和 inbox.md，以及 people/、projects/、skills/、evals/ 和 briefs/ 資料夾。2. 寫 AGENTS.md，規則如下：任何任務前先讀 me.md、voice.md 和 facts.md；絕不刪除任何東西；每個新事實都標日期；做任何無法復原的事之前先問我。3. 訪問我來填寫 me.md、voice.md 和 facts.md。一次問一個問題，最多 25 個。4. 問我最不喜歡哪個每週任務。和我一起做一次，然後存成 skills/ 裡的一個技能。5. 向我要十個該任務的過去範例。在 evals/ 為它建一個評測，每個案例一個資料夾，並做一個由通過／失敗問題組成的評分器。6. 跑一次評測，並顯示通過率給我看。7. 問我五件我愛的和五件我受不了的，並依我的回答寫出 taste.md。8. 如果這個工具能排程工作，設定一個只寫草稿的晨間簡報，以及一個把建議寫進 brain/proposed/ 的夜間回顧。每一步之後，告訴我你做了什麼、放在哪裡。如果你在這個工具裡做不了某一步，直說，並告訴我怎麼手動做。

在這個提示詞之前先把整份指南貼進去會有幫助，這樣 agent 就有每一步背後的道理，並能在你問為什麼時解釋。

### 章節 11：結語：把腦中的東西寫下來

**重點：** 作者總結：每一部分都是同一個動作——把只存在腦中的想法、知識、做事方式與好的標準寫下來給 agent 讀；越做越容易、檔案比工具活得久。只做一件事就先建立記憶資料夾。文末是作者與其公司的導流資訊（見 supplement.md）。

**標籤：** #結語 #記憶資料夾

Before you go

If you read all of that in one sitting, it probably feels like a lot (I feel you). In practice it's a handful of text files and a few habits, and you don't have to set them up in order or all at once.

What strikes me is that every part of this guide is the same move. You take something that used to live only in your head, like what you want, what you know, how you do a job or what good looks like, and you write it down where an agent can read it.

It also gets easier as you go. The first skill takes a while and the tenth goes quickly, because by then the memory folder and the taste file are doing a lot of the explaining for you.

And the files outlast the tools. There will be a better model in a few months and probably a better app to run it in, and everything you wrote down will work there too.

I started by saying that most people use AI every day and still get a fraction of what it can do. I think that gap exists mostly because the path from a chat window to a working setup has been left for people to figure out on their own. The people with an edge are using the same models as everyone else, and now you know what they built around them.

If you only do one thing from this guide, make the memory folder today, because everything else gets easier once it exists.

I'm rooting for you.

Greg Isenberg

Host @startupideaspod

Writer gregisenberg.com

Work with us: LateCheckout.Agency (building AI native products and organizations/workflows/software), Ideabrowser.com (literally free to get startup ideas here), BoringMarketing.com (forward deployed marketing)

**中譯：**

臨走之前

如果你一次讀完以上全部，大概會覺得很多（我懂你）。實際上，它就是一把純文字檔和幾個習慣，而且你不必按順序或一次全部設好。

我印象深刻的是，這份指南的每一部分都是同一個動作：把過去只存在於你腦中的東西，像是你想要什麼、你知道什麼、你怎麼做一項工作、好的標準是什麼，寫下來放在 agent 讀得到的地方。

而且越做越容易。第一個技能要花一段時間，第十個就很快，因為到那時記憶資料夾和品味檔已經幫你解釋了很多。

而且檔案比工具活得久。幾個月後會有更好的模型，大概也會有更好的應用程式來運行它，而你寫下的一切在那裡也都能用。

我一開始就說，多數人每天用 AI，卻只發揮它一小部分的能力。我認為這個落差存在，主要是因為從聊天視窗走到一套可運作的設置這條路，一直是留給大家自己摸索。有優勢的人用的和其他人是同樣的模型，而現在你知道他們在模型周圍建了什麼。

如果你只從這份指南做一件事，今天就建立記憶資料夾，因為一旦它存在，其他一切都會變得更容易。

我為你加油。

Greg Isenberg

Podcast 主持人 @startupideaspod

作者 gregisenberg.com

與我們合作：LateCheckout.Agency（打造 AI 原生的產品與組織／工作流程／軟體）、Ideabrowser.com（可免費取得創業點子）、BoringMarketing.com（前線部署式行銷）


## 知識點

- [[Agent_好的提示詞多半就是好的任務說明（brief）]]
- [[Agent_AGENTS.md 是記憶資料夾裡最重要的檔案]]
- [[Agent_比感覺上更常開新的工作階段，並用交接檔接續]]
- [[Agent_技能（skill）是一頁、一項工作、用白話寫的指示]]
- [[Agent_評測用是非題，不用 1 到 5 分量表]]
- [[Agent_評審要用和做事不同的模型]]
- [[Agent_留幾個調整時不看的案例，檢查技能是真的進步]]
- [[Agent_每一部分都是同一個動作：把腦中的東西寫下來]]

## 補充資料

### S1｜推文：你貼的連結（作者的導流推文，逐字）
- 來源：https://x.com/gregisenberg/status/2129307447638811008（Greg Isenberg，Sat Dec 05 20:10:30 +0000 2026）；取得日期：2026-12-05；取得方式：fxtwitter 公開介面（api.fxtwitter.com），未登入。
- 為何需要補充：這則推文引用了本報告的文章，內容是行銷導流，不是知識內容，所以不放進正文。
### 原文（逐字）
```
45,000+ people have bookmarked this guide.

If you run a company with 30+ people and you'd rather have it set up for you, my team does this. 

We build your company brain, write the skills, deploy agents that work inside your real workflows, and stay embedded with your teams.

We build your content factory, then your software factory, then your sales factory, and we keep adding new skills and workflows as your company changes.

It's not AI transformation, it's taking your company and turning every department into a factory that runs on agents. 

Reply brain to this tweet + email hello@latecheckout.agency with a quick hello, your company, team size.

My team will get back to you within 72h.

First come first serve and we'll only work with clients we think we can add tremendous value to.

Either way, glad the guide has been helpful to so many.

I will continue to put out more for folks who want to DIY it.

Let's go!
```
### Claude 的對照分析
- 推文說「45,000+ 人收藏了這份指南」；抓取時文章頁面顯示收藏數 48,935、觀看 3,315,010、喜歡 15,612（平台顯示的數字，未查證）。
- 推文是在賣服務：為 30 人以上公司建置「company brain」、技能、在真實工作流程中部署 agent，回覆「brain」並寄信給 hello@latecheckout.agency（作者團隊）。文章結尾也列了 LateCheckout.Agency、Ideabrowser.com、BoringMarketing.com。
- 提醒：這份指南同時是作者團隊的導流內容；技術建議是作者主張，未查證。

### S2｜文章原標題與前言摘要
- 原標題：How to get dangerously good with AI agents (Claude, Grok Bot, Gemini etc)
- 文章發布：2026-12-03T17:48:12.000Z；網址：https://x.com/gregisenberg/status/2128546860163879229（X Article）
- 副標（preview）：The defacto guide for using AI agents and getting more out of 'em. Probably the most important skill to learn right now if you're starting a company, wanting to get hired or want to get a raise.
If

### S3｜4 張圖上的文字（逐字，圖與正文對應）
### 圖 1（前言）：The edge is the setup around the model
- Your setup：The model（the same one everyone else has）；Briefs（what you want）、Memory（what you know）、Skills（how you work）、Evals（how you check）、Taste（what good is）
### 圖 2（第 4 部分）：The agent keeps a change only when the pass rate goes up
- Run the eval（record the pass rate）→ Read the failures（pick the most common）→ Make one change（in the skill file only）→ Run it again（up: keep it · down: undo it）；repeat up to 20 times
### 圖 3（第 6 部分）：Three agents work, one reviews, and you read one summary
- Manager agent（hands out briefs）→ Agent 1／Agent 2／Agent 3（each its own worktree）→ Reviewer（a different model）→ You（read one summary）
### 圖 4（第 7 部分）：Each night the setup learns from the work of the day
- You work with your agents（every session is saved）→ The nightly review runs（corrections and repeated asks）→ It proposes changes（to your memory and your skills）→ You approve in the morning（a few minutes of reading）；中央：Better memory and skills every day

### 備註
- 文章另有一張封面圖，未放入報告。
- 作者提到 Andrej Karpathy 用這個迴圈讓 agent 改進模型訓練程式碼，未查證。

## 來源

- 原始資料夾：`watch-output/AI/Agent/如何把-AI-Agent-用到極致-七部分實戰指南-Greg-Isenberg_2026-12-05_X__2128546860163879229`
- 逐字稿來源：X Article 全文（fxtwitter 公開介面擷取，非語音轉錄）
