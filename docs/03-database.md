# 第 3 章：資料庫

⏱ 約 70 分鐘 ｜ 第一次上課

## 這章的目標

- 解決「服務一重啟，資料就消失」的問題
- 第一次使用 Docker：一行指令啟動一個 PostgreSQL 資料庫
- 親手用 SQL 建立資料表，再把它寫成 **migration**
- 讀懂同事寫的程式，把你的 API 接上資料庫
- 實作一個需求：幫許願加上「優先度」

先開一個分支：

```bash
git switch main && git pull
git switch -c feature/database
```

## 3.1 什麼是資料庫？

**資料庫**：專門用來「長期、安全地保存資料」的軟體。服務重啟、甚至整台機器重開，資料都還在。

我們用的是 **PostgreSQL**（常簡稱 Postgres），它是一種「關聯式資料庫」，資料長得很像 Excel：

**資料表 `wishes`**

| id | title | description | votes |
|---|---|---|---|
| 1 | 深色模式 | 晚上看比較不刺眼 | 5 |
| 2 | 匯出 Excel | | 3 |

| 資料庫名詞 | Excel 比喻 |
|---|---|
| 資料表 table | 一張工作表 |
| 欄位 column | 一欄（標題列） |
| 一筆資料 row | 一列 |
| SQL | 操作資料庫的語言（像 Excel 公式，但更強大） |

## 3.2 用 Docker 啟動資料庫

安裝資料庫通常很麻煩。用 **Docker**，一行指令就搞定：

```bash
docker run -d --name wishlist-db -e POSTGRES_USER=wish -e POSTGRES_PASSWORD=wish -e POSTGRES_DB=wishlist -p 5432:5432 postgres:16
```

| 參數 | 意思 |
|---|---|
| `docker run` | 啟動一個容器 |
| `-d` | 在背景執行（不佔用終端機） |
| `--name wishlist-db` | 幫這個容器取名字 |
| `-e POSTGRES_USER=wish` 等 | 設定帳號、密碼、資料庫名稱（`-e` 是環境變數） |
| `-p 5432:5432` | 把容器的 5432 埠接到這台電腦的 5432 埠 |
| `postgres:16` | 要用的「映像檔」：官方的 PostgreSQL 第 16 版 |

> 💡 現在先把 Docker 想成「一鍵安裝並啟動軟體的工具」。第 4 章會深入介紹，到時候你還會親手做出自己的映像檔。

確認它在跑：

```bash
docker ps
```

看到 `wishlist-db`、STATUS 是 `Up`，就成功了。

## 3.3 親手操作資料庫

進入資料庫的命令列：

```bash
docker exec -it wishlist-db psql -U wish -d wishlist
```

提示字元變成 `wishlist=#` 之後，依序輸入下面的 SQL（每句結尾都要有分號 `;`）：

```sql
-- 建立資料表
CREATE TABLE wishes (
    id          SERIAL PRIMARY KEY,
    title       TEXT    NOT NULL,
    description TEXT    NOT NULL DEFAULT '',
    votes       INTEGER NOT NULL DEFAULT 0
);
```

| 寫法 | 意思 |
|---|---|
| `SERIAL PRIMARY KEY` | 自動編號，而且是每筆資料的唯一代號 |
| `TEXT` / `INTEGER` | 文字 / 整數 |
| `NOT NULL` | 不可以是空的 |
| `DEFAULT 0` | 沒填的話預設是 0 |

新增、查詢、修改資料：

```sql
INSERT INTO wishes (title) VALUES ('深色模式');
INSERT INTO wishes (title, description) VALUES ('匯出 Excel', '給財務用');

SELECT * FROM wishes;

UPDATE wishes SET votes = votes + 1 WHERE id = 2;

SELECT title, votes FROM wishes ORDER BY votes DESC;
```

> 🧠 **PM 視角**：會一點 SQL 很有用，很多公司的數據分析就是寫 SQL 查資料。`SELECT ... FROM ... WHERE ... ORDER BY` 這四個詞就能回答很多問題。

### 停下來想一想

你剛剛**手動**建了一張資料表。但是：

- 同事的開發環境也需要這張表，他怎麼知道要怎麼建？
- 測試環境、正式環境呢？每次都要有人手動打一次嗎？
- 下個月要加一個欄位，每個環境都要記得去改嗎？會不會有環境漏掉？

答案是：**把資料庫的變更寫成檔案，放進 Git，讓程式自動套用**。這就是 migration。

先把手動建的表刪掉（等一下讓程式來建）：

```sql
DROP TABLE wishes;
```

輸入 `\q` 離開。

## 3.4 步驟 3.2：寫第一個 migration

在 `app` 資料夾裡建立一個新資料夾 `migrations`，再在裡面建立檔案 `001_create_wishes.sql`：

```sql
-- 建立「許願」資料表
CREATE TABLE wishes (
    id          SERIAL PRIMARY KEY,
    title       TEXT    NOT NULL,
    description TEXT    NOT NULL DEFAULT '',
    votes       INTEGER NOT NULL DEFAULT 0
);
```

就是剛剛手動打的那段 SQL，現在它變成一個有編號、會被 Git 記錄的檔案。

誰會來執行它？打開同事寫好的 `app/migrate.py`，看最上面的說明：

- 依照**檔名順序**套用 `app/migrations/` 裡的 SQL 檔
- 套用過的會記錄在 `schema_migrations` 資料表，**不會重複執行**
- 規則：要改資料庫結構時，**新增**一個編號更大的檔案，**不要改舊的**

### 手動執行一次

工具也可以單獨執行。告訴它資料庫在哪裡，然後執行：

```bash
export DATABASE_URL=postgresql://wish:wish@localhost:5432/wishlist
python -m app.migrate
```

```
[migrate] 套用 001_create_wishes.sql
```

再執行一次，這次會顯示 `[migrate] 資料庫已是最新狀態`，因為套用過的不會重複執行。

進資料庫確認：

```bash
docker exec -it wishlist-db psql -U wish -d wishlist -c '\dt'
```

可以看到 `wishes` 和 `schema_migrations` 兩張表。

> ▶️ **執行結果**：`python -m app.migrate` 第一次顯示 `套用 001_create_wishes.sql`，第二次顯示 `資料庫已是最新狀態`；`\dt` 列出 `wishes` 和 `schema_migrations`。API 的部分還沒動，`uvicorn app.main:app --reload` 照樣可以跑（資料仍存在記憶體）。

> 🆘 **卡住了？** `git fetch origin && git checkout origin/step/3.2 -- app/migrations`

## 3.5 步驟 3.3：把 API 接上資料庫

### 先讀同事的程式

打開 `app/storage.py`，只要看最上面的說明就好。重點：

- 用 `store = get_store()` 拿到一個「存資料的地方」
- 它提供 `store.list()`、`store.add(...)`、`store.vote(id)`
- **沒有**設定 `DATABASE_URL` 時存在記憶體；**有**設定時存在資料庫

> 🧠 **真實的團隊開發**：你很少從零開始寫所有東西，更常見的是「讀懂同事寫的模組，然後使用它」。讀說明文件、看函式名稱猜用途，是工程師每天都在做的事。

### 修改 main.py

把 `app/main.py` 換成下面的內容：

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.storage import get_store


class WishCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = ""


class Wish(WishCreate):
    id: int
    votes: int = 0


store = get_store()


@asynccontextmanager
async def lifespan(app: FastAPI):
    store.setup()  # 服務啟動時執行一次：準備好資料庫
    yield


app = FastAPI(title="功能許願池", lifespan=lifespan)


@app.get("/")
def home():
    return {"message": "歡迎來到功能許願池！"}


@app.get("/health")
def health():
    return {"status": "ok", "storage": store.name}


@app.get("/wishes")
def list_wishes() -> list[Wish]:
    wishes = [Wish(**row) for row in store.list()]
    # 票數多的在前；票數一樣時，先許願的在前
    return sorted(wishes, key=lambda w: (-w.votes, w.id))


@app.post("/wishes", status_code=201)
def create_wish(data: WishCreate) -> Wish:
    return store.add(data.model_dump())


@app.post("/wishes/{wish_id}/vote")
def vote(wish_id: int) -> Wish:
    wish = store.vote(wish_id)
    if wish is None:
        raise HTTPException(status_code=404, detail="找不到這個許願")
    return wish
```

（如果你在第 2 章改過歡迎訊息，記得改回你的版本）

改了什麼：

| 改動 | 為什麼 |
|---|---|
| `wishes = []` 換成 `store = get_store()` | 資料改存到 storage 模組 |
| 新增 `lifespan` | 服務啟動時呼叫 `store.setup()`，它會自動跑 migration |
| 新增 `/health` | 確認服務活著、目前用哪種方式存資料（部署時會用到） |
| 三個端點改成呼叫 `store` | 不再自己操作清單 |

注意：**API 的行為完全沒變**，只換了資料存放的地方。這種「外部行為不變、內部結構改變」的修改叫做**重構（refactor）**。

### 先不接資料庫，跑跑看

```bash
unset DATABASE_URL
uvicorn app.main:app --reload
```

（`unset` 是把 3.4 設定的環境變數拿掉）

打開 `/health`，會看到 `"storage": "memory"`。到 `/docs` 試試新增、投票，功能都跟以前一樣。

### 接上資料庫

按 `Ctrl + C` 停止，告訴程式資料庫在哪裡，再啟動（如果是同一個終端機，3.4 已經 `export` 過，再打一次也沒關係）：

```bash
export DATABASE_URL=postgresql://wish:wish@localhost:5432/wishlist
uvicorn app.main:app --reload
```

`DATABASE_URL` 的格式：`postgresql://帳號:密碼@主機:埠號/資料庫名稱`

啟動時注意終端機，會看到：

```
[migrate] 資料庫已是最新狀態
```

因為 3.4 已經手動套用過 001 了。從現在開始，**每次服務啟動都會自動檢查並套用新的 migration**，不用再手動執行。

> 🧠 **環境變數（environment variable）** 是「不寫在程式碼裡，從外面告訴程式」的設定。同一份程式碼，在開發環境連開發資料庫、在正式環境連正式資料庫，只要換環境變數就好。密碼這類敏感資訊也絕對不該寫在程式碼裡。

### 驗證

1. `/health` 顯示 `"storage": "postgres"`
2. 到 `/docs` 新增幾筆許願、投幾票
3. `Ctrl + C` 停止服務，再啟動一次
4. 列出許願：**資料還在！**

> ⚠️ 開了新的終端機分頁，要重新 `export DATABASE_URL=...`，環境變數只在當下的終端機有效。

另開一個終端機，進資料庫看看：

```bash
docker exec -it wishlist-db psql -U wish -d wishlist
```

```sql
SELECT * FROM wishes;
SELECT * FROM schema_migrations;
```

`\q` 離開。

存個檔：

```bash
git add .
git commit -m "API 改用資料庫存資料"
```

> ▶️ **執行結果**：`/health` 顯示 `"storage": "postgres"`；新增許願後重啟 uvicorn，資料還在。

> 🆘 **卡住了？** `git fetch origin && git checkout origin/step/3.3 -- app`

## 3.6 步驟 3.5：實作需求「優先度」

**需求**：每個許願可以標註優先度，1（低）到 5（高），沒填的話預設 3。

### ① 資料庫：新增一個 migration

建立 `app/migrations/002_add_priority.sql`：

```sql
-- 新增「優先度」欄位，1~5，預設 3
ALTER TABLE wishes ADD COLUMN priority INTEGER NOT NULL DEFAULT 3;
```

注意是**新增檔案**，不是去改 `001`。因為 `001` 已經在你的資料庫（以及未來的正式環境）執行過了，改它不會有任何效果。

### ② API：告訴它有這個欄位

在 `app/main.py` 的 `WishCreate` 加一行：

```python
class WishCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = ""
    priority: int = Field(default=3, ge=1, le=5)
```

`ge=1, le=5` 的意思是「大於等於 1、小於等於 5」。

### 驗證

1. 存檔後服務會自動重啟，終端機出現 `[migrate] 套用 002_add_priority.sql`（沒看到的話，手動 `Ctrl + C` 再啟動）
2. 到 `/docs`，`POST /wishes` 多了 `priority`
3. 新增一筆 `"priority": 5` 的許願；再試 `"priority": 9`，得到 422
4. 列出許願，**之前的舊許願也自動有了 `priority: 3`**，這就是 `DEFAULT 3` 的作用

> 🧠 **PM 視角**：這次只改了兩個地方，因為同事的 storage 模組寫得很通用。但真實專案裡，「加一個欄位」通常還要改：前端畫面、API 文件、測試、資料分析的報表、舊資料要不要補值…。下次聽到工程師說「這個沒有看起來那麼簡單」，你就知道為什麼了。另外，**「沒填的話是多少」、「可以是空的嗎」這些其實都是需求問題**，PM 應該事先想好。

> ▶️ **執行結果**：終端機出現 `[migrate] 套用 002_add_priority.sql`；`"priority": 5` 可以新增，`"priority": 9` 得到 `422`；舊的許願自動有 `priority: 3`。

> 🆘 **卡住了？** `git fetch origin && git checkout origin/step/3.5 -- app`

## 3.7 存檔、開 PR

```bash
git add .
git commit -m "新增許願優先度"
git push -u origin feature/database
```

到 GitHub 開 PR → merge → 回來更新 main：

```bash
git switch main && git pull
```

## 第一次上課結束

今天你從一個空白檔案，做出了一個接上資料庫的 API，而且每一步都有 Git 紀錄。

**下次上課前（選做）**：想一個你希望許願池有的新功能，到 GitHub repo 的 **Issues** 分頁開一個 issue，像寫需求文件一樣寫清楚。第 7 章會用到它。

## 🗣 工程師會這樣說

| 你可能聽到 | 意思 |
|---|---|
| 「要加一個 column」 | 資料表要新增欄位 |
| 「這要跑 migration」 | 要變更資料庫結構，上線時要特別小心 |
| 「schema 改了」 | 資料庫結構改了 |
| 「我撈一下資料」 | 我寫 SQL 查一下 |
| 「這個欄位要 nullable 嗎？」 | 這個欄位允許空白嗎？（這是需求問題，PM 要回答！） |
| 「我先 refactor 一下」 | 先整理程式結構，功能不變 |
| 「DB 連不上」 | 資料庫連線失敗，常見原因：沒啟動、帳密錯、網址錯 |

## ✅ 檢查點

- [ ] 我用 Docker 啟動了 PostgreSQL，並用 SQL 建表、新增、查詢
- [ ] 我能說明為什麼需要 migration
- [ ] 我的 API 接上了資料庫，重啟後資料還在
- [ ] 我加上了 priority 欄位，並開 PR merge 進 main

---

[← 上一章](02-git.md) ｜ [下一章：容器 →](04-container.md)
