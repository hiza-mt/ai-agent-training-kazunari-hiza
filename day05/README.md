# Day 05

## 受講者が実装する場所

- `day05/app.py` の `answer_with_rag()`

## 目的

- 公開データを使ってRAGの最小構成を作る
- 回答に根拠（出典）を必ず付ける

## ゴール（完了条件）

- `Answer:` と `Sources:` が必ず出力される
- ヒットなしの場合でも `Sources:` に `- (none)` が出る

## データ出典/ライセンス

- データ名：
- URL：
- ライセンス：

→
データ名：IPA「安全なウェブサイトの運用管理に向けての20ヶ条」
URL：https://www.ipa.go.jp/security/vuln/websecurity/sitecheck.html

ライセンス・利用条件：
　IPAの公開資料を参考に、学習用の文章を独自に作成
　原文の転載は行っていない
　参考資料の著作権は原則としてIPAに帰属するため、原文を引用・転載する場合はIPAの利用条件に従い、出典を明記する

## 機能要件

コマンド

- `python -m day05.app` で起動できること（モジュール名は固定）

データ配置

- `day05/data/` 配下に、取り込むドキュメントを配置する
  - 形式はテキスト（`.txt`）でOK
  - 公開データから取得した本文を貼り付けてもよい

  →day05/data/security_basics.txt

　IPAの公開資料を参考に、以下の内容を独自に要約して作成した。
　　脆弱性とは
　　脆弱性への対応
　　情報漏えい対策
　　セキュリティ対策の基本


実装内容

必須オプション

- `--question`：質問（文字列、必須）

出力（標準出力）

以下の形式で出力してください。

1. `Answer:` 行に回答
2. `Sources:` の下に参照元を列挙（最低1件）

例：

```
Answer: ...
Sources:
- <URL or ファイル名> (excerpt: "...")
```

検索ヒットなし時

- `Answer:` は「該当する根拠が見つからない」旨を返す
- `Sources:` は空にせず、代わりに `- (none)` を出す

終了コード

- 正常終了：`0`
- 入力不備：`2`
- 実行失敗（データ読み込み失敗等）：`1`

## 実装タスク

- `day05/app.py` の `answer_with_rag()` を実装し、機能要件を満たす
- `day05/data/` にデータを配置し、出典/ライセンスを README に記載する

## 実行方法

### データの取得/配置方法

1. 公開データ（テキスト形式）を用意する
2. `day05/data/` ディレクトリを作成し、テキストファイルを配置する

```bash
mkdir -p day05/data
# 例：公開データをテキストで保存
# ※ 出典とライセンスを上記「データ出典/ライセンス」セクションに記載すること
```

Windows（PowerShell）の場合：

```powershell
New-Item -ItemType Directory -Force -Path day05\data
```

### 実行コマンド例

```bash
# 基本的な実行
python -m day05.app --question "〇〇について教えて"
```

### 期待する出力例

```
Answer: 〇〇は...です。

Sources:
- day05/data/sample.txt (excerpt: "〇〇は...")
```

---

**以下は受講者が記入してください**

## 提出物

- `day05/app.py`
- `day05/README.md`

## セルフレビュー

- 正常系：答えと根拠がセットで出る
- 異常系：検索ヒットがない場合に、次の行動が分かるメッセージになる
- 境界：質問が長くても破綻しない
- 再実行：同じ質問で複数回実行しても出典が欠けない

## 根拠提示

- 出典の出し方：

## リサーチメモ（任意）

調べたURLや、理解した要点をメモしてください。

- RAGの基本（分割、埋め込み、検索、プロンプトへの注入）
- 出典/ライセンスの確認方法
- 検索ヒットなし時の設計





■実行結果

(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> python -m day05.app --question "脆弱性とは何ですか？"
INFO Loaded 1 documents
Answer: # 情報セキュリティの基礎知識

## 脆弱性とは

脆弱性とは、ソフトウェアやシステムに存在するセキュリティ上の弱点である。攻撃者に悪用されると、不正アクセスや情報漏えいなどの被害につながる可能性がある。

## 脆弱性への対応

脆弱性が発見された場合、影響範囲や深刻度を確認し、修正プログラムやアップデートを適用することが重要である。また、対応が完了するまでの間は、アクセス制限などの暫定対策を検討する。

## 情報漏えい対策

情報漏えいを防ぐためには、重要な情報を適切に管理し、アクセス権限を必要最小限にすることが重要である。また、設定ファイルや個人情報など、公開すべきでないファイルをインターネット上に公開しないようにする。

## セキュリティ対策の基本

OSやソフトウェアを最新の状態に保つこと、不要なサービスを停止すること、重要な情報へのアクセスを適切に制御することが基本的な対策となる。
Sources:
- security_basics.txt (excerpt: "# 情報セキュリティの基礎知識  ## 脆弱性とは  脆弱性とは、ソフトウェアやシステムに存在するセキュリティ上の弱点である。攻撃者に悪用されると、不正アクセスや情報漏えいなどの被害につながる可能性がある。  ## 脆弱性への対応  脆弱性が発見された場合、影響範囲や深刻度を確認し、修正プログラムや")
(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> python -m day05.app --question "今日の天気はどうですか？"
INFO Loaded 1 documents
Answer: 関連する情報は見つかりませんでした。
Sources:
- (none)
(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> python -m day05.app
usage: day05 [-h] --question QUESTION
day05: error: the following arguments are required: --question
(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> $LASTEXITCODE
2






