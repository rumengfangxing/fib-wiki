# FIB 整合包汉化对齐与任务书核对清单（开发自查专用）

> 本文件仅归档于 `kb/dev/` 供开发者自查与后续修包参考，**不进入**玩家向 Wiki 与 QQ 群 Bot 知识库。
> 基于 `Fungal-Infection-Blasphemy-` 最新提交 `a8e9b65` 六路并发 DeepResearch 交叉核验汇总。

## 一、FTB Quests 任务书未翻译 / 暴露内部 ID 项

1. **大量裸露英文枚举与物品注册名（集中于 `4F1B000800000001.snbt` 等，抽检 47 处）**：
   - 自定义仪式类型未纯中文化：`research · 识文解字祭坛`、`basic · 基础仪式祭坛`、`infect · 菌染仪式祭坛`、`star · 星辰仪式祭坛` 及 `[自定义仪式类型：research/basic/infect/star]`。
   - 描述中直接暴露英文 ID：`overworld_key`（应为 `主界之钥`）、`apocalyptium`、`fib:soul_research_scroll`、`fib:scientific_scroll`、`fib:forging_arts_scroll`、`fib:magic_tools_scroll`、`fib:summoning_scroll`、`fib:elemental_magic_scroll`、`fib:advanced_soul_knowledge_scroll`、`fib:elemental_creation_scroll`、`fib:reality_creation_scroll`、`fib:purgatory_scroll`、`fib:apocalypse_scroll`；以及 `Create` / `LSO` / `Diet` / `Civillis` / `Nuke` 中英混排。
2. **任务书数值/规则与实际配置冲突**：
   - `config/ftbquests/quests/chapters/4.snbt` 文案写「菌兽构建者积满 100 生物质孵化灾变体」，但 `sporeconfig.toml` 当前实际值为 **`200`**。
   - `config/ftbquests/quests/chapters/52A27E23FEBA1075.snbt` 节点「贸易终端 · 接入自动商路」要求提交 `lightmanscurrency:item_trader_interface`（物品交易机接口），但 `config/lightmanscurrency-common.txt` 中 `canCraftTraderInterface=false` 禁用了其合成。
   - 卷轴简称与游戏物品名不统一：如 `item.fib.scientific_scroll` 物品名为「论:以科学体系重构黑魔法」（任务书称「科学研究」），`reality_creation_scroll` 物品名为「研究一:现实创生」。

## 二、键位与 Tooltip 文本错位 / 乱码

1. **弹药盒 Tooltip 错写按键**：`item.tacz.ammo_box.tooltip.shift.1` 写着 `按 B 切射速`，但 `options.txt` 中 `key_key.tacz.fire_select.desc` 实际默认绑定为 **`G`**。
2. **默认键位冲突**：
   - `V` 同时绑定了 `chokehold_execution.execute`（发动处决 / 锁喉）、`tacz.melee.desc`（TACZ 近战）和 `tacz.zoom.desc`（TACZ 变倍）。
   - `R` 同时绑定了 `tacz.reload.desc` 与 `fib_mod.turret_reload`。
3. **乱码字符**：`kubejs/assets/fib/lang/zh_cn.json` 中 `item.fib.skill_shooter_experience.tooltip.1` 存在异常占位/乱码字符（`全能老兵手` 处）。

## 三、本地汉化缺口与双包覆盖不一致

1. **双汉化冲突**：`lightmanscurrency` 的 ATM 在 `resourcepacks/补充汉化材质包-1.20.1.zip` 中为 `自动取款机`，但在 `kubejs/assets/lightmanscurrency/lang/zh_cn.json` 中为 `ATM机`。
2. **永恒之门缺汉化（10/16 座）**：`kubejs/assets/fibgateway/lang/zh_cn.json` 仅汉化了 `boss/`（2 座）和 `relic/`（4 座），其余 `collective/`（5 座）与 `endless/`（5 座）均缺少中文显示名。
3. **LSO 禁用功能残留汉化**：`legendarysurvivaloverhaul` 已关闭饮水（`Thirst Enabled = false`），但 `kubejs/assets/legendarysurvivaloverhaul/lang/zh_cn.json` 仍保留 6 条水壶附魔汉化，容易误导玩家。
4. **模组本体缺 `zh_cn.json`**：
   - `mods/handson_delight-forge-1.20.1-1.7.0.jar` 无简体中文文件（仅 `en_us` / `ru_ru`）。
   - `mods/sweeper_maid-1.1.3.jar` 无 `zh_cn.json`（靠配置文件中文字符串显示）。
   - `item.relics.relic_experience_bottle`、`item.touhou_little_maid.smart_slab_*`、`item.lightmanscurrency.terminal`、`block.lightmanscurrency.coin_mint` 在所扫语言包中存在缺键，建议在 `kubejs/assets/` 中补齐。
   - `torchesbecomesunlight` 中 `crazelyseon_proxy` 刷怪蛋仍带 `(wip)` 标记。
5. **结构俗称与官方译名对照**：`dungeons_arise:aviary` 在 `explorerscompass` 汉化中为「末地飞禽馆」（群友俗称「梦幻塔楼」），Wiki 中已做双标处理；如需统一可在 `kubejs/assets/explorerscompass/lang/zh_cn.json` 调整。
