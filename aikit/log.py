"""Writes every model call to storage/log.jsonl, so you can see what happened (Lesson 30).

    uv run python -m aikit.log          show the last 10 calls

The log holds your messages, so it stays on your computer and out of Git.
"""

import json
import os
from datetime import datetime

from .config import ROOT

FILE = ROOT / "storage" / "log.jsonl"


def write(messages, reply, seconds):
    if os.environ.get("AI_LOG", "on") == "off":
        return
    FILE.parent.mkdir(exist_ok=True)
    row = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "model": reply.model,
        "seconds": round(seconds, 2),
        "input_tokens": reply.input_tokens,
        "output_tokens": reply.output_tokens,
        "cost": reply.cost,
        "last_message": str(messages[-1].get("content"))[:500],
        "tools_asked_for": [{"name": c.name, "args": c.args} for c in reply.tool_calls],
        "answer": reply.text[:500],
    }
    with FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(row, ensure_ascii=False) + "\n")


def show(count=10):
    if not FILE.exists():
        print("No calls yet.")
        return
    for line in FILE.read_text(encoding="utf-8").splitlines()[-count:]:
        row = json.loads(line)
        print(f"{row['time']}  {row['model']}  {row['input_tokens']} in, {row['output_tokens']} out, {row['seconds']}s")
        print("   asked: ", row["last_message"][:90].replace("\n", " "))
        for tool in row["tools_asked_for"]:
            print("   tool:  ", tool["name"], tool["args"])
        print("   answer:", row["answer"][:90].replace("\n", " "))


if __name__ == "__main__":
    show()
