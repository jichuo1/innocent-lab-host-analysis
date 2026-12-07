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
| comment_compose | 2140 | 178 | 1138 | static_invoke_observed |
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
| danmaku_kotlin | 118 | 2 | 110 | static_invoke_observed |
| danmaku_legacy | 0 | 0 | 0 | absent |
| detail_legacy | 0 | 0 | 0 | absent |
| detail_theseus_ugc | 1590 | 22 | 494 | static_invoke_observed |
| detail_theseus_united | 3776 | 61 | 3617 | static_invoke_observed |
| dynamic_compose | 906 | 133 | 449 | static_invoke_observed |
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

本单元覆盖 9.23.0(9230200) 相对 9.23.0(9230100) 的评论区与动态页共 8 条登记路径。八条路径均仅有 static_invoke_observed 证据，runtime_enabled 全部 unknown，module_coverage 全部 requires_installer_review，故未宣称任何适配通过。评论区五族中，comment_legacy_v2/native_legacy/native_next/native_exp3 的类数与调用边数与基线完全一致、仅指纹变化；comment_compose 类数 2135→2140、compose 方法与调用边不变，结构哈希差异不足以判为新样式。动态三族类数与调用边同样一致，dynamic_legacy 类数 2020 并含 53 个 compose 方法，说明旧栈内已混编 Compose，新旧栈并存条件静态不可见。两页各含一个仅被“未注册协议”覆盖的 Moss 入口（ReplyMoss、DynamicMoss/v2 OpusMoss 等），跨家族消费者与安装器兜底需真机确认。源码快照工作树脏（source_dirty=true），按文件哈希追溯。

本单元覆盖 home 与 search 两页共 4 条登记路径：home_legacy、home_new_frame、search_native、search_compose。目标 9.23.0(9230200) 对基线 9.23.0(9230100) 四家族类数、Compose 方法数与外部调用边数均逐项相同（home_legacy 417/65/293、home_new_frame 66/11/60、search_native 1149/1/4085、search_compose 1538/354/1107），仅结构指纹变化；这更像混淆改名/DEX 重排/编译变化，尚不能判定新样式。四路径 evidence 均为 static_invoke_observed，runtime_enabled 与 module_coverage 均为 unknown/requires_installer_review，静态调用存在既不证明真机启用，也不证明模块 Hook 生效，本报告不作适配通过结论。search 页另有 Java/Kotlin MOSS 协议计数在基线与目标完全一致（24/23、52/18），但仍需核实跨家族消费者与安装器兜底。源码快照 working_tree_dirty=true，按文件 sha256 追溯。

本单元仅处理 detail 与 pgc 两页（9.23.0+9230200 对 9.23.0+9230100，同版本号不同 build，资源仅 1 处变更，其余为代码结构）。detail：detail_legacy 两侧 classes/compose/edges 均为 0 且指纹相同（空集哈希 4f53cda1…），属登记路径在本版静态不可见（absent），不等于页面功能消失；detail_theseus_ugc 与 detail_theseus_united 类数、Compose 方法数、外部调用边数与基线逐项相同，仅指纹变化——按口径这更像混淆改名/DEX 重排/方法体常量变化造成的哈希漂移，而非新样式；detail_java_moss(32 定义/30 边)与 detail_kotlin_moss(76 定义/34 边)计数不变。pgc：pgc_legacy(215 类/251 边)与 pgc_theseus(1579 类/70 Compose 方法/732 边)计数与基线完全一致，仅指纹不同；pgc_player_moss(12/3)、pgc_view_moss(14/7) 计数不变。所有路径 evidence 均为静态观察，runtime_enabled=unknown，module_coverage=requires_installer_review，故本报告不宣称任何路径适配通过。源码快照工作树有未提交修改（source_dirty，head 5422fad…，source_tree_sha256 37745f8f…），已按固定哈希追溯，本单元未逐文件复核全部 689 个文件，模块侧证据仅覆盖部分定位器/策略文件。

本单元登记 player 与 danmaku 两页，9.23.0(9230200) 对比 9.23.0(9230100) 基线。player 两族类数、Compose 方法数、外部调用边数完全不变（java 853/0/3091，kotlin 354/0/477），仅指纹变化；两条 Moss 协议定义数与调用边数亦不变（java 18/2，kotlin 34/3）。danmaku 侧 legacy 两侧 classes=0、evidence=absent（不在包内不等于功能消失）；danmaku_kotlin 稳态 118 类、2 个 Compose 方法，外部调用边由 111 降为 110、指纹变化。全部路径 runtime_enabled=unknown、module_coverage=requires_installer_review，complete_coverage=false。故仅能陈述静态调用边存在，不能宣称适配通过；指纹变化需先排除混淆改名/DEX 重排/编译器差异，再看是否为真实样式或调用点变化。模块侧 source 快照为 dirty worktree，按文件哈希追溯。

本单元仅覆盖 story（竖屏/故事详情）与 mine（我的）两页。9.23.0(9230200) 相对 9230100，story_native、mine_native、mine_account_model 三个家族指纹均变化（E009/E010），但三者的类数、Compose 方法数、外部调用边数与基线逐项相同，属"哈希漂移而规模不变"，不能判定为新样式，须先排除混淆改名、DEX 重排、编译器/行内变化与重复包装层；story_kotlin 两侧均为 absent（类数 0），absent 不等于页面功能消失，也可能是家族归类口径缺口。模块侧虽登记 HomeVerticalDetailFeatureInstaller/Routing、MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller 等源码名（E000），但本轮未读其定位器与兜底实现，故 module_coverage 一律保持 requires_installer_review，runtime_enabled 未知。所有路径 status 严格逐字复制静态矩阵值（static_invoke_observed / absent），不宣称适配通过。深挖仅核实了方法口径与模块源码边界（E011/E012/E013/E014），story/mine 家族本身未逐类重读，属明确缺口。

## 各页面评估

### comment

评论区登记五条路径，目标与基线的类数、compose 方法数、外部调用边在四条原生/旧栈家族上逐项相同（legacy_v2 495/0/730，native_legacy 46/0/128，native_next 4/0/13，native_exp3 11/0/18），仅指纹不同；comment_compose 仅类数 2135→2140 变化，compose 方法与调用边仍为 178/1138。按“结构哈希变化不等于新样式”的口径，本轮只能判为结构或调用路径标记变更，不能确认样式翻新、也不能确认未变。模块侧 CommentComposePurifyBridge 以 kntr.common.comment.card.model.CommentModel 等包名和显式类名做反射定位，并对 follow 装饰构造器做“四字段 a/b/c/d 且全为非原生类型”“可空实例校准”的形态匹配；一旦宿主混淆改名或字段增删，反射会返回空并使该能力走 Skipped/partial，静态阶段无法判断是否命中。协议侧 comment_java_moss 50 定义/50 调用边、comment_kotlin_moss 130 定义/25 调用边差异明显，但未注册协议清单中另有 ReplyMoss/KReplyMoss，说明可能存在未纳入登记的共同协议消费者。全部路径 runtime_enabled=unknown，无安装器覆盖结论。

证据：E001, E011, E012, E013

#### 路径：comment_legacy_v2

- 状态：static_invoke_observed
- 变化：类数 495、compose 方法 0、外部调用边 730 与基线逐项相同，仅结构指纹由 d11aa570… 变为 a86be208…。
- 可能影响：无法区分是混淆改名/DEX 重排还是真实调用路径变化；旧栈兜底是否仍能命中未知，不能据此判为失效或已适配。
- 验证：对基线与目标分别按类名与方法签名导出该家族的类清单做差集，确认差异是名称重排还是新增/删除成员；随后真机开启对应开关，观察安装器日志是否出现该路径的 OBSERVED/APPLIED 阶段记录。
- 证据：E001

#### 路径：comment_native_legacy

- 状态：static_invoke_observed
- 变化：类数 46、调用边 128 与基线一致，指纹 4818873c…→17ee053a… 变化。
- 可能影响：原生旧样式族的实际调用点是否变化静态不可见；模块若有基于类名/签名的定位，可能因改名而落空，需安装器复核。
- 验证：用该族目标/基线类清单差集比对并抽查 2 个入口方法的调用者；真机进入评论区后确认旧原生样式是否与基线渲染一致。
- 证据：E001

#### 路径：comment_native_next

- 状态：static_invoke_observed
- 变化：仅 4 类、13 条外部调用边，与基线计数一致，指纹 2fc22709…→3f0eb0cb… 变化。
- 可能影响：样本极小，任一类改名都会使指纹变化而计数不变；该路径是否在真机处于启用状态完全未知。
- 验证：按名重读该族全部 4 个类的成员与方法体哈希，与基线逐类比对；真机上检查是否存在 next 样式的切换开关或灰度命中。
- 证据：E001

#### 路径：comment_native_exp3

- 状态：static_invoke_observed
- 变化：类数 11、调用边 18 与基线一致，指纹 33ec72bf…→cda8e958… 变化。
- 可能影响：实验样式族通常受服务端开关控制，静态结构不变也可能因 A/B 分桶不同而表现不同，模块覆盖无法静态判定。
- 验证：逐类比对成员与调用边端点，确认无新增接口实现；真机以 A/B 分桶可控账号复现 exp3 分组，记录实际渲染栈。
- 证据：E001

#### 路径：comment_compose

- 状态：static_invoke_observed
- 变化：类数 2135→2140 增加 5 个类，compose 方法 178、外部调用边 1138 未变，指纹 cdee97fd…→fe07f379… 变化。
- 可能影响：新增 5 类可能是编译器生成类或重复包装层，也可能是新增 Compose 组件；CommentComposePurifyBridge 依赖 kntr.common.comment.card.model.CommentModel、CommentVoteRenderer、CommentElementType.VOTE、a/b/c/d 四字段装饰等硬编码形态，若新增类改变这些形态则该层可能 Skipped 或 partial。
- 验证：按名读取目标新增 5 个类并与基线类清单比对来源包；对 CommentVoteRenderer/装饰构造器在目标中实际解析结果做反射探测；真机观察日志中 comment.compose.vote/follow/quick_reply 的安装结果与 _compose_missing 记录。
- 证据：E001, E011, E012, E013

### dynamic

动态页登记三条路径：dynamic_legacy 2020 类/53 compose 方法/1444 调用边、dynamic_compose 906/133/449、dynamic_opus 889/41/267，目标与基线三项计数完全一致，仅指纹不同；dynamic_compose 在基线上仅差 1 类（905→906）但 compose 方法与调用边不变。这提示旧栈本身已大量混编 Compose 方法（53 个），新旧形态是并存而非替换，但切换条件（服务端开关、平板/宽屏、实验分桶）均未读到运行条件，记为未知。模块侧 DynamicPurifyFeatureInstaller 挂在 DynamicMoss 的 dynAll/dynVideo 同步与异步边界，并通过 KotlinDynamicMossWatch 读取 K 版 Moss 方法名，凡未在 K 版命名集中出现的 feed 不会追加覆盖；其品类列表里没有 Opus/图文专属 feed 的处理描述，Opus 路径是否被该安装器覆盖静态无法确认。协议侧 dynamic_java_moss 134/134 与 dynamic_kotlin_moss 382/27 落差大，且 DynamicMoss、v2 OpusMoss、KOpusMoss、CampusMoss、TribeeMoss 等均在未注册协议清单内，说明共同协议的跨家族消费者未被完全登记。

证据：E002, E014

#### 路径：dynamic_legacy

- 状态：static_invoke_observed
- 变化：类数 2020、compose 方法 53、调用边 1444 与基线一致，指纹 828706de…→2201c287… 变化。
- 可能影响：旧栈内已含 53 个 compose 方法，说明该族并非纯原生；模块以 DynamicMoss 同步/异步方法及 K 版方法名为锚点，若只改名不改边则计数不变而定位可能落空。
- 验证：按名重读该族入口类与 DynamicMoss 类的方法签名，比对同步 executeDynAll 与异步 dynAll 是否均在目标存在；真机在综合页与视频页分别观察 dynamic_keyword_filter_enabled 等能力是否 reported observed。
- 证据：E002, E014

#### 路径：dynamic_compose

- 状态：static_invoke_observed
- 变化：类数 905→906 增加 1 类，compose 方法 133、调用边 449 不变，指纹 30210371…→99f4384f… 变化。
- 可能影响：单类增量更可能是编译器生成或包装层，不构成新样式证据；该 Compose 列表栈与旧栈并存的切换条件未读到，模块是否有针对 Compose 列表的净化挂钩未知。
- 验证：确认新增类是否为 lambda/合成类；在目标的 Compose 列表渲染入口抽查调用边端点是否指向同一响应边界；真机切换 Compose 列表开关并比对过滤行为。
- 证据：E002, E014

#### 路径：dynamic_opus

- 状态：static_invoke_observed
- 变化：类数 889、compose 方法 41、调用边 267 与基线完全一致，指纹 40d8ef00…→06d0db93… 变化。
- 可能影响：计数完全一致，无法排除仅是重排/改名；DynamicPurifyFeatureInstaller 的 FEED_METHODS/ROOT_FEED_METHODS 文本未读到 Opus 专属 feed，Opus 卡片是否经过净化边界未知；v2 OpusMoss/KOpusMoss 仍属未注册协议。
- 验证：检查 Opus feed 的响应方法是否属于已挂载的 DynamicMoss 方法集合；真机进入图文/Opus 动态页验证关键词与推广过滤是否生效，并记录是否走同一 Moss 边界。
- 证据：E002, E014

### home

home 页登记两条并存栈：旧首页（home_legacy，417 类、65 个 Compose 方法、293 条外部调用边）与新框架（home_new_frame，66 类、11 个 Compose 方法、60 条调用边）。目标与基线在这三个计数上逐项相同，仅指纹不同（home_legacy b5921b0d… vs 2e93ed14…；home_new_frame 659cde37… vs 8ebdb981…），因此当前没有结构级证据表明首页新增样式；指纹差异同样可由方法体改号、DEX 重排或编译器参数变化解释。切换条件方面，HomeFrameTabLocator 注释记录新框架判定依据：宿主 MainActivityV2 按 frameSwitch 二选一，屏幕档位 large/medium（平板/宽屏）、服务端 dd.use_new_home_frame 或 SP sp_key_new_home_frame_test 任一为真即走新框架（E018）；因此两条路径是并存关系而非替换，平板/宽屏测试必须单独覆盖新框架。定位器不依赖混淆名，用未混淆锚点 tv.danmaku.bili.khome.vm.HomeFrameViewModel 的字段泛型两跳收集候选，再用 serialName tv.danmaku.bili.khomeapi.frame.HomeTabData 精确比对，缺 default_selected 元素时整体 Failed 以保留服务端默认选中项（E018）；这构成对 home_new_frame 结构变化的既有兜底，但定位成功不等于 Hook 生效，需真机安装器日志确认 Found 而非 Failed/Absent。home_legacy 侧本次未深挖其类样本与模块对应安装器，属于明确缺口。

证据：E003, E015, E018

#### 路径：home_legacy

- 状态：static_invoke_observed
- 变化：类数 417、Compose 方法 65、外部调用边 293 与基线完全一致，仅家族指纹由 2e93ed14308e… 变为 b5921b0dcdd0…（E003）；变化标记为 structure_or_call_path_changed。
- 可能影响：指纹变化可能来自混淆改名、DEX 重排或编译器变化，也可能是真实调用路径迁移；静态计数未变，不能据此认定旧首页新增样式，也不能认定模块 Hook 覆盖不变。
- 验证：用 family_evidence 对 home_legacy 两侧逐类取 method_bodies_sha256 与调用边做差集，区分方法体改号与真实边增删；真机在旧框架入口（frameSwitch 为假）抓模块安装日志中 home_legacy 相关安装结果与 hookCount。
- 证据：E003, E018

#### 路径：home_new_frame

- 状态：static_invoke_observed
- 变化：类数 66、Compose 方法 11、外部调用边 60 与基线一致，指纹由 8ebdb981… 变为 659cde37…（E003）；样本仍为 tv/danmaku/bili/khome/vm/HomeFrameViewModel 及其 flow/map 内部类（E015）。
- 可能影响：新框架与旧框架由 frameSwitch（屏幕档位 large/medium、服务端 dd.use_new_home_frame、SP sp_key_new_home_frame_test）二选一（E018），因此平板/宽屏会走该路径；路径结构变化若涉及 HomeTabData/HomeTabItemData 元素顺序或字段类型，HomeFrameTabLocator 将返回 Failed 而非错误删除页签。
- 验证：用 family_evidence(home_new_frame, 两侧) 对比 class 差集与 compose_signatures 差集；真机分别在平板与手机档位触发新框架，抓 HomeFrameTabLocator.resolve 返回值为 Found/Failed(具体 reason)/Absent，并核对 HomeTabData 的 serialName 与 default_selected 字段可读。
- 证据：E003, E015, E018

### search

search 页登记两条路径：search_native（1149 类、1 个 Compose 方法、4085 条外部调用边）与 search_compose（1538 类、354 个 Compose 方法、1107 条调用边）。两侧基线与目标三项计数完全一致，仅指纹不同（f4d33268… vs 3c742345…；ac8ed33f… vs 01be93a2…），因此当前没有结构级新样式证据。协议侧 search_java_moss（24 定义 / 23 实际调用边）与 search_kotlin_moss（52 定义 / 18 实际调用边）在两侧同值，说明协议层签名集合未见增删；但定义数与调用边数不是同一单位，不可相除得覆盖率。深挖显示 search_kotlin_moss 的实际调用者全部落在 search_compose 家族（kntr/app/search/aggregate/repository/a、comic/repository/a、search/repository/b 等），调用点包括 KSearchMoss 构造、searchAll、searchOGV、searchComic、searchByType、DelReserve/ReserveCancel（E016）；这意味着 Kotlin MOSS 净化若只挂 Java 侧或只按单一方法名定位，会漏掉 search_compose 链路，需确认模块解析点。SearchHomeRecommendLocator 以 com.bilibili.search2.api.SearchSquareType / SearchReferral$Guess 为泛型元素、按 discover 包短名加有界嵌套后缀枚举投递宿主与状态点，且要求 singleOrNull 去歧义（E017）；该机制对应的是搜索首页推荐，属样式候选而非确认样式，且定位成功不等于 Hook 生效。search_native 家族本次未见深挖样本，搜索页其余 Compose 组件（MOSS 回包以外）覆盖为未知。

证据：E004, E016, E017

#### 路径：search_native

- 状态：static_invoke_observed
- 变化：类数 1149、外部调用边 4085、Compose 方法 1 与基线一致，指纹由 3c742345… 变为 f4d33268…（E004）；变化标记为 structure_or_call_path_changed。
- 可能影响：计数不变而指纹变化更可能是混淆/DEX 重排，但也可能存在同名方法体重写；search_native 本次未取类样本，无法判断其与 Java MOSS search_java_moss 调用方的对应关系，模块在该路径的解析点属未知。
- 验证：用 family_evidence(search_native, 两侧) 取类与方法体差集，并与 protocol_evidence(search_java_moss, 两侧) 的 23 条调用边做 caller 家族归属比对；真机在纯原生搜索入口抓模块安装日志与 SearchPurifyFeatureInstaller 安装结果。
- 证据：E004

#### 路径：search_compose

- 状态：static_invoke_observed
- 变化：类数 1538、Compose 方法 354、外部调用边 1107 与基线一致，指纹由 01be93a2… 变为 ac8ed33f…（E004）；search_kotlin_moss 的 18 条实际调用边全部来自该家族仓库类（E016）。
- 可能影响：协议定义数未变，但真实调用集中在 kntr/app/search/comic/repository/a 等仓库层的 searchOGV/searchComic/searchAll/searchByType；若模块只 Hook 一部分方法或只认 Java MOSS，搜索净化在漫画/OGV/聚合 sub-tab 会不生效，而静态计数不会暴露。
- 验证：在协议证据中按方法名逐条列出 18 条边的宿主方法，与模块 KotlinMossChannel/搜索净化安装器的解析点集合求差；真机依次进入综合、漫画、番剧搜索 sub-tab，用模块观测日志确认每个 MOSS 方法命中。
- 证据：E004, E016, E017

### detail

detail 页三条登记路径必须分别看。detail_legacy 两侧均为 0 类、0 Compose 方法、0 外部调用边，指纹相同且等于空集哈希，因此本版静态矩阵判为 absent：只能说明该家族在这两个 APK 里没有登记到的类/调用边，不能推断旧原生详情页在真机被移除或模块旧路径失效。detail_theseus_ugc（1590 类/22 Compose 方法/494 边）与 detail_theseus_united（3776 类/61 Compose 方法/3617 边）在目标侧与基线侧计数逐项相同，只有指纹变化，且协议侧 detail_java_moss、detail_kotlin_moss 的定义数与实际调用边数也完全不变，这组一致性是“非新样式变化”的主要反证线：更可能是混淆改名、DEX 重排、方法体常量/字符串变化或代码在同类内迁移，也可能是极小改动落在未抽取的方法体里。但计数相同不等于 Hook 目标签名不变，模块对 Theseus 模块净化/展示净化/详情净化依赖类名、字段与 Moss 边界的反射解析（DetailModulePurifyFeatureInstaller、DetailUnitedModulePurifyFeatureInstaller、DetailUnitedPresentationPurifyFeatureInstaller、PgcAutoActivityPopupLocator 等文件仅在本单元被列为源码候选，尚未逐个读源码核实解析点），因此 module_coverage 仍为 requires_installer_review。此外 availability 侧：首页竖屏详情路由（HomeVerticalDetailFeatureInstaller/HomeVerticalDetailRouting）与详情背景（HostDetailSurfaces）不在本 APK 结构矩阵内，是否有跨页消费者未知。结论：结构层面没有新样式证据，运行条件与服务端开关均未读到，一律未知。

证据：E005, E011, E012, E013, E014

#### 路径：detail_legacy

- 状态：absent
- 变化：目标与基线均为 0 类/0 Compose 方法/0 外部调用边，指纹同为 4f53cda1…（空集哈希），无结构差；判为 absent。
- 可能影响：旧原生详情家族在本版没有登记到的调用面，模块针对该家族的旧定位器可能无挂点，但 absent 不代表旧原生详情页功能消失，也可能是抽取口径/命名空间未覆盖；对 Theseus 路径无直接证据表明有替代或退化。
- 验证：真机分别进入视频详情（竖屏/横屏、平板宽度档位）并在模块调试日志输出所选家族与实际命中的 Hook 类；再用 JADX 按名确认旧原生详情 Activity/Fragment 是否仍存在于 DEX（仅确认存在性，不请求下载）。
- 证据：E005

#### 路径：detail_theseus_ugc

- 状态：static_invoke_observed
- 变化：1590 类/22 Compose 方法/494 外部调用边与基线逐项一致，仅指纹由 24380c8b… 变为 85c0200f…，属结构哈希漂移而非计数变化。
- 可能影响：若漂移来自混淆改名或 DEX 重排，模块依赖短名/字段序的 UGC 净化定位逻辑可能仍有挂点；若来自方法体或签名微调，CommentComposePurifyBridge 一类按类名（CommentModel/CommentVoteRenderer/CommentElementType）与返回类型解析的桥接会先落空并静默返回 emptyMap。真实影响未知。
- 验证：在同一快照上比对两侧同名类的 method_bodies_sha256 与方法签名集合（而非整家族指纹）；真机在详情页评论区开启投票/关注/快捷回复净化与关键词过滤，检查 FeatureInstallResult 是否 Installed/hookCount>0；并用 decompile_class 对 CommentVoteRenderer 校验签名。
- 证据：E005, E011, E012, E013

#### 路径：detail_theseus_united

- 状态：static_invoke_observed
- 变化：3776 类/61 Compose 方法/3617 外部调用边与基线一致，仅指纹由 3c6a9dce… 变为 2935a641…；detail_java_moss(32/30) 与 detail_kotlin_moss(76/34) 计数不变。
- 可能影响：同一脚本流水线增长最明显的一族，模块 DetailUnitedModulePurify/PresentationPurify 策略与 Moss 边界解析是否命中未知；计数不变说明没有新增协议方法，但不能排除既有 Moss 方法签名/重载或元素字段改名导致解析失败，进而表现为“开关打开但净化不生效”（partial）。
- 验证：用 protocol_evidence 复核 detail_java_moss/detail_kotlin_moss 的方法签名与 caller 列表是否逐条一致；真机在详情页（含合集/UP 主推荐/带货模块）逐项开关净化，读取模块的 InstallResult 与缺失判据计数；对平板/宽屏与竖屏两入口各测一次。
- 证据：E005, E014

### pgc

pgc 页两条登记路径均判为 static_invoke_observed。pgc_legacy 为 215 类/0 Compose 方法/251 外部调用边，pgc_theseus 为 1579 类/70 Compose 方法/732 外部调用边，两侧与基线计数逐项相同，仅指纹分别由 90b9274f… 变为 cb14eae4…、由 1971813d… 变为 8a918059…。协议侧 pgc_player_moss(12 定义/3 实际边) 与 pgc_view_moss(14/7) 同样不变。这组合并看，PGc 两族在本 build 没有新增类、没有新增 Compose 组件、没有新增协议定义，最可能的变化为混淆/重排/方法体常量类改动，而非新的新旧共存栈；但“计数同→签名同”是未经证明的推断，尤其 pgc_legacy 的边主要来自旧原生 Activity/弹窗路径，模块侧 PgcAutoActivityPopupLocator 与 PgcAutoActivityPopupPolicy 依赖具体类的成员形态定位（未在本单元读到其完整匹配条件），若字段顺序或构造器参数变化不会被顶层计数反映。server-controlled 的样式开关与 A/B 在静态结构上可能完全不可见，因此“所有样式已穷尽”不成立。两路径 runtime_enabled 均为 unknown，module_coverage 为 requires_installer_review，故不给通过判定。pgc_view_moss 14 定义仅 7 条实际调用边、pgc_player_moss 12 定义仅 3 条，说明协议面存在大量未被抽取到的调用者或未被业务使用的定义，模块以 Moss 边界做净化时的兜底覆盖未知。

证据：E006, E016, E017, E018

#### 路径：pgc_legacy

- 状态：static_invoke_observed
- 变化：215 类/251 外部调用边与基线一致，无 Compose 参与，仅指纹由 90b9274f… 变为 cb14eae4…；pgc_view_moss 与 pgc_player_moss 定义/边数不变。
- 可能影响：旧原生番剧路径仍静态可见且调用面未扩张，但 PgcAutoActivityPopup 一类自动活动弹窗 Hook 依赖具体 Activity/字段定位，指纹漂移可能来自成员重排导致定位失败或误命中；是否命中以及是否仅宽屏/平板生效，未知。
- 验证：用 family_evidence(pgc_legacy) 两侧对比类样本的字段表与构造器参数序，定位是否有字段顺序/类型变化；真机进入番剧详情与播放页（含宽屏/平板），记录自动弹窗 Hook 安装结果与被拦截的弹窗类型。
- 证据：E006, E016

#### 路径：pgc_theseus

- 状态：static_invoke_observed
- 变化：1579 类/70 Compose 方法/732 外部调用边与基线逐项一致，仅指纹由 1971813d… 变为 8a918059…，没有新增 Compose 组件证据。
- 可能影响：Theseus 版番剧页结构规模未变，模块的 PGC Theseus 净化/弹窗策略可能仍可解析，但 Compose 方法体变化会让按签名或状态 Hook 的净化点失配；70 个 Compose 方法与 732 条外部边只说明存在调用面，不说明模块已覆盖。切换条件（服务端开关/尺寸档位）未读到，新样式是否被完全覆盖未知。
- 验证：对 pgc_theseus 做两侧类样本方法体哈希与方法签名对比，锁定漂移集中类；真机分别在手机与平板/宽屏进入番剧详情、查看服务端下发的样式字段，确认命中哪一族，并对未覆盖点补最小实验。
- 证据：E006, E017, E018

### player

player_java 与 player_kotlin 在 9230200 与 9230100 之间类数（853/354）、Compose 方法数（0/0）、外部调用边数（3091/477）逐项一致，只有族指纹变化（E007）；同一 APK 只有 72300 字节体积差，属于重打包级别差异，更符合 DEX 重排、常量池或编译器输出变化，而不是播放器新样式。两族 Moss 协议统计（java 18 定义/2 实际调用边、kotlin 34 定义/3 实际调用边）两侧相同，说明既有跨家族消费者结构未增未减；但定义数远大于实际调用边数，且工具不解析接口分派，实际调用点是否覆盖模块 Hook 边界未知。运行时开关、平板/宽屏分支、服务端开关均未读到，不能判断模块安装器在真机上是否命中。

证据：E007, E000

#### 路径：player_java

- 状态：static_invoke_observed
- 变化：类数 853、Compose 方法 0、外部调用边 3091 与基线逐项相同，仅族指纹由 87598f9e… 变为 41f10566…（E007）。
- 可能影响：player_java_moss 定义 18、实际调用边 2 两侧一致，结构层面无新增消费者；但调用边存在不代表模块 Hook 绑定生效，模块侧 PlayerBuffer/PlayerSpeed/SponsorPlayer 等定位器命中情况仍需安装器复核。
- 验证：对两版同族类按 类名+方法体哈希 做差集，确认变化集中在哪些类；在真机 logcat 中核对模块定位器（PlayerSpeedLocator、SponsorPlayerLocator、PlayerPopupPromotionLocator）的解析日志与 hook 安装计数。
- 证据：E007, E000

#### 路径：player_kotlin

- 状态：static_invoke_observed
- 变化：类数 354、Compose 方法 0、外部调用边 477 与基线相同，仅指纹由 78304c71… 变为 31aeec0a…（E007）。
- 可能影响：player_kotlin_moss 定义 34、实际调用边 3 两侧不变；结构稳定不代表模块对 Kotlin 侧策略（PlayerCodecForce、PlayerCapability 等）已适配，运行时启用情况未知。
- 验证：抽样比对两版 Kotlin 族类的方法体哈希定位差异类，再在真机验证编解码强制与能力开关的生效路径。
- 证据：E007, E000

### danmaku

danmaku_legacy 在目标与基线两侧都是 classes=0、external_invoke_edges=0、evidence=absent，指纹为空集常量 4f53cda1…，说明该族在登记口径下两版都无静态调用证据，不能据此推断旧原生化弹幕页功能消失。danmaku_kotlin 两侧同为 118 类、2 个 Compose 方法，但外部调用边由 111 降为 110，指纹由 29343ccb… 变为 7daf9700…（E008），这是本单元唯一出现调用边数量变化的路径，需确认是调用点移除、DEX 重排还是重复包装层合并。danmaku_java_moss（22 定义/20 调用边）与 danmaku_kotlin_moss（46 定义/14 调用边）两侧相同。模块侧 DanmakuPurifyFeatureInstaller/Policy 的解析点与安装条件未在本轮读取，Compose 弹幕样式候选与已确认样式无法区分。

证据：E008, E000

#### 路径：danmaku_legacy

- 状态：absent
- 变化：目标与基线均无该类族静态调用证据（classes=0、evidence=absent、指纹为空集常量），无变化（E008）。
- 可能影响：模块若仍以旧弹幕类名为定位锚点，在该口径下缺少静态依据；但 absent 仅表示本族登记范围内未观测到调用边，不等于该页面或旧样式功能消失。
- 验证：用 smali 全量搜索旧弹幕类短名/包前缀确认是否被改名或迁移到其他族；在真机弹幕页触发后抓取模块定位失败日志。
- 证据：E008, E000

#### 路径：danmaku_kotlin

- 状态：static_invoke_observed
- 变化：类数 118、Compose 方法 2 不变，外部调用边 111→110（-1），指纹 29343ccb…→7daf9700…（E008）。
- 可能影响：减少 1 条外部调用边可能是调用点移除、DEX 重排合并或重复包装层消除；若为真实移除，依赖该入口的弹幕净化 Hook 可能不再被触发，需区分候选与已确认样式。
- 验证：按类名+方法体哈希比对该族两版差集，定位减少的调用边所属类与方法；再在真机弹幕页核对 DanmakuPurifyFeatureInstaller 的安装计数与被 Hook 方法调用次数。
- 证据：E008, E000

### story

story_native 在 9.23.0 仍为 static_invoke_observed：2064 类、39 个 Compose 方法、2189 条外部调用边，与基线三项计数完全一致，仅 fingerprint 由 5e093f61… 变为 eb24364c…（E009），因此只能记为结构哈希漂移，不能据此认定出现新竖屏样式或功能增减。story_kotlin 在两侧指纹同为 4f53cda1…、类数 0，属 absent；这只说明该命名层未命中任何类，既不能推出功能消失，也不能推出模块无需覆盖。模块侧登记了 HomeVerticalDetailFeatureInstaller/Routing、PlayerStoryFreeDataPromotionAccess、StoryActionIconsFeatureInstaller/Policy、StoryPurifyFeatureInstaller 等文件（E000 source_files），但本轮未读取其锚点与失败兜底实现，未读源码不得推断 Hook 覆盖，故保持 requires_installer_review、runtime_enabled 未知。已知缺口：指纹变化来源未定位；39 个 Compose 方法中是否含竖屏详情渲染入口未知；app/story/v1/StoryMoss 与 KStoryMoss 属 unregistered_protocol，其调用者是否落在 story_native 外部调用边内未确认；宽屏/平板与服务端开关是否切换另一套竖屏实现未读到运行条件。

证据：E009, E000, E013

#### 路径：story_native

- 状态：static_invoke_observed
- 变化：fingerprint 由 5e093f619410ca53… 变为 eb24364cb69d9cfa…，而 classes=2064、compose_methods=39、external_invoke_edges=2189 与基线取值逐项相同，表现为结构哈希漂移而非规模或入口数量变化（E009）。
- 可能影响：若漂移来自混淆改名或 DEX 重排，按名/按签名定位的竖屏详情安装器可能整体失配并回退到未 Hook 状态；若来自编译器或行内变化，宿主行为可能等价而模块侧无实际影响。两种解释当前均无法排除；module_coverage=requires_installer_review，runtime_enabled 未知。
- 验证：对前后两侧 story_native 做逐类方法体 sha256 交集比对，列出仅哈希变与真正方法体变化的类；再以 HomeVerticalDetailRouting 的锚点在 9230200 类列表做命中检查并记录回退分支；真机读取 Xposed 安装日志确认该 Installer 为 Installed、partial 还是未安装。
- 证据：E009, E000

#### 路径：story_kotlin

- 状态：absent
- 变化：两侧 fingerprint 同为 4f53cda18c2baa0c…，classes=0、compose_methods=0、external_invoke_edges=0，无变化（E009）。
- 可能影响：该层未命中类，无法判断竖屏详情的 Kotlin/MOSS 旁路是否存在、是否被其他家族取代；对模块的影响未知，需安装器复核确认模块是否另依赖未登记家族或协议别名。
- 验证：在 9230200 类列表中检索 HomeVerticalDetail 与 KotlinMoss/StoryMoss 相关符号及新竖屏 Compose 入口；若有命中则登记为候选家族并核对 installer 是否覆盖，若无命中则记录为家族分类口径缺口而非功能消失。
- 证据：E009, E000

### mine

mine 页两条登记路径均命中 static_invoke_observed。mine_native：205 类、6 个 Compose 方法、47 条外部调用边，三项与基线一致，fingerprint 由 fb84bc78… 变为 944ddd56…（E010）。mine_account_model：132 类、0 个 Compose 方法、44 条外部调用边，三项同样与基线一致，fingerprint 由 25425a52… 变为 e63bfae6…（E010）。计数不变说明大块样式增删未被反映，漂移性质需再辨；mine_account_model 的 0 Compose 方法提示该家族为数据/账户模型侧，漂移更可能来自字段顺序、常量池或方法体重排，但本轮未逐类核对，属未知。资源侧 added=0、removed=0、changed=1（E000），单一资源变更不足以解释组件语义变化，也不能排除新样式由服务端下发。模块侧登记 MineComponentFilterFeatureInstaller、MineComponentSnapshot、MineVipFeatureInstaller、HostMineReadingCard 及 MineComponentSnapshotHostBridge/QueryClient/Contract/Store（E000 source_files），其依赖的快照键名是否随宿主改名而变化本轮未读，无法断言影响面；unregistered_protocol 中 app/mine/v1/MineMoss、KMineMoss 未登记，是否为 mine_native 实际调用来源仍未确认。

证据：E010, E000, E014

#### 路径：mine_native

- 状态：static_invoke_observed
- 变化：fingerprint 由 fb84bc7832e3eedb… 变为 944ddd56f9201b59…，classes=205、compose_methods=6、external_invoke_edges=47 与基线一致（E010）；仅 1 个资源变更（E000），无资源增删。
- 可能影响：若漂移来自组件类型枚举或快照字段改名，MineComponentFilter 与 MineVip 安装器可能装不上，或装上后按旧键读取导致过滤不生效而表现为静默失效；若为编译器重排则影响有限。module_coverage=requires_installer_review，runtime_enabled 未知。
- 验证：比对前后 mine_native 方法体哈希定位变化类；将 MineComponentSnapshotQueryContract 的字符串键与宿主对应字段名逐项比对并输出命中/缺失清单；真机进入我的页读取快照回传，核对其组件集合与宿主实际渲染是否一致。
- 证据：E010, E000

#### 路径：mine_account_model

- 状态：static_invoke_observed
- 变化：fingerprint 由 25425a52c169f58e… 变为 e63bfae6b2ec1148…，classes=132、compose_methods=0、external_invoke_edges=44 与基线一致（E010），无结构规模变化。
- 可能影响：该家族为零 Compose 的模型侧，漂移可能影响账户、等级、会员字段的读取点，进而影响 MineVip 判定与阅读卡片数据来源；字段语义是否改变尚未读取，影响面未知。
- 验证：对该 132 类做前后字段表与方法签名对比，区分字段顺序/常量池重排与字段增删；检查 MineVipFeatureInstaller 所引用的模型字段名是否仍存在；真机核验会员状态与阅读卡片数值是否与实际账户一致。
- 证据：E010, E000

### F001：comment_compose 依赖硬编码形态匹配；目标新增 5 类身份未核实，follow/vote 层存在失配风险（未确认）
事实：comment_compose 目标 2140 类、基线 2135 类，compose 方法与外部调用边不变（E001/E019、E021/E022）。E021/E022 各 5 类抽样中出现的差异形态是 kntr.common.comment.route.__<hash>Kt 与 __<hash>Kt$annotationImpl$androidx_compose_runtime_Composable$0 这类编译器生成壳类（<clinit>/方法体为空），且同名 CardReportAction$CommentCardAllClick$Pos 的字段与方法签名逐项一致，仅方法体哈希不同——这更支持“新增类为合成/编译产物”，是原判断的直接反例方向。模块侧 CommentComposePurifyBridge（E013，sha256 6ab7905a…，摘录 truncated）确实以 KavaMemberLookup.classOrNull 按固定包名取 CommentModel/CommentVoteRenderer/CommentElementType，要求 VOTE 枚举常量存在，并对装饰构造器做参数与字段形态匹配，任一前置为 null 即整体返回 emptyMap，follow 层还会做全 null 构造实例的可空校准；因此一旦卡面装饰形态改变，该层可能整体缺席或 complete=false。但“5 个新增类就是导致失配的原因”目前无证据，新增类全限定名未读全（抽样上限 5），也未验证目标中 CommentVoteRenderer/装饰构造器是否仍可解析。推断：形态匹配失效是一个真实的运行期风险，但触发条件应为“装饰或渲染类形态变更”，与本次类数 +5 是否相关仍未知。
反例与替代解释：若差集显示新增 5 类全为 __<hash>Kt 壳类或 annotationImpl 合成类（E021/E022 的抽样方向），则硬编码形态匹配不受影响，本项应降为低风险或驳回；反之若新增类中有 card.model 下的模型/装饰类替换，风险显著上升。若反射实际命中并上报 Installed(complete=true)，推断亦推翻。仅凭计数 +5 而无类身份证据不足以支撑任何失效判断。
建议：1) 按名枚举 comment_compose 在目标与基线的类名全集做差集，取出确实新增的 5 个类全限定名，判定是否落在 card.model/card.store 等业务包；2) 对目标 APK 以 decompile_class 读取 CommentVoteRenderer 与 follow 装饰类，核对构造器字段数与字段描述符是否仍为四非原生字段；3) 真机安装后查日志中 comment.compose.follow / vote / quick_reply 的安装计数与缺项原因码，区分 emptyMap 早退与部分挂钩。
证据：E001, E019, E013, E021, E022

### F002：动态页三族计数全等仅指纹变化；DynamicPurifyFeatureInstaller 按方法名定位 Moss 边界，需按名复核而非依赖结构哈希
事实：dynamic_legacy 2020/53/1444、dynamic_opus 889/41/267 与基线逐项相同，dynamic_compose 905→906 而 compose 方法与调用边不变，三族均仅指纹变化（E002/E020），符合 DEX 重排/混淆改名/编译变化的解释，不能作为新样式或失效证据。模块侧 E014（sha256 74f8c301…，摘录 truncated）显示 DynamicPurifyFeatureInstaller 用 resolveClass("dynamic.purify.moss", DYNAMIC_MOSS_CLASS) 定位 Moss 类，再按 FEED_METHODS/ROOT_FEED_METHODS 中的方法名解析同步 executeDynAll 与异步 dynAll，非 rootApplicable 的 feed 不追加 root 过滤，解析为 null 的 feed 会被静默跳过；类注释记载的版本核对只到 9.7.0–9.11.0，未覆盖 9230200。推断：类数不变而指纹变，最常见是重排/改名；但若方法名或参数签名调整，解析会静默少挂边界，表现为 installed 计数下降而非报错，这是最值得先排除的失效模式。注意 FEED_METHODS/ROOT_FEED_METHODS 常量全文未读到，KotlinDynamicMossWatch 的 K 版方法名来源仅为注释描述，未读其常量集合。
反例与替代解释：若方法名与签名逐字一致，则指纹变化来自改名或重排，边界仍可命中，本项可降级为已排除。若模块对缺失 feed 有兜底（例如 root 级别强制覆盖），则“静默少挂”不成立。若 Opus/图文卡片实际走 CampusMoss/TribeeMoss 等未注册协议而非 DynamicMoss，则失效点不在本安装器而需另立验证（与 F003 相关但不重复）。
建议：1) 按名读取目标 APK 中 DYNAMIC_MOSS_CLASS 的 dynAll/executeDynAll 与 K 版包装（*MossKtxKt）方法签名，与模块 FEED_METHODS/ROOT_FEED_METHODS 逐条比对；2) 用 module_source 读完两常量的完整定义，确认是否含 Opus/图文 feed；3) 真机观察 partial/Installed 计数与各 capability 的 reported 状态，区分“解析为空”与“已挂但未触发”。
证据：E002, E020, E014

### F003：共同协议跨家族消费者未登记：ReplyMoss/DynamicMoss 与 v2 Opus 协议游离于登记矩阵之外
事实：comment_java_moss 为 50 定义/50 调用边，comment_kotlin_moss 为 130 定义/25 调用边；dynamic_java_moss 134/134，dynamic_kotlin_moss 382/27（E001/E002）。同时未注册协议清单包含 comment 侧的 ReplyMoss、KReplyMoss，动态侧 DynamicMoss、v2 OpusMoss/KOpusMoss、CampusMoss、TribeeMoss、mall v1 OpusMoss 等。定义数远大于调用边说明大量协定成员在目标中无已观测实际调用方，而真正承担跨家族消费者角色的共同协议可能落在未登记集合里。推断：仅按已登记 Moss 家族判断覆盖会低估盲区；Opus 与校园/三方卡可能通过不同 protobuf 协议消费，而模块只有一个 DynamicMoss 边界。注意 absent 不等于功能消失，未登记的调用边也不等于无调用者。
反例与替代解释：若这些未注册协议在目标中仅有生成定义而无业务调用端点，则不构成盲区；若 biz 侧仅通过 DynamicMoss 统一入口消费所需卡片，跨家族风险被推翻。服务端 A/B 无结构变化时静态不可见，故本项只能停在 needs_runtime。
建议：对 ReplyMoss/KReplyMoss、v2 OpusMoss/KOpusMoss 各取实现类与至少 2 个实际调用端点，确认是否存在绕过已登记边界的消费者；真机抓取综合页、视频页、Opus 图文页的响应路径，比对是否都经过已被 hook 的 dynAll 边界。
证据：E001, E002, E014

### F004：search_kotlin_moss 的可见调用集中于 search_compose 仓库层，模块解析点需按方法逐个核对
事实：search_kotlin_moss 在目标与基线均为 52 个定义、18 条实际调用边（E004）；协议深挖（E016）给出 total_callers=18，调用者样本均属 search_compose 家族仓库类，例如 kntr/app/search/aggregate/repository/a 的 b 方法内构造 KSearchMoss 并调用 searchOGV。推断：搜索协议至少存在 Compose 侧仓库层消费者，若模块只按单一方法名或只覆盖 Java MOSS 解析，部分 sub-tab 的净化可能静默不生效。反例/替代解释：caller_samples 为有界截断样本，未逐条核完 18 条边，其余边是否落在 search_native 未知；本次未读模块 KotlinMossChannel 与搜索净化安装器源码，“模块解析点未覆盖”仅为待查假设；调用边存在不代表运行时启用。
反例与替代解释：若全量调用边全部落在 search_compose 且模块解析点已覆盖 searchOGV/searchComic/searchAll/searchByType，则此风险降级为安装器确认未知；若发现 search_native 也有调用边，则需另开原生路径复核。
建议：取全 18 条调用边并逐条标注宿主方法签名，与模块 KotlinMossChannel 及搜索净化安装器的解析点集合求差；真机进入综合/漫画/番剧搜索 sub-tab，用模块观测日志确认每个 MOSS 方法命中；不要用 52/18 推导覆盖率。
证据：E004, E016

### F005：home_new_frame 与 home_legacy 的切换按 frameSwitch 注释所述并存，静态指纹差未证新样式
事实：home_legacy（417/65/293）与 home_new_frame（66/11/60）在基线与目标计数逐项相同，仅指纹不同（E003）；home_new_frame 样本仍为 tv/danmaku/bili/khome/vm/HomeFrameViewModel 的 dispatchAction 与 map 协程内部类、无 Compose 签名（E015）。HomeFrameTabLocator 注释（E018）记录宿主 MainActivityV2 按 frameSwitch 二选一：屏幕档位 large/medium、服务端 dd.use_new_home_frame 或 SP sp_key_new_home_frame_test 任一为真即走新框架，但该注释针对 8.92.1–9.12.0 宿主，未在 9230200 上验证。推断：指纹变化可由混淆改名/DEX 重排/编译器参数解释，当前不构成新样式证据；若切换机制在 9230200 仍成立，则两条路径是并存栈，只在手机档位验证的结论不能外推到平板。反例：样本仅两类，不能代表全部 66 类；宿主也可能已在新版本改变 frameSwitch 条件。
反例与替代解释：若类差集为空且方法体哈希差异只出现在枚举/合成类，则指纹变化可判为混淆/重排噪声；若出现新增 Compose 签名或新类，则需要按新样式候选重新评估。
建议：用 family_evidence 对两家族两侧取类差集与方法体哈希差集以区分改名与真实改动；真机分别在手机与平板/宽屏档位采集 frameSwitch 结果与底栏/顶栏页签渲染，确认哪条路径实际启用并记录模块安装结果。
证据：E003, E015, E018

### F006：HomeFrameTabLocator 与 SearchHomeRecommendLocator 均为有界反射定位，定位成功不等于 Hook 生效
事实：HomeFrameTabLocator 先用未混淆锚点 tv.danmaku.bili.khome.vm.HomeFrameViewModel 的字段泛型两跳收集候选，再以 serialName tv.danmaku.bili.khomeapi.frame.HomeTabData 精确比对，缺 default_selected 时返回 Failed 以保留默认页签（E018）。SearchHomeRecommendLocator 以 SearchSquareType/SearchReferral$Guess 为泛型元素，按 discover 包短名（a–z 加未混淆的 SearchDiscoverViewModel）加单字符后缀（a–z 与 0–9 两套等价槽位，注释称 27 个宿主样本均未出现双字符后缀）有界枚举投递宿主与状态点，并用 singleOrNull 去歧义，安装期约 700 次类加载探测且结果进入类缓存（E017）。推断：定位机制对混淆名鲁棒，但 resolve/locate 成功只说明候选唯一，Hook 能否挂上取决于安装器与真机状态；候选歧义会使定位失败，其后果在本次未读的 locate 实现全文里，属未知。反例/替代解释：定位失败也可能源于宿主真实结构与锚点不符，而非混淆；定位成功也不排除安装器阶段因签名条件不匹配而 Skipped。
反例与替代解释：若 9.23.0 实测两定位器都返回 Found 且 hookCount 与基线一致，则本条降级为待真机验证；反之若返回 Failed(missing-tab-data/tab-item-shape 或 delivery 候选歧义)，则说明结构变化确实改变了定位前提。
建议：真机采集两定位器返回值（Found/Failed reason/Absent）与 deliveryCandidateCount，并在 9230200 上对 discover 包与 khome 包做候选唯一性核对；将 Failed 原因与安装器日志 hookCount 配对，不把定位成功写成适配通过。
证据：E017, E018

### F007：detail 两族 theseus 计数与协议计数均未变化、仅指纹漂移，暂按混淆/重排解释，不作新样式或签名不变的结论
事实：E005 显示 detail_theseus_ugc 目标与基线均为 1590 类/22 Compose 方法/494 外部调用边，detail_theseus_united 均为 3776/61/3617，detail_java_moss 32 定义/30 边、detail_kotlin_moss 76 定义/34 边两侧相同，只有家族指纹变化（24380c8b…→85c0200f…、3c6a9dce…→2935a641…）；detail_legacy 两侧均为空集哈希 4f53cda1…。推断：这一组合与 R8 改名、DEX 顺序重排、方法体常量/字符串调整相容，因此不构成新增样式或调用路径切换的证据；同理也不构成签名与成员形态未变的证据。潜在影响方向：模块侧存在“按类名解析、缺失即静默降级”的实现（E013 CommentComposePurifyBridge：CommentModel 缺失即返回 emptyMap，投票路径按参数类型含 Composer 的 void 方法过滤），该文件属跨页读取的通用依据，并未证明 detail_theseus_ugc/united 两族中存在同名类被解析到；DetailModulePurify/DetailUnitedModulePurify/DetailUnitedPresentationPurify/HomeVerticalDetailRouting 等文件未在本轮读取，匹配条件未知。未知：两侧同名类的方法签名与方法体差集、旧原生详情命名空间是否被抽取口径遗漏、真机命中家族与 InstallResult、服务端样式与平板/宽屏切换条件。源码快照 working_tree_dirty=true，仅 E013 有可核对哈希。
反例与替代解释：可推翻本推断的证据：(a) 两侧同名类方法签名集合存在差异（新增/删除/参数类型变化），则属真实结构变化而非纯漂移；(b) 漂移集中在单一 ui 包且伴随行为差异的常量变化，可能对应以复用类落地的新样式；(c) 真机日志显示两族均无类被解析到，说明缺口在抽取口径而非 APK 结构；(d) absent 的 detail_legacy 亦可能只是命名空间未覆盖，而非旧路径消失。
建议：以方法签名与方法体哈希为单位、而非家族整指纹，对 detail_theseus_ugc/united 两侧同名类做差集，定位漂移是改名、重排还是签名变化；按名读取 DetailModulePurifyFeatureInstaller、DetailUnitedModulePurifyFeatureInstaller、DetailUnitedPresentationPurifyFeatureInstaller 的解析条件，标出依赖短名或字段序的点。真机在手机与平板/宽屏分别进入视频详情（含合集、UP 推荐、带货模块）与评论区，采集 InstallResult 的 hookCount/complete 与选中家族日志，作为唯一启用证据。
证据：E005, E013

### F008：pgc 两族计数不变，但 pgc_view_moss 仅 7/14 边、pgc_player_moss 仅 3/12 边，兜底覆盖与定位条件仍未知
事实：E006 显示 pgc_legacy 目标 215 类/0 Compose 方法/251 外部调用边、pgc_theseus 1579/70/732，两侧逐项与基线相同，仅指纹分别由 90b9274f… 变为 cb14eae4…、由 1971813d… 变为 8a918059…；pgc_view_moss 14 定义只有 7 条实际调用边、pgc_player_moss 12 定义只有 3 条，两侧同样不变。推断：协议定义数与调用边数不是同一单位，低边数可能来自 KTX 协程包装、匿名 MossResponseHandler 回调或抽取未连边，而不是“无人调用”；因此“模块依赖 Moss 边界净化时的兜底是否完整”仍不可判定。另一风险方向是 PgcAutoActivityPopupLocator/Policy 依赖具体类与成员形态定位，成员重排或构造器参数序变化不会被顶层计数反映，但本轮未读取 pgc 相关源码（快照 working_tree_dirty=true，未取得这些文件哈希），故定位失败或误命中只能列为未知。限制：pgc 页服务端开关、A/B 分桶与平板/宽屏切换条件均未读到，server-controlled 样式在静态结构上可能完全不可见。两条路径 runtime_enabled=unknown、module_coverage=requires_installer_review，不给通过结论。
反例与替代解释：可推翻本推断的证据：(a) caller 列表显示缺失边都能归到既有 KTX 包装或匿名回调，则缺口只是抽取口径；(b) 真机两种尺寸档位均命中同一族且弹窗/推广被拦，则覆盖面成立；(c) 真机出现结构矩阵外的容器类，说明存在未登记的 Theseus 子样式；(d) 若两侧类样本字段表与构造器参数序完全一致，则指纹漂移应归因于改名/重排而非定位形态变化。
建议：补 pgc 专属取证：按名读取 pgc 的 Moss 协议（ViewMoss/PlayerMoss 及 K 版）的 caller 列表，确认缺失边是否全落在 KTX 协程包装层与匿名回调；对 pgc_legacy/pgc_theseus 两侧做类样本字段表与构造器参数序对比，锁定指纹漂移集中类；按名读取 PgcAutoActivityPopupLocator/PgcAutoActivityPopupPolicy 与 PGC 净化安装器，列出依赖短名、字段序、返回类型的解析点。真机在手机与平板/宽屏分别进入番剧详情与播放页，记录弹窗 Hook 安装结果、被拦截弹窗类型与命中族，并记录服务端下发样式字段。
证据：E006

### F009：danmaku_kotlin 外部调用边减少 1，需区分真实调用点变化与重排/包装层合并
事实：danmaku_kotlin 在 9230200 与 9230100 之间类数（118）与 Compose 方法数（2）不变，但外部调用边由 111 降为 110，族指纹由 29343ccb… 变为 7daf9700…（E008）。同页两条 Moss 协议（java 22/20、kotlin 46/14）两侧统计相同，说明协议边界未增未减，变化集中在类族内部调用结构。推断：减少的这条边可能来自调用点被删除、DEX 方法重排导致的边去重，或同一逻辑从双层包装收敛为单层调用；工具不解析接口分派，也不能证明运行时启用。模块的 DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 解析点本轮未读取源码，Hook 覆盖无法据此判断。
反例与替代解释：若能按类名+方法体哈希找到该边所属的唯一类且其方法体语义变化（如调用被内联或删除），指向真实调用点变化；若差异仅出现在类排序/重复包装层（等价方法体出现两次变为一次），则指向重排或包装层合并，属样式无关噪声；若差异类属于未被模块引用的弹幕渲染子包，则对模块影响可忽略。
建议：对该族两版做 类名+方法体哈希 差集，列出减少边所属的类与方法签名；随后在真机弹幕页验证净化开关关闭/开启两种状态下被 Hook 方法的调用计数，确认该入口是否仍被实际走到。
证据：E008, E000

### F010：player 两族与 Moss 调用边逐项不变、仅指纹变化，优先按重打包差异处理
事实：player_java（853/0/3091）与 player_kotlin（354/0/477）的类数、Compose 方法数、外部调用边数在 9230200 与 9230100 之间完全相同，只有族指纹分别由 87598f9e…、78304c71… 变为 41f10566…、31aeec0a…（E007）；player_java_moss（18/2）与 player_kotlin_moss（34/3）两侧一致。样本体积差仅约 73KB（E000），符合常量池/DEX 布局或编译器输出变化量级，而非新增播放器样式。推断：结构哈希变化不足以支持"播放器样式变化"结论，但也不能反证无变化——指纹对非语义改动同样敏感。运行时启用、平板/宽屏分支与服务端开关均未读到，模块 PlayerBuffer/PlayerSpeed/SponsorPlayer 等定位器在真机的命中情况未知。
反例与替代解释：若差集显示变化类全部为常量/排序/编译产物差异且方法体哈希一致，则可推翻"样式变化"推断；若差集出现 PlayerCapability/Codec 相关类的方法体变化，则需升级为真实调用路径变化候选；若真机日志显示定位器解析失败，则问题在安装器覆盖而非静态结构。
建议：以指纹变化为线索做类级方法体哈希差集，明确差异类清单；再在真机播放页分别验证缓冲、倍速、赞助跳过的 Hook 安装日志与调用计数，并与基线 APK 对照同一操作序列，最后才判定是否存在适配影响。
证据：E007, E000

### F011：story/mine 三家族指纹齐变而计数不变：先排除混淆改名/DEX 重排，勿当作新样式
事实：story_native（2064 类 / 39 Compose / 2189 边，E009）、mine_native（205 / 6 / 47）、mine_account_model（132 / 0 / 44，E010）在 9230200 与 9230100 的 classes、compose_methods、external_invoke_edges 三项逐项相同，仅 fingerprint 不同。旁证：comment_compose 曾出现 classes 2140 vs 2135 而 Compose 方法与外部调用边均为 178 / 1138 的情形（E011/E012），说明三类计数对类级增删之外的改动并不敏感；同时该家族同一枚举样本 CardReportAction$CommentCardAllClick$Pos 在两侧字段表与 7 个方法签名完全一致，方法体哈希却由 7f82ed81… 变为 ee850a22…（E012 vs E011），说明常量池、内联或编译产物差异同样会改变方法体哈希。推断：本单元三处漂移既可能来自重排/改名/编译变化，也可能是被计入口径掩盖的局部改动，静态证据无法区分；三家族均 runtime_enabled=unknown、module_coverage=requires_installer_review，真正需要验证的是安装器锚点命中率与回退分支，而非页面样式是否存在。待真机验证。注意 E011/E012 来自评论区，仅作方法论参照，不能直接外推到 story/mine。
反例与替代解释：若类名差集为空且同名类字段与签名一致、仅方法体哈希变，则支持"无新样式、仅编译产物差异"解释，与 E011/E012 的枚举样本现象一致。若类差集非空且集中在竖屏详情渲染或我的页组件枚举上，则倾向样式候选，但仍需安装器锚点核对。若指纹差异伴随锚点类被改为全新短名，则该家族可能已迁移而非单纯重排，需登记为候选并核对兜底分支。
建议：第一步按类名做两侧差集，先分离"类名集合变化"与"同名类内容变化"两份清单；第二步对同名类做字段表与方法签名比对，方法体哈希差异不得单独作为样式证据；第三步把确有签名或字段变化的类对应到 HomeVerticalDetailRouting / HomeVerticalDetailFeatureInstaller、MineComponentFilterFeatureInstaller、MineVipFeatureInstaller 的锚点判定条件；最后真机采集安装日志（Installed/partial/hookCount 与失配原因码）作为唯一启用证据。
证据：E009, E010, E011, E012

### F012：mine 快照/组件过滤的字段名与数据来源均未取证，静默失效仅为待验证假设
事实：mine_native 与 mine_account_model 均 static_invoke_observed，runtime_enabled 未知，module_coverage=requires_installer_review（E010）；两家族计数与基线一致、仅 fingerprint 变化，fingerprint 由 fb84bc78… → 944ddd56…、25425a52… → e63bfae6…。模块侧登记了 MineComponentSnapshot（含 HostBridge / QueryClient / QueryContract / Store）、MineComponentFilterFeatureInstaller、MineVipFeatureInstaller 与 HostMineReadingCard（E000 source_files 清单，仅文件名，未读内容）。预取中 mine. protocols 两侧为空，未提供 MineMoss / KMineMoss 的调用者样本，故该协议是否为我的页实际数据来源未知。推断（非事实）：若宿主对组件类型枚举或账户/会员字段改名，按旧名解析的过滤或会员判定可能不命中并回退为原样展示，形成"开了却不生效"；但本轮未读源码，该机制、触发点与兜底分支均未证实。待真机验证：快照回传的组件集合与宿主实际渲染是否一致、安装结果为 Installed 还是 partial。
反例与替代解释：若锚点与字段名在目标版全量命中，则失效假设被推翻，fingerprint 漂移更可能来自编译产物差异（与 E011/E012 中同签名不同方法体哈希的现象一致）。若宿主已改用未登记协议数据源，则失效原因在协议边界而非字段名，需先补 mine 侧协议调用者取证。若真机快照与渲染一致或安装结果为 Installed 且 hookCount 符合预期，则当前假设不成立。
建议：按名重读 MineComponentSnapshotQueryContract、MineComponentSnapshotStore、MineComponentFilterFeatureInstaller 与 MineVipFeatureInstaller，输出锚点/字段名清单及其不命中时的回退分支，再与 9230200 / 9230100 的 mine 两侧类差集逐项比对；真机在我的页触发快照回传并比对渲染结果，同时记录安装结果与失配原因码。在取得字段名命中清单前不得断言存在或不存在静默失效。
证据：E010, E000

## 重点项独立复核

同一模型以独立上下文复核；不代表人工审查或真机验收。

### 复核页面：comment
评论区五条登记路径（comment_legacy_v2、comment_native_legacy、comment_native_next、comment_native_exp3、comment_compose）在 targets 9230200 对 baseline 9230100 上类数、compose 方法数与外部调用边逐项相同（495/0/730、46/0/128、4/0/13、11/0/18、2140 vs 2135/178/1138），仅结构指纹变化（E001、E019、E021、E022）。按“结构哈希变化不等于新样式”口径，只能判为待复核的结构或调用路径标记变更，不能确认样式翻新或未变。E021/E022 抽样显示同名类（CardReportAction$CommentCardAllClick$Pos 字段与方法签名一致）方法体哈希不同，且目标多出 __…Kt 与 annotationImpl 空壳类，符合编译器/合成类变化而非新 UI 家族的解释，但样本仅 5 个类，不能代表 2140 类全集。模块侧 CommentComposePurifyBridge（sha256 6ab7905a…，E013，truncated）依赖 kntr.common.comment.card.model.CommentModel、CommentVoteRenderer、CommentElementType.VOTE 与 follow 装饰 a/b/c/d 四非原生字段形态匹配，任一失配即返回空 map 或 Skipped，静态阶段无法判定是否命中。协议侧 comment_java_moss 50/50、comment_kotlin_moss 130/25（E001），未注册清单含 ReplyMoss/KReplyMoss，跨家族消费者与安装器兜底均未取证；全部路径 runtime_enabled=unknown、module_coverage=requires_installer_review，本报告不作适配通过结论。
证据：E001, E019, E013, E021, E022

### 复核页面：dynamic
动态页三条登记路径（dynamic_legacy、dynamic_compose、dynamic_opus）目标与基线计数逐项相同（2020/53/1444、906 vs 905/133/449、889/41/267），仅指纹变化（E002、E020）。dynamic_legacy 含 53 个 compose 方法，说明旧栈内已混编 Compose，新旧栈是并存关系，但切换条件（frameSwitch 式屏幕档位、服务端开关、A/B 分桶）本轮未读到运行条件，记为未知；dynamic_compose 单类增量更可能是合成/包装类，不构成新样式证据。模块侧 DynamicPurifyFeatureInstaller（sha256 74f8c301…，E014，仅前缀可读）以 resolveClass 定位 Moss 类并按 FEED_METHODS/ROOT_FEED_METHODS 方法名解析同步 executeDynAll 与异步 dynAll（含 *MossKtxKt 协程包装），只对 rootApplicable 追加 root feed；其注释中的版本核对仅覆盖 9.7.0–9.11.0，未覆盖 9230200，且 FEED_METHODS/ROOT_FEED_METHODS 常量尾部在摘录中被截断，是否能覆盖 Opus/图文 feed 未确认。协议侧 dynamic_java_moss 134/134、dynamic_kotlin_moss 382/27（E002）；未注册清单包含 DynamicMoss、v2 OpusMoss/KOpusMoss、CampusMoss、TribeeMoss、mall v1 OpusMoss 等，跨家族共同协议消费者与 KotlinDynamicMossWatch 的 K 版方法名集合是否包含 Opus 入口均未取证。三路径 runtime_enabled=unknown、module_coverage=requires_installer_review，不作适配通过结论。
证据：E002, E020, E014

### 复核页面：home
home 页登记两条并存栈：home_legacy（417 类/65 Compose 方法/293 外部调用边）与 home_new_frame（66/11/60）。E003 预取显示两侧三项计数逐项相同，仅指纹不同（home_legacy 2e93ed14…→b5921b0d…；home_new_frame 8ebdb981…→659cde37…），因此当前没有结构级新样式证据，指纹差异同样可由混淆改名、DEX 重排或编译器参数变化解释。home_new_frame 的样本（E015）仍为 tv/danmaku/bili/khome/vm/HomeFrameViewModel 及其 dispatchAction/map 内部类与协程续体，未见新 Compose 签名，支持“指纹漂移而非新样式”的推断，但样本仅两类，不能外推到全部 66 类。切换条件方面，HomeFrameTabLocator 注释（E018）记录宿主 MainActivityV2 按 frameSwitch 二选一：屏幕档位 large/medium（平板/宽屏）、服务端 dd.use_new_home_frame 或 SP sp_key_new_home_frame_test 任一为真即走新框架（该注释为模块作者对 8.92.1–9.12.0 宿主的记录，非对 9230200 的实测）；两条路径为并存关系，平板验证不能外推到手机档位。定位器以未混淆锚点 HomeFrameViewModel 字段泛型两跳收集候选、以 serialName tv.danmaku.bili.khomeapi.frame.HomeTabData 精确比对，缺 default_selected 时返回 Failed 保留默认页签，构成对新框架结构变化的既有兜底，但定位成功不等于 Hook 生效。home_legacy 与两路径的安装器覆盖均为 requires_installer_review、runtime_enabled=unknown，本次未读任何安装器源码，也未对 home_legacy 取样，属明确缺口。
证据：E003, E015, E018

### 复核页面：search
search 页登记 search_native（1149 类/1 Compose 方法/4085 外部调用边）与 search_compose（1538/354/1107）。E004 显示两侧三项计数完全一致，仅指纹不同（f4d33268… vs 3c742345…；ac8ed33f… vs 01be93a2…），当前无结构级新样式证据，更符合混淆/重排解释。协议侧 search_java_moss（24 定义/23 调用边）与 search_kotlin_moss（52/18）两侧同值，说明协议签名集合未见增删；定义数与调用边数不是同一单位，不可相除得覆盖率。E016 给出 search_kotlin_moss 的 total_callers=18 及前若干调用者样本，可见调用全部落在 search_compose 家族仓库类（如 kntr/app/search/aggregate/repository/a 的 b 方法内构造 KSearchMoss 并调用 searchOGV），但样本被截断，无法逐条确认 18 条边的宿主方法全集，也无 search_java_moss 的调用者样本，因此“Java MOSS 无 Compose 侧消费者”与“18 条边全在 Compose 侧”均属未完整验证的推断。E017 显示 SearchHomeRecommendLocator 以 SearchSquareType/SearchReferral$Guess 为泛型元素、按 discover 包短名（a–z 加 SearchDiscoverViewModel）与 a–z/0–9 共 36 个嵌套后缀有界枚举投递宿主与状态点，依赖 singleOrNull 去歧义，注释自述约 700 次类加载探测且仅在安装期执行一次；该机制对混淆名鲁棒，但 locate 成功只证明候选唯一，不代表 Hook 生效，二次解析与安装器覆盖未读。search_native 未取样、搜索页其他 Compose 组件与回包以外消费者均为未知。
证据：E004, E016, E017

### 复核页面：detail
复核 detail 页三条登记路径。detail_legacy 目标与基线均为 0 类/0 Compose/0 边，指纹同为 4f53cda1…（空集哈希），E005 两侧一致，status 只能保留 absent，且 absent 不等于旧原生详情页功能消失，抽取口径缺口未排除。detail_theseus_ugc 与 detail_theseus_united 在 E005 中两侧计数逐项相同（1590/22/494、3776/61/3617），仅指纹变化（24380c8b→85c0200f、3c6a9dce→2935a641），协议侧 detail_java_moss 32/30、detail_kotlin_moss 76/34 也两侧相同，支持“暂不判新样式”的结论，但不能外推到签名未变。E013（CommentComposePurifyBridge，sha256 6ab7905a…）属跨页读取，其“类缺失返回 emptyMap、按含 Composer 参数类型的 void 方法过滤”为通用降级逻辑，不是 detail_theseus 族直接证据；E011/E012（comment_compose 家族）与 E014（动态页安装器）与 detail 两族无关，属归属可疑引用。三条路径 runtime_enabled 均 unknown、module_coverage 均 requires_installer_review，不得给通过结论；服务端样式开关与平板/宽屏切换条件未读到，保持未知。
证据：E005, E013

### 复核页面：pgc
复核 pgc 页两条登记路径。E006 显示 pgc_legacy 目标 215 类/0 Compose/251 边、基线同值，指纹 90b9274f→cb14eae4；pgc_theseus 目标 1579/70/732、基线同值，指纹 1971813d→8a918059；pgc_player_moss 12 定义/3 边、pgc_view_moss 14 定义/7 边两侧一致。据此只能得到“本 build 无新增类、无新增 Compose 组件、无新增协议定义”的事实，以及“漂移更可能来自混淆/重排/方法体常量”的推断，不能证明签名或成员形态未变。E016、E017、E018 属 home/search 页证据，不能作为 pgc 页 Moss 边缺口或尺寸档位判断的依据，已在发现处置中排除；pgc 缺口只能引用 E006 并明确“缺 pgc 协议 caller 列表取证”。pgc_legacy 旧原生路径在 PgcAutoActivityPopupLocator/Policy 侧按类与成员形态定位，本单元未读到匹配条件（快照 working_tree_dirty=true，未取到 pgc 相关文件哈希），定位失败风险只能列为未知。两路径 runtime_enabled=unknown、module_coverage=requires_installer_review，服务端 A/B 与尺寸档位条件未读到，静态不可见部分不得宣称已穷尽。
证据：E006

### 复核页面：player
复核结论：player_java 与 player_kotlin 在 9230200 与 9230100 之间类数（853/354）、Compose 方法数（0/0）、外部调用边数（3091/477）逐项相同，仅族指纹变化（E007）；两族 Moss 定义/实际调用边（18/2、34/3）两侧一致。样本体积差约 73KB（E000），量级符合常量池/DEX 布局或编译输出变化，不足以支撑“播放器新样式”或“适配失效”任一结论。指纹对非语义改动同样敏感，结构哈希变化既不能证明新样式，也不能证明无变化。两路径 evidence 均为 static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review，静态调用存在不证明真机启用，也不证明模块 Hook 生效。预取为每族 2 个类样本、每协议 4 个 caller 样本的有界摘录，未做全量类差集；平板/宽屏分支、服务端开关与播放器运行时切换条件本轮均未读到，保持未知。模块侧 PlayerBuffer/PlayerSpeed/SponsorPlayer/PopupPromotion 定位器源码本单元未读取，故不推断其 Hook 覆盖。
证据：E007, E000

### 复核页面：danmaku
复核结论：danmaku_legacy 两侧 classes=0、external_invoke_edges=0、evidence=absent、指纹为空集常量（E008），登记口径下两版均无静态调用证据；absent 不等于旧弹幕功能消失，也可能是改名、迁移或抽取口径缺口。danmaku_kotlin 两侧 118 类、2 个 Compose 方法，但外部调用边 111→110、指纹 29343ccb…→7daf9700…（E008），为本单元唯一计数变化路径，需区分真实调用点减少、DEX 重排/边去重与重复包装层合并。两族 Moss（22/20、46/14）两侧一致，说明协议边界未增未减。四路径全部 static_invoke_observed/absent、runtime_enabled=unknown、module_coverage=requires_installer_review，未宣称适配通过；预取仅每族 2 类样本与每协议 4 caller 样本，未做全量差集。DanmakuPurifyFeatureInstaller/Policy 与 KotlinMossChannel 源码本单元未读取，故不推断 Hook 覆盖；Compose 弹幕样式候选与已确认样式尚无法区分，服务端下发变体静态不可见。
证据：E008, E000

### 复核页面：story
story 页两条登记路径经复核与预取证据 E009 一致：story_native 在目标 9230200 为 2064 类 / 39 Compose 方法 / 2189 外部调用边，基线 9230100 三项逐项相同，仅 fingerprint 由 5e093f61… 变为 eb24364c…，属结构哈希漂移，不能据此判为新竖屏样式或功能增减；evidence=static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，故不作任何适配结论。story_kotlin 两侧均为 classes=0、compose_methods=0、external_invoke_edges=0、fingerprint=4f53cda1…，evidence=absent，只能说明该命名层未命中任何类，既不等于页面功能消失，也不等于模块无需覆盖，存在归类口径缺口。草稿评估中引用的 app/story/v1/StoryMoss/KStoryMoss 未登记协议与竖屏详情 Installer 文件清单来自 E000 种子，本轮 E000 快照仅提供 source_files 清单而未读到锚点实现，故未读源码不推断 Hook 覆盖。宽屏/平板与服务端开关条件下是否切换另一套竖屏实现仍未知，需按补证任务核对。
证据：E009, E000

### 复核页面：mine
mine 页两条路径复核后与 E010 一致：mine_native 目标为 205 类 / 6 Compose 方法 / 47 外部调用边，mine_account_model 为 132 类 / 0 Compose 方法 / 44 外部调用边，两家族三项计数与基线逐项相同，仅 fingerprint 分别由 fb84bc78… → 944ddd56…、25425a52… → e63bfae6…，表现为结构哈希漂移而非规模变化；两路径 evidence 均为 static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review，不得标记为通过。资源侧 added=0/removed=0/changed=1（E000），单一资源变更既不能解释组件语义变化，也不能排除服务端下发样式。mine_account_model 为零 Compose 的模型侧，其漂移更可能来自字段顺序、常量池或方法体重排，但本轮未逐类核对，属未知。模块侧登记的 MineComponentSnapshotQueryContract/Store/QueryClient/HostBridge、MineComponentFilterFeatureInstaller、MineVipFeatureInstaller、HostMineReadingCard 只在 source_files 清单中出现，本轮未读其键名与兜底实现，故 F012 的"静默失效"只能作为待验证假设，不得外推；预取未提供 mine 侧 MineMoss/KMineMoss 调用者样本（protocols 两侧为空），该协议是否为本页数据来源仍未知。
证据：E010, E000

- F001 / revised：事实基础成立：E001/E019 证实 comment_compose 由 2135→2140 类且 compose 方法与调用边不变；E013 读到 CommentComposePurifyBridge 的硬编码包名与 a/b/c/d 四非原生字段、全 null 构造校准逻辑，失配时返回 emptyMap/Skipped。但原稿把“5 个新增类可能使 follow/vote 层 Skipped”写成倾向性判断过强：E021/E022 抽样显示目标多出的类是 __1278d91e…Kt / __194bc9d5…Kt 这类编译器生成壳类（方法体为空、annotationImpl 合成类），并且同名 CardReportAction 枚举字段与方法签名逐项一致，这恰恰是“新增类为合成类”的反例方向，概率上应先按编译产物解释。另外原稿分析中“可空实例校准”“返回 Skipped("missing-compose-structure")”等具体措辞在 truncated 摘录中未逐字读到，需降为条件性描述。修订为保持候选级别，把结论改成“新增类身份未核实，形态匹配存在失配风险”，并把 5 类全限定名核对、装饰类字段形态实测、日志计数作为前置证据。（E001, E019, E013, E021, E022）
- F002 / revised：核心事实成立：E002/E020 显示三族计数全等、dynamic_compose 仅 905→906；E014 读到 DynamicPurifyFeatureInstaller 以 resolveClass 定位 Moss、按 FEED_METHODS/ROOT_FEED_METHODS 方法名解析并对非 rootApplicable 的 feed 静默跳过，也读到“9.7.0–9.11.0 五版离线核对”这一版本口径。但原稿有两处需纠正：(1) 声称“仅 4 个 Moss 方法”“综合页容器 DynamicList”等来自注释，属宿主侧历史结论而非本版取证，不能当作对 9230200 的验证；(2) 断言“resolveFeed 静默丢弃会表现为 installed 减少”虽有源码支撑，但摘录 truncated、FEED_METHODS 常量未全读，且原稿把 Opus 未覆盖作为并行结论，与 F003 有重叠。修订收敛到“定位依据方法名而非结构哈希，需按名复核方法与常量”，并显式标注注释版本口径仅到 9.11.0。（E002, E020, E014）
- F003 / retained：事实部分均可复核：E001/E002 给出两侧 Moss 定义数与调用边数（comment 50/50、130/25；dynamic 134/134、382/27），首条消息的未注册协议清单确实包含 ReplyMoss、KReplyMoss、DynamicMoss、app/dynamic/v1 DynamicMoss、v2 OpusMoss/KOpusMoss、CampusMoss、TribeeMoss、mall tab3/v1 OpusMoss；E014 说明模块只有 DynamicMoss 一个主边界。原稿已正确避免“定义数大于调用边即失效”的误判，明确 absent≠功能消失、未登记≠无调用者，并自判为 needs_runtime。无过度外推，保留原级别。（E001, E002, E014, E019, E020）
- F004 / revised：核心断言获 E016 支持：search_kotlin_moss 目标侧 total_callers=18，调用者样本均属 search_compose 家族仓库类（aggregate/repository/a 内构造 KSearchMoss 并调用 searchOGV）。但草稿将“全部属于 search_compose”写成事实，而 caller_samples 被截断，无法逐条核完 18 条边，也无 search_java_moss 调用者样本，“剩余 6 条可能落在 search_native”仍是未验证推测；据此把该断言改为抽样可见的表述并收敛结论强度，不改变级与证据编号。（E004, E016）
- F005 / revised：计数相同、仅指纹不同（E003）与样本仍为 HomeFrameViewModel 内部类（E015）支持“指纹漂移未证新样式”；frameSwitch 三条件出自 E018，但那是模块作者对宿主 8.92.1–9.12.0 的注释，并非 9230200 实测，草稿“平板/宽屏必走新框架”表述过强，改为“按该注释所描述的机制”，其余保留。（E003, E015, E018）
- F006 / revised：定位器机制描述与 E017/E018 一致，但两条断言超出证据：SearchHomeRecommendLocator 注释中“数字后缀覆盖 $1”表明 a–z+0–9 是等价的通用槽位而非“36 个真实后缀”，原文“36 个嵌套后缀”易被读成新观测；另外“评论/投递宿主新增候选会落到 null 投递”“匿名内部类依赖 ClassLoader 探测”为源码推断，草稿未读 locate 实现全文。修订只收敛这两处表述，归属保留在 home（跨 home/search 定位器共性结论），level 仍为 candidate。（E017, E018）
- F007 / revised：核心事实成立：E005 两侧 detail_theseus_ugc（1590/22/494）与 detail_theseus_united（3776/61/3617）计数逐项相同、仅指纹变化，detail_java_moss 32/30、detail_kotlin_moss 76/34 也两侧一致，足以支持“计数全同＋哈希漂移不能判为新样式或路径切换，也不能证明签名未变”。但草稿引用 E011/E012（comment_compose 家族证据）、E014（动态页安装器源码）支撑 detail 族桥接行为，属页面归属错误；detail 页可用桥接依据只有 E013（CommentComposePurifyBridge 快照，跨页文件读取），其“类缺失返回 emptyMap”为通用降级逻辑而非 detail_theseus 族直接证据。故修订 analysis 并将级别改为 needs_runtime。（E005, E013）
- F008 / revised：事实部分成立并已重新取证：E006 确认 pgc_legacy 215/0/251、pgc_theseus 1579/70/732 与基线逐项相同仅指纹变化，pgc_view_moss 14 定义仅 7 条实际边、pgc_player_moss 12 定义仅 3 条。但草稿用 E016（search_kotlin_moss）、E017（SearchHomeRecommendLocator）、E018（HomeFrameTabLocator）支撑 pgc 的 Moss 兜底与尺寸档位判断，这三项属 home/search 页证据，与 pgc 无关，属归属错误；pgc 侧缺协议 caller 列表与 PgcAutoActivityPopupLocator/Policy 实际匹配条件取证。故修订为以 E006 支撑的低边占比事实加未知兜底，并明确补证任务。级别使用 candidate。（E006）
- F009 / retained：复核 fresh_refresh/predfetch E008 支持全部事实断言：danmaku_kotlin 118 类与 2 个 Compose 方法不变、外部调用边 111→110、指纹 29343ccb…→7daf9700…；danmaku_java_moss 22/20 与 danmaku_kotlin_moss 46/14 两侧一致。发现已正确把该变化标为 candidate 并列出重排/包装层合并等反例，未宣称新样式或失效；未读取源码的部分明确标为未知，符合证据边界。（E008, E000）
- F010 / retained：E007 逐项支持 player_java 853/0/3091、player_kotlin 354/0/477 两侧一致与指纹变化，以及 Moss 18/2、34/3 不变；E000 支持体积差约 72.7KB。草稿以 needs_runtime 定性、明确“结构哈希变化不足以支持样式变化，也不能反证”，给出了方法体哈希差集与真机定位器日志的最小补证路径，未出现把低计数或未检出误判为失效的表述。仅补证细节：草稿举的“PlayerCapability/Codec 相关类变化”只是假设性分支，尚未读取对应源码，但作为验证分支列出不构成事实断言。（E007, E000）
- F011 / revised：核心事实成立但引用有误需修订：E009/E010 支持 story_native、mine_native、mine_account_model 计数三项逐项相同而 fingerprint 变化，E011/E012 也确证同版本口径下计数可对结构变化不敏感（2140 vs 2135 类而 Compose 方法 178、外部调用边 1138 相同）。但草稿 analysis 中"指纹对 DEX 重排与方法体级变化敏感"被 E011/E012 中同一枚举类 CardReportAction$...$Pos 的方法体哈希在两侧不同（ee850a22… vs 7f82ed81…）反向提示：该样本字段与签名一致而方法体哈希变，恰恰说明常量池/编译产物差异也会改动方法体哈希，因此"方法体真变"不能单独作为样式证据，需按类差集与签名比对共同判断。此外 E011/E012 属评论区页面，仅作方法论参照，不能为本单元三家族作直接结论。据此修订为候选级，并补充替代解释与判定口径。（E009, E010, E011, E012）
- F012 / revised：方向可保留但证据不足需降级并修订。事实部分成立：mine_native / mine_account_model 均 static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review（E010）；source_files 清单确含 MineComponentSnapshot 相关四个文件与 MineComponentFilter/MineVip 安装器（E000 种子）。但本轮未读到这些文件内容，草稿也自承未读键名与兜底实现，因此"静默失效"属推断而非事实；更关键的是预取 mine.protocols 两侧为空，E010 未提供任何 MineMoss/KMineMoss 调用者样本，草稿引用"E014"作为协议边界证据不成立——E014 实际是 DynamicPurifyFeatureInstaller 源码，与 mine 页无关，属错误归属，须从 evidence_ids 与正文中移除。同时草稿未读到 MineComponentSnapshotQueryContract 文本却把"按字符串键读取"写成已确认机制，超出证据。修订后保留为需运行验证的缺口登记：宿主字段改名导致过滤/会员判定不命中的可能性存在，但触发路径与兜底行为均未取证。（E010, E000）

### 尚未解决的证据缺口

- [1] comment_compose 目标新增 5 个类的全限定名未取得（E021/E022 仅各 5 类抽样，未覆盖 2140 类全集），无法判定是合成壳类还是业务组件；需按名差集取证
[2] CommentComposePurifyBridge（sha256 6ab7905a…）仅读到前段，follow 装饰 a/b/c/d 四字段匹配与 Skipped 原因码字面未逐字核实；目标 APK 中 CommentVoteRenderer/装饰构造器是否存在亦未探测
[3] comment_kotlin_moss 130 定义仅 25 条调用边，其余 105 个协定的实际消费者未逐条核对，ReplyMoss/KReplyMoss 是否被业务侧调用完全未取证
- [4] DynamicPurifyFeatureInstaller 的 FEED_METHODS/ROOT_FEED_METHODS 常量尾部被截断，无法确认是否覆盖 Opus/图文 feed；KotlinDynamicMossWatch 的 K 版方法名集合未读取
[5] 源码注释中的宿主核对口径仅到 9.11.0，未覆盖 9230200；DYNAMIC_MOSS_CLASS 及 K 版包装在目标 APK 的方法签名未按名重读
[6] 评论区五条路径与动态三条路径的运行时启用条件（服务端开关、A/B 分桶、平板/宽屏档位）全部未读出，runtime_enabled 恒为 unknown
- [7] 动态新旧栈并存（dynamic_legacy 含 53 个 compose 方法）的切换条件与判定依据未取得
[8] 源码快照 working_tree_dirty=true（source_dirty），所引 CommentComposePurifyBridge/DynamicPurifyFeatureInstaller 仅以文件 sha256 追溯，未验证是否为发布快照版本
[9] 未注册协议（ReplyMoss/KReplyMoss、v2 OpusMoss/KOpusMoss、CampusMoss、TribeeMoss、mall OpusMoss）的调用端点与实现类均未取证，跨家族共同协议盲区规模未知
- [10] 全部 8 条路径 module_coverage=requires_installer_review，尚无任何安装器日志或 OBSERVED/APPLIED 记录支持 Hook 生效判断
[11] search_kotlin_moss 的 18 条调用边只看到截断样本，未逐条核完；search_java_moss 的 23 条调用边本次无调用者样本，Java 侧是否存在 Compose/native 跨家族消费者仍未知
[12] 未读取模块 KotlinMossChannel、SearchPurifyFeatureInstaller、SearchHomeRecommendFeatureInstaller 源码，无法判断 searchAll/searchOGV/searchComic/searchByType 等方法的解析点覆盖与兜底
- [13] search_native 与 home_legacy 本次未取任何类样本（仅 E003/E004 家族汇总），其内部结构与模块安装器的对应关系属明确缺口
[14] 四家族均只有两侧计数相同+指纹不同，未做类差集与方法体哈希差集，无法区分混淆改名/DEX 重排与真实同名方法体重写
[15] E018 的 frameSwitch 三条件为模块作者对 8.92.1–9.12.0 宿主的注释，未在 9230200 上验证；平板/宽屏分支是否仍生效、服务端开关是否变更均未知
- [16] 两定位器均无 9230200 真机返回值（Found/Failed/Absent、deliveryCandidateCount），也未与安装器 hookCount 配对，运行启用与 Hook 生效均未验证
[17] SearchHomeRecommendLocator 注释自述约 700 次有界类加载探测，其耗时与在 9230200 上的候选唯一性未验证
[18] 首页与搜索页其他 Compose 组件、协议回包以外的消费者（未注册协议中 app/search/v2 KSearchMoss、app/home/v1 HomeMoss/KHomeMoss 等）是否被模块覆盖未核查
- [19] 源码快照 working_tree_dirty=true，E017/E018 引用文件仅记录 sha256，未与发布快照逐字比对
[20] home_new_frame 的 66 类仅见 2 个样本，是否新增 Compose 签名或新样式候选需全量类差集确认
[21] detail：detail_theseus_ugc / detail_theseus_united 两侧同名类的方法签名与方法体哈希差集未做，指纹漂移（24380c8b→85c0200f、3c6a9dce→2935a641）的成因（改名/重排/方法体变更）仍未定位
- [22] detail：DetailModulePurifyFeatureInstaller、DetailUnitedModulePurifyFeatureInstaller、DetailUnitedPresentationPurifyFeatureInstaller、HomeVerticalDetailRouting、HostDetailSurfaces 的匹配条件未读取，模块解析点与兜底行为未知；源码快照 working_tree_dirty=true，这些文件无文件哈希可追溯
[23] detail：detail_legacy 两侧均为空集哈希判 absent，旧原生详情 Activity/Fragment 是否仍存在 DEX、还是抽取命名空间漏覆盖，未取证
[24] detail/pgc：两页 runtime_enabled 全为 unknown、module_coverage 全为 requires_installer_review；手机与平板/宽屏下的 InstallResult（hookCount/complete、partial/skipped 原因码）与命中家族日志均未采集
- [25] detail/pgc：服务端下发样式开关与 A/B 分桶条件未读到，server-controlled 变体在静态结构上可能不可见，不能宣称样式已穷尽
[26] pgc：pgc_view_moss（14 定义/7 边）与 pgc_player_moss（12 定义/3 边）的 caller 列表未取证，缺失边是否来自 KTX 协程包装或匿名 MossResponseHandler 未知
[27] pgc：PgcAutoActivityPopupLocator / PgcAutoActivityPopupPolicy 与 PGC Theseus 净化安装器的实际定位条件未读取，成员重排导致的定位失败或误命中风险无法评估
- [28] pgc：pgc_legacy / pgc_theseus 两侧类样本字段表与构造器参数序对比未执行，指纹漂移集中类未锁定
[29] 跨页证据归属纠偏：草稿在 detail 页引用 comment_compose 家族证据（E011/E012）与动态页安装器源码（E014），在 pgc 页引用 search 协议与 home/search 定位器（E016/E017/E018），均不能作为对应页结论依据，需后续单元改由本页证据支撑
[30] E005/E006 均为有界摘录（每族两至四个类样本、每协议四个 caller 样本），不足以代表整族实现，需按名重读完整结构后再下结论
- [31] 资源变更仅 1 处（resource_change_counts.changed=1）且未归属，与代码指纹漂移的关系未查明
[32] player_java / player_kotlin 未做类级方法体哈希差集，指纹变化是否仅为重排/常量池/编译输出差异仍未知
[33] danmaku_kotlin 外部调用边 111→110 所属类与方法签名未定位，无法判定是真实调用点移除还是重排/包装层合并
- [34] danmaku_legacy absent 未用 smali 全名搜索确认，改名与迁移可能性未排除
[35] 模块侧 PlayerBuffer/PlayerSpeed/SponsorPlayer/PopupPromotion 定位器与 DanmakuPurifyFeatureInstaller/Policy、KotlinMossChannel 源码本单元未读取，Hook 覆盖与兜底逻辑未知
[36] HookEntry/VersionAdapter 是否登记 9230200 未核对；源码快照 working_tree_dirty=true，引用需按文件 sha256 追溯
- [37] 两页运行时启用条件未知：平板/宽屏分支、服务端开关、A/B 分桶与播放器/弹幕运行时切换条件均未读到
[38] 未在真机采集 Xposed 安装结果（Installed/partial/Skipped 原因码）与定位器解析日志，runtime_enabled 与 module_coverage 保持 unknown
[39] Compose 弹幕样式候选与已确认样式无法区分；服务端下发无结构变化的视觉变体静态不可见，未穷尽
- [40] story_native 2064 类中 39 个 Compose 方法是否含竖屏详情渲染入口未读；需按名重读具体方法签名与 HomeVerticalDetailRouting 锚点判定条件。
[41] story_kotlin absent 属归类口径缺口还是真实无实现未知：需在 9230200 检索竖屏详情 Kotlin/MOSS 符号及 app/story/v1/StoryMoss、KStoryMoss 的调用者，确认是否落在 story_native 调用边内或被归类为未映射候选。
[42] 宽屏/平板与服务端开关（如 dd.use_new_home_frame、sp_key_new_home_frame_test 类分桶）是否会切换另一套竖屏详情或我的页组件实现，本轮无运行条件证据，保持未知。
- [43] mine 侧预取 protocols 为空，MineMoss / KMineMoss 的调用者、调用边与实际数据来源未取证；须单独跑 mine 协议调用者取证后再判协议边界影响。
[44] MineComponentSnapshotQueryContract / Store / QueryClient / HostBridge、MineComponentFilterFeatureInstaller、MineVipFeatureInstaller 本轮仅见文件名，未读键名、匹配条件与失败兜底，不得推断 Hook 覆盖或静默失效。
[45] 三家族指纹漂移来源未定位：需按类名差集 + 同名类字段/签名比对区分改名、DEX 重排与真实签名变化；方法体哈希差异按 E011/E012 现象不可单独作为样式证据。
- [46] 源码快照 working_tree_dirty=true、freshness=published_unverified_worktree，所引模块文件（如 CommentComposePurifyBridge 6ab7905a…）需按文件 sha256 复核与本轮结论的对应关系，不清理工作树。
[47] 真机启用证据缺失：story / mine 各路径均无 Xposed 安装日志（Installed/partial/failed、hookCount、失配原因码）与页面渲染比对，四条登记路径均不得视为已适配。
[48] 资源侧仅 1 处 changed（E000），其归属与是否影响我的页组件语义未确认。

## 下一步

- [1] 按名读取目标新增的 5 个 comment_compose 类，判定是合成类还是真样式组件，并与基线类清单差集比对
[2] 对目标 APK 探测 CommentUserInfoRendererModel 装饰类是否仍为 a/b/c/d 四非原生字段形态，评估 CommentComposePurifyBridge follow 层命中概率
[3] 读取 DynamicPurifyFeatureInstaller 中 FEED_METHODS/ROOT_FEED_METHODS 常量全文，确认是否覆盖 Opus/图文 feed
[4] 按名读取目标 DynamicMoss（DYNAMIC_MOSS_CLASS）与 K 版 Moss 的 dynAll/executeDynAll 方法签名，与模块解析条件逐条比对
- [5] 核对 comment_native_next（4 类）与 comment_native_exp3（11 类）全部类的成员与基线差异，排除痕迹级样本误导
[6] 对 ReplyMoss/KReplyMoss、v2 OpusMoss/KOpusMoss 各取实现类与实际调用端点，确认是否有绕过已登记边界的跨家族消费者
[7] 收集评论区五条路径的运行时启用条件（服务端开关、A/B 分桶、平板/宽屏），当前全部为 unknown
[8] 收集动态页新旧栈与 Compose 列表的切换条件，确认并存判定依据
- [9] 真机安装器验证：记录各能力 OBSERVED/APPLIED 阶段与 partial/Skipped 原因码（_compose_missing、no-dynamic-hook-point 等）
[10] 真机以综合页、视频页、Opus 图文页分别验证关键词与推广过滤是否生效，并记录响应是否经过同一 Moss 边界
[11] 若后续允许 APK 访问，补充目标与基线的 dex/资源级差集，确认 1 处资源变更归属
[12] 复核工作树脏状态下的源码哈希归属，确认本轮引用的 CommentComposePurifyBridge 与 DynamicPurifyFeatureInstaller 为发布快照版本
- [13] 取 search_kotlin_moss 全量 18 条调用边（含未抽样的 6 条）并核对是否存在 search_native 侧消费者
[14] 对 home_legacy/home_new_frame/search_native/search_compose 四家族做基线与目标类差集、方法体哈希差集，区分混淆改名与真实结构变化
[15] 在 9.23.0 真机手机档位与平板档位分别验证 frameSwitch 走向，记录新框架与旧框架哪条启用
[16] 采集 HomeFrameTabLocator.resolve 与 SearchHomeRecommendLocator.locate 的返回值与候选计数
- [17] 逐条核对模块 KotlinMossChannel 与搜索净化安装器对 searchAll/searchOGV/searchComic/searchByType/DelReserve 的解析点
[18] 补齐 home_legacy 与 search_native 的类样本读取（本次未深挖，属明确缺口）
[19] 确认模块安装器在 9.23.0 的版本适配分支是否存在，以及未命中时的兜底行为
[20] 源码快照 working_tree_dirty=true，关键结论按文件 sha256 回溯并在复核阶段再次校验哈希
- [21] 对 detail_theseus_ugc / detail_theseus_united 做同名类方法签名差集（而非家族指纹），定位漂移是改名、重排还是签名变化
[22] 对 pgc_legacy / pgc_theseus 用 family_evidence 两侧类样本字段表与构造器参数序对比，锁定指纹漂移集中类
[23] 用 module_source 通读 DetailModulePurify/DetailUnitedModulePurify/DetailUnitedPresentationPurify/PgcAutoActivityPopup 的 Policy 与 Installer 匹配条件，标出依赖短名或字段序的解析点
[24] 按名复核 detail_java_moss/detail_kotlin_moss 的 caller 列表，确认缺失调用边是否来自协程包装层
- [25] 真机在手机与平板/宽屏分别进入视频详情、番剧详情、播放页，采集模块 InstallResult（Installed/partial/缺失判据计数）与选中家族日志
[26] 对 absent 的 detail_legacy 做存在性取证：确认旧原生详情 Activity/Fragment 是否仍在 DEX，或仅为抽取命名空间缺口
[27] 记录番剧/详情页服务端下发样式字段与尺寸档位设置，判断是否有 server-controlled 变体未被静态矩阵覆盖
[28] 在源码快照工作树 dirty 状态下按文件 sha256 记录所引用文件（如 CommentComposePurifyBridge 6ab7905a…），确保复核可追溯
- [29] 评估 detail 竖屏路由（HomeVerticalDetailRouting）与详情背景表面（HostDetailSurfaces）是否复用同一 Theseus 容器，作为未归类调用者的补证任务
[30] 对 player_java / player_kotlin 两版按 类名+方法体哈希 做差集，确认指纹变化是否仅为重排/编译差异
[31] 对 danmaku_kotlin 定位外部调用边 111→110 所属的类与方法签名，判定是否为重复包装层合并
[32] 用 smali 全量搜索旧弹幕类短名，确认 danmaku_legacy absent 是否因改名或迁移
- [33] 真机播放页验证 PlayerSpeedLocator/SponsorPlayerLocator/PlayerPopupPromotionLocator 的解析与安装计数
[34] 真机弹幕页验证 DanmakuPurifyFeatureInstaller 安装结果与被 Hook 方法调用计数（净化开关两种状态）
[35] 读取 DanmakuPurifyFeatureInstaller/DanmakuPurifyPolicy 与 PlayerBuffer/PlayerCapability 安装器源码，确认 locator 兜底与版本适配条件
[36] 核对 HookEntry/VersionAdapter 对 9230200 是否登记，来源为 dirty worktree，按文件哈希追溯
- [37] 采集安卓平板/宽屏与普通机型两套首页/播放器分支下的模块日志，确认 frameSwitch 与宽屏分支影响
[38] 记录服务端开关差异：超时/账号分区下弹幕与播放器样式是否变化（静态不可见）
[39] 对 story_native、mine_native、mine_account_model 做前后逐类方法体 sha256 交集比对，区分仅哈希变与方法体真变
[40] 按名重读 HomeVerticalDetailRouting 与 HomeVerticalDetailFeatureInstaller，核对锚点在 9230200 的命中与回退分支
- [41] 按名重读 MineComponentSnapshotQueryContract 与 MineComponentFilterFeatureInstaller，输出字段名命中/缺失清单及兜底结果
[42] 按名重读 MineVipFeatureInstaller，确认其依赖的 mine_account_model 字段仍存在
[43] 检索 app/story/v1/StoryMoss/KStoryMoss 与 app/mine/v1/MineMoss/KMineMoss 的调用者，确认是否属于本单元调用边或未归类调用者
[44] 核对 story_kotlin 家族口径：在 9230200 检索竖屏详情 Kotlin/MOSS 符号，判断 absent 是分类缺口还是真实无实现
- [45] 真机采集 Xposed 安装日志（Installed/partial/failed、hookCount）与我的页快照回传内容，作为唯一启用证据
[46] 记录宽屏/平板及服务端开关分支对这两页是否可见，未读到运行条件处保持未知
[47] 复核 module_coverage 与 runtime_enabled 字段，未验证前不得将任一路径标记为通过或已适配