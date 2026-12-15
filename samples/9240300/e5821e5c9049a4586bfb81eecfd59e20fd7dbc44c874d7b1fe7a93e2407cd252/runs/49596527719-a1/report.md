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
| search_compose | 1553 | 355 | 1119 | static_invoke_observed |
| search_native | 1137 | 1 | 4109 | static_invoke_observed |
| story_kotlin | 0 | 0 | 0 | absent |
| story_native | 2064 | 39 | 2212 | static_invoke_observed |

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

{'added': 0, 'removed': 0, 'changed': 1}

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

本单元审计 comment（评论区）与 dynamic（动态页）两个登记页面，比较目标包 tv.danmaku.bili 9.24.0（versionCode 9240300，sha256 e5821e…）与基线 9240200。两页共 8 条登记路径全部为 static_invoke_observed：静态存在调用边，但 runtime_enabled 均为 unknown，module_coverage 均为 requires_installer_review。评论页 5 条路径（legacy_v2 495 类/730 边、native_legacy 46/128、native_next 4/13、native_exp3 11/18、compose 2178 类/187 Compose 方法/1119 边），协议 java_moss 定义 50/调用边 50、kotlin_moss 定义 130/仅 25 边；动态页 3 条路径（legacy 2012/53/1440、compose 907/133/450、opus 886/41/267），协议 java_moss 134/134、kotlin_moss 382/27。8 个家族结构哈希全部变化，但类数、Compose 方法数、外部调用边数与基线完全一致，因此变化更可能来自混淆改名、DEX 重排或编译产物差异，而非新样式；服务端 A/B 视觉变体静态不可见，complete_coverage=false。源码快照为 dirty 工作树冻结证据（repository_head 5422fad，tree sha 37745f8f…），未经安装器与真机验证，不能宣称适配通过。

本单元仅覆盖 9.24.0(9240300) 相对 9.24.0(9240200) 的首页(home)与搜索(search)两个登记页面、四条登记路径。E003/E004 显示四条路径的类数、Compose 方法数、外部调用边数几乎不变（home_legacy 437/65/298 与 home_new_frame 66/12/61 两侧完全一致；search_native 1137/1/4109 一致；search_compose 1553/355 中调用边 1119 对 1118，仅差 1），但全部指纹变化，仅 search_compose 的调用边数有微小差异。因此当前可见证据更支持“DEX 重排/混淆改名/编译器差异”，而不是新样式出现，但无法仅凭指纹排除真实结构变化。模块侧已确认 home 新框架列表过滤挂在数据类构造器上（E017），搜索首页推荐定位器依赖 discover/state 包短名与 SearchSquareType 泛型列表（E018），这两点对宿主改名/重排敏感。所有路径 runtime_enabled 与 module_coverage 均为未知，未声明适配通过。源码快照为脏工作树（E000），按文件哈希追溯。

本单元覆盖 detail（视频详情）与 pgc（番剧/影视）两页，比较 9.24.0(9240300) 与 9240200 两个同版本号构建。事实层面：detail_legacy 两侧均为 absent（无 legacy 详情家族类），详情仅存在 theseus_ugc（1590 类/22 Compose 方法/494 外部调用边）与 theseus_united（3784 类/62/3619）两条静态调用家族；pgc 存在 legacy（215 类/0/251）与 theseus（1579 类/70/733）两条家族。三个有类的家族中 ugc/united/pgc_legacy/pgc_theseus 的类数、Compose 方法数、外部调用边数与基线完全一致，仅 fingerprint 变化，说明结构哈希变化更可能来自 DEX 重排/方法体重编译而非新增样式；但同名计数相等不能排除方法体内部调用目标改变，需要按调用边逐条复核。所有路径 runtime_enabled 与 module_coverage 均为 unknown/requires_installer_review，协议 detail_java_moss、detail_kotlin_moss、pgc_player_moss、pgc_view_moss 的 definition 与 actual_invoke_edges 也两侧相同，仍未证明模块 Hook 在真机生效。本报告不宣称任何页面“适配通过”。

本单元审计 tv.danmaku.bili 9.24.0(9240300) 相对 9240200 的 player 与 danmaku 两页。两版同名义版本 9.24.0、同签名证书，size 仅差约 4KB；资源 added/removed 为 0、changed 1，说明差异集中在小范围资源与 DEX 重排/混淆改名级别，而非新增页面。player 家族两版类数完全一致（java 856 / kotlin 357），外部调用边数也一致（3102 / 481），compose_methods 均为 0，仅结构指纹变动（E007）；danmaku_kotlin 类数与边数不变（119 / 2 / 110，E008），danmaku_legacy 两版均为 absent（0 类）。协议层 player_java_moss 18 定义/2 边、player_kotlin_moss 34 定义/3 边、danmaku_java_moss 22 定义/20 边、danmaku_kotlin_moss 46 定义/14 边，两版计数一致。结论：结构哈希变化不足以证明新样式，最可能是混淆改名/DEX 重排；但静态调用存在不等于真机路径启用，模块安装器定位与运行时生效均未验证，complete_coverage=false，不能宣称适配通过。源码快照工作树 dirty，模块侧结论按文件哈希追溯。

本单元覆盖 story（story_native / story_kotlin）与 mine（mine_native / mine_account_model）四个登记路径。目标 9.24.0（9240300）相对基线 9240200：story_native 由 2063 类 / 39 个 Compose 方法 / 2207 条外部调用边变为 2064 / 39 / 2212，指纹 a3d91b60…，仍为 static_invoke_observed；story_kotlin 两侧均为空（指纹 4f53cda1…，absent）。mine_native 与 mine_account_model 的类数、Compose 方法与外部调用边计数两侧完全一致（205/6/47 与 132/0/44），但指纹分别由 69a76f28…、5b58a6cf… 变为 370b0ccb…、d3bff9ac…，说明结构哈希变化而规模不变。四条路径 runtime_enabled 均为 unknown、module_coverage 均为 requires_installer_review，无已登记协议被这两个页面消费。所有路径的状态均按静态矩阵原样登记，不表示适配通过；源码快照 working_tree_dirty=true，源码结论按冻结工作树追溯。证据缺口：无运行期开关、无安装器命中日志、无真机截图。

## 各页面评估

### comment

评论页五条并存路径在 9240300 中均为静态调用可见：legacy_v2（495 类、730 条外部调用边）、native_legacy（46 类、128 边）、native_next（4 类、13 边）、native_exp3（11 类、18 边）、compose（2178 类、187 个 Compose 方法、1119 边）。与基线 9240200 逐项对比，五个家族类数、Compose 方法数、外部调用边数完全一致，只有结构哈希变更（如 compose f6b0b581… 对 f0bfd399…，legacy_v2 89740a0f… 对 cb13e954…），说明这是一次同规模、同形状的产物变化，优先怀疑混淆改名、DEX 重排或编译单元调整，而不是新增样式。协议侧 java_moss 定义 50 条且调用边 50 条，kotlin_moss 定义 130 条但实际调用边仅 25 条，说明 Kotlin MOSS 大量定义在本快照中未被观察到跨家族消费者，可能被服务端开关或分流条件包裹，静态不可判定。深挖 class 抽样显示 compose 家族内部成员跨度大，既包含语义枚举（CardReportAction$CommentCardAllClick$Pos，58 字段）也包含大量空壳与 Compose annotation 桩类（__1278d91e…Kt 方法体哈希为空串），因此 187 个 Compose 方法与 1119 条调用边不等于模块实际 Hook 覆盖。模块侧源码包含 CommentClassicStyleLocator、CommentComposePurifyBridge、CommentNativeBindingCatalog、CommentLegacyCopyBridge 与 CommentKotlinPurifier 等安装器/定位器，其名称解析是否仍匹配本轮混淆后的类名未验证，属于 requires_installer_review 的核心缺口。运行时启用状态未知，无法确认哪条路径在真机实际渲染。

证据：E000, E001, E011

#### 路径：comment_legacy_v2

- 状态：static_invoke_observed
- 变化：类数 495、外部调用边 730 与基线完全一致，仅结构哈希由 cb13e954… 变为 89740a0f…。
- 可能影响：经典 v2 评论样式若为当前启用栈，定位器按类名/方法签名绑定时可能因改名失配，导致净化或复制功能静默不生效；也可能完全无影响。
- 验证：在模块侧 CommentClassicStyleLocator 解析点打日志，真机进入视频评论区，比对解析到的类名/方法与本轮反编译的 legacy_v2 类名；同时确认该路径是否被默认样式选用。
- 证据：E001, E011

#### 路径：comment_native_legacy

- 状态：static_invoke_observed
- 变化：46 类、128 条外部调用边与基线一致，仅结构哈希 3b8f842d… → be51bf86…。
- 可能影响：原生旧版评论卡片的绑定目录（CommentNativeBindingCatalog）可能因成员序或名称变化而部分失配；无证据表明功能消失。
- 验证：用 CommentNativeBindingCatalog 的候选表逐项对照本轮 native_legacy 类与方法清单，记录未命中项；真机触发原生评论列表观察绑定日志。
- 证据：E001

#### 路径：comment_native_next

- 状态：static_invoke_observed
- 变化：仅 4 类、13 条边，规模与基线一致，结构哈希 1a62c0bd… → 6232afcb…。
- 可能影响：样本极小，任何单类改名都会整体翻转哈希，不能据此判断新样式；对模块的影响取决于该路径是否被安装器登记。
- 验证：完整读取该家族 4 个类的反编译结果确认是否为真正样式实现或仅为壳层；核对安装器是否有对应分支。
- 证据：E001

#### 路径：comment_native_exp3

- 状态：static_invoke_observed
- 变化：11 类、18 条边与基线一致，结构哈希 9ab6ed4f… → 7742903b…。
- 可能影响：实验分支 exp3 可能受服务端开关控制，静态调用存在不证明真机启用；若启用了未被模块识别的新实现，净化/复制可能失效。
- 验证：抓取评论接口返回中的样式选择字段，确认 exp3 是否被下发；在开关打开与关闭两种状态下分别观察模块日志。
- 证据：E001

#### 路径：comment_compose

- 状态：static_invoke_observed
- 变化：2178 类、187 个 Compose 方法、1119 条边均与基线相同，但结构哈希 f0bfd399… → f6b0b581…；抽样可见大量空壳与 Compose annotation 桩类。
- 可能影响：CommentComposePurifyBridge / CommentComposeViewAccess 若依赖具体 Composable 方法名或顺序解析，改名后可能定位失败；也可能仅是无害重排。
- 验证：对 compose 家族按方法签名批量比对基线与目标差异清单，取非空方法体差异项逐个复核；真机在 Compose 评论区观察净化与复制桥日志。
- 证据：E001, E011

### dynamic

动态页三条路径在 9240300 中均为静态调用可见：legacy（2012 类、53 个 Compose 方法、1440 条外部调用边）、compose（907 类、133 个 Compose 方法、450 边）、opus（886 类、41 个 Compose 方法、267 边）。与基线相比三项计数完全一致，只有结构哈希变化（legacy 24b8fc17… → 9d571e31…，compose 8bfa2ff4… → 64c46c3a…，opus ca19d304… → 19519fbb…），再次指向同量级产物扰动。深挖抽样显示名为 dynamic_legacy 的家族内部实际大量混入 Compose 内容，例如 OpusBottomComposeKt$DetailBottomLikeItem$1$1$2（SuspendLambda，含 PressGestureScope 手势）与 DyPlayerProgressTextWidget（AppCompatTextView 原生控件），说明该家族是混合栈而非单一旧版实现，家族命名与真实渲染技术并不一一对应；同时部分类为 <clinit>/getter 型枚举（a$c 含 OpusArticleSortType 字段），对 Hook 无实际意义。协议侧 dynamic_java_moss 定义 134 条且调用边 134 条，dynamic_kotlin_moss 定义 382 条而调用边仅 27 条，且 registry 中 app/dynamic/v1/DynamicMoss、app/dynamic/v2/KOpusMoss、OpusMoss 等协议均被列为 unregistered_protocol，意味着 Kotlin MOSS 主链路没有登记的跨家族消费者证据，模块的 KotlinDynamicMossWatch 是否覆盖这些通道属未知。DynamicPurifyFeatureInstaller / DynamicTabsFeatureInstaller 的定位与兜底路径未在本轮冻结源码中逐行核实，运行时启用状态未知，平板/宽屏分支与服务端开关条件未读，不能宣称适配通过。

证据：E000, E002, E012

#### 路径：dynamic_legacy

- 状态：static_invoke_observed
- 变化：2012 类、53 个 Compose 方法、1440 条边与基线相同，结构哈希 24b8fc17… → 9d571e31…。
- 可能影响：该家族实为混合栈，抽样包含 OpusBottomComposeKt 手势协程与原生 DyPlayerProgressTextWidget；若模块按家族整体挂钩，改名可能导致部分绑定失配，但无证据表明页面功能消失。
- 验证：列出该家族中方法体非空且被模块定位器引用的类，与基线做逐类差异比对；真机在关注动态列表观察净化与视频标签功能日志。
- 证据：E002, E012

#### 路径：dynamic_compose

- 状态：static_invoke_observed
- 变化：907 类、133 个 Compose 方法、450 条边与基线一致，结构哈希 8bfa2ff4… → 64c46c3a…。
- 可能影响：Compose 动态流若由服务端 A/B 分流，静态结构不变而实际样式切换属不可见风险；模块侧 Compose 定位若按方法名可能失效。
- 验证：核对 DynamicPurifyPolicy 中 Compose 判定条件与服务端开关字段；在开/关两种实验组下分别抓日志确认命中。
- 证据：E002

#### 路径：dynamic_opus

- 状态：static_invoke_observed
- 变化：886 类、41 个 Compose 方法、267 条边与基线一致，结构哈希 ca19d304… → 19519fbb…。
- 可能影响：Opus 图文/长文卡片与 OpusBottom 手势相关类可能因改名影响模块对 Opus 动态的识别与过滤；同时 KOpusMoss/OpusMoss 协议未登记，协议侧消费者证据缺失。
- 验证：将 opus 家族类清单与模块动态策略引用表对照，统计未命中项；采样 Opus 动态页确认渲染路径与模块日志是否同时出现。
- 证据：E002

### home

首页两条登记路径：home_legacy（tv.danmaku.bili.ui.main2 等，437 类/65 Compose 方法/298 外部调用边）与 home_new_frame（tv.danmaku.bili.khome，66 类/12 Compose 方法/61 外部调用边）。较基线 9240200，两侧的类数、Compose 方法数、外部调用边数完全相同，只有结构指纹不同（E003）。这更像 DEX 重排/方法体重编译导致的哈希漂移，而不是新页面样式；但指纹变化本身不能证明实现等价，仍需方法级比对。home_legacy 样本含 StartupFragmentV2、HomeTabReportPatchImpl 与 mineV2 配置类（E013），均未出现新的列表/标签承载类型；home_new_frame 样本集中在 tv.danmaku.bili.khome.vm.HomeFrameViewModel 及其协程/Flow 内部类（E015），未看到新的框架入口类。模块侧 HomeFrameListHook 依赖数据类字段槽位（slot.field）读取 tab/bottom 列表并按全部构造器挂点、以深度计数只在最外层处理（E017），若该版本字段类型或构造器形态变化会静默不生效——模块当前只把空结果放行，不做兜底报错。两条路径均为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，未验证真机启用。

证据：E003, E013, E015, E017

#### 路径：home_legacy

- 状态：static_invoke_observed
- 变化：与基线相比类数 437、Compose 方法 65、外部调用边 298 均未变化，仅结构指纹由 17ae0ecc… 变为 24fa571d…（E003）；抽样类为 StartupFragmentV2、HomeTabReportPatchImpl、mineV2 RedDotColorInfo 等既有组件，未见新增样式类（E013）。
- 可能影响：首页旧框架的标签过滤、样式 Hook 若按类名/方法体哈希定位可能命中漂移；按数据字段定位的 HomeFrameListHook 若字段槽位不变则可继续使用，但调用边未变不能证明运行时启用。
- 验证：对 9240200 与 9240300 的同名抽样本做方法体哈希逐一比对，区分“仅 body 重编译”与“方法签名/字段变化”；再在真机安装模块，抓 HomeFrameListHook 的 onScan/onApplied 回调与列表过滤前后的数量，确认是否挂上。
- 证据：E003, E013, E017

#### 路径：home_new_frame

- 状态：static_invoke_observed
- 变化：类数 66、Compose 方法 12、外部调用边 61 与基线一致，指纹由 39d36391… 变为 8cf4bfe7…（E003）；样本集中在 HomeFrameViewModel 的 dispatchAction 与 Flow map 内部类，未见新框架功能类（E015）。
- 可能影响：新首页框架的 tab/bottom 数据类构造器过滤边界（E017）是本路径的主要挂点；结构不变时可以认为候选仍在，但是否命中、字段是否仍为 List 类型未知，失败时会静默跳过过滤。
- 验证：对新框架数据类（tab/bottom 承载类）做构造器与字段签名对比；真机开启隐藏项后检查底部 tab/首页 tab 是否被过滤且勾选面板可回显已隐藏条目（对应 FilteredTabList 标记逻辑），同时记录 onApplied 的 before/after 计数。
- 证据：E003, E015, E017

### search

搜索两条登记路径：search_native（com.bilibili.search2 等，1137 类/1 Compose 方法/4109 外部调用边）与 search_compose（kntr.app.search 等，1553 类/355 Compose 方法/外部调用边 1119 对基线 1118，唯一有数量差异的路径）。协议侧 search_java_moss（24 定义/23 实际调用边）与 search_kotlin_moss（52 定义/18 实际调用边）两侧计数一致。search_native 样本主要是 BaseSearchItem 系列 DTO 的构造/拷贝方法（E016），说明该家族里存在从 polymer.app.search v1 协议对象到本地模型的大量映射代码，协议字段变化会直接反映到这些映射方法里；但当前样本未见方法签名变化。search_compose 样本含 kntr.app.search 的 Composable 注解实现、SearchNarrowText 字号枚举与带 compact/medium/expanded 的 UiOrientationConfig（E014），提示该家族已登记平板/宽屏多布局维度，宽屏分支是否被模块覆盖属未知。模块侧 SearchHomeRecommendLocator 通过 ('a'..'z') 短名枚举 discover 与 main.data 包，并要求 SearchSquareType 泛型列表的唯一匹配，命中不唯一即返回 null（E018），对 R8 改名与新增候选高度敏感。

证据：E004, E014, E016, E018

#### 路径：search_native

- 状态：static_invoke_observed
- 变化：类数 1137、Compose 方法 1、外部调用边 4109 与基线完全一致，仅指纹由 f1d6f0d9… 变为 3c9e1fd6…（E004）；协议 search_java_moss 24/23、search_kotlin_moss 52/18 两侧不变。
- 可能影响：搜索原生卡片/净化 Hook 的定位点若在 BaseSearchItem 映射层，签名不变时可继续使用；但蛋白映射是否被模块消费未读全，不能据此声称覆盖。
- 验证：比对 BaseSearchItem 及其子类映射方法的签名与字段差异；真机在搜索页启用净化与推荐清理，记录是否有 Hook 命中日志与页面渲染是否异常；核对 java_moss 23 条实际调用边的调用方类是否在模块定位器名单内。
- 证据：E004, E016, E018

#### 路径：search_compose

- 状态：static_invoke_observed
- 变化：类数 1553、Compose 方法 355 与基线一致，但外部调用边由 1118 增至 1119（唯一数量变化），指纹由 51af0ec2… 变为 42f9d5e2…（E004）；样本可见带 compact/medium/expanded 的 UiOrientationConfig 与字号枚举，但为不同类的抽样，不能据此断定为新增宽屏样式（E014）。
- 可能影响：多一条调用边可能是新增/迁移的调用者，也可能是重构引起；若该边落在搜索首页推荐投递链路上，Locator 的单匹配判定可能因新增候选而返回 null，导致推荐清理不生效（E018）。
- 验证：定位新增的那一条外部调用边及其两端类/方法，确认是否属于 kntr.app.search 的 discover 投递或状态类；真机分别以竖屏与平板/宽屏进入搜索页，检查 SearchHomeRecommendFeatureInstaller 的结果（delivery/state 是否为 null、deliveryCandidateCount 是否大于 1）。
- 证据：E004, E014, E018

### detail

详情页登记三条路径：detail_legacy 目标侧与基线侧均为 absent（classes=0、compose_methods=0、external_invoke_edges=0，fingerprint 为同一空集合哈希），即该构建中不存在被归入 legacy 详情家族的类，静态层面看不到旧原生详情栈的登记证据；但这属于“未观察到”，不等于旧原生详情功能消失，也不能据此判定模块的 legacy 分支无需处理——可能是该类被并入 theseus 家族、被混淆改名或分组规则未命中。detail_theseus_ugc 与 detail_theseus_united 两侧均为 static_invoke_observed，类数（1590/3784）、Compose 方法数（22/62）、外部调用边数（494/3619）与基线逐项相等，仅 fingerprint（c918b85e…→…，dcae4c24…→…）变化；结构哈希变化而规模完全不变，最可能解释是 DEX 重排、方法体指令重编译或混淆改名，而非新样式上线。Java Moss（32 定义/30 实际调用边）与 Kotlin Moss（76/34）两侧也完全相同，说明跨家族共同协议的调用面未增减。但“边数相等”不能排除同一条边换了调用目标/签名，也不能证明模块解析点仍能定位到这些类。module_coverage 全为 requires_installer_review，runtime_enabled 全为 unknown：模块源码中包含 DetailViewPurifyFeatureInstaller、DetailUnitedModulePurifyFeatureInstaller、DetailUnitedPresentationPurifyFeatureInstaller、DetailAppPromotionFeatureInstaller、HomeVerticalDetailFeatureInstaller 等多个详情相关安装器与策略类，但本单元未读取其定位条件与版本适配分支，因此无法断言其对上述两条家族仍覆盖。结论：结构有变化、规模无变化，属待真机与安装器复核状态。

证据：E005, E011, E012, E014, E017, E018

#### 路径：detail_legacy

- 状态：absent
- 变化：目标侧与基线侧均为 absent，classes/compose_methods/external_invoke_edges 全为 0，fingerprint 为同一值 4f53cda1…（空集合哈希），无变化。
- 可能影响：静态矩阵下该路径没有可定位的类，模块中面向 legacy 详情的 Hook 点可能无类可挂；但也可能是该类被并入 theseus 家族或分组未命中，不能推断旧原生详情功能消失。对模块的可能影响未知。
- 验证：用 family_evidence 分别对目标与基线重读 detail_legacy 两侧完整类清单，确认是否真的零类；再在 decompile_class 中按详情页常见类名（如视频详情 Activity/Fragment 与净化相关 View）检索，判断是否存在未归类到 legacy 的旧原生实现；最后在真机进入详情页，观察模块详情净化安装器是否记录到定位成功/失败日志。
- 证据：E005

#### 路径：detail_theseus_ugc

- 状态：static_invoke_observed
- 变化：类数 1590、Compose 方法 22、外部调用边 494 两侧逐项相等；fingerprint 由 ebbb0025… 变为 c918b85e…，属仅哈希变化。
- 可能影响：规模不变的结构哈希变化更可能是 DEX 重排/重编译而非新样式；但同数量不代表同目标，若调用边指向的宿主类被改名，模块按名字定位的 UGC 详情 Hook 可能失配，导致详情页 UGC 模块净化或推广拦截不生效（未知，需安装器复核）。
- 验证：用 family_evidence 对 side=baseline 与 side=target 分别重读 detail_theseus_ugc，逐个比对 class 名与 method_bodies_sha256，区分“仅方法体哈希变”与“类/方法名变”；再读 DetailModulePurifyFeatureInstaller/DetailModulePurifyPolicy 与 DetailViewPurifyFeatureInstaller 的定位与兜底分支，在真机进入 UGC 详情页记录命中/未命中日志。
- 证据：E005, E011

#### 路径：detail_theseus_united

- 状态：static_invoke_observed
- 变化：类数 3784、Compose 方法 62、外部调用边 3619 两侧相等；fingerprint 由 183d472f… 变为 dcae4c24…，仅哈希变化；detail_java_moss（32/30）与 detail_kotlin_moss（76/34）两侧同样无变化。
- 可能影响：united 详情栈规模未变，但存在跨家族共同协议（Java/Kotlin Moss）消费者；若 united 侧调用边目标名称改变，DetailUnitedModulePurify 与 DetailUnitedPresentationPurify 的定位器可能落到兜底路径，表现为净化不完全或误拦（推断，未经源码与真机验证）。
- 验证：用 family_evidence 与 protocol_evidence 对 united 家族与 detail_java_moss/detail_kotlin_moss 做两侧逐条调用边对比，确认边目标签名是否变化；阅读 DetailUnitedModulePurifyFeatureInstaller/Policy 与 DetailUnitedPresentationPurifyInstaller/Policy 的版本判定与兜底逻辑；真机在 united 详情页（含平板/宽屏与不同入口）验证模块各净化项是否生效。
- 证据：E005

### pgc

PGC 页登记两条路径，且与详情页不同：pgc_legacy 在目标侧并非 absent，而是 static_invoke_observed（215 类、0 Compose 方法、251 外部调用边），说明本构建仍存在旧原生 PGC 栈的静态调用；pgc_theseus 同样 static_invoke_observed（1579 类、70 Compose 方法、733 外部调用边）。两路径的类数、Compose 方法数与外部调用边数与基线逐项相等，仅 fingerprint 变化（pgc_legacy 536babf6…→93a533f0…，pgc_theseus 4be6fc88…→bd9133f0…），与详情页呈现同一模式：规模恒定、结构哈希变动，优先考虑混淆改名/DEX 重排/编译差异而非新样式。协议 pgc_player_moss（12 定义/3 实际调用边）与 pgc_view_moss（14/7）两侧相同，调用面未增减；但定义数远大于实际调用边数，说明多数 Moss 方法在该静态视图内未观察到调用者，其中可能包含未归类调用者或服务端开关路径，不能据此认为协议已全部被覆盖。模块侧源码中有 PgcAutoActivityPopupFeatureInstaller 与 PgcAutoActivityPopupPolicy、PgcAutoActivityPopupLocator，但本单元未读取其定位规则与版本分支，module_coverage 仍为 requires_installer_review、runtime_enabled 为 unknown，因此不能断言自动活动弹窗拦截在 legacy 与 theseus 两条并存栈上都生效，也不能判断两者切换条件（入口类型、服务端开关、平板/宽屏）下的行为差异。整体结论：并存双栈未消失，结构变化待安装器与真机复核。

证据：E006, E017, E018

#### 路径：pgc_legacy

- 状态：static_invoke_observed
- 变化：目标与基线均为 static_invoke_observed；类数 215、Compose 方法 0、外部调用边 251 两侧相等，fingerprint 由 536babf6… 变为 93a533f0…，仅哈希层面变化。
- 可能影响：旧原生 PGC 栈仍存在并发起静态调用，与 theseus 栈并存；若模块只覆盖其一，未覆盖路径上的活动弹窗或模块净化在部分 PGC 入口可能失效（推断，需要安装器复核与真机验证）。
- 验证：用 family_evidence 两侧重读 pgc_legacy 全类并比对 class 名与方法体哈希；读 PgcAutoActivityPopupLocator/PgcAutoActivityPopupInstaller 的类定位条件与未命中兜底，确认是否同时覆盖 legacy 与 theseus；真机分别从 PGC 旧入口与新入口打开番剧页，观察弹窗拦截日志。
- 证据：E006

#### 路径：pgc_theseus

- 状态：static_invoke_observed
- 变化：类数 1579、Compose 方法 70、外部调用边 733 两侧相等；fingerprint 由 4be6fc88… 变为 bd9133f0…，仅哈希变化；pgc_player_moss（12/3）与 pgc_view_moss（14/7）两侧也无增减。
- 可能影响：theseus PGC 栈规模未变但结构哈希变动，若定位依赖精确类名/方法体特征，模块可能在目标构建上落到兜底或未命中，影响 PGC 页净化与播放器相关处理（未知）。协议定义数明显多于观测调用边，仍存在未解析的消费者。
- 验证：用 family_evidence 与 protocol_evidence 对 pgc_theseus 及 pgc_view_moss/pgc_player_moss 做两侧逐条对比，确认调用边目标签名是否改变；补读 PGC 相关 FeatureInstaller/Policy 的版本判定分支；真机在 theseus PGC 页（含平板/宽屏）验证模块功能并对齐服务端开关差异。
- 证据：E006

### player

播放器页登记两条路径：player_java（856 类、compose_methods 0、外部调用边 3102）与 player_kotlin（357 类、compose_methods 0、外部调用边 481），两路径 evidence 均为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review（E007）。与基线 9240200 对比，类数、compose 方法数、外部调用边数三项完全逐字相同，唯一变化是指纹（java ddb163f0… → 3d3ecb63…；kotlin 89bf4c41… → 96dbbad9…），changes 也仅登记 structure_or_call_path_changed。计数不变而指纹变动，符合方法体字节/DEX 重排/常量池次序或混淆改名导致的哈希漂移，无法据此认定出现新播放器样式；反例是若存在宿主侧新增小类并同步删除小类，计数也可能打平，需按类名级 diff 才能排除。模块侧播放器适配面很宽（PlayerSpeedLocator/PlayerSpeedSessionLocator、PlayerCapabilityAccess、PlayerBufferLocator、SponsorPlayerLocator/Bindings/Sessions、PlayerPopupPromotionLocator、PlayerEndPageRecommendLocator 等，均为候选文件清单，未逐文件读取），这些定位器均依赖类名/方法签名反射解析，若指纹变化源于改名，定位器可能定位失败并静默降级，但本单元未读取任何定位器源码，故该影响为待验证推断而非事实。协议层 player_java_moss 18 定义仅 2 条实际调用边、player_kotlin_moss 34 定义仅 3 条边，定义数与边数不是同一单位，不能换算覆盖率；边数少只说明静态可达调用有限，实际协议消费者可能走接口分派未解析。已知缺口：compose_methods=0 仅表示该家族抽样口径下未识别 Compose 方法，不能断定播放器无 Compose 实现；平板/宽屏、服务端开关、AB 分支静态均未见证据，保持未知。

证据：E007, E000

#### 路径：player_java

- 状态：static_invoke_observed
- 变化：类数 856、compose 方法 0、外部调用边 3102 与基线逐项相同，仅指纹由 ddb163f0a2f33abad65e4644a92ebe3e5c0f046501b4ec1a7d9b7b9ca9278f61 变为 3d3ecb630a77917637cacb10ae85f1ff6a7de10191fe88c8557e5eabddc7d513；changes 登记 structure_or_call_path_changed。
- 可能影响：结构哈希变化若源于混淆改名或 DEX 重排，按类名/方法签名解析的 Java 播放器定位器（速度、缓冲、能力、赞助商绑定等）可能在安装期解析失败并退回兜底；由于两版计数一致，暂不能认定出现新播放器样式，也不能认定定位器必然失效。
- 验证：对 9240200 与 9240300 做类名级与方法签名级 diff（而非仅指纹对比），确认变化是改名、重排还是真实签名变更；随后在真机 9.24.0 安装模块，抓取安装器定位日志，确认 Java 播放器各定位点是否命中及是否使用时兜底路径。
- 证据：E007, E000

#### 路径：player_kotlin

- 状态：static_invoke_observed
- 变化：类数 357、compose 方法 0、外部调用边 481 与基线逐项相同，仅指纹由 89bf4c41a2b66777ac228ed5ae8ec7ebb583d28ff2907040f37323f348873be1 变为 96dbbad95be0728192c75b00bf0b44727f20513c6736efe0db88ecfd5aaf73a4。
- 可能影响：调用图规模不变而指纹变动，更支持编译产物层面重排；若 Kotlin 侧存在同名方法体改动或协程/内联类改写，Kotlin 播放器定位器与 session 绑定可能取得不同签名，导致 Hook 挂载点偏移，但当前证据不足以确认。
- 验证：对 Kotlin 家族做类名与方法签名级 diff，重点比对 PlayerSpeedSessionLocator、SponsorPlayerSessions 目标签名；真机启用模块后验证速度会话与赞助商片段绑定是否正常触发，并对照关闭模块时的宿主基线行为。
- 证据：E007, E000

### danmaku

弹幕页登记两条路径：danmaku_legacy 在目标版与基线均为 classes=0、compose_methods=0、外部调用边 0、evidence=absent，指纹为空集固定值 4f53cda1…，即该家族在本抽检口径下两版都不存在（E008）；absent 不等于页面功能消失，只表示该已登记家族未被检出，可能是改名迁移到别处或检出规则未覆盖，需显式保留未知。danmaku_kotlin 为 119 类、compose_methods 2、外部调用边 110，与基线逐项相同，仅指纹由 e8be75585a710ff1a00bb363e435834ab682a315132e0ae0b42ca0652b9bbf28 变为 fe7668bbda1f8199071f1f5c76a552c0f80e9760467fd98a8925f3e39c11c4ec，evidence 仍为 static_invoke_observed。changes 只登记 danmaku_kotlin 的 structure_or_call_path_changed。由于类数与调用边数均未变化，本次变化更像是 DEX 重排/混淆改名，而非新增弹幕实现样式；但也不能排除内部替换同名方法导致的迁移。协议层 danmaku_java_moss 22 定义/20 实际调用边、danmaku_kotlin_moss 46 定义/14 边，两版一致；定义数与边数不同单位，禁止相除推覆盖率，且边数少可能因接口分派未被解析。模块侧涉及弹幕的候选文件为 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy（均在候选索引中，本单元未读取源码），故无法判断净化功能挂载点是否随此变化偏移，也不得推测其 Hook 覆盖。真机运行启用状态、平板/宽屏布局与服务端下发的弹幕样式候选均无证据。

证据：E008, E000

#### 路径：danmaku_legacy

- 状态：absent
- 变化：目标版与基线均为 0 类、0 compose 方法、0 外部调用边，指纹恒为空集值 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945，两版无差异。
- 可能影响：该登记家族在本口径下不可见，模块中针对旧原生弹幕家族的任何定位/Hook 在本版与基线都没有静态落点；但这仅表示该家族名称下未检出实现，不能推断弹幕功能被移除或模块相关功能失效。
- 验证：用完整类清单检索旧弹幕家族特征（包名/父类/回调接口）在 9240300 中是否改以其他名字存在；若存在则补登记为新命名路径，若确无则记录该家族在本宿主已迁出；真机对比开启/关闭模块弹幕净化效果。
- 证据：E008, E000

#### 路径：danmaku_kotlin

- 状态：static_invoke_observed
- 变化：类数 119、compose 方法 2、外部调用边 110 与基线逐项相同，仅指纹由 e8be75585a710ff1a00bb363e435834ab682a315132e0ae0b42ca0652b9bbf28 变为 fe7668bbda1f8199071f1f5c76a552c0f80e9760467fd98a8925f3e39c11c4ec；changes 将结构或调用路径变化标记为需复核。
- 可能影响：调用图规模不变，倾向编译产物重排而非新弹幕样式；若 Kotlin 弹幕净化相关方法签名或内部结构改写，DanmakuPurify 的挂载点可能偏移，但本单元未读取该模块源码，属待验证推断。
- 验证：对 danmaku_kotlin 做类名与方法签名级 diff，定位指纹变化的实际来源；读取 DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 的解析点，逐一对齐目标版签名；真机验证净化规则在弹幕开关、平板/宽屏布局下是否生效并观察是否有异常回退。
- 证据：E008, E000

### story

story 页面登记两条路径。story_native 目标侧 2064 类、39 个 Compose 方法、2212 条外部调用边，指纹 a3d91b60fa1d2ade6f099d8fcf60d2255ab4af244f38dc203fdcd8206b807496，证据 static_invoke_observed；基线为 2063 / 39 / 2207、指纹 f5ec74d8…。变化量级很小（+1 类、+5 条调用边、Compose 方法数不变），更像单点新增或混淆重排，而非整体样式换代。story_kotlin 两侧均为 0 类 0 Compose 方法 0 调用边、指纹 4f53cda1…，evidence 为 absent；这不能推出故事/Kotlin 实现已被移除，只能说明该家族口径下当前没有可静态观测的类，可能对应家族归类未覆盖或实现并在别的家族里，需要补证。模块侧存在 StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller/Policy 与 PlayerStoryFreeDataPromotionAccess 等源码入口，但其 Hook 是否在 9240300 真机命中未知，不能由静态调用存在推导生效。两条路径 runtime_enabled 都是 unknown，module_coverage 都是 requires_installer_review，因此本页结论为 installer_and_runtime_validation_required。

证据：E009, E000

#### 路径：story_native

- 状态：static_invoke_observed
- 变化：类数 2063→2064、外部调用边 2207→2212、Compose 方法维持 39，指纹由 f5ec74d8… 变为 a3d91b60…，属小幅度结构变动，具体是新增类还是 R8/DEX 重排未判定。
- 可能影响：仅 +1 类/+5 边的增量不足以说明故事页样式或协议有实质变化；但指纹变化意味着按旧结构名定位的 Hook 锚点存在漂移风险，需对照 VersionAdapter 与安装器实际候选。
- 验证：以相同 family_evidence 参数分别对 target/baseline 拉取 story_native 全类清单做类名与 method_bodies_sha256 差分，确认新增类调用方；再在真机日志核验 StoryPurifyFeatureInstaller 与 StoryActionIconsFeatureInstaller 的安装/命中记录。
- 证据：E009

#### 路径：story_kotlin

- 状态：absent
- 变化：目标与基线两侧均为 0 类、0 Compose 方法、0 外部调用边，指纹一致为 4f53cda1…，无新增可观测结构。
- 可能影响：absent 不等于页面功能消失；该家族在静态口径下无可 Hook 边界，若宿主确有 Kotlin 故事实现，相关功能可能落在未登记家族，模块在此路径上不产生作用。
- 验证：核对故事页实际 Activity/Fragment 及其 Kotlin 类所属家族归属，确认是否存在被归入 comment_compose 或 dynamic_legacy 的消费者；必要时补充 family 映射后重跑差分。
- 证据：E009

### mine

mine 页面登记两条路径。mine_native 目标 205 类、6 个 Compose 方法、47 条外部调用边，指纹 370b0ccbf181d98fbc6e9e77cb88df944f396bc8d227f7364bf71509feeca180；基线同为 205/6/47，指纹 69a76f28…。mine_account_model 目标 132 类、0 Compose 方法、44 条调用边，指纹 d3bff9ac0538b08277993f3a61a0c8d29ab231c97566772205ad968b5373530a；基线同为 132/0/44，指纹 5b58a6cf…。两条路径计数完全不变而指纹改变，最可能的解释是混淆改名、DEX 重排或编译器产物变化，而不是新增页面样式；但由于指纹为整体结构哈希，也不能排除少量方法体级修改被计数掩盖。mine_native 保留 6 个 Compose 方法，说明原生入口中仍有 Compose 承载，不能当作纯 View 页面处理。模块侧 MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller 与 runtime 下 MineComponentSnapshotQueryClient/Store/HostBridge 构成安装器—快照—查询链路，结构哈希变化可能影响其字段/构造器定位与快照键匹配。全部路径 runtime_enabled=unknown，module_coverage=requires_installer_review，故本页状态仍为 installer_and_runtime_validation_required。

证据：E010, E000

#### 路径：mine_native

- 状态：static_invoke_observed
- 变化：类数 205、Compose 方法 6、外部调用边 47 与基线完全一致，仅指纹 69a76f28… → 370b0ccb… 变化，规模不变。
- 可能影响：计数不变提示为混淆/重排类变化；若确为方法体或字段名变化，MineComponentFilterFeatureInstaller 的反射定位与快照字段读取可能静默失配，导致我的页组件过滤不生效。
- 验证：对 target/baseline 分别取 mine_native 类样本的 method_bodies_sha256 与字段签名做逐项比对，区分改名与实现改动；真机抓取 MineComponentSnapshotStore 写入与查询日志，确认快照链路是否命中。
- 证据：E010

#### 路径：mine_account_model

- 状态：static_invoke_observed
- 变化：类数 132、Compose 方法 0、调用边 44 与基线一致，指纹 5b58a6cf… → d3bff9ac… 变化，无 Compose 承载。
- 可能影响：账户模型路径无 Compose 方法，属数据/视图模型层；结构哈希变化可能影响 MineVipFeatureInstaller 所依赖的模型字段访问，进而影响会员等展示信息的干预结果。
- 验证：比对两侧账户模型类的字段表与方法体哈希，确认是否存在字段增删改；用模块源码中 MineVipFeatureInstaller 的字段定位名逐一在目标类表中核对是否存在。
- 证据：E010

### F001：八个登记家族结构哈希全变但计数全同，复核样本显示至少局部为成员改名与方法体重编译而非新样式
事实：目标 9240300 与基线 9240200 的 8 个家族（comment 五族、dynamic 三族）类数、Compose 方法数、外部调用边数逐项完全一致，仅 fingerprint 改变（E001/E002，复核 E019/E020）。复核时按同参重读两侧类样本：comment_compose 中 Lkntr/common/comment/card/action/CardReportAction$CommentCardAllClick$Pos; 两侧字段名与方法签名完全相同，仅 method_bodies_sha256 由 3d687c3a… 变为 71ca4ad3…，route 包 __1278d91e…Kt 与 __c11d9e92…Kt 两侧均为 0 方法空壳（E011 目标 / E021 基线）；dynamic_legacy 中 DyPlayerProgressTextWidget$a 的目标侧字段名 a 与基线 b 不同，方法签名不变而方法体哈希 d8aed307… 变为 898d574d…（E012 目标 / E022 基线）。推断：这证明本轮差异至少包含 R8 成员改名与方法体级重编译，而不是新增样式；但样本仅覆盖极少数类，不能外推到全部 8 个家族的 8 千余类。反例/替代解释：若全量类名单差集中出现新的 Composable 方法或新协议消费者，则仍可能是样式候选；反之若差集仅顺序/常量池变化即为纯产物扰动。此外按字段名（如 a/b）绑定的模块代码会因成员重命名失配。下一步：对每家族导出两侧类名+方法签名+字段名集合的差集，非空差集才升级为样式候选或定位器失配清单。
反例与替代解释：若全量差集中类名与签名集合为零差异且仅常量池/顺序变化，则判定为纯产物扰动，模块不受影响；若差集出现新 Composable 方法或新请求消费者，则推翻“非新样式”的推断。
建议：不要因计数一致就假定模块无需调整；先产出 8 个家族的类名/字段名/方法签名全量差集，把成员重命名命中项与模块定位器中引用的字段名逐个对照，再决定是否调整匹配规则。
证据：E001, E002, E011, E012, E019, E020, E021, E022

### F002：comment_kotlin_moss 与 dynamic_kotlin_moss 大量定义缺少实际调用边，Kotlin 通道覆盖未知
事实：comment_kotlin_moss 定义 130 条但实际调用边仅 25 条，dynamic_kotlin_moss 定义 382 条而调用边仅 27 条；同时 unregistered_protocols 含 main/community/reply/v2/KReplyMoss、app/dynamic/v1/DynamicMoss、app/dynamic/v2/KOpusMoss、OpusMoss 等。推断：Kotlin MOSS 定义多为生成桩，真实消费者或被服务端开关、协程分发包裹，静态调用边无法证明运行时被触发；模块的 CommentKotlinPurifier 与 KotlinDynamicMossWatch 是否覆盖这些通道无法从静态证据判定。反例/替代解释：调用边统计可能因接口派发未解析而低估（seed 明示不解析 interface dispatch），实际调用可能多于 25/27 条。下一步：在模块 KotlinMossChannel 解析点加计数日志，真机滚动评论区与动态页后核对是否命中。
反例与替代解释：若真机日志显示 KReplyMoss/KOpusMoss 实际被调用而模块无命中，则说明存在未覆盖通道；若日志为空则当前缺口不构成实际影响。
建议：将两条 Kotlin MOSS 通道登记为 needs_runtime，采集真机命中计数后再评估是否需要新增协议映射；不要用定义数除以调用边数推断覆盖率。
证据：E001, E002, E011

### F003：dynamic_legacy 为混合栈且样本出现字段级改名，家族名与渲染技术不对应，按家族整体统计会失真
事实：目标侧 dynamic_legacy 样本包含 OpusBottomComposeKt$DetailBottomLikeItem$1$1$2（SuspendLambda，invoke 参数含 PressGestureScope 手势）、DyPlayerProgressTextWidget（AppCompatTextView 子类，onPlayerProgressChange/InlinePanel 相关）与仅含 OpusArticleSortType 字段的 a$c（E012）；基线侧同类样本中 DyPlayerProgressTextWidget$a 的持有字段名为 b，目标侧变为 a，方法签名与 run() 保留而方法体哈希由 d8aed307… 变为 898d574d…（E022 对 E012）。两项家族计数与 Compose 方法数仍与基线一致，仅 fingerprint 从 24b8fc17… 变为 9d571e31…（E002/E020）。推断：该家族同时容纳 Compose 手势层、原生 View 层与样板数据类，若模块按家族边界统计或批量 Hook，会统计到非渲染样板、并按旧字段名（b）读取而失配；但这依赖安装器实际挂载方式，本轮未读 DynamicPurifyFeatureInstaller 挂载点选择逻辑。反例/替代解释：家族划分若按模块/包路径而非技术栈，混合属设计意图；若安装器本就按具体类与签名白名单匹配，字段改名风险仍成立但可被兜底覆盖。下一步：读取安装器挂载点选择与字段引用，对照目标侧字段名，并在真机关注动态页记录实际命中的类与字段读取结果。
反例与替代解释：若安装器按具体类与签名白名单挂载且字段访问有反射兜底，混合栈与字段改名均不构成实际影响；若存在家族级批量匹配或硬编码字段名，则风险成立。
建议：在报告与后续工单标注 dynamic_legacy 为混合栈，并把字段级改名（b→a 等）列入定位器字段名对照清单；不要用家族级类数/边数衡量覆盖，改用具体类与签名的命中清单。
证据：E002, E012, E020, E022

### F004：搜索首页推荐定位器对 R8 短名枚举与单匹配的要求，遇到候选歧义会静默失效
事实：SearchHomeRecommendLocator.locate 以 DISCOVER + 'a'..'z' 与 STATE + 'a'..'z' 枚举宿主类，并用 callbacks.singleOrNull()/states.singleOrNull() 要求唯一匹配，同时要求 com.bilibili.search2.api.SearchSquareType 泛型 List 字段与构造器形状（E018）。search_compose 的外部调用边在 9240300 比基线多 1 条（1119 vs 1118），search_native 计数一致但指纹变化（E004）。推断：如果新增的那条边引入了额外投递候选或改变了嵌套类后缀分布，singleOrNull 会返回 null，模块只会退化到“无定位”，不会报错也不会上报异常，表现为推荐清理在部分设备静默不生效。反例：该新增边也可能只是编译产物重排、完全不在 discover/state 候选集内，此时定位结果不变；指纹变化也可能与样式无关。
反例与替代解释：若新增调用边位于与搜索首页推荐无关的类（例如 UI 辅助或埋点），或真机日志显示 deliveryCandidateCount==1 且 delivery/state 非空，则本推断被推翻；若 SearchSquareType 泛型签名在 9240300 中发生变化，则是另一条独立失效路径。
建议：先用静态差异定位那 1 条新增调用边的两端方法与所属类；若落在 com.bilibili.search2.discover/main.data 命名空间，再在真机以 deliveryCandidateCount 输出确认是否出现 >1 的歧义；考虑为 locate 增加候选诊断日志（只读审计建议，不改运行时行为）。
证据：E004, E018, E014

### F005：首页新旧框架两条路径结构计数不变、指纹全变，尚未做方法体级比对区分重编译与真实改动
事实：home_legacy 437 类/65 Compose 方法/298 外部调用边、home_new_frame 66/12/61 在 9240300 与基线完全相同，只有指纹不同（E003）；抽样仍为 StartupFragmentV2、HomeTabReportPatchImpl、mineV2 RedDotColorInfo（E013）与 HomeFrameViewModel 的 dispatchAction/Flow 包装类（E015），未见新列表承载类型。模块侧 HomeFrameListHook 以 slot.field.get 读 List、按全部构造器挂点、深度计数只在最外层处理，取不到 List 或过滤结果为空时直接放行，不做兜底报错（E017）。推断：与指纹漂移最一致的解释是 DEX 重排/混淆改名/方法体重新编译，而非新样式；但计数不变不能排除字段类型或构造器形态的等价重构——若 tab/bottom 字段类型不再是 List，process 会在 slot.field.get 后即返回，过滤静默失效。过滤结果以 FilteredTabList 标记，宿主 copy() 传回时被识别并跳过，故 copy 本身不是失效原因。
反例与替代解释：若方法体哈希一致而仅类顺序不同，支持纯重排/重编译解释；若字段类型或构造器数量变化但 onApplied 仍被调用，则本影响被推翻；若 onApplied 从未触发且字段读取为空，则升级为具体失效。
建议：对 E013/E015 同名抽样本在基线/目标两侧做 method_bodies_sha256 与方法签名逐一比对，特别检查 tab/bottom 数据类字段类型与构造器数量；真机开启隐藏项后抓 onScan/onApplied 的 before/after 计数，确认字段读取与过滤是否真正生效。
证据：E003, E013, E015, E017

### F006：搜索 Compose 家族存在平板/宽屏布局维度，模块侧未读源码无法确认覆盖
事实：search_compose 样本包含 kntr.common.trio.systemui.UiOrientationConfig 的 compact/medium/expanded 与 runtimePolicy 字段，以及 SearchNarrowText 字号枚举（E014），说明该家族静态上具备多宽屏/窗口尺寸分支；但此类名来自抽样，不能代表整套实现。模块侧已知的搜索相关定位器只处理推荐投递与状态（E018），本轮未读 SearchHomeRecommendPolicy / SearchPurifyFeatureInstaller 等的宽屏分支处理。推断：若搜索首页推荐在宽屏下有独立投递路径，现有 Locator 可能只覆盖其中一种。反例：UiOrientationConfig 也可能只是通用 UI 配置类，与实际推荐数据链路无关。
反例与替代解释：若模块策略层确为与宽度无关的纯数据过滤，则本推断被推翻；若真机宽屏分支下推荐清理同样生效，也说明覆盖存在。
建议：最小补证：读 SearchHomeRecommendPolicy.kt 与 SearchPurifyFeatureInstaller.kt 确认是否存在宽屏/紧凑分支判断；真机分别在平板/分屏与手机竖屏进入搜索页，对比清理是否同样生效。
证据：E014, E018, E004

### F007：详情与 PGC 四类家族规模逐项不变、仅 fingerprint 变动，优先按混淆/DEX 重排/编译差异解释（待类名与方法体 diff 确认）
事实（E005、E006）：detail_theseus_ugc（1590 类/22 Compose 方法/494 外部调用边，fingerprint ebbb0025…→c918b85e…）、detail_theseus_united（3784/62/3619，183d472f…→dcae4c24…）、pgc_legacy（215/0/251，536babf6…→93a533f0…）、pgc_theseus（1579/70/733，4be6fc88…→bd9133f0…）在目标 9240300 与基线 9240200 之间三项计数完全相同，仅 fingerprint 变化；detail_java_moss 32 定义/30 实际调用边、detail_kotlin_moss 76/34、pgc_player_moss 12/3、pgc_view_moss 14/7 两侧也相同；四家族 runtime_enabled 均为 unknown，module_coverage 均为 requires_installer_review。

推断（未验证）：规模零变化而结构哈希变化的组合，最常见成因是 DEX 重排、R8 改名或同一源码的编译产物差异，而非新增页面样式或新增家族；因此不应仅凭 fingerprint 变化就判定需要新样式适配。反向风险同样存在：计数相等不保证同一条外部调用边指向同一目标，同规模替换（改名或改签名）在计数上不可见。

证据边界：E005/E006 每个 family 只提供两个类样本与协议摘要，没有类名清单、没有全量方法体哈希，也没有逐条调用边目标签名，因此本发现维持 candidate 级别，不能在缺少 diff 的情况下断言“无真实结构变化”。
反例与替代解释：若两侧类名清单与调用边目标签名完全一致、仅方法体哈希不同，则“重排/编译差异”解释成立；若存在成批类名改名且模块定位依赖精确类名，应改判为定位器适配问题；若有调用边指向基线不存在的新方法/新协议，说明存在真实功能增量，本发现的“非新样式”倾向被推翻；服务端 A/B 视觉变体若不伴随结构变化，静态侧不可见，需真机或抓包另行补证。
建议：最小补证：用 family_evidence 分别对 detail_theseus_ugc、detail_theseus_united、pgc_legacy、pgc_theseus 的 side=target 与 side=baseline 重读完整类清单，做两步差分：先比 class 名集合（识别改名/迁移），再比 method_bodies_sha256 分布（识别重编译）；随后用 protocol_evidence 对四条 Moss 协议逐条比对调用边两端的方法签名。只有出现类名/签名级语义差异时才升级为需要适配的变更；若仅方法体字节码哈希不同而名与签名全同，则本次变化按构建噪声处理。真机侧按具体受影响功能回归即可，不必以“新样式”名义全量重测。
证据：E005, E006

### F008：详情 legacy 路径两侧均 absent，而 PGC legacy 仍静态活跃：详情旧原生栈去向与模块兼容分支都未证实
事实（E005、E006）：detail_legacy 在目标 9240300 与基线 9240200 两侧均为 absent（classes=0、compose_methods=0、external_invoke_edges=0，fingerprint 同为 4f53cda18c2baa0c…），而同一次采集中 pgc_legacy 为 static_invoke_observed（215 类、0 Compose 方法、251 条外部调用边）。可见两层含义：其一，detail 的 legacy 路径在本单元视角下没有可定位的类；其二，“absent”仅表示该家族归组口径未命中，不等于旧原生详情功能已消失，也不能用“稳定”“无影响”填补证据缺口。

推断（未验证）：详情旧原生实现可能已并入 detail_theseus_ugc/united 家族（两者规模与基线一致，E005），或落在未命中分组规则的类集合中。源码目录中列有 DetailViewPurifyFeatureInstaller、DetailModulePurifyFeatureInstaller/Policy、DetailUnitedModulePurifyFeatureInstaller/Policy、DetailUnitedPresentationPurifyFeatureInstaller/Policy、DetailAppPromotionFeatureInstaller、HomeVerticalDetailFeatureInstaller 等多个详情相关安装器，但本单元未读取，故其对 absent 路径是否存在残留兼容分支为未知；模块是否仍按 legacy 类名做兜底同样未知。
反例与替代解释：若 detail_legacy 在基线与目标两侧同为空且模块从未引用该类，则本页 absent 只是分组口径问题，不构成适配变化，可降级为说明项；若真机日志命中的类不属于 detail_theseus_ugc/united 任一家族（例如落在 unmapped 候选或其他未归类路径），则“已迁移/已下线”解释被推翻，需要重新分类并补 path_reviews；服务端开关或灰度下发导致旧栈仅对部分用户可见的情况，静态侧不可见，需抓包或真机对照。
建议：最小补证：1) 用 family_evidence 复核 detail_legacy 两侧完整类清单，先判断是分组规则未命中，还是旧栈确已迁移/下线；2) 用 module_source 读 DetailViewPurifyFeatureInstaller、DetailModulePurifyFeatureInstaller/Policy、DetailUnitedModulePurify*、HomeVerticalDetailFeatureInstaller 的版本判定与失败兜底，确认是否存在只对 legacy 生效的逻辑；3) 真机（9.24.0/9240300）安装模块后，从推荐入口与唯一下载入口分别进入详情页，采集安装器 locator 命中/未命中日志与命中的类名，判断实际加载的是哪条栈。
证据：E005, E006

### F009：player 两路径计数不变仅指纹变动，更支持重排/改名，真实来源待签名级 diff
事实：E007 中 9240300 与基线 9240200 的 player_java（856 类/0 compose/3102 边）与 player_kotlin（357 类/0 compose/481 边）在类数、Compose 方法数与外部调用边数上逐项相同，仅指纹变化（java ddb163f0…→3d3ecb63…，kotlin 89bf4c41…→96dbbad9…），changes 只登记 structure_or_call_path_changed；协议层 player_java_moss 18 定义/2 边、player_kotlin_moss 34 定义/3 边两侧一致，定义数与调用边数不是同一单位，不能换算覆盖率，边数少更可能来自接口分派未被解析。推断：调用图规模不变而哈希变化，典型来源为方法体字节变化、常量池/DEX 重排或 R8 改名，也可能是资源层面变化；但这只能作为候选解释，不能认定新播放器样式，也不能认定某定位器必然失效——本单元未读取任何播放器定位器源码（PlayerSpeedLocator、PlayerBufferLocator、PlayerCapabilityAccess、SponsorPlayerLocator 等仅出现在候选文件清单中），其解析方式与兜底分支属未知。反例：宿主可能删除一个类同时新增一个类使计数打平；也可能存在服务端下发的播放器形态差异，静态不可见。static_invoke_observed 不证明真机路径启用，也不证明 Hook 生效。
反例与替代解释：推翻当前推断的证据：类名级 diff 显示新增/删除播放器类或方法签名实质变化；安装器日志显示某定位器在 9.24.0 解析失败或命中兜底；真机出现由新增类承载的新播放器 UI。反例成立条件：diff 仅显示方法体哈希与常量池顺序变化、资源变化，且定位日志全部命中。
建议：对 player_java 与 player_kotlin 做类名与方法签名级 diff（而非仅指纹对比），判定指纹变化属重排、改名还是真实签名变更；随后读取候选定位器源码确认真实解析点与兜底分支，再在真机 9.24.0 采集安装器定位日志，逐项记录各定位点命中或兜底。若确认仅为重排/改名，将指纹信号降级为噪音。
证据：E007, E000

### F010：danmaku_legacy 两版均 absent，danmaku_kotlin 仅指纹变动，净化挂载点绑定关系未读源码仍未知
事实：E008 中 danmaku_legacy 在目标与基线均为 0 类/0 compose/0 边，evidence=absent，指纹为固定空集值，两版无差异；danmaku_kotlin 为 119 类/2 compose/110 边，两侧逐项相同，仅指纹 e8be7558…→fe7668bb… 变化；协议层 danmaku_java_moss（22 定义/20 边）与 danmaku_kotlin_moss（46 定义/14 边）两侧一致，定义数与调用边数不是同一单位，不能相除推导覆盖率，边数少可能因接口分派未解析。推断：absent 只表示该登记家族在本口径下未检出，不表示旧原生弹幕功能消失，可能已改名迁移或落在未登记包中；danmaku_kotlin 计数不变而指纹漂移更像编译层重排，但不能排除同名方法被替换。模块侧 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy 仅在候选文件清单中，本单元未读取其源码，故其解析点是否绑定 legacy 家族命名、兜底行为如何，均属未知，不得推测 Hook 覆盖。服务端下发的弹幕样式、平板/宽屏布局与真机启用状态均无证据。
反例与替代解释：推翻当前推断的证据：检索发现旧弹幕家族存在别名包并被正常调用；或净化源码显示只依赖 kotlin 协议通道而非 legacy 家族；或真机验证净化链路正常。若确认旧家族整体消失且消费者已迁移，则升级为候选结构变化而非指纹噪音。
建议：全类清单检索旧弹幕家族特征（父类、回调接口、渲染相关短名），确认其在 9240300 中以何名存在；对 danmaku_kotlin 做类名与方法签名级 diff 定位指纹变化来源；读取 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy 确认真实挂载点与兜底分支后再判断影响；真机开启/关闭模块对比净化效果，覆盖普通视频与宽屏/平板形态。
证据：E008, E000

### F011：mine 两路径计数守恒而结构指纹变化：混淆重排与真实改动未区分
事实：E010 显示 mine_native 目标/基线均为 205 类、6 个 Compose 方法、47 条外部调用边，指纹 69a76f28… → 370b0ccb…；mine_account_model 均为 132 类、0 Compose 方法、44 条边，指纹 5b58a6cf… → d3bff9ac…。两族 evidence 均为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review。推断：结构哈希变化不等于新样式，计数守恒下最可能是 R8 改名、DEX 重排或编译器产物差异；mine_native 仍含 6 个 Compose 方法，说明原生入口中仍有 Compose 承载。反例/替代解释：也可能存在不改变类数与边数的少量方法体或字段级改动，此时属真实行为变化；现有 prefetch 仅含每族两个类样本，无法覆盖全族。模块侧 MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller 的候选名与兜底分支本轮未读，因此它们对结构变化是否敏感属未知，不能断言会静默失配或仍可命中。
反例与替代解释：若差分显示除包名/短名映射外方法体与字段集完全一致，则归因为混淆或重排；若差分出净变化的字段或方法签名，则按真实改动处理并核对安装器候选是否覆盖；若真机日志显示安装器正常命中且过滤生效，说明结构变化未破坏该路径；若安装器无命中记录，需先排除服务端开关与账号状态再认定失配。
建议：对 mine_native 与 mine_account_model 做类级 method_bodies_sha256 与字段签名差分，先剔除改名等价类再列净变化清单；用 module_source 读 MineComponentFilterFeatureInstaller、MineVipFeatureInstaller 的成员候选与兜底逻辑，与目标类表逐一比对；真机采集安装器安装/命中事件与 MineComponentSnapshotStore 写入、查询日志作为生效判据。
证据：E010, E000

### F012：story_native 小幅增量（+1 类/+5 边）未归因；story_kotlin 的 absent 不能视为功能移除
事实：E009 显示 story_native 由 2063 类/39 Compose 方法/2207 边变为 2064/39/2212，Compose 方法数不变，指纹 f5ec74d8… → a3d91b60…，两侧 evidence 均为 static_invoke_observed；story_kotlin 两侧均 0 类、0 Compose 方法、0 边，指纹同为 4f53cda1…，evidence=absent。prefetch 仅含每族两个类样本与每协议四个调用方样本，不能代表全族。推断：Compose 方法数不变说明故事页 Compose 承载规模未扩张，+1 类/+5 边更可能来自新增辅助类、类拆分或 DEX 重排，暂不构成新样式候选。absent 仅说明该家族口径下无可静态观测边界，不代表故事功能缺失；是否实现并在其他家族目前无直接证据——E011/E012 只是 comment_compose 与 dynamic_legacy 目标侧的有界摘录，未检出故事页消费者，不能据此认定跨家族归属。模块侧 StoryPurifyFeatureInstaller 与 StoryActionIconsFeatureInstaller 的源码存在不代表 Hook 在 9240300 真机命中。
反例与替代解释：若新增类被证明为故事页原生容器或协议投递点，则升级为真实结构改动；若差异仅来自 DEX 重排或类拆分且方法体等价，则下调为无样式变化；若在 comment_compose、dynamic_legacy 等家族中找到故事页消费者，则说明 story_kotlin 的 absent 属归类口径问题而当前证据尚不足以确认。
建议：用相同 family_evidence 参数对 target/baseline 拉取 story_native 全类名清单做集合差，定位新增类并追其调用方是否为故事页容器；用 module_source 读 StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller 的版本判定与挂载点，确认 9240300 是否在覆盖区间；检索宿主故事页实际类以确认 story_kotlin absent 是归类口径问题还是实现位于他处；真机记录两个安装器的安装与命中日志。
证据：E009, E011, E012

## 重点项独立复核

同一模型以独立上下文复核；不代表人工审查或真机验收。

### 复核页面：comment
评论页五条登记路径在目标 9240300 与基线 9240200 两侧均为 static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review（E001，复核用 E019）：legacy_v2 495 类/730 边、native_legacy 46/128、native_next 4/13、native_exp3 11/18、compose 2178 类/187 Compose 方法/1119 边，三项计数两侧完全一致，仅 fingerprint 变化（compose f0bfd399→f6b0b581，legacy_v2 cb13e954→89740a0f，native_next 1a62c0bd→6232afcb）。复核时按同参重读两侧 comment_compose 类样本（E011 目标、E021 基线），可见同名类 Lkntr/common/comment/card/action/CardReportAction$CommentCardAllClick$Pos; 的字段名（$ENTRIES/$VALUES/ADD_BLACKLIST…）与方法签名完全一致，仅 method_bodies_sha256 变化（3d687c3a→71ca4ad3），route 包 __1278d91e…Kt 与 __c11d9e92…Kt 两侧同为 0 方法空壳；这说明至少这部分命名空间未被改名，差异来自方法体级别（常量池/行号等），但仍不是全类差集，2178 类中只读到极少数样本，因此只能作为“改名假设被局部削弱”的候选证据，无法升级为结论。协议侧 java_moss 50/50，kotlin_moss 130 定义/25 边（E001），KReplyMoss 等在 unregistered_protocols（E000），Kotlin 通道消费者证据缺失。模块侧源码快照为 dirty 工作树（E000），本轮指派单元未逐行读取 CommentClassicStyleLocator/CommentComposePurifyBridge 的解析逻辑，故“定位器是否会因本轮变化失配”保持未知，需安装器日志与类名差集补证。
证据：E000, E001, E011, E019, E021

### 复核页面：dynamic
动态页三条路径两侧均为 static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review（E002，复核用 E020）：legacy 2012 类/53 Compose 方法/1440 边、compose 907/133/450、opus 886/41/267，计数完全一致，仅 fingerprint 变化（legacy 24b8fc17→9d571e31，compose 8bfa2ff4→64c46c3a，opus ca19d304→19519fbb）。复核按同参重读 dynamic_legacy 两侧样本（E012 目标、E022 基线）：目标侧 DyPlayerProgressTextWidget$a 字段名由基线的 b 变为 a（E022 为 ["b", …]，E012 为 ["a", …]），同名同参构造器与 run() 保留，method_bodies_sha256 由 d8aed307 变为 898d574d；DyPlayerProgressTextWidget 仍是 AppCompatTextView 子类，方法集合一致而主体哈希 9a2b9543→…，这直接显示该家族存在字段级重命名（R8 成员重命名），可支持“指纹变化含改名/重排而非新样式”，但同时说明按字段名绑定的模块代码会失配。家族内部确实混有 Compose 协程（OpusBottomComposeKt$DetailBottomLikeItem$1$1$2，PressGestureScope 手势）与原生 View，家族名不对应单一技术栈（E012、E022）。协议侧 dynamic_java_moss 134/134、dynamic_kotlin_moss 382 定义/27 边（E002），app/dynamic/v1/DynamicMoss、app/dynamic/v2/KOpusMoss、OpusMoss 等仍在 unregistered_protocols（E000），Kotlin 消费者未登记。DynamicPurifyFeatureInstaller/DynamicTabsFeatureInstaller 挂载点选择逻辑在本单元未读，平板/宽屏、服务端开关条件未知。
证据：E000, E002, E012, E020, E022

### 复核页面：home
首页两条登记路径均只得到 static_invoke_observed：home_legacy（437 类/65 Compose 方法/298 外部调用边）与 home_new_frame（66/12/61）在 9240300 与基线 9240200 的计数完全一致，只有结构指纹不同（E003），更符合 DEX 重排/混淆改名/重编译解释，不能据此判定新样式。样本侧 home_legacy 仍为 StartupFragmentV2、HomeTabReportPatchImpl、mineV2 RedDotColorInfo 等既有组件（E013），home_new_frame 集中在 HomeFrameViewModel 的 dispatchAction 与 Flow map 包装类（E015），未见新的列表/标签承载类型；但每族仅抽样 2 类，不能代表整套实现。模块侧 HomeFrameListHook 以 slot.field 读取 List、挂在全部构造器上并用深度计数只在最外层处理，取不到 List 或结果为空时直接放行，不做兜底报错（E017）。runtime_enabled=unknown、module_coverage=requires_installer_review，未做真机验证，不得宣称适配通过。
证据：E003, E013, E015, E017

### 复核页面：search
搜索两条登记路径均只得到 static_invoke_observed。search_native（1137 类/1 Compose 方法/4109 边）计数与基线完全一致，仅指纹变化；search_compose（1553 类/355 Compose 方法）外部调用边由 1118 增至 1119，是本页唯一数量差异（E004），单一计数差不能直接断定为新样式，需先定位该边两端。协议 search_java_moss 24 定义/23 边、search_kotlin_moss 52/18 两侧计数一致，定义数远多于实际调用边，说明存在未解析消费者，不能据此推导覆盖率。样本侧 search_native 为 BaseSearchItem 系列 DTO 的构造/拷贝映射（E016），search_compose 出现 SearchNarrowText 与 UiOrientationConfig 等自适应组件（E014），但为抽样，不构成宽屏样式已存在的结论。模块侧 SearchHomeRecommendLocator 按 discover/'a'..'z'、main.data/'a'..'z' 及单字母嵌套后缀枚举，singleOrNull 要求唯一匹配并依赖 SearchSquareType 泛型 List（E018），对 R8 改名与候选增多敏感，歧义时静默返回空。宽屏分支策略源码本轮未读，覆盖情况未知。
证据：E004, E014, E016, E018

### 复核页面：detail
复核结论：草稿对 detail 页的路径状态与 E005 一致——detail_legacy 两侧均 absent（classes/compose_methods/external_invoke_edges 全 0，fingerprint 4f53cda1… 相同），detail_theseus_ugc（1590/22/494，ebbb0025…→c918b85e…）与 detail_theseus_united（3784/62/3619，183d472f…→dcae4c24…）两侧计数逐项相等、仅 fingerprint 变化，两条 Moss 协议 32/30 与 76/34 两侧相同，runtime_enabled 均为 unknown、module_coverage 均为 requires_installer_review。“规模不变+哈希变化优先按 DEX 重排/混淆改名/编译差异解释”有证据支持，但必须明确它只是优先假设：E005 每个 family 仅两个类样本，未提供类名清单或全量方法体哈希 diff，无法确认调用边目标签名是否改变。

需修正之处：1) 草稿把 E011（comment_compose）、E017（HomeFrameListHook）、E018（SearchHomeRecommendLocator）作为 detail 页 assessment/path_reviews 的引用，这三条属于其他登记页单元，与本页 detail 家族无直接关系，属跨页误引用，应删除；2) 草稿称“本单元未读取安装器源码”属实，因此对 DetailViewPurify*/DetailUnited*Installer 的覆盖只能写未知，不能把“可能落到兜底”当作事实；“可能影响”表述需保留为推断；3) 平板/宽屏、UGC 与 united 切换条件、服务端开关在 E005 中完全不可见，必须标未知。路径 status 逐字取自静态矩阵（absent / static_invoke_observed），未改为通过。整体维持“安装器与真机验证待补”的结论，不得宣称适配通过。
证据：E005

### 复核页面：pgc
复核结论：pgc 页两路径状态与 E006 一致——pgc_legacy 为 static_invoke_observed（215 类/0 Compose/251 边，536babf6…→93a533f0…），pgc_theseus 为 static_invoke_observed（1579/70/733，4be6fc88…→bd9133f0…），计数逐项相等、仅 fingerprint 变化；pgc_player_moss 12 定义/3 实际调用边、pgc_view_moss 14/7 两侧相同，runtime_enabled 全 unknown、module_coverage 全 requires_installer_review。“旧原生 PGC 栈与 theseus 栈并存”在静态层面有证据（两条路径均为 static_invoke_observed 而非 absent），这点比 detail 页更确定。

需修正之处：1) 草稿 assessment 引用 E017/E018（Home 与 Search 的模块源码）论证 PGC 结论，属跨页误引用，应删除，本页只能引用 E006；2) “多数 Moss 方法未观察到调用者、可能含未归类调用者或服务端开关路径”是从 12/3、14/7 计数差推出的推断，方向合理但不能换算成覆盖率（定义数与调用边数不同单位）；3) 草稿说“模块源码中有 PgcAutoActivityPopup*，但本单元未读取其定位规则”——承认未读即应保持覆盖为未知，不能暗示 legacy/theseus 中某一条未被覆盖；4) 两条栈的切换条件（入口类型、平板/宽屏、服务端开关）在 E006 中不可见，标未知；5) 结构哈希变化不等于新样式，未排除 DEX 重排。不得宣称适配通过。
证据：E006

### 复核页面：player
复核 player 页：E007 目标与基线两侧 player_java（856 类/0 compose/3102 边）、player_kotlin（357 类/0 compose/481 边）计数逐项一致，仅指纹变化（java ddb163f0…→3d3ecb63…，kotlin 89bf4c41…→96dbbad9…），evidence 均为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，与草稿描述相符。协议层 player_java_moss 18 定义/2 边、player_kotlin_moss 34 定义/3 边两侧一致；定义数与调用边数不同单位，不能换算覆盖率，边数偏低更可能是接口分派未解析而非消费者消失。草稿的关键弱点已修正为明确未知：本单元未读取任何播放器定位器源码（PlayerSpeedLocator、PlayerBufferLocator、SponsorPlayerLocator 等仅在候选文件清单中），故“定位器因改名失效”只能作为待验证推断，不得当作事实；compose_methods=0 也不表示播放器无 Compose 实现。路径层变化描述准确：计数打平而哈希漂移，需类名/方法签名级 diff 才能区分混淆改名、DEX 重排与真实签名变更，同时保留“删一类加一类计数打平”这一反例。平板/宽屏、服务端开关与 AB 分支均无证据，保持未知。
证据：E007, E000

### 复核页面：danmaku
复核 danmaku 页：E008 显示 danmaku_legacy 目标与基线均为 0 类/0 compose/0 边、evidence=absent、指纹为空集固定值 4f53cda1…，两版无差异；danmaku_kotlin 为 119 类/2 compose/110 边两侧一致，仅指纹 e8be7558…→fe7668bb… 变化。草稿对 absent 的解读符合规则：absent 不等于弹幕功能消失，仅表示该登记家族在本口径下未检出，可能是改名迁移或检出规则未覆盖，已明确保留未知。协议层 danmaku_java_moss 22 定义/20 边、danmaku_kotlin_moss 46 定义/14 边两侧一致，草稿未做定义数除边数的换算。不足点已修正：本单元并未读取 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy 源码，故不能推测其挂载点或 Hook 覆盖，相关影响只能标为待验证。danmaku_kotlin 计数不变而指纹变化，更支持编译层重排，但不排除同名方法被替换，需签名级 diff 与真机净化效果对照（含宽屏/平板形态与服务端样式开关）补证。
证据：E008, E000

### 复核页面：story
story 页面登记两条路径。story_native 目标侧 2064 类、39 个 Compose 方法、2212 条外部调用边，指纹 a3d91b60…，evidence=static_invoke_observed；基线 2063/39/2207，指纹 f5ec74d8…（E009 两侧摘要）。差异仅 +1 类、+5 条边，Compose 方法数不变，属小幅变动，无法判定是新增结构还是 DEX 重排/类拆分。prefetch 仅给两个类样本、每协议四个调用方样本且 runtime unknown，属于有界摘录，不能代表全族实现。story_kotlin 两侧均 0 类/0 Compose/0 边、指纹同为 4f53cda1…、evidence=absent；absent 不等于故事功能消失，只说明该家族口径下无可静态观测边界，可能属于家族归类或实现并在其他家族（草稿引用的 E011/E012 仅为 comment_compose、dynamic_legacy 目标侧摘录，不能证明其中存在故事页消费者）。模块侧 StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller/Policy、PlayerStoryFreeDataPromotionAccess 源码存在（首条消息 source_files），但本轮未读其版本分支与挂载点，静态存在不证明 Hook 命中。两条路径 runtime_enabled=unknown、module_coverage=requires_installer_review，故本页状态维持 installer_and_runtime_validation_required，不能宣称适配通过。
证据：E009, E000, E011, E012

### 复核页面：mine
mine 页面登记两条路径。mine_native 目标 205 类/6 Compose 方法/47 条外部调用边，指纹 370b0ccb…；基线同为 205/6/47，指纹 69a76f28…。mine_account_model 目标 132/0/44，指纹 d3bff9ac…；基线同为 132/0/44，指纹 5b58a6cf…（E010 两侧摘要）。计数完全不变而指纹改变，最可能来自 R8 改名、DEX 重排或编译器产物差异，但指纹是整体哈希，不能排除少量方法体级改动被计数掩盖，也不能据此判定新样式或失效。mine_native 仍保留 6 个 Compose 方法，不能当作纯 View 页面处理；mine_account_model 无 Compose 承载，属数据/视图模型层。模块侧 MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller 与 runtime 的 MineComponentSnapshotQueryClient/Store/HostBridge 构成安装器—快照—查询链路，结构哈希变化可能影响反射定位与快照键匹配，但本轮未读这些源码的成员候选与兜底分支，具体失配与否未知。两条路径 runtime_enabled=unknown、module_coverage=requires_installer_review，故本页状态为 installer_and_runtime_validation_required；prefetch 仅含每族两个类样本，不得外推为全族等价。
证据：E010, E000

- F001 / revised：计数两侧完全一致、fingerprint 变化为事实（E001/E002/E019/E020）。但草稿把页面归属放在 comment，而结论覆盖 8 个家族含 dynamic 三族；同时草稿称“结构哈希全变”而未指出复核时已读到同名同签名但方法体哈希变化的证据（E011/E021 comment_compose，E012/E022 dynamic_legacy 含字段级重命名），这比草稿的推断更具体。补丁仅将分析升级为“至少局部为成员改名/方法体重编译”，并保留类名单全量差集未做的缺口，页面归属问题在 remaining_gaps 说明。（E001, E002, E011, E012, E019, E020, E021, E022）
- F002 / needs_more_evidence：定义数远大于实际调用边是两侧一致的事实（comment kotlin_moss 130/25，dynamic 382/27；E001/E002/E019/E020），且 KReplyMoss、DynamicMoss、KOpusMoss、OpusMoss 确在 unregistered_protocols（E000），草稿关于“不能用定义数除调用边推断覆盖率”的表述正确。但草稿把两个页面合并为一条 comment 归属的发现，且未给出任何模块侧 KotlinMossChannel / KotlinDynamicMossWatch 的实际读取证据，断言“模块是否覆盖无法判定”虽成立，缺少最小补证说明的具体程度。故降级为 needs_more_evidence 并保留待真机计数补证。（E000, E001, E002, E019, E020）
- F003 / revised：复核重读 dynamic_legacy 两侧样本（E012 目标 / E022 基线）确实同时含 Compose 手势协程与 AppCompatTextView 原生控件，混合栈事实成立；草稿另称 a$c 为“仅含枚举字段样板”在目标侧样本中可查（OpusArticleSortType 字段）。但草稿断言“模块若按家族边界批量 Hook 会误判”未读任何安装器代码，属推断；且本轮样本还暴露出 DyPlayerProgressTextWidget 字段名 b→a 的改名事实，应纳入并明确风险判定依赖 DynamicPurifyFeatureInstaller 的挂载点选择逻辑（本单元未读）。故保留候选级别，补充改名事实与替代解释边界。（E002, E012, E020, E022）
- F004 / needs_more_evidence：成立部分：SearchHomeRecommendLocator 依赖 DISCOVER/STATE + 'a'..'z' 与单字母嵌套后缀枚举、singleOrNull 唯一匹配、SearchSquareType 泛型 List，歧义时返回 null 且 deliveryCandidateCount 仅作诊断（E018）；search_compose 外部调用边 1119 对基线 1118（E004）。但“新增 1 条边导致投递候选歧义、推荐清理静默失效”的因果链未取证：该边两端类与方法未定位，是否落在 discover/main.data 命名空间未知；E014 只提供 SearchNarrowText/UiOrientationConfig 两个抽样类，与投递候选无关。故降级保留“Locator 对改名/候选增多敏感”这一静态事实，歧义失效作为待补证假设。（E004, E018, E014）
- F005 / revised：计数不变、指纹全变的事实成立（E003），样本支持两侧仍为既有组件与 HomeFrameViewModel（E013/E015），HomeFrameListHook 依赖 slot.field、全构造器挂点、失败静默 return 也成立（E017）。但草稿的“改用 copy 产生新实例导致过滤跳过”与源码不符：源码用 FilteredTabList 标记使宿主 copy 传回时跳过，真正风险是字段类型/构造器形态变化；且尚未做 method_bodies_sha256 级比对，level 由 needs_runtime 调整为 static_evidence 并写清缺口。（E003, E013, E015, E017）
- F006 / needs_more_evidence：E014 仅证明 search_compose 抽样中存在 SearchNarrowText 与含 compact/medium/expanded、runtimePolicy 的 UiOrientationConfig，未证明这些类参与搜索首页推荐的投递/状态链路；E018 的 Locator 只解析 discover/main.data 的 typed delivery 与 state，不含宽度维度。草稿自认未读 SearchHomeRecommendPolicy / SearchPurifyFeatureInstaller，故“宽屏下存在独立投递路径且未被覆盖”尚无证据，保留为待补证线索。（E014, E018, E004）
- F007 / revised：核心断言有 E005/E006 支持：四个 family 两侧 classes/compose_methods/external_invoke_edges 逐项相等，只有 fingerprint 变化，两条 detail Moss（32/30、76/34）与两条 pgc Moss（12/3、14/7）计数也两侧一致。但草稿证据列表中的 E011（comment_compose target 采样）属评论页单元，与 detail/pgc 四家族无关，已被本复核不作为本发现证据，只保留 E005/E006。另需收紧措辞：E005/E006 每家族仅两个类样本，没有类名清单或全量方法体哈希 diff，所以“规模不变+哈希变化=重排”只能是优先假设而非结论。level 保持 candidate。（E005, E006）
- F008 / revised：事实层面成立：E005 显示 detail_legacy 在 target 与 baseline 均为 absent 且 fingerprint 为同一空集合哈希 4f53cda1…，E006 显示 pgc_legacy 为 static_invoke_observed（215 类/251 边），对照确实说明“未观察到”与“仍静态活跃”不能混用。但草稿证据里的 E018 是 SearchHomeRecommendLocator 源码（搜索单元），与 detail 的 legacy/theseus 栈去向无关，属跨页误引用，已移除，仅保留 E005/E006。修订把“可能已迁入 theseus 家族”明确标为推断，把安装器未读导致的覆盖未知列为最小补证任务；level 由 needs_runtime 调整为 needs_more_evidence，因为当前主要缺口是安装器定位规则与分组口径补证，真机确认只是其中一步。（E005, E006）
- F009 / revised：E007 支持核心事实：player_java/player_kotlin 两侧类数、compose 方法数、外部调用边数逐项相同，仅指纹变化，changes 仅登记 structure_or_call_path_changed，故“哈希漂移更可能为重排/改名而非新样式”的判断成立且已正确降级为候选解释。但草稿分析里把播放器定位器（PlayerSpeedLocator/PlayerBufferLocator/SponsorPlayerLocator 等）按类名与方法签名反射解析写成事实，而本单元未读取任何这些源码，属越界推断；同时“可能受影响功能”粒度过细。修订为明确标注源码未读、影响待验证，并保留计数打平可由删一类加一类造成的反例。level 维持 static_evidence（证据为计数与指纹对比事实），结论不升级为适配通过。（E007, E000）
- F010 / revised：E008 支持 danmaku_legacy 两版均 absent、danmaku_kotlin 计数一致仅指纹变化，absent 不推断功能消失的表述正确，协议侧未被相除换算覆盖率亦正确。但草稿推测“模块弹幕净化安装器若绑定旧家族命名可能在本题无静态落点”，并给出定位器/策略的具体依赖方向，而本单元未读取 DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 源码，该推断无证据支撑，且与 F009 存在相同越界问题；影响面表述应收窄为未知。修订后保留 absent 语义、指纹漂移判断与真机补证路径，level 维持 needs_runtime（当前无运行证据可判净化生效与否）。（E008, E000）
- F011 / revised：计数守恒（205/6/47 与 132/0/44）加两侧指纹变化，E010 支持“结构哈希变化不等于新样式”的事实与混淆/重排推断，未过读；但分析中把 MineComponentFilterFeatureInstaller/MineVipFeatureInstaller 的反射定位失配写成了较确定的“可能静默失配”，且未说明 prefetch 仅有每族两个类样本、本轮未读模块源码，属超出证据的确定性表述。修订为明确未知、标注抽样限制，并保留混淆与真实改动两种解释。（E010, E000）
- F012 / revised：E009 支持 story_native +1 类/+5 边的小幅增量与 story_kotlin 两侧 absent 的事实，且“absent 不等于移除”的表述正确；但草稿 alternatives 用 E011/E012（comment_compose、dynamic_legacy 的目标侧有界摘录）支撑“故事页消费者可能在 comment_compose/dynamic_legacy”，这两条证据并不能证明跨家族消费者存在，属过度外推；同时未说明 prefetch 样本数量有限。修订后把跨家族归属降为待验证假设，level 由 candidate 降为 needs_runtime。（E009, E011, E012）

### 尚未解决的证据缺口

- [1] F001 的页面归属：其结论横跨 comment 与 dynamic 两页，草稿登记为 comment；本轮按原归属复核未做变更，建议后续拆分或改挂到 dynamic 或总览层。
[2] 8 个家族均未产出两侧类名+字段名+方法签名全量差集；复核仅读到 comment_compose 2 个类与 dynamic_legacy 4 个类的样本（E011/E021/E012/E022），无法据此判定其余数千类是否含新 Composable 方法或新协议消费者。
- [3] 本单元未读取 CommentClassicStyleLocator、CommentComposePurifyBridge、CommentNativeBindingCatalog、DynamicPurifyFeatureInstaller、DynamicTabsFeatureInstaller 的解析与挂载逻辑；定位器是否硬编码字段名（如 b/a）或类名，仍为未知。
[4] comment_kotlin_moss（130/25）与 dynamic_kotlin_moss（382/27）的实际调用者未解析，reference 的 interface dispatch 未解析可能低估边数；KReplyMoss、DynamicMoss、KOpusMoss、OpusMoss 是否被真实调用需真机计数日志。
- [5] 所有八条路径 runtime_enabled=unknown、complete_coverage=false：哪条评论样式栈（legacy_v2/native_legacy/native_next/native_exp3/compose）与动态栈（legacy/compose/opus）在真机启用，以及服务端 A/B、平板/宽屏分支切换条件，均未取证。
[6] 源码快照工作树 dirty（repository_head 5422fad，tree 37745f8f…），上述模块判断需按文件哈希追溯到具体版本后才能对外引用。
- [7] search_compose 在 9240300 相对基线新增的 1 条外部调用边（1119 vs 1118）两端类与方法未定位，无法判定是否引入 discover/main.data 投递候选。
[8] 首页 tab/bottom 数据类在基线与目标间的字段类型与构造器数量未比对（E013/E015 仅为每族 2 类抽样），HomeFrameListHook 是否仍能读到 List 未知。
- [9] search_java_moss 24 定义/23 边、search_kotlin_moss 52 定义/18 边存在未解析消费者，调用方类未与模块定位器/安装器名单比对，不能据此判断协议覆盖。
[10] SearchHomeRecommendPolicy.kt、SearchPurifyFeatureInstaller.kt 等策略层源码本轮未读，宽屏/紧凑分支与兜底逻辑未知。
- [11] home 与 search 四条路径 runtime_enabled 均为 unknown、module_coverage 均为 requires_installer_review，未做安装器日志与真机验证，不能宣称适配通过。
[12] source_snapshot 为 dirty 工作树（repository_head 5422fad、tree sha 37745f8f…），除 E017/E018 外其余相关模块文件未逐一核对文件哈希。
- [13] 服务端 A/B 与实验开关造成的视觉变体静态不可见，首页与搜索首页推荐形态的差异需真机或抓包补证。
[14] detail 与 pgc 四家族缺少类名单级差分：E005/E006 仅各给两个类样本，未提供 class 名集合与方法签名 diff，无法排除同规模改名/签名替换（对应 F007 的最小补证）。
- [15] 四条 Moss 协议（detail_java_moss 32/30、detail_kotlin_moss 76/34、pgc_player_moss 12/3、pgc_view_moss 14/7）只知两侧计数相同，未核对具体消费者与实际调用边目标签名；定义数与调用边数不同单位，不能视为覆盖率。
[16] 详情相关安装器（DetailViewPurifyFeatureInstaller、DetailModulePurifyFeatureInstaller/Policy、DetailUnitedModulePurify*、DetailUnitedPresentationPurify*、DetailAppPromotionFeatureInstaller、HomeVerticalDetailFeatureInstaller）与 PGC 的 PgcAutoActivityPopupLocator/FeatureInstaller/Policy 本轮未读取，legacy 与 theseus 并存栈的覆盖与切换条件仍为未知。
- [17] detail_legacy 两侧 absent 的分组口径未复核，是否等同于旧原生详情下线未知（对应 F008）。
[18] detail_theseus_ugc 与 detail_theseus_united 的运行切换条件（内容类型、入口、平板/宽屏布局、服务端开关）静态不可见。
- [19] pgc_legacy 与 pgc_theseus 的并存切换条件（入口类型、宽屏/平板、服务端开关）未取证，不能断言两栈都被模块覆盖。
[20] source_snapshot 为 dirty 工作树（repository_head 5422fad1…，tree sha 37745f8f…），本单元未按文件哈希核对未提交改动，不清理工作树。
- [21] 结构哈希变化的归因（DEX 重排/混淆改名/编译差异）尚未用两侧方法体哈希或指令比对确认；服务端 A/B 视觉变体若无结构变化，静态侧不可见，仍需真机或抓包补证。
[22] 真机验证全部缺失：detail（UGC/united/平板宽屏）与 pgc（旧入口/新入口）的功能命中日志均未采集，runtime_enabled 仍为 unknown。
- [23] 草稿 next_steps 中 comment/home/search/player/danmaku/story/mine 等条目属于其他单元，不在本复核范围，其未完成状态由对应单元记录。
[24] player 两路径与 danmaku_kotlin 缺少类名与方法签名级 diff：现有证据只能证明计数一致、指纹不同，无法区分混淆改名、DEX 重排与方法体真实变更。
- [25] 播放器与弹幕净化相关定位器/安装器源码（PlayerSpeedLocator、PlayerBufferLocator、SponsorPlayerLocator、DanmakuPurifyFeatureInstaller、DanmakuPurifyPolicy 等）本轮未读取，其对 9.24.0 的解析点与兜底分支仍未知。
[26] player_java_moss/player_kotlin_moss 边数偏低（2 与 3）是否源于接口分派未解析，未做补解析确认，不能据此判断协议消费者缺失。
- [27] danmaku_legacy 在目标与基线同时 absent，是否为家族归类口径问题（旧原生弹幕实现改名或迁入未登记包）尚未检索确认。
[28] 播放器与弹幕页的平板/宽屏布局、服务端开关与 A/B 视觉变体均无静态证据，需真机或抓包补证；不得宣称所有样式已穷尽。
- [29] 所有路径 runtime_enabled=unknown、module_coverage=requires_installer_review，缺少真机安装器定位日志，无法判断 Hook 是否实际生效。
[30] 源码快照为 dirty 工作树（repository_head 5422fad1…，tree sha 37745f8f…），本轮结论应按文件哈希追溯，未对可疑文件做未提交改动核对。
- [31] story_native 目标/基线未做类名与方法体哈希级差分，+1 类/+5 边的来源（新增类、类拆分或重排）仍未归因。
[32] story_kotlin 两侧 absent 的成因未确认：未检索宿主故事页实际类及其家族归属，跨家族消费者仅为假设，无直接证据。
- [33] 模块 StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller/Policy、PlayerStoryFreeDataPromotionAccess 的版本判定、挂载点与兜底分支本轮未读，9240300 是否落入覆盖区间未知。
[34] MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller 的成员定位名与目标类表的命中情况未比对，结构哈希变化对快照链路的影响未知。
- [35] mine_native（含 6 个 Compose 方法）与 mine_account_model 的并存关系、切换条件及平板/宽屏分支未读取，无法判断是否存在未登记样式。
[36] 两页所有路径 runtime_enabled=unknown、module_coverage=requires_installer_review，缺真机安装器命中日志与快照写入/查询记录，Hook 是否生效未验证。
- [37] 服务端 A/B 或实验开关导致的视觉变体在静态结构中不可见，story 与 mine 的页面形态差异仍需抓包或真机对照补证。
[38] prefetch 为有界摘录（每族两个类样本、每协议四个调用方样本），结论不得外推为全族等价，需全类清单复核。
- [39] 源码快照为 dirty 工作树（repository_head 5422fad1…，tree sha 37745f8f…），相关结论需按文件哈希追溯到具体版本后再定稿。

## 下一步

- [1] 导出 8 个家族基线与目标的类名+方法签名集合差集，仅对非空差集升级为样式候选（对应本次全部 8 条路径）。
[2] 对 comment 五路径与 dynamic 三路径分别录制真机安装器日志，确认 locator/binding catalog 实际解析到的类与方法。
[3] 对 comment_kotlin_moss / dynamic_kotlin_moss 在 KotlinMossChannel 解析点加计数日志，验证 KReplyMoss、DynamicMoss、KOpusMoss 等未登记协议是否被实际调用。
[4] 抓取评论接口的样式选择字段与动态页实验开关，确认 legacy_v2/native_legacy/native_next/native_exp3/compose 之间的切换条件及平板宽屏分支。
- [5] 读取 DynamicPurifyFeatureInstaller 与 CommentClassicStyleLocator 的挂载点选择逻辑，确认是按具体类还是家族级批量匹配。
[6] 复核 CommentNativeBindingCatalog 候选表与目标包 native_legacy/native_next/native_exp3 类清单的命中率。
[7] 按文件哈希追溯 dirty 工作树中模块源码与 repository_head 5422fad 的差异，避免依据未提交改动下结论。
[8] 对 E013/E015 抽样本在两个版本间比对 method_bodies_sha256 与方法签名，区分方法体重编译与签名/字段变化
- [9] 静态定位 search_compose 中 9240300 相对基线新增的 1 条外部调用边的两端方法与所属包，确认是否在 discover/main.data 命名空间
[10] 真机（9.24.0300）安装模块并开启首页隐藏项，记录 HomeFrameListHook 的 onScan/onApplied 是否触发及 before/after 数量
[11] 真机对比手机竖屏与平板/分屏两种布局下搜索首页推荐清理是否一致生效，并输出 delivery/state 是否为空、deliveryCandidateCount
[12] 读 SearchHomeRecommendPolicy.kt 与 SearchPurifyFeatureInstaller.kt 确认是否有宽屏/紧凑分支判断（本轮未读，保持未知）
- [13] 核对 search_java_moss 23 条实际调用边的调用方类是否在模块定位器与安装器名单内（当前仅知数量两侧一致）
[14] 按文件哈希追查 source_dirty 工作树中上述可疑文件的未提交改动，不使用工作树清理
[15] 用 family_evidence 分别对 target 与 baseline 重读 detail_theseus_ugc、detail_theseus_united、pgc_legacy、pgc_theseus，逐类比对类名与方法体哈希，区分改名与重编译。
[16] 对 detail_java_moss、detail_kotlin_moss、pgc_player_moss、pgc_view_moss 用 protocol_evidence 做两侧调用边目标签名对比，找出定义数远多于实际边数的未解析消费者。
- [17] 读 DetailViewPurifyFeatureInstaller、DetailModulePurifyFeatureInstaller/Policy、DetailUnitedModulePurify*/DetailUnitedPresentationPurify* 的版本判定与兜底分支，确认对两条详情家族的覆盖。
[18] 读 PgcAutoActivityPopupLocator、PgcAutoActivityPopupInstaller、PgcAutoActivityPopupPolicy，确认 legacy 与 theseus 并存栈是否都被覆盖及切换条件。
[19] 核对详情页是否存在未归类的旧原生/Compose/Opus 家族调用者（source_snapshot 的 unmapped_multi_path_candidates 中的 HostDetailSurfaces、VersionAdapter 等）与网络响应协议路径。
[20] 真机在详情页分别验证 UGC、united 两类内容与平板/宽屏形态，记录模块定位成功/失败日志。
- [21] 真机在 PGC 旧入口与新入口分别验证自动活动弹窗拦截与页面净化是否生效，并对齐服务端开关状态记录。
[22] 记录源码快照工作树为 dirty（repository_head 5422fad1…），所有结论以文件哈希为追溯依据，复核阶段不清理工作树。
[23] 对 9240200 与 9240300 的 player_java、player_kotlin、danmaku_kotlin 三族做类名与方法签名级 diff，判定指纹变化属重排/改名还是真实签名变更
[24] 在真机 9.24.0 安装模块，采集安装器定位日志，逐项记录播放器速度/缓冲/能力/赞助商/片尾推荐定位点是命中还是兜底
- [25] 读取 PlayerSpeedLocator、PlayerBufferLocator、SponsorPlayerLocator 等候选定位器源码，对齐目标版签名并标注兜底分支
[26] 读取 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy，确认其依赖的家族与挂载点，核实是否绑定 legacy 命名
[27] 全类清单检索 danmaku_legacy 特征（父类/回调接口/渲染短名），确认旧原生弹幕实现是否改名为其他包路径
[28] 对 danmaku_java_moss / danmaku_kotlin_moss 做接口分派补解析，识别未被解析的调用者，避免以边数误判覆盖率
- [29] 真机分场景验证：普通视频、宽屏/平板布局、开启与关闭模块对照，记录播放器与弹幕相关功能差异
[30] 记录服务端开关/AB 可能造成的视觉样式差异，静态不可见部分标注为未知并等待真机或抓包补证
[31] 对 story_native、mine_native、mine_account_model 分别做 target/baseline 类名与方法体哈希差分，输出净变化清单，明确哪些是改名等价、哪些是真实改动
[32] 核对 story_kotlin absent 是否为家族归类口径问题：检索宿主故事页实际类与 comment_compose/dynamic_legacy 中的故事相关消费者
- [33] 用模块源码中 MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller 的成员定位名逐一比对目标类表，标记缺失候选与兜底路径
[34] 对照 StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller/Policy、PlayerStoryFreeDataPromotionAccess 的安装条件与 VersionAdapter 版本分支，确认 9240300 是否落入覆盖区间
[35] 真机采集安装器安装/命中日志与我的页组件快照写入、查询记录，判定 Hook 是否实际生效
[36] 记录平板/宽屏与服务端开关条件下 story、mine 的页面形态，区分服务端 A/B 与结构候选
- [37] 补充未提交修改文件的哈希追溯，确保结论可对应到具体源码版本