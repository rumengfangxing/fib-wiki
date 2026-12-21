# 敌对城镇、压制器与世界探索

整合包通过 **文礼（Civillis 2.0.1）** 与自研 **文礼冒险（Civil Adventure 1.4.0）** 搭建了一套完整的「文明安全区 vs. 敌对派系城镇」领地对抗机制，并配齐了 **Xaero 大地图战术终端** 与 **81 座汉化结构**的探险家指南针。

## 文明安全区（文礼系统）

- **核心作用**：通过建筑、功能方块（含莱特曼交易机、拍卖台、储液罐等）提升区块文明度，撑起最大半径 **496 格** 的文明结界，压制普通感染体自然生成并令低阶怪物避让；文明衰落机制已关闭，安全区一旦建成不会凭空衰退。
- **不死锚点与检测**：使用**文明检测器**可随时查看所在区块文明度、派系归属与危险分；不死锚点在文明比例达标时可在 `256` 格内提供保护。
- **注意事项**：`CityWorld` 死城街区与 `When Dungeons Arise` 的 39 座大型地牢均强制允许敌对生成，且**精英单位与重度危险区（阈值 `≥ 0.9`）会强行压过文明安全区**。

## 三大敌对派系城镇与领地侵蚀

当野外敌对锚点聚集并达到威胁门槛，会演化为动态敌对城镇，全派系怪物获得强力增幅，且在张力拉满或玩家破坏锚点时触发**领地反扑围攻**：

| 敌对派系 | 全派系基础增幅 | 两大演化方向 | 关键锚点与反扑事件 |
| :--- | :--- | :--- | :--- |
| **感染派系** | 攻/甲/韧性 `+25%`、生命 `+35%`、抗寒 III / 再生 III / 活力 III | **狂潮菌群** / **甲壳母巢** | 锚点：脑骸、雏生联合心智、肉囊、蜂巢肿瘤；反扑触发「菌巢警报」。⚠️ **玩家踏入该领地每 5 秒刷新标记 II + 疯狂 II**！ |
| **灾厄诡厄派系** | 攻击 `+15%`、护甲 `+15%` | **诡厄秘仪** / **铁血远征** | 锚点：黑暗祭坛、诅咒之笼、刷怪笼、钟；反扑触发「灾厄号角」突击队。 |
| **焦土古遗迹派系** | 攻击 `+15%` | **灰烬军团** / **余烬圣殿** | 锚点：古代青铜火盆、残破黑曜石柱；反扑触发「古遗迹苏醒」。 |

## 冒险区压制核心（战术压制器）与 Xaero 战术地图

- **压制核心用法**：放置在敌对城镇附近（干扰半径 **6 区块 / 96 格**），勾选要镇压的派系增幅条目或「封锁蔓延」，**一次性投入材料**（默认每条 T1 消耗 `4× 紫水晶碎片`、T2 消耗 `8×`），调谐 **10 秒**后启动即可持续瘫痪敌方增幅，不再按时间持续烧料。
- **可用压制燃料时长**：绿宝石币（1 分钟）、灵质（2 分钟）、钻石币（4 分钟）、灵魂绿宝石（5 分钟）、**浓缩生物质（10 分钟）**、下界合金币（15 分钟）。
- **Xaero 大地图战争迷雾**：手持**世界情报终端**或打开 Xaero 大地图，可直观看到半透明红色的敌对冒险区覆层；玩家移动自动勘探周围 9×9 区块迷雾。

## 探险家指南针：81 座重点结构中英双语速查

探险家指南针最大搜索半径 **10,000 格**且直接显示精确坐标。为彻底解决「中文搜不到 / 英文不认识」的问题，以下列出整合包全部 **81 座定制汉化结构**的准确中英对照（搜索时输入任意一侧即可）：

### 真菌感染（Spore，13 座）
- **废弃真菌研究所** `spore:abandoned_lab` · **真菌生物质塔** `spore:biomass_tower` · **地下掩体** `spore:bunker`
- **真菌大教堂** `spore:cathedral` · **收容牢房** `spore:cell` · **废弃信号塔** `spore:celltower`
- **感染教堂** `spore:church` · **废弃医院** `spore:hospital` · **感染实验室** `spore:laboratory`
- **废弃军营** `spore:military_camp` · **采矿前哨站** `spore:mining_outpost` · **真菌前哨** `spore:outpost` · **感染村庄** `spore:village`

### 诡厄巫法与启示录（Goety / Revelation / Delight，20 座）
- **黑曜集会所** `goety:black_assembly` · **凋萎破屋** `goety:blighted_shack` · **埋葬仪式坛** `goety:buried_ritual`
- **诡厄地穴** `goety:crypt` · **黑暗庄园** `goety:dark_manor` · **终末终端** `goety:final_terminal`
- **荒芜墓园** `goety:graveyard` · **红树林高塔** `goety:mangrove_tower` · **不祥铁匠铺** `goety:ominous_blacksmith`
- **王室贡殿** `goety:royal_tribute` · **荒废修道院** `goety:ruined_monastery` · **孤僻雪屋** `goety:secluded_igloo`
- **巫术要塞** `goety:sorcerous_keep` · **蛛魔巢穴** `goety:spider_den` · **狂风神龛** `goety:wind_shrine` · **残破林地府邸** `goety:wrecked_mansion`
- **启示教堂** `goety_revelation:church` · **寒霜庭院** `goety_revelation:frostyard` · **废弃营地** `goetydelight:abandoned_camp` · **灵质瓜田** `goetydelight:ectoplasmic_melon_field`

### 血肉重铸 & 薪火化阳（9 座）
- **废弃血肉实验室** `biomancy:abandoned_lab` · **生物质尖塔** `biomancy:biomass_tower` · **腐骸巨蠕虫** `biomancy:carcass_worm` · **收容失效巨蠕虫** `biomancy:keter_worm` · **血肉秘库** `biomancy:vault`
- **萨科塔雕像** `torchesbecomesunlight:sankta_statue` · **萨尔贡旅馆** `torchesbecomesunlight:sargon_hotel` · **星门遗迹** `torchesbecomesunlight:stargate` · **乌萨斯村落** `torchesbecomesunlight:ursus_village`

### 地牢浮现之时（When Dungeons Arise，39 座）
- **高阶宝库/舰队**：**天际挑战者号** `heavenly_challenger` · **天际征服者号** `heavenly_conqueror` · **天际骑士号** `heavenly_rider` · **提丰巨舰** `typhon` · **炽炎铸造厂** `foundry` · **凯拉要塞** `keep_kayra` · **设拉子皇宫** `shiraz_palace` · **机械巢穴** `mechanical_nest` · **末地飞禽馆（梦幻塔楼）** `aviary`
- **中阶要塞/塔楼**：**古代斗兽场** `coliseum` · **瘟疫收容院** `plague_asylum` · **焦灼矿坑** `scorched_mines` · **深层采矿系统** `mining_system` · **山巅修道院** `monastery` · **荆棘高塔** `thornborn_towers` · **强盗双塔** `bandit_towers` · **灾厄堡垒** `illager_fort` · **灾厄海盗船** `illager_corsair` · **灾厄桨帆船** `illager_galley` · **亡灵海盗船** `undead_pirate_ship` · **刻律涅牝鹿神殿** `ceryneian_hind` · **虫蚀神殿** `infested_temple` · **废弃神庙** `abandoned_temple`
- **小型据点/营地**：**荒废浴场** `bathhouse` · **强盗村落** `bandit_village` · **渔夫小屋** `fishing_hut` · **巨型蘑菇屋** `giant_mushroom` · **绿林酒馆** `greenwood_pub` · **灾厄营地** `illager_campsite` · **灾厄风车** `illager_windmill` · **丛林树屋** `jungle_tree_house` · **海岸灯塔** `lighthouse` · **商队营地** `merchant_campsite` · **蘑菇小屋** `mushroom_house` · **蘑菇矿井** `mushroom_mines` · **蘑菇村庄** `mushroom_village` · **小型飞艇** `small_blimp` · **草原小屋** `small_prairie_house` · **许愿井** `wishing_well`
