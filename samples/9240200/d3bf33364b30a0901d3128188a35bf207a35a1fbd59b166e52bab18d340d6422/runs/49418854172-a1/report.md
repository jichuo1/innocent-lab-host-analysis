## 模块源码快照

- 来源：published
- 捕获时间（UTC）：2026-10-15T14:19:32.431433Z
- 源码 HEAD：5422fad1e3f798252619d610a0504573ff47211b
- 快照 SHA-256：2fa2d3b70f73fa431ed83267a9519c726a41b67de39eb7ee785813de39067120
- 源码树 SHA-256：37745f8f27c41c22eab6e0bc780c6af700d650f49c3f004f862bf9c5f1548a5c
- 含未提交修改：True
- 时效状态：published_unverified_worktree

## 静态事实核对（程序计算）

登记页面 10 个，登记路径 25 条；其中 22 条有静态调用证据，3 条未检出。路径数量与状态以静态矩阵为准，AI 文字可能存在计数或解释错误。

方法定义数与调用边数不是同一计量单位，二者相除不能作为覆盖率或故障判据。证据 ID 校验只检查引用存在，不代表每项 AI 推论都已验证。未提交源码应按文件哈希追溯，不应为采纳 AI 建议而清理或丢弃工作树。

# 页面多路径覆盖与样式变化审计

分析结果：REVIEW_REQUIRED

任务执行成功不等于模块适配通过。评论区、动态页最高优先级；所有登记路径分别核对。静态证据；AI 已完成独立分析（见后文），运行期样式启用未知。

| 家族 | 类数 | Compose 方法 | 外部 invoke 边 | 证据 |
|---|---:|---:|---:|---|
| comment_compose | 2178 | 187 | 1119 | static_invoke_observed |
| comment_legacy_v2 | 495 | 0 | 730 | static_invoke_observed |
| comment_native_exp3 | 11 | 0 | 18 | static_invoke_observed |
| comment_native_legacy | 46 | 0 | 128 | static_invoke_observed |
| comment_native_next | 4 | 0 | 13 | static_invoke_observed |
| comment_other_ui:(root) | 206 | 2 | 139 | static_invoke_observed |
| comment_other_ui:adapter | 7 | 0 | 22 | static_invoke_observed |
| comment_other_ui:nextwidget | 15 | 0 | 12 | static_invoke_observed |
| comment_other_ui:span | 15 | 0 | 11 | static_invoke_observed |
| comment_other_ui:view | 191 | 0 | 55 | static_invoke_observed |
| comment_other_ui:webview | 3 | 0 | 1 | static_invoke_observed |
| comment_other_ui:widget | 94 | 10 | 149 | static_invoke_observed |
| danmaku_kotlin | 119 | 2 | 110 | static_invoke_observed |
| danmaku_legacy | 0 | 0 | 0 | absent |
| detail_legacy | 0 | 0 | 0 | absent |
| detail_theseus_ugc | 1590 | 22 | 494 | static_invoke_observed |
| detail_theseus_united | 3784 | 62 | 3619 | static_invoke_observed |
| dynamic_compose | 907 | 133 | 450 | static_invoke_observed |
| dynamic_legacy | 2012 | 53 | 1440 | static_invoke_observed |
| dynamic_opus | 886 | 41 | 267 | static_invoke_observed |
| dynamic_other:appointment | 9 | 1 | 2 | static_invoke_observed |
| dynamic_other:card | 170 | 59 | 154 | static_invoke_observed |
| dynamic_other:commonCore | 16 | 0 | 7 | static_invoke_observed |
| dynamic_other:commonPerf | 5 | 1 | 4 | static_invoke_observed |
| dynamic_other:commonUi | 16 | 2 | 10 | static_invoke_observed |
| dynamic_other:lightBrowser | 38 | 3 | 14 | static_invoke_observed |
| dynamic_other:playershare | 1 | 0 | 3 | static_invoke_observed |
| dynamic_other_legacy | 1427 | 1 | 2010 | static_invoke_observed |
| home_legacy | 437 | 65 | 298 | static_invoke_observed |
| home_new_frame | 66 | 12 | 61 | static_invoke_observed |
| mine_account_model | 132 | 0 | 44 | static_invoke_observed |
| mine_native | 205 | 6 | 47 | static_invoke_observed |
| pgc_legacy | 215 | 0 | 251 | static_invoke_observed |
| pgc_theseus | 1579 | 70 | 733 | static_invoke_observed |
| player_java | 856 | 0 | 3102 | static_invoke_observed |
| player_kotlin | 357 | 0 | 481 | static_invoke_observed |
| search_compose | 1553 | 355 | 1118 | static_invoke_observed |
| search_native | 1137 | 1 | 4109 | static_invoke_observed |
| story_kotlin | 0 | 0 | 0 | absent |
| story_native | 2063 | 39 | 2207 | static_invoke_observed |

## 需要复核的变化

- comment_compose: structure_or_call_path_changed
- comment_legacy_v2: structure_or_call_path_changed
- comment_native_exp3: structure_or_call_path_changed
- comment_native_legacy: structure_or_call_path_changed
- comment_native_next: structure_or_call_path_changed
- comment_other_ui:(root): structure_or_call_path_changed
- comment_other_ui:adapter: structure_or_call_path_changed
- comment_other_ui:nextwidget: structure_or_call_path_changed
- comment_other_ui:span: structure_or_call_path_changed
- comment_other_ui:view: structure_or_call_path_changed
- comment_other_ui:webview: structure_or_call_path_changed
- comment_other_ui:widget: structure_or_call_path_changed
- danmaku_kotlin: structure_or_call_path_changed
- detail_theseus_ugc: structure_or_call_path_changed
- detail_theseus_united: structure_or_call_path_changed
- dynamic_compose: structure_or_call_path_changed
- dynamic_legacy: structure_or_call_path_changed
- dynamic_opus: structure_or_call_path_changed
- dynamic_other:appointment: structure_or_call_path_changed
- dynamic_other:card: structure_or_call_path_changed
- dynamic_other:commonCore: structure_or_call_path_changed
- dynamic_other:commonPerf: structure_or_call_path_changed
- dynamic_other:commonUi: structure_or_call_path_changed
- dynamic_other:lightBrowser: structure_or_call_path_changed
- dynamic_other:playershare: structure_or_call_path_changed
- dynamic_other_legacy: structure_or_call_path_changed
- home_legacy: structure_or_call_path_changed
- home_new_frame: structure_or_call_path_changed
- mine_account_model: structure_or_call_path_changed
- mine_native: structure_or_call_path_changed
- pgc_legacy: structure_or_call_path_changed
- pgc_theseus: structure_or_call_path_changed
- player_java: structure_or_call_path_changed
- player_kotlin: structure_or_call_path_changed
- search_compose: structure_or_call_path_changed
- search_native: structure_or_call_path_changed
- story_native: structure_or_call_path_changed
- comment_kotlin_moss: protocol_signature_or_call_path_changed
- danmaku_kotlin_moss: protocol_signature_or_call_path_changed
- detail_kotlin_moss: protocol_signature_or_call_path_changed
- dynamic_kotlin_moss: protocol_signature_or_call_path_changed
- player_kotlin_moss: protocol_signature_or_call_path_changed
- search_kotlin_moss: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/account/interfaces/v1/KAccountInterfaceV1Moss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/ad/im/v1/KBusinessChatMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/coldstart/v1/KColdStartMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/distribution/KDistributionMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/dynamic/v2/KOpusMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/dynamic/v2/KTribeeMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/feed/v1/KFeedMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/gopm/widget/v1/KWidgetMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/home/v1/KHomeMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/im/v1/KChatMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/im/v1/KimMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/im/v2/KImMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/interfaces/v1/KHistoryMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/interfaces/v1/KMediaMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/interfaces/v1/KSearchMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/listener/v1/KListenerMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/mine/v1/KMineMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/overseas/app/v1/KSplashMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/overseas/app/v1/KSubmissionMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/overseas/ogv/v1/KBangumiMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/playeronline/v1/KPlayerOnlineMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/playerunite/v1/KPlayerMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/resource/v1/KLegacyResourceMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/resource/v1/KModuleMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/search/v2/KSearchMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/show/childchannel/v1/KKidsChannelMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/show/mixture/v1/KMixtureMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/show/popular/v1/KPopularMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/show/rank/v1/KRankMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/story/v1/KStoryMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/topic/v1/KTopicMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/translation/v1/KTranslationMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/view/v1/KLegacyViewMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/view/v1/KViewMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/app/wall/v1/KWallMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/broadcast/message/im/v2/KNotifyV2Moss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/broadcast/message/main/KSearchMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/broadcast/message/search/KSearchMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/broadcast/v1/KBroadcastRoomMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/broadcast/v1/KLaserMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/broadcast/v2/KLaserMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/community/interfacess/cosmoconn/v1/CosmoInterfaceMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/community/interfacess/cosmoconn/v1/KCosmoInterfaceMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/community/interfacess/watch/v1/KWatchInterfaceMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/community/service/cert/v1/KFieldCertMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/community/service/favorite/v1/KFavoriteMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/community/service/govern/v1/KQoeMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/dynamic/interfaces/feed/v1/KFeedMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/dynamic/interfaces/vote/v1/KVoteMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/entitle/hub/interfaces/KEntitleHubMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/im/customer/interfaces/KCustomerInterfaceMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/im/gateway/interfaces/v1/KImGatewayApiMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/im/interfaces/v1/KImInterfaceMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/live/app/interfaces/api/grpc/v1/KMoreLiveMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/live/app/room/v1/KUniversalInteractMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/live/approom/api/grpc/v1/KDanmuMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/live/play_gateway/KPlayGatewayMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/live/xroom_extend/api/v1/KReportMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/main/community/reply/v2/KReplyMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/pgc/gateway/view/v1/KViewMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/polymer/chronos/v1/KChronosServiceMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/polymer/contract/KContractMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/relation/interfaces/KRelationInterfaceMoss;: protocol_signature_or_call_path_changed
- unregistered_protocol:Lcom/bapis/bilibili/subtitle/KSubtitleMoss;: protocol_signature_or_call_path_changed

## 原生资源变化

{'added': 2, 'removed': 126, 'changed': 7746}

## 未归类的源码多路径候选

- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/agent/host/HostAgentWindow.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/hook/HookEntry.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/hook/RoamingCompatHook.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/hook/VersionAdapter.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/hook/VersionAdapterContract.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/hook/feature/KotlinMossChannel.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/hook/feature/KotlinMossReplyBridge.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/hook/feature/NativeFeedbackPanel.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/hook/feature/ReplyTopologyComposeMenu.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/runtime/HostThreadGuard.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/runtime/replytopology/ReplyTopologyGraphBuilder.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/ui/skin/activity/SkinnedActivity.kt
- Bilibili_Innocent_Lab/app/src/main/java/com/Bilibili_Innocent_Lab/xposedmodule/ui/skin/liquid/LiquidRefractionBackendApi33.kt

## 未归类协议调用者

完整列表见 priority-summary.json；这些调用者不会静默排除。

## 未覆盖边界

- Server-controlled visual variants without structural changes may be invisible
- Invoke edges do not resolve interface dispatch or prove runtime activation
- Obfuscation/DEX relocation can change fingerprints without a new style
- Unknown families are investigation candidates, not confirmed new styles
# AI 适配分析

AI 建议；证据引用已检查，仍须人工及真机验证。

本单元覆盖 9.24.0(9240200) 对 9.23.0(9230300) 的评论区与动态页共 8 条登记路径。静态矩阵显示 8 条路径全部为 static_invoke_observed，runtime_enabled 均 unknown、module_coverage 均 requires_installer_review，因此任何路径都不能判定为适配通过。变化侧：评论区 comment_compose 类数 2140→2178、compose 方法 178→187、外部调用边 1139→1119；comment_legacy_v2 三计数不变(495/0/730)但指纹由 cf67…→cb13…；native_legacy(46/128)、native_next(4/13)、native_exp3(11/18) 计数全同、指纹全变。动态页 dynamic_legacy 2020→2012 类、1444→1440 边，compose 906→907 类、449→450 边，opus 889→886 类、方法/边不变。协议侧 java/kotlin MOSS 定义数与实际调用边两侧完全一致（评论 50/50、130/25；动态 134/134、382/27），说明协议层结构未变，变化集中在 UI 家族侧，指纹变化也可能来自 DEX 重排或混淆改名，不等于新样式。共同协议是否存在跨家族消费者、安装器/定位器在各路径的命中与兜底均未读到运行条件，保持未知；深挖抽样显示 comment_compose 家族含 kntr/common/comment/card/action 与 route 包，dynamic_opus 家族为 kntr/app/following/opusDetail 的 stateMachine/api 类，属抽样不代表整套实现。

本单元覆盖 home 与 search 两页四个登记路径，目标 9.24.0(9240200) 对比基线 9.23.0(9230300)，证书一致，均为 arm64-v8a。四条路径的静态证据值均为 static_invoke_observed，runtime_enabled 与 module_coverage 均为 unknown/requires_installer_review，因此本报告不判定适配通过。差异面：home_legacy 类数 417→437、外部调用边 293→298、指纹变化（E017/E003）；home_new_frame 66→66 类、compose 方法 11→12、边 60→61（E013/E003）；search_native 1137←1149 类、边 4084→4109（E004）；search_compose 1538→1553 类、compose 方法 354→355、边 1106→1118（E018/E004）。两个 MOSS 协议定义数与调用边数在两版完全一致（java 24/23、kotlin 52/18），proto 字段层面未见变化（E014/E004）。类数减少与指纹变化可能来自 DEX 重排、混淆改名或代码迁移，不等同新样式；服务端 A/B 视觉变体静态不可见，注释与动态页的 Compose/Opus 家族证据来自旁支工具结果（E011/E012），不构成对 home/search 路径的覆盖证明。

本单元仅覆盖 detail 与 pgc 两页（9.24.0 对 9.23.0，同证书同 ABI）。detail 页：legacy 家族两侧均 absent（结构一致，不能推断页面功能消失）；theseus_ugc 类数 1590、Compose 方法 22、调用边 494 与基线完全相同，仅结构哈希由 adc62828… 变为 ebbb0025…，更可能来自混淆改名/DEX 重排而非新样式；theseus_united 类数 3776→3784、Compose 方法 61→62、调用边 3617→3619，是真实结构增量的候选。两条 detail 协议（java_moss 32 定义/30 边、kotlin_moss 76 定义/34 边）两侧完全一致。pgc 页：legacy 类数与方法数不变（215/0 边 251），仅哈希变化；theseus 类数不变 1579、Compose 方法 70、调用边 732→733 有 1 条增量。pgc_player_moss 与 pgc_view_moss 两侧一致。两侧 runtime_enabled 全为 unknown，module_coverage 均 requires_installer_review，因此不得宣称适配通过；本轮未使用深挖工具核实，关键假设仍为未知。

本单元只覆盖 player 与 danmaku 两页。基线 9.23.0、目标 9.24.0，包名 tv.danmaku.bili，证书一致，静态规模 player_java 853→856 类、外部调用边 3091→3102；player_kotlin 354→357 类、边 477→481；两条 Moss 协议定义数与调用边完全不变（java 18/2、kotlin 34/3）。danmaku_legacy 两侧均为 absent（fingerprint 为空集常量），danmaku_kotlin 118→119 类、compose 方法 2、边 110 不变，两条 danmaku Moss 定义数 22/46 与边 20/14 均未变；danmaku_kotlin 结构哈希由 b3b9a29… 变为 e8be755…。三处指纹变化（player_java、player_kotlin、danmaku_kotlin）均为结构哈希差异，未确认新样式，可能来自混淆改名、DEX 重排或代码迁移。所有路径 runtime_enabled=unknown、module_coverage=requires_installer_review，且 complete_coverage=false，因此不能判定适配通过。本单元未对 player/danmaku 家族做定向深挖（预取的 E011–E018 属评论、动态、首页、搜索家族，与本单元无直接证据关系），仅引用预取 E007/E008；模块侧只有评论/首页/搜索相关源码可读，player/danmaku 安装器源码虽在源文件清单中但未读取，属证据缺口。

本次分配 story 与 mine 两页，四条登记路径全部为静态可见：story_native（目标 2063 类/39 个 Compose 方法/2207 条外部调用边，证据 static_invoke_observed）、mine_native（205/6/47）、mine_account_model（132/0/44），story_kotlin 在 9.23.0 与 9.24.0 两侧均为 absent（空指纹 4f53cda1…）。与基线相比，四条路径指纹均变化，但 story_native 类数 -1、调用边 +17，mine 两族计数完全不变而仅指纹改变，符合 DEX 重排/混淆改名/编译器的可能解释，不足以判定新样式。模块侧相关源码为 HomeVerticalDetailFeatureInstaller/Routing、StoryActionIcons/StoryPurify 安装器、MineComponentFilterFeatureInstaller/MineVipFeatureInstaller 与 MineComponentSnapshot* 桥接；工作树 dirty（source_tree_sha256 37745f8f…），解析点是否命中 9.24.0 落点需安装器日志确认。所有路径 runtime_enabled unknown，module_coverage requires_installer_review，本报告不宣称适配通过。

## 各页面评估

### comment

评论区存在 5 条并存栈：legacy_v2(495 类/730 边)、native_legacy(46/128)、native_next(4/13)、native_exp3(11/18)、compose(2178 类/187 compose 方法/1119 边)，全部 static_invoke_observed、runtime 未知、模块覆盖待安装器复核。与基线相比，compose 侧类、compose 方法数上升而外部调用边下降，属真实结构变化候选；但深挖抽样(E011)显示 comment_compose 家族内混有枚举 $VALUES/$ENTRIES、Composable 注解桩与空方法体 Kt 类，类数增长可能来自合成类与包装层，不能直接推为新样式。legacy_v2 三计数完全相同仅指纹变(E001)，最可能的解释是 DEX 重排/混淆改名而非调用路径改动。native_legacy/next/exp3 均为小家族，计数逐一相同、指纹全变，与混淆改名假设一致，但无法区分是否真的发生了方法体内迁移。协议层 comment_java_moss(50 定义/50 边)与 comment_kotlin_moss(130 定义/25 边) 两侧一致，跨家族消费者与兜底未读源码，未知。模块侧源码目录含 CommentClassicStyleLocator、CommentNativeBindingCatalog、CommentCompose*Bridge 等定位器与桥，但本轮 APK access 可用而未实际读取其匹配签名，定位器能否命中 9.24.0 的类结构保持未知。

证据：E000, E001, E011

#### 路径：comment_legacy_v2

- 状态：static_invoke_observed
- 变化：类 495、compose 方法 0、外部调用边 730 与基线逐一相同，仅指纹 cf67195b→cb13e954。
- 可能影响：计数相同而指纹变化更符合 DEX 重排或混淆改名；若属实，模块对该路径的类名/方法名定位可能因改名失配，静态调用边仍存在但不能证明 Hook 命中。
- 验证：对两侧同一家族样本做方法体哈希逐类比对，标注是否仅类名/字段名变化；再用 CommentClassicStyleLocator 的匹配条件对 9.24.0 类列表离线跑命中率，真机打日志确认 Hook 是否实际安装。
- 证据：E000, E001

#### 路径：comment_native_legacy

- 状态：static_invoke_observed
- 变化：46 类/128 边与基线完全相同，指纹 1bc68129→3b8f842d。
- 可能影响：小家族指纹整体变化提示可能是编译产物重排；若存在真实改名，CommentNativeBindingCatalog 的绑定表可能不命中，native 侧补充桥失效。
- 验证：比对两侧 46 个类的类名与方法签名差异清单；核对 CommentNativeBindingCatalog 中的登记名是否仍在 9.24.0 中存在；真机验证 native 评论卡是否仍被模块处理。
- 证据：E000, E001

#### 路径：comment_native_next

- 状态：static_invoke_observed
- 变化：4 类/13 边与基线相同，指纹 280a95cb→1a62c0bd。
- 可能影响：家族极小，一处改名即可改变整体指纹；同协议三计数不变意味着静态调用面未见新增消费，但无法排除服务端开关切换。
- 验证：逐类输出 4 个类的类名+方法签名对照；确认是否有开关/实验位控制该路径加载，真机在对应实验分组下检查该路径是否被调用。
- 证据：E000, E001

#### 路径：comment_native_exp3

- 状态：static_invoke_observed
- 变化：11 类/18 边与基线相同，指纹 66a9ede3→9ab6ed4f。
- 可能影响：与 native_next 同型，边数未变说明未观察到新的跨路径调用者；实验族是否启用取决于服务端，静态不可判定。
- 验证：比对 11 个类的签名差异；检索模块中是否有针对实验族的显式分支与其兜底逻辑；真机抓取实际走到的评论卡实现类。
- 证据：E000, E001

#### 路径：comment_compose

- 状态：static_invoke_observed
- 变化：类 2140→2178、compose 方法 178→187、外部调用边 1139→1119，为评论区唯一计数显著变化路径。
- 可能影响：新增的 compose 方法与类可能对应新的组合式单元，CommentComposeViewAccess/CopyBridge/PurifyBridge 若依赖具体 Compose 节点或类名，可能部分失配；抽样中已见 route 包的空体 Kt 与注解桩类，说明增量可能含合成类。
- 验证：对新增 38 个类做分类统计（枚举/合成/空体/真实 Composable），列出新增 9 个 compose 方法的签名；比对 CommentComposeCopyBridge 的匹配点是否仍存在；真机对评论区做复制/净化操作验证桥是否生效。
- 证据：E000, E001, E011

### dynamic

动态页登记 3 条路径：legacy(2012 类/53 compose 方法/1440 边)、compose(907 类/133/450)、opus(886 类/41/267)，全部 static_invoke_observed、runtime 未知、模块覆盖待安装器复核。与基线相比 legacy 类数 -8、边 -4，compose 类 +1、边 +1，opus 类 -3 而 compose 方法与边不变：三项变动都处在个位数量级，与资源统计中 126 个资源移除、7746 个改动一并看，更可能是类迁移或裁剪而非整套样式替换。深挖抽样(E012)显示 dynamic_opus 家族包含 kntr/app/following/opusDetail 的 stateMachine 单例参数类、枚举、协程 ContinuationImpl 与 SuspendLambda，这类类对改名与重排极敏感，passing 计数不变不足以说明 Opus 卡样式未变。协议层 dynamic_java_moss(134/134)与 dynamic_kotlin_moss(382 定义/27 实际边)两侧完全一致，说明网络协议面无结构变化；但 kotlin MOSS 382 定义仅 27 条实际调用边，是否存在跨家族消费者、服务端模型变体产生的未归类调用者均未读，未知。模块侧 DynamicPurifyFeatureInstaller、DynamicTabsFeatureInstaller、KotlinDynamicMossWatch、HostAgentDynamicRpc 等源码本轮未读取实现，其对三条路径的安装器覆盖与兜底需单独复核。

证据：E000, E002, E012

#### 路径：dynamic_legacy

- 状态：static_invoke_observed
- 变化：类 2020→2012、外部调用边 1444→1440，compose 方法 53 不变；指纹 426e4a09→24b8fc17。
- 可能影响：减少 8 个类、4 条边可能是类迁移至 compose 或删除，也可能是混淆合并；若迁移真实发生，legacy 侧 Hook 可能在新版本上命中更少节点。
- 验证：输出两侧动态 legacy 类集合差集，定位消失的 8 个类与 4 条边所属类；判断是否被 dynamic_compose 同名类吸收；真机在动态 tab 检查 legacy 卡样式是否仍被模块处理。
- 证据：E000, E002

#### 路径：dynamic_compose

- 状态：static_invoke_observed
- 变化：类 906→907、外部调用边 449→450，compose 方法 133 不变；指纹 d6efa1ee→8bfa2ff4。
- 可能影响：个位数增量加一处新调用边，可能是单个 Compose 节点新增；对模块影响取决于该边是否落在 jQuery/净化匹配点上，当前无法从计数判断。
- 验证：定位新增类与新增调用边的源/目标；比对 DynamicPurifyPolicy 判定的卡片类型字段是否仍存在；真机在 Compose 版动态列表触发净化验证。
- 证据：E000, E002

#### 路径：dynamic_opus

- 状态：static_invoke_observed
- 变化：类 889→886，compose 方法 41、外部调用边 267 均不变；指纹 05b8e7bd→ca19d304。
- 可能影响：抽样显示家族内有大量 Kotlin 合成类（单例参数 action、SuspendLambda、ContinuationImpl），类数减少 3 可能只是合成类合并；但 Opus 详情状态机若被重命名，模块对 Opus 卡的定位器可能失配。
- 验证：比对 3 个消失类的身份（合成 vs 业务）；核对 Opus 相关 locator 登记的类名/字段是否仍在；真机打开 Opus 详情页与动态卡验证模块功能。
- 证据：E000, E002, E012

### home

home 页登记两条路径：旧框架 home_legacy 与新框架 home_new_frame，二者在 8.92.1 起并存，MainActivityV2 按 frameSwitch（屏幕尺寸档位 large/medium、服务端 dd.use_new_home_frame、SP sp_key_new_home_frame_test）二选一，因此必须分别评估。home_legacy 目标类数 437、compose 方法 65、外部调用边 298，基线为 417/65/293，compose 方法数持平而类与边增加，指纹由 881df9b0…变为 17ae0ecc…，样本中包含 StartupFragmentV2 内部类与 mineV2 下 RedDotColorInfo 序列化结构（E017/E003）。home_new_frame 目标 66 类、compose 方法 12、边 61，基线 66/11/60，增量都在 1 量级，样本集中在 khome/vm/HomeFrameViewModel 的协程与 Flow 包装类（E013/E003）。模块侧 HomeFrameTabLocator 以未混淆锚点 tv.danmaku.bili.khome.vm.HomeFrameViewModel 为入口，通过字段泛型两跳收集候选类，再按 SerialDescriptor.serialName 匹配 tv.danmaku.bili.khomeapi.frame.HomeTabData/HomeTabItemData，并重建 dex 字段顺序；任一步失败返回 Failed 令过滤整体不装，这意味着结构漂移会静默退化为不生效而非崩溃（E016）。该定位器不变的假设本轮未能通过反编译核对���游宿主的实际 serializer/字段形态，属未知。适配影响尚不能断定：类数变化可能只是 DEX 重排或新增包装层，替代解释是服务端开关或宽屏档位导致用户进入不同框架，而非代码重构。

证据：E003, E013, E016, E017

#### 路径：home_legacy

- 状态：static_invoke_observed
- 变化：类数 417→437、外部调用边 293→298、compose 方法 65→65；指纹 881df9b0…→17ae0ecc…（E003/E017）。样本新增点集中在 StartupFragmentV2 内部类与 mineV2/RedDotColorInfo 序列化伴生类。
- 可能影响：模块中依赖旧框架 TabHost/HomeFragmentV2 落点与列表卡片策略的安装器（HomeTabFilter、HomeBanner、HomeComponentFilter、HomeRecommendPurify 等）需要逐一确认落点签名是否仍命中；新增的 mineV2 序列化类若与首页 Tab 数据无关则不影响。
- 验证：对 9.24.0 与 9.23.0 各自的 home_legacy 类清单做差集/交集，按类名分别列出新增与消失的 20 个类；再对每个安装器声明的 class/method 签名做 dex 精确匹配，记录命中/未命中与失败原因；真机以旧框架入口（frameSwitch 全假）抓安装结果日志中的 partial 计数。
- 证据：E003, E017

#### 路径：home_new_frame

- 状态：static_invoke_observed
- 变化：类数 66→66、compose 方法 11→12、外部调用边 60→61；指纹 ba6cf8e2…→39d36391…（E003/E013）。新增细节来自 HomeFrameViewModel 的 map/inlined 协程包装类，字段与方法体哈希需逐类比对才能确认是否有实质方法体变化。
- 可能影响：HomeFrameTabLocator 依赖 ViewModel 字段泛型、HomeTabData 序列化名与 default_selected 元素；若宿主仅在 Flow/map 包装层增删，定位器仍可解析；若 ViewModel 字段泛型或序列化元素顺序变化，locator 返回 Failed 会导致顶栏/底栏过滤整体不装（E016）。
- 验证：在 9.24.0 上导出 HomeFrameViewModel 的实例字段与泛型，核对候选链路是否仍能收集到 HomeTabData；比对两个宿主目标类的 SerialDescriptor 元素名与顺序（尤其 default_selected 是否仍为 int）；真机以宽屏或 sp_key_new_home_frame_test 开启新框架，检查 HomeFrameTabLocator 的 Resolution 分支落在 Found 还是 Failed。
- 证据：E013, E016

### search

search 页登记 search_native 与 search_compose 两条路径，并登记 search_java_moss / search_kotlin_moss 两个协议族。search_native 目标 1137 类、外部边 4109，基线 1149 类、4084 边，即类数减少 12 而边增加 25，指纹 b045496e…→f1d6f0d9…；search_compose 目标 1553 类、compose 方法 355、边 1118，基线 1538/354/1106，三项均为小幅增加（E004/E018）。search_kotlin_moss 定义 52、实际调用边 18，两版相同；调用者样本集中在 search_compose 家族的 repository 层（kntr/app/search/repository/c、aggregate/repository/a、comic/repository/a），覆盖 searchAll、searchByType、searchOGV、searchComic、searchReserve 系列（E014）。模块侧 SearchHomeRecommendFeatureInstaller 只处理搜索落地页分区：以 SearchHomeRecommendLocator 解析 delivery/cache/refresh/state 落点，任一缺失只让该落点不计入分母，最终以 success/partial/ambiguous/missing 上报；refresh 钩子在参数为 List 时把结果置 null 并清理发现态缓存，filterCallbacks 有写后读回校验（E015）。这意味着搜索落地页样式与搜索结果页分离，MOSS 协议层的变化没有被该安装器覆盖，需独立核对。未知项：java/kotlin MOSS 是否仍为唯一搜索请求通道、是否存在旧 HTTP 兜底、以及未登记协议（本轮未登记清单中出现多个 SearchMoss 变体）是否有跨家族消费者。

证据：E004, E014, E015, E018

#### 路径：search_native

- 状态：static_invoke_observed
- 变化：类数 1149→1137（减少 12）、外部调用边 4084→4109（增加 25）、compose 方法 1→1；指纹 b045496e…→f1d6f0d9…（E004）。减少与边增加方向相反，需区分类迁移和调用点新增。
- 可能影响：SearchDefaultWordsCleaner、SearchPurifyFeatureInstaller 等在原生搜索结果树上定位的安装器，若所依赖的 12 个类被迁移到 search_compose 家族，则原生路径钩子可能空转；反之新增的 25 条调用边可能引入新的结果构造点未被覆盖。
- 验证：对 9.23.0 与 9.24.0 的 search_native 类清单取差集，逐一判断消失的 12 个类是否出现在 search_compose 目标清单中（迁移）；对新增外部调用边列出调用者与被调者，核对是否有模块未覆盖的结果装载点；真机分别以默认入口与强制 Compose 入口打开搜索页，比对钩子 OBSERVED/APPLIED 上报。
- 证据：E004

#### 路径：search_compose

- 状态：static_invoke_observed
- 变化：类数 1538→1553、compose 方法 354→355、外部调用边 1106→1118，三项均小幅增加；指纹 64867f20…→51af0ec2…（E004/E018）。样本中大量 __hashKt 与 annotationImpl 合成类，增量可能来自编译器命名或包装层。
- 可能影响：SearchHomeRecommendFeatureInstaller 的哪些落点由该家族提供需确认：locator 解析 delivery/cache/refresh/state，若 refresh 或 cache 结构变化，会落 partial 而非整体失败；MOSS 调用者大量位于该家族 repository 层，协议侧改动会影响搜索请求参数与结果，但不直接决定分区过滤是否生效。
- 验证：在 9.24.0 上重读 SearchHomeRecommendLocator 期望的 delivery 方法签名、cache 字段与构造器参数个数，与目标 dex 逐一比对；检查 refresh 钩子依赖的“arg0 为 List”前提是否仍成立；用 search_compose 家族新增类的清单过滤掉合成 annotation 类后观察真实业务类增量；真机看 search_home_recommend_status 是否为 success 或 partial:n/m。
- 证据：E004, E015, E018

### detail

已知状态：legacy 家族在 9.23.0 与 9.24.0 两侧均为 absent（零类零边），只能说明静态矩阵未登记到该家族调用，不能推断旧详情页功能消失，也不构成适配结论。theseus_ugc 两侧类数 1590、Compose 方法 22、外部调用边 494 完全一致，唯一差异是结构哈希 adc62828…→ebbb0025…，更符合混淆改名、DEX 重排或编译器变化的特征（资源层 126 删除/7746 变更也有重排可能），因此按样式候选而非确认的新样式处理。theseus_united 由 3776 类/61 Compose 方法/3617 边变为 3784/62/3619，属小幅真实增量，可能对应新增 Compose 入口或 UGC-United 互链调用，但仅凭计数无法定位新增类与调用者。协议层 detail_java_moss（32 定义/30 边）与 detail_kotlin_moss（76 定义/34 边）两侧计数一致，说明共同协议面未见结构变化，但定义数与边数不可相除推导覆盖率，且未验证这些调用边是否来自详情页而非其他页面（存在跨家族消费者）。模块侧注册点：DetailModulePurify/DetailUnitedModulePurify/DetailUnitedPresentationPurify/DetailViewPurify/DetailAppPromotion/HomeVerticalDetail 等安装器的定位逻辑是否在本版仍命中，本轮只看到候选文件清单，未读取具体定位锚点，记为未知。runtime_enabled 两侧均为 unknown，需安装器与真机验证。

证据：E005, E000

#### 路径：detail_legacy

- 状态：absent
- 变化：两侧均 absent，零类零边，无结构可对比；不能据此判定旧原生详情栈在宿主中已移除。
- 可能影响：若宿主仍存在旧详情栈但矩阵未登记，则旧路径上的净化/推广位 Hook 可能无落点或被空实现兜底；对模块的影响目前未知，不能宣称无影响。
- 验证：在真机分别以关闭与开启新详情框架的方式进入普通视频详情页，用宿主侧 ClassLoader 检索旧详情 Activity/Fragment 与相关 View 类是否存在，并比对模块安装日志中 legacy 安装器的 Skipped 原因。
- 证据：E005, E000

#### 路径：detail_theseus_ugc

- 状态：static_invoke_observed
- 变化：类数 1590、Compose 方法 22、调用边 494 与基线一致，仅结构哈希 adc62828…→ebbb0025… 变化，未观察到规模性新增。
- 可能影响：单哈希变化更可能是混淆改名/DEX 重排/编译器变化；若真为改名，按名字或签名精确匹配的 DetailModulePurify/DetailViewPurify 定位点可能失配，需安装器验证；影响未确认。
- 验证：按同一序列化名/字符串锚点在新 APK 上重跑定位器，比对命中类与基线类集合差异；并用 module_source 读取 DetailModulePurifyPolicy 的匹配条件，确认是否依赖混淆名或结构哈希。
- 证据：E005, E000

#### 路径：detail_theseus_united

- 状态：static_invoke_observed
- 变化：类数 3776→3784（+8），Compose 方法 61→62（+1），外部调用边 3617→3619（+2），结构哈希 70fa0b43…→183d472f…。
- 可能影响：最可能新增 1 个 Compose 呈现入口与少量调用点，可能对应 United 模块中的新卡片/净化目标；DetailUnitedModulePurify 与 DetailUnitedPresentationPurify 的策略是否覆盖新增项未知，存在漏拦候选。
- 验证：在目标侧按类名/方法体哈希差集列出新增类，检查其是否为 Compose 可组合函数与所属模块 ID；再用 module_source 核对 DetailUnitedModulePurifyPolicy/DetailUnitedPresentationPurifyPolicy 的模块白名单是否包含该 ID。
- 证据：E005, E000

### pgc

已知状态：pgc_legacy 在两侧同为 215 类、0 个 Compose 方法、251 条外部调用边，仅结构哈希 a8a816ce…→536babf6… 变化，符合混淆改名或 DEX 重排的解释，不能据此认定旧番剧页出现新样式；pgc_theseus 类数 1579 与 Compose 方法 70 均不变，外部调用边 732→733（+1），哈希 ca7f634b…→4be6fc88…，这条 +1 是最值得定位的具体增量，但未读到该边的定义类与方法名，无法判断是新增入口、包装层还是重排产物。协议层 pgc_player_moss（12 定义/3 边）与 pgc_view_moss（14 定义/7 边）两侧一致，说明番剧播放与视图协议面静态未见结构变化；但边数仅为实际 invoke 边，不覆盖接口分发，缺失不等于无消费者。模块侧 PgcAutoActivityPopupInstaller/PgcAutoActivityPopupPolicy/PgcAutoActivityPopupLocator 的定位锚点（自动弹出活动弹窗的 Activity/路由判定）在 9.24.0 是否仍命中完全未知，且该类弹窗可能受服务端开关控制，静态不可见。另一未登记风险：pgc 请求的 KViewMoss/ViewMoss 出现在 unregistered_protocols 列表，若模块依赖未登记协议上的字段解析，可能存在跨家族消费者未被统计。runtime_enabled 两侧均为 unknown，平板/宽屏与 TV 布局分支未验证。

证据：E006, E000

#### 路径：pgc_legacy

- 状态：static_invoke_observed
- 变化：类数 215、Compose 方法 0、外部调用边 251 与基线完全一致，仅结构哈希 a8a816ce…→536babf6… 变化。
- 可能影响：计数一致而哈希变化的典型解释是混淆/重排，旧番剧页样式候选未新增；若模块定位器依赖方法体哈希或类名，仍可能失配，实际影响未知。
- 验证：用 module_source 读 PgcAutoActivityPopupLocator 与 PgcAutoActivityPopupPolicy 的定位键，确认是否使用结构哈希或混淆名；在真机上从番剧详情页与播放页分别观察弹窗是否仍被拦截并记录安装日志的命中/未命中分支。
- 证据：E006, E000

#### 路径：pgc_theseus

- 状态：static_invoke_observed
- 变化：类数 1579、Compose 方法 70 不变，外部调用边 732→733（+1），结构哈希 ca7f634b…→4be6fc88…。
- 可能影响：可能新增一处调用点（新组件或包装层），若是新 Compose 呈现入口则 theseus 番剧页的净化/弹窗拦截可能漏掉；也可能只是重排导致的边统计差异，尚未确认。
- 验证：对 9.24.0 与 9.23.0 的 pgc_theseus 调用边做差集，定位新增边的调用方类与方法签名；再核对该方法是否被 PgcAutoActivityPopupFeatureInstaller 的注册表覆盖。
- 证据：E006, E000

### player

已知状态：player_java 与 player_kotlin 两路径在 9.24.0 均为 static_invoke_observed（E007），runtime_enabled 与 module coverage 均为 unknown/requires_installer_review，页面级 complete_coverage=false、status=installer_and_runtime_validation_required（E000）。与基线相比：player_java 类 853→856、外部调用边 3091→3102、结构指纹 db25f1f…→ddb163f…；player_kotlin 类 354→357、边 477→481、指纹 95cf902…→89bf4c4…。两条注册 Moss 协议的签名定义数（18/34）与实际调用边（2/3）完全未变，说明协议层没有新增/删除可见调用入口，规模增长集中在类与调用边层面。可能影响：模块 PlayerBuffer/PlayerCapability/PlayerSpeed/SponsorPlayer/PlayerCodecForce/PlayerPopupPromotion 等安装器依赖定位器在混淆宿主中按结构锚点解析落点，类与调用边增长可能意味着新增/迁移了调用者或包装层，定位器匹配面是否仍唯一未验证；Java 与 Kotlin 两族同时在册，说明播放器仍存在并存实现栈，但两族的实际分流条件（哪个播放器实例在真机启用）静态不可见。替代解释：类数+3 与边 +11/+4 也可能只是编译产物差异或轻量重构，指纹变化本身不构成新样式。下一步：逐个安装器做真机注册日志核对。

证据：E000, E007

#### 路径：player_java

- 状态：static_invoke_observed
- 变化：9.24.0 相对 9.23.0：类 853→856，外部调用边 3091→3102，结构指纹由 db25f1f83c86a17b501bf77dfa60285b7bf2e6477272bac34b5f47cde9a0d495 变为 ddb163f0a2f33abad65e4644a92ebe3e5c0f046501b4ec1a7d9b7b9ca9278f61（E007）；对应 player_java_moss 定义 18、实际调用边 2 两侧未变（E007）。
- 可能影响：该路径仍被记录为静态可观察，但新增类与调用边是否落在模块 PlayerBuffer/PlayerSpeed/PlayerCapability/SponsorPlayer/PopupPromotion 等定位器锚点范围内未知；指纹差异也可能是混淆改名或 DEX 重排，不代表新样式，模块覆盖需安装器复核（E007、E000）。
- 验证：在 9.24.0 真机（arm64-v8a，tv.danmaku.bili 主进程）开启 Xposed 日志，逐个 Player*FeatureInstaller 检查 locate 结果非空与 registers 计数；再用 JADX 对新增类与 PlayerBufferLocator/PlayerSpeedLocator/SponsorPlayerLocator 的候选集合做集合差，确认是否为同一批混淆类改名。
- 证据：E000, E007

#### 路径：player_kotlin

- 状态：static_invoke_observed
- 变化：9.24.0 相对 9.23.0：类 354→357，外部调用边 477→481，结构指纹由 95cf902ee1d7f9d72255133091f9186f67f9d160fa9211d97f9306bf7e26bbf2 变为 89bf4c41a2b66777ac228ed5ae8ec7ebb583d28ff2907040f37323f348873be1（E007）；player_kotlin_moss 定义 34、实际调用边 3 两侧一致（E007）。
- 可能影响：Kotlin 播放器实现栈的静态入口仍在，但新增的 3 个类和 4 条调用边是否改变 PlayerSpeedSessionLocator/SponsorPlayerSessions/KotlinMoss 通道的解析路径未知；compose_methods 计数为 0，说明该族未表现出 Compose 入口，不支持“Kotlin 播放器整体迁到 Compose”的推断（E007）。
- 验证：对 9.24.0 的 player_kotlin 家族做类名/方法描述符与基线的集合差，具体列出新增 3 个类，并检查它们是否被 PlayerSpeedSessionLocator/SponsorPlayerSessions 引用的类字段类型；同时在真机抓取 speed 与 sponsor 会话建立日志。
- 证据：E000, E007

### danmaku

已知状态：danmaku_legacy 在 9.24.0 与基线均登记为 absent（类 0、边 0，fingerprint 为空集 SHA-256 4f53cda1…），即静态矩阵未观察到该家族调用，absent 不等于弹幕功能消失（E008）。danmaku_kotlin 为 static_invoke_observed：119 类、compose_methods=2、外部调用边 110，基线为 118 类、2、110（E008）；结构指纹由 b3b9a297c8628bb85478e92ad9638df92b97552581739e7995271c452ce21bf6 变为 e8be75585a710ff1a00bb363e435834ab682a315132e0ae0b42ca0652b9bbf28。danmaku_java_moss（定义 22、边 20）与 danmaku_kotlin_moss（定义 46、边 14）两侧完全一致。可能影响：模块 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy 依赖弹幕协议与渲染侧落点，Moss 层未见签名变化提示过滤所用的请求/模型字段原则上仍在，但 Kotlin 家族少了一条调用边内的结构漂移可能来自类改名或方法体内联；由于 legacy 家族 absent，Java 侧过滤入口目前无静态证据，若模块仅 Hook Java 侧路径将无法命中，这一点需要安装器定位器覆盖信息确认。替代解释：指纹变化可能仅是 DEX 重排/混淆改名，不构成新样式。

证据：E000, E008

#### 路径：danmaku_legacy

- 状态：absent
- 变化：9.24.0 与 9.23.0 两侧均为 absent：classes=0、compose_methods=0、external_invoke_edges=0，fingerprint 均为空集常量 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945，无变化可归因（E008）。
- 可能影响：没有静态调用证据表明旧原生弹幕实现被使用，但不能推断该实现已被移除或页面功能消失；模块若有面向该家族的 Hook 点，其实际命中与否在本轮无静态依据（E008、E000）。
- 验证：确认采样器对该家族的类匹配规则（包名/父类锚点）是否可能整族漏采；随后在 9.24.0 真机播放页开启弹幕，检查 DanmakuPurifyFeatureInstaller 的注册日志与 Hook 回调是否触发；若模块源码存在仅指向 legacy 的定位器，用 module_source 核对并列为补证任务。
- 证据：E000, E008

#### 路径：danmaku_kotlin

- 状态：static_invoke_observed
- 变化：9.24.0 相对 9.23.0：类 118→119，compose_methods 2→2，外部调用边 110→110，结构指纹 b3b9a297c8628bb85478e92ad9638df92b97552581739e7995271c452ce21bf6→e8be75585a710ff1a00bb363e435834ab682a315132e0ae0b42ca0652b9bbf28；danmaku_kotlin_moss 定义 46、调用边 14 两侧一致（E008）。
- 可能影响：调用边总数未变而类数与指纹变化，倾向内部重构/改名而非新增弹幕样式候选；但模块 DanmakuPurifyPolicy 依赖的具体类与方法是否仍在定位器候选集合内未知，需安装器复核（E008、E000）。
- 验证：对 9.24.0 该家族与基线做类名集合差，定位唯一新增类并检查其是否被 DanmakuPurifyFeatureInstaller 定位器引用；真机上开启/关闭净化开关，对比过滤回调触发次数与弹幕渲染路径。
- 证据：E000, E008

### story

影视频道（story）在 9.24.0 仅登记 story_native 一个家族，story_kotlin 在目标与基线均为 absent，即没有独立的 Kotlin/Compose 页面栈被静态识别——但这只说明该登记家族名下的类集合为空，不能推断“Kotlin 实现消失”，也可能该实现被并入 story_native 或从未按此命名登记（E009）。story_native 目标侧 2063 类、39 个 Compose 方法、2207 条外部调用边，基线 2064 类、同 39 个 Compose 方法、2190 条边；类数减一而调用边增 17，指纹由 5887918e… 变为 f5ec74d8…，属结构或调用路径变化（changes 中 requires_review=true）。该变化幅度相对 2000+ 类极小，最可能来自 DEX 重排、R8 改名或单个类合并/移除，而不是整页换栈。模块侧与 story 相关的安装器为 HomeVerticalDetailFeatureInstaller 与 HomeVerticalDetailRouting、StoryActionIconsFeatureInstaller 与 StoryActionIconsPolicy、StoryPurifyFeatureInstaller 以及 PlayerStoryFreeDataPromotionAccess，均依赖精确的宿主类/方法落点或策略匹配；一旦类名与成员被重命名或迁移，注册会以 Skipped 或失败日志收场，而静态矩阵无法区分这些情形。运行时是否启用、模块注册是否命中 9.24.0 的落点均为 unknown，需要真机 installer 日志和功能复测。

证据：E009

#### 路径：story_native

- 状态：static_invoke_observed
- 变化：目标 2063 类、39 个 Compose 方法、2207 条外部调用边；基线 2064 类、39 个 Compose 方法、2190 条边；指纹由 5887918e9d8d3742… 变为 f5ec74d8c54ac887…，changes 标记为 structure_or_call_path_changed 且 requires_review=true（E009）。类数 -1、调用边 +17 的幅度很小，与混淆改名、DEX 重排、编译器版本变化或单类合并相兼容，尚不能区分是真实实现变化还是打包噪声。
- 可能影响：受影响的模块功能是 HomeVerticalDetail 卸载/净化路由、story 操作图标（StoryActionIconsFeatureInstaller/Policy）与 StoryPurifyFeatureInstaller：这些安装器按宿主具体类名和方法签名注册 Hook，任何改名或方法体迁移都会让 exact 落点失配而静默跳过；PlayerStoryFreeDataPromotionAccess 若依赖同一家族的类也会有同样风险。矩阵中 module_coverage 为 requires_installer_review、runtime_enabled 为 unknown，因此目前只能说“可能受影响”，不能判定当前 9.24.0 上 Hook 失效。
- 验证：1) 真机以 9.24.0 安装模块，抓 installer 日志核对 HomeVerticalDetailFeatureInstaller、StoryActionIconsFeatureInstaller、StoryPurifyFeatureInstaller 是否记录 Skipped 或注册失败（如 missing-* 键）；2) 在 9.23.0 与 9.24.0 两侧按类名/签名 diff 该家族，确认少的那 1 个类和新增的 17 条调用边落在哪个具体类上；3) 分别在竖屏与宽屏/平板入口打开 story 页面，验证路由与操作图标改动是否仍生效；4) 复核是否存在未被 story_native 收录、走其他家族（如 comment_compose、dynamic_opus）的 story 调用者。
- 证据：E009

#### 路径：story_kotlin

- 状态：absent
- 变化：目标与基线两侧均为 0 类、0 个 Compose 方法、0 条外部调用边，指纹恒为空摘要 4f53cda18c2baa0c…，静态矩阵中无行为可比较（E009）。
- 可能影响：该路径在静态证据下不存在独立实现，模块若存在针对该名字的定位器将无可注册目标；但 absent 不等于页面功能消失，story 的 Kotlin/Compose 部分可能被登记在 story_native 或其他家族名下，也可能仅在服务端下发后才渲染。当前无法据此判断模块是否有任何 Story Kotlin Hook 生效。
- 验证：1) 在模块源码中检索是否存在指向 story_kotlin 家族或对应类名的 Locator/Installer，确认是否本就无对应实现；2) 用深挖工具按类名重读目标 DEX 中 story 相关 Compose 方法（39 个）的归属家族，确认它们全部落在 story_native；3) 真机打开 story 页并记录模块日志，确认该路径确实无注册行为且不影响页面加载。
- 证据：E009

### mine

“我的”页登记两条路径：mine_native（205 类/6 个 Compose 方法/47 条外部调用边）与 mine_account_model（132 类/0 个 Compose 方法/44 条边），两侧均为 static_invoke_observed。关键事实是：9.24.0 与 9.23.0 的类数、Compose 方法数、调用边数完全相同，只有指纹改变（mine_native a09fc113…→69a76f28…，mine_account_model b67a28e8…→5b58a6cf…）。这种“计数不变、哈希变”的形态最符合 DEX 重排、混淆改名或编译器变化，属于变化候选而非已确认新样式。两族均未登记协议，但 schema 的 unregistered_protocols 含 MineMoss/KMineMoss、AccountInterfaceV1Moss/KAccountInterfaceV1Moss、FissionMoss 等未被模块登记的协议，说明账号/我的页的 gRPC 面存在覆盖缺口，只是这些协议未登记到本页路径、不能算作已确认消费者。模块侧 MineComponentFilterFeatureInstaller、MineVipFeatureInstaller、MineComponentSnapshot*（含 HostBridge、QueryClient、QueryContract、Store）与 HostMineReadingCard 依赖宿主菜单组件结构与快照字段，若宿主侧发生字段改名或顺序调整，快照解析可能退化。所有路径 runtime_enabled unknown、module_coverage requires_installer_review，需真机日志与账号态切换验证。

证据：E010

#### 路径：mine_native

- 状态：static_invoke_observed
- 变化：目标与基线均为 205 类、6 个 Compose 方法、47 条外部调用边，计数完全一致；仅指纹由 a09fc11337e93d22d01fe5b913d08b41a1a273b8150de33ca88e3acc02044c01 变为 69a76f287da6562f97639032520c27071edafb95cccdb9bee2661c0d1b9562a3，changes 标记为 structure_or_call_path_changed/requires_review（E010）。计数不变排除整族增删，但单类内方法体、字段顺序或名字变化仍会改哈希。
- 可能影响：受影响功能是 MineComponentFilterFeatureInstaller 的菜单组件过滤、MineVipFeatureInstaller 的会员相关处理，以及 MineComponentSnapshot 体系（Installer/Store/HostBridge/QueryClient/QueryContract）与 HostMineReadingCard 依赖的组件快照读取；若宿主菜单组件类被改名或字段顺序调整，基于精确成员或顺序的快照解析会失败并被兜底为无数据，表现为过滤/自定义卡片静默失效。矩阵未证明这些落点在 9.24.0 命中，故当前只列为可能影响。
- 验证：1) 真机安装模块，抓 mine 相关 installer 日志与快照查询返回，确认 MineComponentFilterFeatureInstaller/MineVipFeatureInstaller 未出现 missing 或注册异常；2) 对比 9.23.0 与 9.24.0 该家族内具体类的 method_bodies_sha256 与字段列表，定位指纹变化的实际来源类；3) 分别用普通用户、大会员及未登录三态进入“我的”页，核对组件过滤与阅读卡片是否保持预期；4) 在平板/宽屏下重复一次，确认布局分档未引入另一套组件实现。
- 证据：E010

#### 路径：mine_account_model

- 状态：static_invoke_observed
- 变化：目标与基线均为 132 类、0 个 Compose 方法、44 条外部调用边，计数一致，仅指纹由 b67a28e84fc7e2ecd61c2d9ef5d5c16f9976ac8049fcb3798fea0c5a351196c5 变为 5b58a6cf2321d3d064a0575ce257616b65deb0781137738c82de6d44eaafb644（E010）。数据模型类通常无 Compose 方法，与计数一致；模型字段改名/顺序变化足以解释哈希变化，属候选而非确认的新样式。
- 可能影响：该族对应账号与用户资料数据模型，是“我的”页头与账号态渲染的输入；模块侧 MineComponentSnapshot 与 HostMineReadingCard 若通过序列化名、字段名或字段顺序读取模型，改名会导致字段缺失并走默认值。此外 unregistered_protocols 中的 MineMoss/KMineMoss、AccountInterfaceV1Moss/KAccountInterfaceV1Moss、FissionMoss 未被任何登记路径映射，说明模型侧的 gRPC 入口存在未归类调用者，模块对该协议的消费情况属未知。
- 验证：1) 用同一工具对 9.23.0 与 9.24.0 的该家族类列表与字段做 diff，确认是否存在字段增删（而不仅是改名/重排），并确认序列化描述器名称是否变化；2) 在模块源码中 grep MineMoss、AccountInterfaceV1Moss 等协议名与对应 model 类名，确认是否存在跨路径消费者；3) 真机登录/登出并进入“我的”页，检查头像、昵称、等级与会员标识是否正常渲染；4) 记录安装器对 account model 相关的注册结果与任何兜底分支触发日志。
- 证据：E010

### F001：comment_compose 是评论侧唯一计数位移的路径，但增量与合成类/字段层的混入需分离
事实：comment_compose 类 2140→2178、compose 方法 178→187、外部调用边 1139→1119(E001/E019)，为五条评论路径中唯一计数明显变化者；其余四条仅指纹变化。目标侧抽样(E011)含 Kotlin 枚举 Lkntr/common/comment/card/action/CardReportAction$CommentCardAllClick$Pos(带 $VALUES/$ENTRIES)、注解桩 __1278d91eb8afa765a06543531677a61fKt$annotationImpl$androidx_compose_runtime_Composable$0(方法体 sha f2f157b3，多桩复用)与 route 包空体 Kt。基线侧对照抽样(E021)含同一枚举类，方法集合两侧完全一致(7 个方法，含 $values/<clinit>/getEntries/getValue/valueOf/values)，但字段数 57→58、方法体哈希 71ca4ad3→dee68c4d；基线侧另有 publisher/core/a$d、CommentSectionPager$…SuspendLambda、QuizH5Type、CmpCommentPublisherHost$a。推断：目标侧类数 +38 至少可部分由枚举项/字段新增与编译器合成/注解桩解释，而非 38 个全新 Composable 单元；compose 方法 +9 与外部边 -20 属不同单位，不能相互抵消，说明调用面确有移动。抽样两侧各仅 5 个类、占 2178/2140 的极小比例，不能代表整套实现。待验证：新增 38 类的标签分类与 9 个新增 compose 方法签名，以及模块 Copy/Purify/ViewAccess 桥的匹配点是否仍命中。
反例与替代解释：若新增类多为合成/注解桩，且同名业务类仅字段或枚举项增减、方法集合与桥匹配点签名不变，则本次变化属编译器/数据模型层扰动，当前候选应下调；若差集中出现业务 Composable 类新增或桥依赖的方法签名改变，则提升为结构变化确认。另需注意服务端 A/B 可在无结构变化情况下切换样式，静态不可见。
建议：1) 对两侧 comment_compose 类集合取差集，把新增 38 类按枚举/合成/空体/真实 Composable 分类，并对同名类（如 CardReportAction$CommentCardAllClick$Pos）输出字段与枚举项 diff，判定 +38 中有多少是字段/常量层变化；2) 列出净增 9 个 compose 方法签名与所属类，确认是否落在 CommentComposeCopyBridge、CommentComposePurifyBridge、CommentComposeViewAccess 的匹配范围内；3) 真机分别对评论区复制与净化路径打安装/命中日志。
证据：E000, E001, E011, E021, E019

### F002：四条评论路径计数全同仅指纹变化，更可能是重排/改名，但定位器命中尚未验证
事实：comment_legacy_v2(495 类/0 compose 方法/730 边)、comment_native_legacy(46/0/128)、comment_native_next(4/0/13)、comment_native_exp3(11/0/18) 的三项计数与基线逐一相同，仅四个指纹全变(E001/E019)。按审计规则，结构哈希变化不等于新样式；在计数完全不变的前提下，DEX 重排、混淆改名、编译器变化是更强解释。推断（未验证）：风险集中在模块按名定位环节——CommentClassicStyleLocator、CommentNativeBindingCatalog、CommentNativeSupplementBridge 的匹配条件本轮未读取，也未对 9.24.0 类列表做离线匹配，因此“可能不再命中”目前只是假设。反向同样要保留：families 极小(4 类/11 类)时，实现整体替换后类别计数偶然相同也可能发生，计数相同不足以证明方法面未变。两侧 runtime_enabled 均 unknown，服务端实验开关是否启用某路径亦不可见。
反例与替代解释：若逐类 diff 只有类名/顺序变化而签名与方法体哈希一致，可确认属重排/改名，影响限于定位器命名层；若出现签名级改动或类缺失，则该路径属真实结构变化。若定位器实际以方法体特征、字符串或序列化名等不依赖混淆名的锚点匹配，则改名不必然导致失配。服务端开关关闭时命名层问题在真机不显形，不能据此反证无问题。
建议：1) 四条路径逐类生成类名+方法签名 diff，明确是否存在改名、类缺失或签名级改动；2) 读取 CommentClassicStyleLocator 与 CommentNativeBindingCatalog 的匹配条件，与本版类名离线跑命中率并记录未命中项与兜底分支；3) 真机在对应实验分组下采集安装点日志，确认路径是否被加载与 Hook 是否真正安装。
证据：E000, E001, E019

### F003：dynamic_opus 类数 -3 而方法/调用边计数不变，需用差集区分合成类变动与业务类迁移
事实：dynamic_opus 类 889→886，compose 方法 41 与外部调用边 267 与基线相同，指纹 05b8e7bd→ca19d304(E002/E020)。抽样：目标侧(E012)含单例参数类 OpusDetailAction$q3/$x2(仅静态字段 a 指向自身)、枚举 OpusDetailCardGoodsLinkSource、CoroutineImpl/SuspendLambda 类；基线侧(E022)含同型单例参数类 OpusDetailAction$r、同一枚举 OpusDetailCardGoodsLinkSource(4 字段/6 方法，与目标侧结构一致，但方法体哈希 ffb233ea→5f2909bb)、MangaRtlGuideResolverKt$…$1、CompositeExternalInterceptor$firstSnapshotFile$1 与 handleAdClick$1。推断：两侧抽样类名不同既可能是同一批单例/协程类随混淆改名，也可能是集合真实增删，静态抽样无法区分 -3 的来源；枚举类方法体哈希变化说明“方法与调用边计数不变”不蕴含实现未变，草稿原“最可能是合成类合并”缺乏依据。待验证：对两侧 opus 类集合取差集，标注消失/新增类的语义属性，并检查是否被 dynamic_compose 或 dynamic_legacy 吸收。
反例与替代解释：若差集显示消失类均为合成/协程类且模块未引用其名、同名业务类方法体一致，则本项可降为背景噪声。若消失的是业务状态机类且模块有引用，或调用边计数虽同但端点目标类改变，则 Opus 路径确需改造。服务端样式开关导致的视觉差异在静态层不可见，不能因计数未变宣称无变化。
建议：1) 输出两侧 dynamic_opus 类集合差集，明确消失的 3 类身份（合成/单例/协程 vs 业务类）；2) 对 OpusDetailAction$* 与 OpusDetailCardGoodsLinkSource 做方法体哈希与签名的逐类对照，判断是改名还是改写；3) 在模块源码（含 unmapped 候选 KotlinMossChannel/KotlinMossReplyBridge/DynamicPurifyFeatureInstaller）检索是否引用这些类名或特征字符串；4) 真机分别打开 Opus 详情页与动态卡验证。
证据：E000, E002, E012, E022, E020

### F004：新首页框架 Tab 定位器依赖序列化名与 dex 字段顺序，解析失败会整体不装（实际命中与真机行为未验证）
事实：E016 读到 HomeFrameTabLocator 以未混淆锚点 tv.danmaku.bili.khome.vm.HomeFrameViewModel 起跳，经字段泛型两跳收集候选类，用 SerialDescriptor.serialName 精确匹配 tv.danmaku.bili.khomeapi.frame.HomeTabData/HomeTabItemData，再按 dex 字段排序规则重建声明顺序并要求与反序列化构造器参数窗口类型逐项一致、default_selected 为 int，否则返回 Failed；结果按 ClassLoader 缓存，被顶栏与底栏两个安装器共用。目标 home_new_frame 为 66 类、compose 方法 11→12、外部边 60→61（E003/E013），E013 样本均为 HomeFrameViewModel$dispatchAction$1、$special$$inlined$map$1$1 等协程包装类。推断：若宿主只增删 Flow/map 包装层，定位器仍可解析；若 ViewModel 字段泛型、序列化元素名/顺序或 default_selected 类型改变，locator 返回 Failed 会使顶栏/底栏过滤整体不装，用户观感是功能缺失而非报错。未知：本轮未展开 E016 全文、未读取目标宿主 HomeTabData/HomeTabItemData 的 SerialDescriptor 元素名与顺序，也未取得任何 Resolution 日志，因此“是否仍 Found”与“是否已退化”都未知。反例/替代解释：方法数与边各 +1 也可能纯属 R8 合成类命名或 DEX 重排，指纹变化本身不证明业务结构改动，更不代表新样式。
反例与替代解释：若在 9.24.0 上 locator 返回 Found、元素名与顺序一致，则本风险被推翻，指纹变化应归因于 DEX 重排或合成类命名；若宿主业务类未动而仅 ViewModel 包装层增删，则无需修改定位器。
建议：1) 重读 E016（module_source 同路径，源哈希 474ba2f5…）确认全部失败分支与返回码字符串；2) 对 9.24.0 与 9.23.0 分别导出 HomeTabData/HomeTabItemData 的 SerialDescriptor 元素名与顺序，重点确认 default_selected 仍为 Int、构造器参数窗口未变；3) 导出两版 HomeFrameViewModel 实例字段与泛型，核对两跳候选链路是否仍能收集到 HomeTabData；4) 真机以宽屏或 sp_key_new_home_frame_test 开启新框架，采集 Resolution 分支（Found/Failed 及 reason）与顶栏/底栏安装计数。
证据：E013, E016

### F005：home_legacy 类与外部调用边同步增加，落点是否仍命中各安装器尚未取证
事实：home_legacy 类 417→437、外部调用边 293→298、compose 方法 65→65，指纹 881df9b0…→17ae0ecc…（E003/E017）。E017 目标侧样本为 Ltv/danmaku/bili/ui/main2/StartupFragmentV2$b 与 main2/mineV2/ui/menuGroups/RedDotColorInfo 及其序列化伴生类，形态偏启动片段回调与红点颜色序列化。模块仓文件清单中出现 HomeBannerFeatureInstaller、HomeComponentFilterFeatureInstaller、HomeTabFilterFeatureInstaller、HomeRecommendPurifyFeatureInstaller、HomeTopBarFeatureInstaller、HostHomeCardSpacingHooks 等候选安装器，但本轮（含复核）未读取其实现或落点声明，不得据此断言任何签名命中与否。推断受限：+20 类与 +5 边可能来自混杂模块（启动片段、我的页、序列化伴生类）或 DEX 重排/匿名内部类具名化，也可能包含新增卡片类型导致过滤策略漏网，两种方向均未验证。未知：未做两版类清单差集，未得新增/消失类名，未取得任何安装器 installed/expected 计数。结论：本项仅为变化登记与待办，不构成故障判断。
反例与替代解释：若差集显示新增类全部落在与首页卡片、顶栏、底栏无关的模块（如 mineV2 红点或启动片段回调），影响可判为观察项；若真机日志显示各安装器 installed==expected 且无 partial，则本变化不构成功能缺口。反之若出现新增卡片类型未被策略覆盖，则需补规则。
建议：1) 对 9.23.0 与 9.24.0 的 home_legacy 类清单做差集，列出新增/消失类名并按包归属（main2、khome、mineV2 等）分类，判断是否与首页卡片/顶栏/底栏相关；2) 用 module_source 逐个读取上述 Home* 安装器，提取其声明的宿主类/方法签名，对 9.24.0 dex 做精确匹配并记录命中/未命中与 Skipped 原因；3) 真机旧框架入口（frameSwitch 全假）采集安装日志的 installed==expected 与 partial 计数。
证据：E003, E017

### F006：search 存在原生/Compose 两条并存路径与两个 MOSS 协议族，落地页安装器仅覆盖分区，结果页与协议层覆盖未取证
事实：search_native 类 1149→1137（-12）而外部调用边 4084→4109（+25），compose 方法 1→1，指纹 b045496e…→f1d6f0d9…；search_compose 类 1538→1553、compose 方法 354→355、边 1106→1118，指纹 64867f20…→51af0ec2…（E004）。E018 显示 search_compose 样本大量为 Lkntr/app/search/__…Kt 与 __…Kt$annotationImpl$androidx_compose_runtime_Composable$0，部分类方法体哈希为 e3b0c442…（空体），说明类数增量至少部分来自编译器合成命名。协议侧 java(24 定义/23 边)、kotlin(52/18) 两版一致（E004），E014 的 18 个调用者全部落在 search_compose 家族 repository 层（aggregate/repository/a 等），样本上限 12 行，未出现 search_native 调用者，不能据此判断原生侧无消费者。模块侧 E015：SearchHomeRecommendFeatureInstaller 仅处理搜索落地页分区，非主进程或缺模型时 Skipped，分母按实际存在的 delivery/cache/refresh/state 计算，refresh 钩子依赖 arg0 为 List 并置 null、要求写后读回；代码注释声明历史 provider、搜索结果与默认词相互独立。推断/未知：搜索结果树净化与默认词清理由其他安装器负责但其落点未读，协议层签名不变不代表字段类型或可见性不变；原生 12 类消失是迁入 search_compose、混淆重组还是资源相关未判定；是否存在旧 HTTP/接口兜底、未登记协议族中的 SearchMoss 变体是否有跨家族消费者，均未知。
反例与替代解释：若差集显示消失类仅为混淆重组或与搜索无关的资源类，且 java/kotlin MOSS 调用者全量仍全在 search_compose，则“原生迁移导致钩子空转”的推断被推翻；若差集中确有类出现在 search_compose，但真机原生入口仍上报 APPLIED，则说明并存栈按既有落点仍生效，不必新增补丁；若 java MOSS 仍存在实际调用边，则“仅 Kotlin MOSS 通道”应被否定。
建议：1) 对两版 search_native 类清单做差集，逐一判断消失的 12 类是否出现在 search_compose 目标清单（迁移）或属混淆重组；2) 对新增的 25 条外部调用边列出调用者与被调者，确认是否引入未覆盖的结果装载点；3) 用 protocol_evidence 取 search_java_moss / search_kotlin_moss 全部调用者（突破 12 行样本上限）并按家族归类，确认是否存在 native 消费者与兜底通道；4) 用 module_source 重读 SearchHomeRecommendLocator 期望的 delivery 方法签名、cache 字段与构造器参数个数，与目标 dex 比对；5) 真机在搜索落地页与结果页分别采集安装状态（success/partial:n/m、OBSERVED/APPLIED），分别覆盖原生与强制 Compose 入口。
证据：E004, E014, E015, E018

### F007：detail_theseus_united 计数小幅增量是待定位的结构变化候选（新增类身份未确认）
事实（E005）：detail_theseus_united 类数 3776→3784、Compose 方法 61→62、外部调用边 3617→3619，结构哈希 70fa0b43…→183d472f…；同页 detail_theseus_ugc 三项计数完全一致，仅哈希 adc62828…→ebbb0025… 变化。推断：ugc 侧的“计数同、哈希变”更像混淆改名、DEX 重排或编译器变化，不构成新样式证据；united 侧三项同时增加，说明至少有一处结构性增量，比纯哈希变化更值得追查。但本轮只有每族两个类样本和聚合计数，没有目标/基线类集合差集，也没有新增边的方法签名，因此无法判断该增量是可组合呈现入口、合成 lambda/伴生对象、还是把原非 Compose 调用迁入 Compose；也无法判断新增项是否属于需要净化的详情模块。模块侧 DetailUnitedModulePurify / DetailUnitedPresentationPurify 的白名单与匹配条件未读取，命中率未知，因此“漏拦”仍是待验证假设而非结论。反例：若差集显示新增类为 synthetic/bridge 或已有模块的包装层，则结构变化不代表界面新增；若安装器在真机日志中 united 落点全部命中，漏拦推断可被推翻。
反例与替代解释：若差集显示新增类均为合成 lambda/伴生对象/纯工具类，结构增量应降级为重排噪声；若差集显示新增类为新模块但净化策略白名单已覆盖，则不存在漏拦，风险应转移到运行时是否真正启用；若真机安装日志显示 united 各落点全部命中，则漏拦推断可被推翻。
建议：1) 对 9.24.0 与 9.23.0 的 detail_theseus_united 做类名与方法体哈希差集，列出新增类并标注是否含 Compose 可组合签名、所属包与模块 ID；同时对新增调用边定位调用方类与方法签名。2) 用 module_source 读取 DetailUnitedModulePurifyPolicy.kt 与 DetailUnitedPresentationPurifyPolicy.kt，核对白名单匹配键（模块 ID/序列化名/类名）是否可能覆盖新增项，并记录未命中时的兜底分支。3) 仅在差集与策略核对完成后，再按新增模块 ID 在真机进详情页，用安装日志确认该落点是否注册成功。
证据：E005, E000

### F008：pgc_theseus 单条新增调用边未定位，活动弹窗拦截覆盖与服务端开关均为待运行验证项
事实（E006）：pgc_theseus 类数 1579、Compose 方法 70 不变，外部调用边 732→733，结构哈希 ca7f634b…→4be6fc88…；pgc_legacy 215 类/0 Compose 方法/251 边两侧全等，仅哈希 a8a816ce…→536babf6… 变化；pgc_player_moss（12 定义/3 边）与 pgc_view_moss（14 定义/7 边）两侧一致。推断：pgc 页在静态计数层面变化很小，pgc_theseus 的 +1 边是目前唯一可量化的结构增量，但本轮未读取该边的定义类与方法签名，其是否为 UI 触发点、包装层或 synthetic/bridge 均未知，因此不能确认它与活动弹窗路径相关。风险面两条：(a) 若 +1 边是新的弹窗/活动触发入口，PgcAutoActivityPopup 的拦截注册表可能未覆盖，造成漏拦；(b) 活动弹窗常由服务端下发字段驱动，开关关闭时静态与联网抓包都可能看不到该样式，未登记协议的字段解析也可能在模块侧存在未计入统计的消费者。反例/替代解释：+1 边可能来自编译器内联/合成方法或纯数据层，与界面行为无关；协议边数只统计实际 invoke，接口分发与反射调用不在其中，“两侧一致”不代表协议无变化，也不代表无消费者。runtime_enabled 两侧均 unknown，本项不能给出适配结论。
反例与替代解释：若差集显示新增边来自 synthetic/bridge 或数据层方法，可推翻“新增弹窗入口”推断；若真机在开关两态下弹窗均被拦截且日志显示定位器命中，漏拦风险可被排除；若开关两态均无弹窗下发，则该路径只能记为静态不可见，需换账号/服务端环境再测。
建议：1) 对 pgc_theseus 两侧调用边做差集，输出新增边的调用方类名、方法名与描述符，判定其是否位于 UI/弹窗触发链上。2) 用 module_source 读取 PgcAutoActivityPopupLocator.kt 与 PgcAutoActivityPopupPolicy.kt，记录定位键（Activity 类名、路由、字符串锚点或结构哈希）以及定位失败时的兜底与 Skipped 原因字符串。3) 核对 PgcAutoActivityPopupFeatureInstaller 的注册位置是否包含第 1 步定位到的调用点。4) 真机在同一账号下分别关闭与开启活动弹窗服务端开关，各进入番剧详情页与播放页一次，采集安装/命中日志并观察弹窗是否被拦截。
证据：E006, E000

### F009：播放器 Java/Kotlin 双族规模增长而 Moss 协议零变化，定位器覆盖未验证
事实：9.24.0 中 player_java 类 853→856、外部调用边 3091→3102，player_kotlin 354→357、边 477→481，两族 compose_methods 均为 0，两族结构指纹均变化；与此同时 player_java_moss（定义 18/边 2）与 player_kotlin_moss（定义 34/边 3）完全未变，且路径 runtime_enabled=unknown、module_coverage=requires_installer_review（E007、E000）。推断：增长集中在类实现的调用网而非协议定义，最可能的形态是新增调用者或包装层、混淆改名，而非播放器协议或页面家族新增样式。影响面：模块多个播放器安装器（Buffer、Speed、Capability、CodecForce、Sponsor、PopupPromotion、EndPageRecommend、InteractiveOverlay）通过反射定位器匹配宿主结构，锚点若依赖类名/字段类型，则改名或迁移会增加定位失败风险；不宣称任何 Hook 生效。
反例与替代解释：若集合差显示新增类均为匿名/合成类且不与定位器候选集重叠，则当前推断（影响定位器覆盖）被削弱；若日志显示所有安装器落点非空且回调正常，则结论降为无实际影响。Moss 定义与调用边两侧完全一致也为“无协议层变化”提供了反向证据。
建议：先对 9.24.0 与基线做 player_java/player_kotlin 类名与描述符集合差，把新增 3+3 个类落到具体名字；再以 module_source 读 PlayerBufferLocator、PlayerSpeedLocator、SponsorPlayerLocator，核对它们是否引用这些类或依赖集合规模。真机在主进程播放页逐个安装器采集 locate/register 日志与失败 key。
证据：E000, E007

### F010：弹幕 Kotlin 家族结构漂移而 Java 家族 absent，净化模块锚点归属未取证
事实：danmaku_legacy 在 9.24.0 与基线都是 absent（类 0、边 0、空集指纹 4f53cda1…），danmaku_kotlin 为 119 类、compose_methods=2、外部调用边 110（基线 118/2/110），指纹由 b3b9a297… 变为 e8be755…；danmaku_java_moss（22 定义/20 边）与 danmaku_kotlin_moss（46 定义/14 边）两侧一致（E008、E000）。行为：调用边总数未变而类数与指纹变化，与内部重构、改名或 DEX 重排相容。未知：本轮未读取 DanmakuPurifyFeatureInstaller.kt 与 DanmakuPurifyPolicy.kt，因此模块实际 Hook 的类/方法锚点落在 Moss 协议层还是 danmaku_kotlin 实现类、是否引用 Java 侧入口，均无证据；弹幕采样器对 legacy 家族的匹配规则也未取证，absent 可能来自采样口径而非实现缺失。absent 不等于弹幕功能消失，也不等于模块在该路径失效；本条不构成适配通过或失效结论。
反例与替代解释：若模块 Hook 点实际位于 Moss 协议调用或 danmaku_kotlin 类（与协议两侧一致的证据相容），则“锚点未知”范围收窄为仅 Java 侧入口无静态证据；若采样规则本就不覆盖旧实现包名，absent 应重判为采样口径问题；若真机上净化回调在 Java 路径关闭时仍触发，则任何“仅 Java 侧命中”的假设被推翻。
建议：最小补证任务：1) 用 module_source 读取 DanmakuPurifyFeatureInstaller.kt 与 DanmakuPurifyPolicy.kt（按文件哈希记录），列出其 Hook 的类名/方法描述符与兜底分支；2) 对 danmaku_kotlin 做 118 vs 119 类名与描述符集合差，定位唯一新增类并检查是否被上述定位器引用；3) 确认采样器对 danmaku_legacy 的家族匹配规则，判定 absent 属实现无静态调用还是采样口径问题；4) 真机播放页开启弹幕，采集净化注册/回调计数与宿主开关状态。
证据：E000, E008

### F011：mine 两条路径计数不变而指纹变化：更像混淆/DEX 重排候选，需按类级 diff 排除真实结构调整
事实：mine_native（205/6/47）与 mine_account_model（132/0/44）在 9.23.0 与 9.24.0 之间类数、Compose 方法数、外部调用边数完全相同，只有指纹变化（a09fc113…→69a76f28…；b67a28e8…→5b58a6cf…），见 E010。推断：计数完全一致使“整族换栈/新增页面”不成立，最可能是 R8 改名、DEX 类顺序重排或编译器差异导致的哈希变化；但单类内的字段增删或方法体迁移同样会保留总数，因此不能排除模型字段顺序/名称调整这种会对快照解析产生实际影响的变化。反例/替代解释：若宿主将某些模型类从 mine 包迁移到公共 account 包，则计数会变；现计数未变，说明迁移可能性较低但仍需按类比对确认。模块侧 MineComponentSnapshot* 与 HostMineReadingCard 的结构假设尚未在源码中核实到成员级别，故保持 candidate。
反例与替代解释：若类级 diff 显示两侧类名与字段列表逐项一致、仅方法体哈希或类顺序不同，则本次变化应判定为打包噪声，删除该候选；若发现字段增删或序列化名变化，则升级为 static_evidence 并指向快照解析兼容性；若模块日志显示落点全部命中，则影响面进一步缩小为纯结构记录。
建议：对 mine_account_model 两侧做类名+字段列表级 diff，区分“仅改名/重排”与“字段增删/顺序变化”；对 mine_native 定位指纹变化的实际类，并检查 MineComponentFilterFeatureInstaller 与 MineVipFeatureInstaller 的精确落点在 9.24.0 是否仍存在；若字段顺序变化成立，再核对 MineComponentSnapshot 的读取逻辑是否会静默回落到默认值。
证据：E010

### F012：story_native 类数 -1、调用边 +17：需锁定变化类并核对 Story 系列安装器落点是否仍命中
事实：story_native 目标 2063 类/39 Compose 方法/2207 条外部调用边，基线 2064 类/39/2190，指纹 5887918e…→f5ec74d8…，被标记为 structure_or_call_path_changed 且 requires_review（E009）；story_kotlin 两侧均为 absent（空指纹）。推断：变化幅度极小，可能是一个类的移除/合并加若干调用边增长，而非整页新增样式；但模块的 HomeVerticalDetailFeatureInstaller/HomeVerticalDetailRouting、StoryActionIconsFeatureInstaller/Policy、StoryPurifyFeatureInstaller 与 PlayerStoryFreeDataPromotionAccess 均依赖精确类名与方法签名，改名的代价就是静默 Skipped，静态矩阵区分不了“未启用”和“已失配”。反例/替代解释：新增的 17 条调用边也可能来自与 story 无关的公共工具类被并入该家族统计，从而与页面行为无关；story_kotlin 的 absent 也可能只是登记口径，不代表页面不使用 Compose（story_native 自身仍有 39 个 Compose 方法）。运行条件与服务端开关未读到，保持 needs_runtime。
反例与替代解释：若类级 diff 显示差异集中在一个与 story 路由无关的类上，且安装器日志全部命中，则该变化可判为噪声；若安装器出现 missing-*，则升级为 static_evidence 并需补充新落点定位；若真机上功能异常但日志正常，则需考虑服务端 A/B 或布局分档导致的视觉变化，静态不可见。
建议：先按类名比对各装配侧差异，确认少掉的 1 个类与新增调用边的归属；再在 9.24.0 真机抓 installer 日志，检查三个 Story 相关安装器是否出现 missing-* 或注册失败；随后在竖屏与平板/宽屏入口分别打开 story 页，验证路由与操作图标是否生效；若日志显示命中且功能正常，可把该变化归为结构噪声。
证据：E009

## 重点项独立复核

同一模型以独立上下文复核；不代表人工审查或真机验收。

### 复核页面：comment
本单元复核评论区 5 条登记路径：comment_legacy_v2(495 类/730 边)、comment_native_legacy(46/128)、comment_native_next(4/13)、comment_native_exp3(11/18)、comment_compose(2178 类/187 compose 方法/1119 边)。fresh_refresh(comment=E019) 与草稿期 E001 一致：四条小/legacy 路径三计数与基线逐一相同、仅指纹变化；仅 comment_compose 出现类 +38、compose 方法 +9、外部调用边 -20 的真实计数位移。因此只有 compose 路径可列为结构变化候选，其余三条 native 路径的指纹变化更符合 DEX 重排/混淆改名的解释，但不能排除方法体迁移，需逐类 diff 才能定论。类型归属需纠正一处：草稿把 E011 当作目标侧家族样本，本次独立重读得 E011 为 comment_compose target 抽样，基线侧抽样为 E021；两侧抽样证明同一枚举类 CardReportAction$CommentCardAllClick$Pos 字段数 57→58 而方法集合完全一致，说明增量可来自字段/枚举项而非新单元。协议侧 comment_java_moss(50/50) 与 comment_kotlin_moss(130/25) 两侧完全一致，但定义数与调用边数是不同单位，不能据此推断覆盖率；跨家族消费者与未登记协议(ReplyMoss/KReplyMoss 等)的模块侧消费者本轮未读。五条路径 runtime_enabled 全部 unknown、module_coverage 全部 requires_installer_review，本报告不判定任何路径适配通过。
证据：E000, E001, E011, E021, E019

### 复核页面：dynamic
本单元复核动态页 3 条登记路径：dynamic_legacy(2012 类/1440 边)、dynamic_compose(907 类/450 边)、dynamic_opus(886 类/41 compose 方法/267 边)。fresh_refresh(dynamic=E020) 与草稿期 E002 读数一致：legacy 类 -8、边 -4，compose 类 +1、边 +1，opus 类 -3 而方法与调用边不变。三项位移都在个位数量级，配合资源侧 126 项移除/7746 项改动，更像类迁移、裁剪或混淆合并，而不是新增样式；但 opus 路径方法面完全不动、仅类数减少，草稿 F003 把它当作合成类合并候选，本次复核对照基线抽样(E022)后认为该假设尚不成立：基线侧 opus 抽样同样由单例参数类(OpusDetailAction$r)、枚举(OpusDetailCardGoodsLinkSource)、协程类(CompositeExternalInterceptor$firstSnapshotFile$1 等)构成，但两侧抽样类名不同(r vs q3/x2)，既有可能是同一组单例类随混淆改名，也可能是集合本身变动，静态抽样无法区分；同时该枚举类方法体哈希两侧不同(ffb233ea→5f2909bb)，说明方法体层面确有变化，不能写“仅合成类合并”。协议侧 dynamic_java_moss(134/134) 与 dynamic_kotlin_moss(382 定义/27 边)两侧一致，但定义数与调用边数不是同一单位，不构成覆盖结论；未登记协议如 DynamicMoss/KOpusMoss/OpusMoss 是否有模块消费者未读。三条路径 runtime 与安装器覆盖均 unknown。
证据：E000, E002, E012, E022, E020

### 复核页面：home
home 两条登记路径（home_legacy / home_new_frame）目标 9.24.0 对基线 9.23.0，两版证书一致、arm64-v8a，E003 显示四条路径 evidence 均为 static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review，故本轮不判定适配。home_legacy：类 417→437、compose 方法 65→65、外部调用边 293→298，指纹 881df9b0…→17ae0ecc…；E017 目标的类样本为 StartupFragmentV2$b 与 mineV2/menuGroups/RedDotColorInfo 序列化伴生类，多为回调/序列化形态，与首页卡片、顶栏、底栏落点是否相交未知，只能视为差集待办，不能读作新样式。home_new_frame：类 66→66、compose 方法 11→12、边 60→61，指纹 ba6cf8e2…→39d36391…；E013 样本全为 HomeFrameViewModel 的 dispatchAction/map 协程包装类，属包装层变化候选，尚不构成业务结构改动。模块侧：E016 读到 HomeFrameTabLocator 以未混淆锚点 tv.danmaku.bili.khome.vm.HomeFrameViewModel 起跳，两跳泛型收集候选、按 SerialDescriptor.serialName 匹配 HomeTabData/HomeTabItemData、按 dex 字段排序重建声明顺序并要求 default_selected 为 int，失败返回 Failed 使过滤整体不装，结果按 ClassLoader 缓存。本轮未展开 E016 全文，也未读取目标宿主 serializer/字段形态，定位器是否仍 Found 属未知。框架切换：E016 注释称 MainActivityV2 按 frameSwitch（large/medium 档位、dd.use_new_home_frame、sp_key_new_home_frame_test）二选一，属注释性事实，未见运行条件，按未知处理。home 页 protocols 为空，无协议族可比。
证据：E003, E013, E016, E017

### 复核页面：search
search 登记 search_native / search_compose 两路径与 search_java_moss / search_kotlin_moss 两协议族，两版证书一致。E004 显示两路径与两协议族 evidence 均为 static_invoke_observed（协议侧 runtime_enabled=unknown），module_coverage=requires_installer_review，不判定适配。search_native：类 1149→1137（-12）、外部边 4084→4109（+25）、compose 方法 1→1，指纹 b045496e…→f1d6f0d9…；类减少与边增加方向相反，可能为类迁移或混淆重组，需差集判定，不能推断原生栈失效。search_compose：类 1538→1553、compose 方法 354→355、边 1106→1118，指纹 64867f20…→51af0ec2…；E018 样本大量 __…Kt 与 __…Kt$annotationImpl$androidx_compose_runtime_Composable$0 合成类（部分类方法体哈希为 e3b0c442… 空体），增量可能来自编译器命名/包装层，不宜读作真实业务类增长。协议：E004 显示 java(24/23)、kotlin(52/18) 两版定义数与调用边相同；E014 给出 kotlin 侧 18 条实际调用边的调用者，样本落在 search_compose 家族（aggregate/repository/a 等），覆盖 searchAll/searchOGV 等，但样本上限 12 行、未见 search_native 调用者，不能断言原生无消费者或无兜底。模块侧：E015 读到 SearchHomeRecommendFeatureInstaller 只处理落地页分区，非主进程/缺少模型时 Skipped，分母按实际存在的 delivery/cache/refresh/state 计算，refresh 钩子在 arg0 为 List 时置 null 并要求写后读回，落地页与搜索结果页、默认词清理相互独立。故 MOSS 协议层与搜索结果树的净化不在该安装器覆盖范围，跨家族消费者、旧接口兜底、未登记 SearchMoss 变体是否有消费者均未知；E015 全文与 SearchHomeRecommendLocator 的 delivery 方法签名/构造器参数未展开核对。
证据：E004, E014, E015, E018

### 复核页面：detail
复核 E005 两侧预取：detail_legacy 目标/基线均 absent（0/0/0 同哈希），评估未把 absent 读作功能消失，正确；detail_theseus_ugc 两侧 1590 类/22 Compose 方法/494 边一致、仅哈希 adc62828…→ebbb0025… 变化，评估归因于混淆改名/DEX 重排并保留为样式候选，符合证据；detail_theseus_united 3776→3784 类、61→62 Compose 方法、3617→3619 边、哈希变化，评估把 +1 Compose 方法读作“可能新增入口”属推断且已明示；协议 detail_java_moss 32/30 与 detail_kotlin_moss 76/34 两侧一致，评估未把定义数与边数相除推导覆盖率，也未断言共同协议无跨家族消费者。path_reviews 三条均严格沿用矩阵 evidence 值（absent / static_invoke_observed / static_invoke_observed），runtime_enabled 保持 unknown。扣分点仅在于“小幅真实增量”措辞略强：E005 仅给每族两个类样本，未见新增类清单，也未读取任何 Detail*Purify 策略或安装器源码，故新增内容性质（Composable、合成 lambda 或包装层）仍未知；页面评估已把安装器锚点标为未知，未越界。整体可作为本轮静态结论保留。
证据：E005, E000

### 复核页面：pgc
复核 E006 两侧预取：pgc_legacy 215 类/0 Compose 方法/251 边两侧全等、哈希 a8a816ce…→536babf6… 变化，评估按重排/改名解释而非判为新样式，正确；pgc_theseus 1579 类/70 Compose 方法不变、732→733 边、哈希 ca7f634b…→4be6fc88…，评估把 +1 边标为唯一可定位增量但明确未读到该边定义类与方法名，未虚构定位；协议 pgc_player_moss 12/3、pgc_view_moss 14/7 两侧一致，评估注意到边数不覆盖接口分发、缺失不等于无消费者，口径正确。path_reviews 两条 status 逐字沿用 static_invoke_observed，runtime_enabled 保持 unknown。“pgc 整体结构稳定”仅是在聚合计数层面的描述性概括，E006 每族仅两个类样本、未读 PgcAutoActivityPopupLocator/Policy 定位键，故不足以支撑任何适配结论；评估已把服务端开关导致静态不可见、平板/宽屏分支未验证列为未知。按现有证据结论层级合格。
证据：E006, E000

### 复核页面：player
复核结论：草稿对本页的计数与指纹断言与 E007（target/baseline 两侧 player_java 856/3102/ddb163f…、853/3091/db25f1f…；player_kotlin 357/481/89bf4c4…、354/477/95cf902…；player_java_moss 18/2、player_kotlin_moss 34/3 两侧一致，runtime_enabled=unknown、module_coverage=requires_installer_review）逐项吻合，未把任何路径写成适配通过，status 逐字沿用静态矩阵 evidence 值 static_invoke_observed。E007 限制为每家族两个类样本、每协议四个调用者样本，草稿据此只做聚合对比、把“新增调用者或包装层”列为推断，符合抽样口径要求。不足：草稿把类数差（+3/+3）表述为“新增 3+3 个类”，但预取未提供类清单，这是由计数推导的假设，应在补证时用集合差落实；草稿未涉及平板/宽屏与服务端开关对播放器实现分流的可能影响，该未知仍在。E000 的 limitations 已包含指纹变化可能来自 DEX 重排/混淆改名，草稿的替代解释与之对齐。页面级 complete_coverage=false 与 installer_and_runtime_validation_required 未被草稿提升，复核通过。
证据：E000, E007

### 复核页面：danmaku
复核结论：E008 支持 danmaku_legacy 在两侧均为 absent（0/0/0，空集常量指纹 4f53cda1…），danmaku_kotlin 为 119/2/110 vs 118/2/110、指纹 b3b9a297…→e8be755…，danmaku_java_moss 22/20 与 danmaku_kotlin_moss 46/14 两侧一致；草稿这些数字准确，且明确写出“absent 不等于弹幕功能消失”，未把 absent 误判为页面失效或新样式。status 与矩阵 evidence 值一致，runtime_enabled 与 module coverage 均保留 unknown/requires_installer_review。不足：草稿关于“模块 DanmakuPurifyFeatureInstaller/Policy 可能仅 Hook Java 侧”的判断没有任何 module_source 读取支撑（source_dirty 工作树仅给出文件清单），属未读源码的 Hook 覆盖推测，已在对应发现处置中降级。另需记录：预取未说明弹幕家族的类匹配规则，absent 是否为采样口径问题无法静态判定；E008 亦为每家族两类样本，调用边总数相同时不能断言内部无变化。DanmakuPurify 的真实锚点、Compose（compose_methods=2）渲染路径与弹幕发送侧入口均未取得证据，页面级仍为未知。
证据：E000, E008

### 复核页面：story
upstream断链，无独立复核
证据：E009

### 复核页面：mine
upstream断链，无独立复核
证据：E010

- F001 / revised：事实骨架可复核：E001/E019 两侧读数一致，comment_compose 类 2140→2178、compose 方法 178→187、外部调用边 1139→1119，是评论五条路径中唯一计数位移者。但草稿的抽样归因需修正：(1) 草稿把 E011 表述为“深挖抽样显示家族内混有枚举/注解桩/空体 Kt”，本次独立重读确认 E011 是 comment_compose target 侧抽样，基线对照为本次新取 E021；(2) 对照 E011/E021 可见同一枚举类 CardReportAction$CommentCardAllClick$Pos 两侧方法集合完全相同(7 个方法、签名一致)，差异是字段数 57→58 且方法体哈希 71ca4ad3→dee68c4d，说明增量可来自枚举项/字段而非新单元，草稿“38 个新增类中相当部分为合成/注解桩”的方向仍成立但必须显式写入反例；(3) 注解桩 f2f157b3 与空体 Kt 方法体 sha e3b0c442 只在 target 抽样中出现，草稿将其视为家族“普遍现象”属过度外推。分析文字中“净增 9、外部边净减 20”为不同单位不可相减表述已改为分述。结论等级与建议保留。（E000, E001, E011, E021, E019）
- F002 / revised：核心判断成立且符合审计规则：comment_legacy_v2(495/730)、native_legacy(46/128)、native_next(4/13)、native_exp3(11/18) 三计数与基线完全一致、仅指纹变化(E001/E019)，不能被解读为新样式；草稿已把结论定为 needs_runtime 并明确计数不变无法判别定位器失配，方向正确。需修订两点：(1) 草稿把“CommentClassicStyleLocator、CommentNativeBindingCatalog 可能不再命中”写成倾向性事实，本轮未读取这些源文件的匹配条件，也没有对 9.24.0 类列表跑过离线匹配，必须显式标注为未验证假设；(2) 反例需补强：native_next 仅 4 类、exp3 仅 11 类，指纹对单点改名极敏感，且小家族也可能整体替换实现而类别计数偶然相同，因此“计数相同即未变”本身同样不能作为结论，要双向保留。等级 needs_runtime 保留，验证任务与其中的“真机日志”一致。（E000, E001, E019）
- F003 / revised：计数事实成立(889→886 类，compose 方法 41、调用边 267 不变，指纹 05b8e7bd→ca19d304，E002/E020)；但草稿的归因被本次新取的基线抽样(E022)削弱：草稿称“类数 -3 且方法面不动，最可能是合成/单例/协程类合并”，属于在未做差集时对身份的判断。对照 E012/E022 可见 (a) 基线侧单例参数类名为 OpusDetailAction$r，目标侧为 $q3/$x2，既有可能是同名类随混淆改名也可能集合变动；(b) 同一枚举类 OpusDetailCardGoodsLinkSource 在两侧方法集合一致而方法体哈希 ffb233ea→5f2909bb，说明方法体内确有变化，“方法与调用边不变”不能推出实现未变；(c) 两侧抽样各 5 类、占 886/889 的极小比例，不能外推。故保留为 candidate 但改述为“需差集判别”，并把“最可能是合成类合并”改为待验证假设。（E000, E002, E012, E022, E020）
- F004 / revised：E016 确证 HomeFrameTabLocator 依赖 HomeFrameViewModel 锚点、SerialDescriptor.serialName 匹配、dex 字段排序与 default_selected int，失败返回 Failed 导致整层不装，风险机理成立；E013 证实 home_new_frame 增量样本为 ViewModel 的 map/dispatchAction 协程包装类，且 66/11/60→66/12/61 变化极小。但草稿把“类数不变方法数微增也可能纯属 R8 合成命名”的反例写在 analysis、把未取证的元素顺序比对写成推断结论，且“静默退化为不装”需明确为待真机验证。改为 static_evidence 并收紧措辞：定位器结构与风险为静态事实，实际是否 Found 属未知。（E013, E016）
- F005 / revised：E003/E017 支持 home_legacy 类 417→437、边 293→298、compose 方法持平 65，指纹变化；E017 样本为 StartupFragmentV2$b 与 mineV2 RedDotColorInfo 序列化伴生类。但草稿凭样本推断“新增 20 个类可能来自我的页或启动片段重构”，并用未读实现的安装器清单作为断言，属过度外推：样本上限为若干类，未做差集，也未读任何安装器落点声明。改为 candidate 并收紧措辞，把安装器清单明确标注为源文件清单（未读实现）、把影响与反例写成待验证，去掉实质归属推断。（E003, E017）
- F006 / revised：E004/E018 支持两路径计数与指纹变化，E018 证实 search_compose 增量大量为 __…Kt 与 annotationImpl 合成类，E014 给出 kotlin MOSS 18 条调用边的调用者均在 search_compose 家族，E015 确证落地页安装器只覆盖分区并与结果页/默认词独立。但草稿的核心推断“原生类减少可能意味着迁移到 Compose、模块按原生落点钩取会空转”缺少差集与调用者全量，且以未读源码推断结果页净化覆盖；且原 level needs_runtime 与“待静态差集”不符。改为 candidate 并收缩为分发事实与验证清单，删除未经证据支持的迁移断言。（E004, E014, E015, E018）
- F007 / revised：E005 支持计数差异事实（detail_theseus_united 3776→3784 类、61→62 Compose 方法、3617→3619 边；ugc 三计数不变仅哈希变化），也支持“ugc 侧哈希变化更可能为重排/改名”的谨慎解释；但草稿把 united 增量表述为“唯一可定位的真实变化候选”，超出了证据边界：本轮没有新增类清单、没有方法体差集、也未读取 DetailUnitedModulePurifyPolicy/DetailUnitedPresentationPurifyPolicy，无法确认新增项是 Composable 还是合成 lambda/包装层。故保留结论但下调为 needs_runtime 并收紧措辞，明确“可定位”尚未发生。（E005, E000）
- F008 / revised：E006 支持 pgc_theseus 1579 类/70 Compose 方法不变、732→733 边、哈希变化，以及 pgc_legacy 计数全等仅哈希变、两条协议计数两侧一致；草稿的 needs_runtime 层级与“服务端开关导致静态不可见”的风险方向正确。但草稿标题把“调用边 +1”与“服务端弹窗开关”并列成同一发现，容易让读者以为 +1 边已被确认与活动弹窗相关；实际未读到该边所属类与方法。故保留失败方向，把 +1 边的语义改写为未定位，并明确协议未登记项只是待核查缺口而非已确认跨家族消费。（E006, E000）
- F009 / retained：断言与 E007 两侧数据逐项一致：player_java 853→856 类、3091→3102 边、指纹 db25f1f…→ddb163f…；player_kotlin 354→357 类、477→481 边、指纹 95cf902…→89bf4c4…；两族 compose_methods 均为 0；player_java_moss 18/2 与 player_kotlin_moss 34/3 两侧完全相同；两路径 runtime_enabled=unknown、module_coverage=requires_installer_review（E000 亦记录同一状态）。草稿把变化归因于“类实现调用网/调用者或包装层”而非协议层新样式，并明示不宣称 Hook 生效，符合证据边界；级别 needs_runtime 恰当。已核对反例：草稿在 alternatives 中给出集合差无重叠或真机落点非空两种削弱条件，且 Moss 零变化作为反向证据，未被忽略。未发现把低计数或指纹变化误判为已确认样式。结论：保留。补充要求不改变本发现：预取未提供类名清单，“新增 3+3 个类”须由集合差落实，见 remaining_gaps。（E000, E007）
- F010 / revised：事实部分可复核：danmaku_legacy 两侧 absent（0/0/0，4f53cda1…）、danmaku_kotlin 119/2/110 vs 118/2/110 且指纹 b3b9a297…→e8be755…、danmaku_java_moss 22/20 与 danmaku_kotlin_moss 46/14 两侧一致（E008），草稿不把 absent 读作功能消失，表述正确。但“净化 Hook 命中点存疑”属模块源码未读的推断：本轮未调用 module_source 读取 DanmakuPurifyFeatureInstaller.kt/DanmakuPurifyPolicy.kt，仅有 source_dirty 文件清单，因此不能对 Hook 锚点落在协议层还是 Kotlin 实现层作任何断言；同时“legacy 采样口径可能不覆盖旧实现”亦无采样规则证据。据此把级别由 candidate 降为 needs_runtime（静态证据不足、需补证与运行验证），并改写分析/建议，使标题只反映“结构漂移与模块锚点未知”，不再暗示命中失败。（E000, E008）
- F011 / needs_more_evidence：E010仅显示mine两族计数不变、指纹变化，复核可确认'计数不变+哈希变'不能判定新样式，但草稿把MineComponentSnapshot*/HostMineReadingCard的字段/顺序依赖当作已知影响，本轮无可读源码证据（source_dirty仅为清单，E010为有界摘要）；建议中'tab-item-default-selected'等字符串未见于E010。（E010）
- F012 / retained：E009支持story_native 2064→2063类、2190→2207边、指纹变化、requires_review，story_kotlin两侧absent；草稿表述为candidate/needs_runtime且明确31个未知，保留。（E009）

### 尚未解决的证据缺口

- [1] 两侧 comment_compose 类集合差集未做：新增 38 类的枚举/合成/空体/真实 Composable 分类与净增 9 个 compose 方法签名仍缺，F001 无法定级为结构变化确认。
[2] CommentClassicStyleLocator、CommentNativeBindingCatalog、CommentNativeSupplementBridge 的匹配条件本轮未读取，四条评论路径的定位器命中率与未命中兜底为未知（F002）。
- [3] 两侧 dynamic_opus 类集合差集未做：消失 3 类身份（合成/单例/协程 vs 业务）与 OpusDetailAction$* 改名/改写关系未判定；OpusDetailCardGoodsLinkSource 方法体哈希变化的方法级差异未定位（F003）。
[4] dynamic_legacy 消失 8 类/4 边与 dynamic_compose 新增 1 类/1 边未取差集，类迁移假设未验证。
- [5] comment_java_moss(50/50)与 comment_kotlin_moss(130/25)、dynamic_java_moss(134/134)与 dynamic_kotlin_moss(382/27) 的模块侧消费者与跨家族调用者未读；定义数与调用边数不同单位，不得推导覆盖率。
[6] unregistered_protocols 中 ReplyMoss/KReplyMoss、DynamicMoss/KOpusMoss/OpusMoss、FeedMoss/KFeedMoss 等是否有模块消费者未核查。
- [7] DynamicPurifyFeatureInstaller、DynamicTabsFeatureInstaller、KotlinDynamicMossWatch、HostAgentDynamicRpc 实现未读：三条动态路径的安装器覆盖与实际分支条件为未知。
[8] CommentComposeViewAccess/CopyBridge/PurifyBridge 与 CommentEmojiAdapter/CommentTextIdentity/CommentKotlinPurifier 的实现未读，Compose 节点与 MOSS 通道的匹配锚点未知。
- [9] 评论区与动态页均未读平板/宽屏布局分档与服务端 A/B 开关运行条件；无结构变化的视觉变体单列为静态不可见项，不能据此排除另一套实现。
[10] 全部 8 条路径 runtime_enabled 仍为 unknown、module_coverage 为 requires_installer_review，未经真机安装日志验证前不得写入任何适配通过结论。
- [11] E016 仅读到截断摘录：HomeFrameTabLocator 全部失败分支、返回码字符串与 ClassLoader 缓存的清空条件未展开，需按同路径重读全文
[12] 目标与基线两版 HomeTabData / HomeTabItemData 的 SerialDescriptor 元素名与顺序、default_selected 类型、构造器参数窗口均未比对，无法判定 locator 在 9.24.0 是 Found 还是 Failed
- [13] home 页与 search 页均无任何真机安装日志（installed/expected、partial、Resolution、OBSERVED/APPLIED），runtime_enabled 仍为 unknown，不得写适配通过
[14] home_legacy 与 search_native 未做 9.23.0→9.24.0 类清单差集，新增/消失类的身份与家族归属未知，指纹变化不能解读为新样式
- [15] home 侧 HomeBanner/HomeComponentFilter/HomeTabFilter/HomeTopBar/HomeRecommendPurify/HostHomeCardSpacing 等安装器的落点声明未读取，签名命中率未知；源码快照 working_tree_dirty=true，需按文件哈希固化结论对应版本
[16] search_java_moss 与 search_kotlin_moss 调用者仅取到 12 行样本上限（kotlin 侧 18 边全落在 search_compose），未覆盖全部调用者，无法判定跨家族消费者与旧接口兜底
- [17] 搜索结果页净化与默认词清理（SearchPurifyFeatureInstaller、SearchDefaultWordsCleaner）的宿主落点未读取，不能推断其覆盖范围
[18] unregistered_protocols 中多个 SearchMoss（app/interfaces/v1、app/search/v2、broadcast/message/main、broadcast/message/search）与 home 侧 HomeMoss/KHomeMoss 是否有模块侧消费者未检索
- [19] MOSS 定义数与调用边数两版相同只说明聚合计数一致，未核对方法描述符、字段类型与可见性是否变化
[20] frameSwitch 的 large/medium 档位、dd.use_new_home_frame、sp_key_new_home_frame_test 仅来自 E016 注释，平板/宽屏实际分流条件与 search 页服务端 A/B 开关均未取证，属静态不可见项
- [21] detail_theseus_united 的新增 8 个类与新增 2 条调用边身份未定位（E005 仅每族两个类样本），无法判断是 Compose 呈现入口、合成 lambda 还是包装层。
[22] 未读取 DetailUnitedModulePurifyPolicy.kt / DetailUnitedPresentationPurifyPolicy.kt，白名单与匹配键是否覆盖新增模块 ID 未知。
- [23] 未读取 DetailModulePurifyPolicy.kt / DetailViewPurifyPolicy.kt，detail_theseus_ugc 哈希变化是否导致按名/签名定位失配仍未核实。
[24] detail_legacy 两侧 absent：未核查宿主是否仍保留旧详情 Activity/Fragment 实现，absent 仅代表矩阵无静态调用。
- [25] pgc_theseus 新增 1 条调用边的调用方类与方法签名未取差集，无法判断是否落在 PgcAutoActivityPopup 覆盖范围内。
[26] 未读取 PgcAutoActivityPopupLocator.kt / PgcAutoActivityPopupPolicy.kt，定位键是否依赖混淆名、结构哈希或字符串锚点未知，失败兜底分支未知。
- [27] 详情页与番剧页在平板/宽屏（large/medium 档位）下的布局分支未读取，是否存在另一套落点未知。
[28] detail 与 pgc 三/两条 MOSS 协议定义数与边数两侧一致，但方法字段类型、可见性与反射/接口分发调用未验证，不能断言协议面无变化。
- [29] unregistered_protocols 中 KViewMoss/ViewMoss 是否有模块侧消费者未查，跨家族协议统计缺口仍在。
[30] 本轮无任何真机或运行证据，所有路径 runtime_enabled 均为 unknown，安装器命中/未命中结论未产出。
- [31] player：预取未给出类名清单，player_java/player_kotlin 的 +3/+3 类与 +11/+4 边需用两侧类名与描述符集合差落实，才能判断是改名、迁移还是新增实现。
[32] player：本轮未读取 PlayerBufferLocator.kt、PlayerSpeedLocator.kt、SponsorPlayerLocator.kt、PlayerSpeedSessionLocator.kt，各 Player*FeatureInstaller 的锚点是否依赖变化类/集合规模仍未知。
- [33] player：Java 与 Kotlin 双族的真机分流条件（版本开关、机型/宽屏档位、服务端下发）未读到运行条件，并存栈与已确认样式无法区分。
[34] player：runtime_enabled 仍为 unknown，需真机主进程播放页采集各安装器 locate/register 日志与 partial/失败 key。
- [35] danmaku：DanmakuPurifyFeatureInstaller.kt 与 DanmakuPurifyPolicy.kt 未通过 module_source 读取，净化 Hook 锚点归属（协议层/实现类）无证据。
[36] danmaku：danmaku_kotlin 118→119 的唯一新增类身份未定位，也未确认其是否被模块定位器引用。
- [37] danmaku：danmaku_legacy 的家族采样规则未取证，absent 与采样口径问题尚不可区分。
[38] danmaku：compose_methods=2 的 Compose 渲染入口与弹幕发送侧入口均未取证；服务端开关/AB 造成的无结构变化不可静态排除。
- [39] 两页均未获得任何真机运行日志，本轮静态复核不减除 installer_and_runtime_validation_required 状态，不得据此判定适配通过。
[40] mine_native/mine_account_model需类名+字段级diff（E010仅有摘要），并读取MineComponentSnapshot*与HostMineReadingCard确认依赖字段/顺序

## 下一步

- [1] 离线对 comment_legacy_v2 两条样本做逐类类名与方法签名 diff，判定指纹变化是否仅源于重排/改名
[2] 对 comment_native_legacy/next/exp3 三家族各输出完整类清单对照，确认是否存在类缺失或签名级改动
[3] 把新增 38 个 comment_compose 类按枚举/合成/空体/真实 Composable 分类，列出净增 9 个 compose 方法签名
[4] 核对 CommentClassicStyleLocator、CommentNativeBindingCatalog、CommentComposeCopyBridge、CommentComposePurifyBridge 的匹配条件与 9.24.0 类结构的实际命中率，并记录兜底逻辑
- [5] 读取 CommentEmojiAdapter、CommentTextIdentity、CommentKotlinPurifier 的实现，确认 MOSS 协议与其他家族是否存在跨家族消费者
[6] 输出 dynamic_legacy 消失的 8 个类与 4 条边所属类，判断是否被 dynamic_compose 吸收
[7] 定位 dynamic_opus 消失的 3 类身份，并在模块源码中检索其类名/特征字符串引用
[8] 读取 DynamicPurifyFeatureInstaller、DynamicTabsFeatureInstaller、KotlinDynamicMossWatch 确认三条动态路径的安装器覆盖与未命中兜底
- [9] 真机对评论五条路径与动态三条路径分别打安装点日志，确认 runtime_enabled 与 Hook 实际生效情况
[10] 确认平板/宽屏与评论区、动态页服务端 A/B 开关的存在性；无结构可见的视觉变体单列为静态不可见项
[11] 本单元未读取任何模块源码实现（仅依据源码文件清单与深挖家族证据），模块覆盖结论均为待复核，需在后续单元补齐
[12] 对 home_legacy 与 search_native 分别生成 9.23.0→9.24.0 类清单差集，标注新增/消失类及其家族归属，判断是否为跨家族迁移
- [13] 在 9.24.0 上重跑 HomeFrameTabLocator 解析，记录 Resolution 分支与失败原因字符串（missing-tab-data / tab-data-shape / tab-item-default-selected 等）
[14] 逐安装器核对声明的宿主类/方法签名在 9.24.0 dex 中的精确匹配，输出命中与未命中清单及 partial 计数
[15] 补全 search_java_moss / search_kotlin_moss 全部调用者并按 search_native / search_compose 家族归类，确认是否存在跨家族消费者与未登记协议兜底
[16] 重读 SearchHomeRecommendLocator 期望的 delivery/cache/refresh/state 结构，与目标 dex 比对构造器参数个数与字段类型
- [17] 真机以新首页框架（宽屏或 sp_key_new_home_frame_test）与旧框架各跑一次，采集安装结果日志与运行证据阶段上报
[18] 真机分别以原生与 Compose 搜索入口打开搜索页，验证落地页分区过滤状态是否为 success，以及搜索结果显示是否被处理
[19] 比对新旧宿主 HomeTabData / HomeTabItemData 的 SerialDescriptor 元素名与顺序，重点确认 default_selected 仍为 Int
[20] 检查 MOSS 协议签名虽不变但字段类型或方法可见性是否变化（定义数与调用边数相同不代表字段协议一致）
- [21] 对 source_dirty 工作树的 HomeFrameTabLocator.kt 与 SearchHomeRecommendFeatureInstaller.kt 按文件哈希固化，确认报告结论对应具体版本源码
[22] 对 detail_theseus_united 与 pgc_theseus 分别做目标/基线的类与方法体哈希差集，列出新增类与新增调用边签名（本轮仅有聚合计数，未取差集）。
[23] 用 module_source 读取 DetailUnitedModulePurifyPolicy.kt、DetailUnitedPresentationPurifyPolicy.kt，核对模块白名单是否覆盖新增模块 ID。
[24] 用 module_source 读取 PgcAutoActivityPopupLocator.kt 与 PgcAutoActivityPopupPolicy.kt，确认定位键是否依赖混淆名或结构哈希。
- [25] 用 module_source 读取 DetailModulePurifyPolicy.kt / DetailViewPurifyPolicy.kt，确认这些策略的匹配条件在 9.24.0 是否仍可静态命中。
[26] 真机验证 detail：普通视频详情页分别在关闭/开启新详情框架条件下进入，记录 legacy 与 theseus 安装器的命中与 Skipped 原因。
[27] 真机验证 pgc：番剧详情页与播放页各进入一次，并在服务端活动弹窗开关两态下复测拦截效果。
[28] 确认平板/宽屏布局档位（large/medium 资源与布局分支）下 detail 与 pgc 的落点是否存在差异，本轮未读取布局资源分组。
- [29] 检查 unregistered_protocols 中 KViewMoss/ViewMoss 是否有模块侧消费者，补齐跨家族协议统计缺口。
[30] 对两侧 absent 的 detail_legacy 做补充核查：确认宿主是否仍保留旧详情 Activity/Fragment 类，避免把 absent 误读为功能消失。
[31] 本轮未调用深挖工具核实关键假设，仍需按上述差集与源码读取完成至少两项结构性核实后再出结论。
[32] 对 9.24.0 与 9.23.0 分别做 player_java、player_kotlin、danmaku_kotlin 的类名与方法描述符集合差，列出新增/删除类清单，确认是改名、迁移还是新增实现。
- [33] 读取 module_source：PlayerBufferLocator.kt、PlayerSpeedLocator.kt、SponsorPlayerLocator.kt，核对定位锚点是否依赖发生变化的类名或集合规模。
[34] 读取 module_source：DanmakuPurifyFeatureInstaller.kt 与 DanmakuPurifyPolicy.kt，确认弹幕净化 Hook 落在协议层还是 Kotlin 实现类。
[35] 用 family_evidence 定向重读 player_java/player_kotlin/danmaku_kotlin 家族样本，补充本单元缺失的类级证据（当前预取未含这三个家族）。
[36] 真机（arm64-v8a，tv.danmaku.bili 主进程）播放页采集各 Player*FeatureInstaller 的 locate 与 register 日志，记录 partial/失败 key。
- [37] 真机播放页开启弹幕后检查弹幕净化注册与过滤回调是否触发，并记录宿主开关/AB 状态。
[38] 确认弹幕采样器对 danmaku_legacy 的类匹配规则，判定 absent 是采样口径问题还是实现确实无静态调用。
[39] 核查 player 侧 Java 与 Kotlin 双族的实际分流条件（版本开关、机型/宽屏、服务端下发），区分并存栈与已确认样式。
[40] 把 player/danmaku 的 runtime_enabled 从 unknown 消除前，不得在任何结论中写适配通过。
- [41] 对 story_native 与 mine_native/mine_account_model 做类名+字段级 diff，区分混淆改名、DEX 重排与真实结构变化
[42] 在 9.24.0 真机抓 installer 日志，逐一核对 HomeVerticalDetailFeatureInstaller、StoryActionIconsFeatureInstaller、StoryPurifyFeatureInstaller、MineComponentFilterFeatureInstaller、MineVipFeatureInstaller 的命中/Skipped 状态
[43] 按文件哈希（source_tree_sha256 37745f8f…，工作树 dirty）追踪 MineComponentSnapshot* 与 HostMineReadingCard 的结构假设，定位快照读取的字段/顺序依赖点
[44] 在模块源码中检索 MineMoss/KMineMoss、AccountInterfaceV1Moss/KAccountInterfaceV1Moss、FissionMoss 是否存在未归类的跨家族消费者
- [45] 分别在竖屏与平板/宽屏下复测 story 页与 mine 页，观察布局分档是否触发另一套实现
[46] 在普通、大会员、未登录三态下复测“我的”页头与组件过滤，排除账号态差异
[47] 复核 story 是否另有走 comment_compose/dynamic_opus 等家族的调用路径，避免把未登记调用者误判为缺失
[48] 保留服务端 A/B 可能造成无结构变化的视觉差异这一未知，不做适配通过结论