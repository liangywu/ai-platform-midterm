# 電商智慧客服與評價分析系統 (AI-Platform-Midterm)

本專案為 AI Platform 期中專案，使用 Python（uv）、Ollama、Qwen2.5 與 Nomic Embed Text 建立模擬電商客服情境的 AI 系統，展示大型語言模型（LLM）在客服即時回覆、顧客評價結構化分析、折扣工具呼叫與 FAQ 向量嵌入搜尋的實際應用。

- **GitHub Repository**：https://github.com/liangywu/ai-platform-midterm
- **GitHub Pages 作品頁**：https://liangywu.github.io/ai-platform-midterm/

---

## 專案目標與核心技術

本系統透過本地部署的大型語言模型，實作以下四項核心 AI 能力：

1. **Streaming Output（串流輸出）**：使用 Qwen2.5 逐字串流輸出客服回覆內容，降低等待感並模擬真人客服即時互動體驗。
2. **Structured Output（結構化輸出）**：將非結構化的顧客評論自動進行情緒分析、問題分類與優先級判斷，輸出標準 JSON 格式供系統整合。
3. **Tool Calling（工具呼叫）**：讓 LLM 根據顧客提問自動判斷並呼叫本地折扣計算函式，取得精確計算結果後再組織回覆。
4. **Embedding Search（向量嵌入搜尋）**：透過 `nomic-embed-text` 將 FAQ 標準問題與顧客提問轉換為 768 維向量，作為語意相似度檢索與 RAG 應用基礎。

---

## 系統架構

```text
使用者
  │
  ▼
Python Application (main.py)
  ├── 1. Streaming Output（智慧客服即時回覆）
  ├── 2. Structured Output（顧客評價自動分類）
  ├── 3. Tool Calling（客服折扣計算器）
  └── 4. Embedding Search（FAQ 相似問題檢索）
        │
        ▼
      Ollama（本地模型推論服務）
      ├── qwen2.5:latest
      └── nomic-embed-text:latest
```

---

## 開發環境與使用技術

- **作業系統與開發環境**：Windows 11、WSL2 Ubuntu 24.04、VS Code、Docker
- **程式與套件管理**：Python、uv、pytest
- **AI 模型與核心技術**：Ollama、Qwen2.5、Nomic Embed Text、Streaming Output、Structured Output、Tool Calling、Embedding
- **CI/CD 與部署**：Git、GitHub、GitHub Actions、GitHub Pages

---

## 本地執行方式

### 1. 啟動 Ollama 並確認模型
```bash
ollama serve
ollama pull qwen2.5
ollama pull nomic-embed-text
ollama list
```
確認輸出包含 `nomic-embed-text:latest` 與 `qwen2.5:latest`。

### 2. 安裝相依套件並執行主程式
```bash
uv sync
uv run main.py
```

### 3. 執行自動化測試
```bash
uv run pytest
```

---

## 功能實測結果

以下為實際執行 `uv run main.py` 所得之完整輸出與畫面截圖。

### 執行結果截圖
![執行結果](docs/demo-result.png)

---

### 功能 1：Streaming Output（智慧客服即時回覆）

* **顧客提問**：
```text
請問你們的退換貨政策是什麼？請用親切的語氣簡短說明。
```

* **客服串流回覆**：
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

### 功能 2：Structured Output（顧客評價自動分類）

* **原始評價**：
```text
這款外套品質很好，布料摸起來很舒服，
但物流太慢了等了足足一週！
```

* **分析結果（JSON）**：
```json
{
  "sentiment": "正向",
  "category": "物流服務",
  "priority": "中"
}
```

---

### 功能 3：Tool Calling（客服折扣計算器）

* **情境提問**：
```text
顧客詢問原價 1500 元的衣服打 85 折是多少錢？
```

* **AI 呼叫工具後的回答**：
```text
您好！

感謝您對我們產品的青睞。

原價1500元的商品打85折後的價格為1275元。

希望這個價格能符合您的預期，
如有任何問題，請隨時聯繫我們。

祝您生活愉快！
```

---

### 功能 4：Embedding（FAQ 相似問題檢索）

* **FAQ 標準問題**：
```text
如何申請退款與退貨？
```

* **顧客實際提問**：
```text
我想把買的東西退掉要怎麼做？
```

* **Embedding 輸出結果**：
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

---

## GitHub Actions 自動化流程

本專案於 `.github/workflows/` 配置兩個自動化 Workflow：

1. **`deploy.yml`（GitHub Pages 自動部署）**：當程式碼推送（push）至 `main` 分支時，自動透過 `actions/configure-pages` 與 `actions/upload-pages-artifact` 將 `./docs` 目錄部署至 GitHub Pages。
2. **`pytest.yml`（自動化單元測試）**：在 Push 或 Pull Request 至 `main` 分支時，自動建立 Python 環境、安裝 `pytest` 並執行測試，確保程式邏輯正確。

---

## AI 工具使用說明

### 1. 使用了什麼工具
- **開發輔助 AI 工具**：ChatGPT
- **本地推論模型工具**：Ollama（運行 `Qwen2.5` 與 `Nomic Embed Text`）

### 2. 用在哪裡
- **系統架構與程式開發**：使用 ChatGPT 規劃電商智慧客服四大模組架構，並輔助生成 `main.py` 呼叫 Ollama API（串流輸出、JSON 結構化輸出、Tool Calling 與 Embedding）的基礎程式碼與 `test_app.py` 測試架構。
- **CI/CD 設定與文件整理**：使用 ChatGPT 協助撰寫 GitHub Actions（`deploy.yml`、`pytest.yml`）YAML 設定檔、GitHub Pages 展示頁（`docs/index.html`）排版與 `README.md` 技術文件結構。
- **核心推論任務**：使用 Ollama 本地部署 `Qwen2.5` 處理客服生成、評價分類與工具呼叫，並以 `Nomic Embed Text` 產生 768 維文字向量。

### 3. 自己修改或驗證了什麼
- **修正模型 Prompt 與輸出穩定性**：ChatGPT 初始生成的結構化輸出程式偶爾會回傳多餘文字導致 JSON 解析失敗；我手動修改了 System Prompt 與格式限制參數，確保 `Qwen2.5` 穩定輸出純淨的 `sentiment`、`category`、`priority` JSON 欄位。
- **修正 Tool Calling 函式定義與參數**：調整折扣計算工具的參數型別與說明文字，避免模型在計算 85 折（`0.85`）時傳入錯誤比例，並驗證模型確實透過工具回傳 `1275` 元而非自行估算。
- **排解環境與自動化部署路徑**：在 WSL2 Ubuntu 24.04 環境手動安裝並啟動 Ollama 服務、下載模型並執行 `uv run main.py` 逐一驗證四項功能輸出；同時修正 `deploy.yml` 的部署來源路徑為 `./docs` 及網頁圖片相對路徑，確認 GitHub Actions 執行綠燈且 GitHub Pages 作品頁與實測截圖皆正常顯示。

---

## 專案結構

```text
ai-platform-midterm/
├── .github/
│   └── workflows/
│       ├── deploy.yml             # GitHub Pages 自動部署 Workflow
│       └── pytest.yml             # Pytest 自動化測試 Workflow
├── docs/
│   ├── demo-result.png            # 實測執行結果截圖
│   └── index.html                 # GitHub Pages 作品展示頁
├── src/
│   └── ai_platform_final/
│       └── __init__.py
├── .env.example
├── .gitignore
├── .python-version
├── Dockerfile
├── main.py                        # 主程式（串流、結構化輸出、工具呼叫、Embedding）
├── pyproject.toml
├── test_app.py                    # 自動化測試檔案
├── uv.lock
└── README.md
```
