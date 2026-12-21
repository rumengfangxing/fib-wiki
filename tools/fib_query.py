#!/usr/bin/env python3
"""
Zero-dependency FIB Codex CLI retriever.
Supports both local SQLite/JSON and cloud GitHub Raw retrieval for remote agents.

Examples:
  python3 tools/fib_query.py "恶魔门扉"
  python3 tools/fib_query.py "黑市" --remote rumengfangxing/fib-wiki
"""

from __future__ import annotations

import argparse
import json
import sqlite3
import urllib.request
from pathlib import Path
from typing import Any


def search_local_db(db_path: Path, query: str, limit: int) -> list[dict[str, Any]]:
    conn = sqlite3.connect(str(db_path))
    try:
        like = f"%{query}%"
        rows = conn.execute(
            "SELECT kind, id, name, summary FROM player_kb WHERE name LIKE ? OR aliases LIKE ? OR summary LIKE ? LIMIT ?",
            (like, like, like, limit),
        ).fetchall()
        return [{"kind": r[0], "id": r[1], "name": r[2], "summary": r[3]} for r in rows]
    finally:
        conn.close()


def search_catalog_json(catalog: dict[str, Any], query: str, limit: int) -> list[dict[str, Any]]:
    q = query.lower().strip()
    hits = []
    for e in catalog.get("entries", []):
        hay = f"{e.get('name', '')} {' '.join(e.get('aliases', []))} {e.get('summary', '')}".lower()
        if q in hay:
            hits.append(e)
            if len(hits) >= limit:
                break
    return hits


def fetch_remote_catalog(repo_slug: str) -> dict[str, Any]:
    url = f"https://raw.githubusercontent.com/{repo_slug}/main/kb/player/catalog.json"
    req = urllib.request.Request(url, headers={"User-Agent": "FIB-Codex-CLI/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser(description="Query FIB player knowledge base locally or via GitHub Raw.")
    ap.add_argument("query", help="Chinese/English keyword or item ID")
    ap.add_argument("--root", default=".", help="fib-wiki root directory")
    ap.add_argument("--remote", default="", help="GitHub repo slug (e.g. rumengfangxing/fib-wiki) for cloud query")
    ap.add_argument("--limit", type=int, default=4)
    args = ap.parse_args()

    if args.remote:
        catalog = fetch_remote_catalog(args.remote)
        results = search_catalog_json(catalog, args.query, args.limit)
    else:
        root = Path(args.root)
        db_path = root / "kb" / "codex.db"
        json_path = root / "kb" / "player" / "catalog.json"
        if db_path.is_file():
            results = search_local_db(db_path, args.query, args.limit)
        elif json_path.is_file():
            results = search_catalog_json(json.loads(json_path.read_text(encoding="utf-8")), args.query, args.limit)
        else:
            raise SystemExit("No local kb/codex.db or kb/player/catalog.json found. Run extract_pack.py or pass --remote.")

    if not results:
        print(f"未找到与「{args.query}」相关的玩家攻略记录。")
        return
    for i, r in enumerate(results, 1):
        print(f"{i}. [{r['kind']}] {r['name']}\n   {r['summary']}")


if __name__ == "__main__":
    main()
