import ai_parser
import service


def test_post_listing_with_fake_ai(tmp_path):
    db = str(tmp_path / "t.db")
    service.setup(db)
    msg = service.post_listing(db, "微積分課本八成新，賣 300 元", ai_parser.make_fake_ask())
    assert msg.startswith("已刊登 1 號：微積分（數學，良好，300 元）")


def test_empty_description(tmp_path):
    db = str(tmp_path / "t.db")
    service.setup(db)
    assert service.post_listing(db, "   ", ai_parser.make_fake_ask()) == "請輸入刊登內容。"
