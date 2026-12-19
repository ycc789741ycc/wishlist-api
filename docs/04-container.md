# 第 4 章：容器（Docker）

⏱ 約 60 分鐘 ｜ 第二次上課

## 4.0 開場：把環境叫回來（10 分鐘）

隔了一段時間，先把開發環境恢復到可以工作的狀態。這也是工程師放完假回來第一件要做的事。

1. 到 <https://github.com/codespaces>，點你上次的 codespace 打開它
2. 更新程式碼：
   ```bash
   git switch main && git pull
   ```
3. 啟動資料庫：
   ```bash
   docker start wishlist-db
   ```
   如果出現 `No such container`，就用第 3 章的 `docker run ...` 指令重新建立一個。
4. 啟動服務，確認一切正常：
   ```bash
   export DATABASE_URL=postgresql://wish:wish@localhost:5432/wishlist
   uvicorn app.main:app --reload
   ```

> 🧠 **暖身題**：在繼續之前，試著跟講師說明：一個「新增許願」的請求，從 `/docs` 按下 Execute 開始，經過了哪些程式和元件，最後資料存到哪裡？

開一個分支：

```bash
git switch -c feature/docker
```

## 這章的目標

- 了解「在我電腦上可以跑啊！」這個經典問題
- 分清楚 **映像檔（image）** 和 **容器（container）**
- **跟著錯誤訊息**，一行一行寫出 Dockerfile
- 用 `docker compose` 一個指令同時啟動 API + 資料庫

## 4.1 剛剛的開場，其實就是問題所在

回想 4.0 做的事，再加上 Codespaces 幫你做掉的：

1. 安裝 Python 3.12
2. 安裝套件 `pip install -r requirements-dev.txt`
3. 啟動資料庫，記得帳號密碼
4. 設定環境變數 `DATABASE_URL`
5. 執行 `uvicorn ...`

新同事加入、或要把服務放到正式機器上，這些步驟都要再做一次。只要有一點不同（Python 版本不一樣、少裝一個套件），就會出現經典對話：

> 「奇怪，在我電腦上可以跑啊！」

**容器**就是要解決這個問題：把「程式 + 執行它需要的所有東西」打包在一起，到哪裡都一樣跑。

## 4.2 映像檔 vs 容器

| | 映像檔 Image | 容器 Container |
|---|---|---|
| 比喻 | 食譜 / 便當的模具 | 照著食譜做出來的菜 / 做好的便當 |
| 比喻 2 | App 的安裝檔 | 正在執行的 App |
| 特性 | 唯讀、可以分享 | 執行中、可以有很多個 |
| 怎麼產生 | `docker build`（照 Dockerfile 建） | `docker run`（從映像檔啟動） |

第 3 章的 `postgres:16` 就是別人做好的映像檔。今天你要做出自己的。

```mermaid
flowchart LR
    D[Dockerfile<br/>食譜] -- docker build --> I[Image<br/>映像檔]
    I -- docker run --> C1[Container 1]
    I -- docker run --> C2[Container 2]
```

## 4.3 步驟 4.1：跟著錯誤訊息寫 Dockerfile

**Dockerfile** 是建置映像檔的食譜。我們不要一次寫完，而是從最少的內容開始，**讓錯誤訊息告訴我們缺什麼**。

先停掉正在跑的 uvicorn（`Ctrl + C`），因為等一下容器也要用 8000 埠。

每一輪都用這兩個指令測試：

```bash
docker build -t wishlist-api .
docker run --rm -p 8000:8000 wishlist-api
```

- `docker build -t wishlist-api .`：照目前資料夾（`.`）的 Dockerfile 建置，映像檔取名 `wishlist-api`
- `docker run --rm -p 8000:8000 wishlist-api`：啟動容器，把它的 8000 埠接到外面；`--rm` 代表停止後自動刪除容器

### 第 1 輪：只告訴它要執行什麼

在專案根目錄（和 `README.md` 同一層）建立檔案 `Dockerfile`（沒有副檔名）：

```dockerfile
CMD ["uvicorn", "app.main:app"]
```

執行 `docker build -t wishlist-api .`，會看到錯誤，關鍵字是：

```
no build stage in current context
```

**錯誤在說什麼？** 映像檔一定要「從某個基礎開始」，就像做菜要先有鍋子。我們沒說要從什麼開始。

**修正**：在第一行加上基礎映像檔，一個已經裝好 Python 3.12 的官方映像檔：

```dockerfile
FROM python:3.12-slim
CMD ["uvicorn", "app.main:app"]
```

### 第 2 輪

`docker build` 成功了！執行 `docker run --rm -p 8000:8000 wishlist-api`：

```
exec: "uvicorn": executable file not found in $PATH
```

**錯誤在說什麼？** 這個映像檔裡只有 Python，沒有我們的套件。在 Codespaces 裡 `uvicorn` 可以用，是因為環境建立時自動跑過 `pip install`。

**修正**：

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
CMD ["uvicorn", "app.main:app"]
```

- `WORKDIR /app`：之後的指令都在容器裡的 `/app` 資料夾執行
- `COPY requirements.txt .`：把套件清單從你的電腦複製進容器
- `RUN pip install ...`：在建置時安裝套件

### 第 3 輪

build、run，這次 uvicorn 啟動了，但是：

```
ModuleNotFoundError: No module named 'app'
```

**錯誤在說什麼？** 找不到 `app` 這個模組。我們只把 `requirements.txt` 複製進去，**程式碼本身沒有複製進去**！

**修正**：在 `RUN` 和 `CMD` 中間加一行：

```dockerfile
COPY app ./app
```

### 第 4 輪：沒有錯誤，但連不進去

build、run，終端機顯示：

```
Uvicorn running on http://127.0.0.1:8000
```

看起來成功了。另開一個終端機測試：

```bash
curl localhost:8000/health
```

結果：

```
curl: (52) Empty reply from server
```

**這次沒有錯誤訊息，要自己找線索**。仔細看剛剛那行：服務聽的是 `127.0.0.1`，也就是 `localhost`。

在容器裡，`localhost` 指的是**容器自己**。服務只接受「從容器內部」來的連線，外面的人當然連不進去。

**修正**：讓服務接受來自任何地方的連線：

```dockerfile
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0"]
```

再試一次 `curl localhost:8000/health`，看到 `{"status":"ok","storage":"memory"}` 就成功了！

> 🧠 **這一輪最接近真實工作**：很多問題不會直接噴錯誤，只是「不會動」。這時候要回頭看 log、看設定，找出「哪裡跟預期不一樣」。

### 第 5 輪：為部署做準備

第 6 章要部署的雲端平台，會用 `PORT` 環境變數告訴程式要聽哪個埠。把 `CMD` 改成：

```dockerfile
CMD ["sh", "-c", "exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
```

`${PORT:-8000}` 的意思是「有 `PORT` 就用它，沒有就用 8000」。

### 完成的 Dockerfile

加上註解後的完整版本：

```dockerfile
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
```

再建立一個 `.dockerignore`，告訴 Docker 哪些檔案不用複製進去：

```
.venv
.git
__pycache__
.pytest_cache
tests
docs
```

### 觀察：快取

隨便改一下 `app/main.py` 的歡迎訊息，再 `docker build` 一次。注意輸出裡的 `CACHED`：安裝套件那一步被跳過了，因為 `requirements.txt` 沒變。這就是為什麼要「先複製套件清單、再複製程式碼」。

```bash
git add .
git commit -m "新增 Dockerfile"
```

> ▶️ **執行結果**：`docker build -t wishlist-api .` 成功，`docker run --rm -p 8000:8000 wishlist-api` 後，`curl localhost:8000/health` 回傳 `{"status":"ok","storage":"memory"}`。

> 🆘 **卡住了？** `git fetch origin && git checkout origin/step/4.1 -- Dockerfile .dockerignore`

## 4.4 步驟 4.2：docker compose，一次啟動全部

現在 API 在容器裡了，但它用的是記憶體。要接資料庫，就得同時管兩個容器，還要設定它們怎麼連線。**docker compose** 讓你把這些寫成一個設定檔。

先移除第 3 章手動建立的資料庫容器，避免混淆：

```bash
docker rm -f wishlist-db
```

### 第 1 輪：把 `docker run` 翻譯成 YAML

建立 `docker-compose.yml`：

```yaml
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: wish
      POSTGRES_PASSWORD: wish
      POSTGRES_DB: wishlist
```

對照第 3 章的指令：

| `docker run` 參數 | `docker-compose.yml` |
|---|---|
| `--name wishlist-db` | `db:`（服務名稱） |
| `-e POSTGRES_USER=wish` | `environment:` 底下 |
| `postgres:16` | `image: postgres:16` |

執行 `docker compose up`，看到 `database system is ready to accept connections` 就代表資料庫起來了。按 `Ctrl + C` 停止。

### 第 2 輪：加上 API

在 `services:` 底下加上 `app`（注意縮排和 `db:` 對齊）：

```yaml
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://wish:wish@localhost:5432/wishlist
```

- `build: .`：用目前資料夾的 Dockerfile 建置
- `ports`：等於 `docker run -p 8000:8000`

啟動：

```bash
docker compose up --build
```

在一大堆輸出中，找到 `app-1` 開頭的錯誤：

```
connection to server at "localhost" ... failed
ERROR:    Application startup failed. Exiting.
```

**錯誤在說什麼？** 連不到 `localhost` 的資料庫。還記得第 4 輪學到的嗎？在容器裡，`localhost` 是**容器自己**，而資料庫在另一個容器。

docker compose 會建立一個內部網路，每個服務可以用**服務名稱**找到彼此。

**修正**：按 `Ctrl + C` 停止，把 `localhost` 改成 `db`：

```yaml
      DATABASE_URL: postgresql://wish:wish@db:5432/wishlist
```

### 第 3 輪：時間差

先把剛剛的容器全部清掉，再重新啟動：

```bash
docker compose down
docker compose up --build
```

這次很可能看到另一個錯誤：

```
psycopg.OperationalError: connection failed: ... Connection refused
ERROR:    Application startup failed. Exiting.
```

**錯誤在說什麼？** 往上捲，會發現 app 啟動的時候，db 還在初始化（`database system is ready to accept connections` 出現在 app 的錯誤**之後**）。兩個容器同時啟動，API 太急了。

**修正**：告訴 compose「怎麼判斷資料庫準備好了」，並讓 app 等它：

```yaml
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: wish
      POSTGRES_PASSWORD: wish
      POSTGRES_DB: wishlist
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U wish -d wishlist"]
      interval: 2s
      retries: 15

  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://wish:wish@db:5432/wishlist
    depends_on:
      db:
        condition: service_healthy
```

`Ctrl + C`，`docker compose down`，再 `docker compose up --build`。這次 app 會等 db 準備好才啟動，看到：

```
[migrate] 套用 001_create_wishes.sql
[migrate] 套用 002_add_priority.sql
Uvicorn running on http://0.0.0.0:8000
```

打開 `/health`，顯示 `"storage": "postgres"`！到 `/docs` 新增幾筆許願。

### 第 4 輪：資料要留下來

`Ctrl + C`，然後：

```bash
docker compose down
docker compose up
```

列出許願：**資料又不見了**。因為 `down` 會刪除容器，資料庫的資料存在容器裡，就一起被刪了。

**修正**：用 **volume**（容器外的儲存空間）存資料。在 `db` 底下加上 `volumes`，並在檔案最下面宣告它：

```yaml
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: wish
      POSTGRES_PASSWORD: wish
      POSTGRES_DB: wishlist
    volumes:
      - db-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U wish -d wishlist"]
      interval: 2s
      retries: 15

  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://wish:wish@db:5432/wishlist
    depends_on:
      db:
        condition: service_healthy

volumes:
  db-data:
```

再試一次：新增許願 → `docker compose down` → `docker compose up` → 資料還在。

### 常用指令

```bash
docker compose up --build      # 建置並啟動全部
docker compose ps              # 看有哪些服務在跑（另開終端機）
docker compose logs app        # 看 app 的紀錄
docker compose exec db psql -U wish -d wishlist   # 進資料庫
docker compose down            # 停止並移除容器（volume 的資料保留）
docker compose down -v         # 連 volume 的資料一起刪掉
```

> 🧠 **新同事 onboarding**：現在新同事只要裝好 Docker，clone 專案後執行 `docker compose up`，就能把整套服務跑起來，不用照著 4.0 的步驟一步步做。

存檔、開 PR：

```bash
git add .
git commit -m "新增 docker compose"
git push -u origin feature/docker
```

到 GitHub 開 PR → merge → `git switch main && git pull`

> ▶️ **執行結果**：`docker compose up --build` 後，log 出現 `[migrate] 套用 001_create_wishes.sql` 和 `002_add_priority.sql`；`/health` 顯示 `"storage": "postgres"`；`docker compose down` 再 `up`，資料還在。

> 🆘 **卡住了？** `git fetch origin && git checkout origin/step/4.2 -- docker-compose.yml`

## 🗣 工程師會這樣說

| 你可能聽到 | 意思 |
|---|---|
| 「我包成 image 了」 | 已經 docker build 好了 |
| 「起一個 container」 | 用 docker run 啟動一個容器 |
| 「本機用 compose 起就好」 | 用 docker compose up 啟動整套開發環境 |
| 「image 推到 registry 了」 | 映像檔上傳到存放區（像映像檔的 GitHub） |
| 「容器掛了，看一下 log」 | 容器停止運作了，看紀錄找原因 |
| 「容器裡連不到 DB」 | 八成是 `localhost` 的問題（你現在知道為什麼了） |
| 「這是環境問題」 | 程式沒錯，但執行環境不一樣導致出錯 |
| 「K8s」 | Kubernetes，管理大量容器的平台（這堂課不會碰到） |

## ✅ 檢查點

- [ ] 我能說明 image 和 container 的差別
- [ ] 我跟著錯誤訊息，一行一行寫出了 Dockerfile
- [ ] 我知道為什麼容器裡不能用 `localhost` 連資料庫
- [ ] 我用 `docker compose up` 同時啟動了 API 和資料庫，而且資料會保留

---

[← 上一章](03-database.md) ｜ [下一章：CI →](05-ci.md)
