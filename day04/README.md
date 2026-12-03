# Day 04

## 受講者が実装する場所

- `day04/app.py` の `run_chain()`

## 目的

- LangChainで処理を部品化してつなげる
- Tool callingの最小構成を作り、ツールの引数検証/制限を理解する

## ゴール（完了条件）

- LLMからツールが1回以上呼び出される
- 不正引数でツールが実行されない

## ツール仕様

- ツール名：
- 入力：
- 出力：
- 許可リスト/制限：

例（どれか1つでOK）

- 日付取得ツール（`today`）
- 簡易計算ツール（`add`/`multiply`）
- 固定データ検索（`lookup_company_policy` など、ローカル辞書から検索）

本研修テンプレでは、未経験者が迷わないよう、以下のいずれか1つを必須ツールとして実装してください。

- ツール名：`today`
  - 入力：なし
  - 出力：`YYYY-MM-DD`（文字列）

または

- ツール名：`add`
  - 入力：`a`（整数）, `b`（整数）
  - 出力：`a + b`（整数）

## 機能要件

コマンド

- `python -m day04.app` で起動できること（モジュール名は固定）

必須オプション

- `--text`：ユーザー入力（文字列、必須）

出力

- 標準出力に最終回答（文章）を出力する

終了コード

- 正常終了：`0`
- 入力不備：`2`
- 実行失敗（LLM/ツール呼び出し失敗等）：`1`

必須要件

- 上記の必須ツール（`today` または `add`）を実装し、LLMから1回以上呼び出す
- ツール引数を検証する（`add`の場合は整数のみ許可、など）
- ツール呼び出しに失敗した場合に、安全に失敗する（終了コード `1` でよい）

受け入れ基準

- ツールが呼び出されたことがログで分かる
- 不正な引数でツールが実行されない

## 実装タスク

- `day04/app.py` の `run_chain()` を実装し、機能要件を満たす
- ツール（`today` または `add`）を実装し、ログで呼び出しが分かるようにする

## 実行方法

### 実行コマンド例

```bash
# todayツールを使う例
python -m day04.app --text "今日の日付を教えて"

# addツールを使う例
python -m day04.app --text "123と456を足した結果を教えて"
```

### 期待する出力例

```
# todayツールの場合
今日は2024-12-01です。

# addツールの場合
123と456を足すと579になります。
```

---

**以下は受講者が記入してください**

## 提出物

- `day04/app.py`
- `day04/README.md`

## セルフレビュー

- 正常系：ツールが1回以上呼ばれ、回答に反映される
- 異常系：ツール引数が不正な場合に安全に失敗する
- 境界：入力が長くてもツール呼び出しが破綻しない
- 再実行：同じ入力で複数回実行してもクラッシュしない

## リサーチメモ（任意）

調べたURLや、理解した要点をメモしてください。

- LangChainの基本（チェーン/Composableな実行）
- Toolの設計（入力、出力、失敗時の扱い）
- 許可リスト（想定外のツール実行を防ぐ）


-----------------------------------------------------------------

■LangChain関連の3つのライブラリが、現在の仮想環境にインストールされていない
のでインストールを実施。

pip install -r requirements.txt

インストールに失敗。pythonのバージョンが異なるためとのことでpython3.12.10をインストール。



■実行結果

- 正常系：整数の123と456を渡し、579が返ることを確認
- 異常系：文字列の"123"を渡し、StrictIntによる入力拒否を確認

(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> python -m day04.app --text "123と456を足した結果を教えて"
INFO Found credentials in shared credentials file: ~/.aws/credentials
INFO Using Bedrock Converse API to generate response
INFO Tool called: add(a=123, b=456)
INFO Using Bedrock Converse API to generate response
123と456を足した結果は **579** です！ 🎉
(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> python -c "from day04.app import add; add.invoke({'a': '123', 'b': 456})"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza\.venv\Lib\site-packages\langchain_core\tools\base.py", line 610, in invoke
    return self.run(tool_input, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza\.venv\Lib\site-packages\langchain_core\tools\base.py", line 895, in run
    raise error_to_raise
  File "C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza\.venv\Lib\site-packages\langchain_core\tools\base.py", line 857, in run
    tool_args, tool_kwargs = self._to_args_and_kwargs(
                             ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza\.venv\Lib\site-packages\langchain_core\tools\base.py", line 772, in _to_args_and_kwargs
    tool_input = self._parse_input(tool_input, tool_call_id)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza\.venv\Lib\site-packages\langchain_core\tools\base.py", line 676, in _parse_input
    result = input_args.model_validate(tool_input)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza\.venv\Lib\site-packages\pydantic\main.py", line 792, in model_validate
    return cls.__pydantic_validator__.validate_python(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
pydantic_core._pydantic_core.ValidationError: 1 validation error for AddInput
a
  Input should be a valid integer [type=int_type, input_value='123', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_type
(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> python -c "from day04.app import add; print(add.invoke({'a': 123, 'b': 456}))"
579
(.venv) PS C:\Users\Hiza Kazunari\Documents\GitClone\ai-agent-training-kazunari-hiza> git status                              
On branch feature/day04-tool-calling  
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   day04/app.py

no changes added to commit (use "git add" and/or "git commit -a")







