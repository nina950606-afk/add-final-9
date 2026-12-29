"""應用邏輯：各種情況的檢查與訊息、價格檢查、書況預設值、排序規則、已售出不能再標記。
這一層不寫 SQL，也不直接呼叫 AI 服務或畫面套件。"""
import ai_parser
import repository as repo
from config import (
    ALL_CATEGORIES,
    DEFAULT_CONDITION,
    MAX_DESCRIPTION_LENGTH,
    PRICE_MAX,
    PRICE_MIN,
    UNKNOWN,
)


def setup(db_path):
    """啟動時建立資料表。"""
    repo.init_db(db_path)


def post_listing(db_path, description, ask_fn):
    """刊登二手書，回傳要顯示在畫面上的訊息。"""
    description = (description or "").strip()
    if not description:
        return "請輸入刊登內容。"
    if len(description) > MAX_DESCRIPTION_LENGTH:
        return f"描述太長，請在 {MAX_DESCRIPTION_LENGTH} 字以內。"

    try:
        reply = ask_fn(description)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。"
    if not reply:
        return "AI 暫時無法回應，請稍後再試。"

    fields = ai_parser.parse_reply(reply)
    title = fields["title"]
    category = fields["category"]
    condition = fields["condition"]
    price = fields["price"]

    if not title or title == UNKNOWN:
        return "請寫出書名。"
    if category == UNKNOWN:
        return "請說明是哪一類的書（例如：程式設計、數學、管理）。"
    if not isinstance(price, int) or not (PRICE_MIN <= price <= PRICE_MAX):
        return f"請寫出 {PRICE_MIN} 到 {PRICE_MAX} 元的價格。"
    if condition == UNKNOWN:
        condition = DEFAULT_CONDITION

    new_id = repo.add_listing(db_path, description, title, category, condition, price)
    return f"已刊登 {new_id} 號：{title}（{category}，{condition}，{price} 元）。請於 7 天內與買家面交。"


def search(db_path, category):
    """查詢尚未售出的書。回傳 (表格資料, 訊息)。依價格由低到高，同價格依編號由小到大。"""
    cat = None if (not category or category == ALL_CATEGORIES) else category
    items = repo.find_unsold(db_path, cat)
    items.sort(key=lambda it: (it["price"], it["id"]))
    rows = [[it["id"], it["title"], it["category"], it["condition"], it["price"]] for it in items]
    if not rows:
        return [], "目前沒有符合的二手書。"
    return rows, f"共 {len(rows)} 本。"


def mark_sold(db_path, listing_id):
    """標記已售出，回傳訊息。"""
    try:
        listing_id = int(listing_id)
    except (TypeError, ValueError):
        return f"找不到 {listing_id} 號刊登。"
    item = repo.get_listing(db_path, listing_id)
    if item is None:
        return f"找不到 {listing_id} 號刊登。"
    if item["sold"]:
        return f"{listing_id} 號已經售出了。"
    repo.mark_sold(db_path, listing_id)
    return f"{listing_id} 號已標記為售出。"
