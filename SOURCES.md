# morning-digest 來源清單

每天的流程（Asia/Taipei）：

1. 05:00 Muse 開始找補充消息，05:45 前推送當天的 supplement 檔案，並更新 supplement.html。
2. 06:00 到 06:30 之間，主排程在 GitHub Actions 啟動，產生三個 section 檔案（ai / streaming / music），並更新 index.html 與 trends.html。
3. 補充消息自動併入當天的 AI 頁，也會用於 podcast。

Muse 只修改當天的 supplement 檔案與 supplement.html，不修改主排程產生的檔案，避免兩邊衝突。

## 主排程來源（2026-12-25 從產出檔案反推）

AI：Hacker News AI、Reddit r/artificial、Reddit r/MachineLearning、TechCrunch AI、The Verge AI、MIT Technology Review AI、Ars Technica、CNBC Tech、BBC Technology、NYT Tech、The Guardian Technology、Bloomberg Tech、OpenAI News、DeepMind Blog、Google Blog AI、Hugging Face Blog、Simon Willison、Latent Space。
串流：Broadband TV News、Advanced Television、TV Tech、Cord Cutters News、AV Watch、Screens、Google News JP（日経クロステック、Media Innovation）。

## Muse 補充來源（2026-12-29 更新）

官方：Anthropic、Meta AI、NVIDIA Developer Blog、Microsoft AI Blog。
中文：iThome、INSIDE，其中 1 到 2 則選 AI 以外的科技新知。
論文：arXiv cs.AI / cs.CL 以關鍵字過濾（agent、reasoning、multimodal、inference），最多 2 則。
社群：Reddit r/artificial 最多 1 則。

補充檔案命名：`YYYY-MM-DD-supplement.html`，內容為過去 7 天主版與補充都未收錄、且屬於上述補充來源的重要消息，每天 5 到 8 則，每則附原文連結與來源日期。沒有新消息時不產生檔案。
