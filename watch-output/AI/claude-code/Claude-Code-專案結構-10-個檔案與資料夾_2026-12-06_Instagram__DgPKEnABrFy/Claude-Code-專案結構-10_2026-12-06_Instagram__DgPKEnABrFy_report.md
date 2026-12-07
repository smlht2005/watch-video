# Claude Code 專案結構：10 個檔案與資料夾

- 來源：https://www.instagram.com/reel/DgPKEnABrFy/?dmpr=N295NDcybWF4Ym0x
- 原標題：Video by qa_map（佔位標題，新標題為依內容自擬）
- 平台 / 上傳者：Instagram / QA_Map
- 頁數：1 頁（8 秒 Reel，畫面為一張靜態資訊圖，只有背景音樂、無口說）
- 逐字稿來源：畫面文字（人工抄錄自影片畫面；Whisper 只產生無聲幻覺句，已捨棄）
- 更新日期：2026-12-06
- **關鍵字：** #Claude Code #專案結構 #CLAUDE.md #.mcp.json #settings.json #rules #commands #skills #agents #hooks

## 摘要與名詞說明

QA_Map 的 8 秒 Instagram Reel，內容是一張靜態資訊圖（只有背景音樂、沒有口說），整理 Claude Code 專案資料夾裡常見的設定檔與資料夾，左邊是目錄樹，右邊逐項說明用途。以下說明都是作者主張，未查證。

## 重點
- **專案根目錄**：`CLAUDE.md` 在工作階段開始時載入，寫專案概觀、技術棧、程式碼慣例與架構，可用 `CLAUDE.local.md` 覆寫；`.mcp.json` 存 MCP 整合設定（GitHub、Jira、Slack、資料庫），透過 git 在團隊間共用。
- **`.claude/settings.json`**：控制權限與工具存取、設定模型與 hooks，可用 `settings.local.json` 覆寫。
- **`rules/`**：依主題拆開的 .md 規則檔（風格、測試、API 設計），可只套用到特定檔案或路徑。
- **`commands/`**：自訂斜線指令（如 `/review`），用在重複的工作流程，可執行 shell。
- **`skills/`**：依任務情境自動觸發、需要時才載入，讓 context 保持精簡。
- **`agents/`**：有角色的專門子代理，各自獨立 context 視窗，可自訂工具與模型。
- **`hooks/`**：工具使用前後觸發的事件腳本，自動驗證、lint、格式化，並擋下不安全的操作。

## 備註
- 逐字稿是畫面文字的人工抄錄；Whisper 只產生無聲幻覺句「Thank you for watching.」，已捨棄。
- 圖說寫「10 個」，圖上實際列 11 項（見補充資料）。

## 補充資料（影片未呈現的資訊）


### S1｜貼文說明（Instagram 貼文文字，逐字；作者主張，未查證）
- 來源：https://www.instagram.com/reel/DgPKEnABrFy/（@qa_map，2026-11-27 發布）；取得日期：2026-12-06；取得方式：yt-dlp 讀公開貼文資料，未登入。
- 為何需要補充：影片只有畫面與背景音樂，貼文說明不在影片裡。

```
Building projects with Claude Code? Understand its folder structure first! 

This visual breaks down 10 important files and folders that help organize your AI-powered development workflow:

📁 CLAUDE.md & CLAUDE.local.md
⚙️ .mcp.json & settings files
📋 rules/
⌨️ commands/
🧠 skills/
🤖 agents/
🔗 hooks/

From project instructions and MCP integrations to custom commands, specialized agents, and automation hooks.

Save this reference for your next Claude Code project!

Follow for more AI and developer tutorials.

@qa_map | @QAMap

#ClaudeCode #AIDevelopment #Coding #AITools #QAMap
```

### S2｜貼文數據（取得當日，平台顯示，未查證）
- 喜歡 5222、留言 159

### 備註
- 圖說稱「10 important files and folders」；圖上實際列出 CLAUDE.md、CLAUDE.local.md、.mcp.json、.claude/、settings.json、settings.local.json、rules/、commands/、skills/、agents/、hooks/ 共 11 項（是否把 .claude/ 本身算在內，作者未說明）。
- 圖上的子檔名（code-style.md、review.md、deploy/、code-reviewer.md、validate-bash.sh 等）是範例，不是 Claude Code 規定的檔名。

## 思維導圖

![思維導圖](mindmap.png)

- 原圖：[mindmap.png](mindmap.png)；文字大綱：[mindmap.md](mindmap.md)（與本報告同資料夾）

## 圖文對照（畫面 + 逐字稿＋中譯）

### 第 1 頁：Claude Code 專案結構：10 個檔案與資料夾

![00:01](frames/slide_01.jpg)

**重點：** 一張資訊圖：專案根目錄放 CLAUDE.md（工作階段開始載入的專案說明，可用 CLAUDE.local.md 覆寫）與 .mcp.json（MCP 整合設定，隨 git 共用）；.claude/ 底下有 settings.json（權限、模型、hooks）、rules/（依主題的規則檔）、commands/（自訂斜線指令）、skills/（依情境自動載入）、agents/（獨立 context 的子代理）、hooks/（工具使用前後的事件腳本）。各項功能說明為作者主張，未查證。

**標籤：** #CLAUDE.md #.claude/ #skills #agents #hooks

Claude Code Project Structure

my-project/

- CLAUDE.md
- CLAUDE.local.md
- .mcp.json
- .claude/
  - settings.json
  - settings.local.json
  - rules/：code-style.md、testing.md、api-conventions.md
  - commands/：review.md、fix-issue.md
  - skills/：deploy/（SKILL.md、deploy-config.md）
  - agents/：code-reviewer.md、security-auditor.md
  - hooks/：validate-bash.sh

CLAUDE.md

- Loaded at session start
- Defines project overview, tech stack
- Contains coding conventions & architecture
- Supports CLAUDE.local.md overrides

.mcp.json

- Stores MCP integration configs
- Connects to GitHub, Jira, Slack, DBs
- Shared across team via git

settings.json

- Controls permissions & tool access
- Defines model selection and hooks
- Supports settings.local.json overrides

rules/

- Modular .md files by topic
- Covers style, testing, API design
- Can target specific files/paths

commands/

- Custom slash commands like /review
- Used for repeatable workflows
- Supports shell execution

skills/

- Auto-triggered based on task context
- Loads only when needed
- Keeps context lightweight

agents/

- Specialized sub-agents with roles
- Isolated context windows
- Custom tools and model preferences

hooks/

- Event-driven scripts (pre/post tool use)
- Automates validation, linting, formatting
- Blocks unsafe operations

**中譯：**

Claude Code 專案結構

my-project/（專案資料夾）

- CLAUDE.md
- CLAUDE.local.md
- .mcp.json
- .claude/
  - settings.json
  - settings.local.json
  - rules/：code-style.md、testing.md、api-conventions.md
  - commands/：review.md、fix-issue.md
  - skills/：deploy/（SKILL.md、deploy-config.md）
  - agents/：code-reviewer.md、security-auditor.md
  - hooks/：validate-bash.sh

CLAUDE.md

- 工作階段開始時載入
- 說明專案概觀、技術棧
- 寫入程式碼慣例與架構
- 可用 CLAUDE.local.md 覆寫

.mcp.json

- 存放 MCP 整合設定
- 連接 GitHub、Jira、Slack、資料庫
- 透過 git 在團隊間共用

settings.json

- 控制權限與工具存取
- 設定模型選擇與 hooks
- 可用 settings.local.json 覆寫

rules/

- 依主題分開的模組化 .md 檔
- 涵蓋程式風格、測試、API 設計
- 可只套用到特定檔案／路徑

commands/

- 自訂斜線指令，例如 /review
- 用於重複的工作流程
- 支援執行 shell 指令

skills/

- 依任務情境自動觸發
- 需要時才載入
- 讓 context 保持精簡

agents/

- 有各自角色的專門子代理（sub-agent）
- 各自獨立的 context 視窗
- 可自訂工具與偏好的模型

hooks/

- 事件驅動的腳本（工具使用前／後）
- 自動做驗證、lint、格式化
- 擋下不安全的操作

## 已知轉錄錯誤

| 時間 | 聽成 | 應為 |
|---|---|---|
| 00:00 | Thank you for watching. | （刪除：影片無口說） |

## 補充資料連結

- 補充資料檔：[supplement.md](supplement.md)（與本報告同資料夾；內容已收錄於上方〈補充資料〉）
- 思維導圖：[mindmap.png](mindmap.png)、文字大綱：[mindmap.md](mindmap.md)（與本報告同資料夾）
