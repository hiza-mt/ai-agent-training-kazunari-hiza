from __future__ import annotations

import argparse
import logging
import sys
from typing import List
from pathlib import Path

def build_parser() -> argparse.ArgumentParser:
    """Day05のCLI引数を定義します（質問文）。"""
    p = argparse.ArgumentParser(prog="day05")
    p.add_argument("--question", required=True)
    return p


def _validate_args(args: argparse.Namespace) -> None:
    """引数の簡易バリデーションを行います（入力不備は exit code=2）。"""
    if not args.question:
        raise ValueError("--question is required")


def answer_with_rag(question: str) -> str:
    """RAGで質問に回答し、指定フォーマットのテキストを返します。

    この関数を実装すると、`python -m day05.app --question ...` が動くようになります。

    要件（READMEの出力フォーマット）：
    - 標準出力に次の形で出すための文字列を返す
      1) `Answer:` 行
      2) `Sources:` 行
      3) `- <URL or ファイル名> (excerpt: "...")` を最低1件（ヒットなしなら `- (none)`）

    実装ガイド：
    - `day05/data/` 配下の `.txt` を読み込み、検索対象とする
    - 最初は単純なキーワード検索でもOK（高品質でなくてよい）
    - ヒットがない場合の挙動を必ず実装する
    """

    data_dir = Path(__file__).parent / "data"
    files = sorted(data_dir.glob("*.txt"))

    documents = []
    for file_path in files:
        content = file_path.read_text(encoding="utf-8")
        documents.append({
            "source": file_path.name,
            "content": content,
        })

    logging.info("Loaded %d documents", len(documents))


    keywords = [
        word for word in [
            "脆弱性",
            "情報漏えい",
            "アクセス権限",
            "セキュリティ",
            "アップデート",
            "修正プログラム",
            "設定ファイル",
            "不正アクセス",
            "対策",
            "ソフトウェア",
        ]
        if word in question
    ]

    results = []
    for document in documents:
        matched = [
            keyword for keyword in keywords
            if keyword in document["content"]
        ]
        if matched:
            results.append(document)

    if not results:
        return (
            "Answer: 関連する情報は見つかりませんでした。\n"
            "Sources:\n"
            "- (none)"
        )

    answer = results[0]["content"].strip()
    source = results[0]["source"]

    excerpt = answer[:150].replace("\n", " ")

    return (
        f"Answer: {answer}\n"
        "Sources:\n"
        f'- {source} (excerpt: "{excerpt}")'
    )


def main(argv: List[str] | None = None) -> int:
    """CLIのエントリポイントです。

    受講者は `answer_with_rag()` を実装します。
    """
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        _validate_args(args)
    except Exception as e:
        logging.error(str(e))
        print(str(e), file=sys.stderr)
        return 2

    try:
        out = answer_with_rag(args.question)
        print(out)
        return 0
    except NotImplementedError as e:
        logging.error(str(e))
        print(str(e), file=sys.stderr)
        return 1
    except Exception as e:
        logging.error("%s", e)
        print(str(e), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
