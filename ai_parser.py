"""AI 呼叫與解讀：讀取 API key、呼叫 Groq、把 AI 的回覆整理成欄位；另外提供假的 AI。
這一層不寫 SQL、不做畫面。"""
import os
import re

from config import CATEGORIES, CONDITIONS, MODEL_NAME, UNKNOWN


def build_prompt():
    """給 AI 的指令。"""
    return (
        "你是二手教科書交換平台的助手。請從使用者的一句話判斷四個欄位：\n"
        "書名、科目類別、書況、價格。\n"
        f"類別只能是：{'、'.join(CATEGORIES)}；看不出來就寫「{UNKNOWN}」。\n"
        f"書況只能是：{'、'.join(CONDITIONS)}；看不出來就寫「{UNKNOWN}」。\n"
        "價格只寫阿拉伯數字（整數），不要加「元」。\n"
        "描述中沒有寫價格時，價格寫 0。\n"
        "只回一行，四個欄位用直線符號 | 隔開：書名|類別|書況|價格\n"
        "例如：微積分|數學|良好|300\n"
        "不要有任何其他說明文字。"
    )


def _load_api_key():
    """從環境變數或 .env 讀取 GROQ_API_KEY（key 絕對不能寫進程式）。"""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass
    return os.environ.get("GROQ_API_KEY", "")


def make_groq_ask():
    """真的 AI：回傳一個 ask(使用者的話) -> AI 回覆字串 的函式。失敗時丟出例外。"""
    from groq import Groq

    client = Groq(api_key=_load_api_key())

    def ask(user_text):
        resp = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": build_prompt()},
                {"role": "user", "content": user_text},
            ],
        )
        return (resp.choices[0].message.content or "").strip()

    return ask


# ---- 假的 AI：不連網、不需要 key，測試與沒有 key 時使用 ----
_FAKE_CATEGORY_WORDS = {
    "程式設計": ["程式", "Python", "python", "Java", "C++", "資料結構", "演算法"],
    "數學": ["微積分", "線性代數", "統計", "離散數學", "數學"],
    "管理": ["管理", "會計", "行銷", "財務"],
    "通識": ["通識", "哲學", "歷史", "藝術"],
}
_FAKE_BOOK_WORDS = ["原文書", "教科書", "課本", "講義", "書"]


def make_fake_ask():
    """假的 AI：用關鍵字猜欄位，回傳和真的 AI 相同格式的一行字。"""

    def ask(user_text):
        title = UNKNOWN
        for word in _FAKE_BOOK_WORDS:
            pos = user_text.find(word)
            if pos > 0:
                title = user_text[:pos].strip()
                break

        category = UNKNOWN
        for cat, words in _FAKE_CATEGORY_WORDS.items():
            if any(w in user_text for w in words):
                category = cat
                break

        if "全新" in user_text:
            condition = "全新"
        elif "成新" in user_text or "良好" in user_text:
            condition = "良好"
        elif "普通" in user_text:
            condition = "普通"
        else:
            condition = UNKNOWN

        m = re.search(r"(\d+)\s*元", user_text)
        price = m.group(1) if m else "0"

        return f"{title}|{category}|{condition}|{price}"

    return ask


def make_ask():
    """有 key 就用 Groq，沒有 key 就用假的 AI。"""
    if _load_api_key():
        return make_groq_ask()
    return make_fake_ask()


def parse_reply(reply):
    """把 AI 回覆整理成欄位（不直接相信 AI，對照清單）。
    回傳 {"title", "category", "condition", "price"}；price 不是整數時為 None。"""
    parts = [p.strip() for p in (reply or "").strip().split("|")]
    parts += [""] * (4 - len(parts))
    title, category, condition, price_text = parts[:4]

    if title == UNKNOWN:
        title = ""
    if category not in CATEGORIES:
        category = UNKNOWN
    if condition not in CONDITIONS:
        condition = UNKNOWN

    price_text = price_text.replace("元", "").replace(",", "").strip()
    price = int(price_text) if re.fullmatch(r"-?\d+", price_text) else None

    return {"title": title, "category": category, "condition": condition, "price": price}
