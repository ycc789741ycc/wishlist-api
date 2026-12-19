# 功能許願池 Wishlist API

> 一個給 PM 的軟體開發實作課：從一個幾乎空白的專案開始，親手把服務一步步蓋起來，最後推上 GitHub 就自動測試、自動上線。

本次課程學員：（尚未填寫）

## 我們要做什麼？

一個「功能許願池」服務：大家可以提出想要的功能、幫別人的許願投票，票數高的排在前面。

```mermaid
flowchart LR
    A[寫程式] --> B[Git 版本控制]
    B --> C[開 PR / Code Review]
    C --> D[CI 自動測試]
    D --> E[CD 自動部署]
    E --> F[公開網址上線]
```

## 課程地圖

課程分成兩次上課，每次約 3～3.5 小時。

### 第一次：做出一個接資料庫的 API

| 章 | 主題 | 你會親手做的事 | 講義 |
|---|---|---|---|
| 0 | 環境準備 | 建立 GitHub 帳號、開啟雲端開發環境 | [00-setup](docs/00-setup.md) |
| 1 | 第一個 API | 從空白檔案寫出新增、列出、投票功能 | [01-first-api](docs/01-first-api.md) |
| 2 | Git | 第一個 commit、開 PR、解衝突 | [02-git](docs/02-git.md) |
| 3 | 資料庫 | 用 Docker 啟動 PostgreSQL、寫 migration、加欄位 | [03-database](docs/03-database.md) |

### 第二次：把它打包、上線

| 章 | 主題 | 你會親手做的事 | 講義 |
|---|---|---|---|
| 4 | 容器 | 跟著錯誤訊息寫出 Dockerfile 和 docker-compose.yml | [04-container](docs/04-container.md) |
| 5 | CI | 寫測試、寫 GitHub Actions 設定 | [05-ci](docs/05-ci.md) |
| 6 | CD | 部署到 Render，拿到公開網址 | [06-cd](docs/06-cd.md) |
| 7 | 和 AI 一起開發 | 用 PM 的身份寫需求，讓 AI 實作，再用工程師的眼光審查 | [07-ai](docs/07-ai.md) |
| 8 | 回顧 | 把全部串起來 | [08-wrap-up](docs/08-wrap-up.md) |

想在自己的 Mac 上跑（而不是用 Codespaces）？請看 [附錄：在 Mac 本機開發](docs/appendix-local-mac.md)。

## 起始狀態 vs 完成版

剛開始的專案幾乎是空的，課程中你會一個一個把檔案加進來：

```
wishlist-api/
├── app/
│   ├── main.py            ← 第 1 章：你寫的 API
│   ├── storage.py           同事寫好的資料存取模組（第 3 章用到）
│   ├── migrate.py           同事寫好的資料庫遷移工具（第 3 章用到）
│   └── migrations/        ← 第 3 章：你寫的資料庫變更紀錄
├── tests/                 ← 第 5 章：你寫的自動化測試
├── Dockerfile             ← 第 4 章
├── docker-compose.yml     ← 第 4 章
├── .github/workflows/     ← 第 5 章：CI 設定
├── render.yaml            ← 第 6 章：部署設定
├── docs/                    課程講義
└── .devcontainer/           Codespaces 雲端開發環境設定
```

## 卡住了？用進度存檔

每一步做完的狀態都存在 `step/章.步` 分支裡（例如 `step/3.3`），完成版在 `solution` 分支。卡住時可以把該步驟的檔案拿過來：

```bash
git fetch origin
git checkout origin/step/1.2 -- app/main.py
```

講義每一步都會寫好要用的指令。
