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
| comment_compose | 2206 | 189 | 1125 | static_invoke_observed |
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
| danmaku_kotlin | 131 | 3 | 120 | static_invoke_observed |
| danmaku_legacy | 0 | 0 | 0 | absent |
| detail_legacy | 0 | 0 | 0 | absent |
| detail_theseus_ugc | 1592 | 22 | 495 | static_invoke_observed |
| detail_theseus_united | 3787 | 62 | 3640 | static_invoke_observed |
| dynamic_compose | 907 | 133 | 450 | static_invoke_observed |
| dynamic_legacy | 2012 | 53 | 1440 | static_invoke_observed |
| dynamic_opus | 845 | 41 | 267 | static_invoke_observed |
| dynamic_other:appointment | 9 | 1 | 2 | static_invoke_observed |
| dynamic_other:card | 171 | 59 | 155 | static_invoke_observed |
| dynamic_other:commonCore | 16 | 0 | 7 | static_invoke_observed |
| dynamic_other:commonPerf | 5 | 1 | 4 | static_invoke_observed |
| dynamic_other:commonUi | 16 | 2 | 10 | static_invoke_observed |
| dynamic_other:lightBrowser | 38 | 3 | 14 | static_invoke_observed |
| dynamic_other:playershare | 1 | 0 | 3 | static_invoke_observed |
| dynamic_other_legacy | 1429 | 1 | 2012 | static_invoke_observed |
| home_legacy | 446 | 70 | 306 | static_invoke_observed |
| home_new_frame | 70 | 13 | 64 | static_invoke_observed |
| mine_account_model | 136 | 0 | 44 | static_invoke_observed |
| mine_native | 206 | 6 | 50 | static_invoke_observed |
| pgc_legacy | 215 | 0 | 253 | static_invoke_observed |
| pgc_theseus | 1609 | 70 | 735 | static_invoke_observed |
| player_java | 859 | 0 | 3120 | static_invoke_observed |
| player_kotlin | 362 | 0 | 462 | static_invoke_observed |
| search_compose | 1553 | 351 | 1111 | static_invoke_observed |
| search_native | 1138 | 1 | 4141 | static_invoke_observed |
| story_kotlin | 0 | 0 | 0 | absent |
| story_native | 2065 | 39 | 2211 | static_invoke_observed |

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

{'added': 17, 'removed': 1, 'changed': 6659}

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

本单元覆盖 comment 与 dynamic 两页，目标 9.26.0（9908e850…）对比基线 9.25.0（afb23c09…），同证书、同 arm64。静态矩阵显示 comment 五条路径（legacy_v2、native_legacy、native_next、native_exp3、compose）与 dynamic 三条路径（legacy、compose、opus）全部为 static_invoke_observed，runtime_enabled 均 unknown，module_coverage 均 requires_installer_review，两页 complete_coverage=false。八条路径 fingerprint 均相对基线变化，但类数/调用边数多数持平：comment_legacy_v2 495/730、native_legacy 46/128、native_next 4/13、native_exp3 11/18 完全一致，仅 compose 由 2192/187/1115 增至 2206/189/1125；dynamic_legacy、dynamic_compose 计数完全一致，dynamic_opus 由 891/270 降为 845/267。故哈希变化更可能来自混淆改名/DEX 重排而非新样式，需按类名级比对复核。模块侧 Compose 净化桥以混淆类名与私有字段形状为锚，命中率未验证。所有结论待真机验证，不得宣称适配通过。

9.26.0（9260200）相对 9.25.0（9250300）的首页与搜索四条登记路径均无家族级结构消失证据：home_legacy 由 438→446 类、306 外部调用边，home_new_frame 由 66→70 类、61→64 边，search_native 类数 1138 不变但外部调用边 4119→4141，search_compose 类数 1553 不变而 compose 方法 354→351、调用边 1117→1111，后者出现方法体/签名减少，需确认是删减还是重排。搜索两条已登记 MOSS 协议（Java/Kotlin）定义与调用边在两侧保持一致（24/23、52/18），但它们在静态矩阵中不是路径，本单元只按路径记账。模块侧已读到的定位器（SearchHomeRecommendLocator、HomeFrameTabLocator）均依赖未混淆锚点（SearchSquareType、HomeFrameViewModel、序列化 descriptor 名）而非易变短名，实际落地与否取决于安装器在 9.26.0 宿主上能否唯一解析，以及运行期是否触发。结论：所有路径维持 static_invoke_observed，installer 与真机验证仍是必需缺口，不得宣称适配通过。

本单元覆盖 detail（视频详情页）与 pgc（番剧/PGC 页）两个登记页面。目标 9.26.0（sha256 9908e8…096c8）对比基线 9.25.0，同证书同 ABI。detail 侧三路径中 detail_legacy 在两侧均为 absent（无类、无 Compose 方法、无外部调用边、空指纹一致），说明旧原生详情家族在本宿主与基线中均未静态观测到，不等于页面功能消失；detail_theseus_ugc 类数 1592/compose 22/边 495 与基线完全一致但指纹变化（beb892… vs 26e202…），detail_theseus_united 类数 3787（+2）/边 3640（+20）且指纹变化。协议侧 detail_java_moss 36 定义/32 边、detail_kotlin_moss 88 定义/38 边与基线一致，但仅到类型定义与预取抽样层，未核对跨家族消费者。pgc 侧 pgc_legacy 215 类/253 边（基线 251）、pgc_theseus 1609 类（基线 1579，+30）/735 边（+2）且指纹均变；pgc_player_moss 12 定义/3 边、pgc_view_moss 14 定义/7 边与基线一致。所有路径 runtime_enabled 均为 unknown、module_coverage 均为 requires_installer_review，两页 complete_coverage=false。静态调用存在不证明真机启用，模块 Hook 是否生效未验证，故不宣称适配通过；fingerprint 变化可能来自混淆改名/DEX 重排/编译变化，本轮未做差异归因。模块源码快照 working_tree_dirty=true，结论须按文件哈希追溯。

本单元只覆盖 player 与 danmaku 两页（宿主 9.26.0 对基线 9.25.0，同签名同包，arm64 单 ABI）。静态矩阵显示：player 的 Java 家族 859 类/3120 条外部调用边、Kotlin 家族 362 类/462 边，均较基线发生结构或调用路径变化；danmaku 的 legacy 家族两侧均为 0 类（absent），Kotlin 家族由 119 类/114 边/2 个 Compose 方法增至 131/120/3。两侧 MOSS 协议计数一致（player 18/2 与 34/3，danmaku 22/20 与 46/14）。所有路径 runtime_enabled 仍为 unknown，module_coverage=requires_installer_review，complete_coverage=false。因此本报告只登记“静态调用存在/缺失”，不判断模块 Hook 在真机是否生效；结构哈希变化也可能来自混淆、DEX 重排或编译器差异，需结合类名与调用边同向变化才能判定为真实新增路径。源码快照为未提交工作树，按文件哈希追溯。

本单元审计 9.26.0（9230200）相对 9.25.0 的「故事/动态」页（story）与「我的」页（mine）静态结构变化。story 仅登记 story_native（2065 类、39 个 Compose 方法、2211 条外部调用边，E009），story_kotlin 在目标与基线两侧均为空（absent，同一空指纹），说明不存在独立的 Kotlin 侧故事家族，而不是功能消失；story_native 类数与 Compose 方法数同基线一致，仅指纹与外部调用边相差 1，倾向混淆/重排或单点调用变化，未证实为新样式。mine 两条路径 mine_native（206→206 类？目标 206、基线 205，调用边 47→50）与 mine_account_model（136 类不变、44 条边不变）指纹均变化，需区分结构改动与混淆改名。两侧 runtime_enabled 均为 unknown，module_coverage 为 requires_installer_review；协议层为空登记，评论/动态家族（Opus、KOpusMoss 等）仅以未注册协议出现，属调查候选。本报告为草稿级静态结论，未通过任何真机或 Hook 生效验证。

## 各页面评估

### comment

评论区五条登记路径并存：legacy_v2（495 类/730 边）、native_legacy（46/128）、native_next（4/13）、native_exp3（11/18）、compose（2206 类/189 个 Compose 方法/1125 边）。相对基线，前四条类数与调用边数逐一持平，仅指纹变化；compose 增加 14 类、2 个 Compose 方法、10 条外部调用边，是本页唯一量化增量路径，但也可能来自 Compose 编译器产物重排或内联变化。协议侧 comment_java_moss 定义 50、实际调用边 50（耦合较紧），comment_kotlin_moss 定义 130 但调用边仅 25，大部分 Kotlin MOSS 定义静态未被命中，共同协议消费者与兜底未验证。模块侧 CommentComposePurifyBridge（E012）以 kntr.common.comment.card.model.comment.CommentModel 存在为前提，并对 CommentVoteRenderer、CommentUserInfoRendererModel 的四字段装饰构造器（a/b/c/d、槽位 b 为 Follow）、kntr.common.comment.card.store.* 的 ClickCard 快捷回复做精确注入；锚点完全依赖混淆名与私有字段形状，指纹变化下是否命中未知。深挖取样（E011）仅返回枚举与序列化壳类，未覆盖安装点语义。

证据：E001, E011, E012

#### 路径：comment_legacy_v2

- 状态：static_invoke_observed
- 变化：类数 495、外部调用边 730 与基线完全一致，仅指纹由 1898d27b… 变为 d101f57d…，属仅哈希变化。
- 可能影响：可能仅为混淆改名或 DEX 重排，也可能方法体微改而计数不变；模块 legacy 复制/净化挂点是否仍命中未知。
- 验证：按文件哈希逐一比对 9.25.0 与 9.26.0 的 legacy_v2 类清单，确认类名增删与方法体哈希变化；真机确认 legacy 评论区是否仍走该路径。
- 证据：E001

#### 路径：comment_native_legacy

- 状态：static_invoke_observed
- 变化：46 类/128 边与基线一致，指纹 fa04c893… → 4103935c…，仅哈希变化。
- 可能影响：CommentNativeBindingCatalog 依赖类名与签名锚点，指纹漂移下是否仍解析未知。
- 验证：真机打开旧原生评论面板，抓模块日志确认 native_legacy 绑定候选是否命中并记录未命中原因。
- 证据：E001

#### 路径：comment_native_next

- 状态：static_invoke_observed
- 变化：仅 4 类/13 边，计数与基线一致，指纹 c5df3d2a… → d1da452e…。
- 可能影响：样本极小，任一方法体改动都会显著改变结构；模块对该新原生路径的补充桥兜底未知。
- 验证：读取该族 4 个类的方法签名与调用边明细，比对基线是否同名同签名；真机验证 Next 面板下补充桥是否安装。
- 证据：E001

#### 路径：comment_native_exp3

- 状态：static_invoke_observed
- 变化：11 类/18 边与基线一致，指纹 28b4e4a5… → 14fdc588…，仅哈希变化。
- 可能影响：实验组路径很可能受服务端开关控制，静态结构不变不等于样式未变；模块对 exp3 动作面板的覆盖未确认。
- 验证：以实验开/关账号分别进入评论区，记录 exp3 绑定是否被调用；补读 CommentNativeSupplementBridge 的 exp3 分支。
- 证据：E001

#### 路径：comment_compose

- 状态：static_invoke_observed
- 变化：由 2192 类/187 个 Compose 方法/1115 边增至 2206/189/1125，是本页唯一量化增量路径；指纹 fbfc5e07… → eb902ebc…。
- 可能影响：新增 2 个 Compose 方法可能对应新卡片或动作槽位；CommentComposePurifyBridge 按混淆类名与私有字段形状匹配，未命中会静默 Skipped(missing-compose-structure) 且不回落到 legacy。
- 验证：取增量类名单与新增 Compose 方法签名，核对是否含 CardReportAction/CommentCardAllClick 相关动作；真机在 Compose 评论区确认 vote/follow/quick_reply 三能力是否均报 APPLIED。
- 证据：E001, E011, E012

### dynamic

动态页三条登记路径并存：legacy（2012 类/53 个 Compose 方法/1440 边）、compose（907/133/450）、opus（845/41/267）。相对基线，legacy 与 compose 计数完全一致、仅指纹变化；opus 类数由 891 降至 845、调用边由 270 降至 267，是两页中唯一类数下降的路径，Compose 方法数保持 41。类数下降既非新样式证据，也不能判定为功能消失：可能是 Opus 类被合并进 legacy/compose 成为包装层削减，也可能是 DEX 重排导致家族边界划分变化，或确有裁撤。协议侧 dynamic_java_moss 定义 134 全部有实际调用边，dynamic_kotlin_moss 定义 382 但仅 27 条调用边，跨家族消费者未验证；未登记协议清单含 OpusMoss、KOpusMoss 等多份 Opus 相关 Moss，说明动态页网络层存在未归类入口，模块 DynamicPurifyFeatureInstaller 与 DynamicTabsFeatureInstaller 的定位器是否覆盖这些入口未知。本页模块源码本轮未深读，所有判断为候选。

证据：E002

#### 路径：dynamic_legacy

- 状态：static_invoke_observed
- 变化：2012 类/53 Compose 方法/1440 边与基线完全一致，仅指纹 31f5243e… → 0cbe5395…，属纯哈希变化；该族还是 dynamic_java_moss 全量调用边与 dynamic_kotlin_moss 少部分调用边的共同承载面。
- 可能影响：需排除混淆改名与 DEX 重排；若确无变化，旧路径净化策略可沿用，但运行时是否启用仍未知，Kotlin MOSS 低调用边比例使该路径的协议覆盖无法静态判定。
- 验证：按文件哈希比对两版本 legacy 类清单差异；真机进入动态旧版信息流，记录 DynamicPurifyFeatureInstaller 的命中日志与命中的 MOSS 接口。
- 证据：E002

#### 路径：dynamic_compose

- 状态：static_invoke_observed
- 变化：907 类/133 Compose 方法/450 边与基线一致，指纹 862b4fb9… → 3d408b7c…，仅哈希变化。
- 可能影响：Compose 动态卡片净化依赖 Compose 方法签名与语义锚，编译器版本变化即可改变结构而不改变样式；宽屏/平板布局是否走同一挂点未知。
- 验证：抽取该族 Compose 方法签名清单与基线逐条比对；在平板/宽屏布局下确认 Compose 动态列是否命中同一挂点。
- 证据：E002

#### 路径：dynamic_opus

- 状态：static_invoke_observed
- 变化：类数 891 → 845（-46），外部调用边 270 → 267（-3），Compose 方法数 41 不变；指纹 71670595… → 9e9c2147…。未登记协议中存在 OpusMoss、KOpusMoss 等多份 Opus 相关 Moss，数据入口不唯一。
- 可能影响：类数下降可能代表 Opus 类被迁移或合并到 legacy/compose 家族，若模块仅按旧类名或包前缀定位，Opus 净化/页签逻辑可能静默失配；若模块只覆盖某一份 Opus 协议入口，跨协议消费者会绕过策略。
- 验证：导出两版本 opus 类名差集并在 9.26.0 全量索引中检索其是否出现在 legacy/compose，同时在去重后的该单条路径记录中核对 DynamicPurifyPolicy 对 Opus 协议的覆盖白名单；真机验证 Opus 卡片详情与动态页 Opus 项是否被识别。
- 证据：E002

### home

首页两条路径在本版都仍是静态存在但运行未知。home_legacy（旧框架，经 TabHost/HomeFragmentV2）由 438 类增至 446 类，compose 方法数 70 不变，外部调用边 304→306，指纹随之变化（E003）。home_new_frame（khome 新框架）由 66 类增至 70 类，compose 方法 12→13，调用边 61→64，指纹变化（E003）。深挖显示新框架抽样类集中在 tv.danmaku.bili.khome.vm.HomeFrameViewModel 的协程/Lambda 与 Flow map 包装类（E013），这与 home_new_frame 的类数增长性质一致，属于同一 ViewModel 派生出的协程状态机，但抽样只覆盖 5 个类，不能代表整套 70 类实现，也无法据此判断是否为新增样式。模块侧 HomeFrameTabLocator 以未混淆锚点 khome.vm.HomeFrameViewModel、序列化名 khomeapi.frame.HomeTabData/HomeTabItemData、元素名 tab/bottom 以及 default_selected 字段联合定位，任一形状不符即整层 Failed 而不安装（E017）；HomeFrameListHook 则挂在数据类全部构造器上并按字段过滤，过滤结果装 FilteredTabList 标记以防 copy() 覆盖（E016）。这两处都依赖宿主 tab/bottom 元素与 default_selected 元素继续存在：9.26.0 增加 4 个 khome 类是否触碰数据形状，静态预取未给出证据，属于必须补证的关键假设。另需注意旧/新框架由 MainActivityV2 按 frameSwitch（屏幕档位 large/medium、服务端 dd.use_new_home_frame、SP test 开关）二选一，因此两路径在真机属并存栈，只有平板/宽屏或服务端开关打开时才走新框架，服务端变体不产生结构变化时静态完全不可见。当前静态矩阵两条路径 status 均为 static_invoke_observed，installer 与运行期覆盖为 unknown。

证据：E003, E013, E016, E017

#### 路径：home_legacy

- 状态：static_invoke_observed
- 变化：类数 438→446、外部调用边 304→306、compose 方法 70 不变，指纹由 49a126… 变为 6073d9…（E003）。
- 可能影响：该路径承载旧框架首页 Tab/卡片数据，模块的顶栏、底栏、横幅与卡片间距功能若仍按旧结构落点则可能仍可安装；但类与边增长也可能是 DEX 重排或抽取出的协程/包装类，而非新样式，需核对实际 Hook 落点是否仍唯一。
- 验证：在真机以 frameSwitch 关闭新框架（清 SP sp_key_new_home_frame_test、非平板档位）进入首页，抓取模块安装日志中各 home 功能的 Installed/Skipped 与 partial 计数；对新增 8 个类做 JADX 对照，确认是否为主页列表/卡片的新消费方。
- 证据：E003

#### 路径：home_new_frame

- 状态：static_invoke_observed
- 变化：类数 66→70、compose 方法 12→13、调用边 61→64，指纹 c5919b…→d23870…；深挖抽样显示新增形态为 HomeFrameViewModel 的 dispatchAction 与 flow map 内部类（E013）。
- 可能影响：HomeFrameTabLocator 对 HomeTabData/HomeTabItemData 的形状校验是硬失败：若新增类改变了 tab/bottom 元素顺序、default_selected 字段类型或 item 侧字符串字段，整层会 Failed 而不安装，顶栏与底栏过滤同时失效；反之若形状不变，过滤仍可装上但数据层过滤会把过滤结果写进宿主缓存。
- 验证：在平板 large 档或开启 dd.use_new_home_frame 后，读取模块状态键（tab/bottom 过滤、search_home 无关）为 success 还是 Failed(reason)；用 JADX 读取 9.26.0 中 HomeTabData 的 SerialDescriptor 元素序列与反序列化构造器签名，与 9.25.0 逐元素比对。
- 证据：E003, E013, E017, E016

### search

搜索两条路径维持静态存在、运行未知。search_native 类数与 compose 方法数（1）在两侧完全相同，只有外部调用边 4119→4141、指纹变化，这类同结构微增最可能来自混淆重排或编译器差异，但也可能是新增调用点接入了新的搜索样式分支（E004）；静态预取未给类样本（该侧样本被省略），无法判断调用边增长落在哪个消费者，属明确缺口。search_compose 类数 1553 不变而 compose 方法 354→351、调用边 1117→1111，出现方法体/签名减少（E004），需要区分是 Compose 函数被合并/内联、还是某段可组合实现被移除——两者对模块的影响方向相反，absent 也不能直接等同于页面功能消失。协议侧 search_java_moss（24 定义/23 边）与 search_kotlin_moss（52 定义/18 边）两侧完全一致，说明搜索请求协议层本版无结构变化，但二者在本单元只是 protocol 记账而非路径，且 Kotlin MOSS 定义 52 与 18 条实际调用边之间存在大量未观测边，未归类调用者仍是风险。模块侧已读 SearchHomeRecommendFeatureInstaller：仅在主进程、以类型化边界 hook 搜索首页 discover 分区投递/刷新/状态点，分母按实际存在落点计算，候选多于一个时报 ambiguous 而不硬装，并做写后回读校验（E014）；SearchHomeRecommendLocator 依赖未混淆 com.bilibili.search2.api.SearchSquareType、discover 包 a–z 根类加 36 个嵌套后缀的有界枚举，以及 getHistoryList + List<SearchSquareType> 泛型签名，全部改用 singleOrNull 唯一化（E015）。9.26.0 若在 discover 包新增或改名宿主、或让 getType 返回类型变化，会出现 ambiguous/missing-search-home-boundary 的 Skipped，而非崩溃。注意默认词清理、搜索净化、搜索结果页与首页推荐是相互独立的安装点，不能由一条路径状态外推其余。

证据：E004, E014, E015

#### 路径：search_native

- 状态：static_invoke_observed
- 变化：类数 1138 与 compose 方法 1 不变，外部调用边 4119→4141，指纹 bece71…→a28d28…（E004）；本侧未提供类样本，增长落点未知。
- 可能影响：原生搜索栈的结构规模未变，但新增 22 条外部调用边可能来自新消费者（如新的搜索净化/反馈入口）或仅混淆重排；若新增调用者绕过模块已登记的 hook 点，相关净化功能表现会与该路径不同。
- 验证：在真机进入搜索页并执行一次搜索，比较模块日志中 search 相关 capability 的 OBSERVED/APPLIED 阶段上报是否出现；对 9.26.0 与 9.25.0 的该家族做调用边差集（新增边的目标类名、方法描述符），确认是否命中模块已登记类。
- 证据：E004

#### 路径：search_compose

- 状态：static_invoke_observed
- 变化：类数 1553 不变，compose 方法 354→351、外部调用边 1117→1111，指纹 ee2631…→f9586a…（E004），为唯一出现方法数下降的路径。
- 可能影响：若减少来自可组合函数合并/内联，模块按方法签名定位的 Hook 可能仍可用；若来自某段 Compose 搜索组件被移除或迁往其他家族，则相应净化/首页推荐过滤在该样式下不会触发，且不会有报错，只会静默不生效。
- 验证：取 9.26.0 该家族中减少的 3 个 compose 方法签名，核对是否存在于模块任何 hook 目标；在真机同时验证 Compose 搜索首页与搜索结果页，观察 search_home_recommend_hidden 是否上报 APPLIED 以及写后回读是否通过。
- 证据：E004, E014, E015

### detail

详情页登记三条路径，只有两条在两侧均为 static_invoke_observed。detail_legacy 在目标与基线都是 absent（0 类/0 Compose 方法/0 外部边，空指纹 4f53cd 一致），这只能说明本静态矩阵未观测到旧原生详情家族的结构，不能推断旧原生详情页已下线；预取 E005 只给每家族两个类样本、每协议四个调用方样本，未读到任何旧原生详情入口类，故“旧原生样式是否存在/何时切换”仍为未知。detail_theseus_ugc 目标 1592 类、22 个 Compose 方法、495 条外部调用边，与基线计数完全相同但指纹由 26e202… 变为 beb892…；按约束，计数相同而指纹变化优先解释为混淆改名、DEX 重排或编译期变化，尚不构成新样式证据，需要方法体/字段签名级比对才能定性。detail_theseus_united 目标 3787 类（基线 3785，+2）、62 Compose 方法（持平）、3640 外部边（基线 3620，+20），指纹由 89a111… 变为 de60…，是本页唯一存在类与调用边双向增量的路径，新增 2 个类与 20 条边是否落在模块已定位的净化边界（如 United 模块列表/呈现层）静态不可知。协议侧 detail_java_moss 与 detail_kotlin_moss 的定义数与实际调用边数与基线逐项相同，说明协议层面无结构漂移，但 32/36 与 38/88 的“定义数与边数”不是可相除的覆盖率，且未确认是否有非 Theseus 家族的跨家族消费者共享这些 Moss 类型。模块侧源码中 DetailModulePurify*、DetailUnitedModulePurify*、DetailUnitedPresentationPurify*、DetailViewPurify*、DetailAppPromotionFeatureInstaller、HomeVerticalDetail* 等均为按静态类名/结构定位，本单元未读取其定位器在同 App 内是否直接表述 9.26 结构，属于待补证。结论：两路径静态调用存在，运行启用与安装器覆盖均未知，不宣称适配通过。

证据：E005, E000, E011, E012

#### 路径：detail_legacy

- 状态：absent
- 变化：目标与基线计数均为 0 类、0 Compose 方法、0 外部调用边，指纹同为 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945，未观测到任何结构变化。
- 可能影响：无法证明旧原生详情家族在本宿主被移除；若模块仍有仅绑定旧原生详情的净化/推广 Hook，本矩阵给不出其命中或落空结论，模块覆盖需人工按安装器条件复核。
- 验证：在真机上以旧原生入口打开普通视频详情并记录实际承载的 Activity/Fragment 与视图类；同时用扩窗探测确认 detail_legacy 家族定义确实不存在而非抽样漏采；再对照 DetailViewPurifyFeatureInstaller 与 DetailModulePurifyFeatureInstaller 的定位失败返回路径日志。
- 证据：E005, E000

#### 路径：detail_theseus_ugc

- 状态：static_invoke_observed
- 变化：类数 1592、Compose 方法 22、外部调用边 495 与基线逐项相同，但指纹由 26e202669691da9b1b623a1d6a104d6113fe1bd1a1b113af4520da596f1f2acb 变为 beb8926db9ea9b68efce349dc7a05cc6605b576cc0b317aed89fedab0219f40d。
- 可能影响：计数不变而指纹变化，最可能是混淆改名、DEX 重排或编译器输出变化，暂不认定为新样式；若实为方法体改动，则细节页 UGC 模块净化与呈现净化的定位点可能已偏移，模块 Hook 可能落空或静默部分生效。
- 验证：对两侧该家族按类名+方法体哈希做集合差，区分“仅名字变化”与“方法体变化”；对变化类抽样用 JADX 读方法语义，确认是否落在模块已绑定的净化边界；真机在 UGC 详情页抓模块安装日志的命中/计数。
- 证据：E005, E012

#### 路径：detail_theseus_united

- 状态：static_invoke_observed
- 变化：类数 3787（基线 3785，+2）、外部调用边 3640（基线 3620，+20）、Compose 方法 62 持平，指纹由 89a1115c08dfa646c4b90bba8a09b67b671bd331299bd9c28f8f235d4801597b 变为 de60042324ccdcf7f4cae362833f75da31d200190bd8f09c2b455b308c515f9c。
- 可能影响：存在类与调用边的真实增量，是本页最需要复核的漂移点：新增 2 类/20 边若属于模块滤除的 United 模块或呈现层，部分条目可能不再被 DetailUnitedModulePurifyPolicy / DetailUnitedPresentationPurifyPolicy 命中；也可能只是编译器拆出内部类（如 suspend lambda），不改变样式。
- 验证：枚举新增的 2 个类与其调用方/被调方，用 JADX 读其语义并映射到 United 模块序列化元素；在真机 United 详情页对净化前后列表条目数做对比，并核对安装器日志中的落点计数与 complete 标志。
- 证据：E005, E000

### pgc

PGCO 页登记两条路径，均在本侧与基线为 static_invoke_observed，且两侧指纹都发生变化。pgc_legacy：目标 215 类、0 Compose 方法、253 条外部调用边，基线为 215 类/251 边，类数持平而边数 +2，指纹由 f155e1… 变为 305b5d…；这说明旧原生 PGC 路径仍有静态结构存在，并未被 Theseus 完全取代，但仅 +2 边可能来自编译差异，也可能来自新的调用点，需定向比对。pgc_theseus：目标 1609 类（基线 1579，+30）、70 Compose 方法持平、735 条外部调用边（基线 733，+2），指纹由 3c2dd6… 变为 cfaece…；+30 类是本页最大增量，可能对应 Theseus PGC 侧的新的 Compose 中间层或状态包装，也可能只是编译器生成的 lambda/内部类，不能直接判为新样式。协议侧 pgc_player_moss 12 定义/3 边与 pgc_view_moss 14 定义/7 边与基线一致，说明 PGC 播放器与 View 协议面稳定，但 3/12 与 7/14 的低调用边说明预取只固定了少量调用方样本，无法代表全部消费者，跨家族共享者仍未排除。模块侧与 PGC 相关的 PgcAutoActivityPopupFeatureInstaller 与 PgcAutoActivityPopupLocator 依赖宿主结构定位弹窗；本单元未读取其定位器实现，无法判断其在 9.26 的 215/1609 类结构变化下是否仍能找到落点，属明确未知并需按文件哈希追溯的补证项（源码快照 working_tree_dirty=true）。两路径 runtime_enabled 均为 unknown，module_coverage 均为 requires_installer_review，complete_coverage=false，故不宣称适配通过。

证据：E006, E000

#### 路径：pgc_legacy

- 状态：static_invoke_observed
- 变化：类数 215 与基线一致、Compose 方法 0 一致，外部调用边由 251 增至 253（+2），指纹由 f155e1c3ee49b39c18844b629d60bff7f59eba6b752c087f46c36fade98f14d2 变为 305b5d192fa2906ca374d21d427a2a07d150d754c910dc7da00462ca9bcf6418。
- 可能影响：旧原生 PGC 栈在 9.26 仍静态存在，说明新旧两栈并存的前提未变；新增的 2 条调用边若连到模块关注的弹窗/活动入口，可能改变 PgcAutoActivityPopup 的触发时机或使既有定位点边缘失配，也可能只是编译器差异。
- 验证：对 pgc_legacy 两侧按类+方法导出外部调用边集合求差，定位新增 2 边的来源类与方法；用 JADX 读该方法的调用语义，判断是否进入 PGC 详情/弹窗链路；真机从旧原生 PGC 入口进入并观察弹窗拦截日志。
- 证据：E006, E005

#### 路径：pgc_theseus

- 状态：static_invoke_observed
- 变化：类数由 1579 增至 1609（+30），Compose 方法 70 持平，外部调用边由 733 增至 735（+2），指纹由 3c2dd61b6c1fe3f11d7f8265bd3f4991fcca85735a972152c5c118299ef6408e 变为 cfaec4e3f4933cced390e85b566eb809b40fbd8cff2a17e6e4341cbb94fd7732。
- 可能影响：+30 类是本页最大结构增量为可能新增的 Compose 中间层/状态包装或 lambda 拆分；若落在 PGC 详情呈现层，则针对 Theseus PGC 的净化与弹窗策略可能漏掉新增层级，若只是编译器拆分类则无样式变化。
- 验证：枚举新增类并按其外部调用边归并到外层宿主类，确认是否为同宿主拆出的内部/lambda 类；对非 lambda 的新增类用 JADX 读语义并映射到 PGC 页面组件；真机 Theseus PGC 页对比净化/弹窗行为并记录安装器完整度标志。
- 证据：E006, E000

### player

player 两条登记路径在目标与基线均为 static_invoke_observed，但两者指纹都变了：player_java 由 fdcf2b46… 变为 a92ed29f…，类数 858→859、外部调用边 3119→3120；player_kotlin 类数与调用边数完全不变（362/462），但指纹由 f6830eb9… 变为 5ecc144a…，属于典型的“计数一致、结构哈希变”，更可能是 DEX 重排/常量池次序/编译器输出差异，而非新增播放器样式，需逐类方法体哈希对拍才能定性。两族的 Compose 方法数都为 0，说明本次变化不落在 Compose 侧。协议层 player_java_moss（18 定义/2 条实际调用边）与 player_kotlin_moss（34/3）两侧完全相同，未见协议定义面扩张，但每条边是否仍可解析到接口实现静态不可判定。模块侧有大量与 player 相关的定位器与安装器（PlayerBufferLocator/PlayerSpeedLocator/SponsorPlayerLocator、PlayerCapability/CodecForce/Quality/StatusBar/EndPageRecommend 等），但本单元未逐文件读取，无法给出具体解析点是否仍命中新增/改名的类，故 module_coverage 保持 requires_installer_review。结论：player 存在需要复核的结构变化，但既不能判为通过，也不能判为失效；运行时启用状态未知，安装器覆盖未知。

证据：E000, E007

#### 路径：player_java

- 状态：static_invoke_observed
- 变化：相对基线 9.25.0 由 858 类/3119 边变为 859 类/3120 边，指纹 fdcf2b46…→a92ed29f…；类数与边数各 +1，属小幅但同向的结构变化。
- 可能影响：模块中针对 Java 侧播放器类的定位器（buffer/speed/sponsor/popup 等）若以类名或方法体特征匹配，新增 1 个类与 1 条调用边可能导致候选歧义或落点未命中；也可能只是新增一个无关辅助类，影响需逐类核对。运行时启用与安装器覆盖均未知。
- 验证：对 9.25.0 与 9.26.0 的 player_java 家族按类名做双向差集，列出新增/消失类及其实例化者；对新增边检查其目标方法是否被任一 Player*Locator 的候选条件（返回类型、参数类型、注解/常量）覆盖；再用 Xposed 日志确认对应 feature 的 install 结果为 Installed 而非 Skipped/partial。
- 证据：E007

#### 路径：player_kotlin

- 状态：static_invoke_observed
- 变化：类数 362、外部调用边 462、Compose 方法 0 与基线完全一致，仅聚合指纹由 f6830eb9… 变为 5ecc144a…。
- 可能影响：计数不变而指纹变化，最可能的解释是混淆改名、DEX 重排或编译器/常量池差异，而不是新播放器样式；若确认为纯重排，则模块按类名/签名的定位不受影响；若实为方法体或签名字段改名，则可能打断 Kotlin 侧定位器。当前无法静态区分，运行时影响未知。
- 验证：取两版 player_kotlin 类样本的 method_bodies_sha256 做一一映射，统计方法体哈希变化比例；若方法体一致仅名字变化，则归类为混淆/重排；同时检查各 Player*Locator 是否依赖硬编码混淆名（单字母类名）而非结构锚点。
- 证据：E007

### danmaku

danmaku 两条登记路径状态不同。danmaku_legacy 在目标与基线都是 0 类/0 边/指纹 4f53cda1…（空集哈希），即该家族在冻结静态证据中不存在；按审计口径 absent 仅表示该登记家族未在本次扫描范围内被识别，不等于弹幕页面功能消失，也不等于旧原生弹幕实现被移除——可能改由其他未登记家族承载或位于扫描范围之外，需说明该结论的边界。danmaku_kotlin 两侧都是 static_invoke_observed，且由 119 类/114 边/2 个 Compose 方法增至 131 类/120 边/3 个 Compose 方法，Compose 方法数增加是较强信号，提示新增了 Compose 侧的弹幕渲染/交互入口，但新增的 12 个类中可能包含 lambda、内联类包装或合成类，不能直接等同于 12 个新样式。协议层 danmaku_java_moss（22 定义/20 条实际调用边）与 danmaku_kotlin_moss（46/14）两侧完全一致，未见协议定义面变化。模块侧 DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 的解析点与兜底本单元未读取，且源快照为 dirty 工作树，故 module_coverage 保持 requires_installer_review，运行条件与服务端 A/B 均未知。

证据：E000, E008

#### 路径：danmaku_legacy

- 状态：absent
- 变化：目标与基线均为 0 类、0 外部调用边，指纹为同一空集哈希 4f53cda1…，两侧无可比的结构变化。
- 可能影响：该登记家族在本次冻结证据中未被识别。若模块的弹幕净化钩子只挂在 legacy 家族的类上，则在本版本没有任何可挂载点，功能会静默不生效；但也可能是扫描范围或家族命名未覆盖当前实现，不能据此判定弹幕功能消失。运行时启用状态未知。
- 验证：按类名核对模块 DanmakuPurifyFeatureInstaller 所引用的宿主类名是否在本版 dex 中存在（存在但未归入 danmaku_legacy 说明是分类/范围问题，不存在才是真实缺失）；同时用 danmaku_kotlin 家族的类作为候选补查旧原生弹幕渲染类，最后在真机开启净化开关后观察弹幕列表过滤是否生效应答。
- 证据：E008

#### 路径：danmaku_kotlin

- 状态：static_invoke_observed
- 变化：由 119 类/114 边/2 个 Compose 方法/指纹 a2cef586… 变为 131 类/120 边/3 个 Compose 方法/指纹 7e889daa…；类 +12、边 +6、Compose 方法 +1，属同向扩展而非纯重排。
- 可能影响：新增的 Compose 方法意味着弹幕在 Compose 侧可能多了一条渲染或交互路径，若模块的净化策略依赖旧类名或旧的视图层级回调，新增路径可能绕过过滤，表现为部分弹幕未被净化；反之，若新增仅为辅助 lambda，则影响有限。协议侧计数未变，说明变化不在 MOSS 协议层。运行时启用与安装器覆盖未知。
- 验证：对 danmaku_kotlin 做类级双向差集，检查新增 12 个类是否含 Compose 签名（ui/Composable 参数）及是否被弹幕数据源调用；核对这些类的调用方是否经过 DanmakuPurifyPolicy 所注册的方法；在真机上分别用普通视频页与宽屏/平板布局验证净化开关的实际过滤效果，并记录是否有重复或漏过滤。
- 证据：E008

### story

story 页只登记一条路径 story_native：目标 9.26.0 为 2065 类、39 个 Compose 方法、2211 条外部调用边（E009）；基线 9.25.0 同为 2065 类、39 个 Compose 方法，外部调用边 2212，指纹由 936f91…变为 4495bc…。类数与 Compose 方法数完全一致，唯一的量化差异是一条调用边，说明本版最可能是单点调用/引用变化或 DEX 重排、混淆改名导致指纹漂移，而不是新增故事样式家族。story_kotlin 在两侧都是 0 类、0 Compose 方法、0 边，指纹为同一个空集合哈希，按登记口径记为 absent；absent 不代表页面上 Kotlin 侧功能消失，而是该家族划分下没有独立实现被识别。模块侧故事相关源码（StoryActionIconsFeatureInstaller/StoryActionIconsPolicy/StoryPurifyFeatureInstaller/PlayerStoryFreeDataPromotionAccess）只接受源码路径登记，未见其定位器在本版宿主的实测命中证据，因此无法断言动作图标策略与净化策略仍命中同一结构。协议层为空白，Opus/KOpusMoss、StoryMoss 等仅列在未注册清单中，属未归类的共同协议候选，不能当作已确认样式。综合状态仍为 installer_and_runtime_validation_required。

证据：E009, E008, E017

#### 路径：story_native

- 状态：static_invoke_observed
- 变化：目标与基线同为 2065 类、39 个 Compose 方法，外部调用边 2212→2211，指纹 936f91…→4495bc…（E009）。
- 可能影响：类/方法规模不变、仅少一条调用边，可能影响故事页动作菜单或净化逻辑的单一调用落点，也可能只是混淆或调用点重排；不能据此判定新样式或适配通过。
- 验证：对 9.25.0 与 9.26.0 两侧 story_native 做同签名方法体差异比对，定位消失的那条调用边的声明类与调用者，并用 StoryActionIconsPolicy 期望的类/方法名在目标侧逐条类加载探测；真机打开故事页确认动作图标与净化入口。
- 证据：E009, E017

#### 路径：story_kotlin

- 状态：absent
- 变化：两侧均为 0 类、0 Compose 方法、0 外部调用边，指纹同为 4f53cda1…空集合哈希（E009）。
- 可能影响：无变更可归因；absent 只是该家族在静态矩阵中未被识别，不代表 Kotlin 侧故事功能在宿主中消失，模块对该家族不存在可 Hook 落点假设。
- 验证：用类名模式（story/kstory、Kotlin Moss 故事协议）在目标 APK 类列表中复核是否确有 Kotlin 侧实现被漏切分；若仍为空，将本路径标注为不适用而非适配通过。
- 证据：E009

### mine

mine 页登记两条路径。mine_native：目标 206 类、6 个 Compose 方法、50 条外部调用边，基线 205 类、6 个 Compose 方法、47 条外部调用边，指纹 4509b5…→37a1bb…（E010）。类数 +1、调用边 +3 是可量化的结构变化，超出单纯 DEX 重排的常见幅度，倾向存在新增类与新增调用点，但类名混淆改名后数量也可能因拆分/合并偏移，不能直接断定为新 UI 样式。mine_account_model：两侧同为 136 类、0 个 Compose 方法、44 条外部调用边，仅指纹由 0fbe04…变为 f57918…，规模与调用边完全一致，属典型的混淆改名/常量池重排候选，不足以说明账号模型字段或协议变化。模块侧相关源码为 MineComponentFilterFeatureInstaller、MineComponentSnapshot 及运行时查询桥（MineComponentSnapshotStore/HostBridge/QueryClient/QueryContract）、MineVipFeatureInstaller、HostMineReadingCard；这些组件过滤器依赖宿主「我的」页组件列表的结构与快照键，若新增类正是组件条目类型，过滤与快照查询的选择器可能漏配新条目。两侧 runtime_enabled 均 unknown、module_coverage 为 requires_installer_review，协议层空白，KMineMoss/MineMoss 仅在未注册清单中，属候选而非确认样式。

证据：E010, E012, E015

#### 路径：mine_native

- 状态：static_invoke_observed
- 变化：类数 205→206、外部调用边 47→50、Compose 方法保持 6，指纹 4509b5…→37a1bb…（E010）。
- 可能影响：新增的一个类与三条调用边可能落在「我的」页组件集合或入口卡片上，导致 MineComponentFilter 的选择器与快照扫描漏掉新条目，或 HostMineReadingCard 挂载点偏移；也可能仅为匿名类/合成类拆分。
- 验证：对两侧 mine_native 类集合做差集，取新增类的字段与注解（组件 id、序列化名），比照 MineComponentFilterFeatureInstaller 与 MineComponentSnapshot 的选择条件；真机进入「我的」页并导出快照，核对新条目是否出现在过滤列表与勾选面板中。
- 证据：E010, E012

#### 路径：mine_account_model

- 状态：static_invoke_observed
- 变化：两侧均为 136 类、0 Compose 方法、44 条外部调用边，仅指纹 0fbe04…→f57918…（E010）。
- 可能影响：规模与调用拓扑不变，倾向混淆改名、DEX 重排或编译常量变化，暂无可归因的账号模型结构改动；但字段类型/名称若被 R8 改写，按名反射的解析点仍可能失配。
- 验证：比对两侧 mine_account_model 中账号相关类的字段名与类型签名差异；核验模块中以字符串名反射账号字段的位置在 9.26.0 上是否仍能解析；真机确认 VIP/等级/登录态展示正常。
- 证据：E010

### F001：评论 Compose 净化桥以混淆私有字段形状为锚，9.26.0 指纹漂移下命中率未知
CommentComposePurifyBridge（E012）安装前置条件是 loader 能解析到 kntr.common.comment.card.model.comment.CommentModel；关注净化进一步要求 CommentUserInfoRendererModel 内部存在名为 a/b/c/d 四字段、全为非原始类型的装饰类并取其 b 槽为 Follow；快捷回复要求在 kntr.common.comment.card.store.CardStore 或 a..z 单字母类上找到单参数（参数为 CardReportAction 子类）的 void 方法，并按 toString 前缀 "Follow(mid="/"ClickCard(" 判定。这些锚点全部依赖混淆名、私有字段名与 toString 文本。9.26.0 的 comment_compose 类数/方法数小幅增加但指纹已变（E001），深挖取样（E011）只取到枚举与序列化壳类，未覆盖这些安装点语义，无法确认锚点是否仍成立。安装失败时 outcome() 返回 Skipped("missing-compose-structure") 且仅记日志，不回落 legacy 路径，用户侧表现为关注/投票装饰残留或点击卡片直接进详情页。
反例与替代解释：若反编译显示锚点类名与字段形状未变，则指纹漂移只是 DEX 重排/混淆序号变化，不构成适配风险；若日志显示 APPLIED 但视觉无变化，则问题在渲染层而非安装层；若锚点类已改名或字段数改变，则确认为真实结构变更。
建议：按类名重读 CommentModel、CommentUserInfoRendererModel 与 kntr.common.comment.card.store.*，确认四字段装饰类与 ClickCard/Follow 的 toString 前缀未变；真机在 Compose 评论区开启 vote/follow/quick_reply，检查三项运行时证据是否分别到达 OBSERVED 与 APPLIED。
证据：E001, E011, E012

### F002：动态 Opus 家族类数减少 46、调用边减少 3，族内取样显示为短名重排与合成类增删，需类名级差集确认
dynamic_opus 由基线 891 类/270 边降到 9.26.0 的 845 类/267 边，Compose 方法数保持 41，dynamic_legacy 与 dynamic_compose 计数完全未变（E002、E019）。深挖两侧各 5 个类样本（E020、E021）显示：OpusDetailAction 的子类型短名由 $s3、$t 重排为 $g、$t1；OpusDetailCardGoodsLinkSource 枚举字段与方法签名完全一致但 method_bodies_sha256 由 5a8a464c… 变为 a06c9ed3…（可来自常量池/序列化细节重排，不等于样式变化）；target 侧出现 kntr/app/following/opusDetail/ui 下合成 Kt 类与 UiOrientationConfig 注解实现类；基线样本中的 CompositeExternalInterceptor 协程类未在 target 取样中出现。因此类数下降首先可由 R8 短名重排、合成类增删与家族边界划分解释，既不能判定为新样式，也不能判定为 Opus 功能裁撤。样本每侧仅 5 类，不能外推至整族；Opus 数据入口是否经未登记协议（未登记清单含 OpusMoss、KOpusMoss、mall 侧 OpusMoss）承载，当前无消费者调用边的静态证据，属待验证推断。模块 DynamicPurifyPolicy 与 DynamicTabsFeatureInstaller 本轮未读，安装器是否依赖这些短名未知。
反例与替代解释：若差集类名仍位于 kntr/app/following/opusDetail 下且同名类仅方法体哈希变化，则为混淆重排而非迁移或裁撤；若差集类名确实出现在 legacy/compose 家族，则为家族归属迁移；若确有类被删除且无替代实现，才需评估 Opus 卡片是否降级渲染；只有真机网络侧出现未登记 Opus 协议承载数据时才成立协议覆盖缺口。
建议：导出两版本 opus 类名双向差集并在 9.26.0 全量索引中检索差集类名是否出现于 legacy/compose 或其原有包路径，同时按 method_bodies_sha256 统计同名类方法体变化比例，判定重排为主还是语义改写为主；再读取 DynamicPurifyPolicy 与 DynamicTabsFeatureInstaller 的定位条件，确认锚点是未混淆名/序列化 descriptor 还是易变短名；真机验证 Opus 卡片详情与动态页 Opus 项的净化是否生效。
证据：E002, E019, E020, E021

### F003：Kotlin MOSS 定义数与实际调用边严重不对称，且该不对称在基线与目标同值，属度量口径局限而非版本回归
comment_kotlin_moss 定义 130、实际调用边 25，comment_java_moss 50/50；dynamic_kotlin_moss 382/27，dynamic_java_moss 134/134（E001、E002、E018、E019）。该比例在 9.25.0 基线与 9.26.0 目标完全一致，说明它是协议扫描口径的固有特征（例如实现类被逐条登记为定义，而调用方经统一分发器、反射或落在采样窗口之外而未被计边），不是本次版本变化引入的退化，也不应作为 9.26.0 适配结论的依据。方法定义数与调用边数不是同一单位，禁止相除推导覆盖率；本发现同样不能反证模块 Hook 覆盖良好——只有真机网络侧观察到评论/动态数据经未登记协议（ReplyMoss/KReplyMoss、OpusMoss/KOpusMoss 等）承载时，才构成实际覆盖缺口。
反例与替代解释：若追溯发现 Kotlin 定义通过单一分发器或反射消费，不对称可解释且不构成缺口；若这些定义确无调用者，则属死代码而非覆盖漏洞；若真机观察到未登记协议承载评论/动态数据，才应认定为覆盖缺口并补登。
建议：对评论与动态各取 3 条 Kotlin MOSS 定义，沿调用边追溯消费者，确认是否存在单一分发入口或反射调用；真机分别抓一次评论列表加载与动态页刷新，记录实际承载数据请求的协议名并与已登记协议集合比对；在取得这些证据前，两页协议覆盖只能记为未知。
证据：E001, E002, E018, E019

### F004：home_new_frame 类数 +4、compose 方法 +1，HomeFrameTabLocator 对 HomeTabData/HomeTabItemData 形状的硬校验是否仍成立未验证
事实：home_new_frame 由 66 类/61 边增至 70 类/64 边，compose 方法 12→13，指纹 c5919b…→d23870…（E003）。E013 抽样的 5 个类全部隶属 tv.danmaku.bili.khome.vm.HomeFrameViewModel 的 dispatchAction SuspendLambda 与 special$$inlined$map 系列，属协程状态机/Flow 包装等编译期派生类；但抽样仅覆盖 70 类中的 5 个，不能代表整套实现，也不能据此判断新增 4 类是否触碰 HomeTabData/HomeTabItemData 的数据形状。模块侧 HomeFrameTabLocator 以未混淆锚点 HomeFrameViewModel → 序列化名 homeapi.frame.HomeTabData/HomeTabItemData → 元素名 tab/bottom 与反序列化构造器 (int, 元素类型…) 参数窗口逐类型比对，任一环节不符即整层失败且不安装（E017）；HomeFrameListHook 挂在全部构造器上按字段过滤并写回 FilteredTabList 以防止 copy() 覆盖，代价是宿主磁盘缓存写入过滤后版本（E016）。推断：协程派生类本身不改变数据形状，风险取决于 9.26.0 是否同时调整了元素序列或字段类型，静态预取未覆盖此项；可能后果为顶栏/底栏过滤与默认选中保护同时不安装，或完全无影响。
反例与替代解释：若两侧 SerialDescriptor 元素序列、item 字段类型与 default_selected 逐元素一致，则新增 4 类仅为协程/Flow 派生类，定位器不受影响，可推翻当前风险推断；若设备始终走旧框架（frameSwitch 为假），新框架路径不执行，本发现不适用；若数据形状确有差异但服务端配置未下发，真机仍可能不暴露问题。
建议：在平板 large/medium 档或开启 dd.use_new_home_frame 下启动主进程，读取模块状态键判断 top/bottom 过滤为成功还是 Failed(tab-data-shape/tab-item-*)，并记录 hookCount；用 JADX 对比两侧 HomeTabData/HomeTabItemData 的 SerialDescriptor 元素序列与反序列化构造器参数，逐元素核对 tab/bottom/default_selected。
证据：E003, E013, E016, E017

### F005：search_compose 是唯一 compose 方法与调用边同时下降的搜索路径，降幅是否触及模块 hook 目标未知
事实：search_compose 类数 1553 两侧相同，但 compose 方法 354→351、外部调用边 1117→1111（E004）。模块对搜索首页的过滤依赖 SearchSquareType/discover 投递边界的类型化签名，且对候选做 singleOrNull 唯一化，多于一个就 ambiguous 跳过；同时要求 delivery 的接收方法参数为 List<SearchSquareType>、refresh 为 List<Guess>、缓存字段带 NegativeFeedback 与 3/5 参构造器（E015），装好后还有写后回读校验（E014）。推断：若减少的 3 个可组合函数属于搜索首页 discover 分区或搜索结果页样式载体，模块仍可能安装成功但对新样式不生效，因为过滤对象是数据层而非 UI 层，静默无效果。
反例与替代解释：若该方法数下降由 R8 内联/合并同类可组合函数或编译器版本差异造成（指纹变化仅反映重排），且 hook 目标签名全部仍可解析、真机 APPLIED 正常，则可推翻“样式载体被移除”的解释；需以 JADX 中方法是否真正缺失为准，而非仅凭计数。
建议：取得 9.26.0 中减少的三个 compose 方法签名并与模块所有 hook 目标求交；真机分别进入 Compose 搜索首页与搜索结果页，观察 search_home_recommend_hidden 在 OBSERVED/APPLIED 阶段是否上报、回读是否一致，以及日志中是否出现 ambiguous-search-home-boundary。
证据：E004, E014, E015

### F006：搜索协议 Java/Kotlin MOSS 两侧定义与调用边完全一致，但 Kotlin Moss 52 定义仅 18 条调用边，未归类消费者风险保留
事实：search_java_moss 定义 24、实际调用边 23，search_kotlin_moss 定义 52、实际调用边 18，两侧完全相同（E004），说明本版升级未改变已登记的搜索 Moss 协议结构。推断：定义数与调用边数单位不同、无法相除，52 定义对 18 边意味着大量定义在静态图中没有可直接解析的调用者，可能来自反射/生成代码或接口分发，静态不可判。预取的 unregistered_protocols 列表中含大量 SearchMoss/KSearchMoss 变体与广播消息 SearchMoss，均未登记，说明搜索相关协议消费者并未被现有登记穷尽。
反例与替代解释：若 18 条调用边之外的定义全部为纯数据/空实现或在其他进程加载，则未观测边不代表搜索路径有消费者，可将本项降为信息项；但需以协议实现类的调用方抽样证据推翻。
建议：把未登记的 SearchMoss/KSearchMoss 广播与接口协议按消费者数量排序，优先补登与搜索首页/结果页相关的项；在真机抓取搜索请求以确认实际调用的协议服务，而非以定义数推断覆盖。
证据：E004

### F007：detail_theseus_united 存在类与调用边增量（+2 类/+20 边），是否影响 United 净化落点为未解候选
E005 事实：目标 9.26.0 的 detail_theseus_united 相比基线 9.25.0 类数 3785→3787（+2）、外部调用边 3620→3640（+20）、Compose 方法 62 持平，指纹 89a1115c…→de600423…。这是 detail 页唯一计数本身也变化的路径，区别于 detail_theseus_ugc（1592/22/495 两侧一致、仅指纹变）与 detail_legacy（两侧 absent、空指纹一致）。推断（未确认）：增量可能包含新的 United 呈现/模块层，也可能是编译器拆出的内部类、suspend lambda 或重复包装层。边界：E005 每家族仅 2 个类样本，新增类的归属、方法体语义均不可见；本轮未读 DetailUnitedModulePurifyFeatureInstaller/Policy 与 DetailUnitedPresentationPurifyFeatureInstaller/Policy 的定位条件，因此“净化落点集合改变”只是候选假设，不是事实。运行启用与安装器覆盖仍为 unknown/requires_installer_review，complete_coverage=false。
反例与替代解释：若类级差集显示新增 2 类全部是编译器生成的内部类/lambda 且 20 条边均为其 invoke/create 链，则本项可降级为编译噪声，视为无样式变化；若 ugc 与 united 的指纹变化经方法体哈希比对均只反映混淆改名/DEX 重排，也同样降级。可推翻证据：类级差集为空或仅名字变化、方法体哈希一致、真机安装器 complete=true 且命中数不变。
建议：下一步做类级差集：导出 9.25.0 与 9.26.0 该家族的类名+方法体哈希集合差，列出新增 2 类与其 20 条新增边的来源/目标方法描述符；对非 lambda/非内部类的新增类用 decompile_class 读语义并映射到 United 模块序列化元素；再读 DetailUnitedModulePurifyPolicy 与 DetailUnitedPresentationPurifyPolicy 的定位条件，逐项对照 9.26 结构（按文件哈希追溯，working_tree_dirty=true 不清理工作树）；真机在 United 详情页对比净化前后条目数并抓安装器命中计数与 complete 标志。
证据：E005, E000

### F008：PGC 新旧两栈指纹同时变化、theseus +30 类：结构漂移候选，弹窗定位命中与呈现层覆盖仍未知
E006 事实：目标侧 pgc_legacy 与 pgc_theseus 均为 static_invoke_observed，且指纹均与基线不同——legacy f155e1…→305b5d…（类 215 持平、Compose 0、边 251→253），theseus 3c2dd6…→cfaece…（类 1579→1609、Compose 70 持平、边 733→735）。旧原生 PGC 路径仍静态存在，说明两栈并存前提未被推翻；theseus +30 类为本页最大增量，但可能只是 Compose/lambda/协程派生类，不能判为新样式。协议侧 pgc_player_moss（12/3）与 pgc_view_moss（14/7）两侧一致，协议面无漂移；但 3/12、7/14 只是每协议最多 4 个调用方样本，不能当覆盖率，也不能反推“消费者很少”。未知：本轮 E006 未包含 PgcAutoActivityPopupLocator.kt 与 PgcAutoActivityPopupFeatureInstaller.kt 的源码内容，其定位依据与兜底路径未被读取，因此“在 215/1609 类结构下能否命中”为未知，而非已确认受影响；两栈切换条件（屏幕档位 large/medium、服务端开关、SP 键）静态不可见；runtime_enabled=unknown、module_coverage=requires_installer_review。
反例与替代解释：若差集显示 theseus 新增类全部为编译器拆出的内部类/lambda 且 legacy 的 +2 边落在非 PGC 弹窗链路，则 PGC 页可视为无实质结构变化，本项降级；若真机上新旧入口共用同一定位器且弹窗日志显示命中、净化条目数一致，则模块影响推断被推翻。可推翻证据：方法体哈希一致的差集结果、真机定位成功且 complete=true 的安装日志。
建议：先对两条路径分别做类+方法体哈希级差集，把 theseus 新增 30 类按外层宿主归类并剔除编译器内部类/lambda，剩余类逐个 decompile_class 读语义；对 legacy 新增 2 条边定位来源类与方法。随后用 module_source 补读 PgcAutoActivityPopupLocator.kt 与 PgcAutoActivityPopupFeatureInstaller.kt（按文件哈希追溯），核对其定位锚点是否仍存在于 9.26 结构、是否有定位失败兜底。真机侧分别在旧原生与 Theseus PGC 入口记录弹窗定位成功/失败日志、呈现层净化结果，并记录切换条件（档位、服务端开关、SP 键）。
证据：E006, E000

### F009：danmaku_kotlin 类数/调用边/Compose 方法同向扩增，新增入口是否被净化策略覆盖未验证
事实：danmaku_kotlin 由 119 类/114 边/2 Compose 方法增至 131 类/120 边/3 Compose 方法，指纹 a2cef586…→7e889daa…，属同向扩展而非纯重排；同页 danmaku_legacy 两侧均为 0 类/0 边/空集哈希（absent）；danmaku_java_moss（22 定义/20 边）与 danmaku_kotlin_moss（46 定义/14 边）两侧一致，协议定义面未变。推断：变化落在 Kotlin/Compose 客户端侧而非 MOSS 协议层，新增 Compose 方法可能对应一条渲染或交互路径，也可能只是辅助/合成产物；新增 12 类中可能含 lambda、重复包装层或 DEX 重排派生类，静态不能等同于 12 个新弹幕样式。可能受影响功能：若净化策略按旧类名或旧视图层级注册回调，新增路径可能不被覆盖；但本单元未读取 DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy，该覆盖缺口只是待查假设，不能断言会漏过滤。同时 danmaku_legacy 为 absent 只说明该登记家族未被识别，旧原生弹幕实现也可能由未登记家族或扫描范围外承载，故“兜底失效”同样未被证实。等级维持 candidate：Runtime/安装器覆盖均 unknown。
反例与替代解释：若新增类的 method_bodies_sha256 与基线类一一对应（仅改名/DEX 重排），或新增类为 lambda/合成包装且不被弹幕数据源调用，则扩增不构成新入口；若 DanmakuPurifyPolicy 已按接口或结构锚点注册兜底，则绕过推断被推翻；若 DanmakuPurifyFeatureInstaller 引用的宿主类在 9.26.0 dex 中仍存在，则 legacy absent 应归为家族分类/扫描范围问题而非宿主缺失。
建议：先对 danmaku_kotlin 做 9.25.0↔9.26.0 类级双向差集，列出新增 12 类，筛出带 Compose 签名者并追溯其调用方是否读取弹幕数据源；再用 JADX 读新 Compose 方法语义，排除 lambda/合成类。随后读取 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy，按源码文件哈希追溯其注册类名与是否存在结构锚点兜底，与差集结果逐项对照。最后按类名在 9.26.0 dex 中检索模块引用的旧原生弹幕类，区分分类/扫描范围问题与真实缺失，并在真机上按普通/宽屏两档、净化开关开闭各测一次记录漏过滤与重复过滤样本。
证据：E008

### F010：player 两族指纹变化而计数近持平，变化性质（重排 vs 语义改动）静态未定
事实：player_kotlin 两侧均为 362 类/462 外部调用边/0 Compose 方法，仅聚合指纹 f6830eb9…→5ecc144a…；player_java 由 858 类/3119 边变为 859 类/3120 边，指纹 fdcf2b46…→a92ed29f…；player_java_moss（18 定义/2 边）与 player_kotlin_moss（34 定义/3 边）两侧一致；两族 runtime_enabled 与 module_coverage 均为 unknown / requires_installer_review。推断：Kotlin 侧“计数一致、哈希变”最符合混淆改名、DEX 重排或常量池/编译器差异，按审计口径不构成新播放器样式的证据；Java 侧 +1 类 +1 边为同向小幅变化，可能是新增辅助类，也可能是新增调用点，静态未定位到具体类与方法。可能受影响功能：若某 Player*Locator 依赖硬编码混淆名或旧方法签名，改名类可能导致落点缺失（install 结果 Skipped/partial）；若纯重排则无影响。不确定点：本单元未读取 PlayerSpeedLocator/PlayerBufferLocator/SponsorPlayerLocator/PlayerPopupPromotionLocator 任何源码，也未做 method_bodies_sha256 一一映射，“定位失效”只是待查假设，不能作为结论；计数单位不同，不可相除推导覆盖率。
反例与替代解释：若方法体哈希一一对应且仅类名变化，则本项应改判为混淆/重排、不构成适配风险；若 Locator 全部按结构（泛型、字符串常量、序列化名）定位且 install 日志显示 Installed，则定位失效推断被推翻。反之若出现方法签名/参数类型变化且 Locator 依赖旧签名，则升级为高优先级候选。
建议：对两族分别做 9.25.0↔9.26.0 类级双向差集，标注新增/消失类及其调用方；对 player_kotlin 用 method_bodies_sha256 逐类映射，统计方法体变化比例并判断是否仅类名变化；对 player_java 新增的 1 类与 1 条调用边回溯实例化者与目标方法。随后读取四个 Locator 源码判断定位依据是结构锚点还是混淆短名。最后在真机以 Xposed 日志抓取各 player feature 的 install 结果（Installed/Skipped/partial）与 Hook 命中计数，避免仅凭计数或指纹下结论。
证据：E007

### F011：story_native 两侧规模一致、仅少一条外部调用边：单点变化候选，定位器命中未验证
事实：9.26.0 与 9.25.0 的 story_native 同为 2065 类、39 个 Compose 方法，外部调用边 2212→2211，指纹由 936f91…变为 4495bc…（E009）；story_kotlin 两侧均为 0 类 0 边、指纹同为 4f53cda1… 空集合哈希（E009）。推断：类与方法计数不变，唯一量化差异是一条外部调用边，可能是某消费点被内联/合并/删除，也可能是 DEX 重排、常量池或混淆改名导致的指纹漂移；hash 变化本身不构成新样式证据。限制：预取为每家族两类样本摘录，未逐类比对方法体，无法定位消失边的声明类与调用者；故事侧 installer（StoryActionIconsFeatureInstaller/StoryPurifyFeatureInstaller/PlayerStoryFreeDataPromotionAccess）与定位器源码本轮未读，其锚点类型（未混淆名或协议 identity）未知；runtime_enabled=unknown、module_coverage=requires_installer_review；story_kotlin 的 absent 只表示该家族划分下无独立实现被识别，不代表 Kotlin 侧功能消失。
反例与替代解释：若方法体比对显示两侧完全一致（差异仅来自常量池/DEX 顺序），则推翻“单点结构变化”推断，本项降为噪声；若消失边对应方法在 9.26.0 仍存在且被其它方法调用，则视为调用内联而非功能移除；若 installer 探测全部命中，则故事注入点结构上仍可用，但运行时是否触发仍需真机日志。
建议：对两侧 story_native 做同签名方法体 sha256 差异比对，输出消失边所属方法与调用者；补读故事相关 installer/policy 源码确认其定位锚点，再用这些确切类名/方法名在 9.26.0 类加载器上做 exact 探测并记录命中与缺失；真机打开竖屏故事页验证动作图标与净化入口。
证据：E009

### F012：mine 两路径指纹均变：mine_native 多 1 类 3 边，mine_account_model 规模不变
事实：mine_native 由 205 类/47 边升至 206 类/50 边、Compose 方法保持 6，指纹 4509b5…→37a1bb…（E010）；mine_account_model 保持 136 类/0 Compose 方法/44 边不变，仅指纹 0fbe04…→f57918…（E010）。推断：mine_native 的 +1 类 +3 边是可量化差异，新增类可能是「我的」页组件条目或卡片类型并带来新渲染/扫描调用点，也可能是 Compose 合成 lambda、协程派生类或匿名类拆分，静态计数无法区分；mine_account_model 规模与调用拓扑完全一致，更符合混淆改名、DEX 重排或常量池变化。限制：mine 侧 MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller 与快照查询桥（Store/HostBridge/QueryClient/QueryContract）源码本轮未读，组件过滤与快照选择条件、账号字段反射方式均未知；mine 协议条目为空，KMineMoss/MineMoss 仅在未注册清单中属候选；两侧 runtime_enabled=unknown、module_coverage=requires_installer_review，无真机快照或安装日志。
反例与替代解释：若差集显示新增类为合成/匿名类且过滤条件未引用它，则推翻“组件过滤漏项”推断，降为混淆噪声；若快照中已含新条目且可取消勾选，则该影响不成立；若 mine_account_model 字段签名两侧一致，则视为纯改名；若比对发现字段类型替换，则规模不变也可能造成解析失配，需按失配方向补证。
建议：对两侧 mine_native 类集合求差集，用 JADX 读新增类的字段与注解（组件 id、序列化名、是否为合成类），再补读 MineComponentFilterFeatureInstaller 与 MineComponentSnapshot 的选择条件逐项对照；比对 mine_account_model 两侧字段名与类型签名，核验模块中按名/按类型反射的账号字段在 9.26.0 是否可解析；真机进入「我的」页导出组件快照，确认新条目是否出现在过滤结果与勾选面板、VIP/等级/登录态展示正常，并记录各 feature 的 Installed/Skipped 日志。
证据：E010

## 重点项独立复核

同一模型以独立上下文复核；不代表人工审查或真机验收。

### 复核页面：comment
复核 comment 页（target E001/E018，深挖 E011/E012）。五条登记路径仍全部为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，complete_coverage=false。相对基线：legacy_v2 495 类/730 边、native_legacy 46/128、native_next 4/13、native_exp3 11/18 逐一持平，仅指纹变化；compose 由 2192/187/1115 增至 2206/189/1125，为唯一量化增量。需强调这些计数是家族归属统计，不等于样式启用；指纹变化可由混淆改名、DEX 重排、Compose 编译器产物变化解释，静态不可区分。协议侧 comment_java_moss 50/50，comment_kotlin_moss 130 定义仅 25 条调用边，二者单位不同不可相除推导覆盖率；未登记协议清单中仍含 ReplyMoss/KReplyMoss 等多份评论相关协议，跨家族消费者未见静态证据。模块侧 E012 确认 CommentComposePurifyBridge 以 kntr.common.comment.card.model.comment.CommentModel 类存在为前提，vote/follow/quickReply 分别依赖 CommentVoteRenderer + CommentElementType 枚举 VOTE、a/b/c/d 四字段装饰类（b 槽为 Follow）、CardReportAction 子类单参 void 方法与 toString 前缀判定；未见回退到 legacy 或原生路径的分支。E011 取样只返回 CardReportAction$CommentCardAllClick$Pos 枚举与 CommentPublisherVertexContext 外壳类，未覆盖安装点语义，因此 9.26.0 锚点是否成立仍未知。结论：维持全部路径原状态，不宣称适配。
证据：E001, E018, E011, E012

### 复核页面：dynamic
复核 dynamic 页（target E002/E019，深挖 E020/E021）。三条路径同为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review。dynamic_legacy（2012 类/53 Compose 方法/1440 边）与 dynamic_compose（907/133/450）计数与基线完全一致、仅指纹变化；dynamic_opus 由 891 类/270 边降为 845 类/267 边，Compose 方法数维持 41。深挖 opus 取样（E020 target、E021 baseline）表明：OpusDetailAction 子类型短名重排（基线 $s3、$t → target $g、$t1），OpusDetailCardGoodsLinkSource 枚举结构与签名不变但 method_bodies_sha256 由 5a8a464c… 变为 a06c9ed3…，target 侧新增 kntr/app/following/opusDetail/ui 下合成 Kt 类与 UiOrientationConfig 注解实现类，基线样本中的 CompositeExternalInterceptor 协程类未在 target 取样中出现。这说明 -46 类完全可能来自 R8 短名重排与合成类增删，而非 Opus 呈现层被裁撤；但取样每侧仅 5 类，不能外推为全族结论，也未见 OpusMoss/KOpusMoss 等未登记协议的消费者静态证据。dynamic_java_moss 134/134、dynamic_kotlin_moss 382/27 的不对称同评论页一样不能换算覆盖率。本页模块源码（DynamicPurifyPolicy、DynamicTabsFeatureInstaller）本轮未读取，安装器覆盖未知。维持三路径原状态。
证据：E002, E019, E020, E021

### 复核页面：home
首页两条登记路径在本版仍为静态存在、运行未知：status 逐字维持 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，complete_coverage=false。复核 E003：home_legacy 438→446 类、compose 方法 70 不变、外部调用边 304→306，指纹 49a126…→6073d9…；home_new_frame 66→70 类、compose 12→13、边 61→64，指纹 c5919b…→d23870…。两路径均为小幅计数增长而非消失，结合“混淆改名/DEX 重排亦会改变指纹”的既有局限，不能判定出现新样式，也不能判定旧路径失效。E013 的 5 个抽样类全部是 tv.danmaku.bili.khome.vm.HomeFrameViewModel 的 dispatchAction SuspendLambda 与 special$$inlined$map 协程/Flow 派生类，属编译期产物、不涉及数据形状，但仅覆盖 70 类中的 5 个，不能代表整套实现，也无法判断 +4 类去向。模块侧 E017 显示 HomeFrameTabLocator 走未混淆锚点 HomeFrameViewModel → 序列化名 homeapi.frame.HomeTabData/HomeTabItemData → 元素名 tab/bottom 与反序列化构造器 (int, 元素类型…) 参数窗口逐类型比对，任一不符即整层失败不安装；E016 显示 HomeFrameListHook 挂在全部构造器上、以 ThreadLocal 深度计数只在最外层处理，过滤结果装 FilteredTabList 防 copy() 覆盖，并明确代价是宿主磁盘缓存写入过滤后版本。宿主数据形状在 9.26.0 是否变化现有证据未覆盖，属必须补证的未知。按 E017 注释，旧/新框架由 MainActivityV2 按 frameSwitch（屏幕档位 large/medium、dd.use_new_home_frame、SP test 开关）二选一，两路径在真机为并存栈，服务端开关造成、无结构变化的视觉变体静态不可见。E016/E017 源码快照 working_tree_dirty=true，结论按文件哈希（947bf3f7…/474ba2f5…）追溯，不代表已安装模块行为。
证据：E003, E013, E016, E017

### 复核页面：search
搜索两条登记路径同样维持 static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review，complete_coverage=false。复核 E004：search_native 类数 1138 与 compose 方法 1 两侧相同，仅外部调用边 4119→4141、指纹 bece71…→a28d28…；search_compose 类数 1553 不变，compose 方法 354→351、调用边 1117→1111，指纹 ee2631…→f9586a…，是唯一方法数下降的路径，但减少不等于页面功能消失，需区分合并内联与真实移除。协议记账 search_java_moss（24 定义/23 边）与 search_kotlin_moss（52 定义/18 边）两侧完全一致，说明已登记搜索协议结构本版无变化；但二者在静态矩阵中不是路径，定义数与调用边数单位不同不可相除，Kotlin 侧 52 定义对应 18 条实际边意味着多数定义在静态图中无可解析调用者，预取 unregistered_protocols 中另有多个 SearchMoss/KSearchMoss 变体与广播 SearchMoss 未登记，消费者未被穷尽，运行期是否启用为未知。模块侧 E015 显示 SearchHomeRecommendLocator 只依赖未混淆锚点 com.bilibili.search2.api.SearchSquareType、SearchReferral$Guess、discover 包 a–z 根类加 SearchDiscoverViewModel 与 36 个嵌套后缀、以及 getHistoryList/List<SearchSquareType> 泛型签名，全部用 singleOrNull 唯一化，并自述代价为约 700 次类加载探测；E014 显示安装器仅在主进程启用，分母按实际存在的 delivery/cache/refresh/state 落点计算，注册失败记日志，候选多于一个报 ambiguous 而跳过。默认词清理、搜索净化与搜索结果页属相互独立的安装点，不能由本页路径状态外推。E014/E015 源码快照 working_tree_dirty=true，结论按文件哈希（fad6dad4…/1c569369…）追溯。
证据：E004, E014, E015

### 复核页面：detail
复核 E005（目标/基线，detail 三路径+两协议，样本为上界摘录：每家族 2 类、每协议 4 调用方，runtime unknown）：detail_legacy 两侧均为 classes=0/compose=0/edges=0、指纹同为 4f53cd…，status 只能写 absent，不能推断旧原生详情已下线，本轮也没有读到任何 detail_legacy 家族样本或详情页承载栈的实际类，故“是否存在、何时切换”为未知。detail_theseus_ugc 两侧 1592 类/22 Compose/495 边逐项一致但指纹 26e202…→beb892…，按约束优先解释为混淆改名/DEX 重排/编译变化，不是新样式证据，需要类名+方法体哈希差集才能定性。detail_theseus_united 3785→3787 类、3620→3640 边、Compose 62 持平、指纹 89a111…→de6004…，是本页唯一双向计数增量，但 E005 的类样本只给 2 个，无法看出新增类归属，且未读 DetailUnited*Policy 的定位条件，故只能作为候选而非确认漂移。协议侧 detail_java_moss 36/32 与 detail_kotlin_moss 88/38 两侧一致，说明协议面无结构漂移；定义数与边数不可相除作为覆盖率，跨家族消费者未验证。E012 只覆盖 comment_compose 的 CommentComposePurifyBridge（哈希 6ab7905a…），与本页路径无直接对应，本页不宜用它支撑 detail 结论。两路径 runtime_enabled=unknown、module_coverage=requires_installer_review、complete_coverage=false，维持 static_invoke_observed，不宣称适配通过。E011/E013–E017 属于 comment/home/search 证据，不能外推到 detail。
证据：E005, E000

### 复核页面：pgc
复核 E006（目标/基线，pgc 两路径+两协议，每家族 2 类、每协议 4 调用方样本，runtime unknown）：pgc_legacy 两侧 215 类、0 Compose 持平，边 251→253（+2），指纹 f155e1…→305b5d…，静态证据支持“旧原生 PGC 栈在 9.26 仍存在、新旧并存前提未变”，但 +2 边可能来自编译差异，需边级差集才能定性。pgc_theseus 类 1579→1609（+30）、Compose 70 持平、边 733→735、指纹 3c2dd6…→cfaece…，+30 类为本页最大增量，但样本仅 2 类，无法判断是新增 Compose 层级、协程/lambda 拆分类还是真实呈现层，属待补证而非已确认。协议侧 pgc_player_moss 12/3 与 pgc_view_moss 14/7 两侧一致，说明协议面无漂移；3/12、7/14 只是有限调用方样本，不能当覆盖率，也未验证跨家族共享消费者与运行期启用。E006 中不含 PgcAutoActivityPopupLocator/Installer 相关源码，本轮草稿与复核均未读到其定位条件，故其能否在 215/1609 类结构下命中为未知，需要 module_source 补读。两路径 runtime_enabled=unknown、module_coverage=requires_installer_review、complete_coverage=false，新版并存栈切换条件（屏幕档位 large/medium、服务端开关、SP 键）静态不可见，维持 static_invoke_observed，不宣称适配通过。
证据：E006, E000

### 复核页面：player
复核 E007 重新取证：player_java 目标 859 类/3120 边/指纹 a92ed29f…，基线 858 类/3119 边/指纹 fdcf2b46…；player_kotlin 两侧同为 362 类/462 边/0 Compose 方法，仅指纹 f6830eb9…→5ecc144a…；两类 MOSS 协议（18 定义/2 边、34 定义/3 边）两侧一致，runtime_enabled 均 unknown、module_coverage 均 requires_installer_review。草稿页评估与静态矩阵一致：Java 侧 +1 类 +1 边属同向小幅变化，Kotlin 侧“计数一致、哈希变”只能列为混淆改名/DEX 重排/常量池次序的候选解释，不可判为新播放器样式，也不可判为失效。计数单位不可互推覆盖率，1 条边的归属与语义静态未解析到具体方法。模块侧本单元未读取任何 Player*Locator 或 feature installer 源码，故无法就具体解析点给出命中结论，installer 覆盖必须待安装器日志。结论维持 static_invoke_observed，运行时与安装器验证均缺失，不得宣称适配通过。
证据：E007

### 复核页面：danmaku
复核 E008 重新取证：danmaku_legacy 两侧均为 0 类/0 边且指纹同为空集哈希 4f53cda1…，evidence=absent；danmaku_kotlin 由 119 类/114 边/2 Compose 方法（a2cef586…）变为 131 类/120 边/3 Compose 方法（7e889daa…）；danmaku_java_moss（22/20）与 danmaku_kotlin_moss（46/14）两侧一致，runtime 全 unknown。按审计口径 absent 只表示该登记家族在本次扫描范围内未被识别，不等于弹幕功能消失或旧原生实现被移除，可能由未登记家族承载或落在扫描范围外，草稿对此边界说明正确。danmaku_kotlin 的类数、边数、Compose 方法数同向增加，是比纯哈希变化更强的扩增信号，但新增 12 类中可能含 lambda、合成类或重复包装层，静态不能等同于 12 个新样式；新增 Compose 方法是否承载渲染/交互入口、是否被净化策略覆盖均未验证。DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 源码本单元未读取，安装器覆盖与服务端 A/B 分叉均未知，结论保持 install 与真机验证必需。
证据：E008

### 复核页面：story
复核 E009：story 页登记路径面只有 story_native 与 story_kotlin 两条。story_native 目标 2065 类、39 个 Compose 方法、2211 外部调用边，基线 2065/39/2212，指纹 936f91…→4495bc…，两侧规模一致、仅少一条调用边；路径状态维持 static_invoke_observed，runtime_enabled 与 module_coverage 仍为 unknown / requires_installer_review。story_kotlin 两侧均为 0 类 0 边、指纹同为 4f53cda1… 空集合哈希，按登记口径为 absent；absent 只说明该家族划分下无独立实现被识别，不是 Kotlin 侧故事功能消失的证据。草稿把 E017（HomeFrameTabLocator，属首页新框架顶栏/底栏定位）当作故事定位器的锚点依据，属归属错误：E017 未被读取为 StoryActionIconsPolicy/StoryPurifyFeatureInstaller/DynamicPurify 相关定位器，故事侧定位器源码本轮未读，故“按未混淆锚点定位”的推断应降级为未知。E016（HomeFrameListHook）同样只涉新首页 HomeTabData，不能用于故事页结论。协议层两侧为空，仅在未注册清单中出现 StoryMoss/KStoryMoss/OpusMoss 等候选，不能算已确认样式。综合状态 installer_and_runtime_validation_required 未变，不得宣称适配。
证据：E009

### 复核页面：mine
复核 E010：mine 页两条路径。mine_native 目标 206 类、6 Compose 方法、50 外部调用边，基线 205/6/47，类 +1、边 +3，指纹 4509b5f2…→37a1bba2…，可量化结构变化确实存在，但新增项可能是组件条目/卡片类型，也可能是 Compose 合成 lambda、协程派生类或匿名类拆分，静态计数无法区分，故只能作为候选并需运行验证。mine_account_model 两侧 136 类、0 Compose 方法、44 边完全一致，仅指纹 0fbe047e…→f5791846…，最符合混淆改名/DEX 重排，不能说明账号模型或协议变化。两侧 runtime_enabled unknown、module_coverage requires_installer_review，协议为空，KMineMoss/MineMoss 仅在未注册清单中属候选。草稿引用的 E012（CommentComposePurifyBridge）与 E015（SearchHomeRecommendLocator）分属评论与搜索，不能作为“MineComponentFilter/快照查询以存在落点为分母”或“账号字段按短名反射”的证据，相关口径本轮未读源码，应作为缺口保留；MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller 及快照桥均为未读。综合状态保持 installer_and_runtime_validation_required。
证据：E010

- F001 / retained：E012 逐段证实：CommentComposePurifyBridge.install 以 CommentModel 类存在为前置（缺失即返回 emptyMap），vote 分支依赖 CommentVoteRenderer 中返回 void 且参数含 Composer 的方法与 CommentElementType 枚举含 VOTE，follow 分支依赖四字段装饰构造器，quickReply 分支依赖 CardReportAction 子类单参方法与 toString 前缀，全部为混淆名/私有字段形状/文本锚点；未见回落到 legacy 或原生路径的分支。E001/E018 显示 comment_compose 指纹已变、类数 +14、Compose 方法 +2，E011 取样仅覆盖枚举与外壳类，未触及安装点类，故锚点在 9.26.0 是否成立无法静态确认。等级 candidate 恰当：未过度断言失效，也未宣称生效。（E001, E018, E011, E012）
- F002 / revised：E002/E019 的 -46 类/-3 边数字成立，但草稿遗漏了族内取样可解释的重排证据。深挖 E020/E021 显示 OpusDetailAction 子类型短名由 $s3/$t 变为 $g/$t1，OpusDetailCardGoodsLinkSource 结构不变而 method_bodies_sha256 改变，target 侧新增 opusDetail/ui 合成 Kt 类与 UiOrientationConfig 注解实现类；草稿“迁移/合并/裁撤”三分法需补入“短名重排与合成类增删”这一更贴近证据的解释，并把“多份未登记 Opus MOSS 已形成数据入口风险”降为待验证推断（未登记清单只证明协议名存在，无消费者调用边证据）。（E002, E019, E020, E021）
- F003 / revised：E001/E002/E018/E019 确证 Kotlin MOSS 定义数与实际调用边数不对称（评论 130/25、动态 382/27），Java 侧 50/50、134/134 基本被调用边命中，且该不对称在基线与目标完全同值——草稿未指出这一点，易被误读为 9.26.0 新引入退化。同时草稿在该发现中混用两页数据却只挂在 dynamic 页，需明确观察范围并保留 needs_runtime 等级。（E001, E002, E018, E019）
- F004 / revised：结论方向成立，但原表述把 E013 的 5 个抽样类当作新增类性质依据，且“形状校验可能整层失败”与事实粘连过近。fresh_refresh E003 确认 home_new_frame 66→70 类、compose 12→13、边 61→64；E013 抽样类全为 HomeFrameViewModel 的 SuspendLambda 与 special$$inlined$map 派生类，属编译期产物，不能证明也不排除数据形状改变；E017/E016 显示形状校验为硬失败、失败即不安装。故鲁棒化并明确抽样边界，保留 needs_runtime。（E003, E013, E016, E017）
- F005 / retained：E004 复核确认 search_compose 类数 1553 不变而 compose 方法 354→351、外部调用边 1117→1111，为搜索侧唯一方法数下降路径；E014 表明过滤作用在 discover 投递/缓存/刷新数据边界并带写后回读，E015 表明候选唯一化后 ambiguous 即跳过。原分析已明确减少不等于功能消失、需区分 R8 内联与真实移除，并给出可执行差集与真机验证，level=candidate 合适。（E004, E014, E015）
- F006 / retained：E004 复核确认 search_java_moss 24 定义/23 边、search_kotlin_moss 52 定义/18 边两侧完全一致；草稿已声明定义数与调用边数单位不同不可相除、未观测边可能来自反射或接口分发、静态不可判，并引用预取 unregistered_protocols 中未登记的 SearchMoss/KSearchMoss 变体作为消费者未穷尽依据，未把低调用边误判为失效，level=static_evidence 与证据强度匹配。（E004）
- F007 / revised：E005 支持“detail_theseus_united 计数与指纹均变化”（3785→3787 类、3620→3640 边、Compose 62 持平、指纹 89a111→de6004），候选级定位成立；但草稿把“可能含新模块呈现层”说得偏近结论，且未强调 E005 只给每家族 2 个类样本、新增 2 类归属无法从样本判定，也未读到 DetailUnited*Policy 定位条件。修订收紧为结构漂移候选+待真机/差集验证，并保留 alternatives 中的反例。（E005, E000）
- F008 / revised：E006 支持两路径指纹均变化与 theseus +30 类/+2 边、legacy +2 边、Compose 方法持平的事实，needs_runtime 分级合理；但草稿中“弹窗定位与呈现层疑似需复核”在标题里暗示了未验证的因果，且未说明 E006 不含 PgcAutoActivityPopupLocator/Installer 源码（该源码本轮并未读到）、以及两协议低调用边仅代表有限样本。修订为以静态结构漂移为主、弹窗命中为明确未知。（E006, E000）
- F009 / revised：E008 支持事实部分：danmaku_kotlin 119→131 类、114→120 边、2→3 Compose 方法、指纹 a2cef586…→7e889daa…，danmaku_legacy 两侧为 absent，两组 MOSS 协议计数不变。但草稿把“新增入口可能绕过净化、legacy 兜底可能失效”说得接近既定，而本单元未读取 DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 任何一行源码，也未做类级差集，属于未读源码的覆盖推断；同时未把“未登记家族承载或扫描范围外”这一替代解释写入影响段。故修订为候选：保留计数扩增事实与需补证方向，弱化绕过断言，补入扫描边界替代解释，并按未读源码与未做差集的事实把等级保留在 candidate。（E008）
- F010 / revised：E007 支持两侧计数与指纹数据，且草稿“先排除混淆/重排再判定风险”的方法论正确；但草稿把 player_java 的 +1 类与 Kotlin 侧哈希变化一并放进同一风险叙事，而两者证据强度不同（Java 侧是同向计数变化，Kotlin 侧是零计数差），且未读取任何 Locator 源码。修订为把断言收敛到“变化性质未定”，明确未读 Locator、未做方法体哈希映射，并把等级调整为 candidate（草稿的 needs_runtime 暗示已有语义变化待运行验证，当前证据只支持“性质未知”，运行验证是并列条件而非唯一缺口）。（E007）
- F011 / revised：E009 支持事实部分：story_native 两侧同为 2065 类、39 Compose 方法，外部调用边 2212→2211，指纹 936f91…→4495bc…，story_kotlin 两侧为空集合哈希。但草稿以 E017（HomeFrameTabLocator）论证“故事定位器依赖未混淆协议锚点”，属证据归属错误：E017 是首页 khome 顶栏/底栏定位器，不是故事页定位器；故事相关 installer/policy 本轮未读源码，该推断无依据，已删除并把故事定位策略改为未读未知。story_kotlin 自证 absent 部分保留。等级由 candidate 降为 static_evidence，仅陈述计数与指纹事实，结构含义仍待方法体差异比对。（E009）
- F012 / revised：E010 支持事实：mine_native 205/6/47→206/6/50，mine_account_model 两侧 136 类/0 Compose 方法/44 边不变而指纹变化。但草稿用 E012（CommentComposePurifyBridge）与 E015（SearchHomeRecommendLocator）支撑“组件过滤器以存在落点为分母”“账号定位器按短名反射”两条推断，二者分别属于评论区与搜索首页，与 mine 页无关，属跨页证据误引；MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller、快照桥源码与 mine 协议消费者均未读，相关机制改写为未知并保留为补证任务。新增类性质（组件条目/合成类）也无法从计数判定，故“很可能是组件条目”的断言弱化为候选。等级保留 needs_runtime。（E010）

### 尚未解决的证据缺口

- [1] 未做类名级/方法体哈希级双向差集：comment_legacy_v2、comment_native_legacy、comment_native_next、comment_native_exp3、dynamic_legacy、dynamic_compose 仅知计数与基线一致而指纹变化，无法区分混淆改名、DEX 重排与方法体微改。
[2] comment_compose 新增 14 类/2 个 Compose 方法/10 条边的具体签名未取得，无法判断是否涉及 CardReportAction、CommentCardAllClick 等模块已登记动作槽位。
[3] E020/E021 每侧仅 5 个类样本，Opus 类数 -46 的解释（短名重排/合成类增删/家族迁移）尚未经全族差集验证，不可外推。
- [4] 模块安装器源码本轮仅读到 CommentComposePurifyBridge；DynamicPurifyPolicy、DynamicTabsFeatureInstaller、CommentClassicStyleLocator、CommentNativeBindingCatalog、CommentLegacyCopyBridge、CommentNativeSupplementBridge 均未读取，installer 覆盖判定仍缺。
[5] 未确认 CommentComposePurifyBridge 的 sha256 6ab7905a… 在 working_tree_dirty 快照下是否为本地复核基线（源码为未提交工作树，需按文件哈希追溯）。
[6] 评论与动态两页 Kotlin MOSS 定义缺少调用边的原因未追溯（统一分发器/反射/死代码三选一未定）。
- [7] 未登记协议清单中 ReplyMoss/KReplyMoss、OpusMoss/KOpusMoss、mall 侧 OpusMoss 等是否实际承载评论/动态数据无静态消费者证据，属候选而非已确认入口。
[8] 真机均未验证：Compose 评论区 vote/follow/quick_reply 三能力是否报 APPLIED、旧原生与实验组面板是否被补充桥命中、动态 Opus 净化是否生效。
[9] 宽屏/平板上 comment_compose 与 dynamic_compose 是否走同一挂点，以及服务端 A/B 开关造成的视觉分叉（静态不可见）均未知。
- [10] home_legacy 的 438→446 类与 304→306 边缺少类名/方法描述符级差集，无法判断增量为新消费方还是 DEX 重排；E003 未提供该家族类样本。
[11] home_new_frame 新增 4 类与 HomeTabData/HomeTabItemData 元素序列、字段类型、反序列化构造器参数窗口的关系未取证；E013 仅抽样 5/70 类且全为派生类，不能外推。
[12] home 两路径真机安装状态（Installed/Skipped/partial、hookCount）与 frameSwitch（large/medium 档、dd.use_new_home_frame、SP sp_key_new_home_frame_test）实际取值均未采集；服务端 A/B 造成的样式变体静态不可见。
- [13] home 模块源码快照 working_tree_dirty=true（E016 sha256 947bf3f7…、E017 sha256 474ba2f5…），未提交改动是否影响定位器/过滤逻辑未核对，不得按当前源码推断覆盖率。
[14] search_native 的 +22 条外部调用边落点未知：该侧类样本被省略（E004 limits 明示），未做新增边目标类/方法差集，无法判断是否命中模块已覆盖类。
[15] search_compose 减少的 3 个 compose 方法签名未取得，与模块 hook 目标是否相交、是真内联合并还是组件移除均未知。
- [16] SearchHomeRecommendLocator 在 9.26.0 上 discover 包候选的实际命中数与是否处于 singleOrNull 唯一化边界未探测（E015 自述为有界枚举，超出枚举的宿主形态静态不可见）。
[17] search_kotlin_moss 52 定义与 18 条实际调用边之间的缺口归因（反射、生成代码、接口分发或其他进程加载）未取证；预取 unregistered_protocols 中多个 SearchMoss/KSearchMoss 变体尚未补登，跨家族消费者未穷尽。
[18] 两页均无真机 capability 日志（OBSERVED/APPLIED、写后回读、ambiguous/missing 原因码），runtime_enabled 仍为 unknown；status 维持 static_invoke_observed，不得宣称适配通过。
- [19] detail_theseus_ugc 两侧计数完全相同而指纹不同（26e202…→beb892…）的性质未定：尚未做类名+方法体哈希差集，无法区分混淆改名/DEX 重排与方法体真实改动。
[20] detail_theseus_united 新增 2 类与 20 条外部调用边的归属未定：E005 每家族仅 2 个类样本，无法判定是否为内部类/lambda 或落入 United 模块/呈现层。
[21] detail_legacy 两侧均 absent，但未做扩窗检索，无法排除抽样窗口导致的缺席；旧原生详情是否仍存在、何时被选中仍未知。
- [22] DetailModulePurify*、DetailUnitedModulePurify*、DetailUnitedPresentationPurify*、DetailViewPurify*、DetailAppPromotionFeatureInstaller 的具体定位条件本轮未读取，无法判断其在 9.26 结构上的命中与兜底（源码 working_tree_dirty=true，需按文件哈希追溯）。
[23] detail_java_moss(36/32)、detail_kotlin_moss(88/38)、pgc_player_moss(12/3)、pgc_view_moss(14/7) 的调用方仅有有限样本，跨家族共享消费者与运行期启用未验证；定义数与边数不可相除为覆盖率。
[24] pgc_theseus +30 类与 pgc_legacy +2 边的来源未定位，是否属于编译器拆分类或真实新增层级仍未知。
- [25] PgcAutoActivityPopupLocator.kt 与 PgcAutoActivityPopupFeatureInstaller.kt 源码内容本轮未取得（E006 中无对应摘录），其定位锚点、régime 与失败兜底仍是未知，需补 module_source。
[26] PGC 新旧两栈切换条件（屏幕档位 large/medium、服务端 dd.use_new_home_frame、SP sp_key_new_home_frame_test）与 detail UGC/United 详情栈选择条件均未读到运行条件，静态不可见。
[27] 服务端 A/B 或 Compose 样式变体在无结构变化时静态不可见，本单元不做穷尽性结论。
- [28] 两页四条路径 runtime_enabled 全部 unknown、module_coverage 全部 requires_installer_review、complete_coverage=false，安装器日志与真机行为验证尚未进行。
[29] 未做 player_java/player_kotlin 类级双向差集和方法体哈希映射，两族指纹变化是混淆改名/DEX 重排还是语义改动仍未知。
[30] 本单元未读取任何 Player*Locator（Speed/Buffer/Sponsor/PopupPromotion）源码，无法确认其定位锚点是结构特征还是硬编码混淆名。
- [31] player 两族 runtime_enabled=unknown、module_coverage=requires_installer_review，缺安装器日志与真机 Hook 命中证据。
[32] 未对 danmaku_kotlin 新增 12 类做差集与 Compose 签名筛选，新增 Compose 方法是否为新渲染/交互入口未知。
[33] 未读取 DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy，净化注册点类名、结构锚点兜底是否存在均未验证；源码快照 working_tree_dirty，需按文件哈希追溯。
- [34] danmaku_legacy 为 absent 仅代表本次扫描范围内未识别，需按模块引用类名在 9.26.0 dex 中检索，区分分类/范围问题与真实缺失。
[35] 服务端 A/B 与宽屏/平板、frameSwitch 类开关是否造成 danmaku 样式分叉，静态不可见，仍列为未知。
[36] 两类 MOSS 协议（player_java/kotlin_moss、danmaku_java/kotlin_moss）调用边是否解析到实际接口实现、运行期是否启用，静态不可判定。
- [37] 故事页定位器与 installer 源码（StoryActionIconsFeatureInstaller/StoryActionIconsPolicy/StoryPurifyFeatureInstaller/PlayerStoryFreeDataPromotionAccess）本轮未读，无法判断其依赖未混淆锚点、协议 identity 还是混淆名；需补读后再谈 9.26.0 命中率。
[38] story_native 2212→2211 消失的那条外部调用边未定位到具体类与方法；需在两侧做同签名方法体 sha256 差异比对。
[39] story_kotlin 两侧为空集合哈希，尚未用 story/kstory 短名与 Kotlin MOSS 故事协议类名在目标 DEX 中复核是否被划分范围漏切。
- [40] mine 侧 MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller 及 MineComponentSnapshotStore/HostBridge/QueryClient/QueryContract 未读，组件过滤与快照选择条件、兜底路径均未知。
[41] mine_native 新增的 1 类与 3 条外部调用边未取差集，新增类是否为组件条目、卡片类型或合成/匿名类未确认。
[42] mine_account_model 两侧字段名与类型签名未比对，按名/按类型反射的账号解析点在 9.26.0 是否仍可解析未知。
- [43] story 与 mine 的 runtime_enabled 全为 unknown、module_coverage 为 requires_installer_review；安装器在 9.26.0 的 Installed/Skipped/complete 日志与真机页面验证均缺失。
[44] 未注册协议清单中的 StoryMoss/KStoryMoss/OpusMoss/KMineMoss/MineMoss 尚无实际消费者调用边证据，仅为候选，不能作为已确认样式。
[45] 服务端开关与 A/B（如首页新框架 dd.use_new_home_frame、frameSwitch、故事/我的页服务端变体）可能造成静态不可见的样式分叉，本轮无证据，保持未知。
- [46] 源码快照 working_tree_dirty=true，本轮未逐文件哈希追溯 story/mine 相关源码与本地基线的一致性。

## 下一步

- [1] 对 comment_legacy_v2/native_legacy/native_next/native_exp3 与 dynamic_legacy/dynamic_compose 做类名与文件哈希级比对，判定仅哈希变化还是存在方法体微改（当前仅知计数一致）。
[2] 重读 CommentComposePurifyBridge 依赖的锚点类：CommentModel、CommentUserInfoRendererModel 的四字段装饰构造器、kntr.common.comment.card.store.* 的 ClickCard/Follow toString 前缀，确认 9.26.0 是否仍成立。
[3] 导出 dynamic_opus -46 类的差集，在 9.26.0 全量索引中追踪迁移去向，区分家族迁移、DEX 重排与真实删除。
[4] 核对 DynamicPurifyPolicy 与 DynamicTabsFeatureInstaller 的定位器与协议白名单，确认是否覆盖 OpusMoss/KOpusMoss 等未登记协议入口。
[5] 补读 CommentClassicStyleLocator、CommentNativeBindingCatalog、CommentLegacyCopyBridge，确认 legacy 与 native 各路径的安装器覆盖与兜底。
- [6] 真机验证（需实验账号）：Compose 评论区 vote/follow/quick_reply 三能力是否报 APPLIED，旧原生与实验组面板是否被补充桥命中。
[7] 真机宽屏/平板布局下确认动态 compose 与 comment compose 是否走同一挂点，以及服务端开关切换是否改变路径选择。
[8] 按类名与文件哈希重做一次基线对照；若确认哈希差异全部来自混淆改名与 DEX 重排，则下调对应 family 的变更等级。
[9] 在真机分别以旧框架（frameSwitch 关闭）与新框架（平板 large 档或 dd.use_new_home_frame 开启）启动，导出模块安装状态键，记录 home 各功能 Installed/Skipped 与 partial 计数。
[10] 用 JADX 读取 9.26.0 与 9.25.0 的 HomeTabData/HomeTabItemData SerialDescriptor 元素序列及反序列化构造器参数，逐元素比对 tab/bottom/default_selected。
- [11] 对 9.26.0 新增的 khome 4 个类与新增调用边，核对是否属于 HomeTabData 字段类型的消费方，排除 DEX 重排与协程派生类造成的计数变化。
[12] 取得 search_compose 中减少的 3 个 compose 方法签名，与模块全部 hook 目标求交，判断是否为已登记落点。
[13] 真机验证 search_home_recommend_hidden 的 OBSERVED/APPLIED 与写后回读结果，确认是否出现 ambiguous-search-home-boundary 或 missing-search-home-boundary。
[14] 对 search_native 新增的 22 条外部调用边做差集，列出目标类与方法描述符，判断是否落在模块已覆盖类之外。
[15] 复核版本适配表（VersionAdapter/VersionAdapterContract）是否按 9260200 显式登记，还是走默认分支；该文件为本轮未读的未映射候选，需补读。
- [16] 在平板与手机两档分别验证底栏/顶栏过滤后的默认选中页是否保留，确认 FilteredTabList 标记在 copy() 路径上生效。
[17] 将搜索首页 discover 包的候选类枚举结果（命中数与是否为单唯一候选）在 9.26.0 上打印一次，用于判断定位器是否处于唯一化边界。
[18] 补登搜索相关未注册 MOSS 协议中实际被搜索页调用的项，优先 MainSearchViewModel 引用到的服务。
[19] 在报告结论中保持四条路径为 static_invoke_observed，待安装器日志与真机结果齐备后再讨论适配结论。
[20] 对 detail_theseus_ugc、detail_theseus_united、pgc_legacy、pgc_theseus 四条变化路径分别导出类级与方法体哈希级差集，先区分“仅混淆改名/DEX 重排”与“方法体真实改写”。
- [21] 枚举 detail_theseus_united 新增的 2 类与 20 条边、pgc_theseus 新增的 30 类、pgc_legacy 新增的 2 条边，逐条映射被调方与模块已绑定定位点。
[22] 对差集里非编译器内部类的新增类用 JADX 读方法语义，确认是否属于 United/PGC 模块呈现层或弹窗链路。
[23] 读取 DetailUnitedModulePurifyPolicy、DetailUnitedPresentationPurifyPolicy、DetailViewPurifyPolicy 的定位条件，与 9.26 结构做逐项对照（按源码文件哈希追溯，不清理工作树）。
[24] 读取 PgcAutoActivityPopupLocator 与 PgcAutoActivityPopupFeatureInstaller，确认其在 215/1609 类结构下的定位与兜底路径。
[25] 用 family_evidence 扩窗复核 detail_legacy 在两侧均为 absent 是否由抽样窗口导致，而非旧原生详情家族确实不存在。
- [26] 确认 detail_java_moss/detail_kotlin_moss 与 pgc_player_moss/pgc_view_moss 是否存在跨家族共享消费者，以及运行期是否启用。
[27] 真机验证 detail 两条路径的模块安装日志（命中数、complete 标志），并记录 UGC/United 详情页实际承载栈。
[28] 真机验证 PGC 新旧两栈切换条件（屏幕档位 large/medium、服务端开关、SP 键）并在两栈分别复测弹窗与净化。
[29] 评估服务端 A/B 与 Compose 样式候选：静态不可见部分单列为未知，不做穷尽性结论。
[30] 记录本次静态结论的样本边界：每家族两类样本、每协议四调用方样本，未覆盖全部类不得外推。
- [31] 把上述结果并入复核阶段，补齐 runtime 与 installer 覆盖判定，再决定是否允许宣称适配。
[32] 对 player_java 与 player_kotlin 分别做 9.25.0↔9.26.0 类级双向差集，标注新增/消失类及其调用方，区分真实新增与混淆改名
[33] 对 player_kotlin 用 method_bodies_sha256 逐类映射，量化方法体变化比例，判定“计数不变哈希变”是重排还是语义变化
[34] 读取 PlayerSpeedLocator、PlayerBufferLocator、SponsorPlayerLocator、PlayerPopupPromotionLocator 源码，确认其定位依据是结构锚点还是硬编码混淆名
[35] 对 danmaku_kotlin 新增的 12 个类筛选 Compose 签名与弹幕数据源调用方，确认是否为真实新入口或合成/lambda 类
- [36] 读取 DanmakuPurifyFeatureInstaller 与 DanmakuPurifyPolicy，核对注册点类名及兜底注册是否存在，判定 legacy absent 是否导致无可挂载点
[37] 核实 danmaku_legacy 的 absent 是分类/扫描范围问题还是宿主真实缺失：按类名在 9.26.0 dex 中检索旧原生弹幕渲染类
[38] 真机验证 player：开闭各播放器 feature（速度、缓冲、画质、Sponsor）并抓取 install 结果日志（Installed/Skipped/partial）与 Hook 命中计数
[39] 真机验证 danmaku：净化开关开闭 × 普通视频/宽屏平板两种布局，记录漏过滤与重复过滤样本
[40] 检查服务端开关（如新首页框架类开关、弹幕样式 A/B）是否可能造成静态不可见的样式分叉，并在报告中标注为未知
- [41] 确认源码快照 working_tree_dirty 下相关文件的哈希（如 CommentComposePurifyBridge 6ab7905a…）与本地复核基线一致，避免以未提交改动推断覆盖率
[42] 对 story_native 两侧做同签名方法体差异比对，定位 2212→2211 消失的那条调用边所属类与方法
[43] 用 StoryActionIconsPolicy/StoryPurifyFeatureInstaller 期望的类与方法名在 9.26.0 类加载器上做 exact 探测，记录命中/缺失
[44] 复核 story_kotlin 是否确无实现被漏切分（按 story/kstory 短名与 Kotlin Moss 故事协议枚举类清单）
[45] 对 mine_native 两侧类集合求差集，读取新增类的字段与注解，比照 MineComponentFilterFeatureInstaller 与 MineComponentSnapshot 的选择条件
- [46] 比对 mine_account_model 两侧字段签名，核验按名反射的账号字段在 9.26.0 是否仍能解析
[47] 真机进入「我的」页导出组件快照，核对新条目是否在勾选面板与过滤结果中可取消
[48] 真机打开故事/竖屏详情页验证动作图标与净化入口，并记录实际启用的原生/Compose 栈
[49] 在未注册协议清单中筛选 Opus/KOpusMoss、KMineMoss、StoryMoss 的实际消费者调用边，区分候选与已确认样式
[50] 核验安装器对 story/mine 相关安装点的安装日志与 skipped 原因码，补齐 module_coverage 的 installer_review
- [51] 记录平板/宽屏与 frameSwitch、dd.use_new_home_frame 开关对 story 与 mine 两条栈选路的影响