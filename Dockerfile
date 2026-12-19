# 從一個「已經裝好 Python 3.12」的官方映像檔開始
FROM python:3.12-slim

# 之後的指令都在容器裡的 /app 資料夾執行
WORKDIR /app

# 先複製套件清單並安裝（這一層會被快取，只改程式碼時不用重裝套件）
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 再複製程式碼
COPY app ./app

# 啟動服務：--host 0.0.0.0 讓容器外面連得進來
# 部署平台會用 PORT 環境變數指定埠號，沒有的話用 8000
CMD ["sh", "-c", "exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
