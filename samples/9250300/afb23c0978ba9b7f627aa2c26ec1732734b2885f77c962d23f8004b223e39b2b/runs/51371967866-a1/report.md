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
| detail_theseus_united | 3785 | 62 | 3620 | static_invoke_observed |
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
| search_compose | 1553 | 354 | 1117 | static_invoke_observed |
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

{'added': 0, 'removed': 0, 'changed': 0}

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

本单元审计 tv.danmaku.bili 9.25.0（versionCode 9250300，sha256 afb23c09…，251.9MB，arm64-v8a）相对同版本号 9250200 基线（sha256 004b1348…，251.8MB）的评论页与动态页宿主适配情况。两页共 8 条登记路径（评论 5、动态 3）全部在目标与基线上均报 static_invoke_observed，类数、Compose 方法数与外部调用边数在两侧完全一致，仅结构指纹全部变化；资源变更计数为 0/0/0。协议侧评论 Java MOSS 50 定义/50 边、Kotlin MOSS 130 定义/25 边，动态 Java MOSS 134/134、Kotlin MOSS 382/27，两侧均无变化。因此本轮差异属于“同量结构、指纹不同”的信号，最可能来自混淆改名、DEX 重排或编译器变化，尚不能判定为新样式或新页面族；所有路径 runtime_enabled 均为 unknown、module_coverage 均为 requires_installer_review，complete_coverage=false。静态调用存在不证明真机启用，也不证明模块 Hook 生效，本报告不宣称任何路径适配通过；服务端 A/B 视觉变体在无结构变化时静态不可见，无法穷尽样式。源码快照为发布态未验证工作树（repository_head 5422fad1，working_tree_dirty=true，file_count 689），需按文件哈希追溯。

本单元覆盖 home（home_legacy、home_new_frame）与 search（search_native、search_compose）四条登记路径，样本 9.25.0(9250300) 对比基线 9250200。四路均被静态标记为 structure_or_call_path_changed，但四路的类数、Compose 方法数、外部调用边数与基线完全一致（E003、E004），仅 fingerprint 变化，且资源增删改计数为 0。因此当前证据只支持"结构哈希变化"，不足以判定样式改版；混淆改名、DEX 重排、编译顺序变化均可产生同类差异。search 的两条 Moss 协议定义数与实际调用边数与基线相同（E004），深挖样例显示 Kotlin Moss 命中类为新契约 polymer/app/search/v1，与未登记 searchMoss 家族并存（E014）。模块侧定位器依赖固定包名与短名池（E015）、新首页数据类构造器边界过滤（E017），这些锚点在指纹变化下存在漂移风险，但均属候选推断。全部路径 runtime_enabled=unknown、module_coverage=requires_installer_review，本报告不宣称任何适配通过；源码为脏工作树快照，需按文件哈希追溯。

本单元审计 tv.danmaku.bili 9.25.0(9250300) 相对 9250200 的 detail 与 pgc 两个登记页。静态矩阵显示：detail 页三条路径中 detail_legacy 为 absent（基线同为 absent），detail_theseus_ugc 与 detail_theseus_united 均为 static_invoke_observed，类数/Compose 方法数/外部调用边数与基线完全一致，仅结构指纹不同；pgc 页 pgc_legacy 与 pgc_theseus 均为 static_invoke_observed，计数同样与基线一致，仅指纹不同。资源变更计数为 0。因此本单元的变化全部属于“结构哈希变化但规模不变”的形态，不能直接判定为新样式或新路径，需先排除混淆改名、DEX 重排、编译器变化与重复包装层。所有路径 runtime_enabled 为 unknown、module_coverage 为 requires_installer_review，两页 complete_coverage 均为 false，明确不可宣称适配通过。预取证据未包含 detail/pgc 家族的类样本与方法体比对，也未包含模块侧该两页的定位器/安装器源码读取，故绝大多数 Hook 覆盖结论保持未知。

本单元仅覆盖 player 与 danmaku 两页（目标 9.25.0 / 9250300，基线 9250200，同包同证书）。player 两条登记路径 player_java（858 类/3119 外部调用边）与 player_kotlin（362 类/462 边）在两侧均 static_invoke_observed，类数与边数完全一致，仅 fingerprint 变化（player_java 1cc1b4c6…→fdcf2b46…，player_kotlin 983dd430…→f6830eb9…），属结构哈希变化而非可确认的新样式；player_java_moss(18 定义/2 边)与 player_kotlin_moss(34 定义/3 边)两侧计数不变，且 MOSS 定义数与实际调用边数不同单位，边缘极稀疏。danmaku 侧 danmaku_legacy 在目标与基线均为 classes=0 的 absent（空集合指纹 4f53cda1…，两侧一致），danmaku_kotlin 119 类/2 Compose 方法/114 边两侧计数一致、仅指纹 a2cef586…→25c51467… 变化；danmaku_java_moss 22 定义/20 边、danmaku_kotlin_moss 46 定义/14 边不变。资源变更计数全 0。变化均落在“结构或调用路径改变”一类，需人工复核，但静态侧面没有可判定的宿主语义变化。运行启用状态、安装器覆盖、服务端 A/B 与平板/宽屏样式全部未知，本报告不构成适配通过结论。源码快照为未提交工作树（head 5422fad1…，dirty=true），源码侧仅按文件哈希引用。

本单元覆盖 story 与 mine 两页，比较 9.25.0（9250300）与同版本号基线 9250200。静态矩阵显示 story_native 2065/39/2212、mine_native 205/6/47、mine_account_model 136/0/44，两侧三项计数逐项相同，但四个已观测族 fingerprint 全部改变；story_kotlin 两侧均为空族（fingerprint 4f53cda1…，evidence=absent），不能据此推断 Kotlin 版 story 实现消失。三族证据值均为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，故不宣称任何路径适配通过。规模不变而仅哈希变动，最可能为 R8 改名、DEX 重排或资源表顺序变化等非语义差异，需差分与真机验证才能区分样式候选与确认为新样式。全部登记协议为空，unregistered_protocols 中 StoryMoss、OpusMoss、MineMoss 的消费者未解析，跨家族路径静态不可见。本单元仅基于已下发预取证据，未做运行时验证。

## 各页面评估

### comment

评论页登记 5 条路径：legacy_v2（495 类/730 边/0 Compose 方法）、native_legacy（46/128）、native_next（4/13）、native_exp3（11/18）、compose（2192 类/187 Compose 方法/1115 边）。目标与基线的四项计数逐条相同，只有 fingerprint 全部改变（如 legacy_v2 9e5e5982→1898d27b，compose fb5a62dd→fbfc5e07），属同量结构差异，需优先排查混淆改名、DEX 重排与编译器变化，而非新样式。协议侧 comment_java_moss 50 定义配 50 条实际调用边、comment_kotlin_moss 130 定义仅 25 条实际调用边，说明 Kotlin MOSS 存在大量定义未被静态调用边覆盖，可能是接口派发或未激活分支，不能据此推断 Hook 覆盖。模块侧源码候选包含 CommentClassicStyleLocator、CommentClassicStyleFeatureInstaller、CommentNativeBindingCatalog、CommentComposeCopyBridge、CommentComposePurifyBridge、CommentKotlinPurifier、CommentReplyButtonFeatureInstaller 等定位器与安装器，但本轮未读取其具体匹配条件与兜底逻辑，因此各路径的安装器覆盖仍为 requires_installer_review，真机启用状态为 unknown。native_next 与 native_exp3 体量极小（4 类与 11 类），其存在只说明静态调用边被观察到，不说明用户可见页面仍在服务端开关下启用。

证据：E000, E001, E011

#### 路径：comment_legacy_v2

- 状态：static_invoke_observed
- 变化：类数 495、外部调用边 730 与基线一致，结构指纹由 9e5e59825e3b… 变为 1898d27b1dba…，属同量结构差异。
- 可能影响：若差异仅为混淆改名或 DEX 重排，经典样式定位器（CommentClassicStyleLocator/CommentClassicStyleFeatureInstaller）的可能影响有限；若涉及调用路径重排，经典样式 Hook 与复制桥可能匹配不到原方法。
- 验证：在真机 9250300 上打开视频评论区并强制经典样式，抓取定位器解析日志确认命中类与方法签名；对比基线同一签名的方法体哈希，区分改名与真实改动。
- 证据：E001, E011

#### 路径：comment_native_legacy

- 状态：static_invoke_observed
- 变化：46 类/128 边与基线一致，指纹由 4efd56f2… 变为 fa04c893…，仅结构指纹变化。
- 可能影响：46 类小体量原生评论绑定若被混淆改名，CommentNativeBindingCatalog 的绑定项可能失效，影响补充桥与回复按钮可见性。
- 验证：核对 CommentNativeBindingCatalog 登记的类名与目标 APK 中实际类是否存在；在真机旧原生评论区验证回复按钮与净化效果是否生效。
- 证据：E001

#### 路径：comment_native_next

- 状态：static_invoke_observed
- 变化：4 类/13 边与基线一致，指纹由 57b30706… 变为 c5df3d2a…，无计数变化。
- 可能影响：极小体量家族，可能为受限开关下的新原生试点；指纹变化可能只是常量池或序号重排，不足以推断样式升级。
- 验证：在真机确认是否存在对应开关或 A/B，抓取该类是否被实例化；若无调用则标记为未激活候选。
- 证据：E001

#### 路径：comment_native_exp3

- 状态：static_invoke_observed
- 变化：11 类/18 边与基线一致，指纹由 def7739e… 变为 28b4e4a5…，无计数变化。
- 可能影响：实验性原生评论路径，服务端实验开关静态不可见；指纹变化可能不影响样式，但模块若硬编码类名将依赖其稳定性。
- 验证：真机以实验账号进入评论区并记录实际渲染家族；结合服务端开关日志确认 exp3 是否被选用。
- 证据：E001

#### 路径：comment_compose

- 状态：static_invoke_observed
- 变化：2192 类/187 Compose 方法/1115 边与基线一致，指纹由 fb5a62dd… 变为 fbfc5e07…；抽样看到大量 Compose 注解合成类与序列化替身，属编译产物形态。
- 可能影响：Compose 评论卡是体量最大路径，混合了卡片动作枚举、路由 Kt 类与序列化器；CommentComposeCopyBridge、CommentComposePurifyBridge、CommentComposeViewAccess 依赖的节点访问若被重组可能失效。
- 验证：在真机 Compose 评论区验证复制与净化桥的挂载日志；用 Compose 语义树导出对比基线节点结构，确认 ViewAccess 兜底是否触发。
- 证据：E001, E011

### dynamic

动态页登记 3 条路径：dynamic_legacy（2012 类/53 Compose 方法/1440 边）、dynamic_compose（907/133/450）、dynamic_opus（891/41/270），目标与基线四项计数逐条相同，仅 fingerprint 全部变化（legacy fcce80bc→31f5243e，compose 0e7926c0→862b4fb9，opus 491adcec→71670595），同样指向混淆/DEX 重排类解释。deep 证据抽样显示 dynamic_opus 实际包含 kntr.app.following.opusDetail 下的状态机动作、商品链来源枚举、外部拦截器协程体，说明“opus”家族与图文动态详情共享状态机与拦截器，模块若只按列表卡片定位可能漏掉详情页消费者。协议侧 dynamic_java_moss 134 定义配 134 条调用边（全覆盖形态），dynamic_kotlin_moss 382 定义仅 27 条实际调用边，Kotlin 侧大部分定义在静态调用图中没有消费者，不能推出 Hook 覆盖；此外未登记协议中存在 KOpusMoss/OpusMoss、DynamicMoss、KFeedMoss 等动态相关协议，是否有跨家族消费者未知。模块侧 DynamicPurifyFeatureInstaller、DynamicPurifyPolicy、DynamicTabsFeatureInstaller、DynamicVideoTabPreference、KotlinDynamicMossWatch 与 HostAgentDynamicRpc 存在源码，但本轮未读取其匹配条件，故安装器覆盖为 requires_installer_review、运行态 unknown。平板/宽屏与服务工作开关未读取，保持未知。

证据：E000, E002, E012

#### 路径：dynamic_legacy

- 状态：static_invoke_observed
- 变化：2012 类/53 Compose 方法/1440 边与基线一致，指纹由 fcce80bc… 变为 31f5243e…，仅结构指纹变化。
- 可能影响：旧原生动态流是体量最大路径且已混入 53 个 Compose 方法，说明家族边界并不纯；DynamicPurifyFeatureInstaller 若按类名/方法名匹配，改名后可能出现净化遗漏。
- 验证：真机动态页开启净化，抓取安装器注册的 Hook 点与命中次数；对照目标 APK 类清单核查登记类名是否仍存在。
- 证据：E002

#### 路径：dynamic_compose

- 状态：static_invoke_observed
- 变化：907 类/133 Compose 方法/450 边与基线一致，指纹由 0e7926c0… 变为 862b4fb9…。
- 可能影响：Compose 动态卡依赖语义树与重组策略，指纹变化可能来自合成 lambda 重排；若节点访问按索引定位，隐藏/净化规则可能漂移。
- 验证：导出一份动态 Compose 语义树与基线对比节点路径；真机逐条验证净化策略 DynamicPurifyPolicy 的命中与兜底分支。
- 证据：E002

#### 路径：dynamic_opus

- 状态：static_invoke_observed
- 变化：891 类/41 Compose 方法/270 边与基线一致，指纹由 491adcec… 变为 71670595…；抽样显示含 opusDetail 状态机、商品链来源枚举与外部拦截器协程体。
- 可能影响：opus 详情页与动态列表共享状态机与外部拦截器，模块若只覆盖列表卡片，Opus 详情的手势/复制/跳转路径可能没有消费者；Kotlin MOSS 27/382 的边覆盖提示大量定义未被静态调用者引用。
- 验证：真机分别打开图文动态详情（Opus）与动态 Tab，记录两者实际使用的家族与开关；对 KOpusMoss/OpusMoss 协议定位调用点，确认是否存在跨家族消费者。
- 证据：E002, E012

### home

首页两条登记路径的计数与基线逐项相同（home_legacy 438 类/70 Compose 方法/304 外部调用边；home_new_frame 66 类/12/61），仅结构指纹变化（E003），且同签名、同包名、同 ABI、仅 126KB 体积差（E000）。因资源增删改为 0，指纹差异更可能来自 DEX 重排或轻微编译变化，而不是新样式；但无法从预取证据排除新增/改名方法。深挖 home_legacy 返回的类样例（EllipsisTailTextView、HomeTabReportPatchImpl$recordEnterTab$2 等）只证明该家族仍含主框架 View 与埋点实现，不证明模块 Hook 命中（E013）；home_new_frame 样例集中在 khome/vm/HomeFrameViewModel 的协程/Flow 内部类（E018），说明新框架仍有 ViewModel 状态流，但未读到运行开关。该家族模块侧依赖 HomeFrameListHook 在数据类全部构造器上做列表过滤，并要求 slot 字段类型为 List（E017），若宿主改字段类型或构造器签名即会静默失配；home_legacy 侧的 BottomBar/HomeBanner/HomeTopBar 等安装器虽在源码清单中，但本次未读取其定位逻辑，安装点覆盖仍是未知。结论：两路均为静态调用可观察，运行时启用与安装器覆盖待验证。

证据：E000, E003, E013, E017, E018

#### 路径：home_legacy

- 状态：static_invoke_observed
- 变化：类数 438、Compose 方法 70、外部调用边 304 与基线完全一致，仅 fingerprint 由 72090777… 变为 49a12672…（E003），资源变化为 0（E000）。
- 可能影响：无法归因为新样式；若为混淆改名或 DEX 重排，按类名/方法名定位的安装器（首页顶栏、Banner、底栏、卡片间距等）可能命中失败但不报错，导致净化功能静默不生效。
- 验证：用同一解析口径重读 9.25.0 与 9250200 的类清单与签名做逐类 diff（而非只比 fingerprint），确认差异是名称/顺序还是成员增删；随后在真机安装后开启模块日志，确认 home_legacy 各安装器 locate 结果与 Hook 回调是否触发。
- 证据：E000, E003, E013

#### 路径：home_new_frame

- 状态：static_invoke_observed
- 变化：类数 66、Compose 方法 12、外部调用边 61 与基线一致，仅 fingerprint 变化（E003）；样例类集中于 khome/vm/HomeFrameViewModel 及其 Flow 内部类（E018）。
- 可能影响：HomeFrameListHook 挂接 HomeTabData 类 slot 字段与全部构造器（E017），若宿主调整构造器集合或字段泛型，过滤与扫描逻辑会静默跳过；该路径是否在真机启用亦未知。
- 验证：对 HomeFrameTabLocator 的 ListSlot 定义核对宿主类字段名与泛型是否仍为 List；真机抓取构造器调用与 onApplied 回调日志，确认过滤是否实际生效。
- 证据：E003, E017, E018

### search

搜索两条路径的计数与基线相同（search_native 1138 类/1 Compose 方法/4119 边；search_compose 1553/354/1117 或 1118），差异仅在 fingerprint 与一条外部调用边（E004），属最弱级别的变化信号，不能认定为新样式。深挖 search_compose 返回的首批类样例是 Compose 注解合成类与空 `__<hash>Kt` 文件类（E016），只能说明家族包含 Compose 编译器产物，无法据此推断页面实现范围；样例为有界摘录，未读全量。协议侧 search_java_moss 与 search_kotlin_moss 的定义数（24/52）与调用边（23/18）均与基线一致（E004），但 Kotlin Moss 的调用方样例全部落在 kntr/app/search 仓库层，命中 KSearchMoss 的 <init>、searchAll、searchOGV、searchComic、searchReserve 等（E014），表明搜索请求已切换到 polymer/app/search/v1 契约，而 seed 中该家族及 SearchMoss(app/interfaces/v1)、KSearchMoss(app/search/v2) 均列入未登记协议，模块若仍按旧接口解析请求/响应将不命中。模块侧 SearchHomeRecommendLocator 依赖 com.bilibili.search2.api.SearchSquareType、SearchReferral$Guess、discover.* 短名池与 main.data.* 单字母类（E015），其 singleOrNull 语义使任何多出的候选都直接降级为未定位；同时该定位器以未混淆名 SearchDiscoverViewModel 与 a–z 命名空间为锚，若宿主混淆策略变化，定位会失败而非误挂。结论：两路静态调用可观察，运行时启用、安装器覆盖与协议消费方归属均待验证。

证据：E004, E014, E015, E016

#### 路径：search_native

- 状态：static_invoke_observed
- 变化：类数 1138、Compose 方法 1、外部调用边 4119 与基线一致，仅 fingerprint 变化（E004）；该路径未取得类样例。
- 可能影响：变化强度仅相当于重排或重编译，无法判定样式改动；原生搜索页的旧/新原生并存栈与切换条件未读到，模块对原生搜索的净化 Hook 命中性未知。
- 验证：补读 search_native 的类样例并对比基线的类名/方法签名集合，确认是否有成员增删；真机验证搜索页是否仍走该原生实现（可通过日志与现有 Hook 触发点确认）。
- 证据：E004

#### 路径：search_compose

- 状态：static_invoke_observed
- 变化：类数 1553、Compose 方法 354 与基线一致，外部调用边由 1118 降为 1117（E004），即少一条调用边；fingerprint 变化。
- 可能影响：少一条外部调用边可能来自内联/编译器优化或一处调用迁移，也可能影响模块对搜索请求或页面投递点的定位；Compose 页面若新增未归类调用者，现有 Hook 可能漏挂，但当前证据不足以确认。
- 验证：对比两版本该家族的外部调用边端点清单，定位消失的那一条边所属类与目标；并用 SearchHomeRecommendLocator.locate 在 9250300 上实际跑一次，记录 deliveryCandidateCount 是否为 1（E015）。
- 证据：E004, E015, E016

### detail

detail 页共三条登记路径。detail_legacy 目标侧 classes=0、compose_methods=0、external_invoke_edges=0，evidence 为 absent，基线与目标完全一致（指纹同为 4f53cda1…），因此这是“该家族在本版本不存在/未被识别”的状态，而不是“本版页面功能消失”的证据；absent 语义仅表示静态未观察到该家族，若宿主把旧版详情页实现整体迁入 theseus 包或经动态加载交付，静态矩阵同样会给出 absent，故需以类名迁移与安装器兜底为依据复核。detail_theseus_ugc 目标侧 classes=1592、compose_methods=22、external_invoke_edges=495，与基线逐项相等，但指纹由 8aef123b… 变为 26e20266…，属结构变化而规模不变，是混淆改名/DEX 重排/编译器产物的高度候选，不能据此断言 UGC 样式更新。detail_theseus_united 目标侧 classes=3785、compose_methods=62，调用边由基线 3621 变为 3620（少 1 条），指纹由 da1ca48f… 变为 89a1115c…，这是一处真实的调用边差异，需要定位究竟少了哪条边（可能是被内联、被删除或改为接口派发），不能用“规模不变”掩盖。两条协议 detail_java_moss（definitions 36 / edges 32）与 detail_kotlin_moss（definitions 88 / edges 38）在两侧完全相同，说明网络协议侧无结构变化，但运行时是否启用、是否有跨家族消费者（如动态/Opus/评论区共用 View/Reply 协议）预取未给出。模块侧候选源码大量存在 DetailViewPurify、DetailUnitedModulePurify、DetailUnitedPresentationPurify、DetailAppPromotion、HomeVerticalDetailRouting 等安装器/策略文件，但本单元未读取其定位点，因此 module_coverage 只能保持 requires_installer_review。上列为事实（计数与指纹）、推断（指纹变化成因）与待真机验证（运行启用）三类，不可混同。

证据：E000, E005, E012, E011

#### 路径：detail_legacy

- 状态：absent
- 变化：目标侧 classes=0、compose_methods=0、external_invoke_edges=0，指纹 4f53cda1… 与基线完全相同，两侧 evidence 均为 absent。
- 可能影响：静态未观察到该家族，无法说明旧版详情页在 9.25.0 被移除；若模块安装器仍按旧类名定位，可能整条路径静默不生效（需读取安装器确认）。
- 验证：在模块侧读取 DetailViewPurifyFeatureInstaller 与 VersionAdapter/HookEntry 的本版本条目，确认是否仍登记该类名；再用类名检索确认旧详情类是否已迁入 theseus 包或改为运行时下发；最后真机抓取安装期定位日志确认 absent 与“定位失败”是否同源。
- 证据：E000, E005

#### 路径：detail_theseus_ugc

- 状态：static_invoke_observed
- 变化：classes=1592、compose_methods=22、external_invoke_edges=495 与基线逐项一致，仅指纹由 8aef123b… 变为 26e20266…，属结构变化而规模不变。
- 可能影响：若为混淆改名或 DEX 重排，模块按短名/签名定位的 Hook 可能整体失配；若为真实样式重组，则模块的模块净化策略可能与新节点不匹配。两种影响方向相反，当前不可区分。
- 验证：对目标与基线做同名类的 method_bodies_sha256 逐类比对，统计“仅类名变、方法体不变”的比例；若比例极高判为改名/重排，否则抽样读取详情 UGC Compose 节点；随后用 DetailUnitedModulePurifyPolicy 的候选节点与实际结构对拍，并真机验证 Hook 命中。
- 证据：E005, E011

#### 路径：detail_theseus_united

- 状态：static_invoke_observed
- 变化：classes=3785、compose_methods=62 与基线一致，但 external_invoke_edges 由 3621 降为 3620，指纹由 da1ca48f… 变为 89a1115c…，存在一条真实调用边差异。
- 可能影响：丢失的调用边可能意味着某个被模块 Hook 的外部调用点被内联或改由接口派发，导致对应净化/推广屏蔽功能在该路径上不再触发；也可能仅是编译器内联，无功能影响。
- 验证：对两侧该家族的边集合做差集，定位减少的那条边的调用方与被调方；若被调方属于接口派发，则改用实现类定位复核；再在真机对 United 详情页抓取 Hook 命中与未命中日志，并核对 DetailUnitedPresentationPurifyPolicy 的节点是否仍被访问。
- 证据：E005, E012

### pgc

pgc 页两条登记路径均为 static_invoke_observed。pgc_legacy 目标侧 classes=215、compose_methods=0、external_invoke_edges=251，与基线逐项相等，但指纹由 dd4587c4… 变为 f155e1c3…；pgc_theseus 目标侧 classes=1579、compose_methods=70、external_invoke_edges=733，同样与基线逐项相等，指纹由 3cef0ee8… 变为 3c2dd61b…。两条路径的变化形态一致：规模不变、仅结构哈希变化，因此与 detail 页一样，优先级最高的工作是排除混淆改名、DEX 重排、编译器变化与重复包装层，而不是把它当作新样式。pgc_legacy 的 compose_methods=0 说明该家族在静态上不呈现 Compose 方法，若真机上旧版 PGC 页已切换到 Compose 实现，则该路径实际仍在运行的是 theseus 家族，legacy 的 static_invoke_observed 只代表存在静态调用，不代表该页在真机被启用。两条协议 pgc_player_moss（definitions 12 / edges 3）与 pgc_view_moss（definitions 14 / edges 7）在两侧完全相同，但调用边数明显小于定义数，说明协议方法多为未观察到的实现或通过接口/动态派发调用，不能用定义数推断覆盖。模块侧 PgcAutoActivityPopupFeatureInstaller 与 PgcAutoActivityPopupLocator 存在，但本单元未读取其定位条件（类名、构造器、版本分支）与兜底策略，故 module_coverage 保持 requires_installer_review。宽屏/平板分支、服务端开关与未归类调用者在本页证据中均未出现，记为未知。

证据：E000, E006

#### 路径：pgc_legacy

- 状态：static_invoke_observed
- 变化：classes=215、compose_methods=0、external_invoke_edges=251 与基线逐项一致，指纹由 dd4587c4… 变为 f155e1c3…，规模不变仅结构哈希变化。
- 可能影响：若为混淆改名或重排，PgcAutoActivityPopupLocator 按类名/字段定位可能失效并被判为不存在；若宿主已把旧版 PGC 页整体切换为 theseus 实现，则该路径在真机上可能不再被 Enter，模块的弹窗自动处理将依赖 theseus 路径覆盖。
- 验证：比对两侧同名类的 method_bodies_sha256 以判定是否为改名/重排；读取 PgcAutoActivityPopupLocator 的类名与版本分支常量，确认是否覆盖本版本；真机分别进入 legacy 与 theseus 形态的 PGC 页，抓取安装期定位日志与 Hook 命中日志，确认哪条路径实际被启用。
- 证据：E006

#### 路径：pgc_theseus

- 状态：static_invoke_observed
- 变化：classes=1579、compose_methods=70、external_invoke_edges=733 与基线逐项相等，指纹由 3cef0ee8… 变为 3c2dd61b…，规模不变仅结构哈希变化。
- 可能影响：Compose 方法数与调用边数未变，指向样式候选而非确认为新样式；但 PGC 页的播放器侧协议消费者（pgc_player_moss 定义 12 条仅观察到 3 条边）若通过接口派发，静态边减少不做判断，需真机确认播放页净化与弹窗逻辑是否仍命中原节点。
- 验证：对该家族两侧做同名类方法体哈希差集与重复包装层检测；读取 PgcAutoActivityPopupPolicy 的判定条件；在真机分别以普通与宽屏/平板配置进入 PGC theseus 页，验证弹窗抑制是否生效，并对 pgc_player_moss 的调用方做动态派发枚举。
- 证据：E006

### player

player 页登记两条路径且都真实存在。player_java 目标 858 类、0 Compose 方法、3119 条外部调用边、指纹 fdcf2b46…；基线同口径 858/0/3119/1cc1b4c6…。player_kotlin 目标 362/0/462/f6830eb9…；基线 362/0/462/983dd430…。两条路径类数与调用边数在 9.25.0→9.25.1 之间完全不变，只有结构哈希变化，因此“样式或实现发生实质迁移”缺少证据，更可能是同名重编、DEX 重排或方法体微调。协议侧 player_java_moss 18 定义/2 实际调用边、player_kotlin_moss 34 定义/3 实际调用边，两侧一致，说明这两个协议家族在宿主内的消费者非常稀少——定义数不等于调用边数，不可据此推导覆盖率，也不能把 34 个 Kotlin MOSS 定义理解成 34 处已接线调用。模块侧（PlayerBuffer/PlayerCapability/PlayerPopupPromotion/PlayerSpeed/SponsorPlayer 等 Locator 与 FeatureInstaller、DanmakuPurify 之外）均为静态源码，未验证安装器对 9250300 的版本分支是否命中，也未验证 Hook 在真机是否生效。path 的 module_coverage 标记为 requires_installer_review，runtime_enabled 为 unknown，故本页状态只能是“需安装器与运行期验证”，不能宣称适配通过。

证据：E000, E007

#### 路径：player_java

- 状态：static_invoke_observed
- 变化：类数 858、外部调用边 3119、Compose 方法 0 与基线一致，仅指纹由 1cc1b4c6… 变为 fdcf2b46…；同包同证书、资源增删改均为 0。
- 可能影响：调用面规模未变，无法据此判定宿主播放器 Java 侧样式或入口迁移；若指纹变化源自混淆改名或方法体微调，则依赖短名/签名的定位器可能仍命中，但需逐点验证。
- 验证：在 9250300 上安装模块后按播放器各功能（倍速、缓冲、画质、合流/赞助、结尾推荐）逐项开关，读取安装期定位日志中的命中类与方法签名，并与基线 9250200 同机对比；对 PlayerBufferLocator/PlayerSpeedLocator/SponsorPlayerLocator 的每次 locate 结果记录成功/失败。
- 证据：E007

#### 路径：player_kotlin

- 状态：static_invoke_observed
- 变化：类数 362、外部调用边 462、Compose 方法 0 与基线一致，仅指纹 983dd430…→f6830eb9… 变化；无新增或消失的类计数。
- 可能影响：Kotlin 播放器侧静态调用面未变，但哈希变化无法区分混淆改名、编译器版本差异与真实迁移；依赖类名/方法签名的 Kotlin 定位与 Hook 兜底是否存在覆盖缺口仍未知。
- 验证：收集模块安装期对 player_kotlin 家族候选类的解析日志，确认命名候选池是否仍能唯一命中；再在真机播放页触发对应功能，确认 Hook 回调实际执行（而非仅注册成功）。
- 证据：E007

### danmaku

danmaku 页两条登记路径状态不对称。danmaku_legacy 在目标与基线两侧均为 classes=0、调用边 0、证据值 absent，指纹为同一空集合指纹 4f53cda1…，说明该登记家族在当前静态口径下没有可归属的类；absent 只表示静态矩阵未观察到该家族结构，不等于旧版弹幕功能在页面中消失，也可能只是类被归入其它家族或命名规则不再匹配，需要最小补证任务确认。danmaku_kotlin 目标 119 类、2 个 Compose 方法、114 条外部调用边、指纹 a2cef586…；基线同口径 119/2/114/25c51467…，计数不变、仅结构哈希变化，同样不能推出新弹幕样式。协议侧 danmaku_java_moss 22 定义/20 实际调用边，danmaku_kotlin_moss 46 定义/14 实际调用边，两侧一致；Kotlin MOSS 定义 46 而调用边仅 14，说明大量定义在静态口径下无已解析消费者，不能视为已接线覆盖，也不能用定义数除以边数推算覆盖率。净化相关模块源码（DanmakuPurifyFeatureInstaller/Policy）为冻结工作树快照，未验证其对 9250300 的安装条件与运行期生效；未读到服务端开关、平板/宽屏或新旧弹幕并存栈的切换条件，故这些均记为未知。

证据：E000, E008

#### 路径：danmaku_legacy

- 状态：absent
- 变化：目标与基线均为 0 类、0 外部调用边，指纹同为 4f53cda1…（空集合指纹），无变化证据。
- 可能影响：静态矩阵中无可归属的旧版弹幕家族类，因此无法判断旧样式消费者是否仍存在、模块对旧弹幕的 Hook 是否有目标；不能断言旧弹幕功能已移除。
- 验证：最小补证：用同一命名规则的候选类列表在 9250300 与 9250200 上分别枚举归属，确认是分类规则未匹配还是类确实不存在；再在真机弹幕开关开启时观察旧样式渲染路径是否被调用。
- 证据：E008

#### 路径：danmaku_kotlin

- 状态：static_invoke_observed
- 变化：类数 119、Compose 方法 2、外部调用边 114 与基线一致，仅指纹由 a2cef586… 变为 25c51467…；资源增删改均为 0。
- 可能影响：弹幕 Kotlin 家族调用面规模未变，但哈希变化不能确认为新样式；两条 MOSS 协议定义多而实际调用边少（46/14、22/20），弹性存在未接线定义，模块净化 Hook 是否有跨家族消费者与兜底仍未知。
- 验证：在 9250300 上核对 DanmakuPurifyFeatureInstaller 的安装条件与目标签名是否命中，并逐项核对 danmaku_java_moss/danmaku_kotlin_moss 的实际调用边消费者是否落在已 Hook 的方法上；真机开启净化后验证单条弹幕过滤效果与失败回退。
- 证据：E008

### story

story 页登记两条路径：story_native（2065 类、39 个 Compose 方法、2212 条外部调用边）与 story_kotlin（两侧均为 0 类，fingerprint 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945，evidence=absent）。story_native 与基线的计数逐项相等，但 fingerprint 由 7514b75c… 变为 936f91ef…；在同版本号、同签名证书、同 ABI 且包体仅差约 127KB 的前提下，这更像 R8 短名映射或 DEX 重排造成的哈希漂移，而非新增或删除样式类，但也可能是既有类方法体或字段描述符被改写而计数不变，属未排除的反例。story_kotlin 的 absent 只能说明该选择规则下未观测到 Kotlin 家族形态，不能推出页面功能消失或该实现被移除，需复核子族划分规则。相关模块源码（StoryActionIconsFeatureInstaller/Policy、StoryPurifyFeatureInstaller、HomeVerticalDetailFeatureInstaller/Routing、PlayerStoryFreeDataPromotionAccess）位于冻结的脏工作树中，未逐一审阅其解析点，因此对 Hook 覆盖保持未知。story 未登记任何协议，unregistered_protocols 中 StoryMoss/KStoryMoss、OpusMoss/KOpusMoss 的调用方未解析，旧/新原生并存、服务端开关与服务端 A/B 分支静态不可见，属明确未知。结论：两路径均保持静态观测状态，运行期启用与安装器覆盖需真机验证。

证据：E000, E009, E012

#### 路径：story_native

- 状态：static_invoke_observed
- 变化：类数 2065、Compose 方法 39、外部调用边 2212 与基线逐项相同，仅 fingerprint 由 7514b75c… 变为 936f91ef…。
- 可能影响：若变化仅为改名或 DEX 重排，按短名或签名定位的 StoryActionIcons、StoryPurify、HomeVerticalDetail 安装器可能仍命中，也可能因短名漂移而未命中；无源码级解析点核对，无法判定 Hook 是否覆盖到实际调用点。
- 验证：对两侧按相同规则导出类短名与字段/方法签名差分，归入改名、顺序变化、真实结构变更三类；再真机冷启 story 页查看各安装器的目标解析结果。
- 证据：E000, E009

#### 路径：story_kotlin

- 状态：absent
- 变化：两侧均为 0 类、0 Compose 方法、0 调用边，fingerprint 恒为 4f53cda1…，未随版本变化。
- 可能影响：该项 absent 只表示在当前家族选择规则下未观测到 Kotlin story 实现，不代表该实现不存在或功能消失；对模块而言是否存在需要 Hook 的 Kotlin 侧路径仍为未知。
- 验证：复核 story 子族划分规则与命名特征，确认 Kotlin 实现是被并入了 story_native 还是完全未纳入选择范围；不要以 absent 作为功能缺失的结论。
- 证据：E009

### mine

mine 页登记两条路径：mine_native（205 类、6 个 Compose 方法、47 条外部调用边）与 mine_account_model（136 类、0 个 Compose 方法、44 条外部调用边）。两条路径与基线的计数逐项相等，仅 fingerprint 变化（mine_native 0e57ba1e…→4509b5f2…，mine_account_model c767be2b…→0fbe047e…）。mine_account_model 无 Compose 方法，性质上是模型/数据层族，其指纹变化对纯结构哈希而言同样可能是改名的副产物，但字段级改写在此类族中更可能不改变计数，故不能直接排除语义变化。模块侧存在 MineComponentFilterFeatureInstaller、MineComponentSnapshot 及 HostBridge/QueryClient/Contract/Store、MineVipFeatureInstaller、HostMineReadingCard 等冻结源码，工作树为 dirty，需按文件哈希追溯；本次未读取其解析实现，因此快照抓取点、VIP 判定点是否依赖字段名属未知。mine 未登记任何协议，unregistered_protocols 中 MineMoss、KMineMoss 的消费者未解析，我的页旧/新原生、组件化与平板宽屏布局的并存栈和切换条件静态不可见。资源变化计数全为 0，说明资源表层面无增删改。结论：两路径保持 static_invoke_observed，运行期启用、安装器覆盖与快照一致性均待真机验证，不作适配通过结论。

证据：E000, E010

#### 路径：mine_native

- 状态：static_invoke_observed
- 变化：类数 205、Compose 方法 6、外部调用边 47 与基线完全相同，仅 fingerprint 由 0e57ba1e… 变为 4509b5f2…。
- 可能影响：若为改名或 DEX 重排，组件过滤与 VIP 相关 Hook 可能仍命中；若既有方法体被改写，则可能出现安装器命中但行为未生效的情况，当前静态证据无法区分。
- 验证：对两侧导出 mine_native 类短名与方法签名差分；真机进入我的页查看 MineComponentFilterFeatureInstaller 与 MineVipFeatureInstaller 的解析结果与失败原因。
- 证据：E000, E010

#### 路径：mine_account_model

- 状态：static_invoke_observed
- 变化：类数 136、Compose 方法 0、外部调用边 44 与基线相同，仅 fingerprint 由 c767be2b… 变为 0fbe047e…；该族不含 Compose 方法，属模型层。
- 可能影响：MineComponentSnapshot 与 HostMineReadingCard 等链路若依赖模型字段名或构造器形状，字段级改写可在计数不变的情况下导致快照可读但取值为默认，表现为组件缺项或过滤失效；当前未读源码，影响为推断。
- 验证：对 mine_account_model 做字段描述符与方法签名级差分；真机比对宿主组件原始条数、快照返回条数与过滤生效条数三项，并核对会员账号下 VIP 标识与阅读卡片渲染。
- 证据：E010, E000

### F001：两页 8 条路径仅见“同量结构+指纹变化”，不足以定性为新样式
事实：评论 5 条与动态 3 条路径在 9250300 与 9250200 之间的类数、Compose 方法数、外部调用边数逐条完全一致，仅 fingerprint 不同（如 E019 中 comment_compose fb5a62dd→fbfc5e07、comment_legacy_v2 9e5e5982→1898d27b；E020 中 dynamic_legacy fcce80bc→31f5243e）。“仅计数相同、指纹不同”这一判定本轮只对两页附带的家族摘要成立，未被方法签名全集 diff 验证。推断：最符合混淆改名、DEX 重排、编译器变化或重复包装层，而非新页面族出现；结构哈希变化不等于新样式。反例：若后续抽取的方法签名集合出现新增/缺失，或方法体哈希成片变化，则可能有真实结构改动；同量也可能是新增与删除相互抵消。
反例与替代解释：方法体哈希一致而仅类名/序号变化 → 混淆或重排；方法体哈希也不同 → 再区分编译器变化与功能改动。路径核实为同一实现被重新归类也能产出同量不同指纹。
建议：对每条变化家族各抽 5–10 个关键方法签名与方法体哈希与基线逐项对比，先判定是改名/重排还是语义改动，再决定是否更新定位器映射；不要以指纹变化为据直接改适配逻辑。
证据：E000, E001, E002, E019, E020

### F002：评论 Compose 家族混有路由/序列化/合成产物，Compose 桥的定位方式与兜底未读，需真机复核
事实：E011 的 comment_compose 目标侧抽样含 CardReportAction 枚举、kntr/common/comment/publisher/api 下带 serializer 的序列化替身、route/__1278d91eb8…Kt 路由类与 $annotationImpl$…Composable$0 合成类；E019 重读同一家族计数一致。推断：该家族是编译产物混合体，若模块按类名模式或 Compose 方法数定位，改名/重排后可能误命中或漏命中；但 CommentComposeViewAccess、CommentComposePurifyBridge 的具体匹配条件本轮未读，因此定位依赖类名还是语义树为未知，不能断言会失效。反例：若桥接基于运行时 View/语义树访问，则类名产物变化无影响。
反例与替代解释：定位基于语义树/View 层级时该发现可推翻；挂载次数为 0 则说明真机未启用该路径而非定位失效，需与 A/B 状态一并判读。
建议：读 CommentComposeViewAccess 与 CommentComposePurifyBridge 的匹配条件与兜底分支；真机记录 Compose 桥挂载次数与兜底触发次数，并对比基线语义树节点路径。
证据：E001, E011, E019

### F003：动态 Kotlin MOSS 已有 legacy 与 compose 两家族消费者，opus 详情侧消费者与模块覆盖仍未确认
事实：E012 显示 dynamic_opus 抽样为 kntr.app.following.opusDetail 下 OpusDetailAction 状态机动作、OpusDetailCardGoodsLinkSource 枚举与 CompositeExternalInterceptor 协程体；E022 显示 dynamic_kotlin_moss 的 12 条调用者样本分布在 dynamic_legacy（followinglist/service/x 调 KDynamicMoss.subscriptionClick）与 dynamic_compose（kntr/app/following/followinglist/data/b 调 dynAll/dynTab/dynVideo/dynDetails/dynFriend 等），样本中未出现 opusDetail，故 opus 详情是否经 KOpusMoss/OpusMoss 消费未知。dynamic_kotlin_moss 382 定义/27 边、dynamic_java_moss 134/134，少边可由序列化重载与接口派发解释，不能推出 Hook 覆盖；未登记协议含 KOpusMoss/OpusMoss、DynamicMoss、KFeedMoss。推断：模块动态净化若只挂列表侧，opus 详情路径可能无消费者，但 DynamicPurifyFeatureInstaller 匹配条件未读，属假设。
反例与替代解释：若真机详情页日志显示命中同一安装器注册点，则跨家族缺口不存在；日志为空也可能因服务端开关关闭，需记录开关状态再判读。
建议：真机分别进入动态 Tab 与图文动态详情页，记录实际家族与协议，统计 KotlinDynamicMossWatch/HostAgentDynamicRpc 命中；读 DynamicPurifyFeatureInstaller/DynamicPurifyPolicy 核对是否覆盖 opusDetail 与外部拦截器边界；对 KOpusMoss 定位调用点。
证据：E002, E012, E020, E022

### F004：四路径计数完全一致、仅指纹变化：应优先按混淆/重排解释，而非新样式
home_legacy(438/70/304)、home_new_frame(66/12/61)、search_native(1138/1/4119)、search_compose(1553/354/1117) 的类数、Compose 方法数、外部调用边数均与基线逐项相同，唯一系统性差异是 fingerprint（E003、E004）；资源 added/removed/changed 全为 0（E000）。search_compose 仅外部调用边少 1（1118→1117），是唯一可量化的成员级差异。深挖得到的类样例（E013、E016、E018）显示家族内部仍是同一批命名空间（tv.danmaku.bili.ui.main2、kntr/app/search、tv.danmaku.bili.khome.vm），没有出现新包或新框架痕迹。据此，当前结构变化不足以支持“新样式”结论；指纹对类顺序、常量池与编译顺序敏感。
反例与替代解释：若逐类签名 diff 显示出现新类或方法签名增删、或调用边端点集合有大面积替换，则“重排/重编译”解释被推翻，应按真实结构变化处理；反之若 diff 仅表现为名称映射与顺序调整，则维持本结论。类样例为有界摘录，不能代表全量实现。
建议：在 9250300 与 9250200 上分别导出该家族全部类的名称+方法签名集合做逐项 diff，并记录新增/删除/改签名的具体条目，替代仅比较 fingerprint 的判定方式。
证据：E000, E003, E004, E013, E016, E018

### F005：搜索 Kotlin Moss 调用方落在 polymer/app/search/v1 契约，模块是否解析该契约未证
search_kotlin_moss 的调用方样例集中在 Lkntr/app/search/aggregate/repository/a 等 kntr/app/search 仓库层类（E014），被调方为 Lcom/bapis/bilibili/polymer/app/search/v1/KSearchMoss，已观察方法含 <init>(KCallOptions,…)、searchOGV、searchAll，签名字典中还存在 searchAddReserve 的 polymer 契约重载（E014）；而 seed 未登记协议清单同时含 polymer/app/search/v1、app/interfaces/v1、app/search/v2 三套 KSearchMoss/SearchMoss，说明多契约并存。定义数 52、实际调用边 18 与基线一致（E004），故这不是本版新增迁移，而是模块可能尚未覆盖的既有形态。KotlinMossChannel/KotlinMossReplyBridge 本轮未读，52 个定义与 18 条边不可相除推覆盖率，其余 34 个未观察定义可能是接口派发或未激活分支，均未判定。
反例与替代解释：若 module_source 显示已按 polymer/app/search/v1 契约注册并覆盖已观察方法，则"模块未覆盖"被推翻，问题降级为家族登记缺失；若这些调用方在真机不被搜索页触发（服务端开关或仅特定入口），适配影响面显著缩小。
建议：读取 KotlinMossChannel.kt 与 KotlinMossReplyBridge.kt，核对是否注册 polymer/app/search/v1 的 KSearchMoss 及已观察方法名；对未观察定义抽查调用点区分接口派发与未激活分支；补齐后将该家族登记进协议表，并在真机搜索一次记录未匹配协议日志。
证据：E004, E014

### F006：搜索净化定位器以固定包名与单字母短名池为锚，候选歧义即整体降级（未验证）
SearchHomeRecommendLocator 以 com.bilibili.search2.api.SearchSquareType、SearchReferral$Guess、discover.<a–z 与 SearchDiscoverViewModel> 及 main.data.<a–z> 为全部锚点，并把候选数记入 deliveryCandidateCount 以区分"宿主没有该结构"与"候选歧义"（E015，摘录未含 locate 主体，唯一匹配/singleOrNull 语义需按完整源码复核）。该文件自述约 20 个根类 × 36 个后缀≈700 次安装期一次性类加载探测。在计数不变而 fingerprint 变化的版本间，这类按名枚举最易出现多出/缺少一个候选的静默降级，但目前没有任何证据显示 9250300 上候选集实际改变。E016 的 __<hash>Kt 合成类位于 kntr/app/search 命名空间，与 com.bilibili.search2.discover 不同包，"合成类污染枚举"只是未经证实的可能，不应作为结论。
反例与替代解释：若真机 locate 返回非 null 且 deliveryCandidateCount==1，则降级风险不成立；若 discover 包在 9250300 未做短名混淆或候选集与基线相同，改名/合成类风险同样被削弱。
建议：在 9250300 真机以调试入口打印 SearchHomeRecommendLocator.locate 的返回值、deliveryCandidateCount 与候选类名列表，并与 9250200 同口径对比；同时读取该文件 locate 主体确认唯一匹配判定与兜底分支。
证据：E004, E015, E016

### F007：detail_theseus_united 存在 1 条调用边净减少，需定位缺失边而非按规模不变放过
事实（E005）：目标侧 detail_theseus_united 的 classes=3785、compose_methods=62 与基线一致，但 external_invoke_edges 由 3621 降为 3620，指纹同时由 da1ca48f… 变为 89a1115c…；同页 detail_theseus_ugc 的 1592/22/495 三项全等，仅指纹变化。推断：同页两家族中只有 united 出现边净减少，说明这不是对称的 DEX 重排扰动，而是局部调用结构变动——可能是某条外部调用被内联、被删除，或改为接口/反射派发导致静态边不再解析。若丢失的边正是模块所 Hook 的净化/推广节点的调用方，对应功能可能在 United 详情路径上静默失效；若为内联或派发改写，则功能可能仍正常。本单元未读取 DetailUnited*Policy/Installer 源码，也未获得运行日志，故以上仅为候选推断，runtime_enabled 仍为 unknown。
反例与替代解释：若差集显示减少边的被调方是无关的协程/日志类方法，或该类方法在目标 APK 中仍存在但被内联到同一方法体内，则“可能影响净化节点”的推断被推翻；若为接口/反射派发改写，静态边减少不代表功能缺失；纯类名重排应保持边总数不变，故“纯重排”解释与实测少 1 条不符；若真机日志显示 united 路径净化 Hook 全部命中，则影响推断降为无功能影响。
建议：对两侧该家族导出调用边集合并做差集，锁定减少边的调用方→被调方签名；若被调方为接口或抽象方法，改由其实现类定位复核；读取 DetailUnitedPresentationPurifyPolicy 与 DetailUnitedModulePurifyPolicy 的节点常量，与该边比对是否同一节点；最后在真机 United 详情页抓 Hook 命中/未命中日志完成可执行验证。
证据：E005, E000

### F008：detail_theseus_ugc 与 pgc_legacy/pgc_theseus 均为计数不变仅指纹变化，须先排除改名重排再谈样式候选
事实（E005、E006）：detail_theseus_ugc（1592/22/495）、pgc_legacy（215/0/251）、pgc_theseus（1579/70/733）三条路径的类数、Compose 方法数、外部调用边数与基线完全相同，而三个结构指纹全部变化；两条 PGC 协议 pgc_player_moss（定义 12/边 3）与 pgc_view_moss（定义 14/边 7）两侧一致。E000 仅提供样本“同版本号两个构建”的元数据，不构成结构证据，本发现的结构断言只依据 E005/E006。推断：如此一致的“计数不动、哈希动”形态，首要解释是混淆改名、DEX 重排、编译器版本变化或重复包装层，而不是新样式落地；若真为新样式，至少应看到 Compose 方法数或调用边数的方向性变化。需强调：定义数与调用边数不是同一单位，12/3 与 14/7 的差额只说明存在未被观察到的接口/动态派发或未激活分支，不能相除当作覆盖率，也不构成对 PGC 播放/观看路径已覆盖的判断；detail_theseus_united 的单条边差异已单列，不在本条内合并。
反例与替代解释：若逐类比对显示大量方法体哈希同时改变且类名稳定，则“纯改名重排”解释被推翻，应升级为新样式候选；若宿主改为服务端下发动态组件（静态类数不变、运行时加载新实现），则静态不变不代表无新样式，需真机抓包与动态类加载日志补证；若服务端 A/B 仅改视觉而无结构变化，静态矩阵本就不可见，不能据此宣称样式已穷尽。
建议：对这三条路径做同名类 method_bodies_sha256 逐类比对，统计“类名变而方法体不变”的比例并检查同名重复包装类；只有方法体出现实质变化后才升级为样式候选分析。同时读取 VersionAdapter/VersionAdapterContract 与 HookEntry，确认 9250300 是否有显式适配条目还是仅走兜底分支；对两条 PGC 协议枚举调用方，区分接口派发与未实现方法。
证据：E005, E006, E000

### F009：player 两路径仅结构哈希变化，规模不变，无法确认新样式或调用面迁移
事实：目标 9250300 的 player_java 为 858 类/3119 外部调用边、player_kotlin 为 362 类/462 边，与基线 9250200 完全一致；仅 fingerprint 分别由 1cc1b4c6…/983dd430… 变为 fdcf2b46…/f6830eb9…，资源增删改均为 0，同包同证书。推断：类数与边数不变而哈希变，最可能的解释是混淆改名、DEX 重排或编译器/方法体微调，而非播放器结构与调用路径重排；但由于指纹不区分来源，无法排除局部方法签名替换后 Locator 短名池仍能命中的“假阳性匹配”。这直接关系到 player 页的 module_coverage=requires_installer_review 与 runtime_enabled=unknown，静态层面既不能证明也不能否证适配。
反例与替代解释：若安装期日志在两侧命中完全相同的类与方法签名，则“调用路径变化”可被削弱为纯重编；若某一 Locator 在 9250300 上落到不同类或候选数大于 1，则升级为真实的定位漂移。若真机 Hook 回调从未触发（即使注册成功），则说明变化在运行期才体现，需改按功能触发路径排查。
建议：下一次验证：在 9250300 真机上抓取安装期定位日志，对 PlayerBufferLocator、PlayerSpeedLocator、SponsorPlayerLocator、PlayerPopupPromotionLocator 的每次 locate 记录命中类名、方法签名与候选数；用 9250200 同机日志做同口径对照，确认候选池是否唯一命中且调用点仍为播放器入口。
证据：E007

### F010：danmaku_legacy 双向 absent 属分类口径未见，非功能消失；danmaku_kotlin 仅哈希变化，Kotlin MOSS 定义多而实连少
事实：danmaku_legacy 在目标 9250300 与基线 9250200 均为 0 类/0 外部调用边、evidence=absent，指纹同为空集合指纹 4f53cda1…；danmaku_kotlin 两侧均为 119 类/2 Compose 方法/114 外部调用边，仅指纹 a2cef586…→25c51467…；协议侧 danmaku_java_moss 22 定义/20 边、danmaku_kotlin_moss 46 定义/14 边，两侧一致。推断一：absent 反映静态分类口径下无可归属类，可能是类被归入其它家族或命名规则不再匹配，不能推出旧弹幕样式在宿主消失。推断二：danmaku_kotlin 计数完全不变，故其指纹变化同样不能归因为新样式，混淆改名/DEX 重排即可解释。推断三：Kotlin MOSS 46 个定义仅 14 条已解析调用边，多数定义在静态层面无消费者证据；若模块按定义数或家族名假定覆盖范围，会高估实际接线面。定义数与调用边数属不同单位，任何比例推算都不成立，且静态边不代表运行期启用。
反例与替代解释：若枚举能在 9250300 找到与基线同名同签名的弹幕类但未被归入 danmaku_legacy，则 absent 是分类口径问题，应修订登记而非判定样式变更；若调用方全部落在已 Hook 签名之外，则净化功能存在跨家族覆盖缺口；若真机过滤正常但静态边稀疏，说明消费经接口分发，静态边数低估实际使用；若两侧 danmaku_kotlin 类名与方法签名集合完全一致，则哈希变化可判为纯重编。
建议：最小补证：(1) 用与基线相同的候选命名规则在两侧枚举 danmaku 相关类归属，判定 absent 是分类规则失效还是类真不存在；(2) 逐条核对 danmaku_java_moss(20 边)/danmaku_kotlin_moss(14 边) 的调用方是否落在 DanmakuPurifyFeatureInstaller 实际 Hook 的方法签名上（该安装器源码本轮未读，需先读其安装条件与版本分支）；(3) 真机开启净化，观察单条弹幕过滤与失败回退。
证据：E008, E000

### F011：story 与 mine 登记族计数不变仅指纹改变，成因未定，需按类名/签名级差分归因后再谈新样式
事实：story_native 2065 类/39 Compose 方法/2212 外部调用边、mine_native 205/6/47、mine_account_model 136/0/44，在 target 与基线之间逐项相等，仅 fingerprint 变化（E009、E010）；同包名、同签名证书、同 ABI，APK 体积仅差约 127KB（E000），resource_change_counts 为 added/removed/changed 全 0。推断：同版本号两次构建的指纹漂移最可能来自 R8 短名映射、DEX 方法排序或资源表顺序，而非新增/删除样式类；但这只是候选解释，本轮取证未提供类短名、字段描述符或方法体哈希差分，不能排除既有类方法体或字段描述符被改写而计数保持不变的语义变化，尤其 mine_account_model 为无 Compose 方法的模型族，字段级改写天然不改计数。另需注意：E012 显示的 dynamic_opus 族（891 类/41 Compose 方法/270 边）是包内并存家族，但其调用方是否与 story 路径共享同一 MOSS 消费者未解析，未登记的 StoryMoss/KStoryMoss、OpusMoss/KOpusMoss 消费者仍属未知而非无影响。方法定义数与调用边数是不同单位，禁止相除推导覆盖率；两侧 runtime_enabled 均为 unknown、module_coverage 均为 requires_installer_review，故本条不宣称适配通过，也不宣称样式未变。
反例与替代解释：若差分显示三族类短名集合与字段/方法签名两侧完全一致、仅顺序或短名映射不同，则支持「非改版」解释，指纹差异可归为构建噪声；若差异集中在 mine_account_model 字段签名或 story_native 方法签名/方法体上，则应升级为 static_evidence 并对相应定位器与 Hook 解析点做专项审阅；若差分无差异但真机日志显示安装器未命中，则问题在定位器覆盖与兜底而非宿主结构。
建议：以相同选择规则分别导出 target 与基线三族（story_native、mine_native、mine_account_model）的类短名、字段与方法签名清单做差分，并抽样 5–10 个关键类的 method_bodies_sha256 对拍，把差异归入改名、顺序变化、真实结构变更三类；仅对第三类启动模块源码审阅并记录所读文件哈希。差分结论作为后续是否升级为样式候选的唯一依据。
证据：E000, E009, E010, E012

### F012：mine 快照与 VIP 链路是否依赖宿主模型字段未读源码确认，需真机核对条目一致性与字段取值
事实：mine_account_model 为 0 个 Compose 方法的 136 类模型族，fingerprint 由 c767be2b… 变为 0fbe047e…（E010）；mine_native 为 205 类/6 Compose 方法/47 边，fingerprint 由 0e57ba1e… 变为 4509b5f2…，两者计数与基线逐项相等。冻结工作树（working_tree_dirty=true，repository_head 5422fad1…）中存在 MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineComponentSnapshotHostBridge、MineComponentSnapshotQueryClient/Contract/Store、MineVipFeatureInstaller 与 HostMineReadingCard，但本轮复核未读取其中任何文件，因此无法确认快照抓取是否遍历模型字段/构造器、VIP 判定是否依赖字段名——「若字段名或构造器形状变化则快照可读但取默认值、表现为组件缺项或过滤失效」只是推断。反例：若指纹变化仅来自 DEX 重排且字段签名两侧一致，模型语义未变，本项应降级为无运行期预期差异。另 mine 未登记协议，unregistered_protocols 中 MineMoss/KMineMoss 的消费者未解析，旧/新原生并存、平板宽屏与服务端开关分支静态不可见，属未知而非无影响；服务端 A/B 无结构变化时静态不可见，不能宣称样式已穷尽。
反例与替代解释：若字段级差分证明 mine_account_model 签名两侧完全一致，则推翻模型层影响推断；若真机日志显示安装器未命中任何目标类而非数据取值异常，则问题位于定位器覆盖与兜底路径，应转向定位器与兜底审阅；若安装器命中且取值正确，则本条降级为无运行期差异。
建议：先读 MineComponentSnapshot 与 MineVipFeatureInstaller（按文件哈希记录），确认其抓取点与判定点分别依赖类名、方法签名还是字段名；再真机进入我的页触发一次快照，同时记录宿主组件原始条数、快照返回条数、过滤生效条数三项比对，并用会员账号核对 VIP 标识与阅读卡片渲染，结果标注为运行期验证而非适配结论。
证据：E010, E000

## 重点项独立复核

同一模型以独立上下文复核；不代表人工审查或真机验收。

### 复核页面：comment
评论页 5 条登记路径（legacy_v2 495 类/730 边、native_legacy 46/128、native_next 4/13、native_exp3 11/18、compose 2192 类/187 Compose 方法/1115 边）在 E001 目标与基线两侧四项计数逐条完全相同，仅 fingerprint 改变（legacy_v2 9e5e5982→1898d27b、native_legacy 4efd56f2→fa04c893、native_next 57b30706→c5df3d2a、native_exp3 def7739e→28b4e4a5、compose fb5a62dd→fbfc5e07），E019 重读结果一致，资源增删改为 0/0/0。这仅支持“结构哈希变化”，混淆改名、DEX 重排、编译器变化或重复包装层均可产生同类差异，不能判定为新样式，也不能反推页面功能变化。协议侧 comment_java_moss 50 定义/50 边、comment_kotlin_moss 130 定义/25 边（E001、E021），Kotlin 侧调用者集中于 comment_compose 的 KReplyMoss（card/data、imageviewer、page/data 仓库协程体），说明少边来自序列化/默认参数重载而非覆盖结论，定义数与调用边数不可相除。compose 抽样（E011）显示 CardReportAction 枚举、publisher/api 序列化替身、route/__1278d91eb8…Kt 与 $annotationImpl$ 合成类，属编译产物形态，家族边界不纯。全部路径 runtime_enabled=unknown、module_coverage=requires_installer_review，未读 CommentClassicStyleLocator、CommentComposeViewAccess 等匹配条件与兜底，也不含平板/宽屏与服务端开关证据。native_next（4 类）与 native_exp3（11 类）仅为静态调用边被观察到，真机启用未知。
证据：E000, E001, E011, E019, E021

### 复核页面：dynamic
动态页 3 条路径（legacy 2012 类/53 Compose 方法/1440 边、compose 907/133/450、opus 891/41/270）在 E002 与 E020 两侧四项计数完全相同，仅指纹改变（legacy fcce80bc→31f5243e、compose 0e7926c0→862b4fb9、opus 491adcec→71670595），与评论页同一形态，只支持结构哈希变化。opus 抽样（E012）显示 kntr.app.following.opusDetail 下状态机动作、OpusDetailCardGoodsLinkSource 枚举与 CompositeExternalInterceptor 协程体，并经 E022 确认动态 Kotlin MOSS 调用者分布在 dynamic_legacy（followinglist/service/x 调用 KDynamicMoss subscriptionClick）与 dynamic_compose（kntr/app/following/followinglist/data/b 调用 dynAll/dynTab/dynVideo/dynDetails 等），存在跨家族消费者，但 opus 详情是否复用该协议尚无调用边证据。dynamic_kotlin_moss 382 定义仅 27 边（E002、E022），少边与序列化重载、接口派发均可解释，不能推出 Hook 覆盖；dynamic_java_moss 134/134。未登记协议含 KOpusMoss/OpusMoss、DynamicMoss、KFeedMoss，实际调用方未知。模块侧未读 DynamicPurifyFeatureInstaller/DynamicPurifyPolicy 匹配条件，故 module_coverage 仍为 requires_installer_review，运行时与平板/宽屏、服务端开关均为 unknown。
证据：E000, E002, E012, E020, E022

### 复核页面：home
首页两条登记路径在目标与基线上类数、Compose 方法数、外部调用边数逐项相同（home_legacy 438/70/304，home_new_frame 66/12/61），仅 fingerprint 变化（E003）；样本同包名、同签名、同 ABI，体积差约 126KB（E000）。这只能证明静态调用的量级未变，不能判定样式改版：混淆改名、DEX 重排、编译顺序/常量池变化都会改哈希。home_legacy 的类样例仍是 Main2 框架 View（EllipsisTailTextView、ToolbarCenterTextView）与埋点 SuspendLambda（E013），属有界摘录，不能代表 438 个类全貌，也完全不能说明模块 Hook 命中。home_new_frame 样例集中在 khome/vm/HomeFrameViewModel 的协程/Flow 内部类（E018），说明新框架仍有 ViewModel 状态流，但运行开关未读到。模块侧唯一读到的锚点是 HomeFrameListHook：它要求 slot 字段实际为 List、挂全部构造器并用 FilteredTabList 标记防止 copy 覆盖（E017），若宿主改字段类型即可静默跳过；BottomBar/HomeBanner/HomeTopBar 等安装器本轮未读，覆盖与兜底未知。两路 runtime_enabled 均为 unknown、module_coverage=requires_installer_review，不宣适配通过。
证据：E000, E003, E013, E017, E018

### 复核页面：search
搜索两条路径计数与基线基本一致：search_native 1138 类/1 Compose 方法/4119 边不变，search_compose 1553 类/354 Compose 方法不变，外部调用边由 1118 降为 1117（E004），仅此一处成员级差异，属最弱变化信号，不足以认定新样式；search_native 本轮未取类样例，其并存栈与切换条件完全未知。search_compose 样例为 Compose 注解合成类与空 __<hash>Kt 文件类（E016），说明该家族含编译器产物，且这类合成类数量随编译变化，可能干扰按名枚举的定位器，但样本为有界摘录，不能外推全量实现。协议侧 search_java_moss 24 定义/23 边、search_kotlin_moss 52 定义/18 边与基线一致（E004）；Kotlin Moss 调用方全部落在 kntr/app/search 仓库层，被调为 KSearchMoss.<init>、searchOGV、searchAll 等，签名为 polymer/app/search/v1 契约（E014），而 seed 未登记清单同时含 polymer/app/search/v1、app/interfaces/v1、app/search/v2 三套同名 Moss，说明多契约并存且模块覆盖未证。模块定位器以固定包名、a–z 短名池与 singleOrNull 唯一匹配为锚，候选歧义即整体降级（E015）。两路 runtime_enabled 均 unknown。
证据：E004, E014, E015, E016

### 复核页面：detail
复核 detail 页三条登记路径（E005 重新取证，目标 9250300 对比基线 9250200）。事实：detail_legacy 两侧 classes=0/compose_methods=0/external_invoke_edges=0，指纹同为 4f53cda1…，evidence=absent；这只能说明静态未观察到该家族，不能据此判定旧详情页功能消失或已迁移，需以安装器类名登记与运行时下发补证。detail_theseus_ugc 两侧 1592/22/495 完全相等，仅指纹 8aef123b…→26e20266… 变化；detail_theseus_united 两侧 3785/62 相等而 external_invoke_edges 由 3621 降为 3620，指纹 da1ca48f…→89a1115c…，这是一处真实的不对称变化，须定位具体缺失边，不能以“规模不变”略过。两条协议 detail_java_moss（36/32）与 detail_kotlin_moss（88/38）两侧一致，但 definitions 与 edges 不是同一单位，32/36、38/88 的差额只表示存在未观察到的派发或实现，不能相除得出覆盖率。本单元未读取 DetailViewPurify/DetailUnitedModulePurify/DetailUnitedPresentationPurify/HomeVerticalDetailRouting 等安装器与策略源码，故 module_coverage 保持 requires_installer_review；E011（comment_compose）与 E012（dynamic_opus）属于评论与动态家族样例，与本页路径无直接归属关系，不作为 detail 路径断言依据。全部路径 runtime_enabled=unknown，本节不宣称适配通过。
证据：E000, E005

### 复核页面：pgc
复核 pgc 页两条登记路径（E006 重新取证）。事实：pgc_legacy 两侧 classes=215、compose_methods=0、external_invoke_edges=251 逐项相等，指纹 dd4587c4…→f155e1c3…；pgc_theseus 两侧 1579/70/733 逐项相等，指纹 3cef0ee8…→3c2dd61b…。两条路径形态一致：规模不变、仅结构哈希变化，故优先排查混淆改名、DEX 重排、编译器变化与重复包装层，不能当作已确认新样式。pgc_legacy 的 compose_methods=0 只说明静态上该家族不呈现 Compose 方法，不能推断该路径在真机被启用或已废弃；static_invoke_observed 仅表示静态调用存在。协议侧 pgc_player_moss（12 定义/3 边）与 pgc_view_moss（14 定义/7 边）两侧一致，但定义数与调用边数不是同一单位，3/12 与 7/14 的差额只说明存在未观察到的接口/动态派发或未激活分支，不能当作覆盖比例；预取未给出调用方样例，跨家族消费者（播放页/动态/Opus 共用 View 协议）仍未知。模块侧 PgcAutoActivityPopupFeatureInstaller 与 PgcAutoActivityPopupLocator 未在本单元读取，其类名常量、构造器定位、版本分支与兜底均未知，module_coverage 保持 requires_installer_review。宽屏/平板分支、服务端开关与 A/B 在证据中均未出现，记为未知；全部路径 runtime_enabled=unknown，本节不宣称适配通过。
证据：E000, E006

### 复核页面：player
player 页两条登记路径在目标与基线均存在且为 static_invoke_observed。E007 显示 player_java 目标 858 类/0 Compose 方法/3119 外部调用边，基线同口径 858/0/3119，仅指纹由 1cc1b4c6…(baseline) 变为 fdcf2b46…；player_kotlin 目标 362/0/462、基线 362/0/462，仅指纹 983dd430…→f6830eb9…。类数与边数完全不变，资源增删改 0，因此只支持“结构哈希变化”，混淆改名、DEX 重排、方法体/编译顺序变化都可解释；不能判定为新样式或调用面迁移。协议侧 player_java_moss 18 定义/2 实际调用边、player_kotlin_moss 34 定义/3 实际调用边，两侧一致；定义数与调用边数属不同单位，2 和 3 这类低边数说明绝大多数定义静态口径下没有已解析消费者，不能据此推算覆盖率，也不能当作 Hook 已接线。两条路径 runtime_enabled=unknown、module_coverage=requires_installer_review，模块侧 PlayerBufferLocator/PlayerSpeedLocator/SponsorPlayerLocator/PlayerPopupPromotionLocator 等源码虽在 source_files 列表中，本轮未逐一读取其版本分支与兜底逻辑，故其候选池在 9250300 上是否唯一命中仍为未知。平板/宽屏播放器布局分支与服务端播放器开关条件本轮未读到，同样记为未知。本页状态只能写“需安装器与运行期验证”，不宣称适配通过。
证据：E000, E007

### 复核页面：danmaku
danmaku 页两条路径状态不对称。E008 显示 danmaku_legacy 在目标与基线两侧均为 0 类/0 外部调用边、evidence=absent、指纹同为空集合指纹 4f53cda1…，即该登记家族在当前静态口径下没有可归属类；absent 只是“本口径未观察到该家族结构”，不等于旧弹幕功能消失，也可能是类归入其它家族或命名规则不再匹配。danmaku_kotlin 目标 119 类/2 Compose 方法/114 边，基线同口径 119/2/114，仅指纹 a2cef586…→25c51467…，计数不变、仅哈希变化，同样不能推出新弹幕样式。协议侧 danmaku_java_moss 22 定义/20 实际调用边、danmaku_kotlin_moss 46 定义/14 实际调用边，两侧一致；Kotlin MOSS 46 定义却仅 14 条已解析边，说明多数定义静态层面无消费者证据，按定义数或家族名假定覆盖会高估接线面。DanmakuPurifyFeatureInstaller/Policy 在 source_files 中但本轮未读取，其安装条件、目标签名与运行期生效未验证；新旧弹幕并存栈、服务端开关、平板/宽屏切换条件本轮均未读到，全部记为未知。本页状态为需安装器与运行期验证，不宣称适配通过。
证据：E000, E008

### 复核页面：story
复核确认：story_native 目标侧 2065 类/39 Compose 方法/2212 外部调用边、fingerprint 936f91ef…，基线与目标计数逐项相等、仅 fingerprint 由 7514b75c… 变化；story_kotlin 两侧 0 类、fingerprint 恒为 4f53cda1…、evidence=absent（E009）。新取证未提供类短名或字段/方法签名差分，也没有任何 method_bodies_sha256 对拍，因此指纹变化的成因（R8 短名映射、DEX 重排、编译顺序或真实语义改写）在本轮仍不可判定，不能认定为新样式，也不能据计数相等宣称样式未变。story 页未登记协议，E012 展示的 dynamic_opus 族（891 类/41 Compose 方法/270 边）只说明相邻 Opus 家族在包内存在且被独立归类，其调用方是否触及 story 路径未解析，属未知而非无影响。story_kotlin 的 absent 仅表示当前家族选择规则下未观测到 Kotlin 形态，不能推出功能消失实现被移除。模块侧 StoryActionIconsFeatureInstaller/Policy、StoryPurifyFeatureInstaller、HomeVerticalDetailFeatureInstaller/Routing、PlayerStoryFreeDataPromotionAccess 均在冻结脏工作树中，本轮未读取任一文件，无法判断其目标解析是否依赖短名、构造器形状或语义树，module_coverage 保持 requires_installer_review、runtime_enabled=unknown。结论：两路径维持静态观测/缺失状态，需类名与签名级差分加真机安装期日志补证，不宣称适配通过。
证据：E009, E012, E000

### 复核页面：mine
复核确认：mine_native 目标 205 类/6 Compose 方法/47 外部调用边、fingerprint 4509b5f2…，基线 0e57ba1e…；mine_account_model 目标 136 类/0 Compose 方法/44 外部调用边、fingerprint 0fbe047e…，基线 c767be2b…；两侧计数逐项相等，仅指纹变化（E010）。新取证只复读了汇总计数，未提供类短名、字段描述符或方法体哈希对拍，所以「仅改名/重排」与「计数不变但字段语义被改写」两种解释都未被排除；mine_account_model 为无 Compose 方法的模型族，字段级变化在此类族中不改变计数，风险不能被计数相等抵消。mine 页未登记协议，MineMoss/KMineMoss 消费者、旧/新原生并存、平板宽屏与服务端开关分支均未解析，属未知而非无影响。模块侧 MineComponentFilterFeatureInstaller、MineComponentSnapshot 及 HostBridge/QueryClient/Contract/Store、MineVipFeatureInstaller、HostMineReadingCard 位于冻结脏工作树（source_dirty=true，repository_head 5422fad1…），本轮未读取任何文件，因此快照抓取点、VIP 判定点是否依赖字段名或构造器形状仍为未知，core 结论只能停在推断。两路径维持 static_invoke_observed，runtime_enabled=unknown、module_coverage=requires_installer_review，不作适配结论。
证据：E010, E000

- F001 / revised：事实部分（8 条路径两侧四项计数完全相同、仅指纹变化、资源零变更）被 E001/E002 与本次 E019/E020 重读证实，结论限缩表述正确，故保留；但草稿该发现归在 comment 页而混合了动态页数据，且写了“资源变更计数 0/0/0”，本轮证据只覆盖家族计数不覆盖资源，需把证据范围改为两页匹配家族并去掉未直接取证细节。（E000, E001, E002, E019, E020）
- F002 / revised：E011 确实显示 comment_compose 抽样含路由 Kt、annotationImpl 合成类与 publisher/api 序列化替身，家族是编译产物混合体，假设成立；但草稿称“本轮未读匹配条件”又与 F002 的 recommended 行动混同，且“2192 类中仅 187 个 Compose 方法”是计数陈述而非证据，需弱化并明确未读 CommentComposeViewAccess 源码因此无法判断定位方式。（E001, E011, E019）
- F003 / revised：E012 支持 opus 家族承载 opusDetail 状态机与外部拦截器；但草稿把“opus 详情与动态列表共享状态机/拦截器”作为事实过强，且未提 E022 已显示动态 Kotlin MOSS 调用者实际分布在 dynamic_legacy 与 dynamic_compose。本轮据此把跨家族消费者从“未确认”改为“已静态观察到 legacy/compose 两家族调用者，opus 详情消费者仍未知”，保留 needs_runtime 降级与最小补证任务。（E002, E012, E020, E022）
- F004 / retained：核对 E003/E004/E000：home_legacy 438/70/304、home_new_frame 66/12/61、search_native 1138/1/4119 两侧逐项相同，search_compose 仅外部调用边 1118→1117、其余（1553 类/354 Compose 方法）相同，唯一系统性差异为 fingerprint；资源计数 0/0/0（E000）。E013/E016/E018 仅为有界类样例，草稿已明确声明其不能代表全量，未据此外推。"重排/重编译优先"为候选解释且附有可推翻条件（逐类签名 diff 出现成员增删或端点大面积替换），与证据强度匹配；未宣称适配通过。（E000, E003, E004, E013, E016, E018）
- F005 / revised：E014 确证 search_kotlin_moss 调用方（Lkntr/app/search/aggregate/repository/a 等）调用 KSearchMoss 的 searchOGV、searchAll 等，签名均为 polymer/app/search/v1 契约，且定义/边数（52/18）与基线一致（E004），因此"既有形态而非本版迁移"成立。但草稿称"searchAll、searchComic、searchReserve 均经该接口"超出 E014 摘录可见范围（可见的仅 <init>、searchOGV、searchAll 部分签名），且签名字典中 searchAddReserve 属 polymer 契约、未观察到的其它方法不能从定义表推为已调用。修订收窄为已观察方法，并明确"模块未覆盖"属待证推断。（E004, E014）
- F006 / revised：E015 确认定位器使用固定包名 com.bilibili.search2.api / discover. / main.data.、a–z 短名池与 SearchDiscoverViewModel，并保留 deliveryCandidateCount 区分"无结构"与"候选歧义"；这属静态事实。但草稿将"__<hash>Kt 合成类可能落入枚举范围"写成较确定的降级路径，E016 只显示 kntr/app/search 包内合成类，其与 com.bilibili.search2.discover 命名空间无交集证据，故降为推断并写明反例。singleOrNull 唯一匹配语义在 E015 中仅由对象级说明与字段/构造器唯一匹配要求支持，草稿表述已足够谨慎但仍需标注为需读完整 locate 实现确认。（E004, E015, E016）
- F007 / revised：复核确认核心事实成立：E005 重新取证显示 detail_theseus_united 目标侧 classes=3785、compose_methods=62 与基线相同，external_invoke_edges 由 3621 降为 3620，指纹 da1ca48f…→89a1115c…，而同页 detail_theseus_ugc 三项计数全等，仅 united 少一条边，属不对称变化，“不能按规模不变放过”的判断有依据。但草稿 analysis 把 E012 当作该路径证据属不当引用：E012 是 dynamic_opus 家族（891 类/41 Compose/270 边）的目标侧样例，与 detail_theseus_united 无归属关系；草稿用 APK 体积差约 127KB 佐证“整体重排”也属弱推断，需降级为待验证的替代解释，另补上“改接口/反射派发”这一同样可能的解释；影响表述保留为候选而非确定失效。（E005, E000）
- F008 / revised：复核确认计数事实成立（E005、E006：detail_theseus_ugc 1592/22/495、detail_theseus_united 3785/62/3620、pgc_legacy 215/0/251、pgc_theseus 1579/70/733 相对基线仅指纹变化，united 另有 1 条边差；两条 PGC 协议 12/3 与 14/7 两侧一致），且“先排除改名/重排再谈样式候选”“不得以定义数推算覆盖率”的方法论正确。但该发现标题与正文跨越 detail 与 pgc 两页，草稿把归属标为 pgc，属归属不精确：united 一条边差异已由 F007 单独覆盖，此处应限于“计数不变仅指纹变化的三条路径”。同时需补明 E000 仅为样本元数据（非结构证据），并明确本发现的结论强度只到“需先做逐类方法体比对”，不做新样式判断。（E005, E006, E000）
- F009 / retained：E007 逐项支撑：player_java 858/0/3119 与 player_kotlin 362/0/462 在目标与基线完全一致，仅 fingerprint 变化（1cc1b4c6…→fdcf2b46…、983dd430…→f6830eb9…），协议侧 18/2 与 34/3 两侧相同。原分析已正确限定为“只支持结构哈希变化”，并明确区分事实/推断、不推算覆盖率、指向 requires_installer_review 与 runtime_enabled=unknown，也未把 2/3 条调用边当作覆盖证据。建议的定位日志对照方案可执行，alternatives 已给出削弱与升级两种判据。无需修订。（E007, E000）
- F010 / revised：E008 支撑 absent 双向同名同空集合指纹（4f53cda1…）、danmaku_kotlin 119/2/114 计数不变仅指纹变化、以及 22/20 与 46/14 的协议定义/边差异，核心判断成立。但标题把 danmaku_legacy 的 absent 与“Kotlin MOSS 定义多实连少”并列，两件事证据强度不同：前者是 absent 语义澄清（事实），后者是 46 定义对 14 边（事实），而“模块按定义数假设覆盖会高估”属推断，原级别 candidate 偏中性，需在正文中显式标注推断性质，并补一句说明 danmaku_kotlin 的哈希变化同样不可归因为新样式，避免读者把两条路径混为一谈。（E008, E000）
- F011 / revised：事实部分成立且证据可复核：story_native、mine_native、mine_account_model 三族在目标与基线上计数逐项相等、仅 fingerprint 变化（E009、E010），同包名同签名证书同 ABI、体积差约 127KB（E000），resource_change_counts 全为 0。但草稿把「优先按混淆改名或 DEX 重排解释」写得偏确定，而新取证未提供任何类短名、签名或方法体哈希差分，成因在本轮不可判定；且葬稿将 story 与 mine 两页族混在同一条可能被误读为跨页结构结论，也未把 Opus/动态近邻家族与登记路径的调用关系写清。已将结论改为「成因未定、以差分归因为前提」，level 保持 candidate，其余事实保留。（E000, E009, E010, E012）
- F012 / revised：方向与证据相符但草稿把未读源码的依赖写成近乎确定（「该链路在宿主侧抓取组件条目后跨进程传递」是源码未读的推断），并把 StoryMoss/KStoryMoss、OpusMoss 等与本页无关的协议并列，容易混淆归属；另草稿未注明本轮复核未读取任何 mine 相关源码文件。已明确标注未读、把协议缺口限定为 MineMoss/KMineMoss 与共享 View/Feed 协议，并将验证方法写为可执行的条数对拍与字段取值核对。（E010, E000）

### 尚未解决的证据缺口

- [1] 未对 8 条路径做类名+方法签名全集 diff 与方法体哈希比对，仅凭两侧家族摘要计数相同无法排除新增/删除相互抵消，需最小补证：每条家族抽 5–10 个签名与方法体哈希对照。
[2] 未读 CommentClassicStyleLocator、CommentClassicStyleFeatureInstaller、CommentNativeBindingCatalog 的匹配条件与兜底，comment_legacy_v2、native_legacy 的 module_coverage 仍停留在 requires_installer_review。
[3] 未读 CommentComposeViewAccess、CommentComposePurifyBridge、CommentComposeCopyBridge，Compose 侧定位依赖类名还是语义树未知。
- [4] 未读 DynamicPurifyFeatureInstaller、DynamicPurifyPolicy、KotlinDynamicMossWatch，dynamic_legacy/compose/opus 的安装器覆盖与策略索引方式未知。
[5] comment_kotlin_moss（130 定义/25 边）与 dynamic_kotlin_moss（382 定义/27 边）未观察定义是否为接口/反射派发或未激活分支，仅知定义多边少，不能作为覆盖依据。
[6] 未登记协议 KOpusMoss/OpusMoss、DynamicMoss、KFeedMoss 的实际调用方未定位，opus 详情侧协议归属未知。
- [7] 评论与动态页在真机的 runtime_enabled 均为 unknown：未验证经典/旧原生/新原生/实验/Compose 家族实际渲染与 Hook 命中，也未覆盖平板与宽屏分支。
[8] 服务端 A/B 与实验开关（comment_native_next、native_exp3、Opus 样式、动态 Tab 顺序）下发情况未抓取，无结构变化的视觉变体静态不可见。
[9] 源码快照为未提交工作树（head 5422fad1，dirty=true），与 comment/dynamic 相关文件的具体脏改动未按文件哈希追溯。
- [10] 未对 home_legacy / home_new_frame / search_native / search_compose 做两版本类名+方法签名全集逐项 diff，fingerprint 变化究竟来自混淆改名、DEX 重排还是成员增删仍未判定（E003、E004）。
[11] search_native 本轮无类样例，旧/新原生搜索并存栈与切换条件未读到，模块对该路径的命中性未知（E004）。
[12] search_compose 外部调用边由 1118 降为 1117 的具体端点（调用方→被调方签名）未定位，无法区分内联优化、调用删除还是接口派发变化（E004）。
- [13] KotlinMossChannel.kt 与 KotlinMossReplyBridge.kt 未读取，polymer/app/search/v1 KSearchMoss 是否被模块解析仍未证（E014）。
[14] SearchHomeRecommendLocator.locate 主体未读全，singleOrNull/唯一匹配与兜底分支的实际行为仅由注释与结构说明支持，未在真机执行（E015）。
[15] HomeFrameTabLocator 的 ListSlot 字段名/泛型与 HomeFrameListHook 构造器挂接点在 9250300 宿主上是否仍匹配未核对（E017）。
- [16] HomeTopBarFeatureInstaller、HomeBannerFeatureInstaller、BottomBarFeatureInstaller、HomeComponentFilterFeatureInstaller 等 home_legacy 安装器本轮未读，安装点覆盖与失败兜底仍是未知。
[17] home_new_frame 在真机是否默认启用（新首页框架开关）未读到运行条件，runtime_enabled 维持 unknown（E018）。
[18] 服务端 A/B、原生搜索开关及宽屏/平板布局分支静态不可见，无法排除无结构变化的视觉候选，不写作已排除。
- [19] 源码快照为未提交工作树（repository_head 5422fad1、working_tree_dirty=true），本轮引用的安装器/定位器结论尚未按文件哈希逐文件追溯；工作树保持原样，不建议清理。
[20] detail_legacy 的 absent 语义尚未与模块旧类名登记对拍：未读取 DetailViewPurifyFeatureInstaller、VersionAdapter/VersionAdapterContract、HookEntry 中 9250300 相关条目，无法区分“宿主无此结构”与“定位失败”。
[21] detail_theseus_ugc、pgc_legacy、pgc_theseus 的指纹变化成因未定：尚未做同名类 method_bodies_sha256 逐类比对与重复包装层检测，改名/重排与语义改动不可区分。
- [22] detail_theseus_united 减少的那条 external_invoke_edge 未定位：缺少两侧调用边集合差集、被调方签名以及是否改为接口/反射派发的判定。
[23] DetailUnitedModulePurifyPolicy、DetailUnitedPresentationPurifyPolicy、DetailViewPurifyPolicy、DetailModulePurifyPolicy、PgcAutoActivityPopupLocator、PgcAutoActivityPopupPolicy 的节点常量、版本分支与兜底策略均未读取，模块覆盖只能停在 requires_installer_review。
[24] pgc_player_moss（12 定义/3 边）与 pgc_view_moss（14 定义/7 边）的调用方样例未获取，跨家族消费者（播放页/动态/Opus 共用 View 协议）与接口派发情况未知。
- [25] detail_java_moss（36/32）与 detail_kotlin_moss（88/38）未观察方法是否经接口或反射调用未验证，不得以定义数推算覆盖。
[26] 全部 5 条登记路径（detail_legacy、detail_theseus_ugc、detail_theseus_united、pgc_legacy、pgc_theseus）runtime_enabled 均为 unknown，缺少真机安装期定位日志与 Hook 命中日志。
[27] 宽屏/平板布局分支、服务端开关与 A/B 视觉变体在 detail 与 pgc 页均未取得证据，静态不可见不代表不存在，需真机抓包与结构快照对比补证。
- [28] 源码快照为发布态未验证工作树（head 5422fad1…，working_tree_dirty=true），相关策略/安装器文件哈希未逐份追溯，结论来源需按文件哈希标注。
[29] player 与 danmaku 页的 module_coverage 仍为 requires_installer_review；本轮未读取 PlayerBufferLocator/PlayerSpeedLocator/PlayerCapabilityAccess/SponsorPlayerLocator/PlayerPopupPromotionLocator 及 DanmakuPurifyFeatureInstaller/Policy 的源码，其版本分支、候选池与兜底逻辑在 9250300 上是否命中未知。
[30] player_java_moss(2 边)、player_kotlin_moss(3 边)、danmaku_java_moss(20 边)、danmaku_kotlin_moss(14 边) 的调用方是否全部落在已 Hook 方法签名上未核对；不得用定义数推算覆盖率。
- [31] danmaku_legacy 的 absent 尚未做最小补证：未用同一候选命名规则在目标与基线两侧枚举弹幕相关类归属，无法区分分类规则失效与类不存在。
[32] 四条路径 runtime_enabled 均为 unknown；未做真机安装期定位日志与 Hook 回调触发验证，静态调用存在不证明播放器功能或弹幕净化在真机生效。
[33] player 与 danmaku 的新旧并存栈、服务端开关、平板/宽屏（横竖屏、宽屏播放器、宽屏弹幕）切换条件本轮均未读到，可能存在的无结构变化视觉变体静态不可见，不能宣称样式已穷尽。
- [34] 结构指纹变化成因未做方法体级比对：建议按家族抽样方法签名与 method_bodies_sha256 与基线 diff，区分混淆改名/DEX 重排与语义改动。
[35] 源码快照为未提交工作树（repository_head 5422fad1…，working_tree_dirty=true），相关结论需按文件哈希追溯，不得据建议清理工作树。
[36] story_native、mine_native、mine_account_model 三族均只比较了计数与 fingerprint，缺类短名/字段与方法签名差分及 method_bodies_sha256 抽样，指纹变化成因（改名、重排、真实语义改写）仍未判定。
- [37] story_kotlin 恒为 0 类：未复核 story 子族划分与命名特征规则，无法确认 Kotlin 实现是并入 story_native 还是未被纳入选择范围；absent 不代表功能消失。
[38] 本轮未读取任何 story 相关模块源码（StoryActionIconsFeatureInstaller/Policy、StoryPurifyFeatureInstaller、HomeVerticalDetailFeatureInstaller/Routing、PlayerStoryFreeDataPromotionAccess），其目标解析是否依赖短名、构造器形状或语义树均为未知，module_coverage 仍为 requires_installer_review。
[39] 本轮未读取任何 mine 相关模块源码（MineComponentFilterFeatureInstaller、MineComponentSnapshot 及 HostBridge/QueryClient/Contract/Store、MineVipFeatureInstaller、HostMineReadingCard），快照抓取点与 VIP 判定点依赖类名还是字段名未确认。
- [40] unregistered_protocols 中 StoryMoss/KStoryMoss、MineMoss/KMineMoss、OpusMoss/KOpusMoss 的实际调用方未解析；dynamic_opus 族虽被独立归类（E012），其是否与 story 路径共享消费者仍属未知。
[41] 旧/新原生并存栈、平板/宽屏布局分支与服务端 A/B 开关在 story、mine 两页均未取证，静态不可见，需真机抓包与结构快照对比。
[42] 两页所有路径 runtime_enabled=unknown、complete_coverage=false，安装期定位日志与 Hook 命中日志尚未采集，不得据静态调用存在推断 Hook 生效。
- [43] 源码快照为发布态未验证工作树（working_tree_dirty=true，head 5422fad1…），与两页相关文件的改动未按文件哈希逐一追溯。

## 下一步

- [1] 按家族抽样 5–10 个关键方法签名与方法体哈希，与基线对比，判定 8 条路径的指纹变化是混淆改名/DEX 重排还是语义改动
[2] 读取 CommentClassicStyleLocator 与 CommentClassicStyleFeatureInstaller 的匹配条件，确认经典样式定位是否依赖类名
[3] 读取 CommentComposeViewAccess 与 CommentComposePurifyBridge，确认 Compose 侧依赖语义树还是类名反射，并检查兜底分支
[4] 读取 DynamicPurifyFeatureInstaller 与 DynamicPurifyPolicy，核对登记类名在目标 APK 中的存在性与策略索引定位方式
- [5] 对 comment_kotlin_moss（130 定义/25 边）与 dynamic_kotlin_moss（382 定义/27 边）抽查未被调用的定义，判断是接口派发还是未激活分支
[6] 对未登记协议中的 KOpusMoss/OpusMoss、DynamicMoss、KFeedMoss 定位实际调用点，确认是否存在列表之外的跨家族消费者
[7] 真机验证：分别进入经典样式评论区、旧/新原生评论区、Compose 评论区，记录实际渲染家族与 Hook 命中日志
[8] 真机验证：分别进入动态 Tab、图文动态详情（Opus）、视频动态与宽屏/平板布局，记录家族切换与开关状态
- [9] 抓取服务端 A/B 与实验开关（native_next、native_exp3、Opus 样式）下发情况，避免把静态不可见误判为功能消失
[10] 记录源码快照工作树脏文件哈希，按文件哈希追溯本轮结论来源，不清理工作树
[11] 对 9250300 与 9250200 四条路径分别导出类名+方法签名全集并逐项 diff，取代仅比较 fingerprint 的判定（E003、E004）。
[12] 读取 KotlinMossChannel.kt 与 KotlinMossReplyBridge.kt，核对是否注册 polymer/app/search/v1 的 KSearchMoss 及其 searchAll/searchOGV/searchComic/searchReserve 方法（E014）。
- [13] 读取 HomeFrameTabLocator.kt 与 HomeFrameListHook.kt 配对核对 ListSlot 字段类型/构造器集合在当前宿主上是否仍匹配（E017）。
[14] 真机运行 SearchHomeRecommendLocator.locate，记录返回值、deliveryCandidateCount 与候选类名，并与基线版本对比（E015）。
[15] 读取 HomeTopBarFeatureInstaller / HomeBannerFeatureInstaller / BottomBarFeatureInstaller 的定位逻辑，核实 home_legacy 安装点覆盖与失败兜底（本轮未读）。
[16] 确认 home_new_frame 在真机是否默认启用（新首页框架开关），未知则记录为未决缺口（E018）。
- [17] 按文件哈希追溯源码脏工作树中与 home/search 相关文件的改动，避免以未提交实现推断宿主适配。
[18] 补充 search_native 类样例并核对旧/新原生搜索并存栈与切换条件（E004 未含该类样例）。
[19] 对 detail_theseus_united 目标与基线做调用边集合差集，定位 external_invoke_edges 由 3621 降至 3620 的具体调用方→被调方签名，判定是内联、删除还是改接口派发。
[20] 对 detail_theseus_ugc、pgc_legacy、pgc_theseus 做同名类 method_bodies_sha256 逐类比对，统计仅类名变/方法体不变的比例，并与重复包装层检测联合判定指纹变化成因。
- [21] 读取 module_source：DetailUnitedModulePurifyPolicy.kt、DetailUnitedPresentationPurifyPolicy.kt、DetailViewPurifyPolicy.kt、DetailModulePurifyPolicy.kt，提取其节点常量并与本轮目标侧类结构对拍，确认 module_coverage 而非停留在 requires_installer_review。
[22] 读取 module_source：PgcAutoActivityPopupLocator.kt 与 PgcAutoActivityPopupPolicy.kt，确认其类名常量、构造器定位、版本分支与短路兜底是否包含 9250300（VersionAdapter/VersionAdapterContract 中的版本登记）。
[23] 读取 HomeVerticalDetailRouting.kt 与 HomeVerticalDetailFeatureInstaller.kt，确认竖屏详情路由是否会把用户从 detail_legacy 导向 theseus，从而解释 detail_legacy 的 absent 语义。
[24] 在真机安装后抓取安装期定位日志与 Hook 命中日志，分别覆盖 theseus_ugc 详情、united 详情、PGC legacy 与 PGC theseus 页面，逐路径记录 runtime_enabled 的实际值。
- [25] 对 pgc_player_moss（定义 12 / 观察边 3）与 pgc_view_moss（定义 14 / 观察边 7）枚举调用方，确认是否存在跨家族消费者（如动态/Opus/播放页共用 View 协议），并区分接口派发与未实现方法。
[26] 以宽屏/平板配置复测 PGC 与详情页，观察是否存在独立布局分支；服务端 A/B 或无结构变化的视觉开关静态不可见，需以真机抓包与结构快照对比补证。
[27] 核对 detail_java_moss（36 定义 / 32 边）与 detail_kotlin_moss（88 定义 / 38 边）的未观察方法是否通过接口/反射调用，避免以定义数当作覆盖依据。
[28] 复核阶段用独立证据编号再次确认 detail_legacy 的 absent 是否与模块旧类名登记共存，明确 absent 不表示页面功能消失。
- [29] 在 9250300 真机抓取安装期定位日志，覆盖 PlayerBufferLocator、PlayerSpeedLocator、PlayerCapabilityAccess、SponsorPlayerLocator、PlayerPopupPromotionLocator，记录命中类/签名/候选数，并与 9250200 同口径对照
[30] 对 player_java/player_kotlin 的指纹变化做混淆归因：抽取命名候选池命中样本，比较两侧是否只是同名重编；若命中类不同则登记为定位漂移
[31] 核实 DanmakuPurifyFeatureInstaller 的安装条件与目标签名在 9250300 是否成立，并核对净化 Hook 是否覆盖 danmaku_java_moss(20 边) 与 danmaku_kotlin_moss(14 边) 的实际调用方
[32] 为 danmaku_legacy 的 absent 补最小证：用同一候选命名规则在两侧枚举弹幕相关类，区分分类规则未匹配与类不存在
- [33] 核对 player_java_moss(2 边)/player_kotlin_moss(3 边)/danmaku_kotlin_moss(14 边) 的消费者是否全部为已 Hook 方法；不得用定义数推算覆盖率
[34] 真机逐项验证播放器功能（倍速、缓冲、画质、合流赞助、结尾推荐）与弹幕净化开关的回调触发情况，区分注册成功与回调实际执行
[35] 读取并登记新旧弹幕并存栈与切换条件（含服务端开关、平板/宽屏分支），当前全部未知
[36] 记录源码快照为未提交工作树（head 5422fad1…，dirty=true），结论按文件哈希追溯；不得据建议清理工作树
- [37] 导出 9250300 与 9250200 的 story_native、mine_native、mine_account_model 类短名与字段/方法签名清单做差分，归入改名、顺序变化、真实结构变更
[38] 真机冷启 story 页，记录 StoryActionIcons、StoryPurify、HomeVerticalDetail 安装器的目标解析结果与可疑失败原因
[39] 真机进入我的页，比对宿主组件原始条数、MineComponentSnapshot 快照返回条数与过滤生效条数
[40] 复核 story 子族划分规则，确认 story_kotlin 恒为空的成因是命名特征未覆盖还是实现并入 native 族
- [41] 解析 unregistered_protocols 中 MineMoss/KMineMoss、StoryMoss/KStoryMoss、OpusMoss/KOpusMoss 的实际调用方，确认是否存在跨家族消费者
[42] 按文件哈希追溯 frozen 工作树（dirty）中 MineComponentSnapshot 与 story 相关安装器，标注哪些解析点依赖短名或字段名
[43] 服务端 A/B 与宽屏、平板布局分支静态不可见，记录为待真机验证，不写作已排除