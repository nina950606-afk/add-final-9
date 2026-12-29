# AI 二手教科書交換平台

同學用一句話刊登要賣的二手教科書（例如「微積分課本八成新，賣 300 元」），系統請 AI 判斷書名、科目類別、書況和價格，存進資料庫。買家可以依類別查詢，賣家可以把書標記為已售出。

## 執行方式

```bash
pip install -r requirements.txt
cp .env.example .env      # 在 .env 填入自己的 GROQ_API_KEY（不可 commit）
python ui.py
```

沒有設定 `GROQ_API_KEY` 時，系統會自動改用「假的 AI」（關鍵字判斷），方便測試。
## 系統架構

- `config.py`：設定層（科目類別、書況、字數上限、價格範圍、模型名稱、資料庫檔名）
- `ai_parser.py`：AI 層（讀取 API key、呼叫 Groq、整理欄位、提供假的 AI）
- `repository.py`：資料層（所有 SQL 操作：建表、新增、查詢、標記售出）
- `service.py`：應用邏輯層（欄位檢查、錯誤訊息、價格檢查、書況預設值、排序規則）
- `ui.py`：介面層（Gradio 網頁畫面）