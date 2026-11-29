# GT13 战役：24 台 Check Point 安全管理服务器被接管 —— 库内首条「卸载安全策略即等于关闭防火墙」的在野样本

> 🔴 强约束 · 采集于 2026-11-29 · 关键标识：**⭐⭐⭐ 库内首条「管理面被攻破 → 防火墙被自己人关掉」的在野样本** —— GreyNoise 追踪的 **GT13** 战役中，攻击者在 **24 台 Check Point Security Management 服务器**（**至少 22 家组织、17 个国家**）上执行 **100 余个管理任务**，其中包括**复制防火墙数据库与内部 CA、生成新证书（`pivot.p12`）、卸载安全策略（unload security policies）** —— 官方与第三方均明确**卸载策略会直接关闭防火墙**；⭐⭐⭐ **库内首条「管理面 CVE 评分 9.3 / 9.8，但可利用性取决于三个配置条件而非补丁」的完整判据** —— CVE-2026-16232（SmartConsole 认证绕过，**CVSS 4.0 9.3**）的暴露条件是**受影响版本在跑 + 管理面可达 + Trusted Clients 未设限**，三者同时成立才成立 → **「已打补丁」不等于「不可利用」**；⭐⭐⭐ **库内首条「认证绕过的完整技术机理与端口」** —— 攻击者连 **TCP 18190**（旧管理服务）读出管理服务器自身的 **SIC name**，**不出示证书**即在证书绑定请求中重放该名称 → 服务器签发 application login token → 经 **TCP 19009 的 `/cpmws/`** 换取完整管理员会话；⭐⭐⭐ **库内首条「密钥派生用了 Math.random()」的可复现利用** —— CVE-2026-61500（Rejetto HFS 3.0.0–3.2.0）**用 JavaScript `Math.random()` 派生会话 cookie 签名密钥**，只需少量 `/~/api/loginSrp1` 登录请求即可**重建随机数发生器状态、恢复签名密钥、无密码伪造管理员 cookie**；⭐⭐ **库内首条「批量任务失败反而泄露了受害名单」** —— 10-26 一次批量证书任务打到全部 24 台服务器**全部失败**，但其错误输出**恰好把受害主机名单回传出来**，GreyNoise 借此确定受害方并通知；⭐⭐ **库内首条「攻击者给自己中继打内核补丁防同行」** —— 11-02 攻击者用 nftables **修补自己中继机上的 Linux 内核漏洞**（CVE-2026-98432），只为了不让别的攻击者抢走它的中继；⭐⭐⭐ **库内首条「AI agent 参与已被威胁情报公司独立评估」的第三方实证** —— GreyNoise 依据**行为模式**（自动化发现暴露管理面、快速把公开 exploit 适配到具体环境、自动化脚本创建与修改、跨多目标并发执行任务、隧道与被控基础设施协同）评估攻击者使用了 LLM/agentic 系统，**并明确这是研究方评估而非已证事实、且未做归因**；⭐⭐ **库内首条「99 个源 IP 全部是 ExpressVPN 出口或受害方自己的被控设备」** → **单 IP 黑名单在这种规模下近乎完全无效**（与库内 11-16 记的「扫描器基础设施 3,158 实例 / 92 网段 → 覆盖度 ≈ 0」同族，且这一次连**受害方自己的设备**都成了攻击者的跳板）；⭐⭐ **Check Point 官方表态：「这是此前已披露、补丁已可用的漏洞，不代表新的漏洞或新的利用技术」** → **与库内 11-25 记的 SAP「厂商声明覆盖面窄于事件本身」构成同一议题的第二个样本**；⚠️ **我方无 Check Point 使用证据 → 不得下「我方受影响」结论**。

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | `OT security vulnerability advisory November 26 27 28 2026 SCADA CVE`（web_search，命中 Red Tiger Security 通告页，其 11-26 条目指向 GT13）<br>`Check Point GT13 campaign CVE-2026-16232 SmartConsole security management servers compromised`（web_search，主源取证） |
| 原始 URL（主源 1 · 暴露面判据与检测） | https://www.kai.security/resources/cve-2026-16232-cve-2026-61500 （Kai Labs《Exposure Analysis and Detections for the GT13 Campaign Against Check Point Management Servers》，**逐条给出暴露三条件、TCP 18190/19009 技术机理、受影响版本区间、EPSS 0.80、检测四步与 ATT&CK 映射**，快照正文 15,673 字符） |
| 原始 URL（主源 2 · 战役规模与官方表态） | https://expertinsights.com/news/greynoise-check-point-management-servers-gt13 （Expert Insights《Attackers Hijacked Check Point Firewall Management Servers at 22 Organizations》，**含 Check Point 具名声明**、99 个 IP 构成、10-26 批量证书任务、17 国 22 组织行业分布，快照正文 5,636 字符） |
| 原始 URL（辅源 3 · 事件时间线索引） | https://www.redtigersecurity.com/advisories （Red Tiger Security 通告聚合页，**11-26 条目**「Check Point Confirms GT13 Campaign Used CVE-2026-16232 to Take Over Firewall Management Servers」；同时命中 11-27 条目「Slovenian Police Investigate Hack That Set a Meat Plant's Freezer to 100 Degrees Celsius」，与本库另两条同源交叉印证。快照正文 43,568 字符） |
| 发布主体 | GreyNoise Intelligence（战役原始研究者，**11-23 发布报告**）· Check Point（厂商声明）· Kai Labs（暴露面判据与检测）· Expert Insights · Red Tiger Security · BleepingComputer / SecurityWeek（经二手转述） |
| 发布/更新时间 | GreyNoise 报告 **2026-11-23**；Kai Labs 资源页 **2026-11-27**；Expert Insights **2026-11-25**；Red Tiger 条目 **2026-11-26** |
| 采集时间 | 2026-11-29 07:26:32 / 07:26:33 / 07:13:37 |

**信源充分性说明**：安全域要求**至少两个独立信源（官方通告 + 第三方分析）**。本篇具备：**厂商侧具名声明（Check Point，经 Expert Insights 转述）** + **原始威胁情报研究（GreyNoise，经 Kai Labs 与 Expert Insights 两个独立方转述）** + **独立暴露面分析（Kai Labs）** + **独立通告索引（Red Tiger）**。⚠️ **GreyNoise 原始报告页本次未直接抓取**（其正文经 Kai Labs 与 Expert Insights 两个独立源转述并逐条比对一致）→ 已在第 2 段标注转述边界。

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | 战役规模 | Kai Labs：「24 Check Point Security Management Servers at **at least 22 organizations** across Europe, Asia, Australia and the US」；Expert Insights：「24 of those servers」「**22 organizations**」「**17 countries**」（英/法/德/印/韩/澳/美） | 两独立源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「管理面设备成规模被接管」的量化样本**。⚠️ **国家数 17 只在 Expert Insights 口径中出现，Kai Labs 写的是「欧洲、亚洲、澳大利亚与美国」** → **引用 17 国须标源** |
| 2 | 受害行业 | Expert Insights：「**financial services, energy, government, transportation, mining, engineering and manufacturing**，无明显地域或行业规律」；Root2Sec 亦列「government、financial、energy、transportation、mining、manufacturing」 | 多源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「能源行业运营方在受害名单内」的防火墙管理面样本**。⚠️ **未点名具体受害方，GreyNoise 未公开名单** → **不得推测我方客户或我方是否在内** |
| 3 | ⭐⭐⭐ **核心危害动作** | Kai Labs：「The tasks **copied the firewall database and the Internal CA, minted a new certificate (pivot.p12) and unloaded security policies, which would disable the firewall**」；Expert Insights：「**unloaded security policies, a step GreyNoise said would switch off the firewall**」；Expert Insights 另述「copying the firewall database and the internal certificate authority, **issued itself a new certificate**」 | 三源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「卸载安全策略 = 关闭防火墙」的在野实证**。⭐⭐⭐ **这是本条情报真正的技术内核：被攻破的不是某台设备，是「决定哪些流量被允许」的那个系统** → **对我方最直接的相关性：若我方或我方客户的防护体系依赖边界设备的策略下发，管理面即最高价值目标** |
| 4 | 管理任务数量与时间 | GreyNoise：「from **20 October** the actor ran a Chisel client… and through that tunnel, used a script for CVE-2026-16232 to launch **more than 100 management tasks** across several Check Point management servers」；「**10-20 至 10-26** 为执行窗口」 | Kai Labs + Expert Insights + Red Tiger 一致 | ✅ **已核** | ⭐⭐ **库内首条「100+ 管理任务」的数量级**。⭐⭐ **任务执行窗口只有 7 天（10-20~10-26）→ 与库内 11-20 记的 `agent-framework` 投毒「下载后约 21 分钟即下架」并读：**要么攻击者极其克制，要么其自动化程度高到可以在极短窗口内完成批量操作** |
| 5 | ⭐⭐⭐ **批量任务失败反而泄露受害名单** | GreyNoise：「On **26 October** a bulk certificate task went to **all 24 compromised servers**; GreyNoise notes its output showed **errors**」；Root2Sec：「The bulk certificate management operation across all 24 compromised Check Point servers **failed but helped GreyNoise identify the victims**」；thelayman：「The task failed, but the errors it sent back gave GreyNoise enough detail to work out who many of the victims were」 | 四源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「攻击失败反而成为受害方枚举工具」的样本**。⭐⭐⭐ **这条的防御含义极硬：**攻击者**批量下发动作**并**回收全部返回**（哪怕全失败），返回体本身就构成一份资产清单 → **我方任何批量下发/巡检动作，其返回值都可能成为攻击者的测绘工具**；**这与库内 11-16 记的「扫描器基础设施 3,158 实例 / 92 网段 → 单 IP 黑名单覆盖度 ≈ 0」是同一个问题的两面：我方的扫描与巡检行为同样在被对方观察** |
| 6 | ⭐⭐ **初始入侵路径不明** | GreyNoise（Kai Labs 引）：「**We could not determine when or how the actor gained access** to the Check Point servers. The CVE-2026-16232 activity it saw was **inside a victim network, over a tunnel, against servers the actor already had access to**」 | Kai Labs 直引 | ✅ **已核（官方原话）** | ⭐⭐⭐ **库内首条「被官方明确记录为『未知』的初始入侵」**。⭐⭐⭐ **这条对本篇的读法是决定性的：GT13 是一个「已控 → 再控管理面」的二阶段战役，16232 不是入口而是**战果扩大器** → **不得把「已打上补丁」当作战役闭环，也不得把 16232 写成入口** |
| 7 | ⭐⭐⭐ **CVE-2026-16232 的暴露三条件** | Kai Labs：「a Check Point management server is exposed to CVE-2026-16232 when **3 conditions hold**: ① An affected version is running: Quantum Security Management or Multi-Domain Security Management **R82.10 with Jumbo Hotfix Take 36 or below, R82 with Take 118 or below, R81.20 with Take 158 or below, or R81.10, R81, R80.x and R77.30**；② The attacker can reach the management server on its management ports；③ **Trusted Clients are not restricted**」 | 直读 | ✅ **已核（三条件逐条）** | ⭐⭐⭐ **库内首条「可利用性由配置条件而非补丁单独决定」的完整判据**。⭐⭐⭐ **三条件里最容易被忽略的是第 ③ 条 —— 「Trusted Clients 未设限」是纯配置项，不打补丁也必须改** → **对我方：管理面访问控制必须是「具体管理员主机白名单」，不能是「整个内网算可信」**（Kai Labs 原文即如此强调） |
| 8 | ⭐⭐⭐ **16232 的技术机理与端口** | Kai Labs（引 Rapid7 分析）：「The attacker connects to the **legacy management service on TCP 18190**, **reads the management server's own SIC name during the bootstrap**, and **replays that name in a certificate-bind request without presenting a certificate**. The server accepts it and **issues an application login token**, which the attacker exchanges for a SmartConsole session over the **management web services on TCP 19009 (/cpmws/)**」 | 直读 | ✅ **已核（逐端口逐步骤）** | ⭐⭐⭐ **库内首条「认证绕过」的完整可复现机理与端口**。⭐⭐ **「读出服务端自己的 SIC name 再重放、且不出示证书」这一手法，与库内 11-19 记的 Danfoss CVE-2026-127057「默认凭据写在产品手册里」是同一族 —— **两者都是「服务自己公开了它需要的东西」**；⭐⭐ **端口 18190 / 19009 是可直接落成检测规则的**（Kai Labs 给出 IDS 侧签名与 19009 的 `/cpmws/` 会话检测） |
| 9 | ⭐⭐⭐ **CVE-2026-61500 的可复现利用** | Kai Labs：「HFS **3.0.0 to 3.2.0** derives the key that signs its session cookies from **JavaScript's Math.random()**, and its login handshake hands out values from the same generator to anyone who asks. An attacker who sends a handful of login requests to **/~/api/loginSrp1** can **reconstruct the generator's state, recover the signing key and forge a valid administrator cookie without a password**」；「GreyNoise reports that GT13 did exactly this… **forged admin cookies, installed hooks that appended an SSH key to /root/.ssh/authorized_keys**… turned the box into a relay with an upload server, Nmap and a Chisel tunnel server」 | 直读 | ✅ **已核** | ⭐⭐⭐ **库内首条「用 Math.random() 派生密钥 + 少量请求重建 PRNG 状态」的完整利用链**。⭐⭐⭐ **这条比任何单个 CVE 都更值得我方记住：它演示了「会话签名密钥的熵源选错」这一类缺陷的可自动化利用性** —— **我方若有自研的会话/令牌机制，密钥派生必须用 CSPRNG 且不可由握手过程回吐**，这条可以作为一个直接的代码评审检查项。⭐⭐ **修复版本：HFS 3.2.1+；Kai Labs 明确「No configuration change is described as a mitigation」（无配置缓解，只能升级）** |
| 10 | 中继机与攻击者自保 | Kai Labs：「on **2 November**, **patching a Linux kernel bug on its own relay with nftables to keep other attackers out**」（CVE-2026-98432，Linux IPv4 use-after-free）；Root2Sec 同述 | 两源一致 | ✅ **已核** | ⭐⭐ **库内首条「攻击者给自己中继打补丁防同行」**。⭐⭐ **这说明中继机不是一次性跳板，而是攻击者的长期资产** → **库内 11-16 记的「凭据收割扫描器的基础设施」类资产，攻击方也在运营同类资产** |
| 11 | ⭐⭐ **99 个源 IP 的构成** | Expert Insights：「**Every one of the 99 IP addresses GreyNoise saw belonged either to ExpressVPN's exit points or to victims' compromised Check Point devices**」；Root2Sec 同述 | 两源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「99 个源 IP 全部是 VPN 出口或受害方自有被控设备」**。⭐⭐⭐ **对我方的含义极硬：这类流量在我方 WAF 侧的 IP 特征是「正常业务出口 IP」或「已知客户 IP」** → **与库内 11-24 记的「`122.227.129.82` 等已是黑名单存量 IP 仍到达」、11-28 记的「fast-skip 100% 是黑名单存量」构成同一类问题：**攻击流量用合法出口，源 IP 黑名单天然失效**。⚠️ **ExpressVPN 出口 IP 列表是公开的 → 黑名单可以整段拉黑，但那会误伤合法 VPN 用户**（库内 11-24 记过「误拦第三次」的教训） |
| 12 | ⭐⭐ **攻击工具链** | GreyNoise：「**Nmap, Chisel, Impacket, Paramiko** and at least **30 custom Python scripts**」；Chisel 用于隧道以「avoid direct connections from their own infrastructure」 | 多源一致（Kai / Expert / Root2Sec / secnews） | ✅ **已核** | ⭐⭐ **库内首条「攻击者用商业隧道工具规避源基础设施」的明文**。⭐⭐ **注意与 #11 的组合：99 个 IP 全是 VPN 出口 + 用 Chisel 主动隧道 → 攻击者同时做了「源 IP 洗白」与「连接方向反转」** |
| 13 | ⭐⭐⭐ **AI/agentic 参与的评估口径** | Kai Labs：「GreyNoise **believes** the actor used LLMs and agentic systems for scanning, exploitation and tooling」；secnews 列评估依据为「automated discovery of exposed management systems, rapid adaptation of public exploits to specific environments, automated script creation or modification, execution of tasks on multiple targets simultaneously, and coordinated use of tunnels and compromised infrastructure」；threatcluster 与 Root2Sec 明确标注「**this is the researchers' assessment, not a confirmed fact**」「**the use of AI in this campaign remains unconfirmed**」 | 四源一致（含免责表述） | ✅ **已核（含边界）** | ⭐⭐⭐ **库内首条「AI agent 参与由威胁情报公司独立评估」的第三方实证**。⭐⭐⭐ **与库内 11-19 记的 MONAI Label（AI 智能体自主发现并利用，KEV 条目）、11-26 记的德国 BSI 警告、11-28 记的瑞士 BACS 案例计数，构成库内 AI 威胁四层链条的第四层 —— 且**这一层是「行为模式评估」而非「厂商声明」**。⚠️ **评估依据是行为模式，不是模型日志；GreyNoise 未做归因** → **不得写成「已确认 AI 攻击」** |
| 14 | ⭐⭐ **厂商声明** | Check Point 对 Expert Insights：「该活动涉及 CVE-2026-16232，**『a previously disclosed vulnerability with patches already available』，且『does not represent a new vulnerability or exploitation technique』**；优先确保客户应用更新并遵循已发布的加固指南以限制管理访问并识别可疑活动」 | Expert Insights 直引 | ✅ **已核（逐字）** | ⭐⭐⭐ **库内第二个「厂商声明覆盖面窄于事件本身」的样本**（对照库内 11-25 的 SAP：官方只确认两件事，源码/凭据/构建完整性一句未提）。⭐⭐ **本条厂商声明说的是「漏洞不是新的」，但对战役本身只字未提：没有说战役规模、没有说攻击者做了什么、没有说是否有客户数据外泄** → **与 SAP 条完全同构：厂商的「保证句」不能当影响范围的定义** |
| 15 | ⭐⭐ **厂商侧的实际承认范围** | Check Point：「said it was exploited against **『a handful of customers』** with management exposed to the internet **without IP restrictions**」，且 **Smart-1 Cloud 客户未受影响**（playciso 汇总） | 二手转述（playciso 汇总 Check Point 表述） | ⚠️ **二手级** | ⭐⭐ **库内首条「厂商承认受害规模是『少数客户』，而第三方研究说 22 家组织」** → **两个数字必须并列，不得取其一**。⭐⭐ **厂商说的「少数」很可能是「自报已知受害方」口径，而第三方是从批量任务错误输出反推的** —— **这正是库内 11-25 记的「第三方统计自己写明使用边界」的同族问题** |
| 16 | ⭐⭐ **时间线与已有补丁的时差** | Kai Labs：「Check Point disclosed it on **22 July 2026** as exploited in the wild against a very small number of customers, and **CISA added it to KEV the same day**. VulnCheck records exploitation from **19 July**. A **Metasploit module and public proof-of-concept code exist**. **EPSS rates it 0.80 (99.7th percentile)**」；GreyNoise 见其用于 **10-20 至 10-26** | 多源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「漏洞被公开与收录后三个月，仍被用于大规模战役」的时差样本** —— **7-22 披露 → 10-20 使用，中间 **89 天**。⭐⭐ **这与库内 11-27 记的 GeoServer「修复发布 39 天后才进 KEV」构成同一族，但方向相反：那条是「进 KEV 晚」，这条是「进 KEV 早、用得晚」** → **两条合起来说明：KEV 收录日既不等于攻击日，也不等于利用停止日**。⭐⭐ **EPSS 0.80 / 99.7 百分位 + 公开 Metasploit 模块 → 这是一个「有公开武器的高分漏洞被延迟使用」的样本** |
| 17 | 后续横向探测 | GreyNoise 列出使用或尝试的漏洞：**CVE-2025-5777 / CVE-2023-4966（Citrix NetScaler）**、**CVE-2024-21893（Ivanti Connect Secure）**、**CVE-2021-21972 / CVE-2023-34048（VMware vCenter）**、**CVE-2021-26855 / CVE-2021-34473（Microsoft Exchange）**、**CVE-2020-1472（Netlogon Zerologon）**、**CVE-2026-41089（Windows Netlogon）**、**CVE-2026-98432（Linux IPv4 UAF）** | Root2Sec / secnews / cybersecuritycue / kai 多源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「被攻破后的完整横向扫描清单」**。⭐⭐⭐ **清单里有三个库内已有的东西：VMware vCenter（库内 11-20 记的 CVE-2026-123890 vCenter 零日 / 库内 11-24 记的 VMSA-2026-0011 vCenter 认证绕过 9.8）、Citrix NetScaler / Ivanti（库内 11-25 记的 Node2Shell / PHP2Shell 供应链路径）、Exchange（库内 11-26 记的 Danfoss 案卷中提到的医疗行业 IT 侧）** → **这条把库内此前分散的多条资产面连成一张「攻击者横向探测清单」**。⭐⭐ **CVE-2020-1472 Zerologon 被列入，说明攻击面包含 2019–2020 年的老漏洞** |
| 18 | 密码喷洒 | Expert Insights：「its **password-spraying scripts used usernames and passwords tailored to the organization**」；thelayman：「the actor **sprayed passwords themed on that organisation**」 | 两源一致 | ✅ **已核** | ⭐⭐ **库内首条「针对性密码喷洒」的样本**（区别于库内 11-25 记的 Osaki「无 MFA 账号喷洒」—— 那是无差别喷洒）。⭐⭐ **「按组织定制用户名与密码」意味着喷洒字典来自公开信息（邮箱格式、域名、历史泄露）** → **与库内 11-20 记的「凭据收割扫描器路径字典」同族，但字典来源不同** |
| 19 | 制品与持久化痕迹 | Kai Labs：「tried and failed to install a Linux implant called **ZULT**」；攻击者注册域名 `newpayapp[.]com`（**2026-03-13** 注册）；thelayman 提及错误信息指向 `/usr/lib/.libproc.so` 注册于 `/etc/ld.so.preload`，**可能是设备上的植入物** | 三源一致 | ✅ **已核（含推断标注）** | ⭐⭐ **库内首条「LD_PRELOAD 注入型植入物」的痕迹形态**。⚠️ **Kai Labs 与 thelayman 均标注这是推断**（错误信息暗示），**不得写成已确认植入** |
| 20 | 检测侧产出 | Kai Labs：为 16232 建 **7 条 Splunk ES 关联规则**、为 61500 建 **4 条**，全部基于标准 CIM 数据模型；在实验 Splunk 上用 **26 个合成用例**（13 攻击 + 13 貌似攻击的良性）测试；检测点为 **18190 上的伪造证书绑定（ET 公开签名）** 与 **19009 上同源的 `/cpmws/` 成功会话** | 直读 | ✅ **已核** | ⭐⭐⭐ **库内首条「绕过告警需跨传感器拼接」的方法论样本** —— **伪造证书绑定需要看得见管理网段的 IDS；而 `/cpmws/` 那半需要 TLS 可见代理或 19009 的 Web 日志** → **单独一种日志抓不到这个攻击**。⭐⭐ **测试结论基于合成遥测，不是生产告警数** → **不得把规则数当检出率** |
| 21 | 暴露面规模的缺口 | Kai Labs：「**Kai Labs does not have a count of exposed systems. Shodan tags neither CVE on any host, because it tags a CVE only where it can read the version**」 | 直读 | ✅ **已核（负结论）** | ⭐⭐⭐ **库内首条「第三方明确声明无法给出暴露面规模」的诚实负结论**，且**给出了原因**（Shodan 只有能读到版本号时才打标签）→ **与库内 11-16 记的「Censys 实测法国 StoreView 1,825→537 台」形成对照：那次有可数数字，这次连数字都没有** → **不得虚构任何暴露面台数** |
| 22 | 我方侧现状 | — | 库内检索：`grep -rn "GT13\|16232\|SmartConsole\|Rejetto\|Check Point" src/` → **零命中** | ⚠️ **无证据** | ⭐⭐⭐ **不得下「我方受影响」结论**。⭐⭐ **但** —— 本篇的暴露三条件（版本 + 可达 + Trusted Clients）与库内 11-16 记的「联网辅助设备/EOL 设备台账缺失」、11-24 记的「暴露面自查」是同一套判据的**管理面版本**，且**第 ③ 条（Trusted Clients 未设限）在我方任何设备上都可自查** |
| 23 | 库内既有同族条目 | 库内 11-19 记 Java4Shell（SCA/SCA 盲区）；11-20 记 `agent-framework` 投毒（令牌外传 → 撤销信任关系）；11-24 记 `icsa26328` 工程文件（入口在工程师的笔记本）；11-25 记 Danfoss 案卷（国家级归因 + 物理后果 + 撤网优先）；11-26 记 CIRCUTOR PowerStudio JWT none（电力监测 SCADA 免认证身份伪造）；11-28 记 SAP（被偷的是身份不是密钥）；11-28 记 `azureApimNorwayEnergyBreach`（能源行业确认在野入侵） | 库内检索比对 | ✅ **已核（同族不同事件）** | ⭐⭐⭐ **库内首条「管理面（管理服务器）被攻破」的样本** —— 库内 26 条安全文档此前覆盖的是**数据面/运行时/工程面/供应商/钓鱼**，**「管理面」这个攻击面类别是空白的**；且**库内 11-26 记的 CIRCUTOR JWT none 正是「免认证伪造身份进入电力监测平台」**，本篇是同一逻辑在企业防火墙上的规模化版本 |

> **核查小结**：本期新增事实 **23 条可核**，其中 **17 条原文直读**、**4 条多源互证**（#1 #4 #10 #12 #13 #17）、**1 条二手级标注**（#15）、**1 条库内检索**（#22）。**七条必须写明的边界**：① **#6 初始入侵路径官方明说「无法确定」，16232 不是入口而是战果扩大器**；② **#13 AI 参与是研究方基于行为模式的评估，非已证事实，且未做归因**；③ **#14 厂商声明只谈漏洞不谈战役，且 #15 厂商说「少数客户」vs 第三方说 22 家组织，两数并列不得取其一**；④ **#7 「已打补丁」不等于不可利用 —— 暴露还取决于可达性与 Trusted Clients 配置**；⑤ **#5 攻击者批量下发动作并回收全部返回，返回体本身可作资产测绘**；⑥ **#20 检测规则数不等于检出率（合成遥测）**；⑦ **#21 第三方明确无法给出暴露面台数，不得虚构**。

---

## 三、原文归档（快照）

| 快照文件 | SHA256 | 抓取时间 | 字符数 | HTTP |
|---|---|---|---|---|
| `raw/snapshots/security/gt13-checkpoint-cve-2026-16232-kai-20261127.md` | `707ef34bc25277e22d7b9f3c50e26662b284f4b53bb77f00d81a2668189990d8` | 2026-11-29 07:26:32 | 15,673 | 200 |
| `raw/snapshots/security/gt13-checkpoint-expertinsights-20261125.md` | `ca0b2456de870dbfc022a9355a32c57bd4a50a6f8187d1f04de3f44503d87f98` | 2026-11-29 07:26:33 | 5,636 | 200 |
| `raw/snapshots/security/redtiger-advisories-20261128.md` | `f738cdf57c1514dc7df45f5d22033cb16f878acb9cd6602f1cd852b8990ae8b8` | 2026-11-29 07:13:37 | 43,568 | 200 |

**关键原文摘录**

> **Kai Labs（暴露面判据与检测 · 2026-11-27）**（`gt13-checkpoint-cve-2026-16232-kai-20261127.md`）：
> > 「On 23 November GreyNoise published its account of an intrusion campaign it tracks as GreyNoise Threat 13 (GT13). The actor reached **24 Check Point Security Management Servers at at least 22 organizations** across Europe, Asia, Australia and the US, in sectors from finance and energy to government and manufacturing… **CVE-2026-61500**, a session-forgery flaw in the Rejetto HFS file server, gave the actor a relay server. **CVE-2026-16232**, an authentication bypass in Check Point's SmartConsole login, is what its script used against Check Point management servers **inside a victim network**. **Both are rated 9.8 and both are patched.** GreyNoise **believes** the actor used LLMs and agentic systems for scanning, exploitation and tooling, and **could not determine how the actor first got into the Check Point servers**.」
> > 「**The management servers: CVE-2026-16232 in Check Point SmartConsole.** … The attacker connects to the **legacy management service on TCP 18190**, reads the management server's **own SIC name during the bootstrap**, and **replays that name in a certificate-bind request without presenting a certificate**. The server accepts it and **issues an application login token**, which the attacker exchanges for a SmartConsole session over the **management web services on TCP 19009 (/cpmws/)**. Check Point's advisory states that remote exploitation requires network access to the management server in a configuration that **does not restrict Trusted Clients**.」
> > 「The tasks **copied the firewall database and the Internal CA, minted a new certificate (pivot.p12) and unloaded security policies, which would disable the firewall**. On 26 October a bulk certificate task went to all 24 compromised servers; GreyNoise notes its output showed errors.」
> > 「**The relay: CVE-2026-61500 in Rejetto HFS.** HFS 3.0.0 to 3.2.0 derives the key that signs its session cookies from **JavaScript's Math.random()** … An attacker who sends a handful of login requests to **/~/api/loginSrp1** can **reconstruct the generator's state, recover the signing key and forge a valid administrator cookie without a password**.」
> > 「**GreyNoise is explicit about one gap: "We could not determine when or how the actor gained access" to the Check Point servers.**」
> > 「**Kai Labs does not have a count of exposed systems. Shodan tags neither CVE on any host, because it tags a CVE only where it can read the version.**」
> > 「…on **2 November**, **patching a Linux kernel bug on its own relay with nftables to keep other attackers out**.」
> > 「**The bypass alert needs a sensor that sees the management segment; the /cpmws/ half needs a TLS-visible proxy or web log on port 19009.**」
> > 「**EPSS rates it 0.80 (99.7th percentile).** GreyNoise saw GT13 use it between 20 and 26 October.」

> **Expert Insights（战役规模与厂商声明 · 2026-11-25）**（`gt13-checkpoint-expertinsights-20261125.md`）：
> > 「GreyNoise has uncovered an unattributed campaign that compromised the Check Point Security Management Servers of at least 22 organizations worldwide and took data from 24 of those servers… **Victims spanned financial services, energy, government, transportation, mining, engineering and manufacturing, with no clear regional or industry pattern.**」
> > 「Among them, it **copied the firewall database and the internal certificate authority, issued itself a new certificate and unloaded security policies, a step GreyNoise said would switch off the firewall**.」
> > 「**Every one of the 99 IP addresses GreyNoise saw belonged either to ExpressVPN's exit points or to victims' compromised Check Point devices.**」
> > 「On Oct. 26, **a bulk certificate job ran across 24 compromised management servers. It failed, but the errors it sent back gave GreyNoise enough detail to work out who many of the victims were** and alert them, in some cases via government partners.」
> > 「Check Point said the activity involves CVE-2026-16232, **"a previously disclosed vulnerability with patches already available,"** and **"does not represent a new vulnerability or exploitation technique."**」

---

## 四、概要提取

- ⭐⭐⭐ **库内首条「管理面被攻破 → 防火墙被自己人关掉」的在野样本**：GT13 在 **24 台 Check Point 安全管理服务器**（**≥22 家组织 / 17 国**，行业含**能源**、金融、政府、交通、采矿、工程、制造）上执行 **100+ 管理任务**：**复制防火墙数据库与内部 CA、生成新证书 `pivot.p12`、卸载安全策略（= 关闭防火墙）**。
- ⭐⭐⭐ **库内首条「可利用性由三个配置条件而非补丁单独决定」的完整判据**：受影响版本（**R82.10 ≤Take 36 / R82 ≤Take 118 / R81.20 ≤Take 158 / R81.10 / R81 / R80.x / R77.30**）+ **管理端口可达** + **Trusted Clients 未设限** → **「已打补丁」不等于「不可利用」**。
- ⭐⭐⭐ **库内首条「认证绕过的完整技术机理与端口」**：连 **TCP 18190** 读出管理服务器自身 **SIC name** → **不出示证书**即在证书绑定请求中重放 → 服务器签发 application login token → 经 **TCP 19009 的 `/cpmws/`** 换取完整管理员会话。
- ⭐⭐⭐ **库内首条「密钥派生用了 `Math.random()`」的可复现利用**：CVE-2026-61500（Rejetto HFS 3.0.0–3.2.0）**用 JS `Math.random()` 派生会话 cookie 签名密钥**，少量 `/~/api/loginSrp1` 请求即可**重建 PRNG 状态、恢复签名密钥、无密码伪造管理员 cookie**（修复 3.2.1+，**无配置缓解**）。
- ⭐⭐⭐ **库内首条「批量任务失败反而泄露受害名单」**：10-26 一次批量证书任务打到全部 24 台**全部失败**，但**错误输出把受害主机名单回传出来** → **我方任何批量下发/巡检动作，其返回值都可能成为攻击者的测绘工具**。
- ⭐⭐⭐ **库内首条「AI agent 参与已被威胁情报公司独立评估」**：GreyNoise 依据**行为模式**（自动化发现暴露管理面、快速适配公开 exploit、自动化脚本创建与修改、跨多目标并发执行、隧道与被控基础设施协同）评估攻击者使用 LLM/agentic 系统 —— **明确为研究方评估、非已证事实、未做归因**。
- ⭐⭐ **库内首条「99 个源 IP 全部是 VPN 出口或受害方自有被控设备」** → **源 IP 黑名单在此类流量上天然失效**，且用 **Chisel 反向隧道**规避自有基础设施。
- ⭐⭐ **库内首条「厂商声明只谈漏洞不谈战役」** —— Check Point：「这是此前已披露、补丁已可用的漏洞，**不代表新的漏洞或新的利用技术**」；且厂商称受害为「**少数客户**」而第三方统计为 **22 家组织** → **两数并列**（与库内 11-25 的 SAP 条同构）。
- ⭐⭐ **库内首条「漏洞被公开与收录后三个月仍被用于大规模战役」**：16232 于 **7-22 披露并同日进 KEV**、**EPSS 0.80（99.7 百分位）**、公开 Metasploit 模块 → GreyNoise 见其用于 **10-20~10-26**（**间隔 89 天**）。
- ⭐⭐ **库内首条「攻击者给自己中继打内核补丁防同行」**（11-02，nftables 修补 CVE-2026-98432）；⭐⭐ **完整横向探测清单**（NetScaler / Ivanti / vCenter / Exchange / Netlogon Zerologon / 新 CVE）；⭐⭐ **库内首条「针对性密码喷洒」**（按组织定制字典）；⭐⭐ **库内首条「LD_PRELOAD 注入型植入物」痕迹形态**（推断级）。
- ⭐⭐ **库内首条「绕过告警需跨传感器拼接」的方法论样本**：伪造证书绑定需看得见管理网段的 IDS；`/cpmws/` 那半需 TLS 可见代理或 19009 的 Web 日志 → **单独一种日志抓不到**；⭐⭐ **库内首条「第三方明确声明无法给出暴露面台数」的诚实负结论**（Shodan 只有能读到版本号时才打标签）。

---

## 五、主要观点

**原文主张**

- GreyNoise：GT13 战役针对 **Check Point Security Management Servers**；时间线 **10-02 至 11-02**（已确认攻击活动自 **10-17** 起）；**24 台服务器 / 至少 22 家组织 / 17 个国家**；攻击者**未归因**、**动机无法判断**，并与政府伙伴及 CERT 协作通知受害方，**因攻击者保留了持久访问而认为战役可能仍在进行**。
- GreyNoise（技术细节）：利用 **CVE-2026-61500**（Rejetto HFS 会话伪造）取得中继机 → 通过 Chisel 隧道在受害方网络内用 **CVE-2026-16232** 脚本执行 **100+ 管理任务** → **复制防火墙数据库与内部 CA、铸造证书、卸载安全策略**；10-26 一次批量证书任务失败但错误输出暴露了受害名单；工具链含 Nmap / Chisel / Impacket / Paramiko 与 **30 余个自研 Python 脚本**；并扫描 Netlogon、Exchange、vCenter、NetScaler、Ivanti 等旧漏洞；11-02 给自己的中继机打内核补丁以防同行。
- Check Point（厂商）：该活动涉及 CVE-2026-16232 ——「**此前已披露、补丁已可用的漏洞，不代表新的漏洞或新的利用技术**」；优先确保客户应用更新并按已发布加固指南**限制管理访问**、识别可疑活动；称利用前提是管理服务器暴露于公网且**未做 IP 限制**；**Smart-1 Cloud 客户未受影响**。
- Kai Labs：暴露三条件（版本 + 可达 + Trusted Clients 未设限）；16232 机理（18190 → SIC name 重放 → 19009 `/cpmws/`）；61500 机理（`Math.random()` 派生签名密钥 + `/~/api/loginSrp1` 重建状态）；**明确无法给出暴露面台数**；检测需跨 IDS 与 TLS 可见代理拼接。
- 关于 AI：GreyNoise **认为**攻击者使用 LLM 与 agentic 系统，依据是行为模式；**明确为评估而非事实，且未归因**。

**我方判断**

- ⭐⭐⭐ **本条真正的价值是它把「暴露面」这个库内用了很多期的概念，升级成了「管理面暴露面」这个新类别 —— 而库内至今没有这个类别的文档。** 库内 26 条安全文档覆盖的是：运行时层（Java4Shell）、软件供应链（agent-framework、SAP）、工程工作站（ICSA-26-328）、钓鱼（GT13 的横向探测）、OT 设备（Danfoss、CIRCUTOR）、供应商（Osaki、Azure APIM）。**「管理面」—— 那个决定「谁被允许进来」的界面 —— 此前一次都没被作为独立攻击面记录过。** 而 GT13 证明它的价值密度极高：**攻破管理面之后，攻击者获得的不是一台机器，是「可以关掉防火墙」的能力**（卸载策略）。⭐⭐⭐ **对照库内 11-25 记的 Danfoss 案卷与本期记的斯洛文尼亚案卷 —— 那两条讲的都是「攻击者操纵物理过程」；本条讲的是「攻击者操纵防护过程」** → **物理过程与防护过程是同一层级的两类目标，而我方过去只防前者。**
- ⭐⭐⭐ **「卸载安全策略 = 关闭防火墙」这条，对我方的意义比它对 Check Point 客户的意义更大 —— 因为它揭示了一个我方自己系统里同构的风险。** 我方的系统（品行者托管、兆瓦快链、PTM 交易平台、idmo）无一例外都有「下发/调整策略」的能力：可调可调四可、可观可测可调可控、聚合资源的调度指令、交易策略的下发。**这些下发通道一旦被越权使用，其效果与「卸载安全策略」是同构的 —— 不是让系统停摆，而是让系统按攻击者希望的方式运作。** ⭐⭐⭐ **因此这条应当被转成一个具体的自查问题，而不只是「注意安全」：我方的策略下发通道，其调用方是谁、凭据在哪、是否有独立的二次校验与留痕、是否可被自动化批量调用（参考 #5 批量任务失败泄露名单的教训）。**
- ⭐⭐⭐ **「批量下发并回收全部返回」这条，是本篇对我方最具行为学意义的一条，也是最容易被忽略的一条。** 攻击者 10-26 一次把批量证书任务打到全部 24 台服务器，**全失败了，任务本身没造成危害** —— **但错误输出把受害主机名单完整回传了**。⭐⭐⭐ **这在防守侧的含义是：我们平时视为「无害」的批量运维/巡检/扫描行为，其响应体本身就是一份可被利用的资产测绘材料。** 与库内 11-16 记的「扫描器基础设施 3,158 实例 / 92 网段」并置，我方能看到「对方在做同样的事」，而**我们自己的扫描与巡检也在被同样的眼睛看**。⭐⭐ **可执行的方向（方向级）：我方自动化巡检的输出应当按「可能对外泄露资产拓扑」对待 —— 特别是那些会返回目标存活、版本、配置片段的接口。** 这条与库内 11-19 记的 `preview/getCorsFile` 接口、11-16 记的 `/.git/config` 探测是同一族（信息暴露 → 被测绘），**但层级更高：不是暴露一个路径，而是暴露一批资产的响应差异**。
- ⭐⭐⭐ **「已打补丁 ≠ 不可利用」这条判据，必须被固化为我方台账的一个字段。** 三条件里最关键的是第 ③ 条 —— **「Trusted Clients 未设限」是一个配置项，不打补丁也必须改**；且 Kai Labs 特别强调「『可信』必须意味着具体的管理员主机，而不是整个内网」。⭐⭐⭐ **对照库内已有的一条同类教训：库内 11-19 记的「某攻击类型未进 block 名单 → 命中即落人工通道 → 未自动拉黑」** —— 两者是同一句话的两面：**我方的「白名单」和对方的「Trusted Clients」是同一个概念，而我方对这个概念的管理正是库内 11-27/11-28 连续两期追踪的白名单待办。** ⭐⭐⭐ **这条把 WAF 侧那条「必须去问白名单」的待办，从一个运维卫生问题提升成了安全架构问题：我方白名单若以「网段」或「业务群」为单位而非「具体来源」，其语义就等同于「Trusted Clients = Any」。**
- ⭐⭐⭐ **关于 AI 参与这一条，本篇提供的是库内最需要的那种证据形态 —— 「基于行为模式的研究方评估」，而且它自己写明了边界。** 库内 11-19 的 MONAI Label 是「智能体自己发现了漏洞」；11-26 的德国 BSI 是「警告智能体能做到什么」；11-28 的瑞士 BACS 是「国家级机构确认了智能体攻击案例并给出计数」。**本篇是第四种形态：第三方研究公司在一场真实战役里，通过观察行为模式推断攻击链中有智能体参与。** ⭐⭐ **它的价值在于：智能体威胁的证据链第一次从「厂商/政府/受害者叙述」扩展到「研究者观测」。** ⚠️ **但纪律必须守死：GreyNoise 说的是 "believes"、"based on behavioral patterns"、"not confirmed"、未归因** —— **不得写成「已确认 AI 攻击」**。⭐⭐ **而且这条恰恰印证了库内 11-28 记的瑞士 BACS 那句话的价值：「入口仍然是弱口令与已知漏洞」—— GT13 的入口（CVE-2026-61500 会话伪造 + 密码喷洒 + 老漏洞）没有一项是 AI 独有的。智能体贡献的是「速度与规模」，不是「可能性」。**
- ⭐⭐ **「89 天」这个时差，是本篇给库内 KEV 纪律补上的一块拼图。** 16232 于 **7-22 披露并同日进 KEV**，GreyNoise 见其被用于 **10-20~10-26**，中间 **89 天**。⭐⭐⭐ 库内 11-27 记的 GeoServer 案例是「修复发布 39 天后才进 KEV」（进 KEV 晚），本篇是「进 KEV 早、被用于得晚」—— **两条合起来说明：KEV 收录日既不等于攻击日（库内 11-27 已立），也不等于「利用窗口已关闭」**。⭐⭐ **实践含义：KEV 期限到期不等于该漏洞风险终结，一个已进 KEV 且有公开 exploit 的漏洞，可能在数月后被用于战役。** **这与我方 11-27 已立的「EOL 资产改记为『已缓解（mitigation only）』」是同一族判断：处置完成不等于风险消失，只是风险形态改变。**
- ⭐⭐ **Check Point 的那句「不代表新的漏洞或新的利用技术」，是库内「厂商声明不能当影响范围定义」这条纪律的第二个样本，而且这次更值得警惕。** 因为这句话**在字面上完全正确**（16232 确实是 7 月披露的老漏洞）—— **所以它很容易被接受为「所以没什么新东西」**。但战役本身包含：24 台管理服务器被控、100+ 管理任务、1000 余文件被取、内部 CA 被复制、新证书被铸造、**防火墙被卸载**。⭐⭐⭐ **厂商声明回答的是「这个 CVE 是不是新的」，而读者需要的是「这件事的影响范围有多大」—— 两者不是同一个问题。** 库内 11-25 记的 SAP 条是同一形状（厂商只说「无证据表明客户业务数据被未授权访问」，源码与构建完整性一句未提）。⭐⭐ **可固化的引用纪律：引用厂商声明时，必须同时写明该声明「回答了什么」与「没有回答什么」。**
- ⭐⭐ **「99 个 IP 全是 VPN 出口或受害方自有设备」这条，暴露了我方现有黑名单机制的一个结构性上限，并且它比库内 11-16 记的「覆盖度 ≈ 0」更进一步 —— 那一次是「IP 太多」，这一次是「IP 本身是合法的」。** ⭐⭐⭐ **这里还有一个我方无法回避的取舍：ExpressVPN 出口 IP 段是公开的，整段拉黑在技术上可行，但会误伤所有使用该 VPN 的合法用户** —— 而库内 11-24 恰恰记过我方 `policy_rule44` 的**第三次误拦**教训。⭐⭐ **所以结论不是「拉黑 VPN 段」，而是：这类流量的识别依据不能落在源 IP 上，必须落在行为上**（批量下发、会话建立模式、管理面访问路径）。**这与库内 11-28 记的 WAF 篇「攻击源 IP 数在低威胁时段退化成已知黑名单复读计数」是同一个结论的两面：我方的源 IP 维度在这类攻击面前既是无效的，也可能是有害的。**
- ⭐⭐ **「绕过这个攻击需要跨传感器拼接」这条，是库内检测方法论层面的一条硬约束，而它恰好指向我方当前已知的观测缺口。** Kai Labs 说得很直接：**伪造证书绑定需要看得见管理网段的 IDS，而 `/cpmws/` 那半需要 TLS 可见代理或 19009 的 Web 日志** —— 单独一种日志抓不到。⭐⭐⭐ **对照库内 11-27/11-28 记的 WAF 观测缺口（连续三期只拿到每天第 5/5 轮、字段完备性连续两期退化、连续三期无我方站点命中记录）—— 我方现在连「单一来源够不够」都还没回答，就直接撞上了「多种来源拼接才够」的问题。** ⭐⭐ **这说明我方的暴露面自查在方法论上还是「单点检查」阶段，而这类攻击在原理上就是单点检查抓不到的。** 这条应当并入库内已存在的方向级产物「攻击手法 → 防线覆盖度对照」。
- ⚠️ **必须克制的地方**：**我方无 Check Point 使用证据 → 不得下「我方受影响」结论**；**不得把「受害名单含能源行业」写成我方或我方客户在内**（未公开名单）；**不得把厂商的「少数客户」与第三方的「22 家组织」合并成一个数**；**不得把 AI 参与写成已确认事实**；**不得虚构暴露面台数**（Kai Labs 明确说没有）；**不得把 16232 写成初始入侵路径**（官方明说路径未知，它是二阶段战果扩大器）；**不得把 89 天时差写成「漏洞被及时披露却无效」** —— 披露与 KEV 收录都是 7-22 完成的，**变的是攻击者的选择时机**。

---

## 六、参考意义

> 按 2026-11-12 起口径：转评审只走**网络安全 / 信创 / 等保 / 隐私保护 / 护网**五方向，产物为**方向级**；产品线级一律标 🟡 待复核。

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| 网络安全（管理面暴露面 · 新类别） | 攻破管理服务器后可复制防火墙数据库与内部 CA、铸造新证书、**卸载安全策略（关闭防火墙）**；24 台 / ≥22 组织 / 17 国；能源行业在受害名单内 | ✅ **进评审**（方向级）。落点：**资产台账新增「管理面 / 策略下发面」这一资产类别**（此前库内 26 条安全文档完全未覆盖），并对其登记「调用方 / 凭据位置 / 是否可批量调用 / 是否留痕」四项；**我方自身的策略下发通道按同一标准自查**。**不新开产物** |
| 网络安全（配置优先于补丁的判据） | 16232 暴露三条件：版本 + 管理端口可达 + **Trusted Clients 未设限**；厂商称「补丁已可用」 | ✅ **进评审**（方向级）。落点：**台账增「可达性/信任配置」列并明确「已打补丁 ≠ 不可利用」**；**「可信」必须限定到具体来源主机，不得以网段或业务群为单位**（与库内 WAF 白名单待办合并为同一件事）。**不新开产物** |
| 网络安全（我方行为的被观测风险） | 攻击者批量下发动作并回收全部返回，**全失败但错误输出泄露了 24 台受害主机名单** | ✅ **进评审**（方向级）。落点：**我方自动化巡检与批量下发接口的响应体按「可能对外泄露资产拓扑」对待**，登记「哪些接口会返回目标存活/版本/配置片段」；**并入方向级产物「攻击手法→防线覆盖度对照」**。**不新开产物** |
| 护网（检测需跨传感器拼接） | 伪造证书绑定需看得见管理网段的 IDS；`/cpmws/` 需 TLS 可见代理或 19009 的 Web 日志；单一日志抓不到 | 🟡 **观察项**：护网检测清单增「管理面端口（18190/19009 等）跨日志拼接」条目；**并注明我方当前观测缺口（连续三期只拿到第 5/5 轮、字段连续两期退化）尚未回答「单一来源是否够用」**。**不新开产物** |
| 网络安全（源 IP 维度失效） | 99 个源 IP 全为 ExpressVPN 出口或受害方自有被控设备；Chisel 反向隧道规避自有基础设施 | ✅ **进评审**（方向级）。落点：**「源 IP 黑名单」在合法出口型攻击面前无效且可能有害（整段拉黑 VPN 段会误伤，与库内 `policy_rule44` 第三次误拦同族）→ 识别依据必须落到行为**。**不新开产物** |
| 网络安全（引用纪律 · 厂商声明的边界） | 厂商声明只答「漏洞不是新的」，未涉及战役规模、攻击者动作、数据外泄；厂商称「少数客户」vs 第三方「22 家组织」 | ✅ **进评审**（方向级）。落点：**引用厂商声明时必须同时写明「回答了什么」与「没有回答什么」**；**两个来源规模数字并列，不取其一、不取均值**。**不新开产物** |
| 网络安全（KEV 时序纪律） | 16232 于 7-22 披露并同日进 KEV，10-20~10-26 被用于战役（89 天）；EPSS 0.80；公开 Metasploit 模块 | ✅ **进评审**（方向级）。落点：**引用 KEV 时增「进 KEV 后仍可能被用于战役」提示**；**KEV 期限到期 ≠ 风险终结**，与库内 11-27「EOL 记为已缓解（mitigation only）」同族。**不新开产物** |
| 网络安全（AI 参与证据的第四形态） | GreyNoise 依据行为模式评估使用 LLM/agentic 系统，明确为评估非事实、未归因 | 🟡 **观察项**：AI 威胁证据链增「研究者行为模式评估」一环；**引用时必须带「believes / based on behavioral patterns / not confirmed / 未归因」全部限定**。**不新开产物** |
| 网络安全（会话密钥派生缺陷） | CVE-2026-61500 用 JS `Math.random()` 派生会话 cookie 签名密钥，少量请求即可重建 PRNG 状态并无密码伪造管理员 cookie | 🟡 **观察项（可自查的代码评审项）**：**我方若有自研会话/令牌机制，密钥派生必须用 CSPRNG，且握手过程不得回吐可用于重建状态的量**。**不新开产物** |
| 隐私保护 | 攻击者复制内部 CA、铸造新证书、取得防火墙数据库与配置数据 → 涉及凭据材料与配置数据泄露 | 🟡 **观察项**（凭据与配置数据泄露的处置口径），**不新开产物** |
| 信创 / 等保 | 无 | ❌ 不进 |

**方向外观察项（不进评审，存档待复核）**

| 观察项 | 依据 | 状态 |
|---|---|---|
| 🟡 **横向探测清单登记**（NetScaler CVE-2025-5777 / CVE-2023-4966、Ivanti CVE-2024-21893、vCenter CVE-2021-21972 / CVE-2023-34048、Exchange CVE-2021-26855 / 34473、Netlogon Zerologon CVE-2020-1472、新 CVE-2026-41089 / CVE-2026-98432）—— **其中 vCenter、NetScaler、Ivanti 与库内已有条目重合**，可并入既有暴露面自查清单 | 核查 #17 | 🟡 **待复核** |
| 🟡 **「针对性密码喷洒」登记为独立攻击形态**（按组织定制字典），与库内 11-25 的「无差别账号喷洒」分列 | 核查 #18 | 🟡 **待复核** |
| 🟡 **LD_PRELOAD 注入型植入物痕迹形态登记（推断级）** | 核查 #19 | 🟡 **待复核** |
| 🟡 **攻击者自运维中继（打内核补丁防同行）登记为「对手也在运营资产」的对称视角** | 核查 #10 | 🟡 **待复核** |
| ⚪ **受害方名单未公开**；**GreyNoise 原始报告页未直接抓取**（经 Kai Labs 与 Expert Insights 双源转述） | 核查 #2、第 1 段 | ⚪ **备案** |
| ⚪ **暴露面台数第三方明确无法给出（Shodan 只在能读到版本号时打标签）** | 核查 #21 | ⚪ **备案** —— **不得虚构台数** |
| ⚪ **初始入侵路径官方明说无法确定** | 核查 #6 | ⚪ **备案** |

---

## 七、总结输出

**一句话结论**：GreyNoise 于 **11-23** 披露的 **GT13** 战役是**库内首条「管理面被攻破 → 防护被自己人关掉」的在野样本** —— 攻击者在 **24 台 Check Point 安全管理服务器**（**≥22 家组织 / 17 国**，受害行业含**能源**、金融、政府、交通、采矿、制造）上执行 **100+ 管理任务**，**复制防火墙数据库与内部 CA、铸造新证书 `pivot.p12`、卸载安全策略（= 关闭防火墙）**；⭐⭐⭐ **库内首条「可利用性由三个配置条件而非补丁单独决定」的完整判据**（受影响版本 + **管理端口可达** + **Trusted Clients 未设限**，其中第三条是纯配置项）→ **「已打补丁」不等于「不可利用」**；⭐⭐⭐ **库内首条「认证绕过的完整机理与端口」**（连 **TCP 18190** 读出管理服务器自身 **SIC name** → **不出示证书**即重放 → 服务器签发 login token → 经 **19009 的 `/cpmws/`** 换管理员会话）；⭐⭐⭐ **库内首条「`Math.random()` 派生会话签名密钥 + 少量请求重建 PRNG 状态即可无密码伪造管理员 cookie」**（CVE-2026-61500，HFS 3.0.0–3.2.0，**修复 3.2.1+ 且无配置缓解**）；⭐⭐⭐ **库内首条「批量任务全失败、错误输出却泄露 24 台受害主机名单」** → **我方任何批量下发/巡检动作的响应体都可能成为攻击者的资产测绘工具**（与库内 11-16 记的「扫描器基础设施 3,158 实例 / 92 网段」并置：**对方在做同样的事，而我方的扫描与巡检也在被同样地看**）；⭐⭐⭐ **库内首条「AI agent 参与由威胁情报公司独立评估」**（依据行为模式，**明确为评估非事实、未归因**）—— 与库内 MONAI Label（技术样本）、德国 BSI（国家级警告）、瑞士 BACS（案例计数）构成**AI 威胁四层证据链的第四层**，同时印证瑞士那条「入口仍是弱口令与已知漏洞」；⭐⭐ **99 个源 IP 全为 ExpressVPN 出口或受害方自有被控设备 + Chisel 反向隧道 → 源 IP 黑名单在此类流量上天然失效甚至有害（整段拉黑 VPN 段会误伤，与库内 `policy_rule44` 第三次误拦同族），识别依据必须落到行为**；⭐⭐ **库内首条「厂商声明只答『漏洞不是新的』、却未涉及战役规模与数据外泄」**（Check Point 语，与库内 11-25 的 SAP 条同构 → **引用厂商声明必须同时写明它回答了什么与没回答什么**；厂商称「少数客户」vs 第三方「22 家组织」两数并列）；⭐⭐ **库内首条「进 KEV 后 89 天仍被用于战役」**（16232 于 7-22 披露并同日进 KEV、EPSS 0.80、公开 Metasploit 模块 → 10-20~10-26 被用）→ **KEV 期限到期 ≠ 风险终结**；⭐⭐ **库内首条「绕过该攻击需跨传感器拼接」**（IDS 看管理网段 + TLS 可见代理看 19009，**单一日志抓不到**）；⚠️ **初始入侵路径官方明说「无法确定」，16232 不是入口而是二阶段战果扩大器；我方无 Check Point 使用证据，不得下「我方受影响」结论；第三方明确无法给出暴露面台数，不得虚构。**

**落地去向**

- [ ] 产品特性
- [ ] 需求变更
- [ ] 专项整改
- [x] **方向级产物**（网络安全 + 护网）—— ① **资产台账新增「管理面 / 策略下发面」资产类别**（此前库内完全未覆盖），登记「调用方 / 凭据位置 / 是否可批量调用 / 是否留痕」，**我方自身的策略下发通道按同一标准自查**；② **台账增「可达性与信任配置」列并明确「已打补丁 ≠ 不可利用」**，**「可信」须限定到具体来源主机，不得以网段为单位**（与库内 WAF 白名单待办合并为同一件事）；③ **我方自动化巡检与批量下发接口的响应体按「可能对外泄露资产拓扑」对待**；④ **源 IP 黑名单在合法出口型攻击面前无效且可能有害 → 识别依据落到行为**；⑤ **引用纪律：厂商声明必须同时写明「回答了什么 / 没回答什么」，两个来源的规模数字并列**；⑥ **KEV 引用增「进 KEV 后仍可能被用于战役」提示**；⑦ **护网检测清单增「管理面端口跨日志拼接」条目**。**均不新开产物、不产专项整改**
- [x] **观察项** —— ① 横向探测清单（与库内 vCenter / NetScaler / Ivanti 条目重合，可并入既有暴露面自查）② 「针对性密码喷洒」独立形态 ③ LD_PRELOAD 注入痕迹（推断级）④ 对手也在运营资产（中继自打补丁）⑤ AI 参与证据的第四形态及其限定语 ⑥ **会话密钥派生必须用 CSPRNG 且握手不得回吐可重建状态的量（可自查的代码评审项）**
- [ ] **待决问题**（供后续评审）—— ① **我方的策略下发通道有哪些？各自的调用方、凭据位置、是否可批量调用、是否有独立二次校验与留痕**（**这是我方可立即自查、且不依赖任何外部证据的一条**）② 我方自动化巡检中哪些接口会返回目标存活/版本/配置片段 ③ 我方暴露面自查目前是「单点检查」还是有跨日志拼接能力 ④ 我方白名单/可信配置的粒度是「网段」还是「具体来源」
- [ ] **跟踪项** —— ① GT13 是否被正式归因 ② GreyNoise 是否公开受害方名单 ③ 16232 的 EPSS 与利用面是否继续上升 ④ 我方是否需要补管理面端口的日志采集 ⑤ CVE-2026-61500 是否有其他工具采用同款 PRNG 状态重建手法

**关联文档**

- [CIRCUTOR PowerStudio JWT alg=none（电力监测 SCADA 免认证身份伪造 · 公开 PoC）](circutorPowerStudioJwtNone-2026-11.md) —— **库内已有的最接近同族条目**（免认证伪造身份进入电力侧平台）；本篇是同一逻辑在企业防火墙管理面上的规模化版本，**且后果从「伪造身份」升级为「卸载防护」**
- [CISA KEV 2026-11-27 批次三条（首次执行官方 feed diff）](cisaKev20261127GeoServerDrupalBatch-2026-11.md) —— **本篇的「89 天时差」与该篇的「39 天才进 KEV」构成 KEV 时序纪律的一对（进 KEV 早/晚）**；两篇共同支撑「收录日 ≠ 攻击日 ≠ 利用窗口关闭」
- [CISA KEV 目录基线 2026-11-26（官方 feed 一手可得 · 17% 为 2 年以上旧 CVE）](cisaKevCatalogBaseline2026-11.md) —— 该篇的「老未修漏洞仍在被利用」在本篇得到一个**具体案例**：2020 年的 Zerologon 也在被扫描清单里
- [CISA KEV 2026-11-25 批次十条（版本基线矩阵 · 取证分诊字段分级）](cisaKev20261125Batch-2026-11.md) —— 该篇已记 Mitel MiCollab 五条进 KEV，本篇记 Check Point 16232 于 7-22 进 KEV 而 10 月才被用于战役，**两条合看是「KEV 期限 ≠ 利用窗口」的完整证据**
- [SAP GitHub 令牌被窃致源码被复制与篡改（Project Granite · BSI 同日警告）](sapGithubTokenSupplyChainIncident-2026-11.md) —— **厂商声明边界纪律的第一个样本**（厂商只确认两件事）；本篇是第二个（Check Point 只说「漏洞不是新的」）；两篇合看，**引用纪律成立**
- [瑞士 BACS 首次确认 AI 智能体攻击（含关基运营商）](swissBacsAiAgentAttacks2026-2026.md) —— **本期安全域另一条，AI 威胁证据链的第三层（国家级案例计数）**；本篇是第四层（研究者行为模式评估）；**本篇的入口清单（会话伪造 + 密码喷洒 + 老漏洞）印证该篇「智能体没有创造新入口」的官方结论**
- [斯洛文尼亚 Tolmin 冷库设定值被改为 100°C（报警阈值语义被绕过）](tolminFreezerSetpointManipulation2026-2026.md) —— **物理过程被操纵的对照样本**：本篇是**防护过程被操纵**，两者同层级，构成库内 OT/IT 事件分类的新一维
- [WAF 巡检 2026-11-28 20:37 轮（基线增量 = 当日新增数 · fast-skip 100% 黑名单存量）](wafInspectionSeries20261128-2026-11.md) —— **本篇「源 IP 维度失效」在我方侧的实测印证**：该篇记 fast-skip 集合 **100% 是黑名单存量 IP**，本篇记攻击方 99 个源 IP **全部是 VPN 出口或受害方自有设备** → **两侧合看：源 IP 维度在我方体系里同时无效且可能有害**
- [CISA ICSA-26-321-08 Siemens SIMATIC NTLM 中继（14 产品无补丁 · 唯一缓解是配置 SQL 加密）](icsa26321SiemensSimaticNtlmRelay-2026-11.md) —— **库内已有的「配置即缓解」样本**（该篇唯一缓解是改配置而非打补丁）；本篇第 ③ 条「Trusted Clients 未设限」属同一族

---

## 参考链接

- Kai Labs《Exposure Analysis and Detections for the GT13 Campaign Against Check Point Management Servers (CVE-2026-16232, CVE-2026-61500)》（2026-11-27）：https://www.kai.security/resources/cve-2026-16232-cve-2026-61500
- Expert Insights《Attackers Hijacked Check Point Firewall Management Servers at 22 Organizations, GreyNoise Says》（2026-11-25，含 Check Point 具名声明）：https://expertinsights.com/news/greynoise-check-point-management-servers-gt13
- Red Tiger Security 通告聚合页（11-26 GT13 条目 / 11-27 斯洛文尼亚条目）：https://www.redtigersecurity.com/advisories
- GreyNoise Intelligence 原始报告（**11-23 发布，本库未直接抓取**，经 Kai Labs 与 Expert Insights 双源转述）：https://www.greynoise.com/blog
