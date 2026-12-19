# 第 1 章：第一個 API

⏱ 約 50 分鐘 ｜ 第一次上課

## 這章的目標

- 了解什麼是「前端」、「後端」、「API」
- 從一個空白檔案開始，寫出可以新增許願、列出許願、投票的 API
- 體會「需求規則」怎麼變成一行程式

## 1.1 先建立大概念：餐廳比喻

```mermaid
flowchart LR
    U[客人<br/>使用者] --> F[菜單與點餐畫面<br/>前端 Frontend]
    F -- 點餐單<br/>API 請求 --> B[廚房<br/>後端 Backend]
    B --> D[(倉庫<br/>資料庫)]
    B -- 餐點<br/>API 回應 --> F
```

| 名詞 | 餐廳比喻 | 在我們的專案 |
|---|---|---|
| 前端 Frontend | 菜單、點餐平板 | （這次沒有做，用 `/docs` 頁面代替） |
| 後端 Backend | 廚房 | `app/main.py`，等一下要寫的 |
| API | 點餐單的格式：「要點什麼、要寫哪些欄位」 | `/wishes`、`/wishes/{id}/vote`… |
| 資料庫 Database | 倉庫 | 第 3 章才會加上 |

**這堂課做的是「廚房」**，也就是後端 API 服務。

## 1.2 步驟 1.1：Hello API

### 建立檔案

在左邊檔案總管的 `app` 資料夾上按右鍵 → **New File** → 輸入 `main.py`。

輸入以下內容（建議自己打，不要複製，打的過程中會注意到很多細節）：

```python
from fastapi import FastAPI

app = FastAPI(title="功能許願池")


@app.get("/")
def home():
    return {"message": "歡迎來到功能許願池！"}
```

逐行解釋：

| 程式碼 | 意思 |
|---|---|
| `from fastapi import FastAPI` | 使用 FastAPI 這個工具（別人寫好的「套件」） |
| `app = FastAPI(...)` | 建立一個 API 服務，取名叫 `app` |
| `@app.get("/")` | 「有人用 **GET** 方法來到 `/` 這個網址時，執行下面這個函式」 |
| `def home():` | 定義一個叫 `home` 的函式（一段可以被執行的程式） |
| `return {...}` | 回傳這些資料，FastAPI 會自動轉成 JSON 格式 |

> ⚠️ Python 很在意**縮排**：`return` 前面的 4 個空格不能少，那代表「這行屬於 `home` 函式」。

### 啟動服務

在終端機輸入：

```bash
uvicorn app.main:app --reload
```

- `uvicorn`：一個「讓 Python 網頁程式可以接收請求」的伺服器
- `app.main:app`：執行 `app/main.py` 檔案裡、名字叫 `app` 的東西
- `--reload`：程式碼一存檔，就自動重新啟動

看到 `Uvicorn running on http://127.0.0.1:8000` 就成功了。

> 🔌 **8000 是什麼？** 是「埠號（port）」。一台電腦可以同時跑很多服務，用不同埠號區分，就像一棟大樓裡不同的房間號碼。

### 打開網頁

- **Codespaces**：右下角會跳出提示，點 **Open in Browser**。（沒看到的話：點下方面板的 **PORTS** 分頁，找到 8000，點地球圖示）
- **本機 Mac**：打開 <http://localhost:8000>

你會看到 `{"message":"歡迎來到功能許願池！"}`，這是你的第一個 API。

接著在網址後面加上 `/docs`，會看到一個**自動產生**的 API 文件頁面（Swagger UI）。目前只有一個端點，等一下會越來越多。

> 💡 在很多團隊裡，PM、前端、QA 都靠這種頁面了解後端提供了哪些功能。

> ▶️ **執行結果**：`uvicorn app.main:app --reload` 啟動後，首頁顯示 `{"message":"歡迎來到功能許願池！"}`，`/docs` 頁面有 1 個端點（`GET /`）。

> 🆘 **卡住了？** `git fetch origin && git checkout origin/step/1.1 -- app/main.py`

## 1.3 步驟 1.2：新增與列出許願

### 先定義「一筆許願長什麼樣子」

把 `app/main.py` 改成這樣（新增的部分：第 2 行的 import、兩個 class、`wishes` 和最下面兩個函式）：

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="功能許願池")


class WishCreate(BaseModel):
    title: str
    description: str = ""


class Wish(WishCreate):
    id: int
    votes: int = 0


wishes: list[Wish] = []


@app.get("/")
def home():
    return {"message": "歡迎來到功能許願池！"}


@app.get("/wishes")
def list_wishes() -> list[Wish]:
    return wishes


@app.post("/wishes", status_code=201)
def create_wish(data: WishCreate) -> Wish:
    wish = Wish(id=len(wishes) + 1, **data.model_dump())
    wishes.append(wish)
    return wish
```

這段程式在做什麼：

- **`WishCreate`**：使用者**填寫**的欄位：標題（文字，必填）、說明（文字，預設空白）。就像一張表單。
- **`Wish`**：存起來的許願，比 `WishCreate` 多了**系統產生**的 `id` 和 `votes`。
- **`wishes = []`**：一個空清單，許願都放這裡。
- **`GET /wishes`**：回傳整個清單。
- **`POST /wishes`**：收到表單資料，幫它編一個 id、放進清單、回傳。

> 🧠 **GET 和 POST 的差別**：GET 是「讀取」（看菜單），POST 是「新增」（點一道菜）。之後還會遇到 PUT/PATCH（修改）和 DELETE（刪除）。

### 試試看

存檔後服務會自動重啟。到 `/docs`：

1. 展開 `POST /wishes` → **Try it out** → Request body 填入：
   ```json
   {
     "title": "深色模式",
     "description": "晚上看比較不刺眼"
   }
   ```
   → **Execute**。往下看 Response，狀態碼是 `201`，並拿到 `id: 1`。
2. 再新增 2～3 個（例如「匯出 Excel」、「推播通知」）
3. 用 `GET /wishes` 列出來

> ▶️ **執行結果**：`/docs` 有 3 個端點。`POST /wishes` 回 `201` 並拿到 `id`；`GET /wishes` 列出剛剛新增的所有許願。

> 🆘 **卡住了？** `git fetch origin && git checkout origin/step/1.2 -- app/main.py`

## 1.4 步驟 1.3：用 PM 的眼光測試

戴上 PM 的帽子，試試看這些「奇怪」的輸入：

1. `"title": ""`（空白標題）
2. `"title"` 填一段 300 個字的文字

**它們都被接受了！** 這合理嗎？身為 PM，你會怎麼定義規則？

假設規則是「**標題必填，最多 100 個字**」。在程式裡只需要改一行：

```python
from pydantic import BaseModel, Field
```

```python
class WishCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = ""
```

（記得第 2 行的 import 要加上 `Field`）

存檔後再送一次空白標題，這次會得到 **422**，回應裡還會寫出哪個欄位、哪條規則沒通過。

> 🧠 **PM 視角**：你在需求文件寫的「標題必填，最多 100 字」，到了程式裡就是 `min_length=1, max_length=100`。需求沒寫清楚的地方，工程師只能自己猜，或者像剛才一樣什麼都不擋。**邊界條件是 PM 最有價值的貢獻之一。**

### HTTP 狀態碼速查

| 狀態碼 | 意思 | 什麼時候會看到 |
|---|---|---|
| 200 OK | 成功 | 查詢成功 |
| 201 Created | 成功建立 | 新增許願成功 |
| 404 Not Found | 找不到 | 等一下對不存在的 id 投票 |
| 422 Unprocessable | 你送的資料不合規定 | 標題空白 |
| 500 Internal Server Error | 伺服器自己出錯了 | 程式有 bug |

> 🧠 **PM 小技巧**：4xx 開頭通常是「呼叫的人送錯了」，5xx 開頭是「後端壞了」。回報問題時附上狀態碼，工程師會很感謝你。

> ▶️ **執行結果**：`POST /wishes` 送 `"title": ""` 得到 `422`，送正常的標題仍然是 `201`。

> 🆘 **卡住了？** `git fetch origin && git checkout origin/step/1.3 -- app/main.py`

## 1.5 步驟 1.4：投票與排序

### 投票

在檔案最下面加上新的端點，並在第 1 行加上 `HTTPException`：

```python
from fastapi import FastAPI, HTTPException
```

```python
@app.post("/wishes/{wish_id}/vote")
def vote(wish_id: int) -> Wish:
    for wish in wishes:
        if wish.id == wish_id:
            wish.votes += 1
            return wish
    raise HTTPException(status_code=404, detail="找不到這個許願")
```

- `{wish_id}`：網址裡的變數，`/wishes/3/vote` 就是幫 id 3 投票
- `for ... in wishes`：一個一個檢查清單裡的許願
- 找到就票數加 1 並回傳；全部找完都沒有，就回 **404**

### 排序

需求：「**票數多的排前面；票數一樣時，先許願的排前面**」。修改 `list_wishes`：

```python
@app.get("/wishes")
def list_wishes() -> list[Wish]:
    # 票數多的在前；票數一樣時，先許願的在前
    return sorted(wishes, key=lambda w: (-w.votes, w.id))
```

`key=lambda w: (-w.votes, w.id)` 的意思是「先依 `-票數` 由小到大排（等於票數由大到小），一樣的話再依 id 由小到大排」。`#` 開頭的那行是**註解**，給人看的說明，程式不會執行。

### 試試看

1. 對某個許願投幾票，列出來看順序有沒有變
2. 對 id `999` 投票，看到 404

> ▶️ **執行結果**：`/docs` 有 4 個端點。投票後 `GET /wishes` 的順序會改變，票數多的在前；對 id `999` 投票得到 `404`。

> 🆘 **卡住了？** `git fetch origin && git checkout origin/step/1.4 -- app/main.py`

## 1.6 發現一個問題…

1. 在終端機按 `Ctrl + C` 停止服務
2. 再執行一次 `uvicorn app.main:app --reload`
3. 列出許願

**剛剛新增的許願全部不見了！**

因為 `wishes = []` 這個清單只存在「記憶體」裡，服務一停就消失。這會在第 3 章用資料庫解決。

## 🗣 工程師會這樣說

| 你可能聽到 | 意思 |
|---|---|
| 「我開一支 API」 | 新增一個端點（endpoint） |
| 「這支 API 回 422」 | 呼叫這個功能，因為送的資料不合規定被拒絕 |
| 「後端噴 500」 | 伺服器出錯了，通常是 bug |
| 「要做 validation」 | 要檢查輸入的資料是否合規定（就是 1.4 做的事） |
| 「API 文件看 Swagger」 | 就是 `/docs` 頁面 |
| 「port 被佔用了」 | 那個埠號已經有別的服務在用（例如開了兩次 uvicorn） |

## ✅ 檢查點

- [ ] 我從空白檔案寫出了一個 API，並打開 `/docs`
- [ ] 我加上了「標題必填、最多 100 字」的規則，看到 422
- [ ] 我可以投票，而且列表會依票數排序
- [ ] 我知道為什麼重啟後資料會消失

---

[← 上一章](00-setup.md) ｜ [下一章：Git →](02-git.md)
