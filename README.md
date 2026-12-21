# FIB Wiki & Codex（《菌染亵渎》独立攻略站 + 双视图 MCP）

本仓库独立于整合包主仓 `Fungal-Infection-Blasphemy-`，以**单一事实源**同时驱动：
1. **GitHub Pages 静态攻略站**（VitePress 深色主题 + 内置中文秒搜）
2. **本地 QQ 群聊天 Bot MCP**（`mcp/bot_mcp.py`，仅暴露 `fib_lookup` / `fib_guide` 两个极简工具，只读玩家向摘要，零代码细节污染）
3. **开发者自查归档与云端 LLM 检索**（`mcp/dev_mcp.py`、`kb/dev/audit_report.md`、`kb/llms.txt`、`kb/player/catalog.json`）

## 快速上手

### 1. 本地从整合包主仓一键抽取与体检
```bash
python3 tools/extract_pack.py --pack-dir "E:\McPack\Packmaking\GIT\versions\Fungal Infection Blasphemy" --out-dir .
```
运行后会同步刷新：
- `kb/player/catalog.json` & `kb/codex.db`（玩家与 Bot 专用纯净知识库）
- `kb/dev/audit_report.md` & `kb/dev/dev_index.json`（开发自查与断链体检报告）
- `docs/reference/*.md`（自动同步的古卷/商店/门扉 Wiki 页）
- `kb/llms.txt`（供云端 LLM 一键索引的入口清单）

### 2. 本地跑 QQ 群聊天 Bot MCP（无代码污染）
```bash
pip install -r mcp/requirements.txt
python3 mcp/bot_mcp.py
```
> 若 Bot 机器上没有克隆整合包，可直接设环境变量 `FIB_WIKI_REMOTE_REPO=rumengfangxing/fib-wiki`，自动从 GitHub Raw 读最新玩家词典。

### 3. GitHub 云命令与云端 Agent 秒查
- **云端一键同步并重建 Wiki 站**：
  ```bash
  gh workflow run sync-and-deploy.yml -R rumengfangxing/fib-wiki
  ```
- **云端 LLM / 无本地仓检索（毫秒级，无需克隆几百 MB 主仓）**：
  ```bash
  python3 tools/fib_query.py "恶魔门扉" --remote rumengfangxing/fib-wiki
  ```
  或直接拉取：
  - `https://raw.githubusercontent.com/rumengfangxing/fib-wiki/main/kb/llms.txt`
  - `https://raw.githubusercontent.com/rumengfangxing/fib-wiki/main/kb/player/catalog.json`
  - `https://raw.githubusercontent.com/rumengfangxing/fib-wiki/main/kb/dev/audit_report.md`
