# 電商智慧客服與評價分析系統 (AI-Platform-Midterm)

本專案為 AI Platform 期中專案，使用 Python、Ollama、Qwen2.5 與 Nomic Embed Text 建立一套模擬電商客服情境的 AI 系統，展示大型語言模型（LLM）在客服回覆、結構化分析、工具呼叫與向量嵌入搜尋等應用。

---

# 專案目標

本系統透過本地部署的大型語言模型，實作以下 AI 核心技術：

- Streaming Output（串流輸出）
- Structured Output（結構化輸出）
- Tool Calling（工具呼叫）
- Embedding（向量嵌入）

並模擬電商客服實際應用場景，完成智慧客服與 FAQ 搜尋系統。

---

# 系統架構

```text
使用者
    │
    ▼
 Python Application
 (main.py)
main.py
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
# 開發環境

## 作業系統

- Windows 11
- WSL2 Ubuntu 24.04

## 開發工具

- VS Code
- Git
- GitHub

## AI 技術

- Ollama
- Qwen2.5
- Nomic Embed Text
- Structured Output
- Tool Calling
- Embedding

---

# 核心功能

## 1. Streaming Output

使用 Qwen2.5 串流輸出客服回覆內容，模擬真實客服逐字回覆效果。

### 功能特色

- 即時文字輸出
- 提升互動體驗
- 模擬真人客服服務

---

## 2. Structured Output

將顧客評論轉換為標準 JSON 格式。

### 功能

- 情緒分析
- 問題類別判斷
- 優先等級分析
將顧客評論自動分析並轉換為 JSON 格式。

### 功能特色

- 情緒分析
- 問題分類
- 優先級判斷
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

透過 AI 呼叫折扣計算工具，自動計算商品折扣價格。

### 功能特色

- 工具調用
- 折扣試算
- 商業應用整合

---

## 4. Embedding

利用 Nomic Embed Text 建立 FAQ 向量。

### 功能特色

- 向量化文字
- FAQ 搜尋
- 語意相似度比對

---

# AI 工具使用說明

## Ollama

用途：

- 本地部署大型語言模型
- 提供 AI 推論服務
- 避免依賴雲端 API

---

## Qwen2.5

用途：

- 客服對話生成
- 結構化資料產出
- 工具呼叫

---

## Nomic Embed Text

用途：

- FAQ 文件向量化
- Embedding 建立
- 語意搜尋

---

## ChatGPT

協助內容：

- 系統架構規劃
- README 文件整理
- 程式除錯建議
- 技術文件撰寫

---

# 實測結果

以下結果為實際執行：

```bash
uv run main.py
```

所得輸出。

## 執行結果截圖
![執行結果](docs/demo-result.png)

---

# 📊 功能實測結果

## 功能 1：Streaming Output（智慧客服即時回覆）

### 顧客提問

```text
請問你們的退換貨政策是什麼？請用親切的語氣簡短說明。
```

### 客服回覆

```text
當然可以！我們非常樂意幫助您。

關於我們的退換貨政策，基本上，
您可以在收到商品後的14天內與我們聯繫，
提出退換貨申請。

請確保商品未經使用且保持原包裝完好，
我們將會為您提供免費退貨服務。

若有任何問題或需要更多幫助，
請隨時告訴我們！

希望這樣能讓您感到安心並享受購物體驗。
```

---

## 功能 2：Structured Output（顧客評價自動分類）

### 原始評價

```text
這款外套品質很好，布料摸起來很舒服，
但物流太慢了等了足足一週！
```

### 分析結果（JSON）

```json
{
  "sentiment": "正向",
  "category": "物流服務",
  "priority": "中"
}
```

### 功能說明

利用大型語言模型將非結構化顧客評論自動轉換成 JSON 格式，方便後續資料分析與客服系統整合。

---

## 功能 3：Tool Calling（客服折扣計算器）

### 情境

```text
顧客詢問原價 1500 元的衣服打 85 折是多少錢？
```

### AI 呼叫工具後的回答

```text
您好！

感謝您對我們產品的青睞。

原價1500元的商品打85折後的價格為1275元。

希望這個價格能符合您的預期，
如有任何問題，請隨時聯繫我們。

祝您生活愉快！
```

### 功能說明

展示 AI 透過 Tool Calling 呼叫折扣計算工具並回傳結果的能力。

---

## 功能 4：Embedding（FAQ 相似問題檢索）

### FAQ 標準問題

```text
如何申請退款與退貨？
```

### 顧客實際提問

```text
我想把買的東西退掉要怎麼做？
```

### Embedding 結果

```text
FAQ 向量維度：768

提問向量維度：768

向量數值範例（前 5 維）：

[-0.009752884,
 0.0029715467,
 -0.15243931,
 0.013504963,
 0.04399067]
```

### 功能說明

使用 Nomic Embed Text 建立文字向量，作為 FAQ 語意搜尋與 RAG 應用的基礎。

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
## 功能 4：Embedding

### FAQ

```text
如何申請退款與退貨？
```

### 使用者提問

```text
我想把買的東西退掉要怎麼做？
```

### 向量結果

```text
FAQ 向量維度：768

提問向量維度：768

向量數值範例：

[-0.009752884,
 0.0029715467,
 -0.15243931,
 0.013504963,
 0.04399067]
```

---

# GitHub Actions Workflow

本專案使用 GitHub Actions 實作自動化部署與測試。

## deploy.yml

用途：

- 自動部署 GitHub Pages
- 更新前端網站內容

---

## pytest.yml

功能：
用途：

- 執行自動化測試
- 驗證程式功能是否正常

---

# 📁 專案結構
# 本地執行方式

## 1. 啟動 Ollama

```bash
ollama serve
```

確認模型存在：

```bash
ollama list
```

輸出：

```text
nomic-embed-text:latest
qwen2.5:latest
```

---

## 2. 執行專案

```bash
uv run main.py
```

---

# 專案結構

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
# 使用技術

- Python
- Ollama
- Qwen2.5
- Nomic Embed Text
- Structured Output
- Tool Calling
- Embedding
- WSL2
- GitHub Actions
- GitHub Pages
- Docker
