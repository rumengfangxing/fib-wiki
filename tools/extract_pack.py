#!/usr/bin/env python3
"""
FIB Codex Extractor (Single Source of Truth -> Dual-View KB + SQLite FTS5 + Static Wiki + Audit Report)

Usage:
  python3 tools/extract_pack.py --pack-dir /path/to/Fungal-Infection-Blasphemy- --out-dir .
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import sqlite3
from pathlib import Path
from typing import Any


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def load_zh_lang(pack_dir: Path) -> tuple[dict[str, str], dict[str, list[str]]]:
    """Load item/block Chinese names and FIB shift-tooltips from kubejs/assets/*/lang/zh_cn.json."""
    names: dict[str, str] = {}
    tooltips: dict[str, list[str]] = {}
    assets_dir = pack_dir / "kubejs" / "assets"
    if not assets_dir.is_dir():
        return names, tooltips

    for lang_file in sorted(assets_dir.glob("*/lang/zh_cn.json")):
        try:
            data = json.loads(read_text(lang_file))
        except Exception:
            continue
        for k, v in data.items():
            if not isinstance(v, str):
                continue
            clean_v = re.sub(r"§[0-9a-fk-or]", "", v).strip()
            m_item = re.match(r"^(?:item|block)\.([a-z0-9_]+)\.([a-z0-9_/]+)$", k)
            if m_item:
                names[f"{m_item.group(1)}:{m_item.group(2)}"] = clean_v
                continue
            m_tip = re.match(r"^(?:item|block)\.([a-z0-9_]+)\.([a-z0-9_/]+)\.tooltip(?:\.shift)?\.(\d+)$", k)
            if m_tip:
                item_id = f"{m_tip.group(1)}:{m_tip.group(2)}"
                tooltips.setdefault(item_id, []).append(clean_v)
    return names, tooltips


def extract_scrolls(pack_dir: Path, names: dict[str, str], tooltips: dict[str, list[str]]) -> list[dict[str, Any]]:
    """Parse Goety research scrolls from kubejs/server_scripts/goety_research.js."""
    path = pack_dir / "kubejs" / "server_scripts" / "goety_research.js"
    if not path.is_file():
        return []
    text = read_text(path)
    scrolls: list[dict[str, Any]] = []

    # Match register/create research blocks
    block_re = re.compile(r"event\.(?:create|register)\(\s*['\"]([^'\"]+)['\"][^\{]*\{(.*?)\}\s*\)", re.S)
    for m in block_re.finditer(text):
        rid = m.group(1)
        body = m.group(2)
        m_scroll = re.search(r"setScroll\(\s*['\"]([^'\"]+)['\"]\s*\)", body)
        m_name = re.search(r"setDisplayName\(\s*['\"]([^'\"]+)['\"]\s*\)", body)
        item_id = m_scroll.group(1) if m_scroll else f"fib:{rid}_scroll"
        display = m_name.group(1) if m_name else names.get(item_id, rid)
        reqs = re.findall(r"addRequirement\(\s*['\"]([^'\"]+)['\"]\s*\)", body)
        scrolls.append({
            "id": item_id,
            "research_id": rid,
            "name": display,
            "zh_name": names.get(item_id, display),
            "requires": reqs,
            "tooltips": tooltips.get(item_id, []),
            "source_file": "kubejs/server_scripts/goety_research.js",
        })
    return scrolls


def extract_ritual_types(pack_dir: Path) -> list[dict[str, Any]]:
    """Parse custom Goety ritual types from kubejs/server_scripts/recipe/仪式配方/new_ritual.js."""
    path = pack_dir / "kubejs" / "server_scripts" / "recipe" / "仪式配方" / "new_ritual.js"
    if not path.is_file():
        return []
    text = read_text(path)
    out: list[dict[str, Any]] = []
    for m in re.finditer(r"event\.create\(\s*['\"]([^'\"]+)['\"][^\{]*\{(.*?)\}\s*\)", text, re.S):
        rtype = m.group(1)
        body = m.group(2)
        m_range = re.search(r"range\s*=\s*(\d+)", body)
        blocks = re.findall(r"['\"]([^'\"]+:[^'\"]+)['\"]", body)
        # Exclude jei icon if matched last
        m_icon = re.search(r"setJeiIcon\(\s*['\"]([^'\"]+)['\"]\s*\)", body)
        icon = m_icon.group(1) if m_icon else ""
        req_blocks = [b for b in blocks if b != icon]
        out.append({
            "ritual_type": rtype,
            "range": int(m_range.group(1)) if m_range else 12,
            "required_blocks": req_blocks,
            "icon": icon,
            "source_file": "kubejs/server_scripts/recipe/仪式配方/new_ritual.js",
        })
    return out


COIN_ZH: dict[str, str] = {
    "lightmanscurrency:coin_copper": "铜币",
    "lightmanscurrency:coin_iron": "铁币",
    "lightmanscurrency:coin_gold": "金币",
    "lightmanscurrency:coin_emerald": "绿宝石币",
    "lightmanscurrency:coin_diamond": "钻石币",
    "lightmanscurrency:coin_netherite": "下界合金币",
}


def format_trade_price(rule: dict[str, Any], names: dict[str, str]) -> str:
    """Format Lightman's Currency sale/purchase/barter trade price into readable Chinese."""
    if rule.get("TradeType") == "BARTER":
        parts: list[str] = []
        for key in ("BarterItem", "BarterItem2"):
            b = rule.get(key)
            if isinstance(b, dict) and b.get("ID"):
                bid = b["ID"]
                cnt = b.get("Count", 1)
                parts.append(f"{names.get(bid, bid)}×{cnt}")
        return " + ".join(parts)

    price = rule.get("Price", {})
    if isinstance(price, dict):
        if price.get("Free"):
            return "免费"
        val = price.get("Value")
        if isinstance(val, list):
            parts = []
            for entry in val:
                if isinstance(entry, dict) and entry.get("Coin"):
                    cid = entry["Coin"]
                    amt = entry.get("Amount", 1)
                    parts.append(f"{amt} {COIN_ZH.get(cid, cid)}")
            return " + ".join(parts)
        return str(val or "")
    return str(price)


def extract_shops(pack_dir: Path, names: dict[str, str]) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    """Parse Lightman's Currency PersistentTraders.json and flag duplicate offers."""
    path = pack_dir / "config" / "lightmanscurrency" / "PersistentTraders.json"
    if not path.is_file():
        return [], []
    data = json.loads(read_text(path))
    shops: list[dict[str, Any]] = []
    issues: list[dict[str, str]] = []

    for trader in data.get("Traders", []):
        tid = trader.get("ID", "unknown")
        tname = trader.get("Name", tid)
        owner = trader.get("OwnerName", "")
        offers: list[dict[str, Any]] = []
        seen_sell: set[str] = set()

        for rule in trader.get("Trades", []):
            direction = rule.get("TradeType", "SALE")
            price_str = format_trade_price(rule, names)
            sell_items = rule.get("SellItem", [])
            if isinstance(sell_items, dict):
                sell_items = [sell_items]
            for si in sell_items:
                item_id = si.get("ID", "")
                if not item_id:
                    continue
                count = si.get("Count", 1)
                key = f"{direction}:{item_id}"
                if key in seen_sell:
                    issues.append({
                        "severity": "P2",
                        "category": "shop_duplicate",
                        "message": f"商店「{tname}」({tid}) 存在重复上架商品: {item_id}",
                        "file": "config/lightmanscurrency/PersistentTraders.json",
                    })
                seen_sell.add(key)
                offers.append({
                    "item_id": item_id,
                    "name": names.get(item_id, item_id),
                    "count": count,
                    "direction": direction,
                    "price": price_str,
                })
        shops.append({
            "id": tid,
            "name": tname,
            "owner": owner,
            "offer_count": len(offers),
            "offers": offers,
        })
    return shops, issues


def extract_loot_and_audit(pack_dir: Path) -> tuple[dict[str, list[str]], list[dict[str, str]]]:
    """Build item -> loot_table reverse index and detect orphan fibloot tables."""
    fibloot_root = pack_dir / "kubejs" / "data" / "fibloot" / "loot_tables"
    item_to_tables: dict[str, list[str]] = {}
    issues: list[dict[str, str]] = []
    if not fibloot_root.is_dir():
        return item_to_tables, issues

    all_tables: dict[str, Path] = {}
    all_raw_texts: list[str] = []

    for jf in sorted(fibloot_root.rglob("*.json")):
        rel = jf.relative_to(fibloot_root).with_suffix("").as_posix()
        table_id = f"fibloot:{rel}"
        all_tables[table_id] = jf
        raw = read_text(jf)
        all_raw_texts.append(raw)
        try:
            obj = json.loads(raw)
        except Exception:
            continue
        for pool in obj.get("pools", []):
            for entry in pool.get("entries", []):
                if entry.get("type") == "minecraft:item" and entry.get("name"):
                    item_to_tables.setdefault(entry["name"], []).append(table_id)

    # Check references across kubejs/data and kubejs/server_scripts
    search_corpus = "\n".join(all_raw_texts)
    for extra in (pack_dir / "kubejs" / "server_scripts").rglob("*.js"):
        search_corpus += "\n" + read_text(extra)
    for extra in (pack_dir / "kubejs" / "data").rglob("*.json"):
        if fibloot_root not in extra.parents:
            search_corpus += "\n" + read_text(extra)

    for table_id in sorted(all_tables):
        if "/special/scrolls/" in table_id and table_id not in search_corpus:
            issues.append({
                "severity": "P0",
                "category": "orphan_loot_table",
                "message": f"古卷战利品表 `{table_id}` 未被任何地牢或父战利品表引用（可能导致古卷无法自然掉落）",
                "file": str(all_tables[table_id].relative_to(pack_dir).as_posix()),
            })
    return item_to_tables, issues


def extract_gateways(pack_dir: Path) -> list[dict[str, Any]]:
    gw_root = pack_dir / "kubejs" / "data" / "fibgateway" / "gateways"
    if not gw_root.is_dir():
        return []
    out: list[dict[str, Any]] = []
    for jf in sorted(gw_root.rglob("*.json")):
        rel = jf.relative_to(gw_root).with_suffix("").as_posix()
        try:
            obj = json.loads(read_text(jf))
        except Exception:
            continue
        out.append({
            "id": f"fibgateway:{rel}",
            "size": obj.get("size", "medium"),
            "waves": len(obj.get("waves", [])),
            "source_file": str(jf.relative_to(pack_dir).as_posix()),
        })
    return out


def extract_quests(pack_dir: Path) -> tuple[list[dict[str, Any]], set[str]]:
    chapters_dir = pack_dir / "config" / "ftbquests" / "quests" / "chapters"
    quests: list[dict[str, Any]] = []
    referenced_items: set[str] = set()
    if not chapters_dir.is_dir():
        return quests, referenced_items

    for snbt in sorted(chapters_dir.glob("*.snbt")):
        raw = read_text(snbt)
        m_title = re.search(r'^\s*title:\s*"([^"]+)"', raw, re.M)
        chap_title = re.sub(r"&[0-9a-fk-or]", "", m_title.group(1)) if m_title else snbt.stem
        items = re.findall(r'\bitem:\s*"([a-z0-9_]+:[a-z0-9_/]+)"', raw)
        referenced_items.update(items)
        q_titles = [re.sub(r"&[0-9a-fk-or]", "", t) for t in re.findall(r'\btitle:\s*"([^"]+)"', raw)]
        quests.append({
            "chapter_id": snbt.stem,
            "title": chap_title,
            "quest_count": max(0, len(q_titles) - 1),
            "sample_titles": q_titles[1:12],
            "referenced_item_count": len(set(items)),
            "source_file": f"config/ftbquests/quests/chapters/{snbt.name}",
        })
    return quests, referenced_items


def run_config_and_hygiene_audit(pack_dir: Path, quest_items: set[str]) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []

    # 1. Lightman's Currency crafting lock vs FTB Quests
    lc_common = pack_dir / "config" / "lightmanscurrency-common.txt"
    if lc_common.is_file():
        txt = read_text(lc_common)
        if "canCraftTraderInterface=false" in txt and "lightmanscurrency:item_trader_interface" in quest_items:
            issues.append({
                "severity": "P0",
                "category": "config_quest_conflict",
                "message": "任务书要求制作 `lightmanscurrency:item_trader_interface`，但 `canCraftTraderInterface=false` 禁用了合成",
                "file": "config/lightmanscurrency-common.txt",
            })

    # 2. Stale dimdungeons configs
    for stale in sorted((pack_dir / "config").glob("dimdungeons*.toml")):
        issues.append({
            "severity": "P2",
            "category": "stale_config",
            "message": f"残留已移除模组配置: `{stale.name}`",
            "file": f"config/{stale.name}",
        })

    # 3. Duplicate jars between mods/ and DLC/
    mods_dir = pack_dir / "mods"
    dlc_dir = pack_dir / "DLC"
    if mods_dir.is_dir() and dlc_dir.is_dir():
        mod_jars = {p.name for p in mods_dir.glob("*.jar")}
        for dj in sorted(dlc_dir.rglob("*.jar")):
            if dj.name in mod_jars:
                issues.append({
                    "severity": "P2",
                    "category": "duplicate_dlc_jar",
                    "message": f"`{dj.relative_to(pack_dir).as_posix()}` 与 `mods/{dj.name}` 重复存在",
                    "file": str(dj.relative_to(pack_dir).as_posix()),
                })

    # 4. Runtime artifacts committed at repo root
    for rt in ("TrashSlotSaveState.json", "enigmatic_persistence.dat"):
        if (pack_dir / rt).is_file():
            issues.append({
                "severity": "P2",
                "category": "runtime_artifact",
                "message": f"仓库根目录包含个人运行态文件 `{rt}`",
                "file": rt,
            })

    return issues


def build_player_catalog(
    names: dict[str, str],
    tooltips: dict[str, list[str]],
    scrolls: list[dict[str, Any]],
    ritual_types: list[dict[str, Any]],
    shops: list[dict[str, Any]],
    loot_rev: dict[str, list[str]],
    gateways: list[dict[str, Any]],
    quests: list[dict[str, Any]],
) -> dict[str, Any]:
    """Build clean, code-free player knowledge cards for Bot MCP & static cloud retrieval."""
    entries: list[dict[str, Any]] = []

    # Scrolls
    for sc in scrolls:
        sources = loot_rev.get(sc["id"], [])
        tip_text = " ".join(sc["tooltips"][:3])
        req_text = " + ".join(sc["requires"]) if sc["requires"] else "无前置"
        summary = f"{sc['zh_name']}（古卷研究）：前置 {req_text}。"
        if tip_text:
            summary += f" {tip_text}"
        if sources:
            summary += f" 掉落表：{', '.join(sources[:3])}。"
        entries.append({
            "kind": "scroll",
            "id": sc["id"],
            "name": sc["zh_name"],
            "aliases": [sc["name"], sc["research_id"], sc["id"]],
            "summary": summary[:320],
        })

    # Ritual types
    for rt in ritual_types:
        blocks_str = "、".join(rt["required_blocks"][:6])
        entries.append({
            "kind": "ritual_type",
            "id": f"ritual:{rt['ritual_type']}",
            "name": f"自定义仪式：{rt['ritual_type']}",
            "aliases": [rt["ritual_type"], "仪式"],
            "summary": f"仪式类型「{rt['ritual_type']}」：祭坛周边 {rt['range']} 格内需摆放 {blocks_str}。",
        })

    # Shop items (grouped by item_id)
    shop_map: dict[str, list[str]] = {}
    for sh in shops:
        for of in sh["offers"]:
            act = {"SALE": "购买", "PURCHASE": "回收", "BARTER": "以物换物"}.get(of["direction"], of["direction"])
            shop_map.setdefault(of["item_id"], []).append(f"{sh['name']}({act}: {of['price']})")

    for item_id, shop_notes in sorted(shop_map.items()):
        zh = names.get(item_id, item_id)
        tips = " ".join(tooltips.get(item_id, [])[:2])
        summary = f"{zh}：可在 {'；'.join(shop_notes[:3])}。"
        if tips:
            summary += f" {tips}"
        entries.append({
            "kind": "shop_item",
            "id": item_id,
            "name": zh,
            "aliases": [item_id],
            "summary": summary[:320],
        })

    # Gateways
    for gw in gateways:
        entries.append({
            "kind": "gateway",
            "id": gw["id"],
            "name": f"传送门试炼：{gw['id'].split('/')[-1]}",
            "aliases": [gw["id"], "传送门", "试炼"],
            "summary": f"试炼门扉 `{gw['id']}`：规模 {gw['size']}，共 {gw['waves']} 波。",
        })

    # Quest chapters
    for q in quests:
        samples = "、".join(q["sample_titles"][:6])
        entries.append({
            "kind": "quest_chapter",
            "id": f"quest:{q['chapter_id']}",
            "name": f"任务章节：{q['title']}",
            "aliases": [q["title"], "任务书"],
            "summary": f"任务章节「{q['title']}」包含约 {q['quest_count']} 个节点，涵盖：{samples}。",
        })

    return {
        "schema_version": "1.0",
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "entry_count": len(entries),
        "entries": entries,
    }


def write_sqlite(db_path: Path, catalog: dict[str, Any]) -> None:
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(str(db_path))
    try:
        conn.execute(
            "CREATE VIRTUAL TABLE player_kb USING fts5(kind, id, name, aliases, summary, tokenize='unicode61')"
        )
        rows = [
            (e["kind"], e["id"], e["name"], " ".join(e.get("aliases", [])), e["summary"])
            for e in catalog["entries"]
        ]
        conn.executemany("INSERT INTO player_kb VALUES (?, ?, ?, ?, ?)", rows)
        conn.commit()
    finally:
        conn.close()


def write_audit_markdown(out_path: Path, issues: list[dict[str, str]]) -> None:
    lines = [
        "# FIB 整合包自动化体检报告",
        "",
        f"> 自动生成时间：`{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}` · 共发现 **{len(issues)}** 项待核查问题",
        "",
    ]
    if not issues:
        lines.append("当前未发现自动化规则命中的断链或配置冲突。")
    else:
        lines.append("| 级别 | 类别 | 说明 | 位置 |")
        lines.append("| :--- | :--- | :--- | :--- |")
        for it in sorted(issues, key=lambda x: x["severity"]):
            lines.append(f"| **{it['severity']}** | `{it['category']}` | {it['message']} | `{it['file']}` |")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_wiki_reference(out_dir: Path, scrolls: list[dict[str, Any]], shops: list[dict[str, Any]], gateways: list[dict[str, Any]]) -> None:
    ref_dir = out_dir / "docs" / "reference"
    ref_dir.mkdir(parents=True, exist_ok=True)

    # Scrolls page
    s_lines = ["# 古卷与研究树（自动同步）", "", "| 古卷 | 研究 ID | 前置研究 | 说明 |", "| :--- | :--- | :--- | :--- |"]
    for sc in scrolls:
        req = "、".join(sc["requires"]) if sc["requires"] else "无"
        tip = (sc["tooltips"][0] if sc["tooltips"] else "").replace("|", "/")
        s_lines.append(f"| {sc['zh_name']} | `{sc['research_id']}` | {req} | {tip} |")
    (ref_dir / "scrolls.md").write_text("\n".join(s_lines) + "\n", encoding="utf-8")

    # Shops page
    sh_lines = ["# 常驻商店与黑市价目（自动同步）", ""]
    for sh in shops:
        sh_lines.append(f"## {sh['name']}")
        sh_lines.append("")
        sh_lines.append("| 物品 | 类型 | 数量 | 价格 |")
        sh_lines.append("| :--- | :--- | :--- | :--- |")
        for of in sh["offers"][:40]:
            act = {"SALE": "出售", "PURCHASE": "回收", "BARTER": "以物换物"}.get(of["direction"], of["direction"])
            sh_lines.append(f"| {of['name']} | {act} | {of['count']} | `{of['price']}` |")
        sh_lines.append("")
    (ref_dir / "shops.md").write_text("\n".join(sh_lines) + "\n", encoding="utf-8")

    # Gateways page
    g_lines = ["# 试炼门扉清单（自动同步）", "", "| 门扉 ID | 规模 | 波数 |", "| :--- | :--- | :--- |"]
    for gw in gateways:
        g_lines.append(f"| `{gw['id']}` | {gw['size']} | {gw['waves']} |")
    (ref_dir / "gateways.md").write_text("\n".join(g_lines) + "\n", encoding="utf-8")


def write_llms_txt(out_dir: Path, catalog: dict[str, Any], repo_slug: str) -> None:
    lines = [
        "# Fungal Infection : Blasphemy (FIB) Modpack Knowledge Index",
        "",
        "> Machine-readable static index for cloud LLMs and local MCP servers.",
        f"> Entries indexed: {catalog['entry_count']}",
        "",
        "## Cloud Endpoints (GitHub Raw / Pages)",
        f"- Player Catalog (JSON): https://raw.githubusercontent.com/{repo_slug}/main/kb/player/catalog.json",
        f"- Dev Audit Report (MD): https://raw.githubusercontent.com/{repo_slug}/main/kb/dev/audit_report.md",
        f"- Scrolls Reference (MD): https://raw.githubusercontent.com/{repo_slug}/main/docs/reference/scrolls.md",
        f"- Shops Reference (MD): https://raw.githubusercontent.com/{repo_slug}/main/docs/reference/shops.md",
        f"- Gateways Reference (MD): https://raw.githubusercontent.com/{repo_slug}/main/docs/reference/gateways.md",
    ]
    (out_dir / "kb" / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description="Extract FIB modpack data into dual-view KB, SQLite FTS5, and Wiki.")
    ap.add_argument("--pack-dir", required=True, help="Path to Fungal-Infection-Blasphemy- repository")
    ap.add_argument("--out-dir", default=".", help="Path to fib-wiki repository root")
    ap.add_argument("--wiki-repo", default="rumengfangxing/fib-wiki", help="GitHub slug for llms.txt links")
    args = ap.parse_args()

    pack_dir = Path(args.pack_dir).resolve()
    out_dir = Path(args.out_dir).resolve()
    (out_dir / "kb" / "player").mkdir(parents=True, exist_ok=True)
    (out_dir / "kb" / "dev").mkdir(parents=True, exist_ok=True)

    names, tooltips = load_zh_lang(pack_dir)
    scrolls = extract_scrolls(pack_dir, names, tooltips)
    ritual_types = extract_ritual_types(pack_dir)
    shops, shop_issues = extract_shops(pack_dir, names)
    loot_rev, loot_issues = extract_loot_and_audit(pack_dir)
    gateways = extract_gateways(pack_dir)
    quests, quest_items = extract_quests(pack_dir)
    hygiene_issues = run_config_and_hygiene_audit(pack_dir, quest_items)

    all_issues = loot_issues + shop_issues + hygiene_issues
    catalog = build_player_catalog(names, tooltips, scrolls, ritual_types, shops, loot_rev, gateways, quests)

    (out_dir / "kb" / "player" / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (out_dir / "kb" / "dev" / "dev_index.json").write_text(
        json.dumps({
            "generated_at": catalog["generated_at"],
            "scrolls": scrolls,
            "ritual_types": ritual_types,
            "shops": shops,
            "gateways": gateways,
            "quests": quests,
            "issues": all_issues,
        }, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    write_sqlite(out_dir / "kb" / "codex.db", catalog)
    write_audit_markdown(out_dir / "kb" / "dev" / "audit_report.md", all_issues)
    write_wiki_reference(out_dir, scrolls, shops, gateways)
    write_llms_txt(out_dir, catalog, args.wiki_repo)

    print(f"[FIB Codex] Indexed {catalog['entry_count']} player entries, {len(all_issues)} audit issues.")


if __name__ == "__main__":
    main()
