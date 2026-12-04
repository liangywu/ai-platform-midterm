"""電商智慧客服與評價分析系統（AI 平台期中作業）

四項功能都真的呼叫本地 Ollama 模型，並記錄實測數據：
  1. Streaming Output：串流客服回覆，量 TTFT（第一個字的時間）與每秒 token 數
  2. Structured Output：用 Pydantic schema 限制輸出，程式驗證欄位
  3. Tool Calling：把工具 schema 交給模型，由模型決定要不要呼叫、帶什麼參數
  4. Embedding：FAQ 向量化後算 cosine 相似度，找出最相近的標準問題

執行完會自動產生：
  - docs/run-output.txt   ：這次執行的完整終端機輸出（GitHub Pages 直接顯示）
  - docs/run-summary.json ：每項功能的延遲與 token 數（GitHub Pages 畫成表格）
  - README.md 的「實測結果」區塊（RESULTS:START 與 RESULTS:END 之間）
"""

import json
import math
import os
import platform
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "qwen2.5")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
MAX_TOOL_ROUNDS = 3  # 工具呼叫迴圈上限，避免模型無限呼叫

ROOT = Path(__file__).parent
DOCS = ROOT / "docs"

# 給客服模型的店家規定：回答必須根據這段，不能自己編政策
STORE_POLICY = """本店退換貨規定：
- 收到商品 7 天內可申請退換貨（鑑賞期）。
- 商品需未使用、吊牌與包裝完整；貼身衣物不接受退貨。
- 瑕疵品或寄錯商品由本店負擔運費；個人因素退貨需自付運費 60 元。
- 申請方式：會員中心 → 訂單查詢 → 申請退貨。退款於收到退貨後 5 個工作天內完成。"""

FAQ = [
    "如何申請退款與退貨？",
    "訂單出貨後多久會送達？",
    "可以修改收件地址嗎？",
    "有哪些付款方式？",
    "會員點數怎麼使用？",
]


# --------------------------------------------------
# 共用小工具（不需要模型，可以單元測試）
# --------------------------------------------------
class Tee:
    """同時輸出到終端機與檔案，讓 run-output.txt 和畫面一模一樣。"""

    def __init__(self, *streams):
        self.streams = streams

    def write(self, text):
        for s in self.streams:
            s.write(text)

    def flush(self):
        for s in self.streams:
            s.flush()


def calculate_discount(price: float, discount_percent: float) -> float:
    """計算折扣後的金額。

    Args:
        price: 商品原價（新台幣）
        discount_percent: 台灣說法的折數換成百分比，例如 85 折填 85、9 折填 90、7 折填 70

    Returns:
        折扣後金額（四捨五入到整數元）
    """
    if price < 0:
        raise ValueError("價格不能是負數")
    if not 0 < discount_percent <= 100:
        raise ValueError("discount_percent 必須在 0 到 100 之間，例如 85 折填 85")
    return round(price * discount_percent / 100)


TOOLS = {"calculate_discount": calculate_discount}


def run_tool(name: str, args: dict) -> str:
    """執行模型要求的工具；錯誤訊息回給模型，而不是讓程式當掉。"""
    if name not in TOOLS:
        return f"錯誤：沒有 {name} 這個工具，可用的有 {', '.join(TOOLS)}"
    try:
        return str(TOOLS[name](**args))
    except Exception as e:
        return f"錯誤：{type(e).__name__}: {e}"


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def rank_faq(query_vec: list[float], faq_vecs: list[list[float]], faqs: list[str]):
    """依 cosine 相似度由高到低排序 FAQ。"""
    scored = [(cosine(query_vec, v), q) for q, v in zip(faqs, faq_vecs)]
    return sorted(scored, reverse=True)


class ReviewAnalysis(BaseModel):
    sentiment: Literal["正向", "負向", "混合"] = Field(
        description="整體情感；同時有優點與抱怨時一定要填「混合」")
    category: Literal["商品品質", "物流服務", "售後客服", "其他"] = Field(
        description="最需要處理的問題分類")
    priority: Literal["高", "中", "低"] = Field(description="客服處理優先級")
    summary: str = Field(description="20 字以內的摘要")


def ns_to_s(ns) -> float:
    return round((ns or 0) / 1e9, 2)


# --------------------------------------------------
# 功能 1：串流輸出 - 智慧客服即時回覆
# --------------------------------------------------
def demo_streaming(chat) -> dict:
    print("=== 功能 1：Streaming Output（智慧客服即時回覆）===")
    question = "請問你們的退換貨政策是什麼？請用親切的語氣簡短說明。"
    print(f"顧客提問：{question}\n客服回覆：", end="", flush=True)

    t0 = time.perf_counter()
    first = None
    last = None
    stream = chat(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "你是電商客服，用繁體中文回答，只能根據以下規定回答，不要自己編規定。\n" + STORE_POLICY},
            {"role": "user", "content": question},
        ],
        stream=True,
        options={"temperature": 0.3},
    )
    for chunk in stream:
        text = chunk.message.content or ""
        if text and first is None:
            first = time.perf_counter()
        print(text, end="", flush=True)
        last = chunk
    total = time.perf_counter() - t0
    ttft = (first or time.perf_counter()) - t0
    out_tokens = last.eval_count or 0
    tps = out_tokens / ns_to_s(last.eval_duration) if last.eval_duration else 0
    print(f"\n\n[實測] TTFT {ttft:.2f}s｜總時間 {total:.2f}s｜輸入 {last.prompt_eval_count} tokens｜"
          f"輸出 {out_tokens} tokens｜約 {tps:.1f} tokens/s\n")
    return {"feature": "Streaming", "latency_s": round(total, 2), "ttft_s": round(ttft, 2),
            "prompt_tokens": last.prompt_eval_count, "output_tokens": out_tokens}


# --------------------------------------------------
# 功能 2：結構化輸出 - 顧客評價情感與分類分析
# --------------------------------------------------
def demo_structured_output(chat) -> dict:
    print("=== 功能 2：Structured Output（顧客評價自動分類）===")
    review = "這款外套品質很好，布料摸起來很舒服，但物流太慢了等了足足一週！"
    print(f"原始評價：{review}")

    t0 = time.perf_counter()
    r = chat(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "你是電商評價分析助理，把顧客評價分類，只輸出符合 schema 的 JSON。"},
            {"role": "user", "content": review},
        ],
        format=ReviewAnalysis.model_json_schema(),  # 用 JSON schema 限制輸出，不只是 format="json"
        options={"temperature": 0},
    )
    dt = time.perf_counter() - t0
    print(f"模型原始輸出：{r.message.content}")
    result = ReviewAnalysis.model_validate_json(r.message.content)  # 欄位或選項不對會直接報錯
    print("Pydantic 驗證通過，分析結果：")
    print(json.dumps(result.model_dump(), ensure_ascii=False, indent=2))
    print(f"\n[實測] 延遲 {dt:.2f}s｜輸入 {r.prompt_eval_count} tokens｜輸出 {r.eval_count} tokens\n")
    return {"feature": "Structured Output", "latency_s": round(dt, 2),
            "prompt_tokens": r.prompt_eval_count, "output_tokens": r.eval_count}


# --------------------------------------------------
# 功能 3：工具呼叫 - 由模型決定呼叫折扣計算工具
# --------------------------------------------------
def demo_tool_calling(chat) -> dict:
    print("=== 功能 3：Tool Calling（客服折扣計算器）===")
    question = "原價 1500 元的外套打 85 折是多少錢？"
    print(f"顧客提問：{question}")

    messages = [
        {"role": "system", "content": "你是電商客服，用繁體中文回答。遇到價格計算一定要呼叫 calculate_discount 工具，不要自己心算。"},
        {"role": "user", "content": question},
    ]
    t0 = time.perf_counter()
    prompt_tokens = output_tokens = 0
    called = []
    answer = ""
    for rnd in range(1, MAX_TOOL_ROUNDS + 1):
        # 把 Python 函式交給 ollama，套件會依型別註記與 docstring 產生工具 schema
        r = chat(model=MODEL_NAME, messages=messages, tools=[calculate_discount],
                 options={"temperature": 0})
        prompt_tokens += r.prompt_eval_count or 0
        output_tokens += r.eval_count or 0
        messages.append(r.message)
        if not r.message.tool_calls:
            answer = r.message.content
            print(f"第 {rnd} 回合：模型沒有再呼叫工具，產生最終回答")
            break
        for call in r.message.tool_calls:
            name, args = call.function.name, dict(call.function.arguments)
            result = run_tool(name, args)
            called.append(name)
            print(f"第 {rnd} 回合：模型要求呼叫 {name}({json.dumps(args, ensure_ascii=False)}) → 工具回傳 {result}")
            messages.append({"role": "tool", "content": result, "tool_name": name})
    else:
        answer = "（超過工具呼叫上限，停止）"
    dt = time.perf_counter() - t0

    print(f"最終回答：{answer}")
    if not called:
        print("⚠ 這次模型沒有呼叫工具：請把這個結果如實寫進 README，或換用支援 tool calling 的模型再跑一次。")
    print(f"\n[實測] 延遲 {dt:.2f}s｜工具呼叫 {len(called)} 次｜輸入 {prompt_tokens} tokens｜輸出 {output_tokens} tokens\n")
    return {"feature": "Tool Calling", "latency_s": round(dt, 2), "tool_calls": len(called),
            "prompt_tokens": prompt_tokens, "output_tokens": output_tokens}


# --------------------------------------------------
# 功能 4：Embedding - FAQ 語意相似度檢索
# --------------------------------------------------
def demo_embedding(embed) -> dict:
    print("=== 功能 4：Embedding（FAQ 相似問題檢索）===")
    query = "我想把買的東西退掉要怎麼做？"
    print(f"顧客提問：{query}")

    t0 = time.perf_counter()
    res = embed(model=EMBED_MODEL, input=FAQ + [query])
    dt = time.perf_counter() - t0
    vecs = res.embeddings
    ranked = rank_faq(vecs[-1], vecs[:-1], FAQ)

    print(f"向量維度：{len(vecs[0])}｜FAQ 數量：{len(FAQ)}")
    print("cosine 相似度排名：")
    for i, (score, q) in enumerate(ranked, 1):
        print(f"  {i}. {score:.4f}  {q}")
    print(f"→ 最相近的標準問題：{ranked[0][1]}")
    print(f"\n[實測] 延遲 {dt:.2f}s（{len(FAQ) + 1} 段文字一次送出）｜輸入 {res.prompt_eval_count} tokens\n")
    return {"feature": "Embedding", "latency_s": round(dt, 2),
            "prompt_tokens": res.prompt_eval_count, "output_tokens": 0}


# --------------------------------------------------
# 把結果寫進 docs/ 與 README
# --------------------------------------------------
def update_readme(output: str) -> None:
    readme = ROOT / "README.md"
    start, end = "<!-- RESULTS:START -->", "<!-- RESULTS:END -->"
    text = readme.read_text(encoding="utf-8")
    if start not in text or end not in text:
        return
    block = f"{start}\n```text\n{output.strip()}\n```\n{end}"
    head, rest = text.split(start, 1)
    readme.write_text(head + block + rest.split(end, 1)[1], encoding="utf-8")


def main():
    from ollama import chat, embed  # 放在這裡：單元測試不需要連到 Ollama

    DOCS.mkdir(exist_ok=True)
    log = open(DOCS / "run-output.txt", "w", encoding="utf-8")
    real_stdout = sys.stdout
    sys.stdout = Tee(real_stdout, log)
    try:
        print("========================================")
        print("  電商智慧客服與評價分析系統（AI 平台期中作業）")
        print("========================================")
        print(f"執行時間：{datetime.now():%Y-%m-%d %H:%M:%S}｜{platform.system()} {platform.release()}")
        print(f"對話模型：{MODEL_NAME}｜Embedding 模型：{EMBED_MODEL}\n")
        stats = [
            demo_streaming(chat),
            demo_structured_output(chat),
            demo_tool_calling(chat),
            demo_embedding(embed),
        ]
        print("========== 實測摘要 ==========")
        print(f"{'功能':<20}{'延遲(s)':>10}{'輸入tokens':>12}{'輸出tokens':>12}")
        for s in stats:
            print(f"{s['feature']:<20}{s['latency_s']:>10}{s['prompt_tokens'] or 0:>12}{s['output_tokens'] or 0:>12}")
        print("本地模型推論，API 費用 0 元。")
    finally:
        sys.stdout = real_stdout
        log.close()

    summary = {"run_at": datetime.now().isoformat(timespec="seconds"), "model": MODEL_NAME,
               "embed_model": EMBED_MODEL, "results": stats}
    (DOCS / "run-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    update_readme((DOCS / "run-output.txt").read_text(encoding="utf-8"))
    print("\n已更新 docs/run-output.txt、docs/run-summary.json 與 README.md 的實測結果區塊。")


if __name__ == "__main__":
    main()
