# World Conquest · 完整版本映射与变更记录

共 23 个版本，重排为 `v1.0.0` 到 `v2.5.1`。说明列摘自作者手写的 update-record.txt。

| 新编号 | 原版号 | 日期 | 体积 | 变化 | 新增函数 | 更新内容 |
|---|---|---|---|---|---|---|
| **v1.0.0** | 1.0.0 | 2026.6.19 | 75.6 KB | 初始 | addLog, attackCell, buildTurnOrder, calcActionPoints | 实现基础功能：国家模拟，上帝模式（策反，叛乱，裂解，陨石，攻防加成），战报，排名 |
| **v1.1.0** | 1.0.1 | 2026.6.27 | 82.6 KB | +7 KB | renderCountryInfo | 增加国家详情功能：点击地图可查看某个国家的具体情况 |
| **v1.1.1** | 1.0.2 | 2026.6.27 | 96.2 KB | +13.6 KB | applyAttackResult, checkWinner, draw, order | 修改了介绍页面，增加了介绍动画 |
| **v1.2.0** | 1.1.0 | 2026.6.28 | 109.2 KB | +13 KB | applyConfig, closeSetupModal, countOuterCells, openSetupModal | 增加了选择地图和国家数量的功能 |
| **v1.2.1** | 1.2.0 | 2026.6.28 | 110 KB | +0.8 KB | — | 加入区域价值权重，优化AI策略；优化叛变概率；动态调整分裂阈值；为落后联盟提供追赶机会 |
| **v1.2.2** | 1.2.4 | 2026.6.28 | 115.3 KB | +5.2 KB | addAttackEffect, loop, startRenderLoop, stopRenderLoop | UI优化：1.战斗时格子上有白色扩散圆环（命中）/ 联盟色闪光+粒子（占领）； 2.右侧「联盟排名」面板不再是空的——有彩色条形图 +  排名； 3.日志区最新消息贴在底部，kill 消息红色左边框，回合开始是灰色分割线； 4.游戏结束后动画循环自动停止，不会崩溃。 |
| **v1.3.0** | 1.3.0 | 2026.6.28 | 124.3 KB | +9 KB | generateRandomMap, wouldDisconnect | 新增了“虚空格”，地图模式可选“虚空模式” |
| **v1.3.1** | 1.3.1 | 2026.6.29 | 126 KB | +1.7 KB | plantSeeds | 虚空模式的地形会团聚出现，而非散乱分布 |
| **v1.4.0** | 1.3.4 | 2026.6.30 | 133.3 KB | +7.3 KB | generateNamesFromTheme | 新增三个国家tag池 |
| **v1.4.1** | 1.3.5 | 2026.6.30 | 133.4 KB | +0.1 KB | — | 修复了联盟名显示错误的问题 |
| **v2.0.0** | 1.4.0 | 2026.6.30 | 147.7 KB | +14.2 KB | kingdomDeclareWar, kingdomProposeAlly, kingdomResetDiplomacy, kingdomSetTax | 新增王朝模式 |
| **v2.0.1** | 1.4.1 | 2026.6.30 | 150.7 KB | +3 KB | adaptConfigForMode | 修复了王朝模式不适用于某些情况的bug |
| **v2.0.2** | 1.4.3 | 2026.6.30 | 159 KB | +8.3 KB | aiPersonalityBehavior, aiTryProposeAlly, calcTaxMoraleDelta, continueSpectate | 王朝模式成功上线 |
| **v2.0.3** | 1.4.4 | 2026.6.30 | 161.8 KB | +2.9 KB | — | 王朝模式下，修复提瓦特tag发生命名出错的问题 |
| **v2.1.0** | 1.5.1 | 2026.7.8 | 177.2 KB | +15.4 KB | checkPolicyOffer, doPlayerCommandTurn, getPlayerPolicySummary, kingdomClearCommand | 王朝模式下，新增政策系统，优化了税率系统 |
| **v2.1.1** | 1.5.2 | 2026.7.8 | 171.3 KB | -6 KB | drawBlankMap, resetGodButtons, runCountryAttackLoop, setControlButtons | 简化代码 |
| **v2.2.0** | 1.5.3 | 2026.7.9 | 174.2 KB | +2.9 KB | applySavedGameState, getSavedGameData, hasSavedGame, loadSavedGameState | 新增存档功能（简易版） |
| **v2.3.0** | 1.5.4 | 2026.7.9 | 180.7 KB | +6.6 KB | buildSaveSnapshot, createSaveEntry, downloadSaveArchive, escapeHtml | 存档功能可下载存档至电脑，再次打开可选择存档 |
| **v2.3.1** | 1.5.5 | 2026.7.9 | 183 KB | +2.3 KB | getCanvasGridPosition | 很糟糕的UI优化 |
| **v2.3.2** | 1.5.6 | 2026.7.9 | 182.9 KB | -0.1 KB | — | 非常棒的UI优化 |
| **v2.4.0** | 1.5.7.1 | 2026.7.9 | 187.5 KB | +4.6 KB | generateEspionageIntel, getCountryIntel, getEspionageLevel | 改进谍报系统 |
| **v2.5.0** | 1.5.7.2 | 2026.7.9 | 194.1 KB | +6.6 KB | canSeeCountry, getFogVisibleCountryIds, getPlayerAllianceId, handleKingdomPlayerDefeat | 加入战争迷雾 |
| **v2.5.1** | 1.5.7.3 | 2026.7.9 | 194.8 KB | +0.6 KB | setGodPowerButtonsDisabled | 改进机制，填补了漏洞，包括但不限于： 神战模式推进 王朝模式推进 随机地图/标准地图 战争迷雾 政策弹窗 玩家死亡后继续观战 存档读取后的状态恢复 地图格子、国家 cells、联盟成员三份状态同步 上帝技能按钮在神战/王朝下的启用状态 |

## 未纳入版本线的文件

| 文件 | 说明 |
|---|---|
| `world_conquest truemap alpha.html` | 2026.6.22 的 alpha 试验版，作者标注"失败"，内容独一无二但与主线无关 |
| `world_conquest.html` | 与 `1.5.7.3` 字节完全一致，是同一文件的副本 |
| `template.html` | 构建模板，由 build_html.py 注入地形数据后生成最终 HTML |
| `terrain_array.js` / `terrain_data.js` | 构建中间产物，地形数据数组 |
| `gen_terrain_v2.py` / `gen_landmask.py` / `apply_terrain.py` / `build_html.py` | 地形生成与构建脚本 |

## 构建链

```
gen_terrain_v2.py  →  terrain_array.js  →  build_html.py  →  最终单文件 HTML
     (生成 200x100 地形掩码)      (地形数据)        (注入 template.html)
```

