# 電商智慧客服與評價分析系統 (AI-Platform-Midterm)

本專案為 AI Platform 期中專案，在 WSL2 環境下使用 Python（uv）結合本地 Ollama 模型（Qwen2.5 與 Nomic Embed Text），打造具備商業實務情境的電商智慧客服與評論分析系統。

系統展示四個生成式 AI 核心技術：

- Streaming Output（串流輸出）
- Structured Output（結構化輸出）
- Tool Calling（工具呼叫）
- Embedding（向量嵌入）

---

# 🎯 專案目標

模擬真實電商客服應用情境，透過大型語言模型（LLM）實現：

- 即時客服對話
- 顧客評論分析
- 結構化資料產生
- 折扣工具計算
- FAQ語意搜尋

---

# 🏗️ 系統架構

```text
使用者
    │
    ▼
 Python Application
 (main.py)
    │
    ├── Streaming Output
    ├── Structured Output
    ├── Tool Calling
    └── Embedding Search
             │
             ▼
         Ollama
      ┌───────────┐
      │ Qwen2.5   │
      │ Nomic     │
      │ Embed     │
      └───────────┘
```

---

# 🚀 四大核心模組

## 1. Streaming Output

模擬電商智慧客服逐字輸出回覆。

### 功能

- 即時回應使用者問題
- 模擬真人客服體驗
- 展示 LLM 串流生成能力

---

## 2. Structured Output

將顧客評論轉換為標準 JSON 格式。

### 功能

- 情緒分析
- 問題類別判斷
- 優先等級分析
- JSON 結構化輸出

---

## 3. Tool Calling

AI 自動呼叫折扣計算工具。

### 功能

- 商品折扣計算
- 價格查詢
- 自動工具調用

---

## 4. Embedding Search

透過 nomic-embed-text 建立 FAQ 向量資料。

### 功能

- FAQ知識庫建立
- 語意相似度搜尋
- 問答系統預備功能

---

# 🔧 本地執行方式

## 1. 啟動 Ollama

```bash
ollama run qwen2.5
```

```bash
ollama run nomic-embed-text
```

---

## 2. 執行主程式

```bash
uv run main.py
```
## 執行結果截圖

![執行結果](docs/demo-result.png)

---

# 📊 功能實測結果

## Streaming Output

### 使用者輸入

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

## Structured Output

### 顧客評論

```text
商品品質很好，但物流速度偏慢，希望改善。
```

### AI 分析結果

```json
{
  "sentiment": "positive",
  "category": "物流",
  "priority": "medium"
}
```

---

## Tool Calling

### 使用者輸入

```text
原價 2500 元，85折後多少？
```

### 工具呼叫

```python
calculate_discount(price=2500, discount=0.85)
```

### 輸出結果

```text
折扣後價格：2125 元
```

---

## Embedding Search

### 使用者提問

```text
退款需要多久？
```

### FAQ 相似搜尋結果

```text
Top Match：
退款處理流程

Similarity：
0.93
```

### AI 回覆

```text
退款完成後約需 3～7 個工作天。
```

---

# 🤖 AI 工具使用說明

## Ollama

用途：

- 本地部署大型語言模型
- 避免依賴雲端 API
- 提供模型推理能力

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
- 建立 Embedding
- 執行語意搜尋

---

## ChatGPT

協助內容：

- 系統架構規劃
- 程式開發建議
- README 文件撰寫
- Debug 與錯誤排除

---

# ⚙️ GitHub Actions Workflow

本專案使用 GitHub Actions 實現自動化流程。

## deploy.yml

功能：

- 自動部署 GitHub Pages
- 更新展示網站內容

---

## pytest.yml

功能：

- 執行自動化測試
- 驗證程式功能是否正常

---

# 📁 專案結構

```text
ai-platform-midterm/
│
├── .github/
│   └── workflows/
│       ├── deploy.yml
│       └── pytest.yml
│
├── docs/
│   └── index.html
│
├── src/
│   └── ai_platform_final/
│       └── __init__.py
│
├── .env.example
├── .gitignore
├── .python-version
├── Dockerfile
├── main.py
├── pyproject.toml
├── test_app.py
├── uv.lock
└── README.md
```

---

# 📚 使用技術

- Python
- uv
- Ollama
- Qwen2.5
- Nomic Embed Text
- JSON Structured Output
- Embedding
- WSL2
- GitHub Actions
- GitHub Pages
- Docker
