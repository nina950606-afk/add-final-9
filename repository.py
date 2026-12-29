"""資料：所有 SQL（建表、新增、查詢、標記售出）。這一層沒有商業規則，也不呼叫 AI。"""
import sqlite3


def _connect(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path):
    conn = _connect(db_path)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS listings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            condition TEXT NOT NULL,
            price INTEGER NOT NULL,
            sold INTEGER NOT NULL DEFAULT 0
        )"""
    )
    conn.commit()
    conn.close()


def add_listing(db_path, description, title, category, condition, price):
    conn = _connect(db_path)
    cur = conn.execute(
        "INSERT INTO listings (description, title, category, condition, price) VALUES (?, ?, ?, ?, ?)",
        (description, title, category, condition, price),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return new_id


def get_listing(db_path, listing_id):
    conn = _connect(db_path)
    row = conn.execute("SELECT * FROM listings WHERE id = ?", (listing_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def find_unsold(db_path, category=None):
    """尚未售出的刊登；category 為 None 代表全部。"""
    conn = _connect(db_path)
    if category is None:
        rows = conn.execute("SELECT * FROM listings WHERE sold = 0").fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM listings WHERE sold = 0 AND category = ?", (category,)
        ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def mark_sold(db_path, listing_id):
    conn = _connect(db_path)
    conn.execute("UPDATE listings SET sold = 1 WHERE id = ?", (listing_id,))
    conn.commit()
    conn.close()
