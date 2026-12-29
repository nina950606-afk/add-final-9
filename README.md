# AI 二手教科書交換平台

同學用一句話刊登要賣的二手教科書（例如「微積分課本八成新，賣 300 元」），系統請 AI 判斷書名、科目類別、書況和價格，存進資料庫。買家可以依類別查詢，賣家可以把書標記為已售出。

## 執行方式

```bash
pip install -r requirements.txt
cp .env.example .env      # 在 .env 填入自己的 GROQ_API_KEY（不可 commit）
python ui.py
```

沒有設定 `GROQ_API_KEY` 時，系統會自動改用「假的 AI」（關鍵字判斷），方便測試。
