# 附錄：在 Mac 本機開發

如果不使用 Codespaces，想在自己的 Mac 上開發，需要先安裝以下工具。

> 建議課前先裝好。Docker Desktop 和 Python 下載量不小，咖啡廳網路可能撐不住。

## 1. 安裝工具

### Git

打開「終端機」（Terminal）App，輸入：

```bash
xcode-select --install
```

跳出視窗後點「安裝」。完成後確認：

```bash
git --version
```

設定你的名字和 email（會出現在 commit 紀錄裡）：

```bash
git config --global user.name "你的名字"
git config --global user.email "你的 GitHub email"
```

### Python 3.12

推薦用 [uv](https://docs.astral.sh/uv/)（一個快速的 Python 工具）：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

重新打開終端機後確認：

```bash
uv --version
```

### Docker Desktop

1. 到 <https://www.docker.com/products/docker-desktop/> 下載 Mac 版（注意選 Apple 晶片或 Intel 晶片）
2. 安裝後打開 Docker Desktop，等左下角顯示綠色的 running
3. 確認：
   ```bash
   docker --version
   docker ps
   ```

> ⚠️ 每次要用 Docker 前，都要先打開 Docker Desktop App。

### 編輯器

推薦 [VS Code](https://code.visualstudio.com/)，和 Codespaces 的介面一模一樣。

## 2. 下載專案

```bash
cd ~/Desktop
git clone https://github.com/你的帳號/wishlist-api.git
cd wishlist-api
code .        # 用 VS Code 打開（需先在 VS Code 裡執行 "Shell Command: Install 'code' command in PATH"）
```

第一次 push 時，GitHub 會要求登入。最簡單的方式是安裝 GitHub CLI 後執行 `gh auth login`，或依照畫面提示用瀏覽器登入。

## 3. 建立 Python 虛擬環境並安裝套件

```bash
uv venv -p 3.12
source .venv/bin/activate
uv pip install -r requirements-dev.txt
```

> 💡 **虛擬環境（venv）** 是這個專案專屬的 Python 套件資料夾，不會跟其他專案互相干擾。每次打開新的終端機，都要先執行 `source .venv/bin/activate`（終端機前面會出現 `(.venv)`）。

## 4. 和 Codespaces 的差異

| 項目 | Codespaces | 本機 Mac |
|---|---|---|
| 開網頁 | 點 PORTS 分頁的連結 | 直接開 <http://localhost:8000> |
| 啟用環境 | 不需要 | 每次開終端機要 `source .venv/bin/activate` |
| Docker | 已內建 | 要先打開 Docker Desktop |
| Git 登入 | 自動 | 第一次 push 要登入 |

其他所有指令都一樣，照講義做即可。
