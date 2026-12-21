#!/usr/bin/env python3
"""
FIB Chat-Bot MCP Server (Player-Only View, Zero Code Pollution).

Exposes ONLY 2 concise tools so group-chat LLM bots stay natural during casual chat
and pull short, hallucination-free Chinese gameplay answers on demand.
Supports both local SQLite/JSON and optional GitHub Raw remote cache.
"""

from __future__ import annotations

import json
import os
import sqlite3
import urllib.request
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

REPO_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = REPO_ROOT / "kb" / "codex.db"
CATALOG_PATH = REPO_ROOT / "kb" / "player" / "catalog.json"
GUIDES_DIR = REPO_ROOT / "docs" / "guides"
REMOTE_SLUG = os.environ.get("FIB_WIKI_REMOTE_REPO", "").strip()

mcp = FastMCP("fib-player-bot")


def _load_catalog() -> dict[str, Any]:
    if CATALOG_PATH.is_file():
        return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    if REMOTE_SLUG:
        url = f"https://raw.githubusercontent.com/{REMOTE_SLUG}/main/kb/player/catalog.json"
        req = urllib.request.Request(url, headers={"User-Agent": "FIB-Bot-MCP/1.0"})
        with urllib.request.urlopen(req, timeout=12) as resp:
            return json.loads(resp.read().decode("utf-8"))
    return {"entries": []}


@mcp.tool()
def fib_lookup(query: str) -> str:
    """查询《菌染亵渎》整合包内的物品、古卷、仪式、商店价格、门扉或任务章节（仅返回精简玩家向攻略摘要，不含代码细节）。"""
    q = (query or "").strip()
    if not q:
        return "请提供要查询的物品、古卷、商店或玩法关键词。"

    hits: list[tuple[str, str]] = []
    if DB_PATH.is_file():
        conn = sqlite3.connect(str(DB_PATH))
        try:
            like = f"%{q}%"
            rows = conn.execute(
                "SELECT name, summary FROM player_kb WHERE name LIKE ? OR aliases LIKE ? OR summary LIKE ? LIMIT 3",
                (like, like, like),
            ).fetchall()
            hits = [(r[0], r[1]) for r in rows]
        finally:
            conn.close()
    else:
        cat = _load_catalog()
        ql = q.lower()
        for e in cat.get("entries", []):
            hay = f"{e.get('name', '')} {' '.join(e.get('aliases', []))} {e.get('summary', '')}".lower()
            if ql in hay:
                hits.append((e["name"], e["summary"]))
                if len(hits) >= 3:
                    break

    if not hits:
        return f"当前玩家攻略库中未检索到「{q}」的记录，可能是原版物品或尚未录入的新内容。"

    # Keep total reply strictly compact (~350 chars max) to avoid bloating chat context
    lines = [f"- {name}：{summary}" for name, summary in hits]
    return "\n".join(lines)[:420]


@mcp.tool()
def fib_guide(topic: str) -> str:
    """按主题查询《菌染亵渎》宏观玩法攻略（例如：开局、古卷、黑市、菌染、生存）。返回精简段落供聊天参考。"""
    t = (topic or "").strip().lower()
    if not GUIDES_DIR.is_dir():
        return "暂无已生成的专题攻略文档。"

    best_text = ""
    for md in sorted(GUIDES_DIR.glob("*.md")):
        content = md.read_text(encoding="utf-8", errors="replace")
        if t in md.stem.lower() or t in content.lower():
            best_text = content.strip()
            break

    if not best_text:
        available = [p.stem for p in sorted(GUIDES_DIR.glob("*.md")) if p.stem != "index"]
        return f"未命中「{topic}」专题。当前可查专题：{', '.join(available) or '暂无'}。"

    return best_text[:600]


if __name__ == "__main__":
    mcp.run()
