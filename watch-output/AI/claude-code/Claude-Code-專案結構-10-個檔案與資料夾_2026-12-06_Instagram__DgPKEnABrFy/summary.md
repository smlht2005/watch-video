# 摘要：Claude Code 專案結構：10 個檔案與資料夾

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
