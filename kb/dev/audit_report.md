# FIB 整合包自动化体检报告

> 自动生成时间：`2026-12-21 23:10 UTC` · 共发现 **79** 项待核查问题

| 级别 | 类别 | 说明 | 位置 |
| :--- | :--- | :--- | :--- |
| **P0** | `orphan_loot_table` | 古卷战利品表 `fibloot:gameplay/special/scrolls/tier3_nether_end` 未被任何地牢或父战利品表引用（可能导致古卷无法自然掉落） | `kubejs/data/fibloot/loot_tables/gameplay/special/scrolls/tier3_nether_end.json` |
| **P0** | `config_quest_conflict` | 任务书要求制作 `lightmanscurrency:item_trader_interface`，但 `canCraftTraderInterface=false` 禁用了合成 | `config/lightmanscurrency-common.txt` |
| **P2** | `stale_config` | 残留已移除模组配置: `dimdungeons-client.toml` | `config/dimdungeons-client.toml` |
| **P2** | `stale_config` | 残留已移除模组配置: `dimdungeons-common-r190.toml` | `config/dimdungeons-common-r190.toml` |
| **P2** | `stale_config` | 残留已移除模组配置: `dimdungeons-common-r207.toml` | `config/dimdungeons-common-r207.toml` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/0Pack2Reload-Forge-1.20.1-1.0.1.jar` 与 `mods/0Pack2Reload-Forge-1.20.1-1.0.1.jar` 重复存在 | `DLC/优化/0Pack2Reload-Forge-1.20.1-1.0.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/0World2Create-Universal-1.19-1.20.X-1.0.0.jar` 与 `mods/0World2Create-Universal-1.19-1.20.X-1.0.0.jar` 重复存在 | `DLC/优化/0World2Create-Universal-1.19-1.20.X-1.0.0.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/ApricityUI-forge-1.20.1-1.3.1-lite.jar` 与 `mods/ApricityUI-forge-1.20.1-1.3.1-lite.jar` 重复存在 | `DLC/优化/ApricityUI-forge-1.20.1-1.3.1-lite.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/AsyncParticles-20.1.4.7-1.20.1.jar` 与 `mods/AsyncParticles-20.1.4.7-1.20.1.jar` 重复存在 | `DLC/优化/AsyncParticles-20.1.4.7-1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/BetterF3-7.0.2-Forge-1.20.1.jar` 与 `mods/BetterF3-7.0.2-Forge-1.20.1.jar` 重复存在 | `DLC/优化/BetterF3-7.0.2-Forge-1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/Brute-Force-Culling-Revived-forge-1.20.1-2.2.6.jar` 与 `mods/Brute-Force-Culling-Revived-forge-1.20.1-2.2.6.jar` 重复存在 | `DLC/优化/Brute-Force-Culling-Revived-forge-1.20.1-2.2.6.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/CreateLazyTick-2.7.33-6.0.x-forge-1.20.1.jar` 与 `mods/CreateLazyTick-2.7.33-6.0.x-forge-1.20.1.jar` 重复存在 | `DLC/优化/CreateLazyTick-2.7.33-6.0.x-forge-1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/DLC-Manager-5.0.0-beta1-forge-1.20.1.jar` 与 `mods/DLC-Manager-5.0.0-beta1-forge-1.20.1.jar` 重复存在 | `DLC/优化/DLC-Manager-5.0.0-beta1-forge-1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/FastFurnace-1.20.1-8.0.2.jar` 与 `mods/FastFurnace-1.20.1-8.0.2.jar` 重复存在 | `DLC/优化/FastFurnace-1.20.1-8.0.2.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/FastSuite-1.20.1-5.1.2.jar` 与 `mods/FastSuite-1.20.1-5.1.2.jar` 重复存在 | `DLC/优化/FastSuite-1.20.1-5.1.2.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/Fastquit-3.0.2+1.20.1forge.jar` 与 `mods/Fastquit-3.0.2+1.20.1forge.jar` 重复存在 | `DLC/优化/Fastquit-3.0.2+1.20.1forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/Harium-mc1.20.1-2.0-cumulative-hotfix-v2.jar` 与 `mods/Harium-mc1.20.1-2.0-cumulative-hotfix-v2.jar` 重复存在 | `DLC/优化/Harium-mc1.20.1-2.0-cumulative-hotfix-v2.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/ImmediatelyFast-Forge-1.5.5+1.20.4.jar` 与 `mods/ImmediatelyFast-Forge-1.5.5+1.20.4.jar` 重复存在 | `DLC/优化/ImmediatelyFast-Forge-1.5.5+1.20.4.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/Ixeris-4.6.11-1.20.1-forge.jar` 与 `mods/Ixeris-4.6.11-1.20.1-forge.jar` 重复存在 | `DLC/优化/Ixeris-4.6.11-1.20.1-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/Kerria-1.4.0-1.20.1-forge.jar` 与 `mods/Kerria-1.4.0-1.20.1-forge.jar` 重复存在 | `DLC/优化/Kerria-1.4.0-1.20.1-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/Krypton Reno-forge-1.20.1-26.1.1-1.20.1.jar` 与 `mods/Krypton Reno-forge-1.20.1-26.1.1-1.20.1.jar` 重复存在 | `DLC/优化/Krypton Reno-forge-1.20.1-26.1.1-1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/Log-Begone-Forge-1.20.1-1.0.8.jar` 与 `mods/Log-Begone-Forge-1.20.1-1.0.8.jar` 重复存在 | `DLC/优化/Log-Begone-Forge-1.20.1-1.0.8.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/YeetusExperimentus-Forge-2.3.0-build.4+mc1.20.1.jar` 与 `mods/YeetusExperimentus-Forge-2.3.0-build.4+mc1.20.1.jar` 重复存在 | `DLC/优化/YeetusExperimentus-Forge-2.3.0-build.4+mc1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/[万用皮肤补丁] CustomSkinLoader_ForgeV2-14.26.1.jar` 与 `mods/[万用皮肤补丁] CustomSkinLoader_ForgeV2-14.26.1.jar` 重复存在 | `DLC/优化/[万用皮肤补丁] CustomSkinLoader_ForgeV2-14.26.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/[修复GPU内存泄漏] gpumemleakfix-1.20.1-1.8.jar` 与 `mods/[修复GPU内存泄漏] gpumemleakfix-1.20.1-1.8.jar` 重复存在 | `DLC/优化/[修复GPU内存泄漏] gpumemleakfix-1.20.1-1.8.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/[随意优化] randomoptimization-1.7.7-all.jar` 与 `mods/[随意优化] randomoptimization-1.7.7-all.jar` 重复存在 | `DLC/优化/[随意优化] randomoptimization-1.7.7-all.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/alltheleaks-1.1.6-1.20.1-forge.jar` 与 `mods/alltheleaks-1.1.6-1.20.1-forge.jar` 重复存在 | `DLC/优化/alltheleaks-1.1.6-1.20.1-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/alternate_current-mc1.20-1.7.0.jar` 与 `mods/alternate_current-mc1.20-1.7.0.jar` 重复存在 | `DLC/优化/alternate_current-mc1.20-1.7.0.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/asynclogger-2.2.3+1.20.1-forge.jar` 与 `mods/asynclogger-2.2.3+1.20.1-forge.jar` 重复存在 | `DLC/优化/asynclogger-2.2.3+1.20.1-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/betterbiomeblend-forge-1.20.1-1.4.0.jar` 与 `mods/betterbiomeblend-forge-1.20.1-1.4.0.jar` 重复存在 | `DLC/优化/betterbiomeblend-forge-1.20.1-1.4.0.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/biomespy-1.3.3-all.jar` 与 `mods/biomespy-1.3.3-all.jar` 重复存在 | `DLC/优化/biomespy-1.3.3-all.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/bons_and_furious-1.1.0.jar` 与 `mods/bons_and_furious-1.1.0.jar` 重复存在 | `DLC/优化/bons_and_furious-1.1.0.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/byepregen-1.20.1-1.1.3.3-all.jar` 与 `mods/byepregen-1.20.1-1.1.3.3-all.jar` 重复存在 | `DLC/优化/byepregen-1.20.1-1.1.3.3-all.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/collections_of_optimizations-6.0.3-all.jar` 与 `mods/collections_of_optimizations-6.0.3-all.jar` 重复存在 | `DLC/优化/collections_of_optimizations-6.0.3-all.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/createbetterfps-1.20.1-1.1.3.jar` 与 `mods/createbetterfps-1.20.1-1.1.3.jar` 重复存在 | `DLC/优化/createbetterfps-1.20.1-1.1.3.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/createthreadedtrains-forge-1.20.1-1.0.0.jar` 与 `mods/createthreadedtrains-forge-1.20.1-1.0.0.jar` 重复存在 | `DLC/优化/createthreadedtrains-forge-1.20.1-1.0.0.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/deuf-1.20.1-1.3.jar` 与 `mods/deuf-1.20.1-1.3.jar` 重复存在 | `DLC/优化/deuf-1.20.1-1.3.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/efficient_hashing-forge-1.0.2+1.20.1.jar` 与 `mods/efficient_hashing-forge-1.0.2+1.20.1.jar` 重复存在 | `DLC/优化/efficient_hashing-forge-1.0.2+1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/emberlens-mc1.20.1-1.8.10.jar` 与 `mods/emberlens-mc1.20.1-1.8.10.jar` 重复存在 | `DLC/优化/emberlens-mc1.20.1-1.8.10.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/farmcollisionless-1.20.1-1.1.2.jar` 与 `mods/farmcollisionless-1.20.1-1.1.2.jar` 重复存在 | `DLC/优化/farmcollisionless-1.20.1-1.1.2.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/fast-ip-ping-v1.0.12-mc1.20.4-forge.jar` 与 `mods/fast-ip-ping-v1.0.12-mc1.20.4-forge.jar` 重复存在 | `DLC/优化/fast-ip-ping-v1.0.12-mc1.20.4-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/fastali-2.2-all.jar` 与 `mods/fastali-2.2-all.jar` 重复存在 | `DLC/优化/fastali-2.2-all.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/fastjei-2.3-all.jar` 与 `mods/fastjei-2.3-all.jar` 重复存在 | `DLC/优化/fastjei-2.3-all.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/fastsounds-0.5.jar` 与 `mods/fastsounds-0.5.jar` 重复存在 | `DLC/优化/fastsounds-0.5.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/fastvancements-1.3.jar` 与 `mods/fastvancements-1.3.jar` 重复存在 | `DLC/优化/fastvancements-1.3.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/ferritecore-6.0.1-forge.jar` 与 `mods/ferritecore-6.0.1-forge.jar` 重复存在 | `DLC/优化/ferritecore-6.0.1-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/fix_attack_lag-1.2.0-1.20.1.jar` 与 `mods/fix_attack_lag-1.2.0-1.20.1.jar` 重复存在 | `DLC/优化/fix_attack_lag-1.2.0-1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/flerovium-forge-1.20.1-1.2.19-all.jar` 与 `mods/flerovium-forge-1.20.1-1.2.19-all.jar` 重复存在 | `DLC/优化/flerovium-forge-1.20.1-1.2.19-all.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/gbf-1.0.2.jar` 与 `mods/gbf-1.0.2.jar` 重复存在 | `DLC/优化/gbf-1.0.2.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/gnetum-2.5.2+1.20.1-forge.jar` 与 `mods/gnetum-2.5.2+1.20.1-forge.jar` 重复存在 | `DLC/优化/gnetum-2.5.2+1.20.1-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/harimt-forge-1.20.1-2.0-all-hotfix.jar` 与 `mods/harimt-forge-1.20.1-2.0-all-hotfix.jar` 重复存在 | `DLC/优化/harimt-forge-1.20.1-2.0-all-hotfix.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/immersive_optimization-forge-1.20.1-0.2.0.jar` 与 `mods/immersive_optimization-forge-1.20.1-0.2.0.jar` 重复存在 | `DLC/优化/immersive_optimization-forge-1.20.1-0.2.0.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/jasione-1.0.9+1.20.1-forge.jar` 与 `mods/jasione-1.0.9+1.20.1-forge.jar` 重复存在 | `DLC/优化/jasione-1.0.9+1.20.1-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/jsonate-1.0.1.jar` 与 `mods/jsonate-1.0.1.jar` 重复存在 | `DLC/优化/jsonate-1.0.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/lanserverproperties-1.11.1-forge.jar` 与 `mods/lanserverproperties-1.11.1-forge.jar` 重复存在 | `DLC/优化/lanserverproperties-1.11.1-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/ldip-2.1.jar` 与 `mods/ldip-2.1.jar` 重复存在 | `DLC/优化/ldip-2.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/lightload-1.0.1.jar` 与 `mods/lightload-1.0.1.jar` 重复存在 | `DLC/优化/lightload-1.0.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/lightspeed-1.20.1-2.0.6hotfix.jar` 与 `mods/lightspeed-1.20.1-2.0.6hotfix.jar` 重复存在 | `DLC/优化/lightspeed-1.20.1-2.0.6hotfix.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/lmft-1.0.4+1.20.1-forge.jar` 与 `mods/lmft-1.0.4+1.20.1-forge.jar` 重复存在 | `DLC/优化/lmft-1.0.4+1.20.1-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/mixin-booster-0.1.3+1.20.1.jar` 与 `mods/mixin-booster-0.1.3+1.20.1.jar` 重复存在 | `DLC/优化/mixin-booster-0.1.3+1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/modernfix-forge-5.28.0-mc1.20.1.jar` 与 `mods/modernfix-forge-5.28.0-mc1.20.1.jar` 重复存在 | `DLC/优化/modernfix-forge-5.28.0-mc1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/oculus-flywheel-compat-Forge-2.0.3.jar` 与 `mods/oculus-flywheel-compat-Forge-2.0.3.jar` 重复存在 | `DLC/优化/oculus-flywheel-compat-Forge-2.0.3.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/ocuwheel-forge-1.20.1-1.0.2.jar` 与 `mods/ocuwheel-forge-1.20.1-1.0.2.jar` 重复存在 | `DLC/优化/ocuwheel-forge-1.20.1-1.0.2.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/quantified api-omni-2.2.4.jar` 与 `mods/quantified api-omni-2.2.4.jar` 重复存在 | `DLC/优化/quantified api-omni-2.2.4.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/resourcefulconfig-forge-1.20.1-2.1.3.jar` 与 `mods/resourcefulconfig-forge-1.20.1-2.1.3.jar` 重复存在 | `DLC/优化/resourcefulconfig-forge-1.20.1-2.1.3.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/rubidium-extra-0.5.4.4+mc1.20.1-build.131.jar` 与 `mods/rubidium-extra-0.5.4.4+mc1.20.1-build.131.jar` 重复存在 | `DLC/优化/rubidium-extra-0.5.4.4+mc1.20.1-build.131.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/ruok-forge_1.20.1_Pre-Release_6-1.7.4.jar` 与 `mods/ruok-forge_1.20.1_Pre-Release_6-1.7.4.jar` 重复存在 | `DLC/优化/ruok-forge_1.20.1_Pre-Release_6-1.7.4.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/smsn-forge-1.4.3-1.20.1.jar` 与 `mods/smsn-forge-1.4.3-1.20.1.jar` 重复存在 | `DLC/优化/smsn-forge-1.4.3-1.20.1.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/spark-1.10.53-forge.jar` 与 `mods/spark-1.10.53-forge.jar` 重复存在 | `DLC/优化/spark-1.10.53-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/structure_layout_optimizer-forge-1.0.12.jar` 与 `mods/structure_layout_optimizer-forge-1.0.12.jar` 重复存在 | `DLC/优化/structure_layout_optimizer-forge-1.0.12.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/super_resolution-forge-1.20.1-0.9.2-alpha.2+opengl.jar` 与 `mods/super_resolution-forge-1.20.1-0.9.2-alpha.2+opengl.jar` 重复存在 | `DLC/优化/super_resolution-forge-1.20.1-0.9.2-alpha.2+opengl.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/sweeper_maid-1.1.3.jar` 与 `mods/sweeper_maid-1.1.3.jar` 重复存在 | `DLC/优化/sweeper_maid-1.1.3.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/taczaccel-omni-1.3.6.jar` 与 `mods/taczaccel-omni-1.3.6.jar` 重复存在 | `DLC/优化/taczaccel-omni-1.3.6.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/优化/zstdnet-1.20.1-forge-1.5.0.jar` 与 `mods/zstdnet-1.20.1-forge-1.5.0.jar` 重复存在 | `DLC/优化/zstdnet-1.20.1-forge-1.5.0.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/开发模组/IBEEditor-1.20-2.2.8-forge.jar` 与 `mods/IBEEditor-1.20-2.2.8-forge.jar` 重复存在 | `DLC/开发模组/IBEEditor-1.20-2.2.8-forge.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/开发模组/[创世神] worldedit-mod-7.2.15.jar` 与 `mods/[创世神] worldedit-mod-7.2.15.jar` 重复存在 | `DLC/开发模组/[创世神] worldedit-mod-7.2.15.jar` |
| **P2** | `duplicate_dlc_jar` | `DLC/开发模组/[可视化配方编写] visual_recipe_editor1.20.1-1.1.0.jar` 与 `mods/[可视化配方编写] visual_recipe_editor1.20.1-1.1.0.jar` 重复存在 | `DLC/开发模组/[可视化配方编写] visual_recipe_editor1.20.1-1.1.0.jar` |
| **P2** | `runtime_artifact` | 仓库根目录包含个人运行态文件 `TrashSlotSaveState.json` | `TrashSlotSaveState.json` |
| **P2** | `runtime_artifact` | 仓库根目录包含个人运行态文件 `enigmatic_persistence.dat` | `enigmatic_persistence.dat` |
