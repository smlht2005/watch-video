# 知識點
## 已確認
### 本機 Claude Code 與遙控都依賴電腦開機
- 出處：00:08
- 引文：「電腦一睡，它就跟著停」
- 說明：講者說明平常 Claude Code 跑在自己的電腦上，所以電腦睡著工作就停；就算用手機遙控（Remote Control），電腦也得一直開著。這是他引出雲端 session 的對照前提。
- 標示：講者主張，未查證

### 雲端 session：專案複製到雲端虛擬機器，每個 session 各有獨立 branch，可同時開多個
- 出處：00:13
- 引文：「它把你的專案從GitHub複製到雲端一臺虛擬機器」
- 說明：講者說雲端 session 不依賴本機：專案從 GitHub 複製到雲端虛擬機器，並開一條自己的 branch 做事（00:16），所以下班前丟一個大重構、隔天早上看結果就好。他在片尾補充（00:38–00:41），這種 session 可以一次開好幾個，每個都有自己的 branch、各跑各的、互不干擾；核心是「一個 session＝一條獨立 branch」。
- 標示：講者主張，未查證

### 開雲端 session：先接 GitHub，再用網頁、App 或 `claude --cloud`
- 出處：00:23
- 引文：「網頁、手機App、桌面App都能開」
- 說明：講者說網頁、手機 App、桌面 App 都能開雲端 session，在終端機執行 `claude --cloud` 也行（00:25；畫面引用的官方文件列出四種開法，其中一項是「Terminal: `claude --cloud`」，即在終端機啟動雲端 session）。第一次使用要先把 GitHub 接上（00:27）；畫面接著出現 GitHub 授權頁，對應前面說的「專案從 GitHub 複製到雲端」。
- 標示：講者主張，未查證

### 手機審查 diff 後按 Create PR，再用 `claude --teleport` 拉回電腦
- 出處：00:30
- 引文：「在程式碼旁邊留個言，它就照著改」
- 說明：講者描述的審查流程：做完後在手機上看 diff（00:29），在程式碼旁留言它就照著改，沒問題就按 Create PR（00:32）。想回電腦接著做時，在終端機打 `claude --teleport`（00:34），「對話跟 branch 一起拉回來」（00:36），也就是雲端那條 branch 與對話紀錄都會接回本機繼續。畫面上這條指令後面還接了一串 `session_…`，被截斷看不全，講者也沒唸；對照官方文件，它是要拉回的雲端 session 編號（核對見第 5 條）。
- 標示：講者主張，未查證；`session_…` 部分為整理者補充（官方文件核對）

### 官方文件核對：`claude --teleport` 與 `claude --cloud` 的完整用法與前提
- 出處：00:34
- 引文：「終端機打 claude --teleport」
- 說明：影片只唸了這兩條指令的名稱，以下是 2026-12-24 對照 Claude Code 官方文件（code.claude.com/docs/en/claude-code-on-the-web、cli-reference）的補充。`claude --teleport` 不帶參數會開互動式 session 選單；帶 `<session-id>`（`session_…` 或 `cse_…` 開頭，或 claude.ai/code 的網址）則直接恢復指定的雲端 session；編號可在 claude.ai/code 側欄該 session 的「⋯」選單選 Copy > Session ID 取得。已在 CLI 裡時，輸入 `/teleport`（或 `/tp`）會開同一個選單；在雲端 session 裡輸入 `/teleport`，會回你可直接執行的完整 `claude --teleport <session-id>`。拉回的前提有四項：git 狀態乾淨（先 commit 或 stash）、在同一個儲存庫的 checkout 內執行（不能是 fork）、雲端那條 branch 已推到遠端、登入同一個 claude.ai 帳號（需 claude.ai 訂閱驗證，API key 登入不行）。反向的 `claude --cloud "任務描述"` 會建立新的雲端 session，從目前目錄的 GitHub remote 與目前 branch 複製專案，所以本機有 commit 要先 push；需要 Anthropic 帳號，Bedrock 等第三方供應商不可用，組織的 allow_remote_sessions 政策也須開啟。
- 標示：整理者補充（官方文件核對，影片本身未講；文件可能隨版本更新）
## 候選
