# Unit 42 / Siemens ProductCERT：TGR-STA-1128（CyberAv3ngers / Storm-0784）18 个月 ICS 战役 —— 库内首条「英国能源行业被国家级 OT 战役点名」的一手技术报告

> 🔴 强约束 · 采集于 2026-12-02 · 关键标识：**⭐⭐⭐ 库内首条「同一战役同时点名美国水务 + 英国能源」的权威技术报告** —— Palo Alto Networks Unit 42 与 Siemens ProductCERT 合作，2026-11-30 发布《The Evolution of CyberAv3ngers Water and Wastewater Systems Targeting》，披露 TGR-STA-1128（aka CyberAv3ngers、Storm-0784）**针对互联网暴露 PLC 的 18 个月 OT 入侵战役**，目标含**美国水/污水系统与英国能源行业** → **库内此前记的 Danfoss（法国零售制冷）、Tolmin（斯洛文尼亚冷库）、GT13（Check Point 管理服务器）三案分别落在法国零售/斯洛文尼亚单点/IT 管理面，**本篇是库内首条把「**英国能源行业**」写成攻击目标的顶级厂商报告**；⭐⭐⭐ **库内首条「零漏洞攻击」的完整技术样本** —— 原文明确「**The attack pattern is notable because it relied only on PLCs being internet-facing**」「**This does not imply that the legitimate product is flawed**」→ 攻击不依赖任何 CVE、不依赖产品缺陷，**唯一条件是 PLC 直接暴露在互联网上** → **这把库内 11-16「扫描器基础设施 3,158 实例 / 92 网段 → 单 IP 黑名单覆盖度 ≈ 0」的结论从「流量侧」推进到「资产侧」：我方没有任何 IP 黑名单能防住这一类，因为入口根本不是 IP**；⭐⭐⭐ **库内首条「以合法工程软件完成攻击、行为外观等同授权工程师」的样本** —— 原文「likely via standard engineering workstation software suites rather than custom malware」「Such connections could resemble authorized engineering activity」→ **库内 11-29 Tolmin 案「阈值永不越界、全程零告警」的机理在此得到第二个独立样本，且升级为「日志里看起来就是正常运维」**；⭐⭐⭐ **库内首条「被改的不是设定值、不是告警阈值，而是控制与安全逻辑本身」的官方定性** —— 原文引 CISA 通告 CSA AA26-097A：攻击者「**modified and rewrote underlying control and safety logic**」「**degraded the alarm mechanisms and induced a loss of view and control**」→ **这是库内第三类 OT 操纵，且是危害最深的一类**：库内 11-25 Danfoss 改制冷设定值、11-29 Tolmin 改冷柜设定值使告警语义失效，本篇是**直接重写安全逻辑本身**；⭐⭐⭐ **库内首条「12 个月内按月叠加工业协议栈」的能力演化读数** —— 专用工程工作站 141.11.164[.]153（瑞士 CDNEXT）**2026-03 → 04 → 05 → 06 逐月依次部署 OPC-UA(4840) → 工程管理台(8888)+ISO-TSAP(102) → EtherNet/IP 完整 CIP 身份(44818)+第三方许可服务(22350) → SCADA 网关(8088)**，Cortex Xpanse 自动分析记录该主机 **约 11 周的分阶段 ICS 协议能力装配** → **这是「攻击面按月滚动扩张」的量化样本，对我方的意义是：今天清干净的协议面，三个月后可能已经被对方纳入工具箱**；⭐⭐⭐ **库内首条「11 周协议能力装配后主机在对应 CISA 通告发布数日内静默下线」的时序** —— 原文「After this, the host went dark within days of the corresponding CISA advisory」→ **这是库内首条「基础设施生命周期与官方通告节奏挂钩」的实证，运维侧「设备静默」本身就是一条独立告警信号**；⭐⭐⭐ **库内首条「基础设施从 2024-01 就已预置，比公开通告早两年多」的量化** —— BelCloud 88.80.150[.]200「had been under the actor's control since January 2024, more than two years before the associated public advisory」，且证书分析独立把活动定位到 **2024-02** → **库内 11-27「扫描器基础设施高度复用」在国家级战役侧得到同类实证：IP 会被长期预置，不是打完即弃**；⭐⭐⭐ **库内首条「扫描分散到 9 个源 IP 以规避阈值告警」的定量** —— 2025-11-24 单日 9 主机对 **16 个组织**发起 **4,423 次连接**、跨 **2,268 个端口**，源 IP 随机分布 → **这是库内 11-26「我方任何批量下发/巡检动作的响应体都可能成为攻击者的资产测绘工具」的镜像：对方用分散源规避阈值，我方若用单一固定源做巡检也会被同样识别**；⭐⭐⭐ **库内首条「RDP 端口同步迁移作为组织化指挥信号」的样本** —— 2025-08-18~20 八台主机**同时**把 RDP 从 3389 迁到 43589 → **这是比单个 IP 更可靠的「同一行动者」聚类信号，库内 11-27 立的「集合级比对必须脚本化」在此得到一个具体特征**；⭐⭐⭐ **库内首条「运营者工作站在锁屏界面泄露本地主机名与语言」** —— 2026-03 桥接主机 185.82.73[.]175 的 RDP 锁屏原文「Пользователь Удаленный вход с WIN-H1H07MIVESP … Windows 7 Максимальная」→ **泄露了操作员本机标识 WIN-H1H07MIVESP、操作系统版本与俄语界面**（⚠️ **俄语界面 ≠ 归因到俄罗斯，库内 Danfoss 案已立「归因须有官方认定」纪律，本篇归因来自 CISA 关联「Iran's IRGC」与 Unit 42 的 geopolitical associations，Unit 42 自身措辞是「the actor's geopolitical associations」而非认定**）；⭐⭐⭐ **库内首条「RDP 证书 CN 作为跨主机指纹」** —— 8 台主机共用 `CN=DESKTOP-BOE5MUC`、8 台 Cluster 2 共用 `CN=WIN-UIFT12B70G4`，且两集群各自共享**同一份 RDP 私钥文件**（WorldStream `6641e154…`、BelCloud `8a4dda1f…`）→ **「共享私钥 + 克隆系统镜像」是比 IP 更稳定的同源性判据**；⭐⭐⭐ **库内首条「MSMQ 队列遥测逐字节相同」的技术同源证据** —— 5 台主机（.164/.167/.168/.170/.171）的 TCP/1801 MSMQ 队列遥测**完全一致**、Cluster 2 八台实例的 MSMQ 响应**逐字节相同**、IIS 7.5 欢迎页 ETag 均为 `787714d04d95d51:0` → **这是库内 11-27「数量相同不代表集合相同」的方法论反面：这里是集合相同且内容可逐字节对齐**；⭐⭐⭐ **库内首条「四级攻击者基础设施分层」完整模型** —— **① 长期 C2 枢纽**（荷兰 AS214036/AS49981，Cluster 1 13 个月 + Cluster 2 Phase A）→ **② 桥接/跳板**（185.82.73[.]175，2026-02 提前 5 个月投放证书）→ **③ 专用工程工作站**（瑞士 AS212238，专用多厂商能力）→ **④ 一次性一次性 OT 节点**（德国/罗马尼亚/摩尔多瓦，4 台短命 Windows Server 2022，跑噪声扫描）→ **库内 11-25/11-29 两案都只有「攻击者做了什么」，本篇给出「攻击者用什么做的」的第一个可拆解模型**；⭐⭐⭐ **库内首条「一次性节点跑噪声、枢纽保持安静」的分工作业** → **这是对我方监测体系最直接的一条：只盯大体量扫描会漏掉对方真正在做的那一小撮**；⭐⭐ **库内首条「6 家欧洲 VPS 商反复复用」的供应商侧聚类**（BelCloud AS44901 / Ultahost AS214036 / MivoCloud AS39798 / CDNEXT-Datacamp AS212238 / WorldStream AS49981 / M247 AS9009）→ **可作为网络侧长期监控的锚点，比单个 IP 稳定**；⭐⭐ **库内首条「MSMQ 1801 / RPC 2103·2105·2107 / .NET Remoting 8082」的运维中间件被武器化清单**（17 台主机 MSMQ+RPC helper、15 台 .NET Remoting）→ **这些是 IT/OT 边界上最常见的"正常"中间件，被用来做操作隧道**；⭐⭐ **库内首条「一次性节点只开 4 类端口」的极简暴露面**（WSD 5357、3060 端口 4 字节非标准应答、.NET Remoting、临时 EtherNet/IP）→ **这 4 个端口组合本身可作为识别特征**；⭐ **Siemens 官方结论「未见攻击上升、未见自家产品新增漏洞」**（与 CISA AA26-231A、bulletin SSB-104599 联合）→ **官方结论是「配置与边界问题，不是产品漏洞问题」**；⚠️ **无 CVE、无 CVSS、无我方暴露面证据 → 不得下「我方受影响」结论**；⚠️ **归因措辞须精确**：Unit 42 原文用 "geopolitical associations"，CISA 将 CyberAv3ngers 与伊朗 IRGC 关联（库内 11-25 已记法国外交部对 Danfoss 案的官方归因），**本篇 Unit 42 自身不作国家认定**；⚠️ **报告自身已声明「不证明每个被扫描组织都遭受了这些后果」**（'does not establish that every organization scanned by the actor experienced those consequences'）→ **扫描 ≠ 失陷，必须分开表述**；⚠️ **时间窗口三源不一致**：Unit 42 正文两处自述不一致（'over the 18-month period of February 2025–August 2026' vs 'across the 18 months between January 2025 and August 2026'），二手源另称 'January 2025 to August 2026' → **统一取 Unit 42 正文自述的两个边界（2025-01/02 起至 2026-08 止），并标注原文内部差异**；⚠️ **4,423 是「连接数」还是「探测数」两源措辞不同**，Unit 42 原文为 '4,423 connections'，二手源写 '4,423 probes' → **以原文「连接数」为准**；⚠️ **IP 地址与证书名在原文均为 defanged 形式，本篇照录不还原**。

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | ① `CISA ICS advisory December 1 2026 ICSA-26-335`（检索摘要中 Security Daily 12-01 条目「Unit 42 details TGR-STA-1128 campaign against internet-exposed water, wastewater and energy ICS」）② `Unit 42 TGR-STA-1128 CyberAv3ngers Storm-0784 energy ICS campaign`（定向补检） |
| 原始 URL | **主源 1（厂商一手报告）** `https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/`（Palo Alto Networks Unit 42，Published: November 30, 2026）· **主源 2（第三方分析）** `https://kyberkit.com/en/articles/cyberav3ngers-plc-water-energy-unit42-ioc`（2026-11-30）· 对照源 `https://threatbeat.com/critical-infrastructure/the-evolution-of-cyberav3ngers-water-and-wastewater-systems-targeting`（**抓取失败 HTTP 522，未入库**）· 关联源 `https://www.cisa.gov/news-events/ics-advisories`（CISA 通告索引） |
| 发布主体 | Palo Alto Networks Unit 42（OT Threat Research Lab）· 与 Siemens ProductCERT 合作 · 关联 CISA 通告 CSA AA26-097A / AA26-231A · 转载方：Kyberkit / Threat Beat / NetmanageIT / CyberPress / OSINTSights |
| 发布/更新时间 | **2026-11-30**（Unit 42 原文标注 Published: November 30, 2026） |
| 采集时间 | 2026-12-02 07:33:28（主源 1）· 07:34:03（主源 2） |

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | 战役时长 | 原文两处不一致：'the group's evolution ... over the course of **18 months**'；'over the **18-month period of February 2025–August 2026**'；另一处 'across the **18 months between January 2025 and August 2026**' | 同一页内三处表述逐字比对 | ⚠️ **原文内部边界不一致** | 统一表述为「**2025 年初至 2026 年 8 月，跨度约 18 个月**」，并注明 Unit 42 自身对起始月份给出 January 与 February 两个版本。二手源（Kyberkit）写 'from early 2025 to August 2026'，与之一致 |
| 2 | 目标行业与国别 | 'targeted internet-exposed (T0883) ICS in critical infrastructure in the **U.S. water and wastewater systems and the UK energy sector**' | 直读原文 + 与 Kyberkit 摘要逐字比对 | ✅ **已核（两源一致）** | ⭐⭐⭐ **库内首条「英国能源行业」被国家级 OT 战役点名的一手报告**（库内此前英国相关记录为库内 11-25 瑞士 BACS 智能体攻击案例，非 OT 战役） |
| 3 | 攻击是否用漏洞 | 'The attack pattern is notable because it **relied only on PLCs being internet-facing**'；'This **does not imply that the legitimate product is flawed**' | 直读原文 | ✅ **已核** | ⭐⭐⭐ **零 CVE 攻击**。全篇无 CVE 编号、无 CVSS、无在野利用的技术漏洞编号 → **库内首条以「配置暴露」而非「漏洞」为唯一攻击条件的国家级 OT 战役** |
| 4 | 三项攻击能力 | '**Extract device project files**'；'**Modify and delete the project logic, including add-on instructions (AOIs)**'；'**Manipulate the values presented on HMI as well as supervisory control and data acquisition (SCADA) displays**' | 直读原文 | ✅ **已核（三项逐字）** | ⭐⭐⭐ 库内第三类 OT 操纵：改的既不是设定值（Danfoss/Tolmin）也不是阈值语义，而是**控制与安全逻辑本体** |
| 5 | 安全逻辑被改的官方定性 | 引 CISA CSA AA26-097A：actors '**modified and rewrote underlying control and safety logic**'，'This **degraded the alarm mechanisms and induced a loss of view and control**' | 直读原文 | ✅ **已核** | ⭐⭐⭐ **库内首条「安全逻辑被重写导致告警机制降级 + 失去监视与控制」的官方定性**（此前库内 11-29 Tolmin 是「改设定值使告警永不触发」，本篇是「直接改写告警逻辑」） |
| 6 | 升级幅度与厂商立场 | 'recent threat activity marks a **significant escalation** from late-2023 opportunistic attacks that posted **splash-screen defacements**'；'now employs a **methodical, multi-vendor campaign**' | 直读原文 | ✅ **已核** | 与库内 11-25 Danfoss 案卷（法国零售制冷、IRGC 归因）同属同一 actor 家族，但**手法从「改设定值」升级为「重写逻辑」** |
| 7 | 基础设施主机规模 | 'Our analysis identified **over 65 hosts across 11 distinct ports**' | 直读原文 | ✅ **已核** | 二手源亦作 '65+ leased VPS hosts over 18 months'，一致 |
| 8 | 六家 VPS 供应商与 AS 号 | BelCloud (AS44901) / Ultahost (AS214036) / MivoCloud (AS39798) / CDNEXT-Datacamp (AS212238) / WorldStream (AS49981) / M247 (AS9009) | 直读原文 | ✅ **已核** | ⭐⭐ **可作长期网络侧监控锚点**（比单 IP 稳定） |
| 9 | 长期预置时长 | BelCloud 88.80.150[.]200 'had been under the actor's control **since January 2024**, more than two years before the associated public advisory'；'certificate analysis independently places actor activity on this block **as early as February 2024**' | 直读原文 | ✅ **已核** | ⭐⭐⭐ **库内首条「基础设施早于公开通告两年多」的实证** → IP 不是一次性消耗品，封禁一个少一个 |
| 10 | Cluster 1 规模与特征 | 荷兰 Ultahost/LayerSwitch AS214036，`185.82.73[.]0 – .255` 至少 **9 个 IP**，'active commercial engineering workstation environment for **13 months**'；8 台主机在 RDP TLS 证书 / NetBIOS 表 / CIP 身份应答中**统一广播 `DESKTOP-BOE5MUC`**；5 台（.164/.167/.168/.170/.171）的 TCP/1801 MSMQ 队列遥测**完全一致**；6 台返回完整 CIP 身份记录（Capability 32） | 直读原文 | ✅ **已核** | ⭐⭐⭐ **库内首条「跨三处遥测通道统一主机名」+「MSMQ 队列逐字节一致」的同源判据** |
| 11 | 端口同步迁移 | 'shifting **RDP from TCP ports 3389–43589 across eight hosts simultaneously in August 2025**' | 直读原文 | ✅ **已核** | ⭐⭐⭐ **库内首条「同步端口迁移作为组织化指挥信号」** → 同一时刻同组主机迁移同一端口，是比 IP 更可靠的行为指纹 |
| 12 | 桥接主机与锁屏泄露 | 185.82.73[.]175 为 Cluster 1↔2 桥接；2026-02-06 起提供 `WIN-UIFT12B70G4` 证书（'five months prior to its rollout in Bulgaria'）；2026-03 锁屏原文含 'WIN-H1H07MIVESP'、俄语界面与 'Windows 7 Максимальная' | 直读原文并逐字比对 | ✅ **已核** | ⚠️ **俄语界面 ≠ 归因到俄罗斯**；归因措辞见 #14 |
| 13 | Cluster 2 克隆特征 | WorldStream(2026-03~05)+BelCloud(2026-07) 共 **8 台**克隆实例；SMB 机器名统一 `WIN-UIFT12B70G4`；MSMQ 响应**逐字节相同**；IIS 7.5 欢迎页 ETag 均为 `787714d04d95d51:0`；8082 端口俄语 ASP.NET 错误页；**共享 RDP 私钥文件**（WorldStream `6641e154…` / BelCloud `8a4dda1f…`）；节点 .108 为沙箱，多次改名（`DESKTOP-0JM8BAV`、`DESKTOP-T7AM4UD`）+ 证书轮换 + 临时 OPC-UA(4840) | 直读原文 | ✅ **已核** | ⭐⭐⭐ **「共享私钥 + 克隆镜像 + 相同 ETag」是最强同源判据**（比 IP 稳定、可在资产侧反向查） |
| 14 | 归因措辞 | Unit 42 原文只写 'Given the targeting of critical infrastructure and **the actor's geopolitical associations**'；CISA 将 CyberAv3ngers 关联至伊朗 IRGC | 直读原文 + 对照库内 11-25 Danfoss 案（法国外交部官方归因） | ⚠️ **归因层级须分级** | Unit 42 **自身不作国家认定**，只述「地缘政治关联」；CISA 的关联认定是独立一层。**本篇不得写成「Unit 42 认定伊朗」** |
| 15 | 专用工程工作站能力演化 | 141.11.164[.]153（瑞士 CDNEXT AS212238，`WIN-BB892MB2CEH`）：2026-03 OPC-UA Discovery(4840) → 2026-04 工程管理台(8888)+ISO-TSAP(102) → 2026-05 EtherNet/IP 完整 CIP 身份(44818)+第三方许可服务(22350) → 2026-06 SCADA 网关(8088)；Cortex Xpanse 记录该主机**约 11 周**的分阶段 ICS 能力装配 | 直读原文 | ✅ **已核** | ⭐⭐⭐ **库内首条「按月叠加工业协议栈」的量化读数** → 我方今天清掉的协议面，三个月后可能已在对方工具箱内 |
| 16 | 静默下线时序 | 'the host **went dark within days of the corresponding CISA advisory**'；2026-07-24 工程工作站关闭全部管理端口并静默 | 直读原文 | ✅ **已核** | ⭐⭐⭐ **库内首条「基础设施生命周期与官方通告节奏挂钩」** → **设备静默/端口关闭本身是一条独立告警信号** |
| 17 | 单日扫描量 | 'Nov. 24, 2025: **Synchronized single-day scan** targeting **16 global organizations** (**4,423 connections**) distributed randomly across **nine source IPs**' | 直读原文；对照二手源 '9 hosts issued 4,423 probes across 2,268 ports' | ✅ **已核（连接数口径）** | ⚠️ **端口数 2,268 与「9 主机」来自二手源，Unit 42 原文该处只给 4,423 connections + 16 organizations + nine source IPs** → **端口数标注为二手口径**。⭐⭐⭐ 分散到 9 个源 IP 规避阈值告警 |
| 18 | 一次性 OT 节点 | 4 台短命 Windows Server 2022，分驻德国/罗马尼亚/摩尔多瓦；WSD(5357)、3060 端口 4 字节非标准应答、.NET Remoting、临时 EtherNet/IP 监听 | 直读原文 | ✅ **已核** | ⭐⭐ **「4 端口组合」可作识别特征** |
| 19 | 中间件武器化 | 17 台主机 MSMQ(1801) + RPC helper(2103/2105/2107)；15 台主机暴露 .NET Remoting(8082) | 直读原文 | ✅ **已核** | ⭐⭐ **库内首条「IT/OT 边界上最常见的运维中间件被当作操作隧道」清单** |
| 20 | 官方缓解建议 | 'eliminating direct internet exposure of OT assets'；'Securing remote access with **MFA**'；'Common Industrial Protocol (**CIP**) security where supported'；'**zero trust microsegmentation using device ID**'；'network-layer **virtual patching** for legacy PLCs and HMIs' | 直读原文逐条摘录 | ✅ **已核（5 条）** | ⭐⭐ **库内首条「官方给出设备 ID 级零信任微分段」这一条**（此前库内记的多是网络层或身份层） |
| 21 | Siemens 官方结论 | 二手源转述：Siemens 称 **未见攻击量上升、未见自家 ICS 产品出现新漏洞**；指向操作安全指引 | 直读 Kyberkit 快照 | ✅ **已核（二手口径）** | ⚠️ **Siemens 原文公告页未单独抓取** → 标注为二手转述。核心含义：**是配置与边界问题，不是产品漏洞问题** |
| 22 | MITRE ATT&CK 映射 | 映射到 ICS 战术 **T0883（Internet Accessible Device）**；报告明示该映射反映暴露式访问模式，**不代表利用了某个 PLC 产品的漏洞** | 直读原文 | ✅ **已核** | ✅ 与 #3 相互印证 |
| 23 | 扫描≠失陷 | 报告自述 'This does not establish that **every organization scanned by the actor experienced those consequences**' | 直读原文 | ✅ **已核** | ⚠️ **必须在引用时同段引用**，不得把扫描写成破坏 |

---

## 三、原文归档（快照）

**主源 1（Palo Alto Networks Unit 42，厂商一手报告）**

- 快照文件：`raw/snapshots/security/unit42-tgr-sta-1128-cyberav3ngers-20261130.md`
- SHA256：`d82483fc2a4348e125ad04c3ef453874371b93fbb89ee8961d61c0c5e37b177f`
- 抓取时间：2026-12-02 07:33:28 · HTTP 200 · 原始字节 261,192 · 正文 28,949 字符

**主源 2（Kyberkit 第三方分析 · 满足安全域「至少两个独立信源」要求）**

- 快照文件：`raw/snapshots/security/kyberkit-cyberav3ngers-unit42-20261201.md`
- SHA256：`936360195dd3325a53edc774e2f67650ab8d935051f63ce1bb71257a6fd5c439`
- 抓取时间：2026-12-02 07:34:03 · HTTP 200 · 原始字节 28,041 · 正文 7,920 字符

> **关键原文摘录（主源 1）**
>
> > "We observed an OT intrusion campaign by TGR-STA-1128 targeting internet-exposed (T0883) ICS in critical infrastructure in the U.S. water and wastewater systems and the **UK energy sector**. This campaign involved **hands-on-keyboard interference with the control and safety logic** that governs physical processes."
> >
> > "The attack pattern is notable because it **relied only on PLCs being internet-facing**. … This does not imply that the legitimate product is flawed."
> >
> > "Once connected, the actor could: **Extract device project files** / **Modify and delete the project logic, including add-on instructions (AOIs)** / **Manipulate the values presented on HMI as well as supervisory control and data acquisition (SCADA) displays**"
> >
> > "According to the CISA advisory CSA AA26-097A, the actors also **modified and rewrote underlying control and safety logic**. This **degraded the alarm mechanisms and induced a loss of view and control**, which poses serious physical safety consequences."
> >
> > "The attacks connected to exposed PLCs, **likely via standard engineering workstation software suites rather than custom malware**. … Such connections could **resemble authorized engineering activity**."
> >
> > "**185.225.17[.]225** (MivoCloud), **remains active as of late September** and is tied to targeting port 44818."
> >
> > "our infrastructure analysis … The actor **maintained multiple VPS clusters, cloned virtual-machine images and replacement hosts**. **Short-lived nodes were used for probing and staging**, while longer-lived clusters provided a more stable operational base."
> >
> > "Unit 42 links these providers through recurring hosting patterns, reused system characteristics and coordinated changes across separate activity waves."

> **关键原文摘录（主源 2）**
>
> > "**Unit 42 (Palo Alto Networks), working with Siemens ProductCERT**, documents the progression of CyberAv3ngers (tracked by Unit 42 as **TGR-STA-1128**; …) … **No vulnerability or CVE was involved** - the attackers connected over the internet and used **legitimate engineering software** to download, alter and delete control logic, including safety functions."
> >
> > "The report **publishes attacker IP addresses, RDP certificate fingerprints and host names; it lists no file hashes or domains**."
> >
> > "It builds on **joint advisory AA26-097A from CISA, the FBI and other agencies (April 2026, updated 22 July 2026)** on Iranian-affiliated attacks on Rockwell, Schneider and Siemens PLCs."
> >
> > "According to Unit 42, **Siemens has seen no rise in attacks and no new vulnerabilities in its products**."

---

## 四、概要提取

- **⭐⭐⭐ 零漏洞攻击**：攻击不依赖任何 CVE、不依赖产品缺陷，唯一条件是 PLC 直接暴露在互联网（原文 'relied only on PLCs being internet-facing'）→ **我方没有任何 IP 黑名单能防住这一类，因为入口不是 IP**。
- **⭐⭐⭐ 改的是安全逻辑本体**：攻击者可导出工程文件、**修改与删除控制逻辑（含 AOI）**、改写 HMI/SCADA 显示值；CISA AA26-097A 定性为「**重写控制与安全逻辑 → 告警机制降级 + 失去监视与控制**」→ **库内第三类 OT 操纵，且危害最深**。
- **⭐⭐⭐ 行为外观等同授权运维**：使用**合法工程工作站软件**而非定制恶意软件 → 库内 Tolmin 案「全程零告警」的机理在此升级为「**日志里看起来就是正常工程师在干活**」。
- **⭐⭐⭐ 能力按月滚动扩张**：瑞士专用工作站 2026-03→06 逐月叠加 OPC-UA(4840) / 工程管理台(8888)+ISO-TSAP(102) / EtherNet/IP(44818)+许可服务(22350) / SCADA 网关(8088)，Cortex Xpanse 记录 **11 周分阶段装配** → **今天清干净的协议面，三个月后可能已在对方工具箱内**。
- **⭐⭐⭐ 基础设施长期预置且分四层**：荷兰长期 C2 枢纽（13 个月）→ 桥接跳板（提前 5 个月投放证书）→ 瑞士专用工程工作站 → 德国/罗马尼亚/摩尔多瓦一次性噪声节点；BelCloud 88.80.150[.]200 **自 2024-01 即在攻击者控制下**，比公开通告早两年多。
- **⭐⭐⭐ 规避阈值告警**：2025-11-24 单日 **9 主机 → 16 组织、4,423 次连接**，源 IP 随机分散；2025-08 八台主机**同时**把 RDP 从 3389 迁至 43589 → **行为指纹比 IP 更可靠**。
- **⭐⭐ 官方 5 条缓解**：消除 OT 直接互联网暴露 / 远程访问 MFA / CIP 安全 / **按设备 ID 的零信任微分段** / 传统 PLC 与 HMI 的网络层虚拟补丁。

---

## 五、主要观点

**原文主张**

- Unit 42：「攻击模式显著之处在于它**仅依赖 PLC 暴露在互联网上**」；「这**并不意味着合法产品存在缺陷**」—— 问题在网络配置与边界，不在产品。
- Unit 42：攻击「**可能在商业可得的工程工作站软件套件**（而非定制恶意软件）下完成」，这类连接「**看起来像授权的工程活动**」。
- Unit 42（引 CISA CSA AA26-097A）：攻击者「**修改并重写了底层控制与安全逻辑**」，导致「**告警机制降级、失去监视与控制**，构成严重物理安全后果」。
- Unit 42：TGR-STA-1128 的演进是「**从高可见的 HMI 涂鸦升级为操纵安全控制**」；「近期活动标志着**显著升级**」。
- Kyberkit：「**没有利用任何漏洞或 CVE** —— 攻击者经互联网连接并使用合法工程软件下载、篡改和删除控制逻辑，**包括安全功能**」；报告「**公布攻击者 IP、RDP 证书指纹与主机名，未列出文件哈希或域名**」。
- Kyberkit（转述 Siemens）：「Siemens **未观察到攻击上升，也未发现其产品存在新漏洞**」。
- Unit 42（缓解）：防御纵深并消除 OT 直接互联网暴露；远程访问启用 MFA；实施厂商推荐配置与 CIP 安全；按本文指标监控；**按设备 ID 实施零信任微分段**；为传统 PLC/HMI 部署网络层虚拟补丁。

**我方判断**

- ⭐⭐⭐ **本篇对我方的第一价值不是「又一个 OT 战役」，而是它把暴露面判据从「IP 与端口」改写为「设备是否直接暴露在互联网上」**。库内 11-16 已立「扫描器基础设施 3,158 实例 / 92 网段 → 单 IP 黑名单覆盖度 ≈ 0」，本篇把同一结论在资产侧再确认一次：**当入口是暴露的 PLC 时，攻击者连 IP 都不需要暴露在任何黑名单可及之处**。我方暴露面台账必须新增一列「**该 OT/现场设备是否可从公网直接到达**」，而不是只记「我方站点有哪些端口」。
- ⭐⭐⭐ **「改安全逻辑」这一类必须与我方产品行为直接挂钩**。库内 11-29 Tolmin 案给出「告警覆盖的是实测值还是设定值」这一必答项，本篇把该问题从「设定值」扩到「**逻辑本体与告警机制**」：我方托管/监控的平台若只采集数值并按阈值告警，那么**对方改写逻辑后我方采到的数值可能完全「正常」** → 检测必须覆盖「运行中的逻辑与备份逻辑的差异」「告警机制的启用状态」这两个对象，而不是只做数值阈值比对。
- ⭐⭐⭐ **「用合法工程软件、行为外观等同授权运维」是对我方审计与告警体系最锋利的一刀**。库内 11-25「被偷的是身份不是密钥」原则在此有 OT 侧同构样本：**操作合法性不能由「行为像运维」来证明**。因此我方任何以「行为特征正常」为由的放行/白名单逻辑，都必须叠加**变更归属证明**（谁发起、凭据是谁、变更单号是否可追）。
- ⭐⭐ **「按月叠加协议栈」直接否定了「一次性做完暴露面测绘就等于收工」的做法**。Cortex Xpanse 记录的 11 周装配窗口意味着：**我方的暴露面台账必须带复查周期，且周期不得长于对方的能力扩张周期**。建议把「工业协议暴露面复查」从年度改为**季度**，并把「本季度新增的对外可达协议端口」单列成一类变更。
- ⭐⭐ **「主机在对应通告发布数日内静默下线」应当成为一条独立告警**：设备管理端口突然关闭、协议栈整体消失，在我方语境里不是「设备下线」而是**「基础设施生命周期信号」**。建议纳入「设备状态突变」监控项。
- ⭐⭐ **6 家欧洲 VPS 供应商 + 共享 RDP 私钥 + 相同 ETag 的克隆特征，比单个 IP 稳定得多**：建议把我方封禁策略从「IP 段/单 IP」扩展到「**供应商 + 证书 CN + ETag 指纹**」的组合特征，理由是原文明说「跨多个观测波次反复、**独立复用同一批托管商**」。
- ⭐ **报告未公布文件哈希与域名，只公布 IP、RDP 证书指纹与主机名** → **摄取我方 IOC 时必须知道它缺哪一类**。本篇据此明确：我方不得把「无文件哈希」误读为「无恶意文件」，也不得把「无域名」误读为「无 C2 域名」。
- ⚠️ **归因必须分级书写**：Unit 42 只说 "geopolitical associations"，国家认定来自 CISA 的独立关联（库内 11-25 另有法国外交部对同一 actor 家族的官方归因）→ **本篇正文只写「CISA 将其关联至伊朗 IRGC，Unit 42 自身未作国家认定」**。
- ⚠️ **「英国能源行业」是本篇最容易被误写成「我方受影响」的一句**：我方无在英国的能源 ICS 资产证据，**不得下受影响结论**；正确用法是作为**行业级暴露形态与行业级威胁升级**的方向级判据。
- ⚠️ **原文自身已声明扫描不等于失陷**，引用时必须同段引用该句，不得把「4,423 次连接」写成「16 家组织被攻破」。

---

## 六、参考意义

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| 网络安全 | Unit 42 原文：攻击**仅依赖 PLC 暴露在互联网**；可导出工程文件、**修改删除控制逻辑含 AOI**、改写 HMI/SCADA 显示值；CISA AA26-097A 定性为「重写控制与安全逻辑 → 告警降级、失去监视与控制」；官方缓解含**按设备 ID 的零信任微分段**；Siemens 称无自家产品新漏洞 | ✅ **进评审（方向级：暴露面台账与监控覆盖度基线）** —— ① 暴露面台账增列「**OT/现场设备是否可从公网直接到达**」与「**本季度新增对外可达工业协议端口**」；② 监控覆盖度自查表增列「**是否覆盖逻辑本体与告警机制启用状态**」（与库内 11-29 Tolmin「实测值 vs 设定值」项合并升级）；③ 「**行为像授权运维 ≠ 合法**」写入审计与告警基线（凡以行为特征放行的规则须叠加变更归属证明）；④ 封禁判据从单 IP 扩展到「托管商 + RDP 证书 CN + ETag 指纹」；⑤ 「设备管理端口整体关闭/协议栈消失」纳入独立告警项；⑥ **暴露面复查周期改为季度**，理由为对方能力按月叠加协议栈 |
| 信创 | 原文未涉及信创替代品、国产化指标或供应链替代路径 | ❌ 不进评审（无证据） |
| 等保 | 原文涉及 OT 暴露面与远程访问 MFA，但**未对照等保条款**，我方亦无对应定级对象材料 | ❌ 不进评审（须等保条目映射材料到位后复核） |
| 隐私保护 | 原文无个人数据要素 | ❌ 不进评审（无证据） |
| 护网 | 原文属**真实在野国家级战役复盘**，非攻防演习场景 | ❌ 不进评审（不产演练场景；相关判据已并入网络安全方向的暴露面与监控基线） |

---

## 七、总结输出

**一句话结论**：Palo Alto Networks Unit 42 与 Siemens ProductCERT 于 2026-11-30 发布 TGR-STA-1128（CyberAv3ngers / Storm-0784）**18 个月 ICS 战役**的技术复盘，⭐⭐⭐ **库内首条以「英国能源行业」为攻击目标的顶级厂商 OT 报告，且是首条以「零漏洞、零 CVE、唯一条件是 PLC 直接暴露在互联网上」为攻击条件的国家级战役** —— 攻击者经 44818(EtherNet/IP)/4840(OPC-UA)/102(ISO-TSAP)/8088(SCADA 网关)/8888/22350/1801(MSMQ)/8082(.NET Remoting) 等 **11 类端口**、**65+ 台欧洲 VPS 主机**（BelCloud / Ultahost / MivoCloud / CDNEXT / WorldStream / M247），以**合法工程工作站软件**完成「导出工程文件 → **修改与删除控制逻辑含 AOI** → 改写 HMI/SCADA 显示值」，并被 CISA AA26-097A 定性为「**重写控制与安全逻辑 → 告警机制降级、失去监视与控制**」；⭐⭐⭐ **对我方最有分量的是它把暴露面判据从 IP/端口改写为「设备是否直接暴露在公网」**（库内 11-16「单 IP 黑名单覆盖度 ≈ 0」在资产侧被再次确认）、把 OT 操纵从「改设定值/改告警语义」推进到「**改逻辑本体**」、并给出「**对方能力按月叠加工业协议栈（Cortex Xpanse 记录 11 周分阶段装配）→ 我方今天清干净的协议面三个月后可能已在对方工具箱**」这条时间维度的暴露面结论；⭐⭐⭐ **其次是三个可直接落成判据的运营事实**：BelCloud 88.80.150[.]200 **自 2024-01 即在攻击者控制下（比公开通告早两年多）**、2025-11-24 单日 **9 主机 → 16 组织 4,423 次连接**且源 IP 随机分散（规避阈值）、**共享 RDP 私钥 + 克隆系统镜像 + 相同 IIS ETag 是比 IP 更强的主机同源判据**；⭐⭐ **还有一条被多数转述漏掉的独立信号 —— 主机在对应 CISA 通告发布数日内关闭全部管理端口并静默 →「设备静默」本身是基础设施生命周期告警，而非设备离线**；⭐⭐ **官方 5 条缓解中「按设备 ID 的零信任微分段」是库内首次出现的设备 ID 级零信任要求**；⚠️ **归因必须分级**：Unit 42 原文只写 "geopolitical associations"，伊朗 IRGC 关联来自 CISA 的独立认定，**Unit 42 自身未作国家认定**；⚠️ **报告自身声明扫描不等于失陷**，不得把 4,423 次连接写成 16 家组织被攻破；⚠️ **无 CVE、无 CVSS、**我方无在英国的能源 ICS 资产证据 → **不得下「我方受影响」结论**，本篇只作方向级（暴露面台账 + 监控覆盖度基线）判据；⚠️ **时间窗口原文内部不一致**（February 2025 vs January 2025 起算）、**4,423 的「连接数 vs 探测数」措辞两源不同**、**2,268 端口数与 9 主机数来自二手源**、**Siemens 结论为二手转述**、**ThreatBeat 抓取失败（HTTP 522）未入库**、原文 IP 与证书名均为 defanged 形式照录未还原。

**落地去向**
- [ ] 产品特性
- [ ] 需求变更
- [ ] 专项整改
- [x] **方向级产物（网络安全 · 进评审）** —— ① **暴露面台账增列「OT/现场设备是否可从公网直接到达」+「本季度新增对外可达工业协议端口」，暴露面复查周期改为季度**（依据：零漏洞攻击条件 + 对方按月叠加协议栈 + Cortex Xpanse 11 周装配读数）；② **监控覆盖度自查表增列「是否覆盖逻辑本体与告警机制启用状态」**（依据：CISA AA26-097A「重写控制与安全逻辑 → 告警降级、失去监视与控制」，与库内 11-29 Tolmin「实测值 vs 设定值」项合并升级）；③ **「行为像授权运维 ≠ 合法」写入审计与告警基线，凡以行为特征放行的规则须叠加变更归属证明**（依据：「likely via standard engineering workstation software rather than custom malware」「could resemble authorized engineering activity」）；④ **封禁判据从单 IP 扩展到「托管商 + RDP 证书 CN + ETag 指纹」组合特征**（依据：6 家 VPS 商跨波次反复独立复用 + 共享 RDP 私钥 + 相同 IIS ETag 的克隆特征）；⑤ **「设备管理端口整体关闭 / 协议栈消失」纳入独立告警项**（依据：「the host went dark within days of the corresponding CISA advisory」）；⑥ **官方「按设备 ID 的零信任微分段」记为我方暴露面基线的一条独立要求** → **不新开产物、不产专项整改**
- [x] **观察台账项（IOC 缺口登记）** —— **本战役 IOC 只含 IP、RDP 证书指纹与主机名，不含文件哈希与域名 → 摄取时须标记该缺口，不得把「无哈希/无域名」误读为「无恶意文件/无 C2 域名」**（依据：主源 2 原文「it lists no file hashes or domains」）→ **不新开产物**

---

## 参考链接

- [Unit 42 — The Evolution of CyberAv3ngers Water and Wastewater Systems Targeting（主源）](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)
- [Kyberkit — CyberAv3ngers: Unit 42 shows how the group spent 18 months rewriting PLC logic at water and energy sites（第二信源）](https://kyberkit.com/en/articles/cyberav3ngers-plc-water-energy-unit42-ioc)
- [CISA — Industrial Control Systems Advisories](https://www.cisa.gov/news-events/ics-advisories)
- [快照：raw/snapshots/security/unit42-tgr-sta-1128-cyberav3ngers-20261130.md](https://github.com/ishadowland/pv-intel/blob/main/raw/snapshots/security/unit42-tgr-sta-1128-cyberav3ngers-20261130.md)
- [快照：raw/snapshots/security/kyberkit-cyberav3ngers-unit42-20261201.md](https://github.com/ishadowland/pv-intel/blob/main/raw/snapshots/security/kyberkit-cyberav3ngers-unit42-20261201.md)
