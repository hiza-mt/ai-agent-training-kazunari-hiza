from __future__ import annotations

import argparse
import json
import logging
import sys
from typing import Any, Dict, List

from day02.app import invoke_bedrock


def build_parser() -> argparse.ArgumentParser:
    """Day03のCLI引数を定義します（要件文とリトライ回数）。"""
    p = argparse.ArgumentParser(prog="day03")
    p.add_argument("--requirements", required=True)
    p.add_argument("--max-retry", type=int, default=1)
    return p


def _validate_args(args: argparse.Namespace) -> None:
    """引数の簡易バリデーションを行います（入力不備は exit code=2）。"""
    if not args.requirements:
        raise ValueError("--requirements is required")
    if not (0 <= args.max_retry <= 3):
        raise ValueError("--max-retry must be between 0 and 3")


def generate_json(requirements: str) -> str:
    """要件文字列からJSON文字列を生成して返します。"""

    prompt = f"""
あなたは優秀なプロジェクトマネージャーです。
以下の要件を分析し、実装タスクをJSON形式で作成してください。

【要件】
{requirements}

【出力ルール】
- JSONのみを出力すること
- Markdownのコードブロック（```json）で囲まないこと
- 前置きや説明文は不要
- 必ず以下のキーを含めること

【JSON仕様】
{{
  "title": "依頼の要約タイトル",
  "tasks": [
    {{
      "id": 1,
      "description": "作業内容",
      "acceptance_criteria": "完了条件"
    }}
  ],
  "risks": [
    "想定リスク"
  ]
}}
"""

    result = invoke_bedrock(
        prompt=prompt,
        region="ap-northeast-1",
        model_id="jp.anthropic.claude-sonnet-4-6",
        temperature=0.2,
        max_tokens=2048,
        timeout_sec=30,
    )


    return result


def validate_json(text: str) -> Dict[str, Any]:
    """生成結果のJSONを検証します（必須キーと型）。"""

    obj = json.loads(text)

    if not isinstance(obj, dict):
        raise ValueError("JSON must be an object")

    if not isinstance(obj.get("title"), str) or not obj["title"].strip():
        raise ValueError("title must be a non-empty string")

    if not isinstance(obj.get("tasks"), list):
        raise ValueError("tasks must be a list")

    if not isinstance(obj.get("risks"), list):
        raise ValueError("risks must be a list")

    for task in obj["tasks"]:
        if not isinstance(task, dict):
            raise ValueError("each task must be an object")

        for key in ("id", "description", "acceptance_criteria"):
            if key not in task:
                raise ValueError(f"missing task key: {key}")

    return obj

def main(argv: List[str] | None = None) -> int:
    """CLIのエントリポイントです。

    JSON生成→検証→（失敗時は再生成）までを制御します。受講者は `generate_json()` を実装します。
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

    last_err: Exception | None = None
    for _ in range(args.max_retry + 1):
        try:
            text = generate_json(args.requirements)
            validate_json(text)
            print(text)
            return 0
        except NotImplementedError as e:
            logging.error(str(e))
            print(str(e), file=sys.stderr)
            return 1
        except Exception as e:
            last_err = e

    msg = str(last_err) if last_err else "validation failed"
    logging.error(msg)
    print(msg, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
