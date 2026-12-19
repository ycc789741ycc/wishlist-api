# 講師手冊

> 這份是給講師的備課筆記。學員也看得到，內容不需要保密。

## 課程定位

- **對象**：對工程有興趣的 PM，不需要寫過程式
- **形式**：一對一、現場（咖啡廳），**分兩次上課**，每次約 3～3.5 小時，中間建議間隔一週
- **目標**：從幾乎空白的專案開始，親手把服務一步步蓋起來並上線，之後聽得懂工程師在說什麼、更能估算需求的複雜度、能審查 AI 寫的程式
- **原則**：
  - 讓學員自己打字、自己按按鈕；講師負責解釋「為什麼」，並把概念連到 PM 的日常工作
  - 關鍵的短程式碼請學員自己打；冗長的樣板（`conftest.py`、完整版 `ci.yml`）可以複製
  - 打錯字卡超過 5 分鐘，就用進度存檔跟上，不要讓 typo 消耗熱情

## 課程設計：哪些學員寫、哪些預先提供

| 學員親手寫 | 預先提供（「同事寫好的」） |
|---|---|
| `app/main.py`（API、資料模型、驗證規則） | `app/storage.py`（資料存取，記憶體 / PostgreSQL） |
| `app/migrations/*.sql` | `app/migrate.py`（套用 migration 的工具） |
| `Dockerfile`、`.dockerignore` | `.devcontainer/`（Codespaces 設定） |
| `docker-compose.yml` | `requirements*.txt` |
| `tests/`、`.github/workflows/ci.yml` | |
| `render.yaml` | |

把資料庫連線細節包在 `storage.py` 裡，學員就能專注在「API 是什麼、migration 為什麼存在」，不會被 SQL 字串組合和連線管理卡住。這也呼應真實工作：很少從零開始，更常是讀懂同事的模組再使用它（第 3 章有提到）。

## 課前準備

### 講師（課前 1～3 天）

- [ ] 把這個 repo 推上你的 GitHub，**包含所有分支**：`git push origin --all`
- [ ] repo **Settings** → 勾選 **Template repository**
- [ ] 自己用「Use this template」（勾選 Include all branches）建一份，完整跑過兩次課的內容，包含 Render 部署和第 7 章的 AI 工具
- [ ] 確認「需要再確認的事項」（見下方）
- [ ] 決定第 7 章用哪個 AI 工具，並確認學員能使用（帳號、方案）
- [ ] 準備手機熱點當網路備案
- [ ] 自己的筆電準備好一份可以離線跑的環境（`docker pull postgres:16 python:3.12-slim`）

### 請學員課前完成

- [ ] 註冊 GitHub 帳號並完成 email 驗證
- [ ] （建議）照第 0 章先建好 repo 和 Codespace，第一次建立要等幾分鐘
- [ ] 筆電充飽電

### 兩次課之間

- [ ] 提醒學員（選做）：在 repo 開一個 issue，寫下想要的新功能（第 7 章會用到）
- [ ] 確認學員的 Codespace 沒有被刪除（閒置 30 天才會自動刪除，一週沒問題）

## 時間分配

### 第一次上課：做出一個接資料庫的 API（約 3 小時 20 分）

| 章 | 主題 | 時間 | 可壓縮成 |
|---|---|---|---|
| 0 | 環境準備 | 20 分 | 5 分（課前完成） |
| 1 | 第一個 API | 50 分 | 35 分 |
| 2 | Git | 50 分 | 30 分（跳過 2.6 衝突練習） |
| — | 休息 | 10 分 | |
| 3 | 資料庫 | 70 分 | 50 分（3.3 SQL 只示範建表和 SELECT） |

### 第二次上課：把它打包、上線（約 3 小時 35 分）

| 章 | 主題 | 時間 | 可壓縮成 |
|---|---|---|---|
| 4 | 容器 | 60 分 | 45 分（compose 第 4 輪 volume 用講的） |
| 5 | CI | 50 分 | 35 分（ci.yml 直接寫完整版） |
| — | 休息 | 10 分 | |
| 6 | CD | 50 分 | 35 分（6.8 render.yaml 只講概念） |
| 7 | 和 AI 一起開發 | 40 分 | 25 分（跳過 7.6 實驗） |
| 8 | 回顧 | 15 分 | 10 分 |

時間不夠時的優先順序：第 7 章 > 6.8 IaC > 5.4 第 2 輪。第 4 章的錯誤驅動是這堂課的精華，盡量不要砍。

## 進度存檔（step 分支）

| 分支 | 內容 | 卡住時的指令 |
|---|---|---|
| `main` | 起始狀態：講義、開發環境設定、`storage.py`、`migrate.py` | |
| `step/1.1` | Hello API | `git checkout origin/step/1.1 -- app/main.py` |
| `step/1.2` | 新增、列出許願 | `git checkout origin/step/1.2 -- app/main.py` |
| `step/1.3` | 標題驗證 | `git checkout origin/step/1.3 -- app/main.py` |
| `step/1.4` | 投票、排序 | `git checkout origin/step/1.4 -- app/main.py` |
| `step/3.2` | 001 migration | `git checkout origin/step/3.2 -- app/migrations` |
| `step/3.3` | 改用 storage 模組 | `git checkout origin/step/3.3 -- app` |
| `step/3.5` | 優先度（002 migration + 欄位） | `git checkout origin/step/3.5 -- app` |
| `step/4.1` | Dockerfile | `git checkout origin/step/4.1 -- Dockerfile .dockerignore` |
| `step/4.2` | docker-compose.yml | `git checkout origin/step/4.2 -- docker-compose.yml` |
| `step/5.1` | 測試 | `git checkout origin/step/5.1 -- tests` |
| `step/5.2` | CI 設定 | `git checkout origin/step/5.2 -- .github` |
| `step/6.3` | render.yaml | `git checkout origin/step/6.3 -- render.yaml` |
| `solution` | 完成版（等於 `step/6.3`） | |

每個指令前都要先 `git fetch origin`。前提是學員建立 repo 時有勾選 **Include all branches**。

### 每一步都有可以執行的結果

講義每一步結尾都有「執行結果」區塊，寫明要執行的指令和應該看到的畫面。學員做完一步，先對照執行結果，確認跑得起來再往下。

每個 step 分支都經過實際執行驗證（用 uvicorn 啟動、打 API、docker build/run、docker compose、pytest），結果和講義的「執行結果」一致。

### 修改講義或程式後

```bash
cd course-src
./build_steps.sh            # 依 steps/ 重新產生所有 step 分支
python3 verify_steps.py     # 實際執行每個 step 分支，確認每一步都跑得起來
cd ../wishlist-api
git push origin --all --force
```

`course-src/`（step 檔案與腳本）不在這個 repo 裡，只在講師的電腦上。

## 引導「錯誤驅動」的方式（第 4 章）

第 4 章的 Dockerfile 和 docker-compose.yml 都是「先寫最少的內容，跟著錯誤訊息補」。帶的時候：

1. **不要先講答案**。錯誤出現時，先問：「錯誤訊息裡，你看得懂的字有哪些？」
2. 請學員**大聲唸出關鍵句**，例如 `executable file not found`、`No module named 'app'`。
3. 再問：「所以它找不到什麼？為什麼在 Codespace 裡找得到，在容器裡找不到？」
4. 讓學員猜修正方法，猜錯也沒關係，試一次就知道。
5. 講義裡有每一輪的修正，學員猜不出來時再翻講義。

各輪實際會看到的錯誤（已在 Docker 實測）：

| 輪 | 缺少 | 錯誤關鍵字 |
|---|---|---|
| Dockerfile 1 | `FROM` | `no build stage in current context` |
| Dockerfile 2 | 安裝套件 | `exec: "uvicorn": executable file not found in $PATH` |
| Dockerfile 3 | 複製程式碼 | `ModuleNotFoundError: No module named 'app'` |
| Dockerfile 4 | `--host 0.0.0.0` | 沒有錯誤；`curl` 得到 `Empty reply from server`，線索是 log 裡的 `127.0.0.1` |
| compose 2 | 主機名稱用 `localhost` | `connection to server at "localhost" ... failed` |
| compose 3 | 等資料庫準備好 | `Connection refused`（要先 `docker compose down` 才會重現，db 要重新初始化） |
| compose 4 | volume | 沒有錯誤；`down` 再 `up` 後資料消失 |

> compose 第 3 輪的時間差錯誤「很可能」出現但不保證。如果剛好沒出現，就用講的：「這次運氣好，db 比較快。正式環境不能靠運氣。」

## 各章重點與常見卡關

### 第 0 章：環境準備

- **忘記勾 Include all branches**：沒有進度存檔可用。可以請學員重建 repo（還沒開始寫程式時最划算），或之後由講師從自己的 repo 傳檔案。
- **Codespace 一直轉圈**：網路慢，改用手機熱點。

### 第 1 章：第一個 API

- **縮排錯誤**（`IndentationError`）：PM 最常遇到的錯誤。順便說明 Python 用縮排表示「這行屬於誰」。
- **中文標點**：`，` `（）` `：` 打成全形會出現 `SyntaxError`。提醒學員切換成英文輸入法打程式碼。
- **存檔後沒有自動重啟**：確認有存檔（分頁標題上的白點消失）；或手動 `Ctrl + C` 再啟動。
- **教學重點**：1.4「用 PM 的眼光測試」是第一個 aha moment，讓學員自己想規則，再看到規則變成一行程式。

### 第 2 章：Git

- **`git commit` 跳出編輯器**：講義都用 `-m` 或 `--no-edit` 避免，如果還是跳出來（vim），輸入 `:wq` 按 Enter。
- **教學重點**：PR 說明的「為什麼」跟寫需求文件是同一件事；2.7 的小抄之後每章都會用到，可以請學員截圖。

### 第 3 章：資料庫

- **`docker run` 說名字已存在**：之前跑過了，`docker rm -f wishlist-db` 後重跑。
- **`relation "wishes" already exists`**：3.3 手動建的表忘了 `DROP TABLE`，001 migration 執行失敗。進 psql 執行 `DROP TABLE wishes;` 再重啟。
- **`relation "wishes" does not exist`**：還沒寫 001 migration 就設定 `DATABASE_URL` 啟動了。
- **`/health` 還是 memory**：`export DATABASE_URL=...` 要在**跑 uvicorn 的同一個終端機**執行。
- **教學重點**：3.3 結尾的「停下來想一想」是 migration 的動機，讓學員自己說出「其他環境怎麼辦」。

### 第 4 章：容器

- **port 8000 被佔用**：uvicorn 沒停，或上一輪的 `docker run` 沒停（`docker ps` 查看，`docker rm -f <id>`）。
- **YAML 縮排錯誤**：compose 檔最常見的問題。提醒學員 `app:` 要和 `db:` 對齊。
- **4.0 暖身題**：用來回想上次的內容，順便確認學員真的理解請求的流向。

### 第 5 章：CI

- **PR 沒有觸發 CI**：到 repo 的 **Actions** 分頁確認已啟用，有時需要點一下「I understand my workflows, go ahead and enable them」。
- **`ModuleNotFoundError: No module named 'app'`（pytest）**：通常是 `tests/__init__.py` 沒建立。
- **CI 要跑 1～2 分鐘**：等待時可以討論 5.5 的「bug 還是需求變更」。

### 第 6 章：CD

- **服務連不到資料庫**：最常見的原因是 web service 和資料庫**不在同一個 region**，Internal URL 只在同 region 內有效。
- **免費資料庫建立失敗**：Render 每個帳號只能有一個免費資料庫，學員以前用過要先刪掉。
- **部署失敗**：看 Logs，最常見的是 health check 沒過或 `DATABASE_URL` 沒設。
- **教學重點**：用手機打開網址投票，是整堂課最有成就感的時刻，記得留時間。

### 第 7 章：和 AI 一起開發

- **AI 改了舊的 migration**：很常見，正好是審查的好教材，讓學員自己發現並要求修正。
- **AI 跑測試時用了資料庫模式**：如果終端機還有 `DATABASE_URL`，測試會清空資料庫。可以先 `unset DATABASE_URL`。
- **教學重點**：重點不是 AI 多厲害，而是「你怎麼知道它做對了」。審查清單的每一項都對應前面的章節，可以藉機複習。

## 需要再確認的事項

雲端服務和 AI 工具變動很快，**每次開課前請確認**：

- [ ] Render 免費 web service 是否仍不需綁信用卡、閒置休眠時間
- [ ] Render 免費 PostgreSQL 的使用期限與數量限制
- [ ] Render 建立 Web Service / Postgres 的畫面與欄位名稱（講義 6.3、6.4）
- [ ] Render Auto-Deploy「After CI checks pass」選項的位置（講義 6.9）
- [ ] GitHub Codespaces 個人帳號的免費額度
- [ ] Claude Code 的安裝指令與所需方案（講義 7.3 選項 A）
- [ ] GitHub Copilot 免費方案在 Codespaces 中是否可用 Agent 模式（講義 7.3 選項 B）

如果 Render 不再適用，替代方案：資料庫改用 [Neon](https://neon.tech) 或 [Supabase](https://supabase.com) 的免費 Postgres，web service 改用其他支援 Dockerfile 的平台。只要能設定 `DATABASE_URL` 環境變數、提供 `PORT`，程式碼都不需要修改。

## 課後清理（提醒學員）

- Render：刪除服務和資料庫（或放著讓它過期）
- Codespaces：<https://github.com/codespaces> 刪除不用的 codespace
