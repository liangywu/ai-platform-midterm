# 電商智慧客服與評價分析系統 (AI-Platform-Midterm)

本專案為 AI 期中專案，在 WSL2 環境下使用 Python (`uv`) 呼叫本地 Ollama (`qwen2.5` 與 `nomic-embed-text`)，打造一個具備商業實務應用的電商智慧客服系統。

---

## 專案目標
本系統模擬電商客服應用情境，結合大型語言模型（LLM）、工具呼叫（Tool Calling）、結構化輸出（Structured Output）與向量嵌入（Embedding）技術，提供智慧客服回覆與顧客評論分析功能。

---
# 專案架構

```text
使用者
    │
    ▼
main.py
    │
    ├── Streaming Output
    ├── Structured Output
    ├── Tool Calling
    └── Embedding Search
             │
             ▼
        Ollama
       ├─ qwen2.5
       └─ nomic-embed-text
```

---

# 專案四大核心模組

## 1. 串流輸出 (Streaming)

模擬智慧客服即時打字回覆顧客的退換貨等諮詢。

### 功能

- 即時文字輸出
- 提升使用者互動體驗
- 模擬真人客服回覆流程

---

## 2. 結構化輸出 (Structured Output)

自動分析顧客評論，將滿意度、問題分類與處理優先級轉換為標準 JSON 格式。

### 功能

- 情緒分析
- 問題分類
- 優先級判斷
- JSON 輸出

---

## 3. 工具呼叫 (Tool Calling)

整合客服後台折扣試算工具，由 AI 自動呼叫工具並回傳結果。

### 功能

- 折扣計算
- 價格查詢
- 自動工具調用

---

## 4. Embedding 嵌入向量

利用 nomic-embed-text 建立 FAQ 向量資料庫，實現語意相似度檢索。

### 功能

- FAQ知識庫搜尋
- 語意比對
- 智慧問答準備

---

# 🔧 本地執行步驟

## 1. 啟動 Ollama

```bash
ollama run qwen2.5
```

```bash
ollama run nomic-embed-text
```

## 2. 執行主程式

```bash
uv run main.py
```

---

# 📊 實測結果

## Streaming Output 測試

### 使用者提問

```text
商品收到後尺寸不合，可以退貨嗎？
```

### AI 回覆

```text
您好，可以的。

本店提供七天鑑賞期服務，
若商品完整且未使用，
可於期限內申請退貨。

請提供訂單編號，
客服將協助您後續處理。
```

---

## Structured Output 測試

### 顧客評論

```text
商品品質很好，但物流速度偏慢，希望改善。
```

### 分析結果

```json
{
  "sentiment": "positive",
  "category": "物流",
  "priority": "medium"
}
```

---

## Tool Calling 測試

### 使用者問題

```text
商品原價 2500 元，85 折後多少？
```

### 工具呼叫

```python
calculate_discount(2500, 0.85)
```

### 回覆結果

```text
折扣後價格：2125 元
```

---

## Embedding Search 測試

### 使用者問題

```text
退款需要多久？
```

### FAQ 相似度搜尋結果

```text
退款處理流程
Similarity Score: 0.93
```

### AI 回覆

```text
退款完成後約需 3~7 個工作天。
```

---

# AI 工具使用說明

## Ollama

用途：

- 本地部署大型語言模型
- 離線執行 AI 推理
- 降低 API 成本

---

## Qwen2.5

用途：

- 客服對話生成
- 評論分析
- JSON 結構化輸出

---

## Nomic Embed Text

用途：

- FAQ 文件向量化
- 語意相似度搜尋
- Embedding 建立

---

## ChatGPT

協助內容：

- 系統架構規劃
- 程式開發諮詢
- README 文件整理
- Debug 與錯誤排除

---

# 📁 專案結構

```text
ai-platform-midterm/
│
├── src/
├── docs/
├── .github/
│   └── workflows/
├── main.py
├── test_app.py
├── Dockerfile
├── pyproject.toml
└── README.md
```
