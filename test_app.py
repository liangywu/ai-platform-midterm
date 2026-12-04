"""單元測試：只測不需要模型的程式邏輯，CI 上不用安裝 Ollama。"""

import pytest
from pydantic import ValidationError

from main import ReviewAnalysis, calculate_discount, cosine, rank_faq, run_tool


def test_discount_85_off():
    assert calculate_discount(1500, 85) == 1275


def test_discount_rounding():
    assert calculate_discount(999, 90) == 899  # 899.1 → 899


def test_discount_rejects_rate_written_as_decimal():
    # 模型若把 85 折傳成 0.85 以外的錯誤格式（例如 850），要報錯而不是算出怪數字
    with pytest.raises(ValueError):
        calculate_discount(1500, 850)


def test_run_tool_dispatch():
    assert run_tool("calculate_discount", {"price": 1500, "discount_percent": 85}) == "1275"


def test_run_tool_unknown_tool_returns_message():
    assert "沒有 refund 這個工具" in run_tool("refund", {})


def test_run_tool_bad_args_returns_message():
    assert run_tool("calculate_discount", {"price": -1, "discount_percent": 85}).startswith("錯誤")


def test_cosine():
    assert cosine([1, 0], [1, 0]) == pytest.approx(1.0)
    assert cosine([1, 0], [0, 1]) == pytest.approx(0.0)


def test_rank_faq_orders_by_similarity():
    ranked = rank_faq([1, 0], [[0, 1], [1, 0.1], [0.5, 0.5]], ["地址", "退貨", "付款"])
    assert [q for _, q in ranked] == ["退貨", "付款", "地址"]


def test_review_schema_accepts_mixed():
    r = ReviewAnalysis.model_validate_json(
        '{"sentiment": "混合", "category": "物流服務", "priority": "中", "summary": "品質好但物流慢"}')
    assert r.sentiment == "混合"


def test_review_schema_rejects_unknown_value():
    with pytest.raises(ValidationError):
        ReviewAnalysis.model_validate_json(
            '{"sentiment": "普通", "category": "物流服務", "priority": "中", "summary": "x"}')
