# 電商智慧客服與評價分析系統（AI-Platform-Midterm）

用 Python（uv）呼叫本地 Ollama 模型，模擬電商客服的四個情境：串流回覆、評價自動分類、折扣計算工具呼叫、FAQ 語意檢索。每項功能都記錄實際的延遲與 token 數。

- **GitHub Repository**：https://github.com/liangywu/ai-platform-midterm
- **GitHub Pages 作品頁**：https://liangywu.github.io/ai-platform-midterm/

---

## 1. 做了什麼

| 功能 | 情境 | 實作方式（在 `main.py`） |
|---|---|---|
| Streaming Output | 顧客問退換貨政策，客服逐字回覆 | `chat(stream=True)`；system prompt 附上店家規定，避免模型自己編政策；量 TTFT 與每秒 token 數 |
| Structured Output | 顧客評價自動分類 | 用 Pydantic 定義 `ReviewAnalysis`，把 JSON schema 傳給 `format=`；回傳後再用 `model_validate_json` 驗證，選項外的值會直接報錯 |
| Tool Calling | 顧客問 1500 元打 85 折多少錢 | 把 `calculate_discount` 交給 `tools=`，**由模型決定**要不要呼叫、帶什麼參數；程式執行工具後以 `role=tool` 回填，最多 3 回合 |
| Embedding | 顧客口語提問對應到 FAQ 標準問題 | `nomic-embed-text` 把 5 題 FAQ 與提問轉成向量，算 cosine 相似度並排名 |

```text
使用者
  │
  ▼
main.py ──► Ollama（本地）
  │          ├── qwen2.5          串流、結構化輸出、工具呼叫
  │          └── nomic-embed-text FAQ 向量
  ├── calculate_discount()  ← 模型提出 tool_call，由程式執行
  └── 輸出 docs/run-output.txt、docs/run-summary.json、README 實測區塊
```

## 2. 怎麼執行

環境：Windows 11 + WSL2 Ubuntu 24.04、Python 3.12、uv、Ollama。

```bash
# 1. 下載模型（Ollama 已安裝並啟動）
ollama pull qwen2.5
ollama pull nomic-embed-text
ollama list            # 要看到 qwen2.5:latest 與 nomic-embed-text:latest

# 2. 安裝相依並執行（可先 cp .env.example .env 修改模型名稱；不需要任何 API 金鑰）
uv sync
uv run main.py

# 3. 單元測試（不需要 Ollama）
uv run pytest -v
```

`uv run main.py` 跑完會自動：
- 把完整終端機輸出存到 `docs/run-output.txt`（作品頁直接顯示這個檔案）
- 把每項功能的延遲與 token 數存到 `docs/run-summary.json`
- 更新本 README 下方「實測結果」區塊

用 Docker 執行（Ollama 跑在主機上）：

```bash
docker build -t ai-platform-midterm .
docker run --rm ai-platform-midterm
```

## 3. 實測結果

以下區塊由 `uv run main.py` 自動寫入，是程式實際的完整輸出，沒有人工修改。

<!-- RESULTS:START -->
```text
========================================
  電商智慧客服與評價分析系統（AI 平台期中作業）
========================================
執行時間：2026-12-05 00:06:12｜Linux 6.18.58.1-microsoft-standard-WSL2
對話模型：qwen2.5｜Embedding 模型：nomic-embed-text

=== 功能 1：Streaming Output（智慧客服即時回覆）===
顧客提問：請問你們的退換貨政策是什麼？請用親切的語氣簡短說明。
客服回覆：親愛的顧客您好，

感謝您選擇我們的商店！我們的退換貨政策如下：

1. 您可以在收到商品後的7天內申請退換貨（鑑賞期）。
2. 商品需保持未使用、吊牌與包裝完整，貼身衣物不接受退貨。
3. 若商品有瑕疵或我們寄錯商品，我們將負擔運費；反之，個人因素退貨需自付60元運費。
4. 您可以透過會員中心 → 訂單查詢 → 申請退貨來進行申請。
5. 我們收到退貨後，會於5個工作天內完成退款。

如有任何問題，歡迎隨時聯繫我們！希望您能滿意我們的服務。

祝您生活愉快！

[實測] TTFT 42.50s｜總時間 73.21s｜輸入 175 tokens｜輸出 171 tokens｜約 5.6 tokens/s

=== 功能 2：Structured Output（顧客評價自動分類）===
原始評價：這款外套品質很好，布料摸起來很舒服，但物流太慢了等了足足一週！
模型原始輸出：{
  "sentiment": "混合",
  "category": "商品品質",
  "priority": "高",
  "summary": "顧客對外套的品質和布料質感感到滿意，但對物流速度不滿。"
}
Pydantic 驗證通過，分析結果：
{
  "sentiment": "混合",
  "category": "商品品質",
  "priority": "高",
  "summary": "顧客對外套的品質和布料質感感到滿意，但對物流速度不滿。"
}

[實測] 延遲 13.23s｜輸入 61 tokens｜輸出 55 tokens

=== 功能 3：Tool Calling（客服折扣計算器）===
顧客提問：原價 1500 元的外套打 85 折是多少錢？
第 1 回合：模型要求呼叫 calculate_discount({"price": 1500, "discount_percent": 85}) → 工具回傳 1275
第 2 回合：模型沒有再呼叫工具，產生最終回答
最終回答：原價1500元的外套打85折後是1275元。

[實測] 延遲 25.14s｜工具呼叫 1 次｜輸入 528 tokens｜輸出 53 tokens

=== 功能 4：Embedding（FAQ 相似問題檢索）===
顧客提問：我想把買的東西退掉要怎麼做？
向量維度：768｜FAQ 數量：5
cosine 相似度排名：
  1. 0.7004  會員點數怎麼使用？
  2. 0.6982  如何申請退款與退貨？
  3. 0.6940  有哪些付款方式？
  4. 0.6927  可以修改收件地址嗎？
  5. 0.5983  訂單出貨後多久會送達？
→ 最相近的標準問題：會員點數怎麼使用？

[實測] 延遲 2.41s（6 段文字一次送出）｜輸入 74 tokens

========== 實測摘要 ==========
功能                       延遲(s)    輸入tokens    輸出tokens
Streaming                73.21         175         171
Structured Output        13.23          61          55
Tool Calling             25.14         528          53
Embedding                 2.41          74           0
本地模型推論，API 費用 0 元。
```
<!-- RESULTS:END -->

執行畫面截圖：

![執行結果](docs/demo-result.png)

## 4. 自動化流程（GitHub Actions）

| Workflow | 觸發 | 做什麼 |
|---|---|---|
| `deploy.yml` | push 到 `main` | 把 `docs/` 部署到 GitHub Pages |
| `pytest.yml` | push、pull request 到 `main` | 用 uv 安裝相依，執行 `test_app.py` 的 10 個單元測試 |

單元測試涵蓋：折扣計算與錯誤輸入、工具派發（含未知工具與錯誤參數）、cosine 相似度與 FAQ 排名、評價 schema 接受「混合」並拒絕選項外的值。測試不呼叫模型，所以 CI 不需要安裝 Ollama。

## 5. AI 使用說明

### 用了什麼工具
- **ChatGPT**：第一版程式、workflow 與網頁的草稿。
- **Claude**：依老師評語檢查第一版並協助改寫（見下方）。
- **Ollama**：本地執行 `qwen2.5` 與 `nomic-embed-text`，是程式本身呼叫的模型。

### 用在哪裡
- ChatGPT：規劃四個功能、產生 `main.py` 初版、`deploy.yml`、`pytest.yml` 與 `docs/index.html` 的版面。
- Claude：找出第一版的問題，協助改寫 `main.py`、`test_app.py`、`pytest.yml`、README 與作品頁。

### 自己修改或驗證了什麼
老師評語指出「宣稱多種技術、結果只有一句、沒有實際輸出」。重新檢查後發現第一版確實有這些問題，修正如下：

| 第一版的問題 | 修正 |
|---|---|
| 工具呼叫其實是程式先算好 1275 再叫模型講出來，模型沒有呼叫工具 | 改成把工具交給模型，由模型提出 `tool_calls`，程式執行後回填；輸出會印出模型要求的工具名稱與參數 |
| 評價明明有抱怨，結構化輸出卻判成「正向」；只用 `format="json"`，欄位沒有驗證 | 改用 Pydantic schema 限制選項（加入「混合」），回傳後再驗證 |
| Embedding 只印出向量維度，沒有真的做「相似問題檢索」 | 加入 5 題 FAQ，計算 cosine 相似度並排名 |
| 退換貨政策（14 天）是模型自己編的 | system prompt 附上店家規定，要求只根據規定回答 |
| README 的執行結果是手動整理過的，和實際輸出不一致 | 程式自動把完整輸出寫進 README 與作品頁 |
| 單元測試只有 `assert True` | 改成 10 個測試，實際檢查程式邏輯 |
| 沒有延遲、token 等實測數據 | 每項功能記錄延遲與 token 數，並輸出摘要表 |

驗證方式：在 WSL2 上執行 `uv run main.py`，逐項對照輸出（工具呼叫那段要看到 `calculate_discount(...)` 與回傳值、評價分析要顯示「Pydantic 驗證通過」）；執行 `uv run pytest -v` 確認 10 個測試通過；push 後確認兩個 workflow 都是綠燈、作品頁顯示最新的實測輸出。

## 6. 專案結構

```text
ai-platform-midterm/
├── .github/workflows/
│   ├── deploy.yml          # GitHub Pages 自動部署
│   └── pytest.yml          # 單元測試
├── docs/
│   ├── index.html          # 作品頁
│   ├── demo-result.png     # 執行畫面截圖
│   ├── run-output.txt      # 執行後自動產生：完整輸出
│   └── run-summary.json    # 執行後自動產生：實測數據
├── src/ai_platform_final/__init__.py
├── .dockerignore
├── .env.example
├── .gitignore
├── .python-version
├── Dockerfile
├── main.py                 # 四項功能與實測紀錄
├── pyproject.toml
├── test_app.py             # 單元測試
└── uv.lock
```
