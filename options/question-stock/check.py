#!/usr/bin/env python3
"""質問ストックの突き合わせ: Notion の正本ページと手元の写し（md）を、リンク単位で比べる。
差分がなければ「一致」だけを出して 0 で終わる。差分があれば内訳を出して 1 で終わる。
使い方: python3 check.py [config.json]
"""
import json
import os
import re
import subprocess
import sys


def load_config(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def split_answered(text):
    parts = re.split(r"^##\s*回答済み\s*$", text, flags=re.M)
    if len(parts) == 1:
        return text, ""
    return parts[0], parts[1]


def fetch_page(cli, page_id):
    r = subprocess.run(
        [cli, "call-tool", "--name", "notion-fetch", "--arguments-json", json.dumps({"id": page_id})],
        capture_output=True, text=True, timeout=120)
    d = json.loads(r.stdout)
    t = d.get("structured_content", {}).get("text", "")
    m = re.search(r"<content>(.*?)</content>", t, re.S)
    return m.group(1) if m else t


def main():
    cfg = load_config(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "config.json"))
    link = re.compile(cfg.get("link_pattern", r"https?://\S+"))
    ids = lambda text: set(link.findall(text))
    diffs = []
    for t in cfg["targets"]:
        page = fetch_page(cfg["notion_cli"], t["page_id"])
        md = open(t["md_path"], encoding="utf-8").read()
        p_open, p_ans = split_answered(page)
        m_open, m_ans = split_answered(md)
        po, pa, mo, ma = ids(p_open), ids(p_ans), ids(m_open), ids(m_ans)
        for label, s in [
            ("写しにだけある未回答（Notion へ足す）", mo - po - pa),
            ("Notion にだけある未回答（写しへ戻すか、消えた理由を確かめる）", po - mo - ma),
            ("Notion で回答済みだが写しでは未回答（写しへ反映）", pa & mo),
            ("写しで回答済みだが Notion では未回答（Notion へ反映）", ma & po),
        ]:
            if s:
                diffs.append(f"[{t['name']}] {label}: {len(s)}件 {sorted(s)}")
        print(f"[{t['name']}] Notion 未回答{len(po)}件 回答済み{len(pa)}件 / 写し 未回答{len(mo)}件 回答済み{len(ma)}件")
    if diffs:
        print("差分あり:")
        for d in diffs:
            print(d)
        return 1
    print("一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
