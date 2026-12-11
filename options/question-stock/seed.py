#!/usr/bin/env python3
"""手元の QUESTION_STOCK.md から、Notion に質問ストックの正本ページを1回だけ作る。
使い方: python3 seed.py <targets の name> [config.json]
作ったページの ID を config.json の page_id に書くと、check.py で突き合わせられる。
"""
import json
import os
import subprocess
import sys

HEADER = """このページが質問ストック（{name}）の正本。Muse の手元の写しは、1日1回これと突き合わせる。
- 答えた質問は消さず、下の「回答済み」へ移して答えと日付を付ける。回答済みは7日置いてから消す
- 並び順が優先順位。質問の識別はリンクで行う
- 食い違ったらこのページを正とする

"""


def main():
    name = sys.argv[1]
    cfg_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), "config.json")
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    target = next(t for t in cfg["targets"] if t["name"] == name)
    body = open(target["md_path"], encoding="utf-8").read().rstrip()
    if "## 回答済み" not in body:
        body += "\n\n## 回答済み\n\n（まだなし）"
    args = {
        "parent": "memory",
        "allow_async": False,
        "pages": [{"properties": {"title": f"質問ストック（{name}）"}, "content": HEADER.format(name=name) + body + "\n"}],
    }
    r = subprocess.run(
        [cfg["notion_cli"], "call-tool", "--name", "notion-create-pages",
         "--arguments-json", json.dumps(args, ensure_ascii=False)],
        capture_output=True, text=True, timeout=180)
    print("exit", r.returncode)
    print((r.stdout or r.stderr)[:1500])


if __name__ == "__main__":
    main()
