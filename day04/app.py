from __future__ import annotations

import argparse
import logging
import os
import sys
from typing import List

from langchain_core.tools import tool
from pydantic import BaseModel, ConfigDict, StrictInt



from dotenv import load_dotenv
from langchain_aws import ChatBedrockConverse
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage


def build_parser() -> argparse.ArgumentParser:
    """Day04のCLI引数を定義します（ユーザー入力テキスト）。"""
    p = argparse.ArgumentParser(prog="day04")
    p.add_argument("--text", required=True)
    return p


def _validate_args(args: argparse.Namespace) -> None:
    """引数の簡易バリデーションを行います（入力不備は exit code=2）。"""
    if not args.text:
        raise ValueError("--text is required")


class AddInput(BaseModel):
    """addツールの入力定義"""

    model_config = ConfigDict(extra="forbid")

    a: StrictInt
    b: StrictInt


@tool(args_schema=AddInput)
def add(a: int, b: int) -> int:
    """2つの整数を足し算します。"""
    logging.info("Tool called: add(a=%s, b=%s)", a, b)
    return a + b


def run_chain(text: str) -> str:
    """LangChain + Tool calling を使って回答を返します。"""

    load_dotenv()

    region = os.getenv("AWS_REGION")
    model_id = os.getenv("BEDROCK_MODEL_ID")

    if not region:
        raise ValueError("AWS_REGION is required")

    if not model_id:
        raise ValueError("BEDROCK_MODEL_ID is required")

    llm = ChatBedrockConverse(
        model=model_id,
        region_name=region,
        temperature=0.2,
        max_tokens=512,
    )

    llm_with_tools = llm.bind_tools([add])

    messages = [
        SystemMessage(
            content=(
                "あなたは計算アシスタントです。"
                "足し算を求められたら、必ずaddツールを使ってください。"
                "計算結果を使って日本語で回答してください。"
            )
        ),
        HumanMessage(content=text),
    ]

    response = llm_with_tools.invoke(messages)

    if not response.tool_calls:
        raise RuntimeError("LLM did not call any tool")

    messages.append(response)

    for tool_call in response.tool_calls:
        if tool_call["name"] != "add":
            raise ValueError(f"Tool is not allowed: {tool_call['name']}")

        result = add.invoke(tool_call["args"])

        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"],
            )
        )

    final_response = llm_with_tools.invoke(messages)

    return final_response.content

def main(argv: List[str] | None = None) -> int:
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
        out = run_chain(args.text)
        print(out)
        return 0
    except Exception as e:
        logging.error("%s", e)
        print(str(e), file=sys.stderr)
        return 1



if __name__ == "__main__":
    raise SystemExit(main())
