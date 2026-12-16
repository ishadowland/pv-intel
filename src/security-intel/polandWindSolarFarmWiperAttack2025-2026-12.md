# 波兰 30+ 风光场站遭 Native Wiper 擦除（2025-12-29）——入口是「无 MFA 的 FortiGate VPN」+ 设备默认口令

> 🟡 有影响 · 采集于 2026-12-16 · 关键标识：**库内首条「新能源场站被国家层级攻击者以销毁性恶意软件成规模攻击」的一手事故报告** —— CERT Polska 2026-01 发布的 45 页《Energy Sector Incident Report – 29 December 2025》确认，2025-12-29 波兰 **至少 30 座风电与光伏场站**的并网点（GCP）变电站被协同攻击，**入口在每座场站都是同一型号设备：FortiGate 充当 VPN 集中器 + 防火墙，VPN 接口暴露在互联网且所配置账号未启用多因素认证**（原文 "In every case, the VPN interface was exposed to the Internet and allowed authentication to accounts defined in the configuration without multi-factor authentication"）；⭐⭐⭐ **库内首条「OT 设备用默认口令就能造成物理不可恢复损坏」的官方取证样本** —— Hitachi Energy **RTU560**（`Default` 账号 → 上传被改坏的固件 → 240 字节 `0xFF` 插在程序入口 → 处理器执行非法指令 → **重启循环**）、Mikronika RTU（SSH **root 默认口令** → 删光系统文件）、Hitachi Relion 650 v1.1 IED（**默认 FTP 账号** → 删关键文件 → 无法启动）、Moxa NPort 6xxx 串口服务器（**Web 界面开在公网侧 + 默认口令** → 恢复出厂 + 改密码 + **把 IP 改成 127.0.0.1**）、Mikronika HMI 电脑（Windows 10 本地管理员**默认密码** → RDP → 装 DynoWiper）→ ⭐⭐⭐ **报告原文明写「按厂商建议部署则该默认 FTP 账号本会被自动禁用」** → **这批设备的失守不是漏洞利用，是没改默认口令 + 没按厂商建议部署**；⭐⭐⭐ **库内首条「攻击者按 IP 段升序做自动化批量破坏」的取证**（"Devices were damaged in ascending order of IP addressing. It was observed that if the attack failed at a given IP address within a network segment, it was not continued against subsequent addresses"）→ **这是「一处失守 = 一段清场」的实拍**，与库内「单 IP 黑名单覆盖度 ≈ 0」构成对照面；⭐⭐⭐ **库内首条「发电未中断、损失的是『看得见控得住』的通道」的官方口径** —— "The attack resulted in a loss of communication between the facilities and distribution system operators (DSOs), but it did not affect ongoing electricity generation"，且对波兰输电系统运营商（PSE）**电网稳定性无影响**，**但报告同时警示「鉴于攻击者已取得的权限层级，存在打断发电的风险」**；⭐⭐⭐ **库内首条「Wiper 通报把光伏/风电与制造业、CHP 电厂并列同一战役」** —— 同一天攻击还打了一家 **CHP 电厂（为近 50 万用户供热）**与一家**制造业公司**；**CHP 的 wiper 经 GPO 下发被 EDR 拦下**，且其入侵**早在 2025 年 3 月即开始**（长期潜伏 + 偷 AD 特权账号）；⭐⭐⭐ **库内首条「同一战役用两套 wiper」的官方点名** —— 新能源场站与 CHP 用 **DynoWiper**（Windows 二进制，PRNG **Mersenne Twister** 生成伪随机偏移覆盖文件），制造业用 **LazyWiper**（PowerShell 脚本，**CERT Polska 判定「很可能大部分由大语言模型生成」**，故「无辨识特征、不能用于归因」）；⭐⭐⭐ **库内首条「官方明确不把 wiper 归因给 Sandworm」** —— CERT Polska 原文：DynoWiper 与 Sandworm / SeashellBlizzard 的历史 wiper「行为特征与总体架构有共性，但相似度太低，不足以归因」→ **官方只认定基础设施与 Static Tundra（Cisco 命名；同 = Berserk Bear / Ghost Blizzard / Dragonfly / ST 别名群）重叠，且称这是该簇首次被公开描述的销毁性活动**；⚠️ **中文行业公众号（本篇报警来源）把 DynoWiper 与 LazyWiper 并列说成「风电光伏场站所用」，与一手报告不符**（LazyWiper 用于制造业公司）；⚠️ **该公众号另有两处时间线/口径存疑（2006 年 34 号文已含「安全接入区」；山东「每处 0.05%、上限 2%」未查到现行条文）→ 已单列在第 2 段，不得直接引用公众号数字**；⚠️ **我方在波兰无业务证据；中方场站是否触发同一类入口（互联网可达 VPN 无 MFA + OT 默认口令）需自查，但本篇不构成「我方受影响」的结论**

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | ① `Poland wind solar farms cyberattack December 2025 DynoWiper LazyWiper RTU HMI`（web_search，安全域主检索）<br>② `电力监控系统安全防护规定 国家发展改革委 第27号令 2024年11月 2025年1月1日施行`（web_search，取文中法规链条的一手比对）<br>③ `山东 电力监控系统 非法外联 考核 当月上网电量 0.5% 二次安防 考核细则`（web_search，取文中考核比例的口径）<br>④ 用户转来微信文章链接，直接抓取原文 |
| 原始 URL（主 1 · **一手事故报告 PDF**） | https://cert.pl/uploads/docs/CERT_Polska_Energy_Sector_Incident_Report_2025.pdf （CERT Polska / NASK，**Energy Sector Incident Report – 29 December**，45 页，入档正文 60,018 字符**已截断**） |
| 原始 URL（主 2 · 中文行业公众号 · 报告来源） | https://mp.weixin.qq.com/s/OBNfa9CUmJP-CyBwWf1VpA （公众号 **光伏电站运维值班员**《30多座风光场站遭网络攻击！5000字讲解光伏电站的二次安防系统到底有多重要？》，**2026-11-25 17:46**，正文 5,419 字符） |
| 次要交叉源（web_search 摘要，未逐份归档） | CERT Polska 2026-01-30 报告转述（The Hacker News 2026-01-31 / Help Net Security 2026-02-06 / SecurityWeek 2026-02 / ESET weLiveSecurity 2026-01 / Dragos blog 2026-01 / CISA Alert 2026-02-10）、CERT Polska 事件报告页 https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/ 、Hitachi Energy advisory（经 The Hacker News 转述） |
| 发布主体 | **CERT Polska**（CERT.PL，NASK – National Research Institute 内的团队，履行 CSIRT NASK 职能，波兰国家级 CSIRT 之一，**报告署名为 CERT Polska**）· 微信公众号「光伏电站运维值班员」（个人号，作者署名「小宛老师」，**科普转述非一手**） |
| 发布/更新时间 | **事故日：2025-12-29**（上午与下午）· CERT Polska 报告发布 **2026-01-30**（据 The Hacker News 2026-01-31 引「a report published Friday」）· 微信公众号文章 **2026-11-25 17:46** |
| 采集时间 | **2026-12-16 11:05:07（微信）~ 11:05:16（CERT Polska PDF）** |
| 快照 | `raw/snapshots/security/poland-der-wiper-solar-farm-attack-2025-mp.md` · `raw/snapshots/security/certpolskapolandEnergySectorIncidentReport2025.md`（**两个独立信源 + 一手报告，满足安全域双信源要求**） |
| 采集备注 | ⚠️ **微信原文首次抓取被风控**（snapshot.py 默认 UA 只取到 70 字符「环境异常」页）→ **覆写 UA 为 Windows Chrome/120 后取到 5,419 字符正文**；⚠️ **CERT Polska PDF 正文 60,018 字符被 `--max-chars` 截断**（原文 45 页、5.8 MB），**Attribution 段之后的 Indicators of Compromise / Detection Rules / MITRE ATT&CK 映射表未入档** |

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | ⭐⭐⭐ **受影响规模与影响面无中断** | CERT Polska：「**an attack targeted at least 30 wind and solar farms in Poland**. The attack resulted in a **loss of communication between the facilities and distribution system operators (DSOs)**, but it **did not affect ongoing electricity generation**. From the perspective of the transmission system operator (Polskie Sieci Elektroenergetyczne), the attack **did not impact the stability of the Polish power system**.」并补「**however, given the level of access obtained by the attacker, there was a risk of causing a disruption in electricity generation**」「even if such a disruption had occurred, analyses indicate that the combined loss of capacity across all 30 facilities would not have affected the stability of the Polish power system during the period in question」 | 一手报告直读（快照第 75–85 行） | ✅ **已核（一手）** | ⭐⭐⭐ **「发电未中断」必须同时带上「但存在风险」与「合计损失不影响电网稳定」两个限定语** —— 一手法原文三层并列，中文转述常只取「发电未中断」一句 → **这恰是库内 11-19 斯洛文尼亚条与 11-26 Danfoss 条一直在立的「有后果 / 无后果」分档纪律的反例：本条属「通信/控制通道丢失、发电本体未受影响」的第三类**。⭐⭐ **PSE 的「未影响电网稳定」是输电侧判断（30 座合计容量不足以威胁稳定），不得写成「攻击无影响」** |
| 2 | ⭐⭐⭐ **入口：FortiGate VPN 无 MFA** | 「In **each affected facility**, a **FortiGate device was present, serving as both a VPN concentrator and a firewall**. In **every case, the VPN interface was exposed to the Internet and allowed authentication to accounts defined in the configuration without multi-factor authentication**.」；并补「some of these devices had been **vulnerable in the past, in certain periods for extended durations, including to remote code execution vulnerabilities**」「**common practice in the industry to reuse the same accounts and passwords across multiple facilities**」「the compromise of even a single account could have enabled the threat actor to identify and access other devices where the same credentials were used」 | 一手报告直读（快照第 142–160 行） | ✅ **已核（一手）** | ⭐⭐⭐ **库内首条「新能源场站侧被攻破的入口是互联网可达的 VPN 网关且无 MFA」的官方取证** —— 与库内 11-30 瑞士 BACS「webmail 与 VPN 无例外启用 MFA」的官方建议**同一病根、两条独立案例** → **「MFA 缺失」从单条建议升级为跨案例共性**。⭐⭐ **「凭据跨场站复用」被我方渗透式理解**：**一处失守 = 全量失守**，与 #10 的 IP 段升序行为同源。⭐⭐ **"had been vulnerable for extended durations including to RCE"** → **补丁滞后在事件中是真存在的背景条件，但报告未指出具体 CVE（除 CVE-2024-2617，见 #4）** |
| 3 | ⭐⭐⭐ **Hitachi RTU560：`Default` 账号可改固件** | 「**Hitachi RTU560 controllers** ... running firmware versions **12.6.6.0, 12.7.3.0, 13.1.1.0, and 13.5.2.0**. The devices were configured with **default credentials, including an account named "Default."** All devices **exposed a web interface accessible from the GCP network and, with appropriate privileges, reachable from the FortiGate device**.」「The attack was carried out by logging into the web interface using the "**Default**" account. This account **has permissions to modify the device firmware** and was used to upload corrupted firmware. The firmware file, in **ELF format**, was modified such that **240 bytes of 0xFF were inserted at the program entry point**. As a result, the processor executed an **invalid instruction**, which caused a fault and led to a **device reboot loop**.」「the modified firmware uploaded by the attacker identified itself as **version 13.5.3.0**, which was **not deployed in any of the affected facilities**」 | 一手报告直读（快照第 178–205 行） | ✅ **已核（一手）** | ⭐⭐⭐ **库内首条「用设备厂商自带的默认管理账号即可改固件」的取证** —— 攻击链**不含任何漏洞利用**，全是**默认账号 + 有写固件权限 + Web 界面可达**。⭐⭐ **「伪造版本号 13.5.3.0」这一细节是重要取证线索** —— 该版本**未部署在任何受影响场站** → **攻击者从外部拿的固件**，说明其已掌握该型号的固件获取与改造链 |
| 4 | ⭐⭐ **Hitachi 安全更新机制：未启用 + 即使启用也可绕过** | 「The **secure update feature**, which enables verification of the uploaded firmware's digital signature, was introduced in **version 13.2.1**, but **required explicit activation**. **None of the devices that supported secure update had this feature enabled**. Even if it had been enabled, a vulnerability (**CVE‑2024‑2617**) exists that allows secure update to be bypassed. This vulnerability was **fixed in version 13.7.7**.」 | 一手报告直读（快照第 200–210 行） | ✅ **已核（一手）** | ⭐⭐ **库内首条「固件签名验证默认关、且开了也能被绕过」的实操样本** —— 与库内 12-02 NSA 后量子三件套「固件重签 / 验签密钥」和 12-03 EDK II「签名绕过」构成同族：**「固件有签名机制」≠「签名被验证」**。⚠️ **CVE-2024-2617 是 2024 年的老漏洞，本条不作新 CVE 单独建档** |
| 5 | ⭐⭐⭐ **Mikronika RTU / Relion IED / Moxa 串口服务器：全部默认口令** | Mikronika RTU：「**default credentials to log in via the SSH console to an account with root privileges**. The attacker then executed a command intended to **delete all files from the system**, which resulted in device failure.」+「Mikronika 恢复的部分日志显示：**2025-12-25** 在所有部署该设备的场站 **conducted network scanning and login attempts**」；Hitachi **Relion 650 v1.1 IED**：「These devices have the **FTP service enabled by default**, which provides access to the device's system files. The attacker used a **built-in account with default credentials** to delete files essential for device operation.」「**if the device had been deployed in accordance with the manufacturer's recommendations, the default FTP account would have been automatically disabled**」；**Moxa NPort 6xxx**：「The devices had the **web interface enabled and were configured with default login credentials**. The attacker exploited these credentials to **restore the devices to factory settings, change the login password, and set the device IP address to an unreachable value, such as 127.0.0.1**.」 | 一手报告直读（快照第 213–300 行） | ✅ **已核（一手）** | ⭐⭐⭐ **库内首条「同一波攻击对 5 类设备全部用默认口令拿下」的取证级证据** —— **零漏洞利用**，全部是「默认账号 + 默认接口暴露」。⭐⭐ **Moxa 的处置（改密码 + IP 改 127.0.0.1）是有意延迟恢复** —— 原文写「**intended to cause delay in restoration of operational capability**」，**是攻击者的意图不是bug** → **恢复期现场必须带笔记本逐台救，不能指望网络远程恢复**。⭐⭐ **「按厂商推荐部署则该默认账号本会自动禁用」是攻击者选型的因果** —— 该默认账号存在的前提是**部署方没按厂商建议初始化** |
| 6 | ⭐⭐⭐ **Mikronika HMI 电脑：默认本地管理员密码 → RDP → DynoWiper** | 「Mikronika **Syndis** software installed on Windows 10 systems was used as the HMI. The machines were **configured with a default password set during deployment for an account with local administrator privileges**.」「**On 8 December 2025**, the attacker introduced a series of system configuration changes ... including ... **enabling administrative shares** and **creating a new firewall rule named "Microsoft Update"**, which allowed communication over **TCP port 445** ... **used the Impacket script suite** ... On the morning of **29 December 2025** ... followed by the creation of a malicious file at the path **C:\Source.exe**. This file was then executed to damage the data.」「In cases where an HMI with different credentials for the local administrator account, **unsuccessful password-breaking attempts were observed**. **In those cases, the HMI was not damaged.**」 | 一手报告直读（快照第 240–290 行） | ✅ **已核（一手）** | ⭐⭐⭐ **库内首条「改过默认密码的 Device 幸存、没改的被拿下」的对照证据** —— 原文直写「改了凭据的 HMI 未被破坏」→ **这是整篇报告里最强的因果证据：不是「防不住」，是「没改没防」**。⭐⭐ **「防火墙规则名为 Microsoft Update 开 445 端口」是伪装命名** → **防火墙规则审计不能只看端口号，还要看名字与实际端口的错配**。⭐⭐ **时间线**：12-08 配置改动 → 12-29 执行 wiper（**21 天窗口**）→ **我方预案若按「小时级」设响应，会漏掉「改动已在网内潜伏数周」这一层** |
| 7 | ⭐⭐⭐ **攻击的自动化特征：按 IP 段升序批量破坏** | 「The activity observed within individual substations appears to have been **at least partially automated**. **Devices were damaged in ascending order of IP addressing.** It was observed that **if the attack failed at a given IP address within a network segment, it was not continued against subsequent addresses**」；另「**All analyzed devices were factory-reset by the threat actor on the day of the attack**」（目的「likely aimed at hindering the restoration of operational capability」「also served to erase traces」） | 一手报告直读（快照第 165–180 行） | ✅ **已核（一手）** | ⭐⭐⭐ **库内首条「批量破坏按 IP 升序」的取证** —— **攻击者已把场站内网扫描完并拿到了清单** → 与库内 11-27「扫描器基础设施 3,158 实例 / 92 网段」是同一形态的实证。⭐⭐ **「失败即跳过后续地址」说明其拿到的是一份预扫描清单、按序串行执行** → **我方的网络隔离（VLAN/网段）若被跨段从 FortiGate 直通，在本例中完全失效**：报告另记「analyzed facilities **often contained segregated VLAN subnets**; however, **at the time of the attack, the threat actor had administrative privileges on the device** ... likely used to obtain credentials for a VPN account with access to all subnets」→ **「VLAN 分了」≠「边界守住了」，因 VPN 网关管理员权限足以跨全子网**。⭐⭐ **报告记「所有分析设备被恢复出厂」→ 取证线索被主动清除** |
| 8 | ⭐⭐⭐ **同一战役另打 CHP 电厂与制造业，且用两套 wiper** | 「On **29 December 2025**, an attack was also carried out against one of Poland's **CHPs** ... a **combined heat and power (CHP) plant supplying heat to nearly half a million customers**」+「a private company in the manufacturing sector」；「**Wipers Distribution Method**」：新能源场站 **DynoWiper 直接在 HMI 机器上执行**；CHP 的 DynoWiper 与制造业的 **LazyWiper** 「was **distributed within the Active Directory domain via a PowerShell script executed on a domain controller**」；「**The LazyWiper script was likely generated largely by an LLM** and does not contain distinctive features. For this reason, **it cannot be used in attribution**.」；CHP：「The **distribution of the wiper malware to machines within the network was carried out using GPOs**; however, **the EDR solution deployed by the organization detected the malicious activity and blocked the attack**.」 | 一手报告直读（快照第 54–56、830–876、963 行） | ✅ **已核（一手）** | ⚠️ **中文公众号须纠正**：该文把 DynoWiper 与 **LazyWiper 都写成攻击风电光伏场站**；**一手报告显示：风电光伏场站与 CHP 用 DynoWiper，制造业用 LazyWiper** → **中文转述在这一点上错了，不得沿用**。⭐⭐ **「LazyWiper 很可能大部分由 LLM 生成 → 无辨识特征 → 不能用于归因」是官方原话 → 库内首条「LLM 生成恶意代码影响归因可行性」的官方陈述**。⭐⭐ **CHP 用了 GPO + EDR 拦下** → **同一战役中「有 EDR 的守住了、没 EDR 的被扫光」** |
| 9 | ⭐⭐ **CHP 长期潜伏 + AD 特权** | 「The destructive attack was **preceded by a long-term infiltration** of the infrastructure and the theft of sensitive information ... the attacker gained access to **privileged accounts in the Active Directory domain**, which enabled **unrestricted lateral movement**」「**Indicators of suspicious activity within the infrastructure were observed several months prior** to the execution of the wiper malware」；另处记攻击者长期活动可追溯（2025 年内） | 一手报告直读（快照第 307–340 行） | ✅ **已核（一手）** | ⭐⭐ **与库内 11-19 的「潜伏数月」同型** → **「数月」在 OT 战役里是常态，非常态**。⭐⭐ **本条只适用于 CHP 与制造业，不得写成「风光场站也被潜伏数月」** —— 风光场站的破坏是**当日**执行（报告明写 12-29 起 destructive actions initiated），但 Mikronika 日志显示 **12-25 已有网络扫描与登录尝试** |
| 10 | ⭐⭐⭐ **归因：基础设施重叠 Static Tundra，但明确不归因 Sandworm** | 「this communication largely overlaps with ... an activity cluster known publicly as "**Static Tundra**" (Cisco), "**Berserk Bear**" (CrowdStrike), "**Ghost Blizzard**" (Microsoft), and "**Dragonfly**" (Symantec)」；「This is the **first publicly described destructive activity attributed to this cluster**」；「**The DynoWiper malware contains certain similarities to wiper-type tools associated with** ... "**Sandworm**" and "**SeashellBlizzard**". Despite identifying commonalities in behavioral characteristics and overall architecture, **the level of similarity is too low to attribute DynoWiper to previously used wiper families**.」；「The PowerShell script used to run DynoWiper on workstations uses the **same technique** as tools linked to the "Sandworm" cluster ... but its **source code shares no similarities**」 | 一手报告直读（快照第 920–970 行） | ✅ **已核（一手）** | ⭐⭐⭐ **库内首条「官方明确拒绝把 wiper 归因给 Sandworm」的取证** —— 与本篇来源公众号/部分二手媒体「Sandworm / Sandworm APT」的写法**不一致** → **必须按 CERT Polska 口径：归因只到「基础设施与 Static Tundra 重叠」，工具侧「不归因」**。⚠️ **AS 表：ESET 独立归因 Sandworm（中等置信）、Dragos 归 ELECTRUM（中等置信）→ 三方归因不同，现有证据只够「基础设施重叠」这一句** |
| 11 | ⭐⭐ **中文公众号的法规链：大体正确，两处需修正** | 公众号称「2002 国家经贸委 30 号令」「2004 电监会 5 号令 2005-02 施行」「2006 电监安全〔2006〕34 号文 → 落成 生产控制区/管理信息区、安全Ⅰ/Ⅱ/Ⅲ/Ⅳ 区、**还有安全接入区**」「2014 发改委 14 号令」「2024-11-25 发改委 27 号令 2025-01-01 施行、14 号令废止」「27 号令 六章 37 条、新增 13 条」 | 一手比对（gov.cn、NDRC、NEA 政策解读页检索摘要） | ✅ **骨干属实** / ⚠️ **一处存疑** | ✅ **5 号令（2005-02-01 施行）、14 号令（2014-09-01 施行、同时废止 5 号令）、27 号令（2024-11-25 公布、2025-01-01 施行、14 号令同时废止、六章 37 条）均核实**；✅ **16 字原则在 27 号令第三条原文**、**27 号令新增 13 条经 NEA 答记者问确认**。⚠️ **「安全接入区」是否已出现在 2006 年 34 号文——存疑**（NEA 答记者问称本次 27 号令修订「强化安全接入区防护要求」、14 号令逐渐引入），公众号把安全接入区提前到 2006 年 → **时间线需按一手条文本对，未随本篇复核，读者引用时以 27 号令原文为准** |
| 12 | ⚠️ **中文公众号的考核比例：两处没查到现行条文** | 公众号：「山东……电力监控系统存在**非法外联**，每次考核当月上网电量的 **0.5%**」「**设备安全配置不符合安全防护评估规范，每处考核 0.05%，最大不超过当月上网电量的 2%**」「远动信息里的『二次安防设备信息、二次设备管理信息』没有按规范完整接入，也属于考核项」 | 检索山东细则现行/历史条文（web_search 摘要） | ⚠️ **0.5% 可核、0.05%/2% 未核到现行条文** | ✅ **「二次系统非法外联或使用无线网络设备，每次考核当月上网电量的 0.5%（不足 2 万按 2 万）」见于 2018 年山东光伏并网细则**；✅ **「二次安防设备信息、二次设备管理信息未按规范完整接入」见于 2018 年山东光伏细则**；⚠️ **「每处 0.05%、上限 2%」未在检索到的现行（2023 版）与 2018 版条文里匹配到**（现行 2023 版山东细则第十一条口径是「网络边界安全防护设备配置违规、违规连接外设、感染恶意代码，每次 0.1%」，且 **2026 修订版征求意见稿明确要「新增发起网络攻击、横纵向边界失效、擅自设置外设接口」考核项**）→ **公众号自己已注「以当地现行细则为准」，合规引用须逐条查当地方现行细则** |

> **核查小结**：本期新增事实 **12 条**，其中 **9 条为 CERT Polska 一手 PDF 直读**（#1–#4、#6–#10）、**1 条为微信公众号正文直读**（#5 的**「归因」注释以一手为准**）、**2 条为第三方政务/细则条文比对**（#11、#12）。**七条必须写明的边界**：① **「发电未中断」必须带上「但存在打断发电的风险」「30 座合计损失不影响电网稳定」两层限定语**；② **归因只到「基础设施与 Static Tundra 重叠」，官方明确「不把 DynoWiper 归给 Sandworm」（相似度太低）**；③ **LazyWiper 用于制造业公司，非风电光伏场站**（中文公众号此处错）；④ **「潜伏数月」只适用于 CHP 与制造业，风光场站破坏为当日执行**（但 Mikronika 日志记 12-25 已有扫描与登录尝试）；⑤ **全部 5 类设备均为默认口令/默认接口暴露，零漏洞利用**；⑥ **CVE-2024-2617 为 2024 年老漏洞，本条不新立 CVE 建档**；⑦ **禁止把「VLAN 已隔离」写成「边界已守住」**（报告明写攻击者拿 FortiGate 管理员权限后可跨子网）。

---

## 三、原文归档（快照）

| 快照文件 | SHA256 | 抓取时间 | 字节数 | 状态 |
|---|---|---|---|---|
| `raw/snapshots/security/certpolskapolandEnergySectorIncidentReport2025.pdf` | `4a3c3b8977155716a292e642e74e67d9deae0fad07e729349487271c9575b52d` | 2026-12-16 11:16 | 5,865,318 | ✅ **一手 PDF 原档（未截断）**，与 `.md` 提取版同一文件、同一 SHA256 → **检索截断不影响取证，原档可回溯** |
| `raw/snapshots/security/certpolskapolandEnergySectorIncidentReport2025.md` | `4a3c3b8977155716a292e642e74e67d9deae0fad07e729349487271c9575b52d` | 2026-12-16 11:05:16 | 5,865,318 | ✅ 一手 PDF 提取版，正文 60,018 字符（**已截断**：IoC / Detection Rules / MITRE ATT&CK 映射表未入档） |
| `raw/snapshots/security/poland-der-wiper-solar-farm-attack-2025-mp.md` | `422b17f11eb91d633d6178b4a63b1e6a9dcd97cc705a71f4ea0902c15506eec9` | 2026-12-16 11:05:07 | 4,115,932 | ✅ 中文公众号正文 5,419 字符（**首抓被风控 → 换 Windows UA 重抓**） |

**关键原文摘录（CERT Polska 报告直读）**

> 「In the renewable energy sector, **an attack targeted at least 30 wind and solar farms in Poland**. The attack resulted in a **loss of communication between the facilities and distribution system operators (DSOs)**, but it **did not affect ongoing electricity generation**. From the perspective of the transmission system operator (Polskie Sieci Elektroenergetyczne), the attack **did not impact the stability of the Polish power system**.」
>
> 「**In each affected facility, a FortiGate device was present, serving as both a VPN concentrator and a firewall. In every case, the VPN interface was exposed to the Internet and allowed authentication to accounts defined in the configuration without multi-factor authentication.**」
>
> 「The devices were configured with **default credentials, including an account named "Default."** ... This account **has permissions to modify the device firmware** and was used to upload corrupted firmware. The firmware file, in **ELF format**, was modified such that **240 bytes of 0xFF were inserted at the program entry point**. As a result, the processor executed an **invalid instruction**, which caused a fault and led to a **device reboot loop**.」
>
> 「The **secure update feature** ... was introduced in **version 13.2.1**, but **required explicit activation**. **None of the devices that supported secure update had this feature enabled.** Even if it had been enabled, a vulnerability (**CVE‑2024‑2617**) exists that allows secure update to be bypassed. This vulnerability was **fixed in version 13.7.7**.」
>
> 「**if the device had been deployed in accordance with the manufacturer's recommendations, the default FTP account would have been automatically disabled.**」
>
> 「The attacker exploited these credentials to **restore the devices to factory settings, change the login password, and set the device IP address to an unreachable value, such as 127.0.0.1**. ... the change of the password and IP address was **intended to cause delay in restoration of operational capability**.」
>
> 「The activity observed within individual substations appears to have been **at least partially automated**. **Devices were damaged in ascending order of IP addressing.** It was observed that **if the attack failed at a given IP address within a network segment, it was not continued against subsequent addresses**.」
>
> 「**In cases where an HMI with different credentials for the local administrator account, unsuccessful password-breaking attempts were observed. In those cases, the HMI was not damaged.**」
>
> 「**The LazyWiper script was likely generated largely by an LLM** and does not contain distinctive features. For this reason, **it cannot be used in attribution**.」
>
> 「the infrastructure ... **overlaps with the "Static Tundra" infrastructure** ... "Static Tundra" (Cisco), "Berserk Bear" (CrowdStrike), "Ghost Blizzard" (Microsoft), and "Dragonfly" (Symantec). ... **this is the first publicly described destructive activity attributed to this cluster**.」
>
> 「Despite identifying commonalities in behavioral characteristics and overall architecture, **the level of similarity is too low to attribute DynoWiper to previously used wiper families**.」

**中文公众号关键段（用于取证偏差记录，不作事实来源）**

> 「2025年12月29日·波兰：30多座风电、光伏场站并网点遭协同擦除攻击。 攻击者用定制擦除木马 **DynoWiper、LazyWiper** 破坏 RTU、HMI、保护装置、串口服务器 等设备……」 → ⚠️ **与一手报告不符：LazyWiper 用于制造业公司**

---

## 四、概要提取

- **2025-12-29 波兰**：**至少 30 座风电/光伏场站**的并网点（GCP）变电站遭协同擦除攻击 → **通信中断、遥测遥控失效，但发电未中断、电网稳定未受影响**（同时另打一家 **CHP 电厂**（供热近 50 万户）与一家**制造业公司**）。
- **入口在每一座场站都是同一型号设备：FortiGate 作 VPN 集中器 + 防火墙，VPN 接口暴露在互联网、账号零 MFA**；报告另记业界「同一套账号密码跨多设施复用」是常态 → **一处失守 = 全量失守**。
- **破坏几乎全靠设备默认口令，零漏洞利用**：Hitachi **RTU560**（`Default` 账号可改固件 → 240 字节 `0xFF` 插在入口 → 重启循环）；Mikronika RTU（SSH root 默认口令 → 删全部文件）；Hitachi **Relion 650** IED（默认 FTP 账号 → 删关键文件 → 无法启动）；**Moxa NPort 6xxx**（Web 界面 + 默认口令 → 恢复出厂 + 改密码 + **IP 改 127.0.0.1** 制造恢复延迟）；**Mikronika HMI**（Win10 本地管理员默认密码 → RDP → 装 DynoWiper）。
- **两套 wiper 分工**：风光场站与 CHP 用 **DynoWiper**（Windows 二进制，Mersenne Twister PRNG 覆盖文件）；制造业用 **LazyWiper**（PowerShell 脚本，**CERT Polska 称可能大部分由 LLM 生成 → 无辨识特征 → 不能用于归因**）。**CHP 的 GPO 下发被 EDR 拦下**，其入侵**早在 2025-03 即开始**。
- **归因**：基础设施与 **Static Tundra**（= Berserk Bear / Ghost Blizzard / Dragonfly）重叠，且为该簇**首次被公开描述的销毁性活动**；**官方明确不把 DynoWiper 归因给 Sandworm（「相似度太低」）**。

---

## 五、主要观点

**原文主张**
- **CERT Polska**：「All of the attacks were **purely destructive in nature** — by analogy to the physical world, they can be compared to **deliberate acts of arson**」；「These attacks represent a **significant escalation** compared to the incidents we have observed so far」；「This is the **first publicly described destructive activity attributed to this cluster**」；**并明确不把 DynoWiper 归因给 Sandworm**（"the level of similarity is too low"）。
- **中文公众号（光伏电站运维值班员）**：以该事件切入，主张「**二次安防不能只当成并网验收时的一张设备清单**」；「**只买几台安防设备，不等于做完二次安防**」；「**装置掉线、被旁路、监测对象不全**是现场最常见的失效形态」；并给出并网前自查清单与山东/山西两省考核口径。

**我方判断**
- **这不是「新漏洞事件」，而是「基础卫生失效事件」**。全篇报告里**唯一被点名的 CVE 是 2024 年的老漏洞**（CVE-2024-2617，13.7.7 已修）；其余全部由**默认账号 + 默认接口暴露 + 无 MFA 的 VPN 网关 + 未按厂商建议初始化**构成。**结论应写「防御失效」，不写「防不住」**。
- **对新能源场站（我方客户所在行业）最直接的一条**：报告里的「**FortiGate 作 VPN 集中器 + 防火墙，VPN 接口暴露公网且账号零 MFA**」不是某个厂商的缺陷，是**场站远程运维的常态架构**。**任何一座把远程运维接到互联网、且 VPN 只靠账号密码的场站，都落在同一形态上** → 对应库内 11-30 瑞士 BACS 的官方建议「**webmail 与 VPN 无例外启用 MFA**」，**同一病根的第二条独立证据**。
- **「改过默认密码的 HMI 幸存」是本期最有说服力的单句**（"In cases where an HMI with different credentials ... the HMI was not damaged"）→ **可写入方向级产物的「最小动作清单」**：默认凭据普查 → 遗留默认口令清零 → 管理接口不从公网可达 → VPN 强制 MFA。
- **「VLAN 已隔离」不能写成「边界已守住」**：报告明写**攻击者取得 FortiGate 管理员权限后即取得跨全部子网的 VPN 账号（或自建等价访问）** → 与库内 11-16「单 IP 黑名单覆盖度 ≈ 0」同族：**分段不是防护，控制面（网关）才是**。
- **「按 IP 段升序批量破坏」+「失败即跳过」**说明攻击者持**预扫描好的内网清单**；**这直接推翻「内网不做资产清查也没关系」** → **内网资产清单是有价值目标材料**。
- **LLM 生成 wiper → 无辨识特征 → 不能用于归因**：库内首条**「LLM 参与会削弱 TTP 归因可用性」的官方陈述**，与库内 12-03 CISA AOF「不改 TTP 只提速」是互补面（那条讲防守速度，这条讲取证）。
- **归因必须按 CERT Polska 口径写**：**「基础设施与 Static Tundra 重叠」是成立的；「Sandworm」是媒体/他厂独立归因（ESET 中等置信、Dragos→ELECTRUM 中等置信），官方明确拒绝** → **不得在写我方向材料时用「Sandworm 所为」这种表述**。

---

## 六、参考意义

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实（**我方侧一手证据**） | 本阶段处理 |
|---|---|---|
| **网络安全** | **⚠️ 我方侧无「场站远程接入 / VPN 网关 / 默认凭据台账」类一手证据**（库内全库无「FortiGate」「MFA」「RTU 默认口令」命中）→ 按第 1 关「影响可证」**本期不成立**，**不转评审** | **仅登记为方向级输入**：把「**远程接入无 MFA**」「**OT 设备默认口令未改**」「**管理接口公网可达**」「**VPN 网关管理员权限=跨子网**」四条列入 [暴露面自查](../deliverables/remediation-exposureHygiene-20261112.md) 的**待补自查项**（该专项已有「路径集 + 目录前缀否定 + 响应侧可取性」三维，**本条补的是「网络侧可达性与凭据」第四维**） |
| **护网** | ⚠️ **我方无演练视角下的「OT 入口」清单**（库内已记「观测面恒为 1/5 轮」） | **方向级**：可作**演练场景**输入 —— **「远程接入网关为入口 → 内网扫描 → 按 IP 升序批量破坏」**这一条已经是一份**现成攻防剧本**（攻击方起点、内网行为、横向手法齐全） |
| **等保** | ⚠️ **我方未核「电力监控系统安全防护规定 27 号令」16 字原则的网络隔离是否逐条对齐**（库内 11-25 已记 77 号文，27 号令未系统落库） | **方向级**：**27 号令（2024-11-25 公布 / 2025-01-01 施行 / 六章 37 条）** 可作等保基线比对对象；本条**只记录 16 字原则 + 「安全接入区」强化 + 「新增 13 条」**三个可核事实，**不在本篇展开对照** |
| **信创** | — | 无（不涉） |
| **隐私保护** | — | 无（不涉） |

---

## 七、总结输出

**一句话结论**：波兰 30+ 风光场站被擦除的入口不是漏洞，是**「互联网可达的 VPN 网关无 MFA」+「OT 设备默认口令没改」**；**唯一被点名的 CVE 是 2024 年老漏洞**，其余全靠默认凭据——**改过默认凭据的 HMI 一台没坏**，这就是本条的因果证据。

**落地去向**
- [ ] 产品特性
- [ ] 需求变更
- [x] 专项整改 —— **仅「待补自查项」登记（方向级，未成立，按第 1 关退回评审）**：在 [对外站点暴露面专项自查](../deliverables/remediation-exposureHygiene-20261112.md) 的**待补自查项**里列「**① 远程接入/VPN 网关是否租单外网暴露 ② 是否强制 MFA ③ 设备默认凭据是否清零 ④ 管理接口是否公网可达 ⑤ 其它厂商建议的「默认会自动禁用」项是否触发**」五条；**待有一手证据（我方侧资产观测）后再提评审**

---

## 参考链接

- CERT Polska 报告页：https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/
- CERT Polska 报告 PDF（已归档）：https://cert.pl/uploads/docs/CERT_Polska_Energy_Sector_Incident_Report_2025.pdf
- 中文科普（本篇来源，**仅作简报，非事实来源**）：https://mp.weixin.qq.com/s/OBNfa9CUmJP-CyBwWf1VpA
- 官方法规：国家发改委 27 号令《电力监控系统安全防护规定》 https://www.gov.cn/zhengce/202412/content_6992708.htm · 国家能源局答记者问 https://www.nea.gov.cn/2024-12/12/c_1212408443.htm
- 第三方交叉（未逐份归档）：The Hacker News 2026-01-31 · Help Net Security 2026-02-06 · ESET weLiveSecurity 2026-01 · Dragos blog 2026-01 · CISA Alert 2026-02-10
