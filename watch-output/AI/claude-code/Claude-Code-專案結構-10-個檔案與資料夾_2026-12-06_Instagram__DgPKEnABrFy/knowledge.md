# 知識點

## 已確認

## 候選

### CLAUDE.md 在工作階段開始時載入
- 出處：第 1 頁
- 引文：「Loaded at session start」
- 說明：資訊圖把 CLAUDE.md 放在專案根目錄，說它在每次工作階段開始時就被讀進來，內容是專案概觀、技術棧、程式碼慣例與架構。作者另標示可用 CLAUDE.local.md 覆寫，適合放不想進版控的個人設定。

### 規則依主題拆成多個 .md 檔
- 出處：第 1 頁
- 引文：「Modular .md files by topic」
- 說明：作者把 .claude/rules/ 描述成依主題拆開的規則檔（範例為 code-style.md、testing.md、api-conventions.md），涵蓋風格、測試與 API 設計，並說可以只套用到特定檔案或路徑，不必全塞進 CLAUDE.md。

### 技能依任務情境自動觸發、用到才載入
- 出處：第 1 頁
- 引文：「Auto-triggered based on task context」
- 說明：資訊圖說 skills/ 裡的技能會依任務情境自動觸發、只在需要時載入，因此能讓 context 保持精簡；範例是 deploy/ 資料夾內的 SKILL.md 與 deploy-config.md。

### 子代理各自有獨立的 context 視窗
- 出處：第 1 頁
- 引文：「Isolated context windows」
- 說明：作者把 agents/ 描述成有各自角色的專門子代理（範例 code-reviewer.md、security-auditor.md），每個有獨立 context 視窗，也能自訂工具與偏好的模型。

### hooks 是工具使用前後觸發的事件腳本
- 出處：第 1 頁
- 引文：「Event-driven scripts (pre/post tool use)」
- 說明：資訊圖說 hooks/ 放事件驅動的腳本，在工具使用前或後執行，用來自動驗證、lint、格式化，並擋下不安全的操作；範例是 validate-bash.sh。

### MCP 設定放 .mcp.json，透過 git 與團隊共用
- 出處：第 1 頁
- 引文：「Shared across team via git」
- 說明：作者說專案根目錄的 .mcp.json 存放 MCP 整合設定（連 GitHub、Jira、Slack、資料庫），因為放在專案裡、進 git，所以整個團隊共用同一份設定。
