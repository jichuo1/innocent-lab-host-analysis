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
| comment_compose | 2140 | 178 | 1139 | static_invoke_observed |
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
| search_compose | 1538 | 354 | 1106 | static_invoke_observed |
| search_native | 1149 | 1 | 4084 | static_invoke_observed |
| story_kotlin | 0 | 0 | 0 | absent |
| story_native | 2064 | 39 | 2190 | static_invoke_observed |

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

本单元覆盖 comment、dynamic 两页共 8 条登记路径（comment 5 条、dynamic 3 条）。目标 9.23.0(9230300) 相对基线 9230200 的静态矩阵显示：8 条路径均仍为 static_invoke_observed，运行时启用一律 unknown，模块覆盖一律 requires_installer_review；所有路径的类数、Compose 方法数、外部调用边数在两侧完全相同，仅结构指纹发生变化，说明这是“指纹变化而非家族规模变化”的版本。深挖对比 comment_compose 两侧（E011/E012）可见类集合与 file_id 对齐、部分类 method_bodies_sha256 改变（如 CardReportAction$CommentCardAllClick$Pos 的 clinit 哈希由 ee850… 变为 dee68…），符合字段/常量或编译器层面的微调，暂不足以判定为新样式。协议侧 comment_java_moss 50/50 边、comment_kotlin_moss 130 定义/25 实际边、dynamic_java_moss 134/134、dynamic_kotlin_moss 382 定义/27 实际边，均未登记为路径，也无跨家族消费者证据。结论：不得宣称适配通过，需安装器与真机双重验证；服务端 A/B 视觉变体可能静态不可见。源码快照 working_tree_dirty，按文件哈希追溯。

本单元覆盖 tv.danmaku.bili 9230300（基线 9230200）的 home 与 search 两页、四条登记路径。两侧四条路径的类数、Compose 方法数完全一致，仅结构指纹变化（home_legacy 293 边不变、search_native 4085→4084、search_compose 1107→1106 各少一条外部调用边），因此当前有证据支持的是"边级重排/迁移候选"，而非确认的新样式。四条路径 evidence 均为 static_invoke_observed、runtime_enabled unknown、module_coverage requires_installer_review，无法宣称适配通过。深挖核实了 home_new_frame 的锚点类 HomeFrameViewModel 仍存在且字段泛型承载 StateFlow/Flow 列表（E017），以及新框架定位器依赖序列化名与 dex 字段排序而非混淆名（E018）；搜索侧定位器依赖 discover 短名枚举与泛型 List<SearchSquareType> 签名（E016）。均需真机与安装器复核。

本单元覆盖 detail 与 pgc 两页、共 5 条登记路径。样本 9.23.0(9230300) 对基线 9230200 的对比显示：detail_legacy 两侧 classes=0、evidence=absent，说明该家族在两版均未被静态矩阵命中，不能据此断言旧原生详情页功能消失；detail_theseus_ugc 与 detail_theseus_united 的类数、Compose 方法数、外部调用边数完全一致（1590/22/494 与 3776/61/3617），仅 fingerprint 变化，符合 DEX 重排或编译产物变化而非新样式的典型形态。pgc_legacy（215/0/251）与 pgc_theseus（1579/70/732）同样只在 fingerprint 上变化。协议侧 detail_java_moss(32 定义/30 边)、detail_kotlin_moss(76/34)、pgc_player_moss(12/3)、pgc_view_moss(14/7) 定义数与调用边数不变，但调用边数为实际静态边、非覆盖率分母，且 unresolved 动态家族的 KOpusMoss/OpusMoss、ReplyMoss/KReplyMoss、ViewMoss/KViewMoss 等未登记协议表明消费方仍有未归类路径。所有路径 runtime_enabled 均为 unknown，module_coverage=requires_installer_review，本报告不作适配通过结论。

本单元覆盖 player 与 danmaku 两页，目标 9.23.0(9230300) 对基线 9230200。player 两路径（player_java 853 类/3091 外调用边、player_kotlin 354 类/477 边）类与方法体调用边计数与基线完全一致，仅 fingerprint 变化；两条 Moss 协议定义数（18/34）与实调用边（2/3）亦不变。danmaku 页 danmaku_legacy 两侧均 absent；danmaku_kotlin 118 类、2 个 Compose 方法、110 条外调用边，与基线计数相同，仅 fingerprint 变化；danmaku_java_moss 22 定义/20 边、danmaku_kotlin_moss 46 定义/14 边，两侧一致。因此本单元没有任何可静态确认的样式新增，全部结构哈希变化应优先按混淆改名、DEX 重排、编译器差异与重复包装解释，而非新样式。模块侧定位器（PlayerBuffer/Speed/Sponsor 等、DanmakuPurify）是否仍命中断点、安装器是否覆盖仍为 requires_installer_review，运行时一律 unknown，不得宣称适配通过。

本单元审计 tv.danmaku.bili 9.23.0（9230300）相对 9230200 基线的 story 与 mine 两页三个登记路径。静态矩阵显示 story_native 2064 类/39 Compose 方法/2190 外部调用边，指纹与基线不同（E009）；story_kotlin 在两侧均为 absent（空类集指纹 4f53cda…，E009），说明本版无该路径静态证据，但 absent 不等于功能消失。mine 两路径均有静态调用：mine_native 205 类/6 Compose 方法/47 边，mine_account_model 132 类/44 边，两侧计数完全一致但指纹全部改变（E010）。三处变化均为结构或调用路径变化，需审查。补证深挖（E011–E018）覆盖评论 Compose 家族、首页 legacy/新框架家族、HomeFrameTabLocator/HomeFrameListHook 与 HomeFrameViewModel，可见模块对首页框架用序列化名与泛型锚点而非混淆名定位；但本单元的 story/mine 路径尚无逐类结构差与运行启用证据，所有涉及页面均由服务端开关（如 dd.use_new_home_frame、frameSwitch）控制，静态不可见。结论：仅登记静态调用存在，模块覆盖与真机启用均未知，不得视为适配通过。

## 各页面评估

### comment

评论区 5 条登记路径（legacy_v2 / native_legacy / native_next / native_exp3 / compose）在本次 9230300 与基线 9230200 之间规模全部一致：legacy_v2 495 类/730 边、native_legacy 46 类/128 边、native_next 4 类/13 边、native_exp3 11 类/18 边、compose 2140 类/178 个 Compose 方法。唯一变化是各路径结构指纹全部改变（例如 legacy_v2 cf6719… vs a86be2…，compose 45a1ae… vs fe07f3…），compose 的外部调用边从 1138 增至 1139。深挖对比（E011/E012）显示类名、file_id、字段结构对齐，但同名字段序数枚举的 method_bodies_sha256 已变，提示 DEX 重排、常量表或编译器变更优先于“新评论样式”。四条原生路径类数极小（4~46），说明这些家族在本包里只是薄封装，静态边存在不代表对应页面在真机加载。协议 comment_java_moss 50 定义对 50 实际边、comment_kotlin_moss 130 定义仅 25 实际边，Kotlin MOSS 有大量无静态调用者的定义，跨家族消费者未知；unregistered_protocols 中 ReplyMoss/KReplyMoss 未登记，旧/新原生与 Compose 是否共用该协议静态不可判定。全部路径 runtime_enabled 均为 unknown，不得宣称适配通过。

证据：E000, E001, E011, E012

#### 路径：comment_legacy_v2

- 状态：static_invoke_observed
- 变化：类数 495、外部调用边 730、Compose 方法 0 与基线完全一致，仅指纹由 a86be208… 变为 cf67195b…，属结构哈希变化而非规模变化。
- 可能影响：模块对旧版评论卡片/列表的 Hook 定位可能仍指向同一批类，但指纹变化意味着按哈希/序数匹配的定位器可能失效；是否真正命中需安装器侧核实。
- 验证：在 9230300 真机打开视频评论区，记录实际加载的卡片类与定位器解析结果；对指纹变化做逐类 method_bodies_sha256 对比，区分重排与语义变更。
- 证据：E001, E011

#### 路径：comment_native_legacy

- 状态：static_invoke_observed
- 变化：46 类、128 外部调用边与基线一致，指纹由 17ee053a… 变为 1bc68129…。
- 可能影响：原生旧评论实现若被安装器以类数/边数门槛判定，仍会通过结构门槛；但原生绑定目录的类名与签名匹配是否仍成立未知。
- 验证：比对 CommentNativeBindingCatalog 的静态期望签名与 9230300 该类样本的实际方法表；真机确认旧原生评论容器是否仍被实例化。
- 证据：E001

#### 路径：comment_native_next

- 状态：static_invoke_observed
- 变化：4 类、13 外部调用边，与基线一致，仅指纹由 3f0eb0cb… 变为 280a95cb…。
- 可能影响：极小家族，任何单类改名都会使指纹变化；该路径是否在真机启用（服务端开关）完全未知，模块覆盖无法静态确认。
- 验证：真机抓取是否存在该家族的类初始化/调用；检查模块补充桥（CommentNativeSupplementBridge）对 4 类的匹配日志。
- 证据：E001

#### 路径：comment_native_exp3

- 状态：static_invoke_observed
- 变化：11 类、18 外部调用边不变，指纹由 cda8e958… 变为 66a9ede3…。
- 可能影响：实验家族通常由服务端开关下发，静态存在不等于被启用；若启用而模块定位器未覆盖，评论净化可能在该分支失效。
- 验证：真机对比开启/未开启实验账号下的评论容器类；对 11 类逐一比对方法体哈希，定位变动类。
- 证据：E001

#### 路径：comment_compose

- 状态：static_invoke_observed
- 变化：类数 2140、Compose 方法 178 与基线一致，外部调用边由 1138 增至 1139，指纹由 fe07f379… 变为 45a1ae60…；深挖显示同名枚举类方法体哈希改变（E011/E012）。
- 可能影响：Compose 评论区是当前主样式，多出的一条外部调用边可能对应新增动作入口，若模块 Compose 桥（净化/复制/回复按钮）按调用边或方法体哈希定位，需复核是否仍命中。
- 验证：在真机 Compose 评论区验证净化、复制、回复按钮三类桥接注入日志；用 decompile 针对 CardReportAction$CommentCardAllClick$Pos 的方法体差异确认新增动作枚举是否为唯一变更。
- 证据：E001, E011, E012

### dynamic

动态页 3 条登记路径（legacy / compose / opus）规模同样与基线一致：legacy 2020 类/53 Compose 方法/1444 边，compose 906 类/133 方法/449 边，opus 889 类/41 方法/267 边；全部仅指纹变化（legacy 2201c287…→426e4a09…，compose 99f4384f…→d6efa1ee…，opus 06d0db93…→05b8e7bd…），无类数或边数增减。三条路径并存说明动态卡片同时存在旧原生、Compose 与 Opus 三个渲染栈，切换条件（内容类型、宽屏/平板布局、服务端开关）静态不可见。协议侧 dynamic_java_moss 134 定义对 134 实际边（1:1）、dynamic_kotlin_moss 382 定义仅 27 实际边，Kotlin 侧绝大多数定义在静态视图中没有消费者，是否被旧栈与 Compose/Opus 跨家族共享无法从现有证据判定；unregistered_protocols 中 DynamicMoss、KOpusMoss、OpusMoss、CampusMoss 未登记，与已登记家族的关系未知。模块侧动态净化与动态标签页安装器是否覆盖三条路径，需安装器审查。结论：三条路径均为静态调用存在、运行时未知，不得宣称适配通过；服务端 A/B 视觉变体可能完全静态不可见。

证据：E000, E002

#### 路径：dynamic_legacy

- 状态：static_invoke_observed
- 变化：2020 类、53 Compose 方法、1444 外部调用边与基线一致，指纹由 2201c287… 变为 426e4a09…。
- 可能影响：旧原生动态栈规模未变，但该家族本身包含 53 个 Compose 方法，说明“legacy”并非纯 View 实现；模块动态净化策略若按家族而非按实际渲染栈分发，可能在宽屏/平板分支命中错误目标。
- 验证：真机在动态页分别以手机与平板/宽屏布局打开，记录实际渲染栈；比对 DynamicPurifyFeatureInstaller 的安装目标与实际加载类。
- 证据：E002

#### 路径：dynamic_compose

- 状态：static_invoke_observed
- 变化：906 类、133 Compose 方法、449 外部调用边均不变，仅指纹由 99f4384f… 变为 d6efa1ee…。
- 可能影响：规模与边数不变更支持“重排/编译器变化”解释；但 Compose 方法签名若被改名，按签名匹配的净化注入会静默失效，而类数门槛检查无法发现。
- 验证：对 133 个 Compose 方法逐一比对两侧签名与函数序号；真机开启动态净化，确认注入点命中日志与卡片文本实际被处理。
- 证据：E002

#### 路径：dynamic_opus

- 状态：static_invoke_observed
- 变化：889 类、41 Compose 方法、267 外部调用边不变，指纹由 06d0db93… 变为 05b8e7bd…。
- 可能影响：Opus 图文作为独立渲染栈存在；其 KOpusMoss/OpusMoss 协议未登记，若模块依赖协议侧识别 Opus 内容类型，识别路径可能缺失。
- 验证：真机打开 Opus 长文动态，确认是否走该家族类；检查模块是否存在对 Opus 协议/内容类型的识别代码引用。
- 证据：E002

### home

首页两条路径并存：home_legacy（417 类 / 65 Compose 方法 / 293 外部调用边，指纹 881df9b0…）与 home_new_frame（66 类 / 11 Compose 方法 / 60 边，指纹 ba6cf8e2…），两侧计数逐项相同，仅指纹变化，说明本轮无新增/删除的家族结构，变化集中在方法体或调用边重排，属于需排查的候选而非确认新样式。新框架侧锚点 tv.danmaku.bili.khome.vm.HomeFrameViewModel 在目标包中仍存在，字段为 MutableStateFlow/StateFlow 与多条 Flow<List<…>>，另有 dispatchAction 协程分发入口 E1(ele) 与状态写入 F1（E017），与模块 HomeFrameTabLocator 以该 ViewModel 字段泛型为起点、再用序列化名 HomeTabData/HomeTabItemData 与 dex 字段排序校验 tab/bottom 槽位的策略相吻合（E018）。模块侧 HomeFrameListHook 挂全部构造器、深度计数只处理最外层、以 FilteredTabList 标记避免 copy() 回写覆盖全量（E015）。风险点：默认选中保护依赖 default_selected 字段，读不到时整层 Failed 而非降级；框架切换依赖 frameSwitch（large/medium 尺寸、dd.use_new_home_frame、SP 开关），平板/宽屏与服务端开关决定实际走哪条路径，静态不可见。旧框架侧 home_legacy 的边界类样本（mineV2 菜单组、路由拦截器、StartupFragmentV2）仅覆盖少量类，不代表整套实现。

证据：E003, E013, E014, E015, E017, E018

#### 路径：home_legacy

- 状态：static_invoke_observed
- 变化：类数 417、Compose 方法 65、外部调用边 293 与基线逐项相同，仅指纹由 b5921b0d… 变为 881df9b0…，属于无计数变化的结构指纹漂移。
- 可能影响：静态调用存在但未证明真机启用；指纹变化可能来自方法体改动、DEX 重排或混淆改名，也可能是宿主其他模块改动波及该家族，无法据此判断旧首页 Hook 断链或新样式出现。
- 验证：在 9230200 与 9230300 上按同一 class 名对比 method_bodies_sha256，并在真机启动旧框架（关闭 use_new_home_frame、非 large/medium 屏）抓取模块日志确认 HomeComponentFilter/HomeTabFilter 安装器是否命中；观察是否存在新增未归类调用方。
- 证据：E003, E013

#### 路径：home_new_frame

- 状态：static_invoke_observed
- 变化：类数 66、Compose 方法 11、外部调用边 60 与基线相同，指纹由 659cde37… 变为 ba6cf8e2…；目标包 HomeFrameViewModel 仍保留 b/f106848c/e..j 的 Flow 字段与 dispatchAction 入口。
- 可能影响：新框架定位依赖 HomeFrameViewModel 锚点字段泛型 + HomeTabData 序列化名 + dex 字段排序与反序列化构造器参数窗口匹配；任一环节变化会使 tab/bottom 槽位解析 Failed，导致顶栏/底栏过滤整层不安装（不误删，但功能 silent 失效）。
- 验证：真机切到新框架（large 屏或 dd.use_new_home_frame=true）后读取解析结果 Found/Failed(原因) 日志，核对 tab/bottom 两个 ListSlot 字段与 default_selected 是否解析成功；再对 HomeTabData 类做 JADX 反编译确认字段名/类型顺序与定位器重建顺序一致。
- 证据：E003, E014, E015, E017, E018

### search

搜索页登记两条路径：search_native（1149 类 / 1 Compose 方法 / 4084 边）与 search_compose（1538 类 / 354 Compose 方法 / 1106 边）。两侧类数与 Compose 方法数与基线完全一致，仅外部调用边各少 1（4085→4084、1107→1106）且指纹变化，属最小量级调用边变化，不能据此判定某功能消失或新样式出现。协议侧已登记 search_java_moss（24 定义 / 23 实际调用边）与 search_kotlin_moss（52 定义 / 18 实际调用边），两侧定义数与边数与基线完全相同，但 runtime_enabled 未知，且定义数与调用边数口径不同，不能相除或据此推导覆盖率；未注册协议清单中出现 KSearchMoss / SearchMoss（app/interfaces、app/search/v2、broadcast/message/search 等多份），说明 MOSS 通道跨家族分散，模块 KotlinMossChannel / KotlinMossReplyBridge 未登记到任何路径，属未归类调用者，需单独审计。模块搜索侧定位器 SearchHomeRecommendLocator 用 SearchSquareType 与 MainSearchViewModel 等未混淆短名做锚点，并通过 a–z 根类 + a–z/0–9 后缀枚举找投递宿主，要求 getHistoryList 与单参数 List<SearchSquareType> 回调唯一命中（E016），候选歧义或多出候选会导致 singleOrNull 返回 null 而整层不装。Compose 家族方法体尚无非 Compose 抽样证据可比对，属于未读源码的缺口。

证据：E004, E016

#### 路径：search_native

- 状态：static_invoke_observed
- 变化：类数 1149、Compose 方法数 1 与基线相同，外部调用边 4085→4084 减少 1，指纹由 f4d33268… 变为 b045496e…。
- 可能影响：单条调用边减少在类结构不变时更可能来自编译器/调用点重排或某个条件分支被合并，仍可能落在搜索首页推荐或默认词清理的调用链上，导致对应 Hook 静默不生效；也可能与本模块无关，静态证据无法区分。
- 验证：对两版本按同一 class 名比较 method_bodies_sha256 定位变化的类与方法，再在真机打开搜索页（含默认词、首页推荐）确认 SearchDefaultWordsCleaner 与 SearchHomeRecommendFeatureInstaller 的安装日志，并抓取 getHistoryList 回调实际命中类名。
- 证据：E004, E016

#### 路径：search_compose

- 状态：static_invoke_observed
- 变化：类数 1538、Compose 方法数 354 与基线相同，外部调用边 1107→1106 减少 1，指纹由 ac8ed33f… 变为 64867f20…。
- 可能影响：搜索结果/推荐 Compose 层若确有调用边变化，可能影响推荐卡过滤或净化逻辑的触发点；但 Compose 方法体未被本次抽样覆盖，且搜索页存在原生与 Compose 并存栈与平板/宽屏布局差异，无法确认实际渲染走哪条。
- 验证：在真机上分别以手机竖屏与宽屏/平板档进入搜索结果页，对比是否走 Compose 容器；对变化类用 decompile_class 读取 Compose 签名与调用点，确认是否与模块 SearchPurifyFeatureInstaller 的目标方法签名仍匹配。
- 证据：E004, E016

### detail

详情页在本版登记三条路径：detail_legacy（absent）、detail_theseus_ugc（static_invoke_observed）、detail_theseus_united（static_invoke_observed）。结构与调用计数与基线逐项相等，唯一差异是 fingerprint（ugc 85c0…→adc6…，united 2935…→70fa…），因此变化性质优先按 DEX 重排/混淆改名/编译产物差异解释，不能当作新样式确认。协议侧 java_moss 32 定义/30 边、kotlin_moss 76 定义/34 边两版一致，说明 MOSS 协议定义层未见增删；但定义数与边数单位不同，不可相除推导覆盖比例，且边不解析接口派发。详情页的评论区/动态并存栈属于本次重点：预取只给了两条样本类，未穷尽 Compose 函数与调用者；冻结源码中存在 DetailViewPurify/DetailUnitedModulePurify/DetailUnitedPresentationPurify 等多个安装器与策略文件，以及 KotlinMossChannel、ReplyTopologyComposeMenu、NativeFeedbackPanel 等未映射多路径候选，说明模块侧对评论区同时存在 Java/Kotlin MOSS 与 Compose 拓扑两条处理面。安装器是否在本版命中、命中哪条路径均未知，需安装器日志与真机验证。

证据：E005, E011, E012, E000

#### 路径：detail_legacy

- 状态：absent
- 变化：目标版与基线均为 classes=0、compose_methods=0、external_invoke_edges=0，fingerprint 同为 4f53cda1…，静态矩阵未命中任何类。
- 可能影响：该路径无法在静态层面核对；模块中 DetailViewPurifyFeatureInstaller 等针对旧原生详情的安装器是否在此版本生效不可判定，absent 不代表旧原生详情功能已消失。
- 验证：在 9.23.0 真机上进入详情页并抓取模块安装日志，确认 DetailViewPurifyFeatureInstaller 是否 locate 成功或抛出定位失败；同时用 family_evidence 以 detail_legacy 对 target 重读一次确认 classes=0 非摘要截断造成。
- 证据：E005, E000

#### 路径：detail_theseus_ugc

- 状态：static_invoke_observed
- 变化：classes=1590、compose_methods=22、external_invoke_edges=494 与基线完全一致，仅 fingerprint 由 85c0200f… 变为 adc62828…，属结构哈希层面的变化而无计数变化。
- 可能影响：对模块的可能影响集中在按类名/方法体哈希或按指纹做版本适配判断的分支；若模块以指纹白名单识别版本，会把本版视为未知而跳过 Hook。UGC 详情（含评论区）的 Compose 方法 22 个未逐项读取，无法确认具体 Composable 是否被现有 Hook 覆盖。
- 验证：用 module_source 读取 DetailViewPurifyPolicy 与 KotlinMossReplyBridge 的版本门控字段，核对是否依赖 fingerprint；再用家族证据按类名列出 22 个 Compose 签名并与模块 Hook 目标签名逐一比对；真机上确认评论卡片渲染样式。
- 证据：E005, E011, E012

#### 路径：detail_theseus_united

- 状态：static_invoke_observed
- 变化：classes=3776、compose_methods=61、external_invoke_edges=3617 与基线一致，fingerprint 由 2935a641… 变为 70fa0b43…；预取类样本未覆盖 61 个 Compose 方法全部。
- 可能影响：united 是详情页最大的家族，模块侧对应 DetailUnitedModulePurify 与 DetailUnitedPresentationPurify 两组安装器/策略；计数未变但未知其中模块定位所依赖的锚点类是否改名。若锚点被 R8 改名，策略匹配会整体失配且不会体现为计数差异。
- 验证：用 module_source 读取 DetailUnitedModulePurifyPolicy 与 DetailUnitedPresentationPurifyPolicy，取出全部类名/方法名锚点；用 family_evidence 对 target 逐条按锚点解析，统计命中与未命中；真机上验证模块净化项是否实际生效。
- 证据：E005, E000

### pgc

PGC 页登记两条路径，均为 static_invoke_observed：pgc_legacy 215 类/0 Compose/251 边，pgc_theseus 1579 类/70 Compose/732 边。两版的三个计数完全一致，仅 fingerprint 变化（cb14eae4…→a8a816ce…、8a918059…→ca7f634b…），因此结构哈希差异优先解释为 DEX 重排或编译产物变化，而非新样式确认。协议侧 pgc_player_moss 12 定义/3 边、pgc_view_moss 14 定义/7 边两版一致；调用边数量很小且定义与边不是同一单位，不能据此得出 play/view 协议已被覆盖或未被覆盖的结论。冻结源码中的 PgcAutoActivityPopupLocator/PgcAutoActivityPopupFeatureInstaller/PgcAutoActivityPopupPolicy 是 PGC 页唯一的模块入口候选，未映射候选中同时存在 VersionAdapter 与 VersionAdapterContract，说明版本门控可能在别处集中判定。legacy 与 theseus 并存符合旧/新原生双栈形态，切换条件（版本、平板/宽屏、服务端开关）未在预取中出现，属未知。

证据：E006, E000

#### 路径：pgc_legacy

- 状态：static_invoke_observed
- 变化：classes=215、compose_methods=0、external_invoke_edges=251 与基线一致，fingerprint 由 cb14eae4… 变为 a8a816ce…，属于结构哈希变化而非计数变化。
- 可能影响：旧原生 PGC 路径仍静态存在，但模块 PgcAutoActivityPopup 系列是否针对 legacy 301/活动弹窗的类定位成功未知；若 legacy 仅在旧版或特定开关下启用，本版真机可能根本不走该分支，导致弹窗净化无对象可 Hook。
- 验证：用 module_source 读取 PgcAutoActivityPopupLocator 的搜索范围与类名候选，与 target 中 legacy 家族类名逐条比对；在真机上以低版本兼容路径进入 PGC 页（按 version/AB 开关），观察弹窗是否被拦截及安装器日志。
- 证据：E006, E000

#### 路径：pgc_theseus

- 状态：static_invoke_observed
- 变化：classes=1579、compose_methods=70、external_invoke_edges=732 与基线一致，fingerprint 由 8a918059… 变为 ca7f634b…；70 个 Compose 方法仅有两类样本，未穷尽。
- 可能影响：theseus 是当前主力 PGC 栈，若模块只适配 legacy 弹窗宿主，则 theseus 下的 Compose 弹窗与 Activity 启动路径可能缺少 Hook 点；反向若模块只认 theseus，则 legacy 无覆盖。哪条为当前真机路径取决于切换条件，未读运行条件。
- 验证：用 module_source 核对 PgcAutoActivityPopupPolicy 是否区分 legacy/theseus 并存在兜底分支；用 family_evidence 按 Compose 签名筛出弹窗相关类，与模块 Hook 目标比对；真机进入 PGC 详情与播放页记录安装器命中日志。
- 证据：E006, E000

### player

player 页两条登记路径均在目标 APK 上观测到静态调用边：player_java 853 类、0 Compose 方法、3091 条外部调用边，fingerprint db25f1…；player_kotlin 354 类、0 Compose 方法、477 条外部调用边，fingerprint 95cf90…。与基线 9230200 对比，两类数与外部调用边数逐一相同（853/3091、354/477），只有 fingerprint（41f105…、31aeec…）变化，且样本文件大小与证书完全一致，这是典型的类内方法体字节重排/混淆改名/编译器重编而非新播放器样式。协议侧 player_java_moss 18 定义/2 实际调用边、player_kotlin_moss 34 定义/3 实际调用边，两侧数值相同，说明 MOSS 通信面未见定义增删；但定义数与调用边数单位不同，不能相除推导覆盖率，2/3 条边在 18/34 定义中只代表少量实调用点，接口派发与就近调用未解析。模块侧涉播放器适配面很宽：PlayerBuffer、PlayerSpeed/SpeedSession、PlayerCapability、PlayerQuality、PlayerCodecForce、PlayerPopupPromotion、PlayerEndPageRecommend、PlayerInteractiveOverlay、SponsorPlayer 定位器与安装器均依赖具体反射点，本单元未逐一读取这些源码的解析条件，故哪个定位器会因 fingerprint 变化而失配属未知。runtime_enabled 全为 unknown，complete_coverage=false，状态为 installer_and_runtime_validation_required。结论：无证据支持播放器出现新原生/Compose 家族或新协议，变化为 candidate 级结构扰动，需安装器命中与真机日志确认。

证据：E000, E007, E011, E012

#### 路径：player_java

- 状态：static_invoke_observed
- 变化：类数 853、Compose 方法 0、外部调用边 3091 与基线完全一致，仅 fingerprint 由 41f105… 变为 db25f1…；APK 大小与签名证书不变。
- 可能影响：尚不能确认任何功能失效；可能影响依赖 player_java 具体类名/成员签名的定位器（如 PlayerBufferLocator、PlayerSpeedLocator、SponsorPlayerLocator 等反射点），因方法体字节变化可能带来混淆改名或成员重排，需安装器复核。
- 验证：真机安装 9.23.0 + 冻结源码构建模块，开启 Xposed 日志对每个 player_java 定位器的 locate 结果打点，比对是否仍命中同名同签名方法；对未命中项用 decompile_class 逐类核对方法签名，并用基线同版对比方法表差异以区分改名与结构变化。
- 证据：E000, E007, E011

#### 路径：player_kotlin

- 状态：static_invoke_observed
- 变化：类数 354、外部调用边 477 与基线一致，fingerprint 由 31aeec… 变为 95cf90…；无 Compose 方法数变化。
- 可能影响：可能影响按 Kotlin 类/协程边界挂 Hook 的功能安装器（如 SpeedSession、BufferSessions、SponsorPlayerSessions 等会话定位），但当前无调用边增减证据支持功能回归结论。
- 验证：对 player_kotlin 各 installer 打安装/命中日志，确认 Hook 实际注入的方法数；用 family_evidence 分页读取该家族全部类（当前仅两样本），核对会话类构造器与方法签名是否变化。
- 证据：E007, E011, E012

### danmaku

danmaku 页登记两条路径。danmaku_legacy 在目标与基线均为 absent：0 类、0 Compose 方法、0 外部调用边，fingerprint 为 4f53cd…（空集哈希）。按 absent 不等于功能消失的原则，这只能说明静态矩阵未在该家族下采集到类，不能推断旧原生弹幕实现已被移除，也不排除其被归入其他家族或位于未扫描 DEX。danmaku_kotlin 为 static_invoke_observed：118 类、2 个 Compose 方法、110 条外部调用边，fingerprint b3b9a2…；基线为同数 118/2/110，fingerprint 7daf97…，即计数完全一致、仅指纹漂移，属混淆改名/DEX 重排/编译差异的优先解释，不支持“新弹幕样式”。协议侧 danmaku_java_moss 22 定义、20 实际调用边，danmaku_kotlin_moss 46 定义、14 实际调用边，两侧相同；大量定义无可见实调用边，可能对应真机才走的服务端开关分支，静态不可见。模块侧 DanmakuPurifyFeatureInstaller/Policy 依赖具体弹幕节点或过滤点，本单元未读取其定位条件，且未确认其对 danmaku_kotlin 的 2 个 Compose 入口是否有 Hook 覆盖，故模块覆盖为 requires_installer_review，runtime_enabled 为 unknown。缺少新家族（如 Compose 弹幕渲染器替代）的直接证据，需真机确认弹幕渲染路径与净化是否仍生效。

证据：E000, E008, E011, E012

#### 路径：danmaku_legacy

- 状态：absent
- 变化：目标与基线均 absent（0 类/0 边），fingerprint 4f53cd…（空集哈希）不变。
- 可能影响：可能影响依赖旧原生弹幕类和方法的 Hook（若模块 DanmakuPurify 安装器仍按 legacy 定位器挂点，将在本版无从命中）；但也可能该家族在本快照的定义范围外被归类，功能是否消失未知。
- 验证：在真机开启弹幕播放并抓取模块安装日志，确认 DanmakuPurifyFeatureInstaller 是否报未找到目标类；用 family_evidence 检索 danmaku 相关家族清单，确认旧弹幕类是否被归入 danmaku_kotlin 或未登记家族。
- 证据：E008

#### 路径：danmaku_kotlin

- 状态：static_invoke_observed
- 变化：118 类、2 Compose 方法、110 外部调用边与基线一致，fingerprint 由 7daf97… 变为 b3b9a2…；无定义/边增减。
- 可能影响：可能影响按 Kotlin 弹幕渲染类或 Compose 弹幕节点挂钩的净化/过滤逻辑，尤其是 2 个 Compose 方法入口若为风格候选，样式切换可能绕过现有 Hook；当前无结构增删证据表明确失效。
- 验证：对 danmaku_kotlin 的 2 个 Compose 方法与外部调用边做逐一调用方核对（family_evidence 全量重读），并在真机验证弹幕过滤是否在长按/竖屏/宽屏与新旧渲染模式下均生效；比对模块 DanmakuPurifyPolicy 的判定条件与实际节点字段。
- 证据：E008, E011, E012

### story

story 页在本单元只有一条可分析路径 story_native：目标侧静态观测到 2064 个类、39 个 Compose 方法、2190 条外部调用边，evidence=static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review（E009）。与基线相比类数、Compose 方法数、边数完全一致（2189→2190，仅 +1 条边），但族指纹从 eb24364c… 变为 5887918e…（E009）。按方法定义数与调用边数不同单位的原则，不能由“类数不变”推出“样式未变”，也不能由指纹变化推出“新样式”：指纹变化可由 DEX 重排、R8 改名或单条调用目标变化引起，属于待区分项。story_kotlin 两侧类数均为 0、Compose 方法 0、边 0，指纹为空洞哈希 4f53cda1…，evidence=absent（E009）；这只说明冻结静态证据中没有登记到 Kotlin story 路径的类，不存在不等于页面功能消失，也不排除通过未归类调用者或服务端开关走别的实现。与 story 相关的模块源码候选包括 StoryActionIconsFeatureInstaller.kt、StoryPurifyFeatureInstaller.kt、HomeVerticalDetailFeatureInstaller.kt/Routing.kt 与 PlayerStoryFreeDataPromotionAccess.kt，但本单元未读取其解析点，无法判断 Hook 是否命中 2190 条边中的任何一条，因此模块覆盖未知。服务端视觉变体无结构变化时静态不可见，故不能宣称所有样式已穷尽。建议以安装器日志 + 真机 story 入口为最小补证方向。

证据：E009, E011, E012

#### 路径：story_native

- 状态：static_invoke_observed
- 变化：目标侧 2064 类/39 Compose 方法/2190 外部调用边保持不变（基线与目标类数、Compose 方法数相同，边数仅 +1），但族指纹由 eb24364c… 变为 5887918e…（E009）；变化类型登记为 structure_or_call_path_changed。
- 可能影响：可能只是单条调用边或 DEX 布局/混淆改名导致的指纹漂移，也可能是 story 原生族真实换了调用目标；两种解释都无法由现有计数区分。若为后者，依赖旧调用点的 story 相关 Hook（StoryActionIcons、StoryPurify、HomeVerticalDetail）可能静默不命中。模块覆盖仍为 requires_installer_review，不能推断已生效。
- 验证：1) 用 family_evidence(story_native, target/baseline) 抓取两侧两个类样本的 method_bodies_sha256 与 methods 列表，逐类做差集，定位那 1 条新增外部调用边的源与目标；2) 对差集方法判定是否为 R8 改名/重排（比对 superclass、字段描述符与序列化名是否一致）；3) 在真机抓取安装器日志中 story 相关 Installer 的安装结果与命中计数，确认回调是否被触发；4) 分别验证 story 入口在默认与平板/宽屏档位下的渲染路径是否相同。
- 证据：E009, E011, E012

#### 路径：story_kotlin

- 状态：absent
- 变化：目标与基线两侧均为 0 类、0 Compose 方法、0 外部调用边，指纹同为空洞值 4f53cda1…，无变化（E009）。
- 可能影响：本版冻结静态证据中不存在登记为 story_kotlin 的实现，因此没有可被该路径 Hook 命中的静态目标；但这不代表该路径功能消失，可能是实现仍在未归类的调用者中、或由服务端开关控制而静态不可见。
- 验证：1) 复核 story 入口在 9230300 上的实际渲染栈，确认是否存在 Compose/Kotlin 实现的第二种 story 样式候选；2) 检查安装器侧是否有对 story_kotlin 的兜底分支与未知调用者回退；3) 若仍然 absent，登记为“静态不可见”，在真机上以 UI 行为验证而不是要求静态证据。
- 证据：E009

### mine

mine 页两条登记路径均有静态调用证据。mine_native：205 类、6 Compose 方法、47 条外部调用边；mine_account_model：132 类、0 Compose 方法、44 条外部调用边（E010）。两侧类数、Compose 方法数与边数完全一致，但两条路径指纹都与基线不同（a09fc113… vs 944ddd56…；b67a28e8… vs e63bfae6…，E010）。这构成典型的“结构哈希变化但计数不变”形态：优先排查 R8 混淆改名、DEX 重排、编译器版本变化或重复包装层，而不是直接声称出现新样式。mine_native 含 6 个 Compose 方法，说明我的页存在 Compose 渲染参与，但未读到运行条件，无法判断是否为主路径。首页族深挖显示模块定位新框架依赖序列化名锚点（TAB_DATA_SERIAL、TAB_ITEM_SERIAL）与未混淆的 HomeFrameViewModel 类名，并明确 8.92.1 起 MainActivityV2 按 frameSwitch（屏幕尺寸档位 large/medium、服务端 dd.use_new_home_frame、SP sp_key_new_home_frame_test）二选一（E017、E018、E015）；home_legacy 族抽样中亦出现 mineV2.menuGroups.RedDotColorInfo 等类（E013），说明“我的”页条目在 legacy 路径中也有承载，多路径并存需要区分。mine 相关模块源码候选为 MineComponentFilterFeatureInstaller.kt、MineComponentSnapshot.kt、MineVipFeatureInstaller.kt 及 runtime/MineComponentSnapshot* 四个文件，但本单元未读取其定位逻辑，注释/浏览记录卡片 HostMineReadingCard.kt 也未核实，故模块覆盖与快照协议契约均保留为未知。

证据：E010, E013, E015, E017, E018

#### 路径：mine_native

- 状态：static_invoke_observed
- 变化：目标侧 205 类/6 Compose 方法/47 外部调用边，与基线计数完全相同，但族指纹由 944ddd56… 变为 a09fc113…（E010）；变化类型登记为 structure_or_call_path_changed。
- 可能影响：计数一致而哈希变化，更可能来自 R8 改名/DEX 重排/编译器变化或包装层，但也不能排除 mine 原生族内部换了字段或调用目标，导致按名字/签名匹配的 Hook（我的页组件过滤、VIP、阅读卡）匹配失配或部分失配。模块覆盖仍是 requires_installer_review。
- 验证：1) family_evidence(mine_native) 抓两侧两个类样本的 method_bodies_sha256 与 methods，确认方法体差异是否仅限常量/顺序；2) decompile_class 抽查 1–2 个含 Compose 方法的 mine 类，确认方法签名是否迁移；3) 读取 MineComponentFilterFeatureInstaller.kt 与 MineComponentSnapshot.kt 的定位点，核对是否使用混淆名；4) 真机在默认与平板/宽屏下分别打开“我的”页，记录组件过滤是否实际生效与安装器日志。
- 证据：E010, E013

#### 路径：mine_account_model

- 状态：static_invoke_observed
- 变化：目标侧 132 类/0 Compose 方法/44 外部调用边，与基线计数完全相同，但族指纹由 e63bfae6… 变为 b67a28e8…（E010）；变化类型登记为 structure_or_call_path_changed。
- 可能影响：账号模型族通常是数据层，计数不变而哈希变化可能只是序列化器/混淆名漂移；若模型字段被重命名或迁移，依赖模型访问（如 MineComponentSnapshot 快照、VIP 状态读取）的模块读取点可能返回 null 或旧值，表现为 UI 不更新而非崩溃，难以察觉。
- 验证：1) family_evidence(mine_account_model) 比对两侧类样本字段表与方法表，确认字段名/描述符差异；2) decompile_class 抽查一个模型类，确认序列化名与字段顺序是否变化；3) 读取 MineComponentSnapshotStore/QueryContract 的契约，核对快照字段与宿主模型的对应关系；4) 真机登录态下验证 VIP 标识与组件快照刷新是否随账号切换更新。
- 证据：E010, E017

### F001：comment_compose 指纹变化以同名枚举方法体微调为主，暂不支持“新评论样式”假设（未排除）
事实：两侧 comment_compose 均为 2140 类、178 个 Compose 方法，外部调用边由 1138 增至 1139，指纹 fe07f379…→45a1ae60…（E001）。重读家族证据（E011/E012/E021）显示 Lkntr/common/comment/card/action/CardReportAction$CommentCardAllClick$Pos; 在两侧字段总数为 57、方法总数为 7、字段名与类型逐一一致，仅 method_bodies_sha256 由 ee850a22… 变为 dee68c4d…；抽取的其他样本（publisher/core/a$d、section/ui/CommentSectionPager…lambda、common/model/QuizH5Type、publisher/integration/CmpCommentPublisherHost$a）呈现常规 Kotlin 生成结构，未见新增样式的类族特征。推断：最省解释是 <clinit>/常量表或 DEX/编译器层变化，但样本仅 5 类（每家族上限 2 类 + 重读补充），不足以代表 2140 类；新增那条外部调用边所属类与方法尚未定位，故既不能宣布“非新样式”，也不能升级为新样式候选。
反例与替代解释：替代解释一：R8/DEX 重排导致同名类方法体哈希整体漂移，与语义无关；替代解释二：确有新增举报/审核动作枚举值并伴随布局差异，属真实样式候选；替代解释三：两侧家族归类口径不完全一致（同一类被划到不同家族），导致指纹差异。现有样本无法在三者间判定。
建议：下一步：对 kntr/common/comment/card/action 与 route 包做逐类 method_bodies_sha256 差集，并定位 1138→1139 那条新增外部调用边的源方法与目标，确认是否对应新增卡片动作入口；若只是 <clinit> 常量差异则按“指纹变化、定位器需复核”处理，若出现 Compose 函数签名/@Composable 序号变化再升级为样式候选。
证据：E001, E011, E012, E021

### F002：三条原生评论路径规模极小且运行时启用未知，模块安装器覆盖仅可标为待核
事实：comment_native_legacy 46 类/128 边、comment_native_next 4 类/13 边、comment_native_exp3 11 类/18 边，与基线规模完全一致、仅指纹改变（E001）；五条 comment 路径的 runtime_enabled 均为 unknown、module_coverage 均为 requires_installer_review。协议侧 comment_java_moss 50 定义对 50 实际边、comment_kotlin_moss 130 定义仅 25 实际边（E001），只能说明 Kotlin MOSS 存在大量在本次静态视图中未见调用者的定义，不能换算成“无消费者定义数量”，也未排除反射或接口分发。ReplyMoss/KReplyMoss 出现在未登记协议清单，其与旧/新原生、Compose 的关系不可静态判定。本轮未读取 CommentNativeBindingCatalog、CommentNativeSupplementBridge、VersionAdapter 等安装器源码，因此模块是否按类数门槛或按签名匹配覆盖这三条路径仍未知。
反例与替代解释：若真机日志显示 native_next/exp3 从未实例化，其指纹变化可视为无影响噪声；若 ReplyMoss 被旧原生与 Compose 共同引用，则需登记共享协议条目并重评两条路径；若 Kotlin MOSS 的未见调用者定义均由服务端开关控制，则当前静态缺口属已知盲区而非故障。
建议：下一步：(1) 真机在实验开关开/关两种账号下抓取评论容器类，记录 legacy/next/exp3 实际加载情况；(2) 比对 CommentNativeBindingCatalog 与 CommentNativeSupplementBridge 的期望签名与 9230300 原生类实际方法表；(3) 对 Kotlin MOSS 未见调用者的定义做最小抽样，排查反射或接口分发调用者。
证据：E001, E019

### F003：动态页三渲染栈并存且仅指纹变化，切换条件与净化分发覆盖均未知
事实：dynamic_legacy 2020 类（含 53 个 Compose 方法）/1444 边、dynamic_compose 906 类/133 方法/449 边、dynamic_opus 889 类/41 方法/267 边，三者与基线规模一致，仅指纹变化（E002/E020）。dynamic_legacy 内部含 Compose 方法，说明家族名并不等于渲染实现，按家族名分发净化策略存在误命中风险。重读 dynamic_opus 样本（E022）为 opusDetail 包的状态机 Action、GoodsLinkSource 枚举与 CompositeExternalInterceptor 协程类，未见与模块动态净化/标签页 Installer 目标的直接对应，但这是 5 类抽样，不能代表 889 类全貌。协议侧 dynamic_java_moss 134 定义对 134 边、dynamic_kotlin_moss 382 定义仅 27 边，两数非同一单位、不可相除推导覆盖率；DynamicMoss/KOpusMoss/OpusMoss/CampusMoss 未登记，三栈是否共享消费者无样本支持。切换条件（内容类型、宽屏/平板、服务端开关）在静态视图中完全不可见，DynamicPurifyPolicy 与 DynamicTabsFeatureInstaller 源码本轮未读。
反例与替代解释：若真机显示 Opus 长文复用 dynamic_legacy 类而非 dynamic_opus 家族，则“三栈互斥”假设被推翻，需按实际调用链重划家族边界；若 27 条实际边全部来自单一栈，则跨家族共享假设不成立；若三栈差异全部来自服务端开关且无结构变化，则属静态不可见的已知盲区。
建议：下一步：手机与平板/宽屏两种布局下分别打开纯视频动态、图文动态与 Opus 长文，记录实际渲染栈类与调用链；据此校准 DynamicPurifyPolicy 分发条件；补登记 OpusMoss/KOpusMoss 并核对模块 Opus 内容类型识别点；对 dynamic_kotlin_moss 的 27 条实际边追溯所属家族。
证据：E002, E020, E022

### F004：首页新框架解析以序列化名+dex 字段排序为锚，HomeFrameViewModel 形状未见计数级变化但需真机确认 Found
事实：目标包 HomeFrameViewModel 仍存在，字段 b/c/d..j 为 StateFlow/Flow<List<…>>，并有 dispatchAction 协程入口与 F1 状态写入（E017）；两侧 home_new_frame 类数 66、Compose 方法 11、外部边 60 完全相同，仅指纹变化（E003/E014）。模块 HomeFrameTabLocator 以该未混淆类为起点，两跳收集候选类，用 HomeTabData/HomeTabItemData 序列化名与重建的 dex 字段顺序匹配 tab/bottom 槽位，default_selected 读不到即整层 Failed（E018）；HomeFrameListHook 挂全部构造器并在最外层处理，用 FilteredTabList 防 copy() 回写丢失隐藏项（E015）。推断：本轮未见结构变化时，最可能的失效点是序列化元素顺序/字段类型漂移或构造器集合变化，而非新样式；另一可能是仅方法体与常量池重排导致指纹变化，功能实际不受影响。
反例与替代解释：若真机上解析为 Found 且顶栏/底栏过滤生效，则可推翻“形状漂移”推断，指纹变化仅为重排；若界面在平板与手机上表现不同，则说明实际走的是 frameSwitch 的另一分支，home_legacy 也可能参与，需改查旧框架路径。
建议：真机置新框架（large/medium 屏或 dd.use_new_home_frame=true）后读取解析状态日志；若为 Failed，按 reason（missing-tab-data / tab-data-shape / tab-item-default-selected 等）分别补证。
证据：E003, E014, E015, E017, E018

### F005：首页旧框架仅指纹漂移，缺少数值以外的调用方与类级差异证据
事实：home_legacy 两侧均为 417 类 / 65 Compose 方法 / 293 外部调用边，指纹 b5921b0d…→881df9b0…（E003），抽样类落在 mineV2、路由拦截器、StartupFragmentV2 等边缘位置（E013），未覆盖首页组件过滤、顶栏、卡片间距等模块实际 Hook 目标的调用边。推断：在计数不变的前提下，指纹变化可能由混淆改名、DEX 重排或方法体改动引起；模块 HomeComponentFilterFeatureInstaller/HomeTabFilterFeatureInstaller 等按类名与方法签名定位，若宿主类名重排，静态计数不变但定位会失败。
反例与替代解释：若逐类比对显示 module 引用的类哈希均未变，则 home_legacy 变化与本模块无关；若出现模块引用类被改名或迁移到新包，则是实质断链风险，应升级为 needs_runtime 并给出定位器补丁点。
建议：以 9230200 与 9230300 的同名类逐一对比 method_bodies_sha256，筛出实际变化类，再确认这些类是否被模块安装器引用。
证据：E003, E013

### F006：搜索页两条路径各少 1 条外部调用边，定位器依赖未混淆短名池与唯一回调，候选歧义会导致整层不装
事实：search_native 外部调用边 4085→4084、search_compose 1107→1106，两侧类数（1149 / 1538）与 Compose 方法数（1 / 354）与基线相同，结构指纹同时变化（E004），因此只有“边级变化”是实证，变化边所属类与方法未被定位，不能推出功能消失或新样式。已登记协议 search_java_moss（24 定义 / 23 实际调用边）与 search_kotlin_moss（52 定义 / 18 实际调用边）两侧同值、runtime_enabled 未知，定义数与调用边数口径不同，不能相除或据此推覆盖率，也不证明协议未被使用（E004）。模块侧 E016 显示 SearchHomeRecommendLocator 以未混淆短名（SearchSquareType、SearchReferral$Guess、discover 包 a–z 根类 + SearchDiscoverViewModel、a–z/0–9 单字符与数字后缀）探测投递宿主，要求 getHistoryList 与唯一 List<SearchSquareType> 回调命中，否则 singleOrNull 返回 null 导致整层不装；注释说明约 700 次探测仅在安装期执行一次并进类缓存，candidateCount 用于区分“宿主无该结构”与“候选歧义”。推断：单边减少更可能来自调用点合并或编译器差异；但若变化恰落在 discover 投递回调，或宿主新增同形状回调类使候选数大于 1，则推荐过滤会静默失效——后者是候选歧义回归，不能当作样式变更。MOSS 侧：KotlinMossChannel / KotlinMossReplyBridge 未映射到任何登记路径，属未归类调用者，其实际注册点与兜底路径尚未读取，与传统路径的关系应视为未知而非已确认失效。源码快照为 published_unverified_worktree（working_tree_dirty=true），相关结论须按文件哈希追溯。
反例与替代解释：若变化边所属类与方法签名未变、真机定位 Found 且候选数为 1，可判定为无害重排，本轮结论收敛为“无实质变化”；若定位为 Failed(候选歧义)，则是定位条件回归而非宿主新增样式，应修定位器；若 KotlinMossChannel 确实注册了搜索相关 Moss 且运行时触发，则需新增搜索页 MOSS 消费者登记，而不是把该路径判为失效。
建议：1) 按同名类对比 9230200/9230300 的 method_bodies_sha256，定位那一条变化边所属类与方法，确认是否属于 discover 投递回调或搜索历史/默认词调用链；2) 真机打开搜索页并触发页面跳转，记录 SearchHomeRecommendLocator 的 Found/Failed 与 deliveryCandidateCount，若大于 1 需按 reason 放宽或收窄定位条件；3) 单独读取 KotlinMossChannel / KotlinMossReplyBridge 的注册点与兜底分支，确认其消费的是哪一份 SearchMoss，并决定是否登记为搜索页消费者。
证据：E004, E016

### F007：详情/PGC 四条路径仅家族指纹变化、计数逐项不变，优先按 DEX 重排或混淆改名而非新样式处置
事实：detail_theseus_ugc（E005：1590 类/22 Compose/494 边，指纹 85c0200f…→adc62828…）、detail_theseus_united（E005：3776/61/3617，2935a641…→70fa0b43…）、pgc_legacy（E006：215/0/251，cb14eae4…→a8a816ce…）、pgc_theseus（E006：1579/70/732，8a918059…→ca7f634b…）四者的 classes、compose_methods、external_invoke_edges 与基线逐项相等，仅 fingerprint 改变；detail_legacy 两侧同为 absent（E005/E000）。推断：类/方法/边计数不变而整体哈希改变，更符合 DEX 重排、R8 混淆改名、编译器版本变化或重复包装层，而非新增样式；指纹不是版本适配依据。方法学旁证取自未登记的 comment_compose 家族（E011 target 2140 类/178 Compose/1139 边；E012 baseline 2140/178/1138）：两侧类数与 Compose 方法数相同、边数仅差 1，而样本类 CardReportAction$CommentCardAllClick$Pos 的 method_bodies_sha256 由 ee850a22… 变为 dee68c4d…，说明计数不变时方法体哈希仍可漂移。注意该样本 fields 摘录已截断（显示 8 项，total_fields=57），不能据此推断字段增删；E011/E012 仅作方法学反例，不是 detail 页登记路径的变化证据。待真机验证：本版真机上 ugc/united/legacy/theseus 哪条家族被实际加载、哪个安装器命中。
反例与替代解释：若后续取得宿主类清单并按类名对齐，发现某个登记家族出现新增类或新增 Composable 签名，则哈希变化可包含真实结构变化而非仅重排；若真机在应出现该家族页面（详情/PGC 详情）时未加载对应家族类，说明存在静态未见的分流开关，当前推断需修正。
建议：不要以 fingerprint 变化为依据改动版本白名单或新增兼容条目；改为把模块定位锚点（类名、方法签名、序列化名）在 target 上逐条静态解析，找出因改名或签名变化而失配的锚点，再决定是否需要兼容处理；同时用真机日志核对各路径家族的实际加载情况。
证据：E005, E006, E011, E012, E000

### F008：评论区多路径：模块侧存在 Java/Kotlin MOSS 与 Compose 拓扑多个候选处理面，本版实际启用路径与 Hook 命中均未知
事实：detail 页协议为 detail_java_moss（32 定义/30 实际调用边）与 detail_kotlin_moss（76 定义/34 实际调用边），两版定义与边数一致，runtime_enabled 均为 unknown（E005/E000）；定义数与调用边数单位不同，禁止相除推导覆盖率，边也不解析接口派发。详情页三条登记路径中两条为 static_invoke_observed（ugc 22 Compose、united 61 Compose），预取每家族仅 2 个类样本，未穷尽 Composable。冻结源码候选清单含 DetailModulePurifyFeatureInstaller/Policy、DetailViewPurifyFeatureInstaller/Policy、DetailUnitedModulePurify/DetailUnitedPresentationPurify、KotlinMossChannel、KotlinMossReplyBridge、NativeFeedbackPanel、ReplyTopologyComposeMenu、ReplyTopologyGraphBuilder 等，均属未映射多路径候选，本轮未读取其匹配条件与版本门控，故不能断言任一 Hook 在本版定位成功或生效。推断（待验证）：评论区可能同时存在 Java MOSS、Kotlin MOSS、Compose 拓扑/菜单三类处理面，其中依赖 Compose 节点或拓扑识别的 Hook 比协议 Hook 更易受重排与改名影响。旁证（仅方法学）：未登记的 comment_compose 家族两侧同为 2140 类/178 Compose、边数 1139 对 1138 相差 1（E011/E012），提示计数不敏感的变化确实存在，但不能据此推断 detail 页 Compose 覆盖状况。待真机验证：两类 MOSS 在评论加载与回复提交时是否被实际触发，Compose 菜单是否被注入，跨家族（评论区/动态页）是否有共同协议消费者。
反例与替代解释：若真机日志显示仅 Kotlin MOSS 路径被触发、Java MOSS 调用边在实际场景中不被走到，则 Java 侧适配可降级为观察项；若 Compose 拓扑构建报告节点定位失败而协议 Hook 正常，则问题应归因于 Compose 结构变化而非协议定义变化；若两者均命中，则说明本版评论多路径并存且当前 Hook 覆盖足够，但仍需安装器审查方可下结论。
建议：执行最小补证：读取 KotlinMossChannel 与 KotlinMossReplyBridge 的注册点与匹配条件，确认是否依赖已被改名/改哈希的类或方法体；读取 ReplyTopologyComposeMenu 的定位条件判断是否读取 fingerprint；真机上分别在评论列表渲染与回复入口注入两处采集安装器命中/未命中日志，并区分 legacy_v2/legacy/next/compose 实际加载的评论容器。
证据：E005, E000, E011, E012

### F009：player_java 与 player_kotlin 家族类数/Compose 方法数/外部调用边数与基线逐项相同，fingerprint 漂移不足以证明新播放器样式
事实：prefetch（E007）显示 player_java 853 类 / 0 Compose 方法 / 3091 外部调用边、player_kotlin 354 类 / 0 Compose 方法 / 477 外部调用边，目标与基线数值逐项完全相同，仅 fingerprint 变化（41f105…→db25f1…、31aeec…→95cf90…）；两侧 APK 大小 256476866 与签名证书 93ba27… 相同，version_name 同为 9.23.0，仅 versionCode 9230200→9230300。协议侧 player_java_moss 18 定义/2 边、player_kotlin_moss 34 定义/3 边两侧相同，定义数与调用边数单位不同，不可相除推导覆盖率。推断：方法体字节重排、R8 改名或编译器差异即可让整族指纹变化而保持类数与调用边不变，这是比“新增播放器样式”更简洁的解释；同理，计数不变也不证明依赖具体方法签名的定位器仍命中。待真机验证：只有安装器 locate/apply 日志与真机行为才能区分命中与失配。
反例与替代解释：若对 player_java/player_kotlin 代表类做目标与基线方法表对比后发现新增/删除方法或签名变化（例如倍速面板、缓冲参数构造器改写），则“仅重排”判断被推翻，应改判为真实结构变更；反之若方法表完全一致且定位器全部命中，则指纹漂移可归为编译/排布差异。
建议：把这两条 fingerprint 变化登记为结构扰动而非样式候选：先跑 player 定位器命中审计（PlayerBufferLocator、PlayerSpeedLocator/PlayerSpeedSessionLocator、SponsorPlayerLocator、PlayerCapability/Quality/CodecForce 相关安装器），逐项记录 locate 成功/失败与方法签名匹配情况；仅当出现类数/Compose 方法数/调用边增减或新入口签名时，才升级为样式候选。
证据：E007, E008, E000

### F010：danmaku_legacy 两侧 absent、danmaku_kotlin 仅指纹漂移：净化 Hook 目标解析与 legacy 兜底均未核实
事实：prefetch（E008）显示 danmaku_legacy 在目标与基线均 0 类 / 0 Compose 方法 / 0 外部调用边，fingerprint 为空集哈希 4f53cd… 不变；danmaku_kotlin 118 类 / 2 Compose 方法 / 110 外部调用边，两侧计数相同，fingerprint 7daf97…→b3b9a2…；danmaku_java_moss 22 定义/20 边、danmaku_kotlin_moss 46 定义/14 边两侧一致，即若干协议定义无静态可见实调用点，可能由服务端开关或运行时分支驱动。runtime_enabled 全 unknown，module_coverage 全 requires_installer_review。推断：legacy 家族在本矩阵口径下无类可采集，若模块仍保留针对旧原生弹幕类的挂点，其在本版无静态目标；但 absent 不等于功能消失，旧实现也可能归入未登记家族或位于未扫描区域，且 kotlin 家族的 2 个 Compose 入口是否被 Hook 覆盖未知。本单元未读取 DanmakuPurifyFeatureInstaller/Policy，故不得推断净化失效或已覆盖。
反例与替代解释：若真机日志显示净化仍命中目标并成功过滤，则“legacy absent 导致失效”的推断被推翻，说明实际挂点在 kotlin 家族或其他未登记家族；反之若安装器报未找到目标类且无 kotlin 入口兜底，则确认为覆盖缺口。若 danmaku_kotlin_moss 无实调用边的定义在真机由服务端开关触发，则相关路径只能列为静态不可见项。
建议：最小补证：(1) 读取 DanmakuPurifyFeatureInstaller.kt 与 DanmakuPurifyPolicy.kt，列出目标类/字段/方法与是否有兜底分支；(2) 用 family_evidence 全量重读 danmaku_kotlin，核对 2 个 Compose 方法与 110 条边的实际调用方是否落在净化目标内；(3) 真机 9.23.0 播放正片弹幕并开启净化，抓安装日志与过滤计数，验证是否命中目标类以及横屏/竖屏/宽屏下是否生效。
证据：E008, E000

### F011：mine 两条路径「计数不变、指纹全变」：按混淆改名/DEX 重排排查，不作为新样式
事实：mine_native（205 类/6 Compose 方法/47 边）与 mine_account_model（132 类/0 Compose 方法/44 边）在基线与目标两侧逐项相等，指纹分别 944ddd56…→a09fc113…、e63bfae6…→b67a28e8…（E010）。推断：计数守恒而哈希改变最先应归因于 R8 改名、DEX 重排、编译产物顺序或包装层，而非新增家族；也可能是某个方法体换用了外部调用目标，因外部边数守恒而计数不变。反例/替代解释：E010 仅给每族两个类样本，无法覆盖全套实现；E013 只说明 legacy 首页族中存在 mineV2.menuGroups 等类，说明“我的”页条目可能存在于多套渲染栈，不证明 mine_native 内部变化；E017 为 khome 新框架 ViewModel 证据，与 mine 页无调用边关系。影响面：按名字/签名匹配的我的页组件过滤、VIP 标识、组件快照读取可能静默不命中，界面无变化且无异常日志。缺口：本单元未读取 MineComponentFilterFeatureInstaller/MineComponentSnapshot*/MineVipFeatureInstaller/HostMineReadingCard，模块覆盖与快照契约映射为未知。
反例与替代解释：若差分显示差异仅落在方法体前缀常量、行号或类内成员顺序，且序列化名与字段描述符一致，则推翻“调用路径变化”，降级为构建漂移；若差分显示某方法体新增或替换了对外部类的调用且属于 Installer 挂载点，则推断被推翻，进入适配修复评估；若安装器日志显示全部定位失败，则问题在定位器而非模型层。
建议：先逐类差分再看计数：用 family_evidence 抓 mine_native 与 mine_account_model 两侧全部类样本的 method_bodies_sha256 与字段描述符，按类名+序列化名双口径做差集；对差集类用 decompile_class 判断改名还是方法体改变。只有确认外部调用目标真的替换，才升级为调用路径变化问题。随后读取 MineComponentFilterFeatureInstaller.kt/MineComponentSnapshotStore/QueryContract 的定位与映射条件，并在默认与平板/宽屏档位真机各开一次“我的”页，采集定位成功/失败与 hook 命中日志。
证据：E010, E013, E017

### F012：story_native 外部边 2189→2190、类/Compose 计数不变：需定位唯一新增边与模块命中点
事实：story_native 目标 2064 类/39 Compose 方法/2190 边，基线 2064 类/39 Compose 方法/2189 边，仅外部调用边 +1，指纹 eb24364c…→5887918e…（E009）。story_kotlin 两侧 absent（空洞指纹 4f53cda1…，E009），无第二条已登记栈可互证。推断：最可能是某方法体新增了一条外部调用，也可能是 DEX 重排导致的整体哈希漂移；同一版本相邻构建（9230200→9230300）下两种解释都成立。反例：若新增边落在任何 Installer 都不覆盖的类（工具/日志调用），Hook 覆盖实质不变；若落在挂载方法或触发回调上，命中语义随之改变。缺口：本单元未读取 StoryActionIconsFeatureInstaller/StoryPurifyFeatureInstaller/HomeVerticalDetailFeatureInstaller 的定位条件，因此模块覆盖与是否命中 2190 条边中任一为未知。
反例与替代解释：若差集方法只是新增日志/工具类调用且不涉及任何 Installer 挂载目标，则推翻“调用路径变化影响适配”的推断，降级为构建漂移；若差集正好落在 Installer 挂载方法或回调，则升级为确定的适配风险，仍需真机确认生效。
建议：用 family_evidence(story_native) 对目标与基线两侧类样本做方法表差集定位那 1 条边，再用 decompile_class 读取差集类确认归属；并行读取 StoryActionIconsFeatureInstaller.kt 与 StoryPurifyFeatureInstaller.kt 的定位条件判断是否依赖混淆名与是否存在未命中兜底；最后真机采集 story 入口安装器 locate/apply 日志与命中计数。
证据：E009

## 重点项独立复核

同一模型以独立上下文复核；不代表人工审查或真机验收。

### 复核页面：comment
评论区 5 条登记路径（legacy_v2 / native_legacy / native_next / native_exp3 / compose）在 9230300 与基线 9230200 之间规模全部一致：legacy_v2 495 类/730 边、native_legacy 46 类/128 边、native_next 4 类/13 边、native_exp3 11 类/18 边、compose 2140 类/178 个 Compose 方法（E001）。唯一变化是各路径结构指纹全部改变，唯一可见的计数差异是 compose 外部调用边 1138→1139，其余路径类数与边数不变。深挖重读 comment_compose（E011/E012/E021）显示同名枚举 CardReportAction$CommentCardAllClick$Pos 字段（57）与方法（7）完全一致，仅 method_bodies_sha256 由 ee850a… 变为 dee68c…，符合 clinit/常量表或 DEX 重排解释；但样本仅 5 类、每家族 2 类，不能外推整套 2140 类，新增那条外部调用边的具体来源仍未定位。四条原生路径类数极小（4~46），静态边存在不等于真机加载。协议 comment_java_moss 50 定义/50 边、comment_kotlin_moss 130 定义/25 边（E001），Kotlin MOSS 大量定义无静态消费者，ReplyMoss/KReplyMoss 未登记，跨家族消费者无法判定。全部路径 runtime_enabled=unknown、module_coverage=requires_installer_review，不得宣称适配通过；服务端 A/B 视觉变体静态不可见。
证据：E001, E011, E012, E019, E021

### 复核页面：dynamic
动态页 3 条登记路径规模与基线完全一致：dynamic_legacy 2020 类/53 Compose 方法/1444 边，dynamic_compose 906 类/133 方法/449 边，dynamic_opus 889 类/41 方法/267 边；仅指纹变化（legacy 2201c287…→426e4a09…，compose 99f4384f…→d6efa1ee…，opus 06d0db93…→05b8e7bd…），无类数或边数增减（E002/E020）。因此当前只能表述为结构哈希变化，尚无证据指向新渲染样式；指纹变化同样可能来自 DEX 重排或编译变化。dynamic_legacy 内含 53 个 Compose 方法，说明按家族名分发净化策略有误命中风险，但切换条件（内容类型、宽屏/平板、服务端开关）静态完全不可见。协议侧 dynamic_java_moss 134/134、dynamic_kotlin_moss 382 定义仅 27 实际边；DynamicMoss/KOpusMoss/OpusMoss/CampusMoss 未登记。重读 dynamic_opus 样本（E022）仅见 opusDetail 包内状态机/拦截器类，未检出与模块净化/标签页 Installer 目标的直接对应关系，属抽样而非全集。全部路径 runtime_enabled=unknown、module_coverage=requires_installer_review，不得宣称适配通过。
证据：E002, E020, E022

### 复核页面：home
首页两条登记路径并存：home_legacy（417 类 / 65 Compose 方法 / 293 外部调用边）与 home_new_frame（66 类 / 11 Compose 方法 / 60 边）。E003 显示目标与基线计数逐项相同，仅结构指纹变化（home_legacy b5921b0d…→881df9b0…，home_new_frame 659cde37…→ba6cf8e2…），因此本轮只有“指纹漂移”这一事实，不能据此判定新样式、断链或功能消失；混淆改名、DEX 重排、方法体微调都可产生同结果。新框架侧锚点仍有证据：E017 反编译显示 HomeFrameViewModel 仍存在，字段 b/f106848c 为 MutableStateFlow/StateFlow，d–j 为 Flow/Flow<List<…>>，并有 MutableSharedFlow/StateFlow 与构造器中的字段写入；E018 显示模块 HomeFrameTabLocator 以该未混淆类为起点两跳收集候选、用 HomeTabData/HomeTabItemData 序列化名与 dex 字段排序 + 反序列化构造器参数窗口匹配 tab/bottom 槽位，不依赖混淆名；E015 显示 HomeFrameListHook 挂全部构造器、深度计数只处理最外层、用 FilteredTabList 标记防止 copy() 回写，且全删光时原样放行。旧框架侧抽样仅落在 mineV2 RedDotColorInfo 等边缘类（E013），未覆盖模块实际 Hook 的组件过滤/顶栏/底栏目标，属于抽样缺口而非“无变化”证据。两条路径 evidence 均为 static_invoke_observed、runtime_enabled unknown、module_coverage requires_installer_review：静态调用存在不证明真机启用，也未读安装器 VersionAdapter 分支，适配状态未知。平板/宽屏与服务端开关（frameSwitch、dd.use_new_home_frame、SP 开关）决定实际走哪条框架，静态不可见，需真机分别验证。
证据：E003, E013, E014, E015, E017, E018

### 复核页面：search
搜索页两条登记路径并存：search_native（1149 类 / 1 Compose 方法 / 4084 外部调用边）与 search_compose（1538 类 / 354 Compose 方法 / 1106 边）。E004 显示两侧类数与 Compose 方法数与基线完全一致，仅外部调用边各少 1（4085→4084、1107→1106）且结构指纹变化（f4d33268…→b045496e…，ac8ed33f…→64867f20…）。单条外部调用边减少在类结构不变时更可能来自调用点合并或编译器差异，静态证据无法定位其归属类，也不能推出“功能消失”或“新样式”；这是边级候选，需逐类方法体哈希定位。协议侧 search_java_moss（24 定义 / 23 实际调用边）与 search_kotlin_moss（52 定义 / 18 实际调用边）两侧同值、runtime_enabled unknown；定义数与调用边数口径不同，不能相除或据此推覆盖率，也不能证明协议未被使用。模块侧 E016 显示 SearchHomeRecommendLocator 以未混淆短名（com.bilibili.search2.api.SearchSquareType、SearchReferral$Guess、discover 包 a–z 根类与 SearchDiscoverViewModel、a–z/0–9 单字符与数字后缀）探测投递宿主，要求 getHistoryList 与唯一 List<SearchSquareType> 回调命中，否则 singleOrNull 返回 null 导致整层不装；代码注释明确 700 次左右探测在安装期执行并进入类缓存，且以候选数区分“宿主无该结构”与“候选歧义”。该定位器偏重未混淆名与短名池，属对混淆布局敏感点，但本轮无证据显示 9230300 已偏离这些形态。Compose 家族未读源码、未做签名比对；搜索页原生/Compose 并存栈、平板/宽屏差异与服务端开关的运行条件均未读到，静态不可见。
证据：E004, E016

### 复核页面：detail
详情页三条路径：detail_legacy（absent，两侧 classes/compose/边均为 0、指纹同为 4f53cda1…，E005），detail_theseus_ugc（1590/22/494，指纹 85c0200f…→adc62828…），detail_theseus_united（3776/61/3617，指纹 2935a641…→70fa0b43…），全部 evidence=static_invoke_observed、runtime_enabled=unknown、module_coverage=requires_installer_review（E005）。三项计数与基线逐项相等、仅指纹变化，优先按 DEX 重排/R8 改名/编译产物变化解释，不能认定新样式或功能变化；absent 也只能说明静态未命中，不代表旧原生详情消失。协议侧 detail_java_moss 32 定义/30 边、detail_kotlin_moss 76 定义/34 边两版一致（E005），定义与边单位不同，不能相除推导覆盖率，边也不解析接口派发。评论区重点：草稿引用的 comment_compose 家族（E011 target 2140 类/178 Compose/1139 边；E012 baseline 2140/178/1138）并非本页登记路径，只能作为“计数不变而方法体哈希/字段集合漂移”的方法学反例（如 CardReportAction$CommentCardAllClick$Pos clinit 哈希 ee850…→dee68…，baseline 样本中未见 CANCEL_DISLIKE_THREE_POINT 字段——但该样本 fields 被截断为 8 项而 total_fields=57，不能据此断言字段增删）。冻结源码中 DetailViewPurify/DetailModulePurify/DetailUnitedModulePurify/DetailUnitedPresentationPurify 安装器与 KotlinMossChannel、KotlinMossReplyBridge、ReplyTopologyComposeMenu 等均为未映射候选，本轮未读取其锚点与版本门控，无法判断任一 Hook 在本版是否命中，故模块覆盖必须留待安装器审查。源快照 working_tree_dirty=true，按文件哈希追溯。
证据：E005, E011, E012, E000

### 复核页面：pgc
PGC 页两条路径均 static_invoke_observed：pgc_legacy 215 类/0 Compose/251 边（指纹 cb14eae4b0e9…→a8a816ce2cf6…），pgc_theseus 1579 类/70 Compose/732 边（8a918059b60a…→ca7f634bcf9d…），三项计数与基线完全一致，仅指纹变化（E006），因此变化性质优先按 DEX 重排/混淆改名解释，不能确认为新样式；两侧 runtime_enabled 均 unknown，module_coverage 均 requires_installer_review。协议侧 pgc_player_moss 12 定义/3 边、pgc_view_moss 14 定义/7 边两版一致（E006），定义数与边数单位不同不可相除推导覆盖率，边数少也可能只是接口派发不可解析，不能据此判定协议被覆盖或失效。模块侧仅 PgcAutoActivityPopupLocator/PgcAutoActivityPopupFeatureInstaller/PgcAutoActivityPopupPolicy 三个候选文件在源码清单中出现，本轮均未读取内容，故无法判断其是否区分 legacy/theseus、是否存在定位失败兜底；未映射候选中 VersionAdapter/VersionAdapterContract 提示版本门控可能集中判定，属未知。legacy 与 theseus 并存符合旧/新原生双栈，但切换条件（屏幕档位、服务端开关、版本）未在预取中出现，属未知；平板/宽屏与服务端 A/B 视觉变体可能静态不可见。源快照 working_tree_dirty=true，按文件哈希追溯。
证据：E006, E000

### 复核页面：player
player 页两条登记路径在 prefetch（E007）中目标与基线的计数完全一致：player_java 853 类 / 0 Compose 方法 / 3091 外部调用边（fingerprint 41f105…→db25f1…），player_kotlin 354 类 / 0 / 477（31aeec…→95cf90…），APK 大小与签名证书两侧相同、版本号同为 9.23.0（versionCode 9230200→9230300）。因此可支持的事实仅为“结构指纹漂移”，混淆改名/DEX 重排/编译差异是优先解释，不支持新播放器样式；同时也不支持失效结论——计数不变既不证明 Hook 仍命中，也不证明已失配。协议侧 player_java_moss 18 定义/2 实际调用边、player_kotlin_moss 34 定义/3 边两侧相同，定义数与调用边数单位不同，不可相除推导覆盖率，接口派发与实际调用点未解析。runtime_enabled 两侧均 unknown，module_coverage 均 requires_installer_review，complete_coverage=false，status=installer_and_runtime_validation_required。模块侧播放器适配面涉及 PlayerBufferLocator、PlayerSpeedLocator/Session、PlayerCapability、PlayerQuality、PlayerCodecForce、PlayerPopupPromotion、SponsorPlayerLocator 等，本次复核会话未读取这些定位器源码，故哪一反射点会因方法体重排失配仍属未知，不得推断 Hook 覆盖。结论：不宣称适配通过，需安装器命中日志与真机验证。
证据：E007, E000

### 复核页面：danmaku
danmaku 页两条路径（E008 prefetch）：danmaku_legacy 目标与基线均为 absent，0 类/0 Compose 方法/0 边，fingerprint 为 4f53cd… 空集哈希不变；按 absent 不等于功能消失，只能说明该家族口径下未采集到类，不能断言旧原生弹幕实现被移除，也不能断言净化 Hook 缺目标。danmaku_kotlin 为 static_invoke_observed：118 类 / 2 Compose 方法 / 110 边，fingerprint 7daf97…→b3b9a2…，计数逐项相同，仅指纹漂移，属混淆改名或重排的优先解释，不支持“新弹幕样式”。协议侧 danmaku_java_moss 22 定义/20 边、danmaku_kotlin_moss 46 定义/14 边两侧一致，说明有若干定义缺静态可见实调用点，可能由服务端开关或运行时分支驱动，静态不可见；定义数与边数不可相除作覆盖率。runtime_enabled 全 unknown，module_coverage 全 requires_installer_review，complete_coverage=false。本次复核未读取 DanmakuPurifyFeatureInstaller/Policy 的目标类与兜底条件，也未核实 2 个 Compose 入口是否被 Hook 覆盖，故模块覆盖未知。结论：不得宣称适配通过，需安装器与真机双重验证。
证据：E008, E000

### 复核页面：story
story 页在本单元只有 story_native 一条可分析路径：目标侧 2064 类、39 个 Compose 方法、2190 条外部调用边，evidence=static_invoke_observed，runtime_enabled=unknown，module_coverage=requires_installer_review（E009）。复核重读确认基线侧为 2064 类/39 Compose 方法/2189 边，指纹 eb24364c…→5887918e…（E009），即结构哈希变化而规模计数基本不变，属于须排查的方向而非新样式结论。story_kotlin 两侧均为空洞指纹 4f53cda1…、0 类 0 边，evidence=absent（E009）；absent 只说明冻结静态证据未登记该类实现，不等于页面功能消失。草稿在该页误引 E011/E012（comment_compose 两侧证据）作为 story 依据，该引用与 story 页无关联，属跨页误引；本轮改以 E009 复核档位结论，story 的逐类方法体差分仍未执行，故“新增 1 条边的来源”“是否存在未归类 Kotlin/Compose 第二栈”“story 相关 Installer 是否命中 2190 条边中任一条”均为未知，只能按静态调用存在 + 真机/安装器验证待办处理。
证据：E009

### 复核页面：mine
mine 页两条路径均有静态调用证据且计数两侧完全一致：mine_native 205 类/6 Compose 方法/47 边，mine_account_model 132 类/0 Compose 方法/44 边；指纹分别 944ddd56…→a09fc113…、e63bfae6…→b67a28e8…（E010）。复核重读与草稿一致：这是“计数不变、哈希变化”形态，优先排查 R8 改名、DEX 重排、编译器差异与重复包装层，不能认定为新样式，也不能反推“样式未变”。草稿额外引用的 E013（home_legacy 抽样中出现 mineV2.menuGroups.RedDotColorInfo 等类）只能说明“我的”页条目在 legacy 首页族中也有承载类，支持存在并存路径的推断，但不能证明 mine 页真正的渲染栈或切换条件；E017/E018 来自 home_new_frame 的定位器与 ViewModel 证据，与 mine 页无直接调用边关系，草稿把它们当作 mine 证据属外推。本单元未读取 MineComponentFilterFeatureInstaller.kt、MineComponentSnapshot*.kt、MineVipFeatureInstaller.kt、HostMineReadingCard.kt，故模块覆盖与快照契约映射均未知，真机与安装器验证缺位。
证据：E010, E013, E017, E018

- F001 / revised：核心事实成立：两侧 comment_compose 均 2140 类/178 Compose 方法、外部调用边 1138→1139（E001），重读 E011/E012/E021 确认同名枚举字段 57、方法 7 不变而 method_bodies_sha256 改变，支持“常量/编译器/DEX 级微调优先于新样式”的推断。但草稿将结论写成“非新评论样式”，超出证据边界：仅 5 个类样本，不能外推 2140 类；新增的那一条外部调用边来源尚未定位；草稿还引用“基线独有 route/__1278d91b…Kt 空类”，本次重读未见该差异需再证。故降级为 candidate 并改写措辞为“暂不支持新样式假设、未排除”。（E001, E011, E012, E021）
- F002 / revised：路径规模事实与 runtime/installer 状态（E001）支持该发现，需真机与安装器复核的定性正确。但草稿对 Kotlin MOSS 写“105 个无消费者定义”，该数字是由 130 定义减 25 边推算得来，属不同单位的相减/推导，证据不支撑；安装器侧（CommentNativeBindingCatalog / CommentNativeSupplementBridge）草稿未实际读取源码，只能列为待核。故修订为不给出派生数字的表述，并明确源码未读边界。（E001, E019）
- F003 / revised：三栈规模一致、仅指纹变化的事实由 E002/E020 支持，“legacy 内含 53 个 Compose 方法、按家族名分发有误命中风险”属合理推断。但草稿把 Kotlin MOSS“是否存在跨家族共享消费者”作为发现标题的一部分，而证据仅给出 134/134 与 382/27 的计数，无任何跨家族调用者样本；且未读取 DynamicPurifyPolicy/DynamicTabsFeatureInstaller 源码，installer 覆盖只能标为待核。重读 dynamic_opus（E022）样本全部落在 opusDetail 包内的状态机/拦截器，未显示与净化目标的关系，不足以支撑“Opus 识别路径可能缺失”的强度。故修订标题与结论强度。（E002, E020, E022）
- F004 / retained：断言与证据一致且分级克制：E017 反编译确证 HomeFrameViewModel 存在并保留 StateFlow/Flow<List<…>> 字段与状态写入；E018 确证定位器以未混淆类为锚、依赖序列化名与 dex 字段排序/反序列化构造器参数窗口，且 default_selected 缺失即整层 Failed；E015 确证挂全部构造器、深度计数与 FilteredTabList 回写保护；E003/E014 确证两侧计数完全相同仅指纹变化。分析中把“最可能失效点”明确标为推断，并给出替代解释（仅重排则功能不受影响），符合不宣称适配通过的要求。存在的缺口（未读安装器 VersionAdapter 分支、frameSwitch 运行条件未读到）已在 alternatives 与建议中提请真机补证，不构成推翻理由。（E003, E014, E015, E017, E018）
- F005 / retained：E003 确证 home_legacy 两侧 417 类 / 65 Compose 方法 / 293 边逐项相同、仅指纹变化；E013 确证抽样类位于 mineV2 RedDotColorInfo、路由拦截器、StartupFragmentV2 等边缘位置，未覆盖模块实际 Hook 目标，分析已明确这是抽样缺口而非“无变化”证据。推断部分以“可能由混淆改名、DEX 重排或方法体改动引起”表述，未断言断链，替代解释（若模块引用类哈希均未变则与本模块无关）完整，level=candidate 与证据强度相称。（E003, E013）
- F006 / revised：核心事实成立（E004：两条路径各少 1 条边、类数与 Compose 方法数不变、指纹变化；E016：定位器依赖未混淆短名池并要求单一回调命中，否则整层不装），予以保留。但草稿把“未注册协议清单含多份 SearchMoss”作为未注册消费者断言，其来源不在本单元证据编号内（该清单来自 seed，非 E 证据），且草稿也自认 KotlinMossChannel 未映射到任何登记路径——这属于未归类调用者的补证任务，不能写成已存在的“分散 MOSS 通道导致静默失效”。修订为：保留边级变化与定位器候选歧义风险，MOSS 侧明确写作“未归类、需补审”，并补上 source 快照 dirty 追溯说明。（E004, E016）
- F007 / revised：计数层面事实成立：E005 显示 detail_theseus_ugc（1590/22/494，85c0200f…→adc62828…）、detail_theseus_united（3776/61/3617，2935a641…→70fa0b43…）、E006 显示 pgc_legacy（215/0/251）、pgc_theseus（1579/70/732）三项计数与基线逐项相等而指纹改变，detail_legacy 两侧 absent，因此“计数不变、仅哈希变化→优先按重排/改名解释、不得据此判定新样式”的结论保留。但草稿引用 comment_compose（E011/E012）作为同类反例并断言 baseline 样本“fields 列表缺少 CANCEL_DISLIKE_THREE_POINT”，该样本 fields 摘录被截断为 8 项而 total_fields=57，字段增删不能由此推断；且 E011/E012 不属于本页登记路径，只能作方法学反例，不能当作 detail 页家族的变化证据。故修订分析措辞与证据引用，结论方向与等级（candidate）不变。（E005, E006, E011, E012, E000）
- F008 / revised：事实骨架可保留：detail 页协议为 detail_java_moss（32 定义/30 边）与 detail_kotlin_moss（76 定义/34 边），两版一致且 runtime_enabled=unknown（E005/E000）；源码清单中确有 DetailModulePurify、DetailViewPurify、KotlinMossChannel、KotlinMossReplyBridge、NativeFeedbackPanel、ReplyTopologyComposeMenu、ReplyTopologyGraphBuilder 等候选文件，但均未读取，无法断言任一 Hook 生效。需修订两点：一是草稿把 comment_compose（E011 2140 类/178 Compose/1139 边）写成“详情页内 Compose 规模的独立体系”，该家族未在 detail 页登记路径中，不能据其推断 detail 路径的 Compose 覆盖；二是“评论区至少存在 Java MOSS、Kotlin MOSS、Compose 拓扑三类消费者”属推断而非已证，应显式标注为待验证假设。等级保持 needs_runtime，并把最小补证任务写进建议。（E005, E000, E011, E012）
- F009 / revised：核心断言（两侧计数逐项相同、仅 fingerprint 漂移，故不足以证明新样式）完全由 E007/E008 支持：player_java 853/0/3091、player_kotlin 354/0/477、danmaku_kotlin 118/2/110，danmaku_legacy 两侧 absent，APK 大小与证书一致。但草稿把该发现归页为 player 却在标题与分析中混入 danmaku 数据，并在 evidence 中引用与 player/danmaku 无关的 E011/E012（comment_compose）。按分配不得改归属页，故以修订保留并在 remaining_gaps 说明归属问题：补丁收紧为仅 player 两条路径的计数漂移结论，danmaku 侧对应结论下沉到 F010 与该页评估，移除 E011/E012 引用。（E007, E008, E000）
- F010 / revised：danmaku_legacy 两侧 absent（空集哈希 4f53cd…）、danmaku_kotlin 118/2/110 仅指纹漂移、MOSS 定义多于可见实调用边，这些均由 E008 直接支持，且尊重“absent 不等于功能消失”。但草稿多条断言超出证据：未读 DanmakuPurifyFeatureInstaller/Policy（本次复核会话也未读）却称“净化只能寄托于 kotlin 家族入口”，并以 E011/E012（comment_compose，与 danmaku 无关）作旁证；另有错别字“真机日得”。修订为仅陈述已知事实、把定位器源码读取与真机日志明确列为最小补证任务，删除无关引用。（E008, E000）
- F011 / revised：核心判断成立且被 fresh evidence E010 直接支持：mine_native 与 mine_account_model 两侧类数/Compose 方法数/外部边数逐项相等而指纹均变化，属“计数不变、哈希变化”，必须以混淆改名/DEX 重排/编译器/包装层为首选解释，不能当新样式。但草稿支持链中 E017（HomeFrameViewModel 反编译）与 E013（home_legacy 抽样含 mineV2 类）对 mine 页只提供并存路径与外推线索，不构成 mine 路径变化的证据，需在正文中明确其证明边界；同时草稿未声明模块源码未读、快照契约未核实的缺口，一并补入。（E010, E013, E017）
- F012 / revised：事实部分正确（story_native 2189→2190 边，类/Compose 计数不变，指纹 eb24364c…→5887918e…，E009），保留为需真机/深挖项。但草稿以 E011/E012 作证据，而 E011/E012 是 comment_compose 两侧证据，与 story_native 无关，属跨页误引，须剔除；同时草稿未说明 story 相关 Installer 源码本单元未读，需在正文标注该缺口。（E009）

### 尚未解决的证据缺口

- [1] comment_compose 新增的那一条外部调用边（1138→1139）的源方法、目标类与所属动作尚未定位，需逐类 method_bodies_sha256 diff 才能判断是否为新动作入口。
[2] F001 中“基线独有 route/__1278d91b…Kt 空类”差异在本次重读中未复现，需按名重读两侧家族样本确认是否存在，再决定是否作为重排证据。
[3] 本轮抽取的家族样本每侧仅 2~5 类，不能代表 2140/889 等规模的整套实现；尚未读取 module_source 中 CommentNativeBindingCatalog、CommentNativeSupplementBridge、CommentComposePurifyBridge、CommentLegacyCopyBridge、DynamicPurifyPolicy/DynamicTabsFeatureInstaller、VersionAdapter 等安装器源码，模块对 8 条路径的覆盖一律保持未知，不得推断 Hook 生效。
- [4] comment_kotlin_moss 130 定义 / 25 实际边与 dynamic_kotlin_moss 382 定义 / 27 实际边中未见调用者的定义，是否由反射、接口分发或服务端开关驱动尚未排查（定义数与调用边数不可相除推导覆盖率）。
[5] ReplyMoss/KReplyMoss、DynamicMoss/KOpusMoss/OpusMoss/CampusMoss 等未登记协议与已登记家族的调用关系未建立，跨家族消费者存在性未知。
[6] 评论区与动态页在服务端 A/B、宽屏/平板档位下的渲染栈切换条件静态不可见，需真机多账号、多布局对比验证。
- [7] 源码快照为 dirty worktree（repository_head 5422fad1…，working_tree_dirty=true），相关结论需按文件 sha256 追溯，后续复核应以实际哈希重新定位。
[8] 未读取 VersionAdapter / VersionAdapterContract 中 9230300 的版本分支，无法判断四条登记路径的安装器是否有显式版本门控与未命中兜底（home/search 均为 requires_installer_review）。
[9] home 两条路径的指纹变化来源未定位：缺 9230200/9230300 同名类 method_bodies_sha256 差分清单，无法区分混淆改名、DEX 重排与调用目标改变，也无法判断变化类是否被模块安装器引用。
- [10] home_legacy 抽样只覆盖 mineV2 RedDotColorInfo、路由拦截器、StartupFragmentV2 等边缘类（E013），模块实际 Hook 目标（组件过滤、顶栏、底栏、卡片间距）的调用边未被读取，属抽样缺口。
[11] frameSwitch（large/medium 屏、dd.use_new_home_frame、sp_key_new_home_frame_test）在真机上的实际取值未采集，home_new_frame 的 Found/Failed(reason) 解析状态与 HomeTabData/HomeTabItemData 字段顺序是否仍匹配均未验证（需 JADX 读反序列化构造器参数）。
[12] search 两条路径各少的 1 条外部调用边未定位到具体类与方法，无法判断是否落在推荐投递、默认词或净化目标签名上。
- [13] search_compose 的 Compose 方法体未被抽样读取，SearchPurifyFeatureInstaller 目标签名与宿主 Compose 签名的匹配关系未知；搜索页在手机竖屏与宽屏/平板档下实际走原生还是 Compose 容器未读到运行条件。
[14] KotlinMossChannel / KotlinMossReplyBridge 未映射到任何登记路径，其对多份 SearchMoss / HomeMoss 的注册点、实际消费关系与兜底分支未读取，属未归类调用者，暂不能判为消费者或失效。
[15] search_java_moss / search_kotlin_moss 的 24/23 与 52/18 计数口径不同，无调用边消费者的定义是否由反射或接口分发触发未核实，协议侧运行时启用一律 unknown。
- [16] 服务端 A/B 视觉变体（无结构变化的样式开关）在 home/search 上静态不可见，需真机多账号对比，本轮列为已知盲区。
[17] 源码快照为 published_unverified_worktree（repository_head 5422fad1…，working_tree_dirty=true），本轮引用的 HomeFrameListHook / HomeFrameTabLocator / SearchHomeRecommendLocator 结论按文件 sha256 追溯，后续复核须以实际哈希重新定位。
[18] detail_legacy 的 absent 仅来自 E005 摘要（classes=0），尚未用 family_evidence 对 target 独立重读确认非摘要截断；确认前不得视作家族消失。
- [19] detail_theseus_ugc 22 个 / united 61 个 / pgc_theseus 70 个 Compose 方法均只见过 2 个类样本，未列全签名与模块 Hook 目标比对，评论区 Compose 覆盖仍未知。
[20] DetailViewPurifyPolicy、DetailModulePurifyPolicy、DetailUnitedModulePurifyPolicy、DetailUnitedPresentationPurifyPolicy 的类名/方法名/序列化名锚点未读取，无法判断哪些锚点在本版改名失配。
[21] PgcAutoActivityPopupLocator / PgcAutoActivityPopupPolicy / PgcAutoActivityPopupFeatureInstaller 未读取，是否区分 pgc_legacy 与 pgc_theseus、是否有定位失败兜底、是否依赖 fingerprint 均未知。
- [22] KotlinMossChannel、KotlinMossReplyBridge、ReplyTopologyComposeMenu、ReplyTopologyGraphBuilder、NativeFeedbackPanel 的匹配条件与版本门控未读取，无法判断评论区 Java/Kotlin MOSS 与 Compose 拓扑的实际 Hook 覆盖。
[23] 评论区/动态页及其他页面对 DynamicMoss、KOpusMoss、OpusMoss、ReplyMoss、KReplyMoss 等未登记协议的跨家族消费者未核查，仅证明静态定义存在，不证明被 detail 路径消费。
[24] pgc_player_moss（12 定义/3 边）与 pgc_view_moss（14 定义/7 边）的低边数成因未知，可能是接口派发不可解析或运行条件未到，不能据此判断协议失效或已覆盖。
- [25] detail 与 pgc 家族的 fingerprint 变化来源未逐类定位，未区分 R8 改名、DEX 重排、编译器变化与真实调用目标改变。
[26] legacy/theseus 双栈切换条件（屏幕档位 large/medium、dd.use_new_home_frame、sp_key_new_home_frame_test、服务端 A/B）在本版具体取值为未知，静态不可见。
[27] 未做真机安装与日志采集：detail/pgc 各路径的安装器 locate/apply 命中情况、Hook 是否生效均未验证。
- [28] 源码快照为 dirty worktree（repository_head 5422fad1…，working_tree_dirty=true），本轮结论均基于候选索引清单，未按文件哈希逐一读取内容，后续需以实际文件 sha256 追溯。
[29] F009 的归属页为 player，但原始标题/分析混入了 danmaku 数据；本轮按分配未变更 page，已将 danmaku 侧结论移入 F010 与 danmaku 页评估，后续合并时应核对归属。
[30] 未读取 PlayerBufferLocator、PlayerSpeedLocator/PlayerSpeedSessionLocator、SponsorPlayerLocator、PlayerCapability/Quality/CodecForce 等定位器源码，无法判断 fingerprint 漂移是否导致具体反射点失配；需按文件哈希追溯 dirty 工作树版本。
- [31] 未对 player_java / player_kotlin 代表类做目标与基线方法表差异对比，无法区分 R8 改名、DEX 重排与真实方法增删。
[32] player_java_moss（18 定义/2 边）与 player_kotlin_moss（34 定义/3 边）中无静态消费者的定义是否有反射或接口派发调用者未知，需运行时或更深静态解析。
[33] 未读取 DanmakuPurifyFeatureInstaller.kt 与 DanmakuPurifyPolicy.kt，弹幕净化目标类/字段及其兜底分支未核实，模块对 danmaku_kotlin 2 个 Compose 入口的覆盖未知。
- [34] 未用 family_evidence 全量重读 danmaku_kotlin，2 个 Compose 方法与 110 条调用边的实际调用方未被逐条核对，前几个类样本不代表整套实现。
[35] danmaku_legacy absent 是否源于家族归类口径未知；未确认旧原生弹幕实现是否被归入未登记家族或未扫描 DEX。
[36] danmaku_kotlin_moss 46 定义中缺静态调用边的部分是否由服务端开关/AB 分支驱动，静态不可见，需真机多账号对比。
- [37] 所有路径 runtime_enabled 为 unknown、module_coverage 为 requires_installer_review，player 与 danmaku 的 Hook 实际生效情况全部待真机安装器日志确认。
[38] 本轮无需重新取证的 fresh_refresh 条目，comment/dynamic 侧证据（E011/E012 等）与 player/danmaku 无直接关系，未用于本轮结论。
[39] story_native 的 1 条新增外部调用边（2189→2190）尚未定位源与方法目标，差分未执行，无法判断是否落在模块挂载点
- [40] story 相关 Installer（StoryActionIconsFeatureInstaller、StoryPurifyFeatureInstaller、HomeVerticalDetailFeatureInstaller/Routing、PlayerStoryFreeDataPromotionAccess）源码本单元未读，定位条件与兜底分支未知，Hook 覆盖不得推断
[41] story_kotlin absent 的运行期含义未知：是否存在由未归类调用者或服务端开关承载的第二套 Story 样式，需真机渲染栈验证
[42] mine 两条路径（mine_native、mine_account_model）逐类方法体/字段描述符差分未执行，指纹变化原因（R8 改名 vs 调用目标改变）未区分
- [43] MineComponentFilterFeatureInstaller.kt、MineComponentSnapshot.kt、MineVipFeatureInstaller.kt、MineComponentSnapshotStore/QueryContract/QueryClient/HostBridge、HostMineReadingCard.kt 未读取，组件过滤/快照契约/VIP 读取与宿主模型映射关系未知
[44] “我的”页在 legacy/mineV2 与 Compose（mine_native 6 个 Compose 方法）之间的并存与切换条件未知；平板/宽屏档位与服务端开关对 mine 页的影响未验证
[45] story 与 mine 均未取得安装器 locate/apply 日志，runtime_enabled 全部 unknown，不得宣称适配通过
- [46] 本轮未登记 mine/story 相关 Moss 协议消费者，服务端 A/B 视觉变体若不带结构变化静态不可见，属已知盲区
[47] 源码快照为 dirty worktree（repository_head 5422fad1…），相关结论需按文件 sha256 追溯，本轮未对 mine/story 相关文件逐一登记哈希

## 下一步

- [1] 真机 9230300：开/关评论实验开关各抓取一次评论容器类清单，标注 legacy_v2/legacy/next/exp3/compose 实际加载情况
[2] 对 comment_compose 两侧做逐类 method_bodies_sha256 diff，重点覆盖 kntr/common/comment/card/action 与 route 包，判定新增外部调用边来源
[3] 比对新版 CommentNativeBindingCatalog/CommentNativeSupplementBridge 期望签名与 9230300 原生类实际方法表
[4] 平板/宽屏与手机两种布局下打开动态页，分别记录 dynamic_legacy/compose/opus 的渲染栈命中与切换条件
- [5] 补登记 DynamicMoss、KOpusMoss、OpusMoss、ReplyMoss、KReplyMoss 等与已登记家族的调用关系
[6] 抽取 comment_kotlin_moss 与 dynamic_kotlin_moss 中无静态消费者的定义，确认是否存在反射或接口分发调用者
[7] 核对 CommentComposePurifyBridge/CommentComposeCopyBridge/CommentReplyButtonCompose 的定位条件是否依赖结构哈希
[8] 安装器侧核对 VersionAdapter/VersionAdapterContract 对 9230300 的版本分支是否覆盖全部 8 条路径并提供兜底
- [9] 按文件哈希记录 source_dirty 工作树中与本次结论相关文件的快照，确保后续复核可追溯
[10] 服务端 A/B 视觉变体需真机多账号对比，静态证据无法覆盖，单独列为已知盲区
[11] 对 home_legacy 与 home_new_frame 的同名类做 9230200/9230300 method_bodies_sha256 差分，输出真正变化类清单并标注是否被模块安装器引用
[12] 真机分别以手机竖屏、large 屏、dd.use_new_home_frame=true 三种条件进入首页，记录 HomeFrameTabLocator 解析状态与失败 reason
- [13] JADX 读取 HomeTabData/HomeTabItemData 反序列化构造器参数与字段顺序，核对与 dex 排序重建结果一致
[14] 对搜索侧变化的那一条外部调用边定位所属类与方法，确认是否属于 discover 投递回调或 MOSS 通道
[15] 真机打开搜索页并触发页面跳转，记录 SearchHomeRecommendLocator 的 Found/Failed 与 deliveryCandidateCount
[16] 审计 KotlinMossChannel/KotlinMossReplyBridge 对多份 SearchMoss 的实际注册点与兜底路径，判断是否属于搜索页未归类消费者
- [17] 用宽屏/平板档复核搜索页是否切到 Compose 家族，并核对 SearchPurifyFeatureInstaller 目标签名是否仍匹配
[18] 补充 comment/动态、Opus、KOpusMoss 等登记家族在本版是否被首页或搜索复用，避免遗漏跨家族消费者
[19] 读取 DetailUnitedModulePurifyPolicy、DetailUnitedPresentationPurifyPolicy、DetailViewPurifyPolicy，提取全部类名/方法名/序列化名锚点，在 target 上逐条静态解析命中情况。
[20] 读取 PgcAutoActivityPopupLocator 与 PgcAutoActivityPopupPolicy，确认是否区分 pgc_legacy/pgc_theseus 以及是否存在定位失败兜底分支。
- [21] 用 family_evidence 对 detail_theseus_united 与 pgc_theseus 按名重读，列出全部 Compose 签名，与模块 Hook 目标签名比对，避免以两个样本类代表整套实现。
[22] 真机（9.23.0，arm64-v8a）安装模块并在详情页、PGC 页抓取安装器日志，记录每条路径的定位成功/失败与 Hook 生效情况。
[23] 核实评论区 Java/Kotlin MOSS 与 Compose 拓扑消费者在运行时的实际触发，区分样式候选与已确认样式；同时检查平板/宽屏与服务端开关是否引出未登记页面路径。
[24] 核查 KotlinMossChannel/ReplyTopologyComposeMenu 是否读取 fingerprint 或方法体哈希做版本门控，若是则需补充本版条目。
- [25] 对 detail_legacy 的 absent 状态做一次独立复核（按 target 侧重读家族证据），确认非摘要截断造成后再判定为静态未命中。
[26] 读取 PlayerBufferLocator.kt、PlayerSpeedLocator.kt、SponsorPlayerLocator.kt 的目标类/成员解析条件，列出对方法签名敏感的点
[27] 读取 DanmakuPurifyFeatureInstaller.kt 与 DanmakuPurifyPolicy.kt，确认目标弹幕类/字段及是否有 kotlin 家族兜底
[28] 用 decompile_class 对 player_java/player_kotlin 各取 2 个代表性类做目标与基线方法表对比，区分改名与真实增删方法
- [29] 用 family_evidence 全量重读 danmaku_kotlin，核对 2 个 Compose 方法与 110 条调用边的实际调用方
[30] 真机安装 9.23.0 + 冻结源码模块，采集各安装器 locate/apply 命中日志，标注未命中定位器
[31] 真机验证播放器缓冲、倍速、清晰度、编码强制、推广屏蔽各功能是否生效，并记录所走路径
[32] 真机验证弹幕净化在横屏/竖屏/宽屏及新旧渲染模式下是否生效
- [33] 核对 danmaku_java_moss/danmaku_kotlin_moss 中无实调用边的定义是否由服务端开关控制，标注静态不可见范围
[34] 确认 danmaku_legacy absent 是否源于家族归类口径，必要时登记未归类弹幕调用者
[35] 复核阶段核对每条路径 status 与静态矩阵 evidence 值严格一致，未读源码的 Hook 覆盖不做推断
[36] 用 family_evidence 分别对 story_native、mine_native、mine_account_model 的 target 与 baseline 抓取全部类样本，按类名+序列化名双口径做差集，定位指纹变化的真实来源（区分 R8 改名与调用目标改变）。
- [37] 在 story_native 差集上定位 2189→2190 那一条新增外部调用边，用 decompile_class 确认其源方法是否属于 story 相关 Installer 的挂载目标。
[38] 读取 StoryActionIconsFeatureInstaller.kt、StoryPurifyFeatureInstaller.kt、HomeVerticalDetailFeatureInstaller.kt/HomeVerticalDetailRouting.kt 的定位条件，确认是否存在混淆名依赖与未命中时的兜底分支。
[39] 读取 MineComponentFilterFeatureInstaller.kt、MineComponentSnapshot.kt、MineVipFeatureInstaller.kt 及 MineComponentSnapshotStore/QueryContract/QueryClient/HostBridge 的解析点，核对我的页组件快照契约与宿主模型字段的映射是否随 mine_account_model 变化。
[40] 核对 HostMineReadingCard.kt 与 mine 页在 legacy/mineV2 与 Compose 两种渲染下的并存条件，确认是否存在多路径未覆盖。
- [41] 真机验证（默认档位）：进出 story 入口与“我的”页，采集安装器安装结果、命中计数与是否存在未命中断言日志。
[42] 真机验证（平板/宽屏档位 large/medium）：按 frameSwitch、dd.use_new_home_frame、sp_key_new_home_frame_test 分别置位，比较“我的”页组件过滤与 story 行为差异。
[43] 对 story_kotlin 的 absent 结论，用 UI 侧行为验证是否存在静态不可见的第二种 story 样式，而非以静态缺失断言功能消失。
[44] 检查是否存在服务端 A/B（无结构变化的样式开关）导致视觉差异，记录为静态不可见项并标注运行条件未知。
- [45] 本轮源码快照为 dirty worktree（repository_head 5422fad1…，working_tree_dirty=true），所有源码结论按文件 sha256 追溯，不清理工作树，复核时以其实际哈希重新定位。