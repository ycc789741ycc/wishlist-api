# 第 0 章：環境準備

⏱ 約 20 分鐘 ｜ 第一次上課

## 這章的目標

- 有一個 GitHub 帳號
- 有一份屬於你自己的專案 repo
- 打開一個「雲端開發環境」，裡面已經裝好所有需要的工具

## 0.1 什麼是 GitHub？什麼是 repo？

- **repo（repository，儲存庫）**：一個專案的資料夾，加上它所有的修改歷史。
- **GitHub**：放 repo 的網站。團隊在這裡存放程式碼、討論修改（PR）、自動跑測試（CI）。

> 💡 可以把 GitHub 想成「程式碼版的 Google Drive」，但多了完整的版本紀錄和審核流程。

## 0.2 建立 GitHub 帳號

> 建議課前先完成，因為需要收 email 驗證信。

1. 前往 <https://github.com/signup>
2. 輸入 email、密碼、使用者名稱（之後會出現在網址裡，例如 `github.com/你的名字`）
3. 到信箱收驗證碼並完成驗證

## 0.3 建立你自己的專案 repo

講師會給你課程範本 repo 的網址。

1. 打開範本 repo 頁面
2. 點右上角綠色的 **Use this template** → **Create a new repository**
3. 設定：
   - **Repository name**：`wishlist-api`
   - **Public**（公開，之後部署比較方便）
   - ✅ 勾選 **Include all branches**（會一起複製每一步的「進度存檔」，卡關時用得到）
4. 點 **Create repository**

現在你有了一份完全屬於自己的專案，網址是 `github.com/你的名字/wishlist-api`。

## 0.4 打開雲端開發環境（Codespaces）

工程師通常要花半天在自己電腦上安裝各種工具。我們用 **GitHub Codespaces** 跳過這一步：它會在雲端開一台已經裝好所有工具的電腦，你用瀏覽器就能操作。

1. 在你的 repo 頁面，點綠色的 **Code** 按鈕
2. 切到 **Codespaces** 分頁
3. 點 **Create codespace on main**
4. 等 2～3 分鐘，畫面會出現一個網頁版的 VS Code

> 💰 個人帳號每個月有免費額度，兩次課綽綽有餘。閒置 30 分鐘會自動停止，不會一直計費。第二次上課時，到 <https://github.com/codespaces> 就能把同一個環境叫回來。

## 0.5 認識畫面

```
┌──────────────┬─────────────────────────────────┐
│ 檔案總管      │  編輯器（打開的檔案）              │
│ (Explorer)   │                                 │
│              │                                 │
│  app/        │                                 │
│  docs/       ├─────────────────────────────────┤
│  ...         │  終端機 (Terminal)               │
│              │  $ 在這裡輸入指令                  │
└──────────────┴─────────────────────────────────┘
```

- **左邊**：專案裡的檔案。現在只有講義、設定檔和 `app/` 資料夾裡兩個同事寫好的檔案
- **右上**：點開檔案會在這裡顯示，可以直接編輯
- **右下**：終端機（Terminal），用文字指令操作電腦。如果沒看到，按 `` Ctrl + ` `` 打開

## 0.6 確認工具都在

在終端機依序輸入下面的指令（每行輸入完按 Enter）：

```bash
python --version
git --version
docker --version
```

三個都有印出版本號，就準備完成了。

## 0.7 先學會「怎麼拿進度存檔」

這堂課每一步都有講師準備好的完成狀態。如果打錯字一直找不到問題，不要卡太久，可以直接拿過來繼續：

```bash
git fetch origin
git checkout origin/step/1.2 -- app/main.py
```

意思是：「從 `step/1.2` 這個進度存檔，把 `app/main.py` 拿過來蓋掉我的版本。」講義每一步都會寫好要用的指令，你現在只要知道有這個救生圈就好。

## ✅ 檢查點

- [ ] 我有 GitHub 帳號
- [ ] 我有自己的 `wishlist-api` repo（有勾選 Include all branches）
- [ ] 我打開了 Codespace，終端機可以輸入指令

---

[下一章：第一個 API →](01-first-api.md)
