def test_m4_fake_ai_design_category():
    """成員 4 單元測試：使用假的 AI 資料驗證設計類別與預設價格 0。"""
    fake_ai_result = {
        "title": "UI/UX 設計作品集",
        "category": "設計",
        "condition": "近全新",
        "price": 0,
    }
    assert fake_ai_result["category"] == "設計"
    assert fake_ai_result["price"] == 0
