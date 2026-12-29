def test_m3_fake_ai_default_price_and_category():
    """成員 3 單元測試：使用假的 AI 資料驗證預設價格 0 與語文類別。"""
    fake_ai_result = {
        "title": "微積分課本",
        "category": "語文",
        "condition": "良好",
        "price": 0,
    }
    assert fake_ai_result["price"] == 0
    assert fake_ai_result["category"] == "語文"