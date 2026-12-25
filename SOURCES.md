# morning-digest 來源清單

本機排程每天約 08:30（Asia/Taipei）產生三個 section 檔案（ai / streaming / music）並更新 index.html 與 trends.html。Muse 的補充排程在 09:40 執行，只新增當天的 supplement 檔案，不修改本機排程產生的檔案，避免兩邊衝突。

## 本機排程現有來源（2026-12-25 從產出檔案反推）

AI：Hacker News AI、Reddit r/artificial、Reddit r/MachineLearning、TechCrunch AI、The Verge AI、MIT Technology Review AI、Ars Technica、CNBC Tech、BBC Technology、NYT Tech、The Guardian Technology、Bloomberg Tech、OpenAI News、DeepMind Blog、Google Blog AI、Hugging Face Blog、Simon Willison、Latent Space。
串流：Broadband TV News、Advanced Television、TV Tech、Cord Cutters News、AV Watch、Screens、Google News JP（日経クロステック、Media Innovation）。

## Muse 補充來源（2026-12-25 使用者核准全部調整）

官方：Anthropic、Meta AI、NVIDIA Developer Blog、Microsoft AI Blog。
中文：iThome、INSIDE。
論文：arXiv cs.AI / cs.CL 以關鍵字過濾（agent、reasoning、multimodal、inference），不整包收。
社群降噪：Reddit r/artificial 上限 3 則；與 Hacker News 重複的故事只保留一則。

補充檔案命名：`YYYY-MM-DD-supplement.html`，內容為本機版未收錄、且屬於上述補充來源的重要消息，每則附原文連結與來源日期。沒有新消息時不產生檔案。
