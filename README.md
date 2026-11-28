# FastAPI プロジェクト作成・GitHub連携テンプレート

新規で FastAPI プロジェクトを立ち上げ、GitHub リポジトリへ安全にプッシュするまでの再利用可能な手順メモです。

---

## 1. プロジェクトフォルダ作成・仮想環境の構築

新しいプロジェクトフォルダを作成し、Python の仮想環境（`.venv`）を用意します。

```bash
# プロジェクトフォルダの作成と移動（<project-name> は任意のフォルダ名に変更）
mkdir <project-name>
cd <project-name>

# 仮想環境の作成と有効化（Mac / Linux）
python3 -m venv .venv
source .venv/bin/activate
```

---

## 2. パッケージのインストールと固定

FastAPI とサーバー起動用の Uvicorn をインストールし、依存パッケージ一覧を `requirements.txt` に書き出します。

```bash
pip install fastapi uvicorn
pip freeze > requirements.txt
```

---

## 3. `.gitignore` の作成（重要：最初の commit 前に行う）

仮想環境（`.venv`）やキャッシュファイルが GitHub にアップロードされるのを防ぐため、`git add` する前に必ず作成します。

```bash
cat << 'EOF' > .gitignore
.venv/
__pycache__/
*.pyc
.env
.DS_Store
EOF
```

---

## 4. Git の初期化と GitHub への初回プッシュ

GitHub 上で空のリポジトリを作成したあと、ローカルのプロジェクトを紐づけてプッシュします。

```bash
# Git の初期化と初回コミット
git init
git add .
git status  # ※ .venv/ が含まれていないことを必ず確認
git commit -m "first commit"

# リモートリポジトリの登録とプッシュ（<URL> は自分のリポジトリURLに変更）
git branch -M main
git remote add origin <GitHubリポジトリのURL>
git push -u origin main
```

> **※ GitHub ブラウザ上で先に `README.md` を作成した場合**
> プッシュする前に一度リモートの内容を取り込みます。
> ```bash
> git pull origin main --allow-unrelated-histories
> git push -u origin main
> ```

---

## 5. 基本構成のファイル作成とサーバー起動

### 最小構成の `main.py` 例
```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}
```

### 開発サーバーの起動
```bash
uvicorn main:app --reload
```

- **API 動作確認:** `http://127.0.0.1:8000`
- **自動生成ドキュメント（Swagger UI）:** `http://127.0.0.1:8000/docs`

---

## 6. クローンして環境を復元する場合（別PC・再構築時）

```bash
git clone <GitHubリポジトリのURL>
cd <project-name>
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
