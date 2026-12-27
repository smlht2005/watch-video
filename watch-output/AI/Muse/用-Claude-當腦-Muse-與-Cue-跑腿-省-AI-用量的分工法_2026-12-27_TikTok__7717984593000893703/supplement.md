## 貼文說明（原文）

現在用 AI 超省的！ Meta 的 Muse 台灣剛上線狂撒免費 token，Manus 出的個人助理 Cue 也有好多補貼 Claude 當腦，Muse 跟 Cue 當跑腿 它們連上 WhatsApp，Claude 透過網頁版 WhatsApp 派工 你只要跟 Claude 一個 AI 講話 做影片完全免錢：短劇、MV 墊檔畫面、行銷小影片直接丟給它們 查資料、比價、找餐廳、排行程也丟給它們，幾十秒就回 哪類事交給誰，寫成一支小程式，Claude 每次照表派 不要靠規則去記，AI 超容易忘記規則 邀請碼 Muse：P0RI3J／Cue：JGDJS #Muse #Manus #Cue #Claude #AI自動化

貼文附的是講者的推薦邀請碼，屬推薦回饋性質。

## 畫面上的分派程式（task_router.py）

```python
# deterministic worker table
ROUTES = {
    "video_clip": "muse",
    "web_search": "cue",
    "price_cmp":  "muse",
    "restaurant": "cue",
    "trip_plan":  "cue",
}

def dispatch(kind, task):
    bot = ROUTES[kind]
    return wa_web_send(bot, task)
```

影片未示範 `wa_web_send` 的實作。

## 整理者查核（2026-12-27，網路搜尋，多為第三方來源）

- **Muse**：多個來源稱 2026-09-08 推出，台灣在可用地區；免費額度多稱每週約 1 億 token，也有其他說法；推薦碼雙方各得 10 億 token 的說法未找到 Meta 官方確認。
- **Cue**：2026-09-28 與 Manus 2.0 一起推出，早期存取、需邀請碼。是否支援 WhatsApp 各來源說法不一，官方說明中心列的是 iMessage、Telegram、LINE、Slack。
- **WhatsApp**：官方說明指出不支援大量或自動化訊息，屬違反服務條款，帳號可能被處置；未找到點名「網頁版機器人」的官方條文。
- **安全**：有資安公司在 Cue 推出前公開過 Manus 的提示注入漏洞（次級來源）。

來源：[WhatsApp 負責任使用說明](https://faq.whatsapp.com/361005896189245/)、[WhatsApp 第三方代理條款](https://www.whatsapp.com/legal/third-party-agents-terms)、[Meta Muse 整理](https://penchan.co/en/ai/meta-muse/)、[Cue 發表報導](https://theailandscape.com/news/manus-launches-cue-ai-agents-phone-wallet-computer/)

## WhatsApp 官方條文（2026-12-27 查閱，英文原文）

- [服務條款](https://www.whatsapp.com/legal/terms-of-service)（生效日 2021-01-04）：不允許的通訊包括 "bulk messaging, auto-messaging, auto-dialing, and the like"；違反時 "we may take action with respect to your account, including disabling or suspending your account"。
- [訊息準則](https://www.whatsapp.com/legal/messaging-guidelines)（更新 2026-09-23）："use unofficial clients, bulk messaging, auto-messaging, auto-dialing, or automation to harm WhatsApp or our users"（原文限定在損害 WhatsApp 或使用者的情形）；處置包括 "Temporarily or permanently suspending an account on our service"。
- [負責任使用說明](https://faq.whatsapp.com/361005896189245/)："Don't bulk message, auto-message, or auto-dial using WhatsApp."；"WhatsApp uses both machine learning technology and reports from users to detect and ban accounts"。
- [第三方代理條款](https://www.whatsapp.com/legal/third-party-agents-terms)（更新 2026-08-25）："You may connect up to five (5) 3P Agents at any time"；"The communications you exchange with 3P Agents are not end-to-end encrypted."

整理者說明：上述頁面沒有點名「以腳本操控網頁版」；把它視為自動化發訊與非官方客戶端是整理者判斷。改用 WhatsApp Business Platform（API）是否適合此用途，未查證。
