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
| comment_compose | 2135 | 178 | 1138 | static_invoke_observed |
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
| danmaku_kotlin | 118 | 2 | 111 | static_invoke_observed |
| danmaku_legacy | 0 | 0 | 0 | absent |
| detail_legacy | 0 | 0 | 0 | absent |
| detail_theseus_ugc | 1590 | 22 | 494 | static_invoke_observed |
| detail_theseus_united | 3776 | 61 | 3617 | static_invoke_observed |
| dynamic_compose | 905 | 133 | 449 | static_invoke_observed |
| dynamic_legacy | 2020 | 53 | 1444 | static_invoke_observed |
| dynamic_opus | 889 | 41 | 267 | static_invoke_observed |
| dynamic_other:appointment | 9 | 1 | 2 | static_invoke_observed |
| dynamic_other:card | 170 | 59 | 154 | static_invoke_observed |
| dynamic_other:commonCore | 16 | 0 | 7 | static_invoke_observed |
| dynamic_other:commonPerf | 5 | 1 | 4 | static_invoke_observed |
| dynamic_other:commonUi | 11 | 2 | 5 | static_invoke_observed |
| dynamic_other:lightBrowser | 38 | 3 | 14 | static_invoke_observed |
| dynamic_other:playershare | 1 | 0 | 3 | static_invoke_observed |
| dynamic_other_legacy | 1426 | 1 | 2012 | static_invoke_observed |
| home_legacy | 417 | 65 | 293 | static_invoke_observed |
| home_new_frame | 66 | 11 | 60 | static_invoke_observed |
| mine_account_model | 132 | 0 | 44 | static_invoke_observed |
| mine_native | 205 | 6 | 47 | static_invoke_observed |
| pgc_legacy | 215 | 0 | 251 | static_invoke_observed |
| pgc_theseus | 1579 | 70 | 732 | static_invoke_observed |
| player_java | 853 | 0 | 3091 | static_invoke_observed |
| player_kotlin | 354 | 0 | 477 | static_invoke_observed |
| search_compose | 1538 | 354 | 1107 | static_invoke_observed |
| search_native | 1149 | 1 | 4085 | static_invoke_observed |
| story_kotlin | 0 | 0 | 0 | absent |
| story_native | 2064 | 39 | 2189 | static_invoke_observed |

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

{'added': 7, 'removed': 5, 'changed': 5110}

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

本单元审计 tv.danmaku.bili 9.23.0（E000，base.apk sha256 440c0481…）相对 9.22.0（d3809542…）的评论区与动态页适配风险，基线为服务端预取的冻结静态证据 E001/E002 与深挖视图 E011（comment_compose）/E012（dynamic_compose）。事实：两个页面共 8 条登记路径的 evidence 均为 static_invoke_observed，runtime_enabled 全部 unknown，module_coverage 全部为 requires_installer_review，complete_coverage=false，因此本次只能确认“静态调用存在”，不能推断任何 Hook 在真机生效。变化侧：8 条路径结构哈希全部变化；其中 comment_native_legacy/next/exp3 与 dynamic_legacy/dynamic_opus 的类数、Compose 方法数、外部调用边数与基线完全相同（495/46/4/11；2020/889），仅指纹变，属典型的 DEX 重排或混淆改名候选，不宜判定为新样式；comment_compose 类数 2088→2135、1170 边 1099→1138，dynamic_compose 902→905 类、131→133 方法（边数持平 449），属结构增量候选。协议层 comment_java_moss 50 定义、comment_kotlin_moss 130 定义/25 边，dynamic_java_moss 134/134、dynamic_kotlin_moss 382 定义/27 边，两侧计数未变但实际调用边远少于定义数，跨家族消费者与安装器/定位器兜底未取证。源码快照为 worktree dirty 固定快照（源树 37745f8f…），Hook 安装点是否覆盖新结构未读到运行条件，统一记为未知。深度核验受限于本轮仅完成两次 family_evidence，协议侧与安装器侧仍缺证据。

本单元覆盖 home、search 两页共四条登记路径（home_legacy、home_new_frame、search_native、search_compose），目标 9.23.0（440c048…）对基线 9.22.0（d380954…）。四条路径在两侧均登记为 static_invoke_observed，runtime_enabled 全部 unknown，module_coverage 均为 requires_installer_review，页面 complete_coverage=false。变化层面：home_legacy 类数/Compose 方法数不变（417/65），外部调用边 292→293；home_new_frame 规模完全不变（66/11/60）但指纹改变；search_native 规模不变（1149/1）边缘 4083→4085；search_compose 类 1508→1538、Compose 方法 346→354、边缘 1069→1107，是唯一出现规模增长的路径。协议侧 search_java_moss（24 定义/23 边）与 search_kotlin_moss（52/18）两侧计数一致。注意结构哈希变化不等于新样式：home_new_frame 零计数变化仅指纹变动，最可能是 DEX 重排或方法体级改动，需按方法体哈希区分。以上均为静态调用观察，不证明路径在真机启用，也不证明模块 Hook 生效，不得据此宣称适配通过。

本单元审计 tv.danmaku.bili 9.23.0（sha256 440c04…，基线 9.22.0）的 detail 与 pgc 两个登记页面。静态矩阵显示：detail 页 detail_legacy 在两侧均为 absent（0 类、0 边），detail_theseus_ugc 与 detail_theseus_united 在 9.22→9.23 之间类数、Compose 方法数与外部调用边数完全一致，仅结构指纹变化；pgc 页 pgc_legacy 与 pgc_theseus 同样计数一致、仅指纹变化，且四条变更均被标记 requires_review。据此不能推断新样式出现，指纹变化更可能来自 R8 混淆改名、DEX 重排或编译器差异，需按文件哈希逐族复核。模块侧存在 DetailModulePurify、DetailUnitedModulePurify、DetailUnitedPresentationPurify、DetailViewPurify、DetailAppPromotion、HomeVerticalDetail、PgcAutoActivityPopup 等安装器，但其定位条件与注册版本区间未在本单元读取；所有路径 runtime_enabled 均为 unknown，module_coverage 均为 requires_installer_review。本报告不宣称任何路径适配通过，运行时与安装器覆盖均待补证。

本单元仅含 player 与 danmaku 两页，样本 tv.danmaku.bili 9.23.0（sha256 440c04…19a2）对基线 9.22.0（d38095…70e1）。预取 E007/E008 显示：player_java 类数 853、外部调用边 3091 与基线一致，但结构指纹由 6cc542…79c2 变为 87598f…9d01；player_kotlin 由 351 类/474 边增至 354 类/477 边，指纹由 7739ae…65a3 变为 78304c…c61e；danmaku_kotlin 由 116 类/107 边增至 118 类/111 边，指纹由 aede60…8141 变为 29343c…ff68；danmaku_legacy 两侧均为空（absent，指纹 4f53cd…945 为一致哈希）。两条 java/kotlin MOSS 协议的 definitions 与调用边数完全不变。结构哈希变化不能直接判定新样式，须先排除 R8 改名、DEX 重排与编译器变化；运行期启用、安装器覆盖均为未知，complete_coverage 均为 false。结论：两页均为 installer_and_runtime_validation_required，不宣称适配通过。

本单元审计 9.23.0（9230100）相对 9.22.0（9220300）的 story 与 mine 两页四条登记路径。静态矩阵显示 story_native（2064 类/39 Compose 方法/2189 条外部调用边）与 mine_native（205/6/47）、mine_account_model（132/0/44）三条路径为 static_invoke_observed，story_kotlin 三侧计数全零为 absent；四路径 runtime_enabled 均为 unknown，module_coverage 均为 requires_installer_review。结构哈希全部变动：story_native 类数/Compose 数不变仅边数 2190→2189，mine 两路径类数与边数完全不变仅指纹变化，属混淆改名/DEX 重排可完全解释的形态，不能据此判定新样式出现。模块源码快照工作树脏（source_tree_sha256 37745f8f…），story/mine 相关安装器与快照逻辑未读到运行开关，故一律记为未知。未宣称适配通过。

## 各页面评估

### comment

评论区同步登记五条并存路径：comment_legacy_v2（495 类、0 Compose 方法、730 边）、comment_native_legacy（46 类、128 边）、comment_native_next（4 类、13 边）、comment_native_exp3（11 类、18 边）、comment_compose（2135 类、178 Compose 方法、1138 边）。与 9.22.0 相比，五条路径指纹全部变化，但前四条的结构计数与基线逐一相同（495/46/4/11 类，730/128/13/18 边），这种“指纹变、计数不变”的组合更像 DEX 重排、混淆改名或编译器版本变化，而不是新增样式；comment_compose 是唯一出现计数量级的路径（类 +47、Compose 方法 +8、外部调用边 +39），属结构增量候选，需要核对 178 个 Compose 方法是否新增了宿主侧入口，例如回复按钮或净化桥所锚定的组合函数。协议侧 comment_java_moss 保持 50 定义/50 边，comment_kotlin_moss 保持 130 定义但只有 25 条实际调用边，说明大多数 Kotlin MOSS 定义在本版本没有观察到的外部消费者，Java/Kotlin 两套协议是否有跨家族消费者（例如 Compose 家族是否也消费 comment_java_moss）目前未取证。模块覆盖无法判定：CommentNativeBindingCatalog、CommentClassicStyleLocator、CommentComposeViewAccess、CommentPurifyFeatureInstaller 等安装器/定位器的实际匹配条件未读到，runtime_enabled 全为 unknown。深挖 E011 的 5 个类样本以枚举、协程 lambda 为主，未命中 Compose 组合函数入口，说明当前样本不能代表整套 2135 类实现。因此本页已知状态仅为“偏静态调用存在”，全部五条路径的样式候选与已确认样式之区分仍属未知。

证据：E000, E001, E011

#### 路径：comment_legacy_v2

- 状态：static_invoke_observed
- 变化：结构哈希 d11aa570…→（基线 9adb26de…），类数 495、Compose 方法 0、外部调用边 730 与基线完全一致，只有指纹变；未读到方法体内变更。
- 可能影响：若为混淆改名或 DEX 重排，则旧版注释与经典样式定位器的硬编码类名/方法签名可能失效；也可能是真实方法体重排导致 Hook 锚点漂移，两种解释静态不可分。
- 验证：用同一 9.23.0 base.apk 对 comment_legacy_v2 的 495 类做类名+方法签名集合与基线差分（忽略 file_id/顺序），并对 CommentClassicStyleLocator 的匹配串逐一 grep 目标 APK；再在真机上开启模块后抓取该路径是否命中安装日志。
- 证据：E000, E001

#### 路径：comment_native_legacy

- 状态：static_invoke_observed
- 变化：指纹 4818873c…（基线 939d6cb9…），46 类、128 边、0 Compose 方法均未变，仅哈希变化。
- 可能影响：CommentNativeBindingCatalog/CommentNativeSupplementBridge 若按类名或方法序位绑定，重排会改变序位绑定结果；若按签名绑定则影响有限，但无证据区分。
- 验证：对 46 类逐一列基线/目标方法签名并比对差异；核对 CommentNativeBindingCatalog 中的绑定键是否为索引序位；真机分别截图原生旧版评论区评论项与回复按钮确认是否存在。
- 证据：E001, E000

#### 路径：comment_native_next

- 状态：static_invoke_observed
- 变化：指纹 2fc22709…（基线 e49a8f67…），4 类、13 边不变；样本量极小，单类变更即可改变整体指纹。
- 可能影响：该路径类规模小，任一类改名即造成指纹变化；是否仍为 next 样式的唯一样式入口未知，可能已被服务端关闭或与 exp3 合并。
- 验证：列出这 4 个类在两版本中的完整类名与方法签名对照；查验 DEX 中是否有服务端开关字符串（如实验号）控制该路径启用；真机按服务器分组验证。
- 证据：E001

#### 路径：comment_native_exp3

- 状态：static_invoke_observed
- 变化：指纹 33ec72bf…（基线 c75c6dd6…），11 类、18 边、0 Compose 方法未变，仅哈希变。
- 可能影响：实验性原生样式若被服务端开启，模块的 exp3 定位器未取证是否登记；结构计数未变意味着静态上很可能仍是同一族，但也可能只是重排。
- 验证：核对 CommentNativeBindingCatalog/VersionAdapter 中是否有 exp3 家族登记；在 DEX 中检索该族类名与实验分组字符串；真机通过服务端开关尝试进入 exp3 样式并抓模块日志。
- 证据：E001

#### 路径：comment_compose

- 状态：static_invoke_observed
- 变化：指纹 cdee97fd…（基线 0a3d8a89…），类 2088→2135（+47）、Compose 方法 170→178（+8）、外部调用边 1099→1138（+39），是评论区唯一出现计数增量的路径。
- 可能影响：新增 8 个 Compose 方法可能引入新的评论卡片/回复按钮组合入口，CommentComposeViewAccess、CommentReplyButtonCompose、CommentComposePurifyBridge 等若按旧组合函数签名或调用序位匹配，可能漏挂；也可能仅是既有函数的 lambda/内部类拆分。
- 验证：以 E011 深挖视图为起点，按名重读 9.23.0 中 +47 类的清单并与基线取差集，确认新增类是否含 @Composable 入口；逐一 grep 模块中硬编码的组合函数名是否仍存在于目标 APK，再真机验证 Compose 评论区的净化与回复按钮。
- 证据：E001, E011, E000

### dynamic

动态页登记三条并存路径：dynamic_legacy（2020 类、53 Compose 方法、1444 边）、dynamic_compose（905 类、133 Compose 方法、449 边）、dynamic_opus（889 类、41 Compose 方法、267 边）。对照 9.22.0，三条指纹全部变化，但 dynamic_legacy（2020 类/53 方法/1444 边）与 dynamic_opus（889 类/41 方法/267 边）三项计数逐项相同，只可能是重排、混淆改名或方法体重写导致的哈希漂移，而非新样式；dynamic_compose 类数 902→905（+3）、Compose 方法 131→133（+2），外部调用边 449 未变，属小结构增量候选——边数不变而类与方法增加，提示新增的可能是内部类、枚举或组合函数的包装层，需要区分“新增真实入口”与“重复包装层”。协议侧 dynamic_java_moss 维持 134 定义/134 边，dynamic_kotlin_moss 维持 382 定义但仅 27 条实际调用边，后者的大量定义找不到已解析的跨家族调用者，未归类协议清单中同时存在 DynamicMoss、KOpusMoss、OpusMoss、KReplyMoss 等候选，说明动态/Opus/评论三族可能共享服务端协议，跨家族消费者是否存在未取证。模块侧 DynamicPurifyFeatureInstaller、DynamicPurifyPolicy、DynamicTabsFeatureInstaller、KotlinDynamicMossWatch 的匹配与兜底条件未读到，安装器是否覆盖 Compose 与 Opus 两条路径均记未知。深挖 E012 的样本集中在 following/followinglist 下的枚举与注解实现类（方法体为空或仅注解样板），未触及 Opus 卡片入口，不能代表 905 类整体。结论：三条路径均为静态调用存在，运行时启用、平板/宽屏分栏与服务端 A/B 变体静态不可见。

证据：E000, E002, E012

#### 路径：dynamic_legacy

- 状态：static_invoke_observed
- 变化：指纹 828706de…（基线 763cea2a…），类 2020、Compose 方法 53、外部调用边 1444 与基线完全相同，仅哈希变。
- 可能影响：旧原生动态流若被模块按类名或序位 Hook，重排会造成定位失败；但也可能仅是 DEX 顺序变化，实际 Hook 仍命中。DynamicTabsFeatureInstaller 与 DynamicPurifyPolicy 的匹配键未读到。
- 验证：对 dynamic_legacy 的 2020 类做基线/目标签名集合差分，判断是顺序变还是签名变；grep 模块中 DynamicTabs/DynamicPurify 的锚点类名是否仍存在；真机进入关注/动态旧版 tab 观察净化与 tab 行为。
- 证据：E002, E000

#### 路径：dynamic_compose

- 状态：static_invoke_observed
- 变化：指纹 30210371…（基线 4d90f94a…），类 902→905（+3）、Compose 方法 131→133（+2），外部调用边 449 未变。
- 可能影响：新增 2 个 Compose 方法与 3 个类，可能是动态卡片新组合入口，也可能是包装层/内部类；调用边不增说明尚未观察到新调用者，若为真实入口则 Compose 侧净化与回复菜单可能漏挂。
- 验证：按名重读 9.23.0 中 dynamic_compose 的类清单与基线取差集，定位 +3 类是否带 @Composable；检查 DynamicPurifyFeatureInstaller 的组合函数锚点是否为新增或既有签名；真机验证 Compose 动态卡片净化。
- 证据：E002, E012

#### 路径：dynamic_opus

- 状态：static_invoke_observed
- 变化：指纹 40d8ef00…（基线 3b68a96a…），类 889、Compose 方法 41、外部调用边 267 与基线完全相同，仅哈希变。
- 可能影响：Opus 家族结构未变，最可能是重排；但 Opus 的协议面（KOpusMoss/OpusMoss）在未归类协议列表中，模块是否登记 Opus 专属 Hook 与兜底未取证，服务端开关控制的 Opus 卡片视觉变体静态不可见。
- 验证：比对 Opus 家族 889 类签名集合与基线；grep 模块中是否存在 Opus 相关锚点类名；真机分别查看动态广场与个人空间的 Opus 卡片，检查净化与回复入口是否生效。
- 证据：E002

### home

首页登记两条路径。home_legacy 规模与基线完全相同（417 类、65 个 Compose 方法），仅外部调用边 292→293，指纹由 e3c47c32… 变为 2e93ed14…；同规模下单边变化通常指向新增调用点或编译器/重排造成的调用边重定位，不能直接判定新样式或破坏。home_new_frame 66 类/11 Compose 方法/60 边双侧一致，仅指纹变化，混淆改名或 DEX 重排足以解释，属于最需要排除假阳性的一类变化。模块侧（E016，HomeFrameTabLocator.kt）对新首页框架完全不依赖混淆名：以未混淆锚点 tv.danmaku.bili.khome.vm.HomeFrameViewModel 出发，经 ViewModel 字段泛型两跳收集候选，再用 kotlinx.serialization 的 SerialDescriptor.serialName 精确比对 tv.danmaku.bili.khomeapi.frame.HomeTabData / HomeTabItemData，并按 dex field_ids 排序重建字段声明顺序与构造器参数窗口对齐；任一形状不符即返回 Failed 而整层不装，default_selected 读不到也失败。该定位器对上述指纹变化天然免疫，但前提是宿主仍带 HomeFrameViewModel 与这两个序列化名，静态证据中未见对 9.23.0 的实际解析结果，属未知。缺省风险点在于 home_legacy 少一处的调用边是否落在模块所 Hook 的入口上，目前无方法级定位证据。

证据：E003, E013, E016, E017

#### 路径：home_legacy

- 状态：static_invoke_observed
- 变化：类数 417、Compose 方法 65 与基线一致，外部调用边 292→293，指纹 e3c47c32…→2e93ed14…，结构或调用路径被标记为 changed。
- 可能影响：若新增/重定位的调用边落在模块所 Hook 的首页内容或 Tab 入口上，可能出现 Hook 点命中数量或参数序变化；也可能仅是编译器与 DEX 布局变化，属假阳性。静态证据不足以判断模块该路径是否仍能装点。
- 验证：用同一分析口径对 9.22.0/9.23.0 两侧按方法体哈希对齐该路径的类与方法，定位那 1 条差异边所属的类与方法；再在真机 9.23.0 上确认 frameSwitch（large/medium 屏档、dd.use_new_home_frame、sp_key_new_home_frame_test）取值，确认实际走哪条首页框架。
- 证据：E003, E013

#### 路径：home_new_frame

- 状态：static_invoke_observed
- 变化：类 66、Compose 方法 11、外部调用边 60 与基线完全相同，仅指纹 5b53c557…→8ebdb981… 变化。
- 可能影响：计数不变说明不存在新增或删除的可见结构，指纹变化可由混淆改名、DEX 重排或方法体改动解释。模块 HomeFrameTabLocator 以未混淆的 HomeFrameViewModel 与序列化名为锚，不依赖混淆名，理论上仍可解析；但 9.23.0 上是否仍返回 Found 未验证。
- 验证：对 9.22.0/9.23.0 两侧逐类比较 method_bodies_sha256，确认指纹差异来源是改名/重排还是方法体变化；真机开新框架后抓 HomeFrameTabLocator.resolve 的结果（Found/Failed/Absent 及失败 reason），验证 tab/bottom 槽位与 default_selected 是否解析成功。
- 证据：E003, E016, E017

### search

搜索页登记两条路径与两个已登记协议。search_native 规模不变（1149 类、1 个 Compose 方法），外部调用边 4083→4085，指纹变化；search_compose 是唯一规模增长的路径：1508→1538 类（+30）、Compose 方法 346→354（+8）、外部调用边 1069→1107（+38），指纹亦变，属于需优先复核的结构变化。两侧 search_java_moss 24 定义/23 边、search_kotlin_moss 52 定义/18 边计数一致，说明协议面在本版未见结构变化。模块侧（E015，SearchHomeRecommendLocator.kt）以静态常量 com.bilibili.search2.api.SearchSquareType 与 SearchReferral\$Guess 为锚，枚举 com.bilibili.search2.discover.a–z 与 SearchDiscoverViewModel 及其 $a–$z/$0–$9 嵌套后缀，并要求投递方法、refresh 方法、载体字段、缓存字段均 singleOrNull，任一歧义即整体返回 null；因此若 search_compose 新增的类落进 discover 包或增加候选，会导致定位失败而非误装，这是本版最值得真机验证的分支。协议调用方样本（E018）显示 search_native 结果类 com.bilibili.search2.result.a 直接构造 SearchMoss 并发起请求，属跨家族消费者，但未读其运行条件。

证据：E004, E014, E015, E018

#### 路径：search_native

- 状态：static_invoke_observed
- 变化：类数 1149 与 Compose 方法 1 不变，外部调用边 4083→4085，指纹 a37fd3be…→3c742345…；对应协议 search_java_moss 与 search_kotlin_moss 定义与调用边数与基线一致。
- 可能影响：原生搜索结果页新增两条调用边，可能对应新增的扩展入口或回调而影响模块在结果列表上的 Hook 命中点；协议面无结构变化说明当前 Moss 通道计数未变，但仍无法证明模块的协议消费者命中，且接口分发不在此静态边解析范围内。
- 验证：两侧按方法体哈希比对以定位新增的 2 条边所属调用者，并核对 com.bilibili.search2.result.a 的请求构造路径；真机在 9.23.0 上以通用搜索词进入原生结果页，记录模块日志是否产生搜索请求层 Hook 回调。
- 证据：E004, E018

#### 路径：search_compose

- 状态：static_invoke_observed
- 变化：类 1508→1538（+30）、Compose 方法 346→354（+8）、外部调用边 1069→1107（+38），指纹 d5f86748…→01be93a2…，是四条路径中唯一规模增长的一条。
- 可能影响：增长集中在 Compose 家族，可能新增搜索聚合页组件；若新增类落入 com.bilibili.search2.discover 或 main.data 的枚举命名空间，SearchHomeRecommendLocator 的 singleOrNull 约束可能因候选歧义而整体返回 null，导致搜索首页推荐清理不装（失败关闭而非误 Hook）。
- 验证：列出 9.23.0 新增的 30 个类并核对其包名与序列化/类型形状，判断是否进入 discover/main.data 候选集；真机开 Compose 搜索页抓 SearchHomeRecommendLocator.locate 的 deliveryCandidateCount 与返回值，确认是唯一候选还是歧义。
- 证据：E004, E014, E015

### detail

detail 页共有三条登记路径。detail_legacy 在目标与基线两侧均为 0 类、0 Compose 方法、0 外部调用边，指纹为固定空值（4f53cda1…），只能说明静态探测未命中旧原生详情族，不能等同于页面功能消失，也未排除其被迁移到 theseus 家族或仅由服务端下发渲染。detail_theseus_ugc 与 detail_theseus_united 在 9.22→9.23 之间计数完全一致（1590 类/22 Compose/494 边；3776 类/61 Compose/3617 边），仅 fingerprint 改变，属“结构哈希变化”而非计数级新增，优先按混淆改名、DEX 重排、编译器变化解释；真实调用边增删需按类级方法体哈希比对才能确认。协议侧 detail_java_moss（32 定义/30 边）与 detail_kotlin_moss（76 定义/34 边）也是计数不变、运行启用未知，说明 UGC 详情并存两套 MOSS 消费者，模块是否有跨家族消费者与兜底未读。模块侧存在 DetailModulePurify、DetailUnitedModulePurify、DetailUnitedPresentationPurify、DetailViewPurify、DetailAppPromotion、HomeVerticalDetail 等安装器，但定位锚点、生效版本窗口与是否对两条 theseus 路径都注册均未知。所有路径 status 保持静态矩阵原值，不做通过判定。

证据：E000, E005

#### 路径：detail_legacy

- 状态：absent
- 变化：目标 9.23.0 与基线 9.22.0 均为 0 类、0 Compose 方法、0 外部调用边，指纹同为 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945，无结构变化。
- 可能影响：若模块存在仅面向旧原生详情页的 Hook 安装器，其定位会静默失败或走兜底；但 absent 只表示静态探测未命中，不能断言页面或功能消失。
- 验证：用 family_evidence 对 detail_legacy 在两版本按类名/方法体哈希对拍，确认探测口径是否覆盖迁移到 other 包的旧类；再以 module_source 读 DetailViewPurifyFeatureInstaller 等安装器，确认对 absent 是否有显式跳过与日志。
- 证据：E000, E005

#### 路径：detail_theseus_ugc

- 状态：static_invoke_observed
- 变化：计数层面无变化（1590 类、22 Compose 方法、494 外部调用边两侧一致），仅 fingerprint 由 46eb73fe… 变为 24380c8b…，属结构哈希变化。
- 可能影响：可能影响模块对 UGC 详情页的模块净化、推广清理与评论/MOSS 净化入口；若为混淆改名，现有按名定位的定位器可能失效，但也可能是无功能影响的编译器差异。
- 验证：对两版本 detail_theseus_ugc 做类级方法体哈希差集，找出变化类并映射到模块定位器锚点（如 DetailModulePurifyPolicy 使用的特征名）；真机对 UGC 详情页各净化项逐项开关验证。
- 证据：E000, E005

#### 路径：detail_theseus_united

- 状态：static_invoke_observed
- 变化：计数层面无变化（3776 类、61 Compose 方法、3617 外部调用边两侧一致），仅 fingerprint 由 84fc7294… 变为 3c6a9dce…，属结构哈希变化。
- 可能影响：united 详情页是合并类页面，模块的 DetailUnitedModulePurify 与 DetailUnitedPresentationPurify 若依赖混淆名或固定类序，可能受影响；是否存在平板/宽屏或服务端开关下的样式分叉静态未知。
- 验证：按类级哈希比对两版本 united 族差异类，交由 module_source 核对这些类是否出现在 DetailUnited*Policy 的定位条件中；真机在手机与平板/宽屏两种尺寸下分别验证模块净化项。
- 证据：E000, E005

### pgc

pgc 页两条登记路径均为 static_invoke_observed，运行启用未知。pgc_legacy 与 pgc_theseus 在 9.22→9.23 之间的类数、Compose 方法数与外部调用边数完全一致（215 类/251 边；1579 类/70 Compose/732 边），仅 fingerprint 变化（90b9274f… 与 1971813d… 对基线 edd97808… 与 79031b63…），因此当前证据只支持“结构哈希变化”，不足以说明新旧样式栈并存关系或切换条件发生变化。协议侧 pgc_player_moss（12 定义/3 实际调用边）与 pgc_view_moss（14 定义/7 实际调用边）计数同样未变，3/7 条调用边相对定义数偏低，说明这两个 MOSS 接口未被静态全量消费，模块是否拦截 PGC 播放器与 view 协议未知；同时 unregistered_protocols 中仍列有 ViewMoss/KViewMoss 与 KViewMoss 等条目，提示存在未被登记协议承载的 PGC 视图流量，不能因 pgc_view_moss 已登记就认定覆盖完整。模块侧 PgcAutoActivityPopupFeatureInstaller/Policy 与 PgcAutoActivityPopupLocator 已存在，其定位锚点是否仍匹配 9.23.0 的 legacy/theseus 结构需逐条核对。legacy 与 theseus 两条路径的并存触发条件（版本、平板宽屏、服务端开关）在本次静态证据中均未读到，全部记为未知。

证据：E000, E006

#### 路径：pgc_legacy

- 状态：static_invoke_observed
- 变化：计数无变化（215 类、0 Compose 方法、251 外部调用边两侧一致），仅 fingerprint 由 edd97808… 变为 90b9274f…，属结构哈希变化；legacy 仍存在，未被 theseus 取代。
- 可能影响：模块 PgcAutoActivityPopup 等仅在 legacy 生效的 Hook 若按混淆名定位，可能因改名失效；若实际仍走 legacy，相关自动弹窗净化功能可能漏拦。
- 验证：比对两版本 pgc_legacy 类级方法体哈希差异，用 module_source 读取 PgcAutoActivityPopupLocator 的检索锚点并核对是否命中；真机进入 PGC 详情/播放页观察活动弹窗是否被拦截并记录日志。
- 证据：E000, E006

#### 路径：pgc_theseus

- 状态：static_invoke_observed
- 变化：计数无变化（1579 类、70 Compose 方法、732 外部调用边两侧一致），仅 fingerprint 由 79031b63… 变为 1971813d…，属结构哈希变化。
- 可能影响：theseus 为 Compose 主导的 PGC 页面，模块若缺少对应安装器则新旧栈覆盖不对称；协议侧 pgc_view_moss 仅 7 条实际调用边，可能存在未拦截的视图协议消费路径。
- 验证：对 pgc_theseus 做两版本类级哈希差集并与模块安装器清单交叉；用 protocol_evidence 核对 pgc_view_moss/pgc_player_moss 调用方分布，确认是否均在 theseus 页内；真机在 theseus PGC 页验证净化与弹窗拦截。
- 证据：E000, E006

### player

player 页两条登记路径在 9.23.0 均有静态调用边观测（E007），因此不属 absent，但均为“静态可见、运行未知”。player_java 类数与外部调用边数与基线完全相同（853/3091），唯一差异是结构指纹 6cc542…79c2→87598f…9d01；这种“计数不变、哈希变”的组合最符合方法体内容变更、常量/内联或类排序变化，也可能只是混淆改名或 DEX 重排，必须用同类异版对拍排除。player_kotlin 为 +3 类、+3 外部调用边，属小幅增量，可能是新增匿名/lambda 类或解析辅助类，仍需区分“新样式”与“编译产物变化”。协议层 player_java_moss（18 definitions/2 实际调用边）与 player_kotlin_moss（34/3）两侧完全一致，说明协议面本身没有可静态观测变化，但这不等于模块的 Hook 点仍有效：Moss 方法签名不变而调用方类名变化同样会让定位器失效。本单元引用源码覆盖播放器缓冲、能力、倍速、弹幕净化、赞助商等定位器与安装器（module coverage 标注为 requires_installer_review），但预取证据未提供这些源码内容，无法据此断言定位器仍命中新宿主，记为未知。

证据：E000, E007

#### 路径：player_java

- 状态：static_invoke_observed
- 变化：类数 853 与外部调用边 3091 与基线一致，但结构指纹由 6cc542ac…79c2 变为 87598f9e…9d01（E007）。
- 可能影响：若变化是类/方法名改名或签名调整，依赖混淆名或固定签名的播放器定位器（缓冲、倍速、能力、弹幕净化等）可能找不到钩子点；若只是 DEX 重排或方法体常量变化，则影响有限。当前无法区分。
- 验证：以基线 9.22.0 与 9.23.0 做同名类方法集/签名差异对拍，列出新增、删除、改签名清单；再用 9.23.0 实机安装模块后抓取安装器定位日志，确认每个播放器定位器是否在 install 期命中而非落入兜底分支。
- 证据：E000, E007

#### 路径：player_kotlin

- 状态：static_invoke_observed
- 变化：类数 351→354、外部调用边 474→477，指纹由 7739ae27…65a3 变为 78304c71…c61e（E007），属小幅结构增量。
- 可能影响：新增的 3 个类可能是播放器侧新增 lambda/匿名类或解析辅助，若模块按类名/数量枚举候选，可能出现歧义候选或新候选被漏检；也可能是既有类因编译变化被拆分。
- 验证：对拍两版该类族成员列表，定位新增类的父类、被调用方与调用方；结合 player_kotlin_moss 的 3 条实际调用边回溯调用者类是否为新增类，再在真机验证播放器相关开关是否仍被执行。
- 证据：E007

### danmaku

danmaku 页两条路径状态分化明显。danmaku_legacy 在目标与基线两侧均为 0 类、0 外部调用边（absent，指纹 4f53cd…945 相同），说明在该 9.22.0→9.23.0 对比窗口内，冻结静态证据未观测到旧版弹幕实现；按规则 absent 不等于弹幕功能消失，旧实现可能已被移除、被迁入其他类族，或该家族选类规则本身不再匹配。danmaku_kotlin 为 116 类/107 边增至 118 类/111 边，指纹 aede60…8141→29343c…ff68，并含 2 个 Compose 方法（两版相同），是当前唯一可观测的弹幕承载家族，属小幅增量。协议层 danmaku_java_moss（22 definitions/20 实际调用边）与 danmaku_kotlin_moss（46/14）完全不变，说明弹幕相关 Moss 请求协议静态稳定，但协议不变不代表调用方类名不变，模块的净化策略（DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy）是否仍能挂到调用链上为未知，预取证据未包含这些源码内容。此外该 APK 的 unregistered_protocols 中出现多条与弹幕/直播/播放相关未登记协议（如 DanmuMoss、KDanmuMoss、PlayerMoss 等），本单元未分析其消费者，不能据此判定弹幕样式已穷尽。

证据：E000, E008

#### 路径：danmaku_legacy

- 状态：absent
- 变化：目标 9.23.0 与基线 9.22.0 均为 0 类、0 外部调用边，指纹同为 4f53cda1…b945（空集哈希），窗口中无变化（E008）。
- 可能影响：若旧版弹幕实现确实已不存在，模块中面向 legacy 弹幕的 Hook/安装路径将无目标，只能依赖 kotlin 弹幕家族；若只是选类规则不再命中，则模块对旧弹幕的兜底可能静默失效。两者影响不同，当前无法区分。
- 验证：用基线更早版本（含 legacy 类的版本）确认该家族选类规则曾命中哪些类，再在 9.23.0 检查这些类是否改名或在其他包中出现；同时真机观察旧式弹幕渲染路径（如兼容模式/小窗）是否仍走模块 Hook。
- 证据：E008

#### 路径：danmaku_kotlin

- 状态：static_invoke_observed
- 变化：类数 116→118、外部调用边 107→111，Compose 方法数保持 2，指纹由 aede60d2…8141 变为 29343ccb…ff68（E008）。
- 可能影响：弹幕主承载家族出现小幅结构增量，弹幕净化等模块功能若按该类族的类名或方法符号定位，可能遇到新增候选歧义或漏检；协议侧 danmaku_kotlin_moss 的 14 条实际调用边两版一致，说明协议入口未变但调用方可能变化。
- 验证：对拍两版 danmaku_kotlin 类清单，定位新增 2 个类的语义与被调用边来源；核对 14 条 moss 调用边中调用者类在两版是否同名；真机上开启净化开关并确认过滤点实际触发。
- 证据：E008

### story

故事/动态相关两级家族在 9.23.0 与 9.22.0 对比：story_native 保持 2064 类、39 个 Compose 方法不变，仅外部调用边 2190→2189（减 1）与指纹由 5c988a71… 变为 5e093f61…；story_kotlin 两侧均为 0 类/0 方法/0 边且指纹同为 4f53cda1…（即空集指纹），属结构性 absent 而非功能消失推断依据。该家族未见登记的协议消费者，protocols 为空，故不存在可引用的跨家族协议边证据。模块侧涉及 Story 的源码有 StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller/StoryActionIconsPolicy、PlayerStoryFreeDataPromotionAccess 与 HomeVerticalDetailFeatureInstaller/Routing，但本轮快照为 published_unverified_worktree 且工作树脏，未逐文件读取其安装条件与定位兜底，因此模块是否覆盖 9.23.0 的 story 样式、是否存在旧/新并存栈与平板宽屏分支，均保持未知，不能判定路径可用或失效。单边减少也可能来自内联、编译器版本或调用点合并，需真机/日志对拍。

证据：E000, E009

#### 路径：story_native

- 状态：static_invoke_observed
- 变化：类数 2064 与 Compose 方法数 39 与基线一致，外部调用边 2190→2189（-1），家族指纹 5c988a71… → 5e093f61…。
- 可能影响：单边差异与指纹变化可由 DEX 重排/混淆改名/内联解释，无法区分是否出现新原生样式；模块 Story 安装器（StoryPurify/StoryActionIcons/HomeVerticalDetailRouting）在此版本是否命中未读源码，覆盖状态未知。
- 验证：对 9.22.0/9.23.0 逐类比对 story_native 类清单与缺失的那条调用边的调用者/被调用者；真机在故事页与纵向详情页打点 StoryActionIconsFeatureInstaller 与 HomeVerticalDetailRouting 的定位结果（命中类名、失败原因）。
- 证据：E009

#### 路径：story_kotlin

- 状态：absent
- 变化：目标与基线两侧均为 0 类、0 Compose 方法、0 外部调用边，指纹同为 4f53cda1… 空集值，无变化。
- 可能影响：该路径在本样本静态不可见，不代表故事页 Kotlin/Compose 实现消失；若宿主存在未归类到该家族的实现，模块的 Hook 覆盖无法由此路径保证。
- 验证：在真机故事页抓取类加载日志，确认是否存在未登记到 story_kotlin 的 Compose 出入口；用 family_evidence 对目标侧重跑以排除抽样遗漏。
- 证据：E009

### mine

我的页两条登记路径均为 static_invoke_observed。mine_native 在 9.23.0 与 9.22.0 的类数（205）、Compose 方法数（6）、外部调用边（47）完全一致，仅指纹 8b472d1d… → fb84bc78… 变化；mine_account_model 同样为 132 类/0 Compose/44 边不变，指纹 689163bf… → 25425a52… 变化。两条路径的结构计数零差异，指纹变动更符合混淆改名或 DEX 重排，尚无证据表明出现新的我的页样式家族；但计数相同也不能证明调用边端点未改变。协议侧未登记到这两条路径，seed 中 protocols 为空，故无协议消费者证据可引用。模块侧 MineComponentFilterFeatureInstaller、MineComponentSnapshot(Store/QueryContract/QueryClient/HostBridge) 与 MineVipFeatureInstaller 构成组件过滤与快照链路，但源码快照脏且未逐文件读取，快照协议版本协商、服务端开关下组件缺失时的兜底均为未知。结论：两路径需安装器与真机验证，不得视为适配通过。

证据：E000, E010

#### 路径：mine_native

- 状态：static_invoke_observed
- 变化：类数 205、Compose 方法 6、外部调用边 47 与基线完全一致，仅家族指纹 8b472d1d… → fb84bc78…。
- 可能影响：计数不变前提下指纹变化倾向混淆/重排，但无法排除调用边端点或方法体行为变更，进而影响 MineComponentFilter 的组件识别与快照读取；实际命中未知。
- 验证：逐类比对两版本 mine_native 的 method_bodies_sha256 差异集合，确认变化是否集中在枚举/SuspendLambda 等非逻辑类；真机在我的页打点 MineComponentFilterFeatureInstaller 的组件解析结果与快照读写是否成功。
- 证据：E010

#### 路径：mine_account_model

- 状态：static_invoke_observed
- 变化：类数 132、外部调用边 44 与基线一致（Compose 方法均为 0），指纹 689163bf… → 25425a52… 变化。
- 可能影响：账户模型字段/序列化名若改名会影响 MineVipFeatureInstaller 与快照查询契约的解析命中；结构计数不变不能证明字段语义未变。
- 验证：比对两版本 mine_account_model 字段名与 serialName 清单差异；真机检查 MineComponentSnapshot 查询契约与 HostBridge 返回值是否可解析、VIP 相关字段是否仍被识别。
- 证据：E010

### F001：评论区五条路径指纹全变，但四条仅疑似重排，不能判为新样式
事实：comment_legacy_v2(495 类/0/730)、comment_native_legacy(46/0/128)、comment_native_next(4/0/13)、comment_native_exp3(11/0/18) 在 9.22.0→9.23.0 之间类数、Compose 方法数、外部调用边数逐项相同，仅结构哈希不同（E001）。推断：在类规模与调用边完全一致而哈希变化的情形下，混淆改名、DEX 重排或编译器常量变化是更可能解释；若属于真实样式替换，通常伴随计数或边集合变化。反例/替代解释：混淆器可能改变成员顺序或常量池而不改类数，但成员重排同样会使按序位绑定的 Hook 失效；另有可能是同名类内方法体被替换却保持方法与边计数。因此不能断言「无变化」，也不能断言「新样式」。运行时启用状态、安装器是否命中均未知（runtime_enabled=unknown，module_coverage=requires_installer_review）。
反例与替代解释：若签名集合差分显示四条路径零签名差异，则重排解释占优，定位器若按签名匹配即可沿用；若差分出现方法增删或签名变化，则「仅重排」被推翻，需按真实结构变更处理。
建议：以 9.23.0 base.apk 与基线对四条路径分别产出「类名+方法签名」集合差分（忽略顺序），把差异归类为顺序变/签名变/方法体变；同时 grep 模块 CommentClassicStyleLocator、CommentNativeBindingCatalog 的锚点字符串是否仍存在于目标 APK，得到定位器覆盖结论后再安排真机分支验证。
证据：E001, E000

### F002：comment_compose 计数增量（+47 类 / +8 Compose 方法 / +39 边）是评论区唯一结构变化候选，性质未定
事实：comment_compose 由 2088 类、170 Compose 方法、1099 外部调用边增长到 2135、178、1138（E001，E019 复核一致）。深挖 E011 与本轮重读 E021 的样本类（CardReportAction/PageReportAction 枚举、QuizH5Type、CommentOverlayShowResult、DefaultPublisherImageUploader$fingerprint lambda、following 下注解桩）均 compose_signatures 为空，且这些样本并不属于 9.23.0 相对基线的 +47 类差集，因此对增量来源没有直接证明力，只能说明当前抽样未覆盖 178 个 Compose 方法的实现面。推断：新增的 8 个 Compose 方法可能是评论卡片/回复按钮的新组合入口，也可能是 Compose 编译器插件为默认参数生成的 $default 重载、既有组合函数拆分出的中间函数或实验分支死代码；若为真实新入口且模块按旧组合函数签名锚定，CommentReplyButtonCompose、CommentComposeViewAccess、CommentComposePurifyBridge 存在漏挂可能。反例/替代解释：方法数与调用边数的增加不构成 Hook 覆盖面变化证据，外部调用边 +39 也可能来自内部 lambda 类的外部引用解析；服务端实验分组造成的样式分叉在结构计数上可能完全不可见。运行时启用与安装器命中均未知（runtime_enabled=unknown，module_coverage=requires_installer_review）。
反例与替代解释：若 47 个新增类全部为无外部调用者的接口、常量包装层或 $default 合成方法，则增量解释为包装层/编译器产物，F002 降为“仅记录计数增量”；若差集中存在被评论主容器实际调用、且模块锚点未覆盖的组合函数，则候选可升级为已确认的覆盖缺口；若差集为空或与模块锚点完全重合，则应回到重排/构型解释。
建议：第一步先取差集：列出 9.23.0 独有且不在基线的 47 个类，标注是否带 @Composable、是否被外部调用边命中、是否为 $default 重载或编译器合成类；第二步只对差集中真正的组合函数入口核对模块硬编码的 FQN 是否仍存在于目标 APK（CommentComposeViewAccess、CommentReplyButtonCompose、CommentComposePurifyBridge）；第三步用 module_source 读取 CommentPurifyFeatureInstaller 的安装前置条件确认锚点缺失时是静默跳过还是走兜底；最后才在真机验证 Compose 评论区净化与回复按钮可见性。
证据：E001, E019, E011, E021

### F003：动态页：dynamic_legacy 与 dynamic_opus 疑似仅重排；dynamic_compose 计数小增量性质未定，Opus 协议消费者未取证
事实：dynamic_legacy(2020 类/53 Compose 方法/1444 边) 与 dynamic_opus(889/41/267) 三项计数在 9.22.0 与 9.23.0 逐项相同，仅结构哈希不同；dynamic_compose 由 902/131/449 变为 905/133/449，类与方法增加而外部调用边持平（E002，E020 复核一致）。深挖 E012 与本轮重读 E022 的样本全部位于 kntr/app/following/followinglist/ 下，为枚举 FollowingListArchiveUploadStatus、方法为空的 __hashKt 合成类与 androidx_compose_runtime_Composable 注解实现桩，compose_signatures 为空，既非 Opus 卡片入口也非动态主容器，无法代表 905 类整体。协议侧仅有计数：dynamic_java_moss 134 定义/134 边、dynamic_kotlin_moss 382 定义/27 边（两侧一致），尚无任何“这 27 条边由哪个家族消费”的调用者归属证据；KOpusMoss/OpusMoss/DynamicMoss 仍在未归类协议列表中，定义为未归类不等于未被消费。推断：两族“指纹变、计数不变”更像 DEX 重排、混淆改名或常量池变化；dynamic_compose 的 +3 类/+2 方法可能是新增组合入口，也可能是 Compose 编译器生成的重组 lambda、$default 参数类或包装层——后一类产物天然表现为“类增而调用边不变”，因此边数持平不能反向证明“无新入口”。反例/替代解释：外部调用边由调用者解析决定，Compose 内部间接调用与反射入口本就不易解析，边数不变也可能掩盖真实新入口；服务端 A/B 控制的 Opus 视觉变体没有结构差异时静态完全不可见。运行时启用、安装器覆盖与平板/宽屏分栏均未知。
反例与替代解释：若差集类全为编译器合成或包装层，则“新入口”推断被推翻，仅留重排记录；若 protocol_evidence 显示 Opus 独立消费 KOpusMoss 而模块仅登记动态主族协议，则存在独立的 Opus 协议覆盖缺口，应单列；若签名差分显示两族零差异，则重排解释占优；若服务端开关切换后视觉分叉但结构不变，则只能靠真机与抓包佐证，静态不得下结论。
建议：按子问题分别收敛：(a) 对 dynamic_legacy 与 dynamic_opus 做类名+方法签名集合差分（忽略顺序），确认是重排还是签名变；(b) 取 dynamic_compose 差集类，按是否为编译器合成类/重组 lambda 分组，仅对真实组合函数核对 DynamicPurifyFeatureInstaller/DynamicPurifyPolicy 的锚点；(c) 用 protocol_evidence 抽查 dynamic_kotlin_moss 的实际调用者类，判定其是否跨 legacy/compose/opus 三族以及 Opus 是否独立消费 KOpusMoss/OpusMoss；(d) 最后在真机分别进入动态旧版 tab、Compose 动态流与 Opus 卡片（含平板宽屏）验证净化与回复入口。
证据：E002, E020, E012, E022

### F004：search_compose 类增长与搜索首页推荐定位器的候选歧义风险（未证实）
事实：search_compose 目标侧 1538 类、354 个 Compose 方法、1107 条外部调用边，基线为 1508/346/1069（E004、E014）。E014 的抽样只给出 kntr/app/search 与 kntr/app/search/aggregate/page 下的 __hashKt 与 annotationImpl$androidx_compose_runtime_Composable 合成类，属有界摘录，既不能证明新增的 30 个类位于何处，也不能据此认定增长来自新页面。模块侧 SearchHomeRecommendLocator（E015）以 com.bilibili.search2.api.SearchSquareType、SearchReferral$Guess 为锚，枚举 discover.a–z 与 SearchDiscoverViewModel 及 $a–$z/$0–$9 后缀，对投递方法、refresh、载体字段、缓存字段以及 main.data.a–z 状态点均要求 singleOrNull，任一歧义即整体返回 null，属失败关闭。推断：只有当新增类确实落入 discover.* 或 main.data.* 并满足形状约束时，候选数才会大于 1 而使特性不装。反例/替代解释：新增类可能全部位于 aggregate 或其他子包；增长也可能来自 Compose 编译器生成的合成类（如 E014 已见的 __hashKt/annotationImpl 模式）或方法体拆分，与 discover/main.data 完全无关。当前无任何证据表明新增类进入了定位器的枚举空间，故本项仅为待验证假设。
反例与替代解释：若新增 30 个类全部位于 discover/main.data 之外，或位于其内但类型形状不满足定位器约束（如缺少投递/refresh 方法或字段非唯一），则候选歧义假设被推翻，增长仅属普通功能迭代或合成类变化。
建议：最小补证：(1) 按完整二进制名导出 9.23.0 相对 9.22.0 的 30 个新增类并做包名聚类，确认是否命中 com.bilibili.search2.discover.* / main.data.* 及 SearchDiscoverViewModel 嵌套后缀；(2) 若命中，逐类核对投递方法签名、refresh 方法、载体字段与缓存字段形状，判断是否真能构成第二候选；(3) 真机抓 SearchHomeRecommendLocator.locate 的 deliveryCandidateCount 与 delivery/state 是否 null，以区分“宿主无该结构”与“候选歧义”。在上述证据齐全前不得宣称特性失效。
证据：E004, E014, E015

### F005：home_new_frame 零计数变化仅指纹变动，优先排除改名/重排假阳性
事实：home_new_frame 两版均为 66 类、11 个 Compose 方法、60 条外部调用边，仅指纹 5b53c557…→8ebdb981…（E003、E017）。E017 的样本为 tv.danmaku.bili.khome.vm.HomeFrameViewModel 及其 dispatchAction/map 续体，字段类型呈 Lrje; 等混淆引用——注意类名本身未混淆，被混淆的是其字段类型。推断：计数零变化配合指纹变化是混淆改名或 DEX 重排的典型信号，而不是新样式。模块 HomeFrameTabLocator（E016）刻意不依赖混淆名，改用未混淆锚点 HomeFrameViewModel、序列化名 tv.danmaku.bili.khomeapi.frame.HomeTabData/HomeTabItemData 与 dex field_ids 排序重建字段顺序，并对反序列化构造器参数窗口逐个比对；形状不符即返回 Failed 而整层不装。但该策略成立的前提（9.23.0 仍含 HomeFrameViewModel 类与这两个精确 serialName）在本次证据中未被直接验证，属未知。反例：也可能是方法体级改动，例如 tab/bottom 元素集合或 default_selected 类型变化，会令定位器 Failed。
反例与替代解释：若两侧 method_bodies_sha256 完全一致而仅类名/布局不同，则为纯改名或重排，本项可降为无影响；若 resolve 返回 Found 且槽位完整，新框架解析风险即被推翻。
建议：最小补证：(1) 在 9.23.0 类清单中确认 tv.danmaku.bili.khome.vm.HomeFrameViewModel 存在，并在其可达类中确认 serialName 仍为 tv.danmaku.bili.khomeapi.frame.HomeTabData / HomeTabItemData；(2) 两侧逐类比较 method_bodies_sha256，判定差异是改名还是方法体变化；(3) 真机在 large/medium 屏档下分别抓 HomeFrameTabLocator.resolve 的 Resolution 与失败 reason，核对 tab/bottom 槽位与 default_selected 是否解析成功。E016 注释所述 frameSwitch（dd.use_new_home_frame、sp_key_new_home_frame_test）属源码注释，未经实测。
证据：E003, E016, E017

### F006：home_legacy 与 search_native 少量新增调用边位置未知，可能落在模块 Hook 入口附近
事实：home_legacy 外部调用边 292→293、search_native 4083→4085，而类数与 Compose 方法数在两侧均不变（E003、E013、E004）。协议侧 search_java_moss 24 定义/23 边、search_kotlin_moss 52 定义/18 边与基线一致（E004）；E018 中可见的调用者样本为 Lcom/bapis/bilibili/polymer/app/search/v1/SearchMossKtxKt（归类 external_or_unknown），并可见 SearchMoss 的 (String;I;Lcom/bilibili/lib/moss/api/CallOptions;) 等构造签名，但摘录未包含草稿所称的 com.bilibili.search2.result.a 直接构造 SearchMoss 的调用点，该具体消费者仍属未证实。推断：新增边可能对应新增调用点、重载拆分或编译器内联引起的边重定位，也可能落在模块已登记锚点（首页 Tab/底栏、SearchSquareType 载体）附近而影响命中；接口分发与运行开关不在静态边解析范围内。反例：差异边可能只属于未启用的实验分支或日志/埋点路径，对 Hook 无实际影响。
反例与替代解释：若差异边所属方法在模块源码中未被任何定位器或 Hook 引用，本项可判定为对适配无直接影响；若差异边正是被 Hook 方法的重载拆分或新增入口，则实际命中可能减少，需要扩展定位。
建议：最小补证：(1) 对 home_legacy 与 search_native 分别按方法体哈希对齐两版，输出差异边的调用者类/方法签名与被调目标，定位那 1 条与 2 条边的具体位置；(2) 判断差异边所属方法是否出现在模块定位锚点集合中，据此决定是否需扩展定位器；(3) 用 protocol_evidence 重新取全 search_java_moss 调用者列表，确认是否存在 search2.result.* 等跨家族消费者及其运行条件。
证据：E003, E004, E018

### F007：detail 两条 theseus 路径两侧计数一致、仅指纹变化：结构哈希变化候选，原因（改名/重排/方法体替换）未区分
事实：detail_theseus_ugc 两侧均为 1590 类、22 Compose 方法、494 外部调用边，指纹 46eb73fe…→24380c8b…；detail_theseus_united 两侧均为 3776 类、61 Compose 方法、3617 外部调用边，指纹 84fc7294…→3c6a9dce…（E005）。计数相同说明未观测到类/方法/边数量级变化，但每族预取仅两个类样本（E005 limits：Two class samples per family），未做类级方法体哈希差集，因此“仅 DEX 重排”与“类数不变下方法体替换”目前不可区分。detail_legacy 两侧 absent 且指纹为固定空值，只表示静态选类未命中，不能推出页面消失或已迁移。模块侧仅有安装器文件路径（DetailModulePurify/DetailUnitedModulePurify/DetailUnitedPresentationPurify/DetailViewPurify/DetailAppPromotion/HomeVerticalDetail），其锚点与版本门控未读，不能断言是否依赖易变短名。
反例与替代解释：若方法体哈希差集为空（仅常量池/顺序变化），可支持“无功能影响”；若差异类全部落在模块定位条件之外，则影响限于未知；若真机日志出现定位失败，则推翻“仅重排”的解释。平板/宽屏与服务端开关下的样式分叉静态不可见，需真机分档验证。
建议：先做方法级差集：对 detail_theseus_ugc/united 两版本按类名+方法签名+method_bodies_sha256 对齐，输出新增/删除/变更清单，判定是仅重排还是方法体变化；再把差异类与 DetailModulePurifyPolicy、DetailUnitedModulePurifyPolicy、DetailUnitedPresentationPurifyPolicy 的定位条件交叉，确认锚点是否落在差异集合上；随后真机在 UGC 详情与 united 详情分别逐项开关净化，记录安装器命中与兜底分支日志。
证据：E005, E000

### F008：pgc 双栈计数不变仅指纹变化；PGC MOSS 调用方分布与模块对 view/player 协议的覆盖均未取证
事实：pgc_legacy（215 类/0 Compose/251 边）与 pgc_theseus（1579 类/70 Compose/732 边）两侧计数一致，仅指纹 edd97808…→90b9274f…、79031b63…→1971813d… 变化（E006）。协议侧 pgc_player_moss 12 定义/3 实际调用边、pgc_view_moss 14 定义/7 实际调用边，runtime_enabled 均 unknown；预取每协议最多四个调用方样本，未列出调用方归属，因此既不能说明调用方集中在 theseus，也不能说明存在未拦截路径；定义数与调用边数不是同一单位，不能相除得覆盖率。种子 unregistered_protocols 列出 ViewMoss/KViewMoss/KLegacyViewMoss 与 PlayerMoss/KPlayerMoss，但该清单来自全包扫描，其是否为 PGC 页面实际流量承载者、是否被模块其它入口消费均未知。模块侧 PgcAutoActivityPopup* 的候选枚举与兜底未读，双栈切换条件（版本、平板/宽屏、服务端开关）静态未读到。
反例与替代解释：若调用方全部落在 legacy 结构，则 theseus 覆盖缺口成立；若定位器使用序列化名等稳定锚点且真机命中，则“定位失效”被推翻；若真机只启用一条栈，双栈并存假设可否定；若 PGC 流量经未登记协议且模块无消费者，则为真实缺口而非静态抽样偏差。
建议：用 protocol_evidence 拉全 pgc_view_moss、pgc_player_moss 的调用方类/方法列表并按包聚类，判断调用方落在 legacy 还是 theseus 结构，以及是否存在未归类调用者；用 module_source 读 PgcAutoActivityPopupLocator 与 PgcAutoActivityPopupPolicy，记录候选类枚举、版本窗口与失败兜底；真机在 legacy PGC 与 theseus PGC 两种入口分别抓模块日志与协议调用，确认实际启用栈与拦截结果。
证据：E006, E000

### F009：player_java 计数不变而结构指纹变化，需先排除混淆/DEX 重排，再确认是否触及播放器定位锚点
事实（E007）：player_java 在 9.23.0 与 9.22.0 的 classes（853）、external_invoke_edges（3091）、compose_methods（0）完全相同，仅结构指纹由 6cc542acccd2… 变为 87598f9e83…；player_kotlin 为 351→354 类、474→477 边、指纹 7739ae27…→78304c71…；player_java_moss（18 definitions/2 实际调用边）与 player_kotlin_moss（34/3）两侧一致，且实际调用边远少于定义数，多数定义无静态调用者证据。两侧 runtime_enabled 均 unknown，module_coverage 均 requires_installer_review。
推断：计数零变化而指纹变化说明差异在内容层（类名、方法体、签名或顺序），混淆改名、DEX 重排、常量/内联均可产生同一现象，因此不能据此判定出现新播放器样式；player_kotlin 的 +3 类更可能是 lambda/匿名类或既有类拆分。
证据缺口：预取证据未包含任何播放器定位器/安装器源码内容（仅有路径清单），模块侧是否依赖易混淆短名、是否有候选枚举与失败兜底、是否覆盖 9230100 版本门控，全部为未知；不得据此断定钩点已失效或仍有效。
反例与替代解释：若差分显示类名与签名集合完全一致、差异仅在方法体或顺序，则更可能是编译产物变化，对依赖锚点的 Hook 影响较小；若差异集中在播放器定位器候选的锚点类/方法，风险上升。反向解释亦需保留：定位器可能本就基于未混淆稳定锚点而不受此类变化影响，或宿主存在多套播放器栈而模块只覆盖其一。以上只能由差分结果与真机日志区分，当前均未取证。
建议：1) 对 9.22.0 与 9.23.0 做「类名+方法签名」集合差分而非仅计数，明确差异是改名、重排还是签名调整；2) 用 module_source 读取播放器侧定位器/安装器实际锚点条件，核对是否落在差分清单上，并确认其版本门控是否包含 9230100；3) 真机安装后抓安装期定位日志，区分真正命中与兜底分支结果——命中与否都只作静态+运行时观测记录，不构成适配验收。
证据：E007

### F010：danmaku_legacy 两版均 absent，danmaku_kotlin 小幅增长：弹幕承载家族与净化挂载点均待验证
事实（E008）：danmaku_legacy 在 9.23.0 与 9.22.0 两侧均为 0 类、0 外部调用边、0 Compose 方法，指纹同为空集哈希 4f53cda1…b945，窗口内无变化，evidence=absent；danmaku_kotlin 116→118 类、107→111 外部调用边，Compose 方法数 2 不变，指纹 aede60d2…→29343ccb…。协议侧 danmaku_java_moss（22/20）与 danmaku_kotlin_moss（46/14）两版完全一致。
推断与边界：legacy 在对比窗口两侧都未被观测到，因此既可能是该实现已不在选类范围、也可能是迁入未归类类族，甚至该家族规则从未在本包命中——仅凭两版 absent 无法判断是否发生“迁移”。kotlin 家族的小幅增量（+2 类/+4 边）语义未知。协议计数不变只说明定义与部分静态调用边一致，实际调用边显著少于定义数，且调用方类名是否同名未取证，不能推出净化挂载点有效。
未知项：DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 源码本单元未读取，候选枚举、版本门控与失败兜底均未知；APK 的 unregistered_protocols 含 DanmuMoss/KDanmuMoss/PlayerMoss 等与弹幕/直播相关协议，其消费者未分析，弹幕样式集合不可宣称穷尽；两侧 runtime_enabled 均 unknown。
反例与替代解释：若在 9.23.0 找到 legacy 同构迁移实现，则 absent 反映选类规则覆盖不足而非功能移除；若在更早基线中该家族同样为空，则本项应转为规则未覆盖问题而非版本迁移问题。若真机净化在 kotlin 家族路径正常触发，legacy absent 对用户可无影响；反之若净化静默不生效，则需进一步区分是定位失败还是服务端开关未开。以上均未取证。
建议：1) 在更早含 legacy 类的基线上取该家族命中类清单，再在 9.23.0 按同名/同泛型特征搜索改名或迁移去向，先分清“从未命中”与“失效迁移”；2) 用 module_source 读取 DanmakuPurifyFeatureInstaller/Policy，确认候选枚举、失败分支是否留日志、是否有兜底，以及版本门控是否覆盖 9230100；3) 核对 danmaku_kotlin_moss 14 条实际调用边的调用者类在两版是否同名；4) 真机开启净化，抓过滤点实际触发日志，并记录命中的是哪条家族与哪条协议消费者。
证据：E008

### F011：story_native 单边差异与指纹变化不足以判定新原生样式，模块 Story 安装器命中状态未知
事实：story_native 在 9.23.0 保持 2064 类与 39 个 Compose 方法，外部调用边由 2190 降为 2189，指纹 5c988a71… → 5e093f61…（E009）；story_kotlin 两侧为空集指纹 4f53cda1…（E009）。推断：单边减少可由内联、调用点合并、编译器或 DEX 重排造成，与 R8 改名同等可以解释指纹变化；本页 protocols 为空，无协议消费者可交叉验证。源码侧存在 StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller/Policy、HomeVerticalDetailFeatureInstaller/Routing 与 PlayerStoryFreeDataPromotionAccess，但快照为 published_unverified_worktree、工作树脏（E000），本轮未读其安装条件、定位锚点与兜底分支，故对 9.23.0 的 Hook 覆盖不可推断；旧/新并存栈、平板宽屏与 Opus/Compose 家族切换条件同样未读到运行开关，均为未知。计数为方法定义/调用边不同单位，不做覆盖率换算。
反例与替代解释：若比对确认缺失边端点与 Story 页面渲染/动作链路无关（如仅日志或埋点调用），则当前“可能影响 Story 功能”的推断被推翻；反之若缺失边正位于 Story 动作图标或纵向详情路由的调用链上，则应升级为 high 关注并优先补齐定位兜底。若两版本类清单逐类一致而仅顺序不同，则支持纯重排解释。
建议：先定位 2190→2189 那条缺失边在 9.23.0 中的调用者与被调用者，判断是逻辑删改还是内联；再按名读取 StoryActionIconsFeatureInstaller 与 HomeVerticalDetailRouting，核对其定位锚点是否仍存在于目标侧类清单，并真机打点记录命中类与失败原因。
证据：E009, E000

### F012：我的页两路径结构计数零差异，但指纹变化下快照与组件过滤的运行时命中未经证实
事实：mine_native 两版本均为 205 类/6 Compose 方法/47 边，mine_account_model 均为 132 类/0/44，差异仅在指纹（8b472d1d…→fb84bc78…、689163bf…→25425a52…）（E010）；seed 中 mine 的 protocols 为空，无跨家族协议消费者证据。推断：计数不变而指纹变动，最可能来自混淆改名、方法体微调或 DEX 重排，尚无证据表明新增我的页家族；但同一计数下方法体与调用边端点仍可能改变，会影响 MineComponentFilterFeatureInstaller 的组件识别、MineComponentSnapshotStore/QueryContract 的契约解析与 MineVipFeatureInstaller 的字段判定。模块源码为脏工作树快照（E000），未读快照版本协商与服务端开关下组件缺失的兜底，故覆盖状态未知；宽屏/平板分支与服务端 A/B 无结构变化时静态不可见。
反例与替代解释：若逐类比对显示变化全部落在枚举、Companion 与 SuspendLambda 等样板类，则“结构变化需新样式关注”的推断不成立，可降级为纯重排；若发现 mine_account_model 字段或 serialName 被改名，则应重估快照查询契约兼容性。若真机未触发组件过滤路径（例如服务端开关关闭未下发组件），本次未知仍不可消除，需补开关打开场景。
建议：对 mine_native 与 mine_account_model 做逐类 method_bodies_sha256 与字段/serialName 差异比对，区分“仅重命名类”和“逻辑类变更”；真机在我的页验证组件过滤结果、VIP 字段识别与快照读写是否成功，并记录快照协议版本不匹配时的回退行为。
证据：E010, E000

## 重点项独立复核

同一模型以独立上下文复核；不代表人工审查或真机验收。

### 复核页面：comment
复核结论：评论区五条登记路径（comment_legacy_v2 495 类/0 Compose/730 边、comment_native_legacy 46/0/128、comment_native_next 4/0/13、comment_native_exp3 11/0/18、comment_compose 2135 类/178 Compose 方法/1138 边）在 E001/E019 两侧数据中逐项可核；四条原生路径三项计数与基线完全一致而仅指纹变化，comment_compose 为唯一计数增量路径（类 +47、Compose +8、边 +39）。所有路径 evidence=static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review，complete_coverage=false，因此本页只能表述“静态调用存在”，不存在任何适配通过结论。复核确认草稿对 E011 的引用未被过度外推：本轮独立重读 E021 得同样 5 个样本（CardReportAction 枚举、PageReportAction 枚举、QuizH5Type、CommentOverlayShowResult、DefaultPublisherImageUploader lambda），全部 compose_signatures 为空，样本确不覆盖 178 个 Compose 方法，草稿已明确声明“样本不能代表 2135 类”，与证据一致。协议侧 comment_java_moss 50/50、comment_kotlin_moss 130 定义/25 边，两侧一致；定义数与调用边数单位不同，草稿未据此推导覆盖率，仅指出大量 Kotlin MOSS 定义缺跨家族消费者证据，表述合规。遗漏点：草稿未读取 CommentNativeBindingCatalog、CommentClassicStyleLocator、CommentComposeViewAccess、CommentPurifyFeatureInstaller 等安装器源码，因此 installer 覆盖结论只能是未知，草稿已如实登记但未给出 source_snapshot 哈希追溯（worktree dirty，source_tree_sha256 37745f8f…）。服务端 A/B 与平板/宽屏对评论样式的影响静态不可见，未读运行条件，保持未知。
证据：E000, E001, E019, E011, E021

### 复核页面：dynamic
复核结论：动态页三条路径（dynamic_legacy 2020/53/1444、dynamic_compose 905/133/449、dynamic_opus 889/41/267）在 E002/E020 两侧数据中可逐项核对；dynamic_legacy 与 dynamic_opus 三项计数与基线完全相同、仅指纹变，dynamic_compose 类 902→905、Compose 方法 131→133 而外部调用边 449 未变。全部路径 evidence=static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review，complete_coverage=false。复核确认草稿未把指纹变化判为新样式，也明确记录了“结构计数不变≠功能无影响，可能为混淆改名/DEX 重排”的替代解释。本轮独立重读 E022 得与 E012 相同的 5 个样本，全部位于 kntr/app/following/followinglist/ 下，为枚举 FollowingListArchiveUploadStatus、空方法体 __hashKt 合成类与 Composable 注解实现桩（compose_signatures 均为空），确认样本未触及 Opus 卡片或动态主容器入口，草稿“不能代表 905 类整体”的判断成立。协议侧 dynamic_java_moss 134/134、dynamic_kotlin_moss 382 定义/27 边，两侧一致；草稿仅陈述“27 条调用边不足以覆盖 382 定义”，未做定义除边数的覆盖率推导，表述合规。缺口：DynamicPurifyFeatureInstaller/DynamicPurifyPolicy/DynamicTabsFeatureInstaller/KotlinDynamicMossWatch 的匹配与兜底条件本轮未读源码；dynamic_kotlin_moss 27 条调用边是否跨 legacy/compose/opus 三族、Opus 是否独立消费 KOpusMoss/OpusMoss 均无调用边证据；平板/宽屏分栏与服务端开关静态不可见。
证据：E000, E002, E020, E012, E022

### 复核页面：home
首页登记两条路径 home_legacy 与 home_new_frame，目标 9.23.0（440c0481…）对基线 9.22.0（d3809542…）。两条路径 evidence 均为 static_invoke_observed，runtime_enabled 均 unknown，module_coverage 均 requires_installer_review，页面 complete_coverage=false。已知状态：home_legacy 目标侧 417 类、65 个 Compose 方法、293 条外部调用边（E003、E013），基线为 417/65/292，仅多 1 条外部调用边，指纹 e3c47c32…→2e93ed14…；样本类为 tv.danmaku.bili.ui.main2.mineV2… 序列化类，属抽样，不能代表整套实现。home_new_frame 目标 66 类/11 Compose 方法/60 边（E003、E017），与基线计数完全一致，仅指纹 5b53c557…→8ebdb981…，样本为 tv.danmaku.bili.khome.vm.HomeFrameViewModel 及其 map/inlined 续体，字段类型为 Lrje; 等混淆引用。与基线的变化：两条路径都被标记 structure_or_call_path_changed 且 requires_review，但计数层面只有 home_legacy 多 1 条边，其余为指纹变动，混淆改名、DEX 重排、编译器变化均可解释，不能判定新样式。对模块的可能影响：模块 HomeFrameTabLocator（E016）以未混淆锚点 HomeFrameViewModel 出发、按 ViewModel 字段泛型两跳收集候选，并以 SerialDescriptor.serialName 精确比对 tv.danmaku.bili.khomeapi.frame.HomeTabData / HomeTabItemData，再按 dex field_ids 排序对齐反序列化构造器窗口；不等即 Failed 整层不装，default_selected 不可读也失败。该策略对改名/重排免疫，但 9.23.0 上实际是否 Found 未有静态证据。home_legacy 那 1 条差异边是否落在模块 Hook 入口未定位。另注意 E016 注释称宿主 8.92.1 起并存两套框架、MainActivityV2 按 frameSwitch（large/medium 屏档、dd.use_new_home_frame、sp_key_new_home_frame_test）二选一，切换条件仅在源码注释中，运行条件未实测，记为未知。具体验证：两侧逐类方法体哈希对齐定位差异边；真机按屏档与服务端开关组合抓 resolve 结果与 reason。
证据：E003, E013, E016, E017

### 复核页面：search
搜索页登记两条路径 search_native、search_compose 与两个已登记协议 search_java_moss、search_kotlin_moss。路径 evidence 均为 static_invoke_observed，runtime_enabled 与协议 runtime_enabled 均 unknown，module_coverage 均 requires_installer_review，页面 complete_coverage=false。已知状态：search_native 目标侧 1149 类、1 个 Compose 方法、4085 条外部调用边（E004），基线 1149/1/4083，指纹 a37fd3be…→3c742345…；search_compose 目标 1538 类、354 Compose 方法、1107 边（E004、E014），基线 1508/346/1069，指纹 d5f86748…→01be93a2…，是四条路径中唯一类/方法/边同时增长的路径，样本仍以 kntr/app/search 及 aggregate/page 下的 __hashKt 与 annotationImpl 合成类为主，属抽样，不能外推为整套实现。协议侧 search_java_moss 24 定义/23 边、search_kotlin_moss 52 定义/18 边两侧一致（E004），说明协议面结构未变；定义数与调用边数不是同一单位，不得据此推算覆盖率。与基线的变化：search_native 多 2 条边，search_compose 多 30 类、8 个 Compose 方法、38 条边，两者都被标记 structure_or_call_path_changed。对模块的可能影响：SearchHomeRecommendLocator（E015）以 com.bilibili.search2.api.SearchSquareType、SearchReferral$Guess 为锚，枚举 discover.a–z 与 SearchDiscoverViewModel 及 $a–$z/$0–$9 后缀，并要求投递方法、refresh、载体字段、缓存字段与 main.data.a–z 状态点均 singleOrNull，歧义即整体返回 null（失败关闭）。若新增类落入 discover/main.data 命名空间可能致特性不装；但也可能增长全部位于无关子包。协议消费者样本（E018）显示 SearchMossKtxKt 为外部/未知调用者，草稿所述 com.bilibili.search2.result.a 直接构造 SearchMoss 的表述在 E018 摘录中未出现，需谨慎。具体验证：新增类包名聚类、真机抓 deliveryCandidateCount 与 locate 返回值、核对切换条件（服务端开关）是否可见。
证据：E004, E014, E015, E018

### 复核页面：detail
复核确认：detail 三条登记路径状态与服务端重新取证一致（E005）。detail_legacy 目标与基线两侧均为 0 类/0 Compose/0 边、指纹同为 4f53cda1…，evidence=absent，只能说明静态探测未命中，不能等同页面或功能消失，也不能推断其被迁移至 theseus 族或服务端下发渲染（均为未验证推断）。detail_theseus_ugc（1590 类/22 Compose/494 边）与 detail_theseus_united（3776 类/61 Compose/3617 边）在 9.22.0→9.23.0 计数完全一致，仅 fingerprint 变化（46eb73fe…→24380c8b…；84fc7294…→3c6a9dce…），符合 DEX 重排/混淆改名/编译器差异的候选解释，但预取视图只有两侧各两个类样本，未做类级方法体哈希差集，不能据此排定“无功能变化”。协议侧 detail_java_moss 32 定义/30 边、detail_kotlin_moss 76 定义/34 边，运行启用均 unknown，调用方样本未在预取中列出，跨家族消费者与未登记协议（如 ViewMoss/KViewMoss 系列）无法判定。模块侧 source_files 仅表明存在 DetailModulePurify/DetailUnited*Purify/DetailViewPurify/DetailAppPromotion/HomeVerticalDetail 等安装器文件，本单元未读到其定位锚点、版本门控与兜底，故 module_coverage 维持 requires_installer_review，各路径 status 保持静态矩阵原值，不作通过判定。
证据：E000, E005

### 复核页面：pgc
复核确认：pgc_legacy（215 类/0 Compose/251 边；指纹 edd97808…→90b9274f…）与 pgc_theseus（1579 类/70 Compose/732 边；指纹 79031b63…→1971813d…）在 9.22.0→9.23.0 计数完全一致，仅哈希变化（E006），只能支持“结构哈希变化”，不能据此认定新旧栈切换条件改变，也不能排除类数不变下方法体替换。协议侧 pgc_player_moss 12 定义/3 实际调用边、pgc_view_moss 14 定义/7 实际调用边，运行启用 unknown；低调用边数不能直接推出“未覆盖/拦截不完整”，因为预取只给每协议最多四个调用方样本、且定义数与调用边数不是同一单位，不可相除推覆盖率。种子 unregistered_protocols 中确实列有 ViewMoss/KViewMoss/KLegacyViewMoss 与 PlayerMoss/KPlayerMoss，说明 PGC 视图与播放协议存在未登记条目，但是否承载 PGC 页面实际流量、是否被模块其它入口消费完全未知；需注意这些条目属全包扫描的全局清单。模块侧 PgcAutoActivityPopupFeatureInstaller/Policy/Locator 存在文件，但本单元未读到其候选枚举、版本窗口与兜底，module_coverage 维持 requires_installer_review，两路径 status 保持静态矩阵原值。
证据：E000, E006

### 复核页面：player
player 页两条登记路径在 9.23.0 与 9.22.0 两侧均有静态调用边观测（E007），因此都不属 absent，但 runtime_enabled 全为 unknown、module_coverage 全为 requires_installer_review，页面 complete_coverage=false，只能确认静态调用存在。player_java：类数 853、外部调用边 3091、Compose 方法数 0 两侧完全一致，仅结构指纹由 6cc542ac… 变为 87598f9e…；按规则计数不变而哈希变不足以判定新样式，需先排除混淆改名、DEX 重排、常量/内联等编译产物变化，静态无法定位差异落点。player_kotlin：351→354 类、474→477 边，指纹 7739ae27…→78304c71…，属小幅增量，可能是新增 lambda/匿名类或既有类被拆分，需对拍类成员确认。协议层 player_java_moss（18 definitions / 2 实际调用边）与 player_kotlin_moss（34/3）两侧完全相同，但“定义数与边数不变”不等于模块挂载点有效：Moss 方法签名不变而调用方类名变更同样可使定位器落空，且实际调用边远少于定义数，说明多数定义无静态调用者证据。预取证据未包含任何播放器定位器/安装器源码内容（source_files 仅列路径），因此 PlayerBufferLocator、PlayerSpeedLocator、PlayerCapabilityAccess、SponsorPlayerLocator 等是否仍命中 9.23.0 宿主锚点为未知，需真机安装日志与锚点存在性核验。
证据：E000, E007

### 复核页面：danmaku
danmaku 页两条路径状态分化（E008）。danmaku_legacy 在目标与基线两侧均为 0 类、0 外部调用边、0 Compose 方法，指纹同为 4f53cda1…b945（空集哈希），evidence 记为 absent 且窗口中无任何变化；按规则 absent 不等于弹幕功能消失，可能是旧实现已移除、被迁入未归类类族，或该家族选类规则本身不再命中，三者静态不可区分。danmaku_kotlin 是唯一可观测的弹幕承载家族：类数 116→118、外部调用边 107→111，Compose 方法数保持 2，指纹 aede60d2…8141→29343ccb…ff68，属小幅增量，新增 2 类与 4 条边语义未取证。协议层 danmaku_java_moss（22 definitions / 20 实际调用边）与 danmaku_kotlin_moss（46/14）两侧完全一致，说明协议定义稳定，但实际调用边少于定义数，且调用方类名是否同名未取证，协议不变不代表净化挂载点有效。整个 APK 的 unregistered_protocols 含 DanmuMoss/KDanmuMoss/PlayerMoss 等未登记协议（E000），本单元未分析其消费者，不能宣称弹幕样式已穷尽。预取证据未含 DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 源码内容，净化策略的候选枚举与失败兜底为未知。runtime_enabled 全部 unknown、module_coverage 全为 requires_installer_review。
证据：E000, E008

### 复核页面：story
复核 story 页：E009 重读一致——story_native 目标 2064 类/39 Compose 方法/2189 边，基线 2064/39/2190，仅外部调用边 -1 且指纹 5c988a71…→5e093f61…；story_kotlin 两侧 0 类/0 方法/0 边、指纹同为空集值 4f53cda1…。两侧 evidence 均为 static_invoke_observed、runtime_enabled unknown、module_coverage requires_installer_review，complete_coverage=false。事实层面可确认的只有“静态存在调用边且结构计数近乎持平”；单边差异可由内联、调用点合并、编译器版本或 DEX 重排解释，不能判定出现新原生样式，也不能据此判断失效。story_kotlin 为 absent 仅表示该家族在此样本静态不可见，不等于故事页 Compose 实现消失。protocols 为空，无跨家族协议消费者可交叉验证。模块侧（StoryPurifyFeatureInstaller、StoryActionIconsFeatureInstaller/Policy、HomeVerticalDetailFeatureInstaller/Routing、PlayerStoryFreeDataPromotionAccess）本轮未按名读取，源码快照为 published_unverified_worktree 且工作树脏，安装条件、定位锚点、旧/新并存栈与平板/宽屏分支均未知。页级结论：需安装器与真机验证，不得视为适配通过。
证据：E000, E009

### 复核页面：mine
复核 mine 页：E010 重读一致——mine_native 192 目标/基线均为 205 类、6 Compose 方法、47 边，仅指纹 8b472d1d…→fb84bc78…；mine_account_model 两侧均为 132 类/0 Compose/44 边，指纹 689163bf…→25425a52…。两路径 evidence 均 static_invoke_observed、runtime_enabled unknown、module_coverage requires_installer_review。计数零差异而指纹变化，最符合混淆改名、方法体微调或 DEX 重排，尚无据判定新增我的页样式家族；但同一计数下不能排除调用边端点与字段/serialName 语义变化，这会影响 MineComponentFilterFeatureInstaller 的组件识别、MineComponentSnapshotStore/QueryContract/HostBridge 的契约解析与 MineVipFeatureInstaller 的字段判定。protocols 为空，无协议消费者证据。模块源码为脏工作树冻结快照，本轮未读快照版本协商、服务端开关关闭下组件缺失兜底与宽屏分支，统一记未知；服务端 A/B 无结构变化时静态不可见。页级结论：需安装器与真机验证，不得视为适配通过。
证据：E000, E010

- F001 / retained：逐项核对 E001/E019：四条原生路径 9.22.0→9.23.0 的类数(495/46/4/11)、Compose 方法数(0/0/0/0)、外部调用边(730/128/13/18) 两侧逐项相同，仅 fingerprint 变化，事实成立；草稿把重排/混淆改名/编译器变化列为更可能解释，同时保留“同名类方法体替换但计数不变”与“成员重排破坏序位绑定”两种反例，未将指纹变化判为新样式，也未声称无影响。level=candidate 与证据强度相符；recommendation 要求做签名集合差分与定位器锚点 grep，可操作且未越界宣称结论。补证要求（Locator/Catalog 源码未读、真机安装日志）在报告中已如实记为未知。（E001, E019, E000）
- F002 / revised：核心事实核对通过：E001/E019 显示 comment_compose 2088→2135 类、170→178 Compose 方法、1099→1138 边，是评论区唯一计数增量路径。E011 与本轮独立重读 E021 的 5 个样本全部 compose_signatures 为空（枚举、注解桩、上传器 lambda），草稿关于“样本未命中 @Composable 入口、不能代表 2135 类”的限定成立，未过度外推。需修订两点：一是原文引用“E011 只返回 5 个样本类（含协程 lambda）”时把样本具体内容当作结构发现，容易让读者把枚举/注解桩误读为增量来源，应显式说明这些样本均非 +47 类差集成员、与增量无对应关系；二是原文未强调 8 个新增 Compose 方法可能是 Compose 编译器插件生成的默认参数重载或 $default 变体（而非新 UI 入口），这一常见反例应补入，避免把方法数增长直接读成新入口。证据编号保持不变。（E001, E019, E011, E021）
- F003 / revised：事实层面核对通过：E002/E020 显示 dynamic_legacy(2020/53/1444) 与 dynamic_opus(889/41/267) 计数与基线逐项相同仅指纹变，dynamic_compose 902/131/449→905/133/449，且 E012 与本轮重读 E022 样本均落在 kntr/app/following/followinglist/（枚举、空方法体 __hashKt 合成类、Composable 注解桩），确认未触及 Opus 卡片或动态主容器，草稿“不能代表 905 类整体”成立。原 finding 混装了三个子问题（两族疑似重排、compose 增量性质、Opus 协议跨家族消费者），且把协议缺口写成推断的一部分，容易在与 F001/F002 并列时被误读为同一事实层级的结论；另原文“边数不变而实体增加，较可能是新增内部类、枚举或包装层”缺少一个关键反例：Compose 编译器生成的重组 lambda 与 $default 参数类本身就常表现为“类增而调用边不变”。需修订以分离事实与推断层级、补充该反例并明确协议侧仅有定义/边计数、尚无消费者归属证据。（E002, E020, E012, E022）
- F004 / revised：计数事实成立（search_compose 1538 类/354 Compose 方法/1107 边，E004、E014），定位器 singleOrNull 语义也确在 E015 源码中读得；但草稿把 E014 的类样本当作可判定 discover/main.data 归属的依据，实际样本只有 kntr/app/search 与 aggregate/page 下的 __hashKt、annotationImpl 合成类，并无任何新增类落在 discover 或 main.data 的直接证据，增长来源（新页面、方法拆分或合成类）未被确认。同时草稿未说明新增类也可能不落入枚举空间这一最可能反例的判定口径。故降级为 needs_runtime，收紧表述并明确最小补证任务。（E004, E014, E015）
- F005 / revised：F005 的三项计数事实与指纹变化均与 E003/E017 一致，HomeFrameTabLocator 的锚点策略也确在 E016 源码中读得，可保留为静态证据项；但草稿把“理论上对改名免疫”写成近乎结论，未点明 E016 中的锚点（HomeFrameViewModel、HomeTabData/HomeTabItemData 序列化名）在 9.23.0 是否仍存在并未取证，且把 E016 注释里的框架切换条件叙述得过于确定。修订后明确该前提为未知并给出最小补证步骤。（E003, E016, E017）
- F006 / revised：两条路径的少量新增边（home_legacy 292→293、search_native 4083→4085）确为 E003/E004 事实，但草稿将两条不同页面路径合并为一条发现，与本轮“按归属页”复核口径不符，且其论证过度依赖 E018——E018 摘录中可见的调用者为 SearchMossKtxKt（external_or_unknown）及 SearchMoss CAllOptions 重载签名，并未出现草稿所述 com.bilibili.search2.result.a 直接构造 SearchMoss 的调用点，该断言须从分析中撤下。修订后仅保留可复核的计数事实与未知点，并明确按归属页检索锚点的做法。（E003, E004, E018）
- F007 / revised：计数一致仅指纹变化的事实由 E005 复核成立（两侧各两个类样本，未做差集），但草稿把“R8 改名/DEX 重排”写得偏确定，且把 source_files 中仅出现的文件名当作安装器行为证据；同时未说明预取视图的抽样限制。改为候选级并明确不可区分的替代解释，删除对未读源码的定位条件断言。（E005, E000）
- F008 / revised：E006 支持双栈计数一致仅指纹变化与 PGC MOSS 实际调用边少（3/7），但草稿把少数调用边写成“消费面窄→可能存在未拦截路径”，并混用定义数与调用边数暗示覆盖不足；unregistered_protocols 是全包清单，不能直接归因为 PGC 视图流量。修订为需运行时/深挖证据，并删除覆盖率式推断。（E006, E000）
- F009 / revised：核心事实成立：E007 显示 player_java 类数 853 与外部调用边 3091 两侧相同、仅指纹变化，player_kotlin 为 +3 类/+3 边，两侧协议计数一致，runtime/module 状态均为 unknown/requires_installer_review。但草稿有两处超出证据：(1) analysis 直接列举 PlayerBufferLocator/PlayerSpeedLocator/SponsorPlayerLocator 等并暗示其依赖固定混淆名，预取证据中并无这些文件的源码内容，属推断；(2) alternatives 写“若真机安装日志显示所有定位器均命中则该发现可降级为无需处理”，在未取证前给出降级路径过于确定，且与“不得宣称适配通过”的规则冲突。已修订为限定在已读证据范围内、并明确源码未取证。（E007）
- F010 / revised：基本事实成立（danmaku_legacy 两侧 0 类/0 边、空集指纹；danmaku_kotlin 116→118 类、107→111 边、Compose 方法 2 不变；两侧 moss 计数一致，E008），且草稿已正确注明 absent 不等于功能消失与未登记协议未分析。需要修订的是：(1) analysis 称“弹幕功能很可能已集中在 kotlin 家族”，在仅有两个对比版本、legacy 从未出现的窗口下属于过度外推（legacy 可能是从未被该选类规则覆盖，而非发生迁移）；(2) “预取的 module_source 未包含 DanmakuPurify 内容”需明确为源码未读取，不能暗示已查看。(3) level needs_runtime 合理，保留。（E008）
- F011 / retained：E009 重读支持草稿全部事实：story_native 两侧 2064 类/39 Compose 方法不变、边 2190→2189、指纹 5c988a71…→5e093f61…；story_kotlin 两侧空集指纹 4f53cda1…；两路径 runtime_enabled unknown、module_coverage requires_installer_review；protocols 为空。草稿将该变化限定为“不足以判定新原生样式”并列出内联/合并/重排等替代解释，符合“结构哈希变化不等于新样式”的约束；对模块覆盖与并存栈/宽屏条件保持未知、要求按名读取安装器并真机打点，未做超出证据的断言。level=candidate 与证据强度相称。（E009, E000）
- F012 / retained：E010 重读支持草稿事实：mine_native 205 类/6/47 与 mine_account_model 132/0/44 两侧计数一致，仅指纹变化；两路径 static_invoke_observed 且 runtime unknown、requires_installer_review；protocols 为空。草稿明确区分“计数不变倾向重排”与“无法排除边端点与字段/serialName 语义变更”，并给出逐类 method_bodies_sha256、字段/serialName 比对与真机快照读写验证的复核路径，同时保留服务端开关与宽屏静态不可见缺口。level=needs_runtime 与仅静态计数证据相匹配，未宣称适配通过，可保留。（E010, E000）

### 尚未解决的证据缺口

- [1] 未读取 CommentNativeBindingCatalog、CommentClassicStyleLocator、CommentComposeViewAccess、CommentClassicStyleFeatureInstaller 源码，无法判定其在 9.23.0 上的锚点匹配条件与兜底分支，comment 全部路径的 module_coverage 仍为 requires_installer_review。
[2] 未读取 CommentReplyButtonCompose、CommentComposePurifyBridge、CommentComposeCopyBridge、CommentPurifyFeatureInstaller 源码，无法判断 +8 Compose 方法是否命中或漏挂模块锚点。
[3] 未读取 DynamicPurifyFeatureInstaller、DynamicPurifyPolicy、DynamicTabsFeatureInstaller、KotlinDynamicMossWatch 源码，dynamic 三条路径的安装前置条件与失败兜底仍未知。
- [4] E011/E021、E012/E022 各有 5 个样本且全部 compose_signatures 为空，均不在新版本差集内；comment_compose 178 个与 dynamic_compose 133 个 Compose 方法的真实入口集合未被抽样覆盖，需按差集类重读完整结构。
[5] comment_java_moss(50/50)、comment_kotlin_moss(130/25)、dynamic_java_moss(134/134)、dynamic_kotlin_moss(382/27) 仅有定义与边计数，未取得调用者归属；跨家族消费者（如 Compose 是否消费 comment_java_moss、Opus 是否消费 KOpusMoss/OpusMoss）未取证，且定义数与调用边数单位不同不得相除推导覆盖率。
[6] 未归类协议清单中的 KReplyMoss、ReplyMoss、KOpusMoss、OpusMoss、DynamicMoss 是否被模块其它入口消费未核对；absent/未归类不等于未被使用。
- [7] 四条原生评论路径与两条动态路径的“指纹变、计数不变”尚未做类名+方法签名集合差分，重排与真实结构变更仍不可区分。
[8] 源码快照为 worktree dirty（source_tree_sha256 37745f8f…，repository_head 5422fad1…），未按文件哈希逐项追溯 module 侧结论；不得为此清理工作树。
[9] 平板/宽屏（large/medium 屏档）与服务端开关（dd.* 实验位、sp_key_*）对评论与动态样式的影响静态不可见，无运行条件证据。
- [10] 所有路径 runtime_enabled 均为 unknown，尚无真机模块安装/命中日志，不得宣称任何 Hook 生效或适配通过。
[11] home_legacy 的 1 条新增外部调用边与 search_native 的 2 条新增边的调用者/目标方法未定位，无法判断是否落在模块 Hook 入口附近
[12] home_new_frame 在 9.23.0 是否仍包含未混淆锚点 tv.danmaku.bili.khome.vm.HomeFrameViewModel 及 serialName tv.danmaku.bili.khomeapi.frame.HomeTabData/HomeTabItemData 未静态确认，HomeFrameTabLocator 的 Found/Failed 结果未知
- [13] 首页双框架（home_legacy / home_new_frame）的实际切换条件——large/medium 屏档、dd.use_new_home_frame、sp_key_new_home_frame_test——仅来自 E016 源码注释，未在真机验证
[14] search_compose 新增的 30 个类未按完整二进制名聚类，是否命中 com.bilibili.search2.discover.* 或 com.bilibili.search2.main.data.* 仍未知，候选歧义假设未证实也未推翻
[15] SearchHomeRecommendLocator.locate 的 deliveryCandidateCount 与 delivery/state 解析结果无运行时证据
- [16] search_native 与 search_compose 两条搜索栈的实际并存/切换条件（服务端开关、版本门控）未取证，静态不可见的 A/B 变体可能被遗漏
[17] search_java_moss / search_kotlin_moss 的跨家族消费者与未归类调用者（如 search2.result.*）未取全，E018 仅给出 SearchMossKtxKt 等有界样本
[18] 四条路径的 module_coverage 均为 requires_installer_review，安装器注册与版本门控（HookEntry/VersionAdapter）对 9230100 的覆盖未复核
- [19] 四条路径 runtime_enabled 均为 unknown，真机安装后各 Hook 是否实际生效未验证
[20] 源码快照为 dirty 工作树（source_tree_sha256 37745f8f…），相关文件需按文件哈希追溯，本轮未逐文件核对是否影响定位逻辑
[21] E013/E014/E017/E018 均为有界摘录（每族两类、每协议四调用者），不能代表整套实现，新增/缺失结构可能在摘录外
- [22] detail_theseus_ugc / detail_theseus_united 未做类级 method_bodies_sha256 差集，指纹变化是改名、重排还是方法体替换仍未区分；预取每族仅两个类样本，需要按名重读完整类清单。
[23] detail_legacy 的 absent 探测口径（选类规则与范围）未复核，无法判断是否漏掉迁移类；也未核实是否存在服务端下发渲染的旧详情形态。
[24] DetailModulePurifyPolicy / DetailUnitedModulePurifyPolicy / DetailUnitedPresentationPurifyPolicy / DetailViewPurifyPolicy / PgcAutoActivityPopupPolicy 与相应 Locator 的源码在本单元未读取，其对 9.23.0 的定位锚点、版本门控与失败兜底全部未知。
- [25] detail_java_moss / detail_kotlin_moss / pgc_view_moss / pgc_player_moss 的调用方完整列表未取得，跨家族消费者与未归类调用者未判定。
[26] unregistered_protocols 中的 ViewMoss/KViewMoss/KLegacyViewMoss、PlayerMoss/KPlayerMoss、OpusMoss/KOpusMoss 等是否为 detail 或 pgc 页面实际流量承载者、是否被模块其它入口消费，均未取证。
[27] detail 与 pgc 各路径的 runtime_enabled 全部 unknown，平板/宽屏档位与服务端开关下的样式分叉静态不可见，需真机分档复测。
- [28] HookEntry/VersionAdapter 中 detail 与 pgc 各安装器在 9230100 的注册与启用区间未读，module_coverage=requires_installer_review 未收敛。
[29] source_snapshot 为 worktree dirty（source_tree_sha256 37745f8f…），相关文件哈希未逐一记录，模块侧结论溯源受限。
[30] player 与 danmaku 两侧 runtime_enabled 全为 unknown，module_coverage 全为 requires_installer_review，本单元未取得任何真机安装或 Hook 生效证据，状态不得收敛为通过。
- [31] player_java 指纹变化来源未定位：缺 9.22.0↔9.23.0 类名+方法签名集合差分，无法区分混淆改名、DEX 重排与真实签名/方法体变化。
[32] player_kotlin 新增 3 类与 3 条外部调用边的语义未取证（lambda/匿名类、拆分类或新增功能类），静态不可判定。
[33] 播放器侧定位器/安装器（PlayerBufferLocator、PlayerSpeedLocator、PlayerCapabilityAccess、SponsorPlayerLocator 等）源码本单元未读取，其锚点是否仍存在于 9.23.0、是否有候选枚举与失败兜底、版本门控是否覆盖 9230100 均未知。
- [34] player_java_moss 仅 2 条、player_kotlin_moss 仅 3 条实际调用边，远少于定义数；调用者类两版是否同名未做 protocol_evidence 对拍，不能推断挂载点有效。
[35] danmaku_legacy 在目标与基线两侧均为空集，无法判断是旧实现移除、迁入未归类族，还是家族选类规则从未在本包命中；需更早含 legacy 类基线作参照。
[36] danmaku_kotlin 新增 2 类与 4 条外部调用边的语义未取证；Compose 方法数 2 两侧不变，但这两处 Compose 入口是否被模块覆盖未核对。
- [37] DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 源码未读，净化定位失败分支是静默跳过还是留日志/兜底未知。
[38] danmaku_java_moss（22/20）与 danmaku_kotlin_moss（46/14）两版一致，但 14 条实际调用边的调用者类是否改名未核对。
[39] unregistered_protocols 中 DanmuMoss/KDanmuMoss/PlayerMoss/PlayerOnlineMoss 等弹幕与播放相关未登记协议的消费者未分析，弹幕与播放器样式集合不可宣称穷尽。
- [40] 服务端 A/B 控制的弹幕/播放器视觉变体可能无结构变化，静态证据不可见，未做任何实验分组验证。
[41] 预取证据为有界摘录（每家族两个类样本、每协议四个调用者样本），观察到的样本不代表整套实现；完整结构需以同名工具重读。
[42] 源码快照为 working_tree_dirty（source_tree_sha256 37745f8f…，repository_head 5422fad1…），相关文件需按文件哈希追溯，本单元未核对脏文件是否影响 Hook 匹配逻辑，不建议清理工作树。
- [43] story_native 2190→2189 缺失那条调用边的调用者类/方法与目标方法未定位，无法区分逻辑删改、内联或埋点调整
[44] StoryActionIconsFeatureInstaller/StoryActionIconsPolicy/HomeVerticalDetailFeatureInstaller/HomeVerticalDetailRouting 未按名读取（源码快照 worktree dirty），9.23.0 定位锚点存在性、兜底分支与版本门控未知
[45] story_kotlin 是否真为空集，还是存在未归类到该家族的 Compose 入口（尤其纵向详情/Opus 相关），需类加载日志或 family_evidence 重跑确认
- [46] mine_native 与 mine_account_model 两版本逐类 method_bodies_sha256 与字段/serialName 差集未做，无法区分“仅重命名类”与逻辑类变更
[47] MineComponentSnapshotQueryContract/Store/HostBridge 与 MineComponentFilterFeatureInstaller 的快照协议版本协商与组件缺失兜底未读取，服务端开关状态下的行为未知
[48] mine 页 protocols 为空，未确认是否存在未归类协议（如 MineMoss/KMineMoss）的实际消费者
- [49] story 与 mine 两页均未做真机打点，runtime_enabled 仍为 unknown，无法判断 Hook 在真机是否生效
[50] 平板/宽屏与首页框架切换（home_legacy 与 home_new_frame 并存）对本单元页面入口的影响未关联分析
[51] 源码快照为 published_unverified_worktree 脏树（source_tree_sha256 37745f8f…），模块侧结论需按文件哈希追溯，未逐文件核对与本页相关的修改

## 下一步

- [1] 对 E001/E002 覆盖的 8 条登记路径分别生成基线→目标的「类名+方法签名」集合差分，区分重排与真实签名变更
[2] 核对 CommentNativeBindingCatalog、CommentClassicStyleLocator、CommentComposeViewAccess、CommentReplyButtonCompose 的锚点字符串是否仍存在于 9.23.0 base.apk
[3] 核对 DynamicPurifyFeatureInstaller、DynamicPurifyPolicy、DynamicTabsFeatureInstaller、KotlinDynamicMossWatch 的安装条件与兜底分支，判定 comment/dynamic 的 module_coverage 是否满足
[4] 对 comment_java_moss / comment_kotlin_moss / dynamic_java_moss / dynamic_kotlin_moss 做 protocol_evidence 取证，确认跨家族消费者与未归类协议（KReplyMoss、KOpusMoss、DynamicMoss）是否被模块覆盖
- [5] 在真机上分别触发 comment_legacy_v2、comment_native_legacy/next/exp3 与 comment_compose 五种评论区样式，抓取模块安装日志确认实际命中的家族
[6] 在真机上分别触发 dynamic_legacy、dynamic_compose、dynamic_opus 三条动态路径，含平板/宽屏分栏场景，记录净化与回复入口表现
[7] 通过服务端实验分组尝试构造 Opus 与 exp3 卡片变体，验证静态不可见的视觉样式与 A/B 开关
[8] 补证源码快照 worktree dirty 的文件哈希，对 5 个已改动文件按哈希追溯是否影响 Hook 匹配逻辑
- [9] 对四条路径做两侧方法体哈希对齐，输出差异类/方法清单，区分改名、重排与真实方法体变化
[10] 将 search_compose 新增的 30 个类按包名聚类，重点核对其是否命中 com.bilibili.search2.discover.* 或 com.bilibili.search2.main.data.*
[11] 真机 9.23.0 上抓 HomeFrameTabLocator.resolve 的 Resolution 与 reason，区分 Found/Failed/Absent
[12] 真机分别以 large/medium 屏档与 dd.use_new_home_frame、sp_key_new_home_frame_test 组合确认首页实际框架
- [13] 真机抓 SearchHomeRecommendLocator.locate 的 deliveryCandidateCount 与 state 解析结果
[14] 核对 9.23.0 中原生搜索结果页两条新增边的调用者是否经过模块已登记的定位锚点
[15] 真机验证 search_native 与 search_compose 两条搜索栈的实际切换条件（服务端开关/AB），确认并存栈中哪条被启用
[16] 补齐协议 search_java_moss/search_kotlin_moss 在实际搜索请求上是否被模块消费者命中的运行时证据
- [17] 确认 installer 对四条路径的安装前置条件（未混淆锚点类是否存在），记录 requires_installer_review 的结论
[18] 如存在平板/宽屏分支，补充宽屏下的首页与搜索页结构对照
[19] 对 source_snapshot 中 working_tree_dirty 的相关文件记录文件哈希，确保模块侧结论可追溯到冻结快照
[20] 为后续单元保留深挖额度，复核阶段重点验证本报告 3 条 finding 的反例条件
- [21] 按类级方法体哈希对 detail_theseus_ugc、detail_theseus_united、pgc_legacy、pgc_theseus 四族做 9.22.0↔9.23.0 差集，逐族判定指纹变化是改名、DEX 重排还是真实方法体变化
[22] 用 module_source 读取 DetailModulePurifyPolicy、DetailUnitedModulePurifyPolicy、DetailUnitedPresentationPurifyPolicy、DetailViewPurifyPolicy 的定位条件，核对是否依赖易变混淆短名
[23] 用 module_source 读取 PgcAutoActivityPopupLocator 与 PgcAutoActivityPopupPolicy，确认对 9.23.0 的候选枚举、兜底与生效版本窗口
[24] 用 protocol_evidence 拉全 detail_java_moss、detail_kotlin_moss、pgc_view_moss、pgc_player_moss 的调用方列表，区分新旧栈与未归类调用者
- [25] 核对这些安装器在哪些 Source 前先设计一个 employee referral program（如有）— 等等，此条需替换为：核对 HookEntry/VersionAdapter 中 detail 与 pgc 各安装器的注册与版本门控，确认 9230100 是否在启用区间内
[26] 检查 unregistered_protocols 中 ViewMoss/KViewMoss 等 PGC 相关未登记协议是否被模块其它入口消费
[27] 真机分别以 UGC 详情、united 详情、legacy PGC、theseus PGC 四种形态验证净化与弹窗拦截，并记录模块命中日志
[28] 在平板/宽屏尺寸与服务端开关两种条件下复测 detail united 与 pgc theseus 是否存在样式分叉
- [29] 对 player_java 做 9.22.0 vs 9.23.0 类/方法签名集合差异对拍，定位指纹变化来源（改名、重排或签名调整）
[30] 核对播放器侧定位器（PlayerBufferLocator、PlayerSpeedLocator、PlayerCapabilityAccess、SponsorPlayerLocator）的锚点是否落在差异清单上
[31] 真机安装 9.23.0 并抓取安装期定位日志，确认各播放器定位器命中而非走兜底分支
[32] 对 danmaku_kotlin 对拍两版类清单，说明新增 2 类与新增 4 条外部调用边的语义
- [33] 回溯 danmaku_java_moss / danmaku_kotlin_moss 的实际调用边调用者类在两版是否同名
[34] 检查 DanmakuPurifyFeatureInstaller 定位失败分支是静默跳过还是留日志/兜底
[35] 真机开启弹幕净化，确认过滤点在 9.23.0 实际触发并属于 kotlin 家族路径
[36] 确认 danmaku_legacy 选类规则在含 legacy 类的更早基线中命中清单，再在 9.23.0 搜索其迁移去向
- [37] 记录本单元未分析的未登记协议候选（DanmuMoss/KDanmuMoss/PlayerMoss 等）的消费者，交由相应页面单元处理
[38] 说明源码快照为 dirty 工作树（source_tree_sha256 37745f8f…），修改需按文件哈希追溯，不建议清理工作树
[39] 定位 story_native 2190→2189 缺失的调用边（调用者类/方法与被调用方法），判定删改或内联；
[40] 按名读取 StoryActionIconsFeatureInstaller/StoryActionIconsPolicy/HomeVerticalDetailRouting，核对其定位锚点在 9.23.0 类清单中的存在性；
- [41] 逐类比对 mine_native 与 mine_account_model 两版本的 method_bodies_sha256 与字段/serialName 差异集合，区分重命名与逻辑变更；
[42] 读取 MineComponentSnapshotQueryContract/Store/HostBridge 与 MineComponentFilterFeatureInstaller，确认快照协议版本协商与组件缺失兜底；
[43] 真机在故事页与纵向详情页打点安装器定位结果并抓类加载日志，确认是否存在未登记到 story_kotlin 的 Compose 入口；
[44] 真机在我的页验证组件过滤命中、VIP 字段识别与快照读写，并在服务端开关开启/关闭两种状态下各复测一次；
- [45] 补查平板/宽屏与旧新首页框架切换对 story、mine 页面路径的入口影响（home_new_frame 与 home_legacy 已见并存证据，但未关联到本单元路径）；
[46] 对四路径分别记录 runtime_enabled 实测结果，使 unknown 状态收敛；
[47] 复核源码快照脏工作树（source_tree_sha256 37745f8f…）与实际安装器行为的差异，按文件哈希追溯而非清理工作树。