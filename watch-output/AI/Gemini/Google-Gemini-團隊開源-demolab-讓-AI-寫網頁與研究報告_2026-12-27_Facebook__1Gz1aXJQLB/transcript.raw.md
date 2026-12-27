# 26K views · 141 reactions | 叫 AI 寫網頁總像模板，研究報告也只有純文字？ 截至 2026-12-25，Google Gemini 團隊開源的 `google-gemini/demolab` 上線 66 天破 9,280 顆星、單日新增 550 星，採 Apache-2.0 授權並更新至 1.3.0 版，直接支援 Claude Code、Codex、Cursor 與 Antigravity。 1️⃣ 研究與畫圖：`deep-research` 派 2 到 5 個子代理追一手來源，README 說 Gemini 4 盲測獲超過 90% 評審偏好。`research-visuals` 用 HTML／SVG 畫數據圖表，再用 Nano Banana 3 生成透明剖面圖；README 稱 40 題盲測在 80 次對比贏過 Mermaid 78 次（97.5%）。 2️⃣ 前端與 4K 視差：`gemini-frontend-design` 限制內文最多 3 種字級並避開常見模板，README 稱內部評估比無技能偏好 67%、勝過第三方技能 75%。`nano-banana-parallax` 用透明圖層與 Playwright 品管做出 4K 3 層 2.5D 視差網站。 3️⃣ 安裝與提醒：Claude Code 可兩步裝好，也能用 `npx` 單獨安裝。注意 README 明言非 Google 官方產品；勝率皆為內部評估；透明圖層與 4K 視差需付費 `GEMINI_API_KEY`，無金鑰時 `research-visuals` 會退回純 HTML／SVG。 專案：https://github.com/google-gemini/demolab README：https://github.com/google-gemini/demolab/blob/main/README.md 研究視覺技能：https://github.com/google-gemini/demolab/blob/main/skills/research-visuals/SKILL.md 視差網站技能：https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md 畫面取自專案頁與 README，數據出自 GitHub 與專案文件（各項勝率依 README 揭露之內部評估結果）。 想學更多 AI：10倍學院 https://10xboost.org/?utm_source=facebook&utm_medium=social&utm_campaign=boring #開源專案 #Google #Gemini #ClaudeCode #AgentSkills #網頁設計 #前端開發 #AI代理 | 10xboost AndyLin

_Source: whisper (groq)._

```
[00:00] Google把Gemini團隊做示範用的四套技能開源了
[00:03] 還能裝進Cloud Code
[00:05] 這個技能庫叫DemoLab
[00:07] 截至2026年12月25日有9280顆星
[00:11] 平常教AI寫網頁總像同一個模板
[00:14] 做研究報告也常只有滿頁純文字
[00:17] 團隊把工作步驟寫成技能檔
[00:20] 給能執行任務的AI代理照著做
[00:22] 不用每次重貼長題詩詞
[00:25] 第一套Deep Research
[00:27] 適合查證複雜題目
[00:28] 他派出子代理分头搜寻一手来源
[00:31] 再汇整报告
[00:32] Rimi说
[00:33] 团队用Gemini 4做了数百次盲测
[00:35] 超过九成评审偏好这套产出
[00:38] 第二套
[00:39] Research Visuals
[00:40] 把研究结果做成图表或棚面图
[00:43] 数据图用程式码绘制
[00:45] 棚面图和地图则用NanoBanana 3
[00:47] Rimi说
[00:48] 在40题的AI评审盲测中
[00:50] 他搭配研究技能
[00:51] 80次对比赢了78次
[00:54] 胜过搭配Mermaid
[00:55] 第三套
[00:56] Gemini Front End Design
[00:57] 替網頁排版和配色定規則
[01:00] 它限制內文最多三種字集
[01:02] 避開常見的米白或霓虹套路
[01:05] 和手平對半切板
[01:06] Rimi說
[01:07] 內部評估中
[01:08] 對比不裝技能時它獲得67%的偏好對比第三方技能時獲得75%第四套Nano Banana Parallax做出畫面隨捲動產生景深效果的4K網站
[01:21] 它用原生透明塗層疊出三層景深
[01:24] 再自動開瀏覽器檢查文字對比度
[01:27] 裝暗材Apache 2.0授權
[01:29] 外掛已更新到1.3.0版
[01:31] 不只Anti-Gravity和Codex
[01:33] Cloud Code貼兩行指令就裝好
[01:36] 也能用NPX指令單獨挑選想裝的技能
[01:40] 同樣支援Cursor
[01:41] 動手前還有三個限制要注意
[01:43] 要注意
[01:44] REME名獎
[01:45] 則不是Google官方支援產品
[01:47] 也不在漏洞選賞範圍
[01:49] 第二
[01:50] 這些67%到97.5%高勝率
[01:53] 全是團隊內部盲測
[01:55] 沒有第三方獨立評測
[01:56] 透明圖層和4K 4X網站的生圖
[01:59] 需要付費Gemini API金鑰
[02:01] 4X網站還需要Node 22以上版本的執行環境
[02:05] 沒設金鑰匙,畫圖技能會退回用成試碼製圖的模式
[02:09] 常用Cloud Code或Codex做網頁和研究報告的人,裝這包很划算
[02:14] 若只用AI聊天問答,這些給代理讀的技能檔暫時用不到
[02:18] 這四個技能你最想先裝哪一個?留言告訴我,專案連結在說明欄
[02:23] 想學更多,我的所有AI教學都公開放在十倍學院,可以見描述欄位
```
