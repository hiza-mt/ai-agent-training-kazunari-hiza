# Day 01

## 受講者が実装する場所

- `day01/app.py`（基本はこのファイルを編集）

## 目的

- 開発環境のセットアップができる状態にする
- GitHubのPR提出フローに慣れる
- Pythonで小さなCLIを作り、例外/ログ/READMEの書き方を身につける

## ゴール（完了条件）

- READMEどおりに第三者が実行できる
- 入力不備で終了コード `2` になり、標準エラーに分かりやすいメッセージが出る

## 機能要件

### 機能要件

コマンド

- `python -m day01.app` で起動できること（モジュール名は固定）

必須オプション

- `--name`：表示したい名前（文字列、必須）

任意オプション

- `--repeat`：繰り返し回数（整数、デフォルト `1`、1〜10）
- `--format`：出力形式（`text` / `json`、デフォルト `text`）

出力

- `--format text` の場合：標準出力に、指定回数分のテキストを出す
- `--format json` の場合：標準出力にJSONを出す
  - 例：`{"name":"Taro","repeat":2,"outputs":["Hello, Taro","Hello, Taro"]}`

終了コード

- 正常終了：`0`
- 入力不備（未指定、範囲外など）：`2`

ログ

- 実行開始時に、`name` / `repeat` / `format` をINFOで出す
- 例外発生時はERRORで出す

### 受け入れ基準

- `--name` 未指定で終了コード `2`、標準エラーに分かりやすいメッセージが出る
- `--repeat 2` で2行（または2要素）出る
- `--format json` でJSONとしてパース可能な文字列が出る

## 実装タスク

- `day01/app.py` を編集し、機能要件を満たす
- 例外時は標準エラーへメッセージを出し、終了コードを要件どおりにする

## 実行方法

### セットアップ

```bash
# 仮想環境の作成と有効化
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 依存関係のインストール
pip install -r requirements.txt
```

### 実行コマンド例

```bash
# 基本的な実行
python -m day01.app --name "Taro"

# 繰り返し回数を指定
python -m day01.app --name "Taro" --repeat 3

# JSON形式で出力
python -m day01.app --name "Taro" --repeat 2 --format json
```

### 期待する出力例

```
# --name "Taro" の場合
Hello, Taro

# --name "Taro" --repeat 2 --format json の場合
{"name": "Taro", "repeat": 2, "outputs": ["Hello, Taro", "Hello, Taro"]}
```

---

**以下は受講者が記入してください**

- 追加で確認した入力例：
- 発生したエラーと対処：

【入力と結果】

**■入力**

(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> python day01/app.py --name "Taro" --repeat 11                                                                                        

**■結果**

ERROR --repeat must be between 1 and 10.
--repeat must be between 1 and 10.

**■入力**

(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> python day01/app.py              

**■結果**

ERROR --name is required
--name is required
(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> 


## 提出物

- `day01/app.py`
- `day01/README.md`

## セルフレビュー

- 正常系：`--name Taro` で期待どおりに表示される
  →OK

- 異常系：`--name` 未指定でエラーになり、メッセージが分かりやすい
  →OK

- 境界：`--name` に長い文字列や記号を入れても壊れない
  →OK

- 再実行：同じ入力で複数回実行しても安定して同じ結果になる
  →OK


## リサーチメモ（任意）

調べたURLや、理解した要点をメモしてください。

- Python仮想環境（venv等）
  →プロジェクトごとにPythonの実行環境やライブラリを分離して管理する仕組み
  
- 依存管理（requirements/pyprojectの考え方）
　→.venv	ライブラリをインストールする専用環境
　　requirements.txt	必要なライブラリの一覧
　　pyproject.toml	プロジェクト全体の設定・依存関係 

- CLIの引数処理（例：argparse等）
　→argparseはCLIの引き数処理を行うもの。

- ログ（INFO/ERRORの使い分け）
　→INFOは「何が正常に行われたか」、ERRORは「何が失敗したか」を後から確認するための記録　

- GitHub：ブランチ作成→PR→修正push
  →開発作業の基本フローは以下。

| No. | 作業内容 | 作業場所 |
|---|---|---|
| 1 | リポジトリを確認する | GitHub |
| 2 | 最新のコードを取得する（`git pull`） | VS Codeのターミナル |
| 3 | 作業ブランチを作成する（`git switch -c`） | VS Codeのターミナル |
| 4 | プログラムを編集する | VS Code |
| 5 | プログラムを実行・テストする | VS Codeのターミナル |
| 6 | 変更したファイルを登録する（`git add`） | VS Codeのターミナル |
| 7 | 変更を確定する（`git commit`） | VS Codeのターミナル |
| 8 | ブランチをGitHubにアップロードする（`git push`） | VS Codeのターミナル |
| 9 | Pull Request（PR）を作成する | GitHub |
| 10 | 内容を確認してマージする | GitHub |
| 11 | 最新のmainブランチを取得する | VS Codeのターミナル |

## 作業場所の使い分け

- **VS Code**：プログラムを書く・修正する場所
- **VS Codeのターミナル**：Gitコマンドを実行する場所
- **GitHub**：コードを共有し、PRの確認・マージを行う場所

## 基本的な考え方

**VS Codeで開発し、ターミナルでGit操作し、GitHubでレビュー・マージする。**



  
