# 第 2 章：Git 版本控制與協作

⏱ 約 50 分鐘 ｜ 第一次上課

## 這章的目標

- 了解 Git 在解決什麼問題
- 把第 1 章寫的程式存成你的**第一個 commit**，走一次團隊開發流程：**開分支 → commit → push → 開 PR → merge**
- 親手解決一次「衝突（conflict）」
- 養成習慣：之後每一章都用這個流程存檔

## 2.1 Git 在解決什麼問題？

沒有 Git 的世界：

```
企劃書_v1.docx
企劃書_v2.docx
企劃書_v2_老闆改過.docx
企劃書_v3_最終版.docx
企劃書_v3_最終版_真的最終.docx
```

Git 幫你做三件事：
1. **記錄每一次修改**：誰、什麼時候、改了什麼、為什麼改
2. **讓多人同時改同一個專案**：各自在「分支」上作業，改完再合併
3. **隨時可以回到過去**：改壞了可以回到任何一個版本

### 四個核心名詞

| 名詞 | 比喻 | 說明 |
|---|---|---|
| **commit** | 遊戲存檔 | 把目前的修改存成一個版本，附上一句說明 |
| **branch（分支）** | 平行時空 | 從某個版本分出去，在上面改不會影響主線 |
| **main** | 正式版 | 主分支，通常代表「已經確認可以上線」的版本 |
| **PR（Pull Request）** | 「請審核我的修改」申請單 | 請隊友看過，同意後合併進 main |

```mermaid
gitGraph
    commit id: "起始狀態"
    branch feature/first-api
    commit id: "第一個 API"
    checkout main
    merge feature/first-api id: "合併 PR"
```

## 2.2 看看你做了什麼

在終端機輸入：

```bash
git status
```

你會看到 `Untracked files: app/main.py`，意思是「這是一個 Git 還沒在追蹤的新檔案」。

> 💡 在 VS Code 左邊的「原始碼控制」圖示（像樹枝的那個）也能看到一樣的資訊，而且是圖形介面。

## 2.3 開分支、存檔

團隊規則通常是**不直接改 main**，而是開一個分支：

```bash
git switch -c feature/first-api
```

把檔案加入「準備存檔區」，然後存檔：

```bash
git add app/main.py
git commit -m "新增許願池 API：新增、列出、投票"
```

> 🧠 **為什麼要分 `add` 和 `commit` 兩步？** `add` 是「選擇這次要存哪些檔案」，`commit` 是「真的存檔」。就像寄信前先把要寄的東西放進信封，再封口寄出。

看看存檔紀錄：

```bash
git log --oneline
```

最上面那一行就是你的第一個 commit。下面那些是講師準備起始狀態時留下的。

### 再做一個小修改，看看 diff

把 `home()` 裡的歡迎訊息改成你喜歡的文字（例如「歡迎來到小明的功能許願池！」），存檔，然後：

```bash
git diff
```

`-` 開頭的紅色是刪掉的，`+` 開頭的綠色是新增的（按 `q` 離開）。這就是 code review 時大家在看的東西。

```bash
git add app/main.py
git commit -m "修改歡迎訊息"
```

## 2.4 推上 GitHub、開 PR

目前這些 commit 只在你的開發環境裡，要推（push）上 GitHub 別人才看得到：

```bash
git push -u origin feature/first-api
```

- `origin`：GitHub 上的那份 repo
- `-u`：記住這個對應關係，下次只要打 `git push` 就好

### 開 PR

1. 回到 GitHub 上你的 repo 頁面，會看到黃色提示 **Compare & pull request**，點它
2. 填寫 PR：
   - **標題**：新增許願池 API
   - **說明**：寫下「為什麼」和「做了什麼」，例如：
     ```
     ## 為什麼
     讓大家可以提出想要的功能並投票

     ## 做了什麼
     - 新增 / 列出許願
     - 投票，依票數排序
     - 標題必填、最多 100 字
     ```
3. 點 **Create pull request**

### 看看 PR 頁面

- **Commits** 分頁：剛剛的兩個 commit
- **Files changed** 分頁：所有修改內容，在任何一行點 `+` 可以留言（這就是 code review）

> 🧠 **PM 視角**：PR 說明寫得好不好，直接影響 review 速度。「為什麼」比「做了什麼」更重要，因為做了什麼可以看程式碼，為什麼只有作者知道。這跟寫需求文件是一樣的道理。

### Merge

確認沒問題後，點 **Merge pull request** → **Confirm merge**。你的程式正式進入 main 了。

## 2.5 把本地的 main 更新到最新

```bash
git switch main
git pull
git log --oneline
```

> ▶️ **執行結果**：`git log --oneline` 最上面是 merge 的紀錄和你的兩個 commit；GitHub 上 `main` 分支看得到 `app/main.py`。`uvicorn app.main:app --reload` 照樣可以跑。

## 2.6 衝突（Conflict）練習

**情境**：你和同事同時改了同一個檔案的同一行，Git 不知道要聽誰的，就會產生衝突。

### 步驟 1：扮演「同事」，直接在 GitHub 上改 README

1. 在 GitHub 打開你 repo 的 `README.md`，點右上角的鉛筆圖示編輯
2. 找到 `本次課程學員：（尚未填寫）`，改成 `本次課程學員：同事幫你填的名字`
3. 點 **Commit changes** → 選 **Commit directly to the main branch** → 確認

### 步驟 2：扮演「自己」，在開發環境改同一行

```bash
git switch -c feature/my-name
```

打開 `README.md`，把同一行改成 `本次課程學員：小明`（換成你的名字），存檔：

```bash
git add README.md
git commit -m "填上學員名字"
```

### 步驟 3：把最新的 main 合併進來 → 衝突！

```bash
git fetch origin
git merge origin/main
```

你會看到：

```
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

打開 `README.md`：

```
<<<<<<< HEAD
本次課程學員：小明
=======
本次課程學員：同事幫你填的名字
>>>>>>> origin/main
```

- `<<<<<<< HEAD` 到 `=======`：你的版本
- `=======` 到 `>>>>>>>`：同事的版本

### 步驟 4：解決衝突

VS Code 會在上方顯示 **Accept Current Change**（用我的）、**Accept Incoming Change**（用同事的）、**Accept Both Changes**（都留）。選一個，或直接手動編輯，記得把 `<<<<<<<`、`=======`、`>>>>>>>` 刪乾淨。存檔後：

```bash
git add README.md
git commit --no-edit
git push -u origin feature/my-name
```

到 GitHub 開 PR、merge，再更新本地 main：

```bash
git switch main
git pull
```

> 🧠 **PM 視角**：衝突本身不可怕，Git 會清楚標出來。真正麻煩的是「兩個人對需求的理解不一樣」造成的衝突，那不是 Git 能解決的。這也是工程師喜歡**小而頻繁的 PR** 的原因：改得越少、越快合併，衝突就越少。

## 2.7 Git 小抄：之後每一章都這樣做

```bash
git switch main && git pull           # 1. 從最新的 main 開始
git switch -c feature/某某功能          # 2. 開分支
# ... 寫程式 ...
git add .                              # 3. 選擇要存的檔案（. 代表全部）
git commit -m "說明這次做了什麼"          # 4. 存檔（可以做很多次）
git push -u origin feature/某某功能      # 5. 推上 GitHub
# 6. 到 GitHub 開 PR → merge
git switch main && git pull           # 7. 回到最新的 main
```

## 🗣 工程師會這樣說

| 你可能聽到 | 意思 |
|---|---|
| 「我開個 branch 來做」 | 開一個分支，不影響主線 |
| 「PR 發了，幫我 review 一下」 | 請你看一下我的修改 |
| 「這個 PR 太大了，拆小一點」 | 一次改太多，很難審核 |
| 「LGTM」 | Looks Good To Me，我看過了，沒問題 |
| 「有 conflict，我 rebase 一下」 | 有衝突，我處理一下（rebase 是另一種合併方式） |
| 「revert 掉」 | 用一個新的 commit 把之前的修改撤銷 |

## ✅ 檢查點

- [ ] 我完成了第一個 commit，看過 `git diff`
- [ ] 我開過一個 PR 並 merge
- [ ] 我解決過一次衝突
- [ ] 我知道之後每一章要怎麼用 Git 存檔

---

[← 上一章](01-first-api.md) ｜ [下一章：資料庫 →](03-database.md)
