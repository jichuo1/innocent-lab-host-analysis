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
| comment_compose | 2192 | 187 | 1115 | static_invoke_observed |
| comment_legacy_v2 | 495 | 0 | 730 | static_invoke_observed |
| comment_native_exp3 | 11 | 0 | 18 | static_invoke_observed |
| comment_native_legacy | 46 | 0 | 128 | static_invoke_observed |
| comment_native_next | 4 | 0 | 13 | static_invoke_observed |
| comment_other_ui:(root) | 206 | 2 | 137 | static_invoke_observed |
| comment_other_ui:adapter | 7 | 0 | 22 | static_invoke_observed |
| comment_other_ui:nextwidget | 15 | 0 | 12 | static_invoke_observed |
| comment_other_ui:span | 15 | 0 | 11 | static_invoke_observed |
| comment_other_ui:view | 191 | 0 | 55 | static_invoke_observed |
| comment_other_ui:webview | 3 | 0 | 1 | static_invoke_observed |
| comment_other_ui:widget | 94 | 10 | 149 | static_invoke_observed |
| danmaku_kotlin | 119 | 2 | 114 | static_invoke_observed |
| danmaku_legacy | 0 | 0 | 0 | absent |
| detail_legacy | 0 | 0 | 0 | absent |
| detail_theseus_ugc | 1592 | 22 | 495 | static_invoke_observed |
| detail_theseus_united | 3785 | 62 | 3621 | static_invoke_observed |
| dynamic_compose | 907 | 133 | 450 | static_invoke_observed |
| dynamic_legacy | 2012 | 53 | 1440 | static_invoke_observed |
| dynamic_opus | 891 | 41 | 270 | static_invoke_observed |
| dynamic_other:appointment | 9 | 1 | 2 | static_invoke_observed |
| dynamic_other:card | 171 | 59 | 155 | static_invoke_observed |
| dynamic_other:commonCore | 16 | 0 | 7 | static_invoke_observed |
| dynamic_other:commonPerf | 5 | 1 | 4 | static_invoke_observed |
| dynamic_other:commonUi | 16 | 2 | 10 | static_invoke_observed |
| dynamic_other:lightBrowser | 38 | 3 | 14 | static_invoke_observed |
| dynamic_other:playershare | 1 | 0 | 3 | static_invoke_observed |
| dynamic_other_legacy | 1429 | 1 | 2012 | static_invoke_observed |
| home_legacy | 438 | 70 | 304 | static_invoke_observed |
| home_new_frame | 66 | 12 | 61 | static_invoke_observed |
| mine_account_model | 136 | 0 | 44 | static_invoke_observed |
| mine_native | 205 | 6 | 47 | static_invoke_observed |
| pgc_legacy | 215 | 0 | 251 | static_invoke_observed |
| pgc_theseus | 1579 | 70 | 733 | static_invoke_observed |
| player_java | 858 | 0 | 3119 | static_invoke_observed |
| player_kotlin | 362 | 0 | 462 | static_invoke_observed |
| search_compose | 1553 | 354 | 1118 | static_invoke_observed |
| search_native | 1138 | 1 | 4119 | static_invoke_observed |
| story_kotlin | 0 | 0 | 0 | absent |
| story_native | 2065 | 39 | 2212 | static_invoke_observed |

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
- detail_java_moss: protocol_signature_or_call_path_changed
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
- unregistered_protocol:Lcom/bapis/bilibili/app/search/v2/SearchMoss;: protocol_signature_or_call_path_changed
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

{'added': 5, 'removed': 1242, 'changed': 6720}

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

本单元审计 9.25.0（9250200）相对 9.24.0（9240300）的评论区与动态页共 8 条登记路径，全部路径的静态 evidence 均为 static_invoke_observed，runtime_enabled 均为 unknown，module_coverage 均为 requires_installer_review，两页 complete_coverage 均为 false，因此任何路径都不能判为适配通过。评论区：legacy_v2/native_legacy/native_next/native_exp3 四族类数与调用边数逐项与基线相同、仅指纹变化（反例：混淆改名/DEX 重排即可解释）；comment_compose 类数 2178→2192、边 1119→1115，compose 方法数 187 不变，属结构性变动。动态页：dynamic_legacy、dynamic_compose 类数与边数完全不变，dynamic_opus 891 类/270 边（基线 886/267）。协议侧 definitions 与实际调用边数不能相除推导覆盖率；unregistered_protocols 中 DynamicMoss、OpusMoss、KOpusMoss、ReplyMoss、KReplyMoss 等动态/评论相关协议未纳入登记。源码快照工作树脏（source_dirty=true），Hook 覆盖只能按文件哈希追溯。

本单元审计 tv.danmaku.bili 9.25.0（9250200，sha256 004b13…87e491）相对 9.24.0（9240300）的首页与搜索两条登记页面，共 4 条登记路径：home_legacy、home_new_frame、search_native、search_compose。四条路径静态矩阵证据值均为 static_invoke_observed，即仅观测到静态调用/结构，runtime_enabled 一律 unknown，模块覆盖 requires_installer_review，因此任何路径都不能表述为已适配或通过。相对基线，四条路径的族指纹全部变化：home_legacy 类数 437→438、compose 方法 65→70、外部调用边 298→304；home_new_frame 类数、compose 方法、调用边计数完全相同（66/12/61）但指纹仍变，属于结构哈希变化而非计数变化的典型情形；search_native 1137→1138 类、4109→4119 边；search_compose 类数 1553 持平、compose 方法 355→354、边 1119→1118。搜索两条 Moss 协议（Java 24 定义/23 边、Kotlin 52 定义/18 边）两侧完全一致，未见协议层变化。模块侧已核实搜索发现页分区过滤安装器及其定位器的具体语义（E016、E017），首页新框架列表过滤语义（E018）。结论均为待真机与安装器复核，未宣称适配通过。

本单元（detail、pgc）基于 9.25.0 (9250200) 与 9.24.0 (9240300) 冻结静态证据对比，仅观察到结构/调用边层面的微小变动，没有任何路径获得运行期启用证据，因此不得宣称适配通过。detail 页 detail_legacy 两侧均为 absent（类 0、Compose 方法 0、调用边 0），无法据此断言旧版详情功能消失；detail_theseus_ugc 由 1590 类/494 边变为 1592 类/22 Compose 方法/495 边，detail_theseus_united 由 3784 类/3619 边变为 3785 类/3621 边，差异幅度与混淆改名、DEX 重排、资源清理（removed 1242）一致，属候选而非确认新样式。协议侧 detail_java_moss 定义 32→36、实际调用边 30→32，detail_kotlin_moss 定义 76→88、调用边 34→38，说明 MOSS 服务定义在扩散，但占位/生成态定义不能当作已启用消费者。pgc 页 pgc_legacy 与 pgc_theseus 的类数、Compose 方法数、调用边数与基线完全相同，仅指纹变化，是最需要优先解释的结构哈希漂移；pgc_player_moss（12/3）与 pgc_view_moss（14/7）两侧一致。全部路径 runtime_enabled=unknown、module_coverage=requires_installer_review，模块源码为未提交脏快照，安装器/定位器覆盖与真实 Hook 生效均须真机与安装器复核。

本单元只审计 player 与 danmaku 两页。9.25.0 相对 9.24.0：player_java 类数 856→858、外部调用边 3102→3119、指纹变化；player_kotlin 类数 357→362、外部调用边 481→462（下降）、指纹变化；danmaku_kotlin 类数 119 持平但调用边 110→114、指纹变化；danmaku_legacy 两侧均为 absent（类 0），仅哈希相同，不能据此断言弹幕功能消失。两页 MOSS 协议定义数与调用边数在目标/基线完全一致（player 18/2 与 34/3，danmaku 22/20 与 46/14），说明协议层未见结构变化，变化集中在家族类与调用路径。四条路径 status 均沿用静态矩阵值：player 两路径与 danmaku_kotlin 为 static_invoke_observed，danmaku_legacy 为 absent。模块侧源码快照处于 dirty 工作树（head 5422fad1、source_tree_sha256 37745f8f…），仅有候选索引，未见任何 player/danmaku 定位器的逐类覆盖证明；本单元预取与深挖证据中均未包含 player/danmaku 家族的类级样本（深挖 E011–E018 覆盖 comment_compose、dynamic_opus、home_legacy、search_compose 与搜索/首页模块源码），故 player/danmaku 的具体 Hook 覆盖仍为未知，需按最小补证任务继续取证。静态调用存在不证明真机启用，不得宣称适配通过；仍需安装器与运行时验证。

本单元审计 9.25.0 相对 9.24.0 的「故事/动态详情（story）」与「我的（mine）」两页登记路径，均基于预取静态证据与冻结源码快照（工作树有未提交修改，按冻结哈希追溯），APK 访问可用但本轮未再反编译。事实：story_native 目标 2065 类/39 Compose 方法/2212 外部调用边，基线 2064/39/2212，结构哈希变化但调用边与 Compose 方法数不变；story_kotlin 两侧均为 absent（0 类/0 边）；mine_native 两版均 205 类/6 Compose/47 边但哈希变化；mine_account_model 类数 136→132、调用边 44→44、哈希变化。所有路径 runtime_enabled=unknown、module_coverage=requires_installer_review，未登记协议量级大（含 Story/Opus/Mine 等 MOSS），多路径与宽屏条件未读全。推断：哈希差异更可能来自 DEX 重排/混淆改名或单类迁移，而非新样式；但这只是候选解释，未经类级比对确认。概览不构成适配结论。

## 各页面评估

### comment

评论区登记五条路径并存：legacy_v2（495 类/730 边）、native_legacy（46/128）、native_next（4/13）、native_exp3（11/18）、compose（2192 类/187 compose 方法/1115 边），外部证据均只证明静态调用存在，未证明任何一族在真机被选中启用。与基线相比，四个 native/legacy 族的类数与边数完全一致，仅指纹变化：在无类/方法增减的前提下，最可能的解释是混淆改名、DEX 重排或编译器产出差异，不能据此宣称 Forces 出了新样式；但也无法静态排除骨架相同而内部方法体（CommentClassicStyleLocator 等项目观察对象）已变的可能，故仍需按方法体哈希比对。comment_compose 则确有结构性变化（+14 类，外部边 -4，compose 方法数不变），说明 Compose 侧类集合被调整，可能影响 CommentComposePurifyBridge/CommentComposeViewAccess/CommentReplyButtonCompose 依赖的定位锚点。协议侧 comment_java_moss definitions 50/边 50、comment_kotlin_moss definitions 130/边仅 25，两者单位不同，不可相除得覆盖率；Kotlin Moss 定义多而实际调用边少，提示可能为接口定义与调用点不一一对应，或存在未被登记的跨家族消费者（如 ReplyMoss/KReplyMoss 未登记）。本轮未读取任何 Comment*Bridge 源码细节，故模块对五族各自的定位器/兜底逻辑属未知。

证据：E001, E011

#### 路径：comment_legacy_v2

- 状态：static_invoke_observed
- 变化：类数 495、外部调用边 730 与基线完全一致，仅 fingerprint 由 89740a0f… 变为 9e5e5982…。
- 可能影响：若仅为混淆/重排，CommentLegacyCopyBridge 的定位逻辑可能仍可用；若方法体已迁移，旧定位锚点可能落空，评论复制/净化在旧评论区失效。静态无法区分。
- 验证：对 target/baseline 抽取同一批类（如定位器中登记的具体类名）比对 method_bodies_sha256；真机在旧评论区抓取复制/净化 Hook 日志与截图对比。
- 证据：E001, E011

#### 路径：comment_native_legacy

- 状态：static_invoke_observed
- 变化：类数 46、边 128 与基线一致，fingerprint 由 be51bf86… 变为 4efd56f2…。
- 可能影响：CommentNativeBindingCatalog / CommentNativeSupplementBridge 若以类或方法签名定位，结构不变则命中概率高，但运行启用与绑定生效均未知。
- 验证：比对两版该类群的 method_bodies_sha256 与绑定方法签名；真机在原生旧评论区确认 catalog 命中日志。
- 证据：E001, E011

#### 路径：comment_native_next

- 状态：static_invoke_observed
- 变化：类数 4、边 13 与基线一致，fingerprint 由 6232afcb… 变为 57b30706…。
- 可能影响：样本量极小，任何一处方法体变动都会改变哈希；模块对该族的覆盖面本身可能有限，运行条件未知。
- 验证：逐一比对 4 个类的全部方法体哈希；真机确认新版原生评论页是否存在该族调用栈。
- 证据：E001, E011

#### 路径：comment_native_exp3

- 状态：static_invoke_observed
- 变化：类数 11、边 18 与基线一致，fingerprint 由 7742903b… 变为 def7739e…。
- 可能影响：实验族（exp3）通常受服务端开关控制，静态结构不变不代表该样式在真机被下发；模块该族的 Hook 是否安装未知。
- 验证：同法比对 11 个类方法体哈希；结合服务端开关（实验配置）与真机网络/UI 日志确认 exp3 是否被下发与命中。
- 证据：E001, E011

#### 路径：comment_compose

- 状态：static_invoke_observed
- 变化：类数 2178→2192（+14），外部调用边 1119→1115（-4），compose 方法数 187 不变，fingerprint 变化。
- 可能影响：Compose 评论卡类集合调整可能影响 CommentComposeViewAccess、CommentComposeCopyBridge、CommentReplyButtonCompose 等以类名/遍历方式定位的 Hook 锚点；187 个 compose 方法数不变说明不是整套重写，更可能是新增辅助类或调用点迁移。
- 验证：对新出现的 14 个类做差分（类名、父类、compose_signatures、调用边来源）并比对 method_bodies_sha256；真机 Compose 评论区确认净化/复制/回复按钮是否仍生效。
- 证据：E001, E011

### dynamic

动态页登记三条路径：dynamic_legacy（2012 类/53 compose 方法/1440 边）、dynamic_compose（907/133/450）、dynamic_opus（891/41/270）。三族 evidence 均为 static_invoke_observed，runtime_enabled 与 module 覆盖均为未知，complete_coverage=false。对比基线：legacy 与 compose 两族类数、边数、compose 方法数逐项完全一致，仅指纹变化，属典型“结构哈希变、规模不变”，优先排查混淆改名、DEX 重排与编译器差异，不能作为新样式或适配回归的依据；dynamic_opus 则类数 886→891（+5）、外部边 267→270（+3），compose 方法数 41 不变，是唯一有规模增量的族，但抽样类（OpusDetailAction$s3、OpusDetailCardGoodsLinkSource、CompositeExternalInterceptor 的协程子类）与基线同名类在同名案例中已出现，需差分确认新增 5 类的归属与其他基线同名类的方法体哈希（如 OpusDetailCardGoodsLinkSource 的哈希已由 147c892e… 变为 d295908f…，说明至少存在方法体变化而不仅是指纹层面）。协议侧 dynamic_java_moss definitions 134/边 134、dynamic_kotlin_moss definitions 382/边 27，Definitions 与调用边不是同一单位，不能相除；DynamicMoss、OpusMoss、KOpusMoss、CampusMoss、dynamic/interfaces/feed 系列均未在 unregistered_protocols 之外登记为受管协议，说明共同协议层可能存在未登记的跨家族消费者。DynamicPurifyFeatureInstaller / KotlinDynamicMossWatch / DynamicTabsFeatureInstaller 的实际 Hook 覆盖本轮未读取，写为未知。

证据：E002, E012, E013

#### 路径：dynamic_legacy

- 状态：static_invoke_observed
- 变化：类数 2012、边 1440、compose 方法 53 与基线完全相同，仅 fingerprint 由 9d571e31… 变为 fcce80bc…。
- 可能影响：规模不变提示不是样式替换；但动态 legacy 卡片依赖的方法体是否变化未知，DynamicPurifyFeatureInstaller 若按方法体级别挂钩，仍可能因内部实现变更而失效。
- 验证：按类名单点比对 method_bodies_sha256；真机动态页分别观察旧版卡片与净化效果并记录 Hook 命中日志。
- 证据：E002

#### 路径：dynamic_compose

- 状态：static_invoke_observed
- 变化：类数 907、边 450、compose 方法 133 与基线完全相同，仅 fingerprint 变化。
- 可能影响：静态规模未变说明 Compose 动态卡片不是新增样式；对模块的影响取决于定位方式（类名/结构遍历），当前未知。
- 验证：比对同名类的 compose_signatures 与调用边来源；真机 Compose 动态页确认净化与 Tab 配置是否生效。
- 证据：E002

#### 路径：dynamic_opus

- 状态：static_invoke_observed
- 变化：类数 886→891（+5），外部调用边 267→270（+3），compose 方法 41 不变，fingerprint 变化；抽样同名类 OpusDetailCardGoodsLinkSource 的方法体哈希由 147c892e… 变为 d295908f…。
- 可能影响：Opus 详情族确有类集合与方法体改动，DynamicPurifyPolicy、KotlinDynamicMossWatch 若以 Opus 卡片/协议回调为锚点，可能命中不到新增类或方法体变更后的入口；+5 类也可能是协程子类/内联产物，需排除编译噪声。
- 验证：对 Opus 族做类集合差分（新增 5 类、消失类、compose_signatures 变化），并对新增类与 OpusDetailAction 状态机做调用边差分；真机 Opus 详情页确认净化与回复跳转是否生效。
- 证据：E002, E012, E013

### home

首页登记两条并存路径：home_legacy 与 home_new_frame。目标 APK 中 home_legacy 有 438 个类、70 个 compose 方法体、304 条外部调用边，基线为 437/65/298，三者均上升，族指纹由 24fa571d… 变为 72090777…（E003、E014）。样本类仍落在 Ltv/danmaku/bili/ui/main2/ 下的旧式 View/ViewModel 结构，例如 ToolbarCenterTextView 继承 AppCompatTextView、HomeTabReportPatchImpl 的协程 lambda、mineV2 menuGroups 的序列化数据类，说明旧原生家族在 9.25.0 仍然存在且有新增类，不能因新增而判定页面被新框架整体替换。home_new_frame 的类数、compose 方法数、外部调用边在两侧完全相同（66/12/61），仅指纹由 8cf4bfe7… 变为 188bf995…，这正是需要区分“新样式”与“混淆改名/DEX 重排/编译器变化”的情形：计数不变而哈希变化更可能来自重排或方法体变化，但仅凭预取摘要无法判定，属待补证。模块侧 HomeFrameListHook 通过 HomeFrameTabLocator 解析出的槽位字段，在数据类全部构造器上做深度计数过滤，并以 FilteredTabList 标记防止 copy() 回灌覆盖（E018）；该语义对构造器签名与字段类型敏感，若 home_new_frame 的结构变化涉及替代构造器或列表字段类型，标记与字段读写可能失配而静默跳过。两侧 runtime_enabled 均为 unknown，home_new_frame 与 legacy 的实际启用切换条件（服务端开关、平板/宽屏布局）静态不可见。

证据：E003, E014, E018

#### 路径：home_legacy

- 状态：static_invoke_observed
- 变化：类数 437→438、compose 方法 65→70、外部调用边 298→304 均上升，族指纹由 24fa571d59d2a10f 变为 720907775dee2569，变化涉及 ToolbarCenterTextView、HomeTabReportPatchImpl、聊天 mineV2 序列化数据类等 main2 老结构。
- 可能影响：旧原生家族仍存在并新增了类与方法体，基于旧结构的模块落点（顶栏、Tab 上报、mineV2 数据结构）不能按基线结论沿用，指纹变化也可能来自混淆池或方法体改动而非新样式。
- 验证：用相同工具对 home_legacy 两侧按类名逐一对比，重点比对 ToolbarCenterTextView 与 HomeTabReportPatchImpl 的方法体哈希是否变化；核对模块 VersionAdapter 是否为 9250200 显式登记该家族落点；真机开启实验组日志确认旧原生首页实际被加载。
- 证据：E003, E014

#### 路径：home_new_frame

- 状态：static_invoke_observed
- 变化：类数 66、compose 方法 12、外部调用边 61 两侧完全一致，仅族指纹由 8cf4bfe7195d519c 变为 188bf9953e5a4cd1，属结构哈希变化而计数未变的情形。
- 可能影响：若变化仅为 DEX 重排或混淆改名，模块按类名/字段类型定位的 HomeFrameTabLocator 仍可能成立；若列表字段或构造器签名变动，HomeFrameListHook 的槽位读取与 FilteredTabList 标记可能静默跳过，导致隐藏项失效但不报错。
- 验证：深挖 home_new_frame 两侧类样本与方法体哈希，判断是重排还是真实结构变化；在真机日志中确认 tab/bottom 槽位定位成功与 onApplied 上报；对 HomeFrameListHook 校验构造器签名一致性与 copy() 回灌行为，并用平板/宽屏配置复测并存栈切换。
- 证据：E003, E018

### search

搜索登记两条并存路径：search_native 与 search_compose，另有 Java/Kotlin MOSS 两条协议。目标 APK 中 search_native 有 1138 类、1 个 compose 方法、4119 条外部调用边，基线 1137/1/4109，类与边小幅上升，指纹由 3c9e1fd6… 变为 251473f1…（E004）。search_compose 类数 1553 持平、compose 方法 355→354、外部调用边 1119→1118，各项基本持平但指纹由 42f9d5e2… 变为 f6134f0e…；E015 深挖样本显示其由 Lkntr/app/search/ 下的 redux 匿名状态对象 a$h/a$j 与 R8 生成的合成 __hashKt 类构成，这些文件级合成的 __…Kt 类（部分方法体为空、部分仅为 Composable 注解实现占位）本身会随编译与混淆变化，因此“少一个 compose 方法 + 指纹变化”不能直接认定为新搜索样式。搜索两条 MOSS 协议两侧定义数与调用边完全一致（Java 24/23，Kotlin 52/18），未见协议层结构变化。模块侧 SearchHomeRecommendFeatureInstaller 在安装期依赖 SearchHomeRecommendLocator 定位 search2 的 SearchSquareType.getType()、discover 包下的投递回调（需 getHistoryList 非抽象、单个 List<SearchSquareType> 参数方法、hold 字段类型位于 discover 包）与 main.data 状态构造器，并以 delivery/refresh/cache/state 存在落点为分母上报 success 或 partial:N/M（E016、E017）；定位器使用有界的 a–z 与数字后缀枚举，任一环节（泛型 List 参数、DiscoveryCache 的 3/5 参数构造、getValue/setValue 可见性）不满足即整体返回 null 并跳过，只写 missing/ambiguous 日志，不会报错。搜索结果页、历史与默认词等其他功能在源码中明确与搜索发现页解耦。

证据：E004, E015, E016, E017

#### 路径：search_native

- 状态：static_invoke_observed
- 变化：类数 1137→1138、外部调用边 4109→4119 小幅上升，compose 方法维持 1，族指纹由 3c9e1fd6a6810878 变为 251473f1d3641856。
- 可能影响：原生搜索家族的新增类可能包含新的搜索页入口或承载结构；若新增类进入 search2 包并形成额外投递候选，搜索发现页定位可能从单候选变为歧义而整体跳过。
- 验证：深挖 search_native 两侧类样本，确认新增类所在的包与职责；在真机安装模块后抓取 search_home_recommend_status 上报值，判断为 success、partial 还是 not-applicable-host；核对搜索发现页与搜索结果页在样机上是否仍分别加载。
- 证据：E004, E016

#### 路径：search_compose

- 状态：static_invoke_observed
- 变化：类数 1553 持平，compose 方法 355→354，外部调用边 1119→1118，族指纹由 42f9d5e2ed2f71d3 变为 f6134f0ecb279b73；深挖样本以合成 __…Kt 占位类和 redux 匿名状态对象为主。
- 可能影响：方法数与边数接近持平而指纹变化更可能来自 R8 合成类生成或重排，但若确有 Compose 组合函数被替换或移除，基于 Compose 结构定位的搜索样式挂载点可能失配。
- 验证：按类名对 search_compose 两侧做方法体哈希差分，区分合成占位类变化与真实组合函数变化；真机分别打开搜索首页与搜索结果页，确认 Compose 层是否被实际加载及模块落点是否命中。
- 证据：E004, E015

### detail

detail 页三条登记路径中，detail_legacy 在目标与基线的类数、Compose 方法数、外部调用边数均为 0，evidence=absent，两侧指纹相同（空集哈希），说明冻结静态证据中未观测到该家族任何结构；absent 只代表静态矩阵未采到，不能推断旧详情页面功能已删除，需要安装器日志或真机页面走查确认旧原生详情是否仍可达。detail_theseus_ugc 从 1590 类/22 Compose/494 边变为 1592 类/22 Compose/495 边，新增 2 个类与 1 条外部调用边，而 detail_theseus_united 从 3784/62/3619 变为 3785/62/3621（+1 类、+2 边），两条路径均为 static_invoke_observed，fingerprint 变更。变动幅度极小，与混淆池改名、DEX 重排、编译器版本或资源清理（本轮 removed 1242、changed 6720）等替代解释高度兼容，不足以确认新样式。协议侧 detail_java_moss 定义 32→36、实际调用边 30→32，detail_kotlin_moss 定义 76→88、调用边 34→38，说明 MOSS 契约在扩张，但 definitions 计的是服务定义数、edges 计的是调用边数，两个单位不可相除推导覆盖率；也尚未核对新增定义是否只是生成态存根。模块侧需以 DetailModulePurify/DetailUnitedModulePurify/DetailUnitedPresentationPurify/DetailViewPurify 与 DetailAppPromotionFeatureInstaller、HomeVerticalDetailRouting、HostDetailSurfaces 的定位器在新指纹下是否仍能命中为准，快照工作树为 dirty，需按文件哈希追溯。三类路径 runtime_enabled 全为 unknown，module_coverage=requires_installer_review，因此本页只能给出候选结论与最小补证任务。

证据：E005, E011, E012, E013

#### 路径：detail_legacy

- 状态：absent
- 变化：目标与基线两侧均为 0 类、0 Compose 方法、0 外部调用边，指纹相同（lf53cda1…/空集哈希），未观测到任何结构。
- 可能影响：旧原生详情路径无静态调用边可供模块挂载，若真机仍进入旧详情，DetailViewPurify/DetailModulePurify 一类定位器将缺少落点；但 absent 不等于页面功能消失，不能据此判定该路径已下线。
- 验证：在真机上冷启动后分别通过历史堆栈、外链 deeplink、返回旧版入口进入详情页，抓取 HookEntry 安装日志与 VersionAdapter 选择结果，确认是否仍有旧原生详情 Activity/Fragment 被创建；同时对比 9.23 基线是否存在同类空集。
- 证据：E005

#### 路径：detail_theseus_ugc

- 状态：static_invoke_observed
- 变化：类数 1590→1592、Compose 方法 22→22、外部调用边 494→495，指纹由 c918b85e… 变为 8aef123b…，出现 +2 类 +1 边的小幅结构变化。
- 可能影响：若新增类位于 UGC 详情模块装配或评论区接入点，DetailModulePurifyFeatureInstaller 与房源净化策略的选取集合可能需要补点；但由于 Compose 方法数未变，更可能是混淆改名或重排，现有定位器命中率大概率不变。
- 验证：用 family_evidence 逐类比对前后两侧的 class 名与 method_bodies_sha256，确认新增 2 个类的角色（是否与 view/purify 装配相关）；在真机开 UGC 详情页并抓模块安装日志，观察 DetailModulePurify 落点是否 installed 全量命中。
- 证据：E005, E011

#### 路径：detail_theseus_united

- 状态：static_invoke_observed
- 变化：类数 3784→3785、Compose 方法 62→62、外部调用边 3619→3621，指纹由 dcae4c24… 变为 da1ca48f…，+1 类 +2 边。
- 可能影响：thisus united 详情是模块 DetailUnitedModulePurify / DetailUnitedPresentationPurify 与 HostDetailSurfaces 的主要目标，新增调用边可能落在模块/展示节点的消费路径上，需确认定位器是否仍覆盖全部落点；也影响详情页广告位与推广位净化。
- 验证：按类名比对两侧差异并定位新增边所属调用方（是否跨家族消费者）；真机进入 united 详情，验证 DetailUnitedPresentationPurify 与 DetailAppPromotionFeatureInstaller 的安装结果与运行时是否实际触发。
- 证据：E005, E012, E013

### pgc

pgc 页两条路径 pgc_legacy（215 类/0 Compose/251 边）与 pgc_theseus（1579/70/733）在类数、Compose 方法数、外部调用边数上与 9.24.0 基线逐一相同，仅指纹由 93a533f0…→dd4587c4…、bd9133f0…→3cef0ee8… 发生变化：这是典型的“结构哈希变化但计数不变”情形，最可能的解释是混淆改名、DEX 重排或编译器差异，而不是新样式上线；但也无法排除方法体内部语义漂移，需要按类哈希抽样确认。pgc_theseus 仍维持 70 个 Compose 方法与 733 条外部调用边，说明 Theseus 化的 PGC 详情/播放页仍是主要承载路径，而 pgc_legacy 保留 215 类，两条栈并存，切换条件（服务端开关、剧集/番剧类型、平板宽屏）静态不可见。协议侧 pgc_player_moss（定义 12、调用边 3）与 pgc_view_moss（14/7）两侧完全一致，未提供新消费证据。模块侧 PgcAutoActivityPopupFeatureInstaller/Policy 与 PgcAutoActivityPopupLocator 依赖自动弹窗定位，若指纹漂移来自方法体改动，定位器仍可能命中同名方法但语义不同，必须真机验证弹窗是否被拦截。全部路径 runtime_enabled=unknown、module_coverage=requires_installer_review，未确认任何 Hook 生效；complete_coverage=false，未归类调用者与服务端 A/B 变体仍未穷尽。

证据：E006

#### 路径：pgc_legacy

- 状态：static_invoke_observed
- 变化：类数 215→215、Compose 方法 0→0、外部调用边 251→251 完全一致，但指纹由 93a533f0… 变为 dd4587c4…。
- 可能影响：计数不变而哈希变化，优先怀疑混淆改名/DEX 重排/编译器差异；旧版 PGC 播放页与详情页仍可静态调用，PgcAutoActivityPopup 一类拦截点若按名称定位大概率仍可命中，但方法体变化可能导致拦截语义失效。
- 验证：用 family_evidence 对比两侧 pgc_legacy 样本类的 method_bodies_sha256，确认是类名漂移还是方法体实际变化；真机从番剧/影视入口进入旧版 PGC 页，观察自动弹窗是否被模块拦截并抓安装日志。
- 证据：E006

#### 路径：pgc_theseus

- 状态：static_invoke_observed
- 变化：类数 1579→1579、Compose 方法 70→70、外部调用边 733→733 完全一致，指纹由 bd9133f0… 变为 3cef0ee8…。
- 可能影响：Theseus PGC 路径规模未变但哈希漂移，短期内模块定位器命中面可能不变；若漂移源于 Compose 方法体内改动，PgcAutoActivityPopupPolicy 与详情净化在 Theseus 页面上的效果可能与基线不同。
- 验证：抽样比对 pgc_theseus 两侧类的方法体哈希与 Compose 签名清单；在平板宽屏与普通手机两种形态下进入同一 PGC 剧集详情，对比自动弹窗与净化行为，并确认服务端开关下的样式变体是否走同一路径。
- 证据：E006

### player

已知状态：目标 9.25.0 中 player_java 静态矩阵为 static_invoke_observed（858 类、0 Compose 方法、3119 条外部调用边），player_kotlin 同为 static_invoke_observed（362 类、0 Compose 方法、462 条外部调用边）；两家族 runtime_enabled 均为 unknown，module_coverage 为 requires_installer_review。与基线 9.24.0 相比，player_java 类数 +2、调用边 +19；player_kotlin 类数 +5 而调用边由 481 降至 462（-19），属于调用图收缩，方向与 java 家族相反，可能是删除调用、弱化到接口分发、或抽取到别处，需核实但不能从计数直接下结论。两版协议层（player_java_moss 18 定义/2 边，player_kotlin_moss 34 定义/3 边）在目标与基线完全一致，说明该单元未观测到协议层结构变化，变化限于家族类与调用边。对模块的可能影响：快照中的 player 侧适配文件（PlayerBufferLocator/PlayerSpeedLocator/PlayerPopupPromotionLocator/SponsorPlayerLocator 等）依赖按类名+方法签名的定位器，类数与调用边变化可能影响定位命中率，尤其是 kotlin 家族调用边减少可能意味着原 Hook 点不再被调用；但本单元未读到这些定位器的类级匹配逻辑，也无 player 家族类样本，无法判断具体命中或失效点。结构哈希变化不能等同于新样式：需先排查混淆改名、DEX 重排与代码迁移等替代解释。具体验证方法：对 player_java/player_kotlin 各抽取 3–5 个典型类做类级重读并与基线逐方法对比（方法签名而非仅计数），再读 PlayerBufferLocator、PlayerSpeedLocator、SponsorPlayerLocator 的候选匹配正则与兜底分支，最后在真机 9.25.0 上挂载模块并用日志确认各 installer 的 locate 成功/失败与 Hook 回调触发。证据：E007（预取 family/protocol 摘要），E000（样本与基线标识、变更登记、源码快照元数据）。

证据：E007, E000

#### 路径：player_java

- 状态：static_invoke_observed
- 变化：目标 858 类/3119 边，基线 856 类/3102 边，指纹由 3d3ecb63…变为 1cc1b4c6…；类数与调用边同向增加，未观测到家族消失。
- 可能影响：可能新增少量播放器类与调用点；现有以明文类名/方法签名为锚的定位器是否仍命中未知，若新增类参与关键路径则存在 Hook 点错位风险。
- 验证：按类名抽取目标与基线各 3–5 个 player_java 类做方法签名级对比，并读 PlayerBufferLocator/PlayerSpeedLocator 的候选匹配与兜底分支；真机挂载后采集 locate 结果日志。
- 证据：E007, E000

#### 路径：player_kotlin

- 状态：static_invoke_observed
- 变化：目标 362 类/462 边，基线 357 类/481 边，指纹变化；类数微增而外部调用边减少 19 条，方向与 player_java 相反。
- 可能影响：调用边收缩可能意味着原 Hook 目标方法不再被调用或调用被上收到接口/抽象层，按具体实现类锚定的 Hook 可能不再触发；具体受影响方法未知。
- 验证：在目标包中定位基线里贡献调用边的 Kotlin 类，确认其方法体是否仍存在及调用者是否改为接口分发；结合 SponsorPlayerLocator 与 PlayerCapabilityAccess 的解析点做真机日志核对。
- 证据：E007, E000

### danmaku

已知状态：目标 9.25.0 中 danmaku_kotlin 为 static_invoke_observed（119 类、2 个 Compose 方法、114 条外部调用边），danmaku_legacy 两侧均为 absent（0 类、0 方法、0 边，指纹 4f53cda1…为固定空值）；两路径 runtime_enabled 均 unknown，module_coverage 为 requires_installer_review。与基线相比，danmaku_kotlin 类数持平（119→119）、Compose 方法数持平（2→2），仅外部调用边 110→114（+4）与指纹变化；legacy 从基线到目标均为 absent，无变化。需要明确：absent 不等于页面功能消失，也不能证明宿主已无旧原生弹幕实现——该家族可能是未纳入本轮抽取范围或有界视图未覆盖的部分，必须区分。协议层 danmaku_java_moss（22 定义/20 边）与 danmaku_kotlin_moss（46 定义/14 边）在目标与基线完全一致，未见协议结构漂移，说明若存在样式变化更可能来自显示侧而非协议字段。对模块的可能影响：净化相关安装器（DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy）依赖弹幕家族内的类与方法锚点；在类数与 Compose 方法数不变的情况下，+4 条调用边可能只是新增少量消费方，但也可能是既有 Hook 目标方法被新调用方绕过。本单元未读到任何 danmaku 家族的类级样本，也没有 DanmakuPurify 定位/匹配代码，故具体 Hook 命中与兜底覆盖率未知。具体验证方法：对 danmaku_kotlin 抽取含 Compose 签名的类与方法做签名级对比，读 DanmakuPurifyFeatureInstaller 的定位条件与失败分支，并在真机开启净化后检查弹幕过滤是否对普通/特殊弹幕分别生效；对 legacy 用完整命名空间检索而非仅摘要计数确认是否真无对应实现。证据：E008（预取 family/protocol 摘要），E000（样本、变更登记、源码快照元数据）。

证据：E008, E000

#### 路径：danmaku_legacy

- 状态：absent
- 变化：目标与基线均为 absent（0 类、0 边），指纹为同一固定空值，说明本轮静态矩阵未抽取到该家族，而非证明其被移除。
- 可能影响：无法判断旧原生弹幕路径是否仍存活；若真机仍走旧路径，针对 kotlin 家族锚定的净化 Hook 不会覆盖该路径，可能出现部分弹幕未被过滤。
- 验证：以完整包命名空间（非摘要统计）检索宿主是否仍有旧弹幕视图/协议消费类；真机分别观测普通弹幕与特殊弹幕在开启净化后的呈现与日志。
- 证据：E008, E000

#### 路径：danmaku_kotlin

- 状态：static_invoke_observed
- 变化：类数 119 持平、Compose 方法 2 持平，外部调用边 110→114（+4），指纹由 fe7668bb…变为 25c51467…；无新增家族级结构。
- 可能影响：调用边小幅增加可能是新增消费方或调用重排；若新增调用方绕过模块已 Hook 的入口，净化与相关功能在该入口上不生效，具体点未知。
- 验证：对比目标与基线中有 Compose 签名的类及新增调用边的目标类，确认是否新增弹幕消费入口；读 DanmakuPurifyFeatureInstaller 的注册点并在真机采集该入口的回调日志。
- 证据：E008, E000

### story

故事页登记了两条路径。story_native 目标侧 2065 类、39 个 Compose 方法、2212 条外部调用边，基线为 2064/39/2212，结构指纹由 a3d91b60… 变为 7514b75c…，属于 structure_or_call_path_changed 需要复核；但类数仅 +1、调用边数与 Compose 方法数完全一致，说明变化可能是新增一个类（枚举、状态机分支或描述符）或 DEX 重排/混淆改名，不必然代表样式换代。story_kotlin 两侧类别数为 0、Compose 方法 0、调用边 0、指纹相同（4f53cda1…），状态为 absent；absent 只表示该静态族未观测到，不等于页面 Kotlin 实现消失，也可能因归类口径或该族本就由 story_native 承载。模块侧相关源码涉及 StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller、StoryActionIconsPolicy、PlayerStoryFreeDataPromotionAccess 等，但这些源码与宿主具体类/方法的绑定关系本轮未逐一核对，故 Hook 覆盖仍是未知。未登记协议中 StoryMoss/KStoryMoss、OpusMoss/KOpusMoss、ViewMoss 等体量大，是否为故事页消费者无调用边证据，不能推断。路径与运行时均需安装器与真机验证。

证据：E009, E012, E013

#### 路径：story_native

- 状态：static_invoke_observed
- 变化：目标 2065 类/39 Compose 方法/2212 外部边，基线 2064/39/2212；指纹 a3d91b60…→7514b75c…，仅类数 +1，调用边与 Compose 方法数不变。
- 可能影响：若变化只是新增枚举/状态分支或重排，现有 Story 相关 Hook 落点可能仍存在；若新增类承载了样式或协议入口，则 StoryPurifyFeatureInstaller / StoryActionIconsFeatureInstaller 的定位与图标策略可能漏挂，具体受影响方法未知。
- 验证：用 family_evidence 对 story_native 双侧做类名/方法级差集，定位新增的 1 个类并确认其调用方；再对 StoryActionIconsPolicy、StoryPurifyFeatureInstaller 的定位类名在目标 DEX 中逐一存在性核对；真机开启动态详情页观察图标与净化行为是否生效。
- 证据：E009

#### 路径：story_kotlin

- 状态：absent
- 变化：目标与基线均 0 类、0 Compose 方法、0 外部调用边，指纹一致（4f53cda1…），无结构变化。
- 可能影响：该族无静态可挂载点，模块不可能通过此族生效；故事页的 Kotlin 实现若存在则被归入 story_native 或未登记协议，需避免据此判定页面功能缺失。
- 验证：用 family_evidence 复核 story_kotlin 两侧返回为空是否因族名/包前缀口径未命中；在 story_native 与未登记协议中检索 Kotlin 特征（SuspendLambda、ViewModel）确认承载位置；真机抓取页面加载链路确认实际栈。
- 证据：E009

### mine

我的页登记两条路径。mine_native 两版均为 205 类、6 个 Compose 方法、47 条外部调用边，指纹由 370b0ccb… 变为 0e57ba1e…，属结构或调用路径变化待复核；类与边计数完全一致说明更可能是方法体级改动、混淆改名或 DEX 重排，而非新增/删除界面家族。mine_account_model 目标 136 类/44 边，基线 132 类/44 边，调用边不变而类数 +4，指纹 c767be2b…（目标）变化，提示账号模型层新增了少量类（可能是新增数据类/枚举），可能影响 MineVipFeatureInstaller 与 MineComponentSnapshot 相关的字段或构造解析，但具体字段是否变动未读。相关源码包括 MineComponentFilterFeatureInstaller、MineComponentSnapshot/Store/HostBridge/QueryClient/QueryContract、HostMineReadingCard、MineVipFeatureInstaller，负责我的页组件过滤快照与 VIP 展示；本轮未核对这些定位器所依赖的宿主类名/字段在 9.25.0 是否仍解析成功，故 Hook 覆盖与安装器命中均为未知。未登记协议里 MineMoss/KMineMoss、FissionMoss、AccountInterfaceV1Moss 等存在，但无调用边证据表明其为这两条路径的消费者。两条路径 runtime_enabled 均为 unknown。

证据：E010

#### 路径：mine_native

- 状态：static_invoke_observed
- 变化：两版类数 205、Compose 方法 6、外部边 47 均相同，指纹 370b0ccb…→0e57ba1e… 变化，属方法体/重排级变化而非族规模变化。
- 可能影响：若为方法体或改名变化，MineComponentFilterFeatureInstaller 与快照查询链（MineComponentSnapshotStore/QueryClient）依赖的字段或方法签名可能失配，导致组件过滤或快照读取失效；是否影响需按类逐一核对。
- 验证：对 mine_native 双侧做类级 method_bodies_sha256 差集，锁定变化类；用 module_source 读 MineComponentFilterFeatureInstaller 与 MineComponentSnapshot 的定位条件，逐项比对目标 DEX 中对应类/字段是否存在；真机进入我的页检查组件过滤与快照面板是否正常读写。
- 证据：E010

#### 路径：mine_account_model

- 状态：static_invoke_observed
- 变化：目标 136 类/44 外部边，基线 132 类/44 边；调用边不变、类数 +4，指纹 d3bff9ac…→c767be2b… 变化。
- 可能影响：新增 4 个类可能落在账号/VIP 模型或枚举上，可能改变 MineVipFeatureInstaller 依赖的会员字段名或 HostMineReadingCard 读取的模型结构；若仅为新增无关模型类则影响有限，当前无字段级证据。
- 验证：用 family_evidence 拉取 mine_account_model 双侧类清单做差集，确认新增 4 类名称与所属包；用 module_source 检查 MineVipFeatureInstaller 与 HostMineReadingCard 读取的字段/构造签名；真机登录态下核对 VIP 卡片与阅读卡显示。
- 证据：E010

### F001：dynamic_opus 族存在跨版本方法体改动（+5 类/+3 边），模块锚点是否仍命中为未知
事实：dynamic_opus 目标 891 类/270 外部边/41 compose 方法，基线 886/267/41；同名类方法体哈希确有变化——OpusDetailCardGoodsLinkSource 147c892e…→d295908f…（基线 E021 / 目标 E022），CompositeExternalInterceptor$firstSnapshotFile$1 15ac667b…→c40cdc38…。但两个类的字段布局、方法集合与签名在两侧一致（枚举仍为 GoodsCard/Paragraph；状态机字段同构），因此证据支持的是方法体/调用关系层面的改动，不支持“代码骨架更换”或“新 Opus 样式”。目标侧抽样另出现 CompositeExternalInterceptor$handleAdClick$2、$handleAdShow$2 等协程状态机子类，提示 +5 类中至少部分为编译器生成的续体类，新增 5 类的完整清单本轮未取得，不得逐类断言其性质。推断（弱）：若模块以固定类名+方法签名定位 Opus 卡片或拦截器，签名未变则注册大概率仍能建立；但方法体变化后 Target 语义是否偏移，以及 DynamicPurifyPolicy/KotlinDynamicMossWatch 的定位与兜底条件，本轮未读源码，均为未知，不得写成“可能失效”。
反例与替代解释：替代解释：(a) 新增 5 类全为协程/内联编译产物且调用边仅来自同一父类 → 编译噪声而非新样式（现有抽样部分支持此解释）；(b) 哈希变化集中在 toString/equals/枚举顺序等 Kotlin 样板 → 语义无变化；(c) 若模块锚点在协议/Moss 回调层（OpusMoss 未登记）而非 UI 类，UI 类变化对其无影响；(d) 服务端开关导致 Opus 样式变体，静态结构不变即不可见。
建议：最小补证任务：(1) 对 Opus 族做完整类集合差集，列出目标新增 5 类与基线独有类的父类、字段、方法签名，标注其中 ContinuationImpl/SuspendLambda 子类数量；(2) 对 OpusDetail*、CompositeExternalInterceptor 及 OpusDetailCardGoodsLinkSource 逐个方法比对 method_bodies_sha256，区分常量池/行号类无意义变化与逻辑变化；(3) 读取 DynamicPurifyPolicy.kt、DynamicPurifyFeatureInstaller.kt、KotlinDynamicMossWatch.kt（按文件哈希追溯脏工作树）登记锚点与未命中兜底；(4) 真机在 Opus 详情页开启动态净化与回复跳转，采集 locate/installed 日志。在此之前不得判定该族适配状态。
证据：E002, E012, E013, E020, E021, E022

### F002：comment_compose 类集合净增 14 类、外部边净减 4；四族 native/legacy 计数持平仅指纹变化
事实：comment_legacy_v2(495/730)、comment_native_legacy(46/128)、comment_native_next(4/13)、comment_native_exp3(11/18) 四族类数与外部调用边数与基线逐项相同，fingerprint 全部变化；comment_compose 由 2178 类/1119 边变为 2192/1115，compose 方法数 187 不变（E001/E019 复核一致，E011 提供目标侧类样本）。推断（弱）：计数持平而哈希变的差异优先解释为混淆改名、DEX 重排或编译器产出差异，不是新样式；但计数持平不证明方法体未变，四族是否发生方法体级改动仍待 method_bodies_sha256 差分。compose 族的净 +14/-4 说明其类集合与调用关系被调整，是否对应真实功能改动未定：抽样中同时出现 CardReportAction$CommentCardAllClick$Pos 这类枚举类与 __1278d91e…Kt$annotationImpl$androidx_compose_runtime_Composable$0 这类合成注解实现类，表明该族含大量合成产物，小规模增减可能就是编译噪声，这只是抽样观察，不能代表 2192 个类。净变化不等于新增/消失集合：证据只给出净值，未见明细，禁止把 -4 描述为“4 条边消失”。模块侧影响未知：CommentComposeViewAccess/CommentComposeCopyBridge/CommentReplyButtonCompose 本轮未读源码，其定位方式（类名、结构遍历或签名）与兜底均为未知。
反例与替代解释：替代解释：(a) 四族同名类方法体哈希完全一致 → 确认无结构变化，无需改动；(b) compose 净 +14/-4 全部来自注解实现类/合成 Lambda/枚举类重组 → 功能无变化；(c) 宿主按服务端或版本开关只启用单一评论实现，其余族静态存在但不参与运行时，则规模变化的实际影响被稀释；(d) DEX 重排导致类在族间迁移（族边界按包/前缀划分），跨族迁移可造成一族 +14、另一族等量减少而不涉及功能。
建议：最小补证任务：(1) 对四族同名类取 method_bodies_sha256 与 method 签名差集，判定是否确为“仅指纹变化”；(2) 对 comment_compose 输出完整类集合与调用边差集（新增类清单、消失类清单、边增量/减量来源类），并标注 annotationImpl/__hashKt 等合成命名占比；(3) 读取 CommentComposeViewAccess.kt、CommentComposeCopyBridge.kt、CommentReplyButtonCompose.kt、CommentClassicStyleLocator.kt 与 CommentClassicStyleFeatureInstaller.kt，按文件哈希登记各自的定位锚点、失败分支与兜底；(4) 真机在新旧评论区与 Compose 评论区分别验证复制、净化、回复按钮，记录安装器 installed/Skipped 与 Hook 命中日志。
证据：E001, E011, E019

### F003：Moss 协议定义为计数而非覆盖指标，动态/评论相关协议存在未登记消费者，需运行时确认归属
事实：comment_java_moss 50 定义/50 实际调用边、comment_kotlin_moss 130/25；dynamic_java_moss 134/134、dynamic_kotlin_moss 382/27（E001/E002 复核一致）。定义与方法数、调用边不是同一单位，不能相除推覆盖率，也不能把“定义多、边少”读作失效——它可能只是接口声明与实现点分离、反射/跨 DEX 调用未被解析，或采样截断所致。未登记协议清单里确有与本单元页面相关的 DynamicMoss、OpusMoss、KOpusMoss、CampusMoss、ReplyMoss、KReplyMoss，说明这些协议不受任何登记路径管辖，但“存在未登记协议”不等于“存在正在使用这些协议的评论/动态调用方”。推断（条件性）：若模块的净化或回复桥接确实挂在 Moss 回调层（KotlinMossChannel/KotlinMossReplyBridge 等，本轮未读源码，锚点未知），则其作用面可能超出登记的 UI 族；若模块仅走 UI 类定位，则协议侧缺口对功能无直接影响。两种情况静态均无法区分。
反例与替代解释：替代解释：(a) 未登记协议的实际调用方全部位于首页/搜索/播放等其他页面，不构成本单元风险；(b) Kotlin 定义无调用边源于接口声明与实现分离、R8 保留或反射调用，属工具解析局限；(c) 模块根本未在协议层设钩，则协议扩缩与模块行为无关；(d) 采样上限（每族两侧各若干样本）导致部分边未出现在静态视图中，absent 不等于页面功能消失。
建议：最小补证任务：(1) 对六个相关未登记协议（DynamicMoss、OpusMoss、KOpusMoss、CampusMoss、ReplyMoss、KReplyMoss）逐个检索实际调用方类并映射到页面族，输出“协议→调用方→页面”清单；(2) 读取 KotlinMossChannel.kt、KotlinMossReplyBridge.kt、KotlinDynamicMossWatch.kt，登记模块是否在协议层挂钩以及未命中兜底；(3) 对排除的协议核查 invocation 是否仅为 OTHER/声明，区分口径差异与真实无调用方；(4) 真机在评论页与动态页对相关 Moss 回调埋点，记录实际触发的协议与调用顺序。
证据：E001, E002, E019, E020

### F004：搜索发现页分区过滤的定位链路强依赖 discover 包与泛型签名，任一变化即整体静默跳过
事实：SearchHomeRecommendLocator 要求 SearchSquareType.getType() 为非静态返回 String；要求候选类存在非抽象 getHistoryList() 返回 List，且恰好一个 List<SearchSquareType> 参数的方法，以及一个类型名以 com.bilibili.search2.discover. 开头的持有字段；DiscoveryCache 还要求可写 Observable 字段、payload 内 List<SearchGuess> 字段、NegativeFeedback 字段、3 或 5 参数构造器以及继承而来的 public getValue/setValue（E017）。SearchHomeRecommendFeatureInstaller 以存在的落点算分母，在定位整体失败时只上报 missing/ambiguous 并返回 Skipped，不产生异常（E016）。search_native 在 9.25.0 有 1 个新增类与 10 条新增外部调用边（E004），若新增类落入 discover 包或引入了第二个泛型匹配的持有者，singleOrNull 会判为歧义，功能在全部分区上不生效且无用户可见报错。推断：这是当前最可能的静默失效路径，但不能证明新类确实命中候选集。
反例与替代解释：若真机日志显示 success 且四类落点齐全，则定位链路在 9.25.0 仍然成立，本条推断被推翻；若搜索发现页在当前实验组中根本不展示分区（服务端开关关闭），则即使定位失败也不影响线上表现，需以服务端下发与页面截图区分；另外新增类也可能完全落在 discover 包之外，与候选判定无关。
建议：在真机安装后读取 search_home_recommend_status 与 search_home_missing_anchor、search_home_register_* 日志，判断结果为 success、partial:N/M、missing-search-home-boundary 还是 ambiguous-search-home-boundary；若有条件，用 KavaRef 探针在 9.25.0 类加载器上离线跑一遍 locate() 并输出候选数量。
证据：E004, E016, E017

### F005：首页新框架族计数与基线完全一致仅指纹变化，须先排除重排再谈样式
事实：home_new_frame 在 9.25.0 与 9.24.0 的类数 66、compose 方法 12、外部调用边 61 全部相同，仅族指纹由 8cf4bfe7195d519c 变为 188bf9953e5a4cd1（E003）。模块 HomeFrameListHook 依赖 HomeFrameTabLocator 解析的 ListSlot 字段与 Item 判定，在全部构造器上用 ThreadLocal 深度计数只处理最外层，并以 FilteredTabList 标记防止宿主 copy() 回灌被当作全量快照（E018）。推断：在计数完全持平的情况下，指纹差异更可能来自 DEX 重排、混淆池分配或方法体微调，而不是新的首页样式；但这需要方法体级差分才能确认，静态摘要无法区分。
反例与替代解释：若差分显示列表字段由 List 改为其他容器或构造器签名改变，则本条应升级为真实结构变化；若两侧方法体哈希全部一致仅顺序不同，则指纹变化可判定为无害重排并直接关闭该发现。
建议：对 home_new_frame 两侧做逐类方法体哈希差分，若差异集中在类顺序或合成类，则按重排处理并保持现有定位；若发现槽位字段类型或构造器形态变化，则针对 HomeFrameTabLocator 增加回退候选。真机以平板与宽屏两种配置分别进入首页，验证 tab/bottom 槽位定位与隐藏项生效情况。
证据：E003, E018

### F006：首页旧原生家族在 9.25.0 有小幅增长与指纹变化，基线映射不能直接沿用
事实：home_legacy 由 437 类、65 个 compose 方法、298 条外部调用边升至 438/70/304，族指纹 24fa571d… 变为 72090777…（E003）；E014 目标侧采样仍为 Ltv/danmaku/bili/ui/main2/ 下的 AppCompat 视图（ToolbarCenterTextView）、协程 SuspendLambda（HomeTabReportPatchImpl$recordEnterTab$2 中带 Lsz12; 混淆参数）与 kotlinx.serialization 描述符数据类，说明该家族继续演进而非被替换。推断：类数增加也可能是混淆拆分、协程内部类或多出序列化伴生类，与方法语义变化无关；但基线与目标的方法体级对照（如 ToolbarCenterTextView 的 method_bodies_sha256、HomeTabReportPatchImpl 的 invokeSuspend 及其 lambda 中 Lsz12 参数对应的混淆类）本会话未取到，故哪些落点仍匹配属未知。注：search_native 在 9.25.0 同样有 +1 类、+10 条外部调用边的变化（E004，该类族样本在预取中被省略），其归属是搜索页，需在搜索单元单独取证，不并入本首页结论。
反例与替代解释：若逐类差分显示模块登记的关键类名与签名在 9.25.0 仍存在且方法体未变，则新增类属于无关内部类或混淆拆分，本条可降级为无害变动；反之若关键类名消失或参数混淆类发生替换（如 Lsz12 对应类名变化），则需按真实结构变化重做落点登记。
建议：按类名把 home_legacy 两侧逐类比对 method_bodies_sha256，重点核对 ToolbarCenterTextView、HomeTabReportPatchImpl 及 mineV2 序列化数据类，列出模块 installer 登记的类名/方法签名在 9.25.0 已不再匹配的项；真机分别开启顶栏、Tab 过滤与首页组件过滤功能，按 installer 返回的 success/partial/Skipped 记录覆盖情况。
证据：E003, E004, E014

### F007：pgc 两条路径计数完全不变但指纹漂移，属候选变化，需先排除混淆/DEX 重排再谈适配
事实（E006）：pgc_legacy 215 类/0 Compose/251 边、pgc_theseus 1579 类/70 Compose/733 边，在 9.25.0 与 9.24.0 两侧逐项相同，而指纹分别由 93a533f0…→dd4587c4…、bd9133f0…→3cef0ee8…；pgc_player_moss 12 定义/3 调用边、pgc_view_moss 14/7 两侧一致。两族 evidence=static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review。推断：类数/方法数/调用边数维度不变说明没有新增或删除结构单元，哈希漂移更可能来自类名重编、DEX 顺序或编译器输出差异；但方法体内部语义改动同样可造成同计数下的哈希变化，静态侧无法区分，故仅为候选变化，不构成新样式确认。待真机验证/待读源码：PgcAutoActivityPopupFeatureInstaller / PgcAutoActivityPopupPolicy / PgcAutoActivityPopupLocator 的实际定位条件（按方法名+参数类型，还是依赖方法体特征或字段形态）本轮未读取，因此「改名即落点为 0」「方法体变则钩子装上但拦截失效」两种失败模式都只是假设，不能设为结论。受影响功能（待验证）：PGC 剧集详情/播放页的自动弹窗抑制与 PgcAutoActivityPopupPolicy 判定链。反例/替代解释：服务端 A/B 只改视觉不改结构时静态不可见，可能导致「无变化」是假象；协议层两侧一致也不支持「新样式已接入」的判断。局限：E006 的摘要为有界摘录（每族两个类样本），且未提供 PGC 家族的类级清单，无法判断漂移是否集中在弹窗相关类。
反例与替代解释：若逐类比对显示只有类名/DEX 顺序变化、同名类方法体哈希一致，则降级为「无新样式，仅重排」；若方法体哈希出现实质差异且落在弹窗调度方法上，则升级为需定位器补点；若真机日志显示落点为 0 但页面行为未变，优先怀疑页面走了未登记的 Theseus 变体或服务端开关分支（未归类调用者：HookEntry、VersionAdapter），而非本族定位器失效。
建议：下一轮用 family_evidence 对 pgc_legacy 与 pgc_theseus 两侧做逐类 class 名与 method_bodies_sha256 比对，输出「改名集合」与「方法体变更集合」两张清单；同时按精确路径读取 PgcAutoActivityPopupLocator / PgcAutoActivityPopupPolicy 源码（记录 sha256，工作树 dirty 需按哈希追溯），登记其定位条件与未命中兜底；随后在真机上从番剧入口进入同一剧集页，采集 PgcAutoActivityPopup 的 locate/install 日志并观察弹窗是否被拦截，覆盖手机与平板宽屏两形态。
证据：E006

### F008：detail_theseus 两族小幅增类增边、MOSS 契约扩张，属候选变化而非确认新样式
事实（E005，9.25.0 vs 9.24.0）：detail_theseus_ugc 1590→1592 类、Compose 方法 22→22、外部调用边 494→495，指纹 c918b85e…→8aef123b…；detail_theseus_united 3784→3785 类、62→62、3619→3621，指纹 dcae4c24…→da1ca48f…；detail_java_moss 定义 32→36、调用边 30→32；detail_kotlin_moss 定义 76→88、调用边 34→38；detail_legacy 两侧均为 absent。所有路径 runtime_enabled=unknown、module_coverage=requires_installer_review。推断：Compose 方法数不变而类数与调用边小幅上升，更符合新增辅助类、混淆池扩张或重复包装层，不足以判定详情页出现新样式；MOSS 定义数增长可能是生成态存根扩张，且定义数与调用边数单位不同，禁止相除推导覆盖率。触发路径（待验证）：UGC 详情与 united 详情的模块净化（DetailModulePurify / DetailUnitedModulePurify / DetailUnitedPresentationPurify）与推广位净化（DetailAppPromotionFeatureInstaller）依赖定位器命中，若新增的 1–2 个类正是新的装配/消费节点，定位器可能漏掉一条新边；但本轮未读取这些定位器与策略源码（快照 working_tree_dirty，需按文件哈希追溯），定位命中面是未知而非「大概率不变」。受影响功能：详情页模块过滤、推广/广告位净化、HostDetailSurfaces 计算背景（均待真机确认）。反例/替代解释：+2 类可能来自 R8 从其他包移入或编译器生成命名空间；detail_legacy 的 absent 只表示静态矩阵未采到该族结构，不代表旧详情功能删除。局限：E005 为有界摘录（每族两个类样本、每协议四个调用方样本），不能代表整套实现。
反例与替代解释：若新增类全部落在序列化/注解/编译器生成命名空间且无实际调用方，则判为无新样式；若新增边属于另一家族的跨路径消费者（如评论区或动态 Opus 共享协议），应转入未归类调用者排查而非本页适配问题；若真机日志显示定位器全量命中且净化行为与基线一致，则推翻「定位器漏点」假设；detail_legacy 若在真机仍可达，则须单独补采该族证据而非解释为功能下线。
建议：下一轮用 family_evidence 对 detail_theseus_ugc/united 两侧按类名做差集，确认新增类所属包（view/purify/装配/序列化）及新增调用边的实际调用方；对 detail_kotlin_moss 新增的 12 个定义抽查是否为生成态空实现；按精确路径读取 DetailModulePurifyPolicy、DetailUnitedModulePurifyPolicy、DetailUnitedPresentationPurifyPolicy、DetailAppPromotionFeatureInstaller 与 HostDetailSurfaces 源码并记录 sha256；真机分别进入 UGC 详情与 united 详情，采集这四个 installer 的 locate/install 日志与实际页面效果。
证据：E005

### F009：player_kotlin 调用边减少 19 条而 player_java 增加 19 条，方向不一致但成因未定
事实（E007）：9.24.0→9.25.0，player_java 856→858 类、3102→3119 外部调用边；player_kotlin 357→362 类但外部调用边 481→462（-19）；两者指纹均变化。两版协议层 player_java_moss（18 定义 / 2 实际调用边）与 player_kotlin_moss（34 定义 / 3 边）完全一致，故变化限于家族类集合与调用图，不在协议层。推断：kotlin 家族调用边减少并伴随类数微增，可能是目标方法被删除或上收到接口/抽象分发，也可能是实现迁移到 java 家族（与 java +19 边方向吻合）。若发生自上而下迁移，按具体 Kotlin 实现类锚定的 Hook（PlayerSpeed/PlayerBuffer/SponsorPlayer 一类定位器）可能不再触发。反例/替代解释：R8 混淆改名、DEX 重排、编译器内联同样会改变调用边计数与族指纹而样式不变；接口分发本身不改变语义；counts 不等于方法定义数，-19 不能换算成覆盖率缺口。本单元只读到族级 summary，未读任何 player 类样本，也未读定位器匹配代码，因此“迁移”与“Hook 失效”仍属待验证推断。
反例与替代解释：若类级对比显示 kotlin 类与方法体基本不变、仅命名或字节码顺序变化，则本条降级为混淆/DEX 重排引起的计数噪声；若真机日志显示各播放器 Hook 正常触发，则推翻“调用边收缩导致失效”的推断；若无迁移而 java 边增长来自无关新增功能，同样不构成适配风险。
建议：第一步：对 player_java 与 player_kotlin 各抽 3–5 个类做 method_bodies_sha256 与签名级 target↔baseline 对比，确认是否存在类整体迁移或方法体改写。第二步：读取 PlayerSpeedLocator、PlayerBufferLocator、SponsorPlayerLocator（以及 PlayerPopupPromotionLocator）的候选名规则与未命中兜底，逐条登记其依赖的类/方法锚点。第三步：读取对应 FeatureInstaller 的安装条件，确认缺类或歧义时返回的是 Skipped 还是静默失败。第四步：真机 9.25.0 挂载模块，采集 locate 成功/失败与 Hook 回调触发日志；在此之前 runtime 状态记 unknown。
证据：E007, E000

### F010：danmaku_legacy 两侧均为 absent，旧原生弹幕路径是否存活无证据
事实（E008）：danmaku_legacy 在基线与目标两侧均为 classes=0、external_invoke_edges=0、evidence=absent，指纹为固定空值；danmaku_kotlin 类数 119→119、Compose 方法 2→2 持平，仅外部调用边 110→114（+4）且指纹变化。协议层 danmaku_java_moss（22 定义 / 20 边）与 danmaku_kotlin_moss（46 定义 / 14 边）两侧一致。推断：家族摘要未命中只说明该抽取口径下无对应类，不能据此认定宿主已无旧原生弹幕实现，也不能认定功能消失；若真机仍存在未被 kotlin 家族覆盖的弹幕渲染路径，则针对该家族的净化 Hook 只能覆盖新路径。+4 条调用边可能是新增消费方、调用重排，也可能是被 Hook 入口被绕过，静态计数无法区分。反例/替代解释：legacy 也可能是历史命名，在更早版本已被并入 kotlin 家族；或族抽取按固定包前缀，此版因包迁移未命中；服务端下发的弹幕样式开关在无结构变化时静态不可见。本单元未读到 danmaku 类级样本，也未读 DanmakuPurifyFeatureInstaller / DanmakuPurifyPolicy；definitions 与 actual_invoke_edges 单位不同，不可相除推导覆盖率，跨家族 Moss 消费者（含未归类调用者如 KotlinMossChannel）未登记。
反例与替代解释：若完整检索确认无任何旧弹幕实现、且真机弹幕全部经 kotlin 家族路径且过滤生效，则本条收敛为抽取口径问题；若 +4 边来自与净化无关的新功能，则不构成适配风险；若真机出现未过滤弹幕，需先定位其实际渲染路径所属家族，再判断是否为新增适配点候选，不预先假定为 legacy。
建议：以完整包命名空间检索宿主是否仍有旧弹幕视图与协议消费类，替代仅看摘要计数；对 danmaku_kotlin 中含 Compose 签名的类与新增调用边的目标类做签名级 target↔baseline 对比，确认是否新增消费入口；读取 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy，登记定位锚点与未命中兜底行为；真机开启净化后分别观测普通与特殊弹幕、横竖屏与宽屏布局，并采集 Hook 命中日志。在获得上述证据前维持两条路径 status 不变、runtime 记 unknown。
证据：E008, E000

### F011：story_native 指纹变化仅伴随 +1 类，需先排除重排/改名再谈样式变化
事实（E009）：story_native 目标 2065 类、39 个 Compose 方法、2212 条外部调用边（指纹 7514b75c…）；基线 2064 类、39 个 Compose 方法、2212 条外部调用边（指纹 a3d91b60…）。evidence 均为 static_invoke_observed，runtime_enabled 均为 unknown，module_coverage 均为 requires_installer_review。Compose 方法数与外部调用边数逐一相等，仅类数 +1，说明变化规模极小且未体现在调用边层面。推断：候选解释包括（a）新增 1 个类（枚举常量、状态机分支、序列化描述符或 Compose 注解合成类）；（b）R8 改名/DEX 重排使哈希变化而语义不变；（c）新增类确实承载了故事页新入口。三种解释在静态摘要层面不可区分，结构哈希变化本身不等于新样式。反例/替代解释：若该 +1 类落在 kntr 或 story 包之外（如全局工具类），则与故事页无关；若为 __…Kt$annotationImpl$ 一类合成类，则属编译噪声。源码引用边界：StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller、StoryActionIconsPolicy、PlayerStoryFreeDataPromotionAccess 与宿主具体类/方法的绑定关系本轮未读取核对（source_dirty=true，须按文件哈希追溯），因此不能断言 Hook 仍命中，也不能断言失配。
反例与替代解释：若类级差集显示新增类被故事数据流调用方引用且带新方法签名，则支持“新增分支/入口”推断；若差集为空或仅为改名映射，则推翻样式变化假设，改判为重排/混淆噪声；若真机故事页行为与 9.24.0 一致，同样推翻样式变化。
建议：先以 family_evidence 对 story_native 双侧做类清单与 method_bodies_sha256 差集，定位新增的 1 个类及其包名与调用方；若为合成类或改名对，结论改为重排/编译噪声，不投入样式排查。随后用 module_source 读取 StoryActionIconsPolicy、StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller 的定位常量，在目标 DEX 逐一核对存在性，并记录未命中时的兜底分支；最后真机在动态详情页对照 9.24.0 观察图标与净化行为，采集 FeatureInstallResult 与 Hook 命中日志。在运行时证据出现前维持 runtime_enabled=unknown。
证据：E009

### F012：mine 两条路径哈希变化但族规模不变，定位器与快照链命中率未知
事实（E010）：mine_native 目标/基线均为 205 类、6 个 Compose 方法、47 条外部调用边，指纹 370b0ccb…→0e57ba1e… 变化；mine_account_model 外部调用边 44 不变，类数 132→136，指纹 d3bff9ac…→c767be2b… 变化。两条路径 evidence 均为 static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review。推断：三类计数一致而哈希变化，变化只可能位于方法体、常量池或类名层面；mine_account_model 的 +4 类提示账号模型侧新增了少量类型。模块侧 MineComponentFilterFeatureInstaller、MineComponentSnapshotStore/QueryClient/HostBridge、HostMineReadingCard、MineVipFeatureInstaller 依赖具体类名、字段与构造签名，若发生改名或字段位置移动，定位可能失败；但本轮未读取这些源码（source_dirty=true，须按文件哈希追溯），是否存在短名枚举、后缀扫描或未命中兜底均未知，因此“静默降级”只是待验证的可能，不是已证事实。反例/替代解释：哈希变化也可能完全来自 DEX 重排或混淆池整体平移；新增 4 类也可能与会员/VIP 及组件快照无关（如序列化描述符或伴生对象），影响范围相应收缩。运行时未知：无任何证据表明 Hook 在真机生效，也无安装期日志。
反例与替代解释：若定位常量在目标 DEX 上全部命中且新增 4 类与会员/快照字段无关，则推翻失配推断；若类级差集显示 mine_native 变化类均为合成类或改名对，则改为重排结论；若真机我的页组件过滤与 VIP 卡片表现与基线一致，则判为无实质影响但仍保留安装器覆盖缺口。
建议：并行执行三项最小补证：一，对 mine_account_model 双侧做类清单差集，确认新增 4 类的包名与用途；二，读取 MineComponentFilterFeatureInstaller、MineVipFeatureInstaller、MineComponentSnapshot 的定位常量与未命中分支，逐一在目标 DEX 核对类/字段/构造签名是否存在，记录兜底策略；三，真机安装模块后采集安装期 FeatureInstallResult 与我的页组件快照读写日志、VIP 卡片显示，区分“定位失败”“定位成功但未生效”“无实质影响”。在上述完成前维持 runtime_enabled=unknown，不判适配结果。
证据：E010

## 重点项独立复核

同一模型以独立上下文复核；不代表人工审查或真机验收。

### 复核页面：comment
评论区五条登记路径（legacy_v2 495 类/730 边、native_legacy 46/128、native_next 4/13、native_exp3 11/18、compose 2192 类/187 compose 方法/1115 边）在目标与基线的证据值均为 static_invoke_observed，runtime_enabled 为 unknown，module_coverage 为 requires_installer_review，complete_coverage=false，因此五条路径都只能描述为“静态调用可观测”，不能写成通过或已适配，而草稿的总述里混入了首页/搜索段落的文字，需要在总报告合并时剔除。复核可确认的事实：legacy_v2、native_legacy、native_next、native_exp3 四族的类数与外部调用边数与基线逐项相同，只有 fingerprint 变化（例如 legacy_v2 89740a0f…→9e5e5982…，native_legacy be51bf86…→4efd56f2…，native_next 6232afcb…→57b30706…，native_exp3 7742903b…→def7739e…），这类一致计数下的哈希变化优先用混淆改名/DEX 重排/编译器差异解释，不能判为新样式；但计数一致不等于方法体未变，方法体是否变化本轮无 E 证据。comment_compose 是唯一有规模变动的族：2178→2192 类（+14）、1119→1115 外部边（-4）、compose 方法 187 不变；抽样中可见 CardReportAction$CommentCardAllClick$Pos 这类枚举与 __1278d91e…Kt$annotationImpl$androidx_compose_runtime_Composable$0 这类合成类，说明该族包含大量 Kotlin/Lint 合成产物，14 类增减是否为合成类或真实新增未定。协议侧 comment_java_moss 50 定义/50 边、comment_kotlin_moss 130 定义/25 边，单位不同，禁止相除；Kotlin 侧定义多、边少只能记为静态视图观察，不能推断缺失或失效；ReplyMoss/KReplyMoss 未登记，是否存在跨家族消费者为未知。模块侧：CommentClassicStyleLocator、CommentComposeViewAccess、CommentComposeCopyBridge、CommentReplyButtonCompose、CommentClassicStyleFeatureInstaller 等文件本轮均未被读取，故定位器候选集、兜底分支与安装条件一律记未知，不得从路径存在反推 Hook 覆盖。结论：两页均维持 installer_and_runtime_validation_required。
证据：E001, E011, E019

### 复核页面：dynamic
动态页三条路径（legacy 2012 类/53 compose 方法/1440 边、compose 907/133/450、opus 891/41/270）证据值均为 static_invoke_observed，runtime_enabled unknown，module_coverage requires_installer_review，complete_coverage=false。dynamic_legacy 与 dynamic_compose 的类数、compose 方法数、外部调用边数与基线完全相同，仅 fingerprint 变化（9d571e31…→fcce80bc…；64c46c3a…→0e7926c0…），属“哈希变、规模不变”的教科书情形：混淆改名、DEX 重排、编译器输出差异都能解释，不能当作新样式或适配回归；但也不能据此宣称方法体无变化，同名类方法体哈希本轮未比对。dynamic_opus 是唯一有规模增量的族：886→891 类（+5）、267→270 边（+3）、compose 方法 41 不变。复核确认方法体层面的实质差异存在：OpusDetailCardGoodsLinkSource 从 147c892e… 变为 d295908f…，CompositeExternalInterceptor$firstSnapshotFile$1 从 15ac667b… 变为 c40cdc38…，两者方法签名与字段布局未变（枚举仍为 GoodsCard/Paragraph 两项，协程状态机字段同构），说明变化在方法体/调用关系而非类骨架，不能升格为“新样式”。目标侧抽样还新增了 CompositeExternalInterceptor$handleAdClick$2、$handleAdShow$2 等协程子类，符合“新增 5 类可能为协程/内联编译产物”的反例；新增类具体清单未取得，归属未定。协议侧 dynamic_java_moss 134 定义/134 边、dynamic_kotlin_moss 382 定义/27 边，不可相除；DynamicMoss/OpusMoss/KOpusMoss/CampusMoss 等未登记，跨家族消费者存在与否为未知。DynamicPurifyFeatureInstaller、DynamicPurifyPolicy、DynamicTabsFeatureInstaller、KotlinDynamicMossWatch 源码本轮未读取，锚点、兜底与安装条件为未知。
证据：E002, E012, E013, E020, E021, E022

### 复核页面：home
首页登记两条并存路径：home_legacy 与 home_new_frame，两者 status（evidence 值）均为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，complete_coverage=false（E003）。home_legacy 目标 438 类/70 compose 方法/304 外部调用边，基线 437/65/298，指纹 24fa571d…→72090777…；E014 采样显示其仍为 Ltv/danmaku/bili/ui/main2/ 下的旧式结构（ToolbarCenterTextView 继承 AppCompatTextView、HomeTabReportPatchImpl 的 SuspendLambda、mineV2 序列化数据类），只能说明旧原生家族在 9.25.0 仍存在且有新增，不能推断具体落点仍匹配。home_new_frame 两侧计数完全相同（66/12/61），仅指纹 8cf4bfe7…→188bf995…（E003），这属于结构哈希变化而计数未变，重排/混淆池/编译器变化均可解释，预取样本未含该类族方法体，故差异归因仍未知。模块侧仅读到 HomeFrameListHook（E018，源码哈希 947bf3f7…，工作树 dirty）：它在全部构造器上以 ThreadLocal 深度计数只处理最外层，用 FilteredTabList 标记防止 copy() 回灌，并在全删光时原样放行；据此只能推断槽位字段类型与构造器形态敏感，未读 HomeFrameTabLocator 与各 Installer，故模块对该族的实际覆盖仍未知。平板/宽屏并存栈切换条件、服务端开关静态不可见，记为未知。
证据：E003, E014, E018

### 复核页面：search
搜索登记两条页面路径 search_native、search_compose 与两条 Moss 协议；四条路径 status 均为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，complete_coverage=false（E004）。search_native 目标 1138 类/1 compose 方法/4119 边，基线 1137/1/4109，指纹 3c9e1fd6…→251473f1…；本会话预取未提供该族类样本，新增类的包与职责未知。search_compose 类数 1553 持平、compose 方法 355→354、边 1119→1118，指纹 42f9d5e2…→f6134f0e…；E015 目标侧采样为 Lkntr/app/search/ 下 redux 匿名状态对象 a$h/a$j 与文件级合成 __…Kt（部分方法体为空 e3b0c442…、部分仅 annotationImpl 占位），说明这类合成类会随编译/混淆变化，缺少基线侧对照，故不能据计数小幅下降认定新样式或失效。协议层 Java 24 定义/23 边、Kotlin 52 定义/18 边两侧一致，定义数与调用边不可相除推覆盖率，运行时是否消费仍 unknown。模块侧读到 SearchHomeRecommendLocator（E017，哈希 1c569369…）：候选枚举限定 com.bilibili.search2.discover. 下的 a–z 短名、SearchDiscoverViewModel 与单/数字后缀嵌套类，并对泛型 List 参数、持有字段包名、DiscoveryCache 构造参数与 getValue/setValue 有硬性要求；SearchHomeRecommendFeatureInstaller（E016，哈希 fad6dad4…）按实际存在落点算分母，注册异常只记 search_home_register_* 并计数，整体定位失败则 Skipped。该定位链路对签名敏感、失败静默，但未读源码的搜索结果页/默认词路径覆盖仍未知，需真机日志与候选集复核。
证据：E004, E015, E016, E017

### 复核页面：detail
detail 页三条登记路径状态与静态矩阵逐字一致：detail_legacy=absent（两侧 0 类/0 Compose/0 边、指纹相同，只能说明冻结静态证据未采到，不能推断旧原生详情已下线）；detail_theseus_ugc 1590→1592 类、Compose 22→22、边 494→495，指纹 c918b85e…→8aef123b…；detail_theseus_united 3784→3785 类、62→62、3619→3621，指纹 dcae4c24…→da1ca48f…；两条均为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review。E005 的 limits 明确「每族两个类样本、每协议四个调用方样本」，抽样不足以穷尽实现，因此 +2 类、+1 边这类小幅增长与混淆改名、DEX 重排、编译器差异、重复包装层等替代解释同权，不能确认为新样式。协议侧 detail_java_moss 32→36 定义/30→32 边、detail_kotlin_moss 76→88 定义/34→38 边，定义数与调用边数单位不同，禁止相除推覆盖率，也尚未核对新增定义是否为生成态存根。模块侧 DetailModulePurify/DetailUnitedModulePurify/DetailUnitedPresentationPurify/DetailViewPurify 与 DetailAppPromotionFeatureInstaller、HomeVerticalDetailRouting 的定位器在新指纹下是否命中属未知：源码快照 working_tree_dirty=true（head 5422fad1，source_tree_sha256 37745f8f…），未提交改动需按文件哈希追溯，本轮未读取这些定位器源码，不能推断 Hook 覆盖。complete_coverage=false，服务端 A/B 与未归类调用者（HookEntry、VersionAdapter、KotlinMossChannel 等）未筛查，本页只能维持 installer_and_runtime_validation_required。
证据：E005, E011, E012, E013

### 复核页面：pgc
pgc 页两条路径：pgc_legacy 215 类/0 Compose/251 边、pgc_theseus 1579/70/733，目标与基线逐项相同（E006），仅指纹由 93a533f0…→dd4587c4…、bd9133f0…→3cef0ee8…，属典型「计数不变、哈希漂移」情形；最可能解释为混淆改名/DEX 重排/编译器差异，但方法体内部语义漂移同样无法排除，需逐类 method_bodies_sha256 对比才能定性。两族均 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，并存栈的切换条件（剧集/番剧类型、平板宽屏、服务端开关）静态不可见，记为未知。协议侧 pgc_player_moss 12 定义/3 边与 pgc_view_moss 14 定义/7 边两侧一致，未提供新消费者证据，也不支持「新样式已接入」。模块侧 PgcAutoActivityPopupFeatureInstaller/Policy/Locator 的定位方式（名称+参数类型还是方法体特征）本轮未读到源码，脏工作树未按文件哈希追溯，因此「改名导致落点为 0」与「钩子装上但语义失效」都只是待验证假设；且附带证据中没有 PGC 页的家族级抽样类清单，无法判断漂移是否集中在弹窗相关类。complete_coverage=false，本页维持 installer_and_runtime_validation_required，补证任务为逐类差分 + 真机安装日志 + 手机/宽屏两形态对照。
证据：E006

### 复核页面：player
已知状态：目标 9.25.0 的 player_java（858 类 / 0 Compose 方法 / 3119 外部调用边）与 player_kotlin（362 类 / 0 / 462 边）静态 evidence 均为 static_invoke_observed，runtime_enabled 均 unknown，module_coverage 均 requires_installer_review（E007）。与基线 9.24.0 相比：player_java 856→858 类、3102→3119 边、指纹 3d3ecb63…→1cc1b4c6…；player_kotlin 357→362 类但外部调用边 481→462（-19），指纹 96dbbad9…→983dd430…。两版协议层 player_java_moss（18 定义 / 2 边）与 player_kotlin_moss（34 定义 / 3 边）在目标与基线完全一致，说明本单元未观测到协议层结构漂移，变化限于家族类集合与调用边；definitions 与 actual_invoke_edges 不是同一单位，不能相除推导覆盖率、也不能据此判断跨家族消费者缺失。变化方向相反（java +19 边 / kotlin -19 边）只是计数事实，删除调用、上收到接口分发、实现迁移到 java 家族、R8 改名、DEX 重排、编译器内联都能解释，不能单独据此判定新样式或 Hook 失效。本单元未读到任何 player 家族类级样本（预取只给 summary），也未读取 PlayerBufferLocator / PlayerSpeedLocator / SponsorPlayerLocator / PlayerPopupPromotionLocator 等定位器的匹配逻辑与兜底分支，模块侧源码仅见候选索引（source_catalog_scope 为 candidate index），故具体命中点与失效点为未知。对模块的可能影响与验证方法见 F009 及各路径条目。
证据：E007, E000

### 复核页面：danmaku
已知状态：目标 9.25.0 的 danmaku_kotlin 为 static_invoke_observed（119 类 / 2 个 Compose 方法 / 114 条外部调用边），danmaku_legacy 两侧均为 absent（0 类 / 0 方法 / 0 边，指纹固定空值 4f53cda1…）；两路径 runtime_enabled 均 unknown，module_coverage 均 requires_installer_review（E008）。与基线相比，danmaku_kotlin 类数 119→119、Compose 方法 2→2 均持平，仅调用边 110→114（+4）与指纹 fe7668bb…→25c51467… 变化；danmaku_legacy 基线到目标均 absent，本身无变化。absent 表示本轮抽取口径未命中该家族，不等于宿主弹幕功能消失，也不能反推模块失效。协议层 danmaku_java_moss（22 定义 / 20 边）与 danmaku_kotlin_moss（46 定义 / 14 边）目标与基线完全一致，未见协议结构漂移；但 definitions 与 actual_invoke_edges 不可相除，不能推断跨家族消费者是否被穷尽，且打赏/播放器在线类 Moss（如 PlayerOnlineMoss、ListenerMoss）及未归类调用者（KotlinMossChannel 等）未在本单元读取。+4 条调用边可能是新增消费方，也可能是调用重排或被 Hook 入口被绕过，静态计数不能区分。本单元未读到任何 danmaku 家族类级样本，也未读取 DanmakuPurifyFeatureInstaller / DanmakuPurifyPolicy 的定位锚点与兜底分支，因此净化 Hook 的具体覆盖与失效点为未知；服务端下发的弹幕样式开关若无结构变化在静态层面不可见。验证方法见 F010 与路径条目。
证据：E008, E000

### 复核页面：story
故事页两条登记路径均只有受限预取证据（E009），fresh_refresh 为空，复核以 E009 双侧摘要为唯一依据。story_native：目标 2065 类/39 Compose 方法/2212 外部调用边（指纹 7514b75c…），基线 2064/39/2212（指纹 a3d91b60…），evidence=static_invoke_observed；类数 +1、调用边与 Compose 方法数完全一致，指纹变化仅能说明结构哈希变了，不能区分“新增 1 个类（枚举/状态分支/序列化描述符）”与 R8 改名/DEX 重排，更不能判为新样式或适配失败。story_kotlin：两侧均 0 类/0/0、指纹一致（4f53cda1…），evidence=absent；absent 只表示该静态族未命中，可能源于族名/包前缀口径未覆盖，也可能故事页 Kotlin 实现被归入 story_native，不能推断页面 Kotlin 栈消失。模块侧 StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller/Policy、PlayerStoryFreeDataPromotionAccess 的定位类与方法本轮未与目标 DEX 逐一比对，Hook 覆盖仍是未知；未登记协议中 StoryMoss/KStoryMoss、OpusMoss/KOpusMoss 是否存在故事页消费者无调用边证据。两路径 runtime_enabled=unknown、module_coverage=requires_installer_review，complete_coverage=false，不得宣称适配通过。
证据：E009

### 复核页面：mine
我的页两条登记路径复核依据为 E010 双侧预取摘要，fresh_refresh 为空。mine_native：两版均为 205 类/6 Compose 方法/47 外部调用边，指纹 370b0ccb…→0e57ba1e…，族规模三项计数完全相同，指纹差异只能落在方法体、类名或常量池层面，属方法体级改动/改名/重排候选，不能据此判为页面换代或失效。mine_account_model：目标 136 类/44 边（c767be2b…），基线 132 类/44 边（d3bff9ac…），调用边不变、类数 +4，说明新增 4 个类（数据类/枚举/伴生对象可能），但是否落在账号/VIP 模型、是否触及 MineVipFeatureInstaller 或 HostMineReadingCard 读取的字段，本轮无字段级证据，仍为未知。模块侧 MineComponentFilterFeatureInstaller、MineComponentSnapshot/Store/HostBridge/QueryClient/QueryContract、HostMineReadingCard、MineVipFeatureInstaller 的定位条件与兜底策略本轮未读取源码核对（source_dirty=true，Hook 覆盖只能按文件哈希追溯），故安装器命中与运行时生效均为未知。未登记协议 MineMoss/KMineMoss、FissionMoss、AccountInterfaceV1Moss 的存在不构成这两条路径的消费者证据。两路径 runtime_enabled=unknown、module_coverage=requires_installer_review，complete_coverage=false，不得判为通过。
证据：E010

- F001 / revised：复核确认核心事实成立：Opus 族 886→891 类、267→270 边、compose 方法 41 不变（E002/E020/E021/E022）；且方法体确实跨版本变化，OpusDetailCardGoodsLinkSource 由 147c892e…→d295908f…，新取证的基线侧(1E021)与目标侧(E022)同时还显示 CompositeExternalInterceptor$firstSnapshotFile$1 由 15ac667b…→c40cdc38…。但草稿的推断强度过大且与自证反例冲突：(1) 两个抽样类的方法签名、枚举项、协程状态机字段结构完全一致，属方法体/调用关系变化而骨架未变，按规则不能表述为新样式或入口迁移；(2) 目标侧抽样新增的 handleAdClick$2/handleAdShow$2 明确是协程状态机子类，支持“编译产物”这一替代解释，草稿却把该反例弱化；(3) 草稿称“若指向旧方法体可能仍能命中但语义已变或被绕过”，属于未读 DynamicPurifyPolicy/KotlinDynamicMossWatch 源码即推测 Hook 行为，应降为未知。修订为 static_evidence 级别但收敛断言，并明确持有未知。（E002, E012, E013, E020, E021, E022）
- F002 / revised：规模数据与基线一致（E001/E019 复核确认）；compose +14 类/-4 边亦确认。问题在表述：(1) 草稿把“四族仅指纹变化”写成结论性判断，同时又承认“无法静态排除方法体变化”，需明确为待比对而非已证；(2) 草稿用“消失 4 条外部边”作为事实陈述（原文建议“列出新增 14 类与消失 4 条外部边的来源”），但证据只给出净变化 -4，未提供消失/新增边的明细，属超出证据的措辞；(3) 关于 compose 族受“Lint/Kotlin 合成影响大”的判断只有抽样（Composable 注解实现类、枚举常量类）支撑，需标注为抽样观察而非族级结论。另外草稿在总述中混入了无关的首页/搜索页内容，须剔除。（E001, E011, E019）
- F003 / revised：计数事实成立（comment 50/50、130/25；dynamic 134/134、382/27），“定义数与调用边不可相除”成立，未登记协议清单（含 DynamicMoss/OpusMoss/KOpusMoss/CampusMoss/ReplyMoss/KReplyMoss）在预置 limitations 与 unregistered_protocols 中确凿。但草稿存在两处越界：(1) 该发现被归到 dynamic 页，却大量使用 comment 侧数字并推导“模块净化或回复桥接挂在协议层”的具体机制——KotlinMossReplyBridge/KotlinMossChannel 未被读取，属推测，需降为条件性假设；(2) 证据编号 E001/E002 只覆盖计数与登记缺失，无法支撑“跨越当前登记 UI 族”的调用方判断，需补充说明调用方归属尚未取证。保留其 needs_runtime 定位与待办，收敛断言。（E001, E002, E019, E020）
- F004 / retained：E017 的源码摘录确实展示 SearchHomeRecommendLocator 把候选限定在 com.bilibili.search2.discover. 下的 a–z 短名 + SearchDiscoverViewModel 与单/数字后缀嵌套类，并硬性要求 SQUARE="com.bilibili.search2.api.SearchSquareType"、单个 List 参数方法、类型名以 com.bilibili.search2.discover. 开头的持有字段；E016 展示 expected 分母按实际存在的 delivery/cache/refresh/state 计，注册异常只记 search_home_register_*，整体 locate 为 null 时返回 Skipped，均支持“失败静默、无用户可见报错”的断言。E004 确认 search_native 类数 1137→1138、边 4109→4119 的变化存在，草稿也正确限定为推断而非结论。未把计数增加当作已确认命中，符合证据边界。保留原级 candidate。（E004, E016, E017）
- F005 / needs_more_evidence：E003 支持 home_new_frame 两侧 66/12/61 完全相同而指纹 8cf4bfe7…→188bf995…；E018 确实显示 HomeFrameListHook 在全部构造器上以深度计数只处理最外层、用 FilteredTabList 防 copy() 回灌。但本会话拿到的 home 预取与 E014 均无 home_new_frame 的类样本或方法体哈希，草稿所谓“差异更可能来自重排”没有本会话可核对的据以支撑；该发现本身也自认需方法体差分，属于典型证据不足项，故降级为 needs_more_evidence 而非改判为已有静态证据。（E003, E018）
- F006 / revised：E003 支持 home_legacy 437/65/298→438/70/304，E014 采样支持其仍为 main2 下的 AppCompat 视图、SuspendLambda 与序列化数据类；E004 支持 search_native 1137/4109→1138/4119。但草稿标题写作“搜索匹配命名家族”并把 search_native 与首页同列为“基线结论不可直接沿用”，实际 search_native 归属搜索页而非首页，且其在 E004 中限定“class samples omitted”，本会话无任何 search_native 类样本，无法支撑“新增类可能进入 search2 候选”的具体表述。故修正归属与措辞，去掉未经读取的跨页推测，并注明 search_native 需搜索结果页单独补证。（E003, E004, E014）
- F007 / revised：核心事实成立且有 E006 直接支持：pgc_legacy 215/0/251、pgc_theseus 1579/70/733 两侧逐项相同，指纹分别 93a533f0…→dd4587c4…、bd9133f0…→3cef0ee8…，协议 12/3 与 14/7 两侧一致。但草稿存在几处需要收紧：(1) 提到「removed 1242、changed 6720」的资源计数属于整包资源变更，与代码指纹漂移无因果，作为替代解释不成立，应删除，避免把资源变化当作解释来源；(2) 草稿断言「若按名称+参数类型定位，改名与外层类重排会直接导致落点为 0」属未经读取 PgcAutoActivityPopupLocator 源码的推断，本轮未取得该文件内容，必须明确标为待读；(3) 附带证据中无 PGC 家族抽样类清单，不能暗示已知漂移集中在弹窗相关类；(4) level 保持 candidate（属推测性解释链而非已观测的确认样式），措辞统一为事实/推断/待真机验证三分。（E006）
- F008 / revised：E005 直接支持计数变化：ugc 1590→1592 类、494→495 边、Compose 22 不变；united 3784→3785 类、3619→3621 边、Compose 62 不变；detail_java_moss 32→36 定义、30→32 边，detail_kotlin_moss 76→88 定义、34→38 边。但草稿有两处必须修正：(1) 引用 E011/E012/E013 作为 detail 页证据不成立——E011 是 comment_compose target、E012/E013 是 dynamic_opus target/baseline，均与本发现无关，删除以免张冠李戴；(2) 草稿引用的「removed 1242/changed 6720」「detail_legacy absent」属其他单元/资源层数据，且 absent 论证在此处与主题无关，应剥离。另补上 E005 的 limits（每族两个类样本）作为抽样局限，明确 +2 类/+1 边的解释力有限，含糊表述「定位器命中率大概率不变」不得保留为结论，改为未知。level 保持 candidate。（E005）
- F009 / revised：E007 确实支持计数事实（player_java 856→858 类、3102→3119 边；player_kotlin 357→362 类、481→462 边；两版协议层 18/2 与 34/3 完全一致），但草稿把“两家族方向不一致”写得偏结构判断，且原 recommendation 中列出的定位器与 installer 源码本单元并未实际读取（预取仅有 summary，模块源码为候选索引）。修订保留方向不一致的事实与替代解释，明确源码未读、命中点未知，并把验证步骤收敛为可执行的补证任务；等级保持 needs_runtime。（E007, E000）
- F010 / revised：E008 支持 danmaku_legacy 两侧 absent、danmaku_kotlin 类数/Compose 方法持平而调用边 +4 的事实，以及 author 对 absent 的正确限定；但原 alternatives 中“若真机发现未过滤弹幕对应 legacy 路径”的表述暗示存在已确认的 legacy 路径，超出证据，且草稿称“未读到任何 danmaku 类级样本”与预取限制一致，故修订为明确未知并删去该假设性升级表述，同时补充协议层定义数与调用边不可相除、Moss 消费者未读的口径。等级保持 candidate。（E008, E000）
- F011 / revised：事实部分与 E009 一致：story_native 目标 2065 类/39 Compose/2212 边，基线 2064/39/2212，指纹 a3d91b60…→7514b75c…，evidence=static_invoke_observed、runtime_enabled=unknown。但草稿把 dynamic_opus 的 891/270 vs 886/267（E012/E013）用作“整版小范围演进”的旁证，属跨页族外推，与本单元 story 页归属无关，应删除，避免以其他页面的计数变化支撑本页结论。同时草稿的推断强度应按“仅 +1 类”下调：不能引导读者预期“样式换代”，需明确结构哈希变化本身不构成新样式证据（混淆改名/DEX 重排/新增枚举均可解释）。level 维持 candidate。补丁仅改写 analysis，保留页归属、证据编号不变。（E009）
- F012 / revised：事实与 E010 相符：mine_native 两版 205 类/6 Compose/47 边、指纹 370b0ccb…→0e57ba1e…；mine_account_model 132→136 类、44 边不变、指纹 d3bff9ac…→c767be2b…。但草稿在反例中引用“SearchHomeRecommendLocator 那种风格”的兜底实现作为推断依据，该文件（E016/E017）属搜索页，本轮并非为 mine 页读取，也未被引用为证据，属跨页不当类比，须改写为“是否存在短名/后缀枚举或存在性兜底本次未读取源码确认”。同时草稿断言“静默降级”属推测，应改为待验证条件。level 维持 needs_runtime（运行时与安装器覆盖均无证据）。（E010）

### 尚未解决的证据缺口

- [1] comment 四族（legacy_v2/native_legacy/native_next/native_exp3）同名类的 method_bodies_sha256 差集尚未取得，无法判定“仅指纹变化”；需逐类比对后补证，期间不得宣称无结构变化。
[2] comment_compose 净 +14 类 / -4 外部边的完整差集（新增类清单、消失类清单、边增删来源类、annotationImpl/__hashKt 合成类占比）尚未取得；不得把净 -4 描述为“4 条边消失”。
[3] dynamic_legacy 与 dynamic_compose 同名类方法体与调用边来源未做差分，其“规模持平”结论仅限计数层面，方法体是否变化未知。
- [4] dynamic_opus 新增 5 类的完整清单与父类归属未取得（已知抽样中出现 CompositeExternalInterceptor$handleAdClick$2/$handleAdShow$2 等续体类），无法区分编译产物与真实新增。
[5] 模块源码本轮未读取：CommentComposeViewAccess/CommentComposeCopyBridge/CommentReplyButtonCompose/CommentClassicStyleLocator/CommentClassicStyleFeatureInstaller/CommentLegacyCopyBridge/CommentNativeBindingCatalog/CommentNativeSupplementBridge、DynamicPurifyPolicy/DynamicPurifyFeatureInstaller/DynamicTabsFeatureInstaller/KotlinDynamicMossWatch/KotlinMossChannel/KotlinMossReplyBridge 的定位锚点、安装条件与未命中兜底全部为 unknown。
[6] 安装器/定位器在 comment 五族与 dynamic 三族未命中时的兜底路径（Skipped/静默失败/回退候选）未登记，module_coverage=requires_installer_review 尚未落实。
- [7] 是否存在跨家族共同协议消费者（ReplyMoss/KReplyMoss、DynamicMoss/OpusMoss/KOpusMoss/CampusMoss）未取得“协议→调用方→页面族”映射，暂不可判定对 comment/dynamic 的实际作用面。
[8] 两页全部 8 条路径 runtime_enabled 仍为 unknown；旧/新原生、Compose、Opus 在真机是否被服务端开关选中、平板/宽屏布局是否切换并存栈，均无运行证据。
[9] 源码快照工作树为 dirty（head 5422fad1，source_tree_sha256 37745f8f…），本轮引用文件均需按文件哈希追溯版本；不得据此推断未读文件的 Hook 覆盖。
- [10] 本单元 overview 中混入了首页/搜索页段落（home_legacy/home_new_frame/search_native/search_compose 及 SearchHomeRecommend*），与本单元 assigned_pages 不符，应由合并环节剔除或移交相应单元，避免越界结论。
[11] 本轮 review 仅完成静态证据审查，不等于适配验收；在完成上述补证与真机验证前，两页 status 应保持 installer_and_runtime_validation_required，complete_coverage 保持 false。
[12] home_new_frame 缺少两侧类级样本与方法体哈希：本会话 E003 仅有 66/12/61 计数与两个指纹，无法区分 DEX 重排/混淆池与方法体变化，需补做逐类 method_bodies_sha256 差分后再判样式归属
- [13] 未读 HomeFrameTabLocator 与 BottomBarFeatureInstaller（HomeTopBarFeatureInstaller 等）源码，home_new_frame 槽位的必填字段、回退候选与安装失败语义仍未知，无法断言 HomeFrameListHook 在 9.25.0 的覆盖范围
[14] search_native 在 E004 中被明确标注 class samples omitted，新增 1 类与 10 条调用边的包名、职责及是否落入 search2 discover 候选枚举范围均未知
[15] search_compose 缺少基线侧类样本，E015 仅目标侧；355→354 的 compose 方法与 1119→1118 的边变化是真实组合函数变更还是 R8 合成/annotationImpl 占位类波动未确认
- [16] search 两条 Moss 协议（Java 24/23、Kotlin 52/18）在模块源码中的消费者未逐一读取，协议层计数一致不等于运行时无新增调用边消费搜索路径
[17] 搜索结果页、历史与默认词路径的模块覆盖未读源码核对（E016 注释称与发现页解耦，但未读 SearchPurifyFeatureInstaller/SearchDefaultWordsCleaner），不能外推
[18] 四条路径 runtime_enabled 全部 unknown；平板/宽屏并存栈切换、服务端 A/B 开关与首页双路径启用条件静态不可见，均需真机日志与分组记录
- [19] 源码快照工作树 dirty（head 5422fad1、source_tree_sha256 37745f8f…），引用文件只能按 E016/E017/E018 给出的文件哈希追溯，未核对是否含未提交改动影响结论
[20] module_coverage=requires_installer_review 未被本轮消解：VersionAdapter/VersionAdapterContract 是否对 9250200 显式登记首页与搜索家族落点未读取
[21] detail/pgc 两页均无逐类 method_bodies_sha256 差集证据，无法区分「混淆改名/DEX 重排」与「方法体语义改动」，指纹漂移性质仍为未知。
- [22] E005/E006 为有界摘录（每族两个类样本、每协议四个调用方样本），未取得 detail_theseus_ugc/united 与 pgc_legacy/pgc_theseus 的类级清单，新增类/边的归属是未知。
[23] 本轮未读取 DetailModulePurifyPolicy、DetailUnitedModulePurifyPolicy、DetailUnitedPresentationPurifyPolicy、DetailViewPurifyPolicy、DetailAppPromotionFeatureInstaller、HomeVerticalDetailRouting、HostDetailSurfaces 源码，定位器候选名与未命中兜底均为未知；源码快照 working_tree_dirty，需按文件哈希追溯。
[24] 本轮未读取 PgcAutoActivityPopupLocator / PgcAutoActivityPopupPolicy / PgcAutoActivityPopupFeatureInstaller 源码，无法判断其定位条件及改名后的落点行为。
- [25] detail_kotlin_moss 定义 76→88 的 12 个新增定义是否为生成态存根未核实，协议扩张是否对应真实调用边未知。
[26] detail 与 pgc 所有路径 runtime_enabled=unknown，无任何真机 HookEntry/installer 日志，不得宣称适配通过或 Hook 生效；两页维持 installer_and_runtime_validation_required。
[27] detail_legacy 两侧 absent，是否只是采样缺失未知，需真机经历史堆栈/deeplink 验证旧原生详情是否仍可达。
- [28] pgc 并存栈切换条件（剧集/番剧类型、平板宽屏、服务端开关）静态不可见，宽屏形态下的路径切分未知。
[29] 未归类调用者（HookEntry、VersionAdapter、KotlinMossChannel、ReplyTopology 等）对 detail/pgc 的消费未筛查，可能存在跨家族消费者。
[30] unregistered_protocols 中的 ViewMoss/KViewMoss/LegacyViewMoss 与 PGC 相关协议未纳入登记，是否存在新的 view 侧消费者未知。
- [31] player 两家族均未做类级方法体对比：仅有两族 summary（E007），无法区分实现迁移与混淆/DEX 重排导致的计数变化。
[32] 未读取 PlayerSpeedLocator / PlayerBufferLocator / SponsorPlayerLocator / PlayerPopupPromotionLocator 的候选匹配规则与未命中兜底分支，播放器 Hook 锚点覆盖未知。
[33] 未读取 PlayerBufferFeatureInstaller / PlayerSpeedFeatureInstaller / SponsorPlayerBindings / PlayerCapabilityAccess 的安装条件，缺类或歧义时是 Skipped 还是静默失败未知。
- [34] player_java +19 边与 player_kotlin -19 边是否为同一实现迁移的两端，未通过类集合差分验证。
[35] src 快照工作树为 dirty（head 5422fad1、source_tree_sha256 37745f8f…），player/danmaku 相关模块文件未按哈希逐一追溯本轮未提交改动。
[36] 未读取 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy，净化定位锚点与失败兜底行为未知。
- [37] danmaku_legacy 的 absent 未用完整包命名空间检索复核，旧原生弹幕实现是否存在仍是未知，不能当作已移除。
[38] danmaku_kotlin +4 调用边与指纹变化的具体归属类未做类级差分，是否为新增消费入口未知。
[39] 两页 MOSS 协议虽在两侧一致，但协议定义数与实际调用边数不可相除；未登记协议（如 playerunite PlayerMoss/KPlayerMoss、live DanmuMoss 等）及未归类调用者的跨家族消费关系未核查。
- [40] 两页均无真机证据：installer locate 结果与 Hook 回调触发情况未知，服务端下发样式开关在静态层面不可见。
[41] 平板/宽屏与横竖屏形态下播放器与弹幕路径的并存栈切换条件未读到，记为未知。
[42] 本轮仅复核 player/danmaku 两页与 F009/F010；其余登记页面的结论需由各自单元独立复核。
- [43] story_native 新增的 1 个类未定位：需双侧类清单差集与 method_bodies_sha256 比对，判断是合成类/改名对还是真实新入口。
[44] story_kotlin 的 absent 未证实口径：需复核族名与包前缀定义，确认是归类未命中还是故事页确无独立 Kotlin 族。
[45] StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller、StoryActionIconsPolicy、PlayerStoryFreeDataPromotionAccess 的定位常量与兜底分支未读源码，Hook 覆盖仍未知。
- [46] mine_account_model 新增 4 类归属未知：需差集确认包名及是否涉及账号/VIP 模型字段。
[47] MineComponentFilterFeatureInstaller、MineComponentSnapshot 链、MineVipFeatureInstaller、HostMineReadingCard 的定位条件与未命中兜底未核对，安装器命中率未知。
[48] 未登记协议 StoryMoss/KStoryMoss、OpusMoss/KOpusMoss、MineMoss/KMineMoss、FissionMoss、AccountInterfaceV1Moss 是否存在跨家族消费者，无调用边证据。
- [49] 故事页与我的页均无真机 FeatureInstallResult 与 Hook 命中日志，runtime_enabled 保持 unknown。
[50] 宽屏/平板配置下两页多路径切分条件与服务端开关未验证，静态不可见部分记录为未知。
[51] 源码快照工作树为 dirty（head 5422fad1、source_tree_sha256 37745f8f…），本轮引用到的文件需按文件哈希追溯并记录版本，未清理工作树。

## 下一步

- [1] 对 comment_legacy_v2/native_legacy/native_next/native_exp3 四族同名类做 method_bodies_sha256 差分，确认是否仅指纹变化
[2] 对 comment_compose 新增 14 类做类集合差分，判断是否为合成/annotationImpl 噪声
[3] 对 dynamic_legacy 与 dynamic_compose 同名类方法体与调用边来源做差分，证伪“完全无变化”
[4] 对 dynamic_opus 新增 5 类与 OpusDetail 状态机做逐方法差分，定位方法体变化点
[5] 读取 CommentComposeViewAccess/CommentComposeCopyBridge/CommentReplyButtonCompose 源码（按文件哈希追溯脏工作树），确认定位方式
- [6] 读取 DynamicPurifyPolicy/DynamicPurifyFeatureInstaller/KotlinDynamicMossWatch 源码，确认锚点与兜底
[7] 核实 CommentClassicStyleLocator 与 CommentNativeBindingCatalog 是否依赖发生变化的类或方法体
[8] 将 DynamicMoss/OpusMoss/KOpusMoss/CampusMoss/ReplyMoss/KReplyMoss 纳入未登记协议候选，检索调用方页面归属
[9] 真机分别在旧版与 Compose 评论区验证复制、净化、回复按钮，记录 Hook 命中日志
[10] 真机在动态页与 Opus 详情页验证净化与 Tab 配置，记录服务端开关与实际下发样式
- [11] 确认安装器/定位器在各族的兜底路径（未命中时的回退策略）是否覆盖全部五族/三族
[12] 后续复核阶段重新抽样并核对本轮结论，保持 runtime 状态为 unknown 直至有真机证据
[13] 以家庭工具对 home_new_frame、search_compose 两侧做逐类方法体哈希差分，区分 DEX 重排/合成类与真实结构变化
[14] 在目标 APK 中重读 com.bilibili.search2.api.SearchSquareType 与 search2.discover 包类清单，核对 SearchHomeRecommendLocator 的候选集与泛型要求
[15] 真机安装模块后采集 search_home_recommend_status、search_home_register_*、search_home_missing_anchor 日志，确认搜索发现页定位结果与 partial 分母
- [16] 真机分别在平板/宽屏与手机配置下验证首页 home_new_frame 槽位定位与 HomeFrameTabLocator 回退路径
[17] 核对 VersionAdapter / VersionAdapterContract 是否对 9250200 显式登记首页与搜索家族落点，记录未覆盖分支
[18] 对 search_native 新增类做包名与职责归类，确认是否落入 search2 候选枚举范围
[19] 补充读取 HomeFrameTabLocator 与 BottomBarFeatureInstaller 源码，确认 tab/bottom 槽位必须字段与兜底逻辑
[20] 在冻结源码范围内确认是否存在服务端开关控制的首页并存栈切换条件，未读到则记为未知
- [21] 复核工作树未提交修改涉及的文件哈希，确保引用文件与报告结论对应的版本一致
[22] 对 pgc_legacy 与 pgc_theseus 做逐类 class 名与 method_bodies_sha256 差分，区分改名集合与方法体变更集合（E006）
[23] 对 detail_theseus_ugc / detail_theseus_united 列差新增类，确认是否位于 view/purify/装配包，并核对新增调用边的实际调用方
[24] 抽查 detail_kotlin_moss 新增定义是否为生成态存根，明确协议扩张是否对应真实调用边
[25] 真机进入 UGC 详情、united 详情与 PGC 剧集页，抓取 HookEntry 安装日志，确认 DetailModulePurify/DetailUnitedPresentationPurify/PgcAutoActivityPopup 定位落点是否全量 installed
- [26] 在真机上验证 detail_legacy 是否仍可到达（历史堆栈/deeplink），确认 absent 是否为采样缺失
[27] 在手机与平板宽屏两种形态下分别进入详情与 PGC 页，观察是否存在服务端开关驱动的并存栈切换
[28] 按文件哈希追溯 module_source 脏工作树中 Detail*/PgcAutoActivityPopup*/HomeVerticalDetailRouting 相关文件的未提交改动
[29] 对未归类调用者（HookEntry、VersionAdapter、KotlinMossChannel、ReplyTopology 等）做一次面向 detail/pgc 页的消费者筛查
[30] 对 player_java/player_kotlin 各抽 3–5 个典型类做方法签名级 target↔baseline 对比，确认类数与调用边变化是真实迁移还是混淆/DEX 重排。
- [31] 读取 PlayerSpeedLocator、PlayerBufferLocator、SponsorPlayerLocator、PlayerPopupPromotionLocator 的候选名匹配与兜底分支，逐条登记其覆盖的 player 家族锚点。
[32] 读取 PlayerBufferFeatureInstaller、PlayerSpeedFeatureInstaller、SponsorPlayerBindings 的安装条件与失败结果，确认在缺类或歧义时是 Skipped 还是静默失败。
[33] 读取 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy，登记其定位的弹幕类与方法锚点及未命中时的兜底行为。
[34] 以完整包命名空间检索宿主是否仍有旧原生弹幕实现（danmaku_legacy），不依赖摘要计数下结论。
[35] 对 danmaku_kotlin 中含 Compose 签名的类与新增调用边的目标类做签名级对比，判断是否新增消费入口。
- [36] 核对 player/danmaku 两页 MOSS 协议在模块源码中的消费者，确认协议层无变化时是否存在跨家族调用边未被登记。
[37] 真机 9.25.0 挂载模块，采集 player 与 danmaku 各 installer 的 locate 成功/失败日志及 Hook 回调触发记录。
[38] 真机分别验证普通弹幕与特殊弹幕在净化开启后的过滤效果，覆盖竖屏/横屏与宽屏布局。
[39] 确认服务端下发的播放/弹幕样式开关是否影响页面，静态不可见部分单独记为待运行时验证。
[40] 复核源码快照为 dirty 工作树（head 5422fad1、source_tree_sha256 37745f8f…），按文件哈希追溯本次引用的改动，不清理工作树。
- [41] 在完成上述补证前，维持两页 status 为 installer_and_runtime_validation_required，不宣称适配通过。
[42] story_native：对目标与基线的类清单与 method_bodies_sha256 做类级差集，定位唯一的 +1 类并确认调用方
[43] story_kotlin：复核族名/包前缀口径，确认 absent 是归类问题还是真实无 Kotlin 实现
[44] story：按 StoryActionIconsPolicy / StoryPurifyFeatureInstaller 的定位条件在目标 DEX 逐一核对存在性
[45] mine_native：类级差集锁定方法体变化类，判断是否触及组件过滤与快照字段
- [46] mine_account_model：差集确认新增 4 类所属包，核对 MineVipFeatureInstaller 与 HostMineReadingCard 读取的字段
[47] 未登记协议：确认 StoryMoss/KStoryMoss、OpusMoss/KOpusMoss、MineMoss/KMineMoss 是否存在跨家族调用边消费故事页/我的页
[48] 真机：故事页与我的页各做一次基线/目标对照，记录安装器 FeatureInstallResult 与 Hook 日志
[49] 宽屏/平板：在两页分别验证多路径并存栈在宽屏下的切分条件是否改变
[50] 服务端开关：记录 A/B 分组，说明无结构变化时静态不可见的局限
- [51] 证据缺口：源码快照工作树 dirty，需按文件哈希记录本轮引用的源码版本，不建议清理工作树