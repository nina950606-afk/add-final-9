import sqlite3
import service


def _init_test_db(db_path: str) -> None:
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS listings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            condition TEXT NOT NULL,
            price INTEGER NOT NULL,
            is_sold INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()
    conn.close()


def fake_ai_ok(_description: str) -> str:
    return "微積分|數學|良好|300"


def fake_ai_fail(_description: str) -> str:
    raise RuntimeError("fake AI failure")


def test_publish_appends_handover_notice(tmp_path):
    db_path = str(tmp_path / "test.db")
    _init_test_db(db_path)

    msg = service.post_listing(db_path, "微積分八成新賣300", fake_ai_ok)
    assert "已刊登 1 號" in msg
    assert "請於 7 天內與買家面交。" in msg


def test_publish_ai_failure(tmp_path):
    db_path = str(tmp_path / "test.db")
    _init_test_db(db_path)

    msg = service.post_listing(db_path, "微積分賣300", fake_ai_fail)
    assert msg == "AI 暫時無法回應，請稍後再試。"