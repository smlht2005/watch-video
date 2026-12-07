# 畫面文字抄錄（Claude Code 專案結構）

_Source: 畫面文字（人工抄錄；影片 8 秒、畫面為靜態資訊圖、只有背景音樂無口說；時間碼＝頁碼）._

```
[00:01] Claude Code Project Structure
[00:01] my-project/
[00:01] • CLAUDE.md
[00:01] • CLAUDE.local.md
[00:01] • .mcp.json
[00:01] • .claude/
[00:01] ○ settings.json
[00:01] ○ settings.local.json
[00:01] ○ rules/：code-style.md、testing.md、api-conventions.md
[00:01] ○ commands/：review.md、fix-issue.md
[00:01] ○ skills/：deploy/（SKILL.md、deploy-config.md）
[00:01] ○ agents/：code-reviewer.md、security-auditor.md
[00:01] ○ hooks/：validate-bash.sh
[00:01] CLAUDE.md
[00:01] • Loaded at session start
[00:01] • Defines project overview, tech stack
[00:01] • Contains coding conventions & architecture
[00:01] • Supports CLAUDE.local.md overrides
[00:01] .mcp.json
[00:01] • Stores MCP integration configs
[00:01] • Connects to GitHub, Jira, Slack, DBs
[00:01] • Shared across team via git
[00:01] settings.json
[00:01] • Controls permissions & tool access
[00:01] • Defines model selection and hooks
[00:01] • Supports settings.local.json overrides
[00:01] rules/
[00:01] • Modular .md files by topic
[00:01] • Covers style, testing, API design
[00:01] • Can target specific files/paths
[00:01] commands/
[00:01] • Custom slash commands like /review
[00:01] • Used for repeatable workflows
[00:01] • Supports shell execution
[00:01] skills/
[00:01] • Auto-triggered based on task context
[00:01] • Loads only when needed
[00:01] • Keeps context lightweight
[00:01] agents/
[00:01] • Specialized sub-agents with roles
[00:01] • Isolated context windows
[00:01] • Custom tools and model preferences
[00:01] hooks/
[00:01] • Event-driven scripts (pre/post tool use)
[00:01] • Automates validation, linting, formatting
[00:01] • Blocks unsafe operations
```
