"""設定：各種清單、字數上限、價格範圍、模型名稱、資料庫檔名。這裡不放任何邏輯。"""

CATEGORIES = [
    "程式設計",
    "數學",
    "管理",
    "通識",
    "經濟",
    "語文",
    "物理",
    "設計",
    "其他",
]

CONDITIONS = ["全新", "良好", "普通"]
DEFAULT_CONDITION = "普通"

PRICE_MIN = 1
PRICE_MAX = 2000

MAX_DESCRIPTION_LENGTH = 200

MODEL_NAME = "openai/gpt-oss-20b"
DB_PATH = "books.db"

UNKNOWN = "未知"
ALL_CATEGORIES = "全部"
