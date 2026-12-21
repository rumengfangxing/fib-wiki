#!/usr/bin/env python3
"""
FIB Developer MCP Server (Full Dev View: file paths, raw structures, and pack audit).
Intended strictly for developer agents (Antigravity / IDE / CI), NOT player chat bots.
"""

from __future__ import annotations

import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP

REPO_ROOT = Path(__file__).resolve().parent.parent
DEV_INDEX = REPO_ROOT / "kb" / "dev" / "dev_index.json"
AUDIT_MD = REPO_ROOT / "kb" / "dev" / "audit_report.md"

mcp = FastMCP("fib-dev-codex")


@mcp.tool()
def dev_get_audit_report() -> str:
    """返回最新一次整合包自动化体检报告（断链战利品表、配置与任务冲突、重复商店/DLC jar 等）。"""
    if not AUDIT_MD.is_file():
        return "尚未生成体检报告，请先运行 tools/extract_pack.py。"
    return AUDIT_MD.read_text(encoding="utf-8")


@mcp.tool()
def dev_search_raw(query: str) -> str:
    """在开发者全量索引中检索古卷、仪式、商店、门扉或任务章节（包含源码文件路径与完整字段）。"""
    if not DEV_INDEX.is_file():
        return "尚未生成 dev_index.json，请先运行 tools/extract_pack.py。"
    data = json.loads(DEV_INDEX.read_text(encoding="utf-8"))
    ql = (query or "").strip().lower()
    matches = []
    for section in ("scrolls", "ritual_types", "shops", "gateways", "quests"):
        for item in data.get(section, []):
            raw = json.dumps(item, ensure_ascii=False)
            if ql in raw.lower():
                matches.append({"section": section, "record": item})
                if len(matches) >= 8:
                    return json.dumps(matches, ensure_ascii=False, indent=2)
    return json.dumps(matches, ensure_ascii=False, indent=2) if matches else f"未命中: {query}"


if __name__ == "__main__":
    mcp.run()
