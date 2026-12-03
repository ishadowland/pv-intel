# CISA 11-30 AOF 官方警报 + FBI Countershift 90 天战役 —— 库内首条「国家级 AI 攻击框架警报原文 + 国家级防御战役」双文档样本

> 🟡 有影响 · 采集于 2026-12-03 · 关键标识：**⭐⭐⭐ 库内首条「CISA 以 Alert 形式点名五个 agentic offensive framework（AOF）」的一手官方原文**（ARTEX / Cairn / PentAGI / HexStrike / Cyber Strike AI）**＋ FBI 同日启动 90 天全国防御战役 Countershift** —— 这是库内第一次拿到**「威胁方定性」与「防守方行动清单」由两个国家级机构在同一天分别发布**的一手文本；⭐⭐⭐ **库内首条「AOF 不改变 TTP、只放大速度与规模」的官方定性** —— CISA 原文 "AOFs do not change the tactics, techniques, and procedures (TTPs) cyber threat actors use or the vulnerabilities they target. Instead, AOFs enable cyber threat actors to operate at a greater speed and scale" → **我方此前 11 期情报里的所有技术细节仍然成立，唯一改变的是「同样的细节要用多快的速度去防」**；⭐⭐⭐ **库内首条「三小时到特权访问」的时间基线被官方复述** —— FBI 网络主管 Brett Leatherman 在 Countershift 发布视频中转述 FBI 11-13 Flash 通告："In some cases, they went from targeting an organization to gaining privileged access in **under three hours**" → **库内 11-16「单 IP 黑名单覆盖度 ≈ 0」这条结论第一次拿到国家级量化的紧迫性背书**：当攻击窗口压到三小时，逐 IP 封禁在数学上就不可能收敛；⭐⭐⭐ **库内首条「官方把『集中日志 + 高流量突发 + 安全工具被禁用 + 异常出站流量』写成可抄的检测条款」** —— 与库内 11-30 React2Keys「CT 日志即目标清单」、11-27 WAF「fast-skip 是黑名单复读计数」构成同一条链的三段：**我方目前的观测面恒为 1/5 轮，且无出站侧视野**；⭐⭐⭐ **库内首条「防御方六项转向清单（six shifts）中两项直接命中我方已有缺口」** —— "**Secure machine identities**" 与 "**Secure the software**" 正是库内 11-25（NSM 托管密钥）、11-28（SAP GitHub 令牌）、11-30（被偷 AWS 密钥被用于支付攻击费用）三案指向的方向，官方第一次把它们写成战役级清单；⭐⭐ **FBI 的六个 shift 与 CISA 的三个动作类别（Reduce Exposure / Enhance Detection / Develop and Practice Incident Response Plans）形成「战役 + 战术」两层**，CISA 明确指向 BOD 26-04 排优先级；⭐⭐ **库内首条「AOF 工具清单来自多方官方但库内此前只有瑞士一例」的闭合** —— 库内 11-29 瑞士 BACS 案已记录 ARTEX/CyberStrikeAI 为**举例**而非确认用工具，本篇是国家级机构**直接点名五款工具**的首次入库；⚠️ **CISA 明确未公布受害机构名单、事件数量、归因**（"declined to say"）→ **不得据此推断任何具体机构被攻破，更不得下「我方受影响」结论**；⚠️ **「三小时」是 FBI 11-13 Flash 的旧读数，本篇是复述而非新测量**；⚠️ **本篇是方法/策略类情报，无 CVE、无我方暴露面证据 → 成立的是「方法链」而非「漏洞链」**。

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | ① `CISA FBI Countershift campaign 90-day AI offensive frameworks ARTEX Cairn alert November 30 2026`（web_search，命中 CISA 官方 Alert 页、Infosecurity Magazine、OSINTSights、Defcon Level、ZeroDayFeed 等）；② `CVE critical RCE December 2 2026 exploited in the wild vulnerability added`（安全域并行请求，用于确认是否已有更高优先级的当日漏洞事件）；③ `CISA ICS advisory December 2 2026 ICSA OT vulnerability Schneider Siemens`（安全域并行请求，用于确认 OT 侧无新增通告） |
| 原始 URL（主源 1 · CISA 官方 Alert） | https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks （CISA Alert《Defending Against Malicious Use of Agentic Offensive Frameworks》，页内标 "Release Date **November 30, 2026**"，正文含 Purpose / Actions to Take（Reduce Exposure · Enhance Detection Capabilities · Develop and Practice Incident Response Plans）/ Resources 六份引用；快照正文 **5,605 字符**，SHA256 `88ab23f244060886d4d403ec67fe3e02a6c032ba19af0cb0ee279ce1c3edd27c`） |
| 原始 URL（辅源 2 · 第三方报道，Security 域双源要求满足） | https://www.infosecurity-magazine.com/news/fbi-countershift-combat-ai （Infosecurity Magazine《FBI Launches Countershift to Combat AI Cyber-Attacks Using ARTEX-Like Tools》，记者 Kevin Poireault，发布 **2026-12-01**，含 Countershift 起止日期、55 个 FBI 分局、六个 shift 全文、FBI 11-13 Flash 与「三小时」原话；快照正文 **5,857 字符**，SHA256 `c988ed4ddaea3e522dcb8fde5e1de8e9e0cb8f9feb2bbfce26535143b0216b21`） |
| 原始 URL（辅源 3 · 官方页面，抓取失败，已记录） | https://www.fbi.gov/countershift （FBI Countershift 官网）—— **HTTP 403，Snapshot 抓取失败 → 本篇不引用该源的 SHA256**；⚠️ **辅源 2 明确写 "Additional resources will also be available on a dedicated website"（含链接），但该站点 403 → 六个 shift 的定义取自 Infosecurity 转述与同一发布会的多家报道，FBI 原始页面未取得** |
| 发布主体 | 美国 Cybersecurity and Infrastructure Security Agency（CISA，Alert 署名机构）· 美国 Federal Bureau of Investigation（FBI，Countershift 主办方，FBI 网络部门主管 Brett Leatherman 具名发布）· Infosecurity Magazine（第三方报道方） |
| 发布/更新时间 | CISA Alert：**2026-11-30**（页内 "Release Date"）；CISA 官方推文：**2026-12-01**（辅源 2 内引用 CISACyber 推文，日期戳 December 1, 2026）；Countershift 启动：**2026-11-30**（同日），至 **2027 年 3 月初**结束；Infosecurity 报道：**2026-12-01**；FBI 11-13 Flash 通告：**2026-11-13**（辅源 2 转述） |
| 采集时间 | 2026-12-03 08:16:14 – 08:16:16 |
| 快照 | `raw/snapshots/security/cisa-aof-alert-20261130.md`（5,605 字符 / 57,590 B / HTTP 200 / truncated: false）· `raw/snapshots/security/fbi-countershift-20261130.md`（5,857 字符 / 104,759 B / HTTP 200 / truncated: false），共 **2 份**，均入库，SHA256 见上表 |

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | CISA Alert 的存在与日期 | CISA 官方页标题栏：「**Defending Against Malicious Use of Agentic Offensive Frameworks**」「**Release Date November 30, 2026**」 | 直读官方页快照 | ✅ **已核** | ⭐⭐⭐ **库内首条「CISA Alert 形式点名 AOF」的一手原文**。⚠️ **辅源 2 写 "on **December 1**, the US CISA said in a new emergency bulletin"** → **官方页 Release Date 是 11-30，报道转述为 12-01，差一天**。⭐ **两者不矛盾：CISA 推文发布于 12-01，Alert 页落款 11-30**（辅源 2 内嵌的 CISACyber 推文日期戳确为 December 1, 2026）→ **引用时必须写「11-30 落款的 Alert，12-01 由 CISA 官方推文扩散」**，不得笼统写「12-01 警报」 |
| 2 | 被点名的五款 AOF | CISA：「AOFs, such as **ARTEX, Cairn, PentAGI, HexStrike, and Cyber Strike AI**」；辅源 2 引 CISACyber 推文同列五款 | 两源逐条比对 | ✅ **已核（两源完全一致，顺序一致）** | ⭐⭐⭐ **库内首条「五款 AOF 国家级点名入库」**。⭐ **与库内 11-29 瑞士 BACS 案对照**：BACS 只点名 **ARTEX / CyberStrikeAI** 两款且明写「是举例、不是确认用工具」；本篇是**国家级机构直接列五款在野使用** → **库内对 AOF 工具清单的覆盖度由 2 款升至 5 款**。⚠️ **CISA 说的是 "such as"（例如），是举例不是穷举清单** |
| 3 | AOF 的技术定性 | CISA：「AOFs are **large language model (LLM)-driven** offensive frameworks that use **super intelligence (SI) agents** to automate stages of offensive cyber activities」「AOFs **do not change the tactics, techniques, and procedures (TTPs)** cyber threat actors use **or the vulnerabilities they target**. Instead, AOFs enable cyber threat actors to operate at a **greater speed and scale**, increasing both the number of organizations targeted and the variety of attack paths pursued」 | 直读 + 与库内 11-29 瑞士 BACS 案结论比对 | ✅ **已核** | ⭐⭐⭐ **库内首条「AOF 不改变 TTP、只放大速度与规模」的官方定性** —— **这是本篇对我方最有价值的一句**：它意味着**库内 11 期情报记录的全部技术细节（React2Shell、EDK II PXE、USB2Shell、工程文件投递、KEV 批次……）一条都不需要重写**，变的只是「同样的细节要用多快的速度去防」。⭐ **官方措辞与库内 11-29 BACS 案「AI 首次出现在防守侧 / 自动化攻击大部分流程」的判断方向一致，但 CISA 的表述更克制：不新增能力，只提速加量** |
| 4 | 受害面（官方口径） | CISA：「As of **November 2026**, CISA has observed and responded to **numerous incidents** involving AOFs in the United States across **Federal Civilian Executive Branch (FCEB) agencies; state, local, tribal, and territorial (SLTT) governments; and critical infrastructure organizations**」 | 直读 | ✅ **已核（仅此范围）** | ⚠️⭐⭐⭐ **官方只给「numerous（众多）」一个量词，零具体数字**。⚠️ **CISA 未点名任何受害机构、未给事件计数、未给归因**（辅源 2 转述 CISA 发言人拒绝向 The Record 透露数量）→ **不得据此推断任何具体机构被攻破，更不得写「我方受影响」**。⭐ **「critical infrastructure organizations」是官方受害面类别之一** → **我方所在能源/工业侧落在该类别内，但这只是「官方观察到该类受害者」，不是「我方是受害者」** |
| 5 | 「三小时到特权访问」 | 辅源 2 引 Brett Leatherman 视频原话：「In November, the FBI warned about a tool attackers were using to automate intrusions. **In some cases, they went from targeting an organization to gaining privileged access in under three hours**」 | 直读辅源 2；与库内 11-29 瑞士 BACS 案「数小时内大面积攻陷」表述比对 | ✅ **已核（辅源 2 逐字）** | ⭐⭐⭐ **库内首条「攻击窗口被官方量化为三小时」**。⭐ **「in some cases」是官方限定语，不得改写成「普遍三小时」**。⭐⭐ **与库内 11-16「扫描器基础设施 3,158 实例 / 92 网段 → 单 IP 黑名单覆盖度 ≈ 0」构成因果闭环**：若攻击从选定目标到特权访问可压到三小时，**逐 IP 封禁在数学上不可能收敛**（封一个 IP 的时间尺度远大于三小时）→ **这条把库内一直「只记现象未给紧迫性」的结论，第一次接上了国家级量化的时钟**。⚠️ **这是 FBI 11-13 Flash 的旧读数，本篇为复述而非新测量** |
| 6 | Countershift 的规模与期限 | 辅源 2：「**started on November 30** and will run **until the beginning of March 2027**」「Involving **all 55 FBI field offices**」「available to organizations ranging from **Fortune 100** companies and local businesses across several critical industries, including **finance and utilities**, to police departments and county government administrations」 | 直读辅源 2 | ✅ **已核** | ⭐⭐ **库内首条「国家级防御战役的期限与覆盖范围」** → **有明确起止日（11-30 ~ 2027-03 初，90 天）与明确受益方范围（含 utilities 与金融）**。⭐⭐ **「utilities」被官方明文列为受益行业 → 能源行业被官方战役直接点名**（与库内 11-29 瑞士 BACS「关基运营商」相呼应，但那是攻击侧，这是防御侧）。⚠️ **Countershift 面向美国境内外机构，**对**我方（中国）无直接约束力**，其价值在于「国家级的 AOF 防御动作清单」可被我方借用 |
| 7 | 六个 shift 全文 | 辅源 2 逐条列出：**Defend at machine speed / Secure machine identities / Secure the software / Secure and harness AI / Verify who gets access / Operate through disruption** | 直读辅源 2 | ✅ **已核（六项齐全）** | ⭐⭐⭐ **库内首条「防御方六项转向清单」入库**。⭐⭐ **六项中至少三项与我方已有缺口一一对上**：① **Secure machine identities** ↔ 库内 11-25 NSM（客户托管密钥被定向搜寻）、11-28 SAP（GitHub 令牌被窃）、11-30 React2Keys（**被盗 AWS 密钥被用于解锁 Claude 模型并支付攻击费用**）——**「被偷的是身份不是密钥」三样本直接命中此项**；② **Secure the software** ↔ 库内 11-19「组件版本清单」缺「运行时清单」（Java4Shell）、12-03 EDK II「补丁合并 ≠ 资产已修」；③ **Verify who gets access** ↔ 库内 11-19 EPICS 暴露面、12-01 中山 7 号文「非自然人不得以自然人名义备案」的权限归口；④ **Operate through disruption** ↔ 库内 11-25 Danfoss（断网即保护）、11-27 Osaki（OT-ISAC 反对一刀切断开现场设备）—— **我方在这个方向上已有立场，本项是官方背书** |
| 8 | CISA 的三个动作类别 | CISA Actions to Take 分三组：**Reduce Exposure**（限制互联网暴露资产、漏洞管理并按 **BOD 26-04** 排序、**phishing-resistant MFA**、最小权限与只给必要内部资源权限、网络分段）/ **Enhance Detection Capabilities**（**Collect and offload logs** 至独立 SIEM、**Improve detections for automated intrusions**、检查异常出站流量）/ **Develop and Practice Incident Response Plans**（编写并演练 AOF 场景剧本、指定预授权处置人、演练法证采集） | 直读 | ✅ **已核** | ⭐⭐⭐ **库内首条「国家级检测条款清单」** —— 尤其三条可直接抄成自查项：① **日志集中到独立 SIEM 并防篡改**；② **监控「高流量突发」与「安全工具被禁用」**（AOF 启用特征）；③ **检查偏离常态的出站流量**（AOF 利用漏洞或外传时会连外部服务）。⭐⭐ **这三条与库内 12-02 WAF 巡检形成完整对照**：我方侧已连续 6 期「观测面恒为 1/5 轮（每天只拿到第 5/5 轮）」、且**无出站侧视野**、日志仅在 WAF 一处 → **官方要求的三项里，我方目前只有第一项的部分覆盖（单点 WAF 日志），第二项无指标，第三项无视野** |
| 9 | 官方引用的六份资源 | CISA Resources 列：FBI Flash（ARTEX）/ **Canadian Centre for Cyber Security** 公告 / **UK NCSC** Alert《Familiar weaknesses, exploited faster: defending against agentic cyber attacks》/ Google 博客《ARTEX and Friends》/ Microsoft 博客《ARTEX abuse expands as cybercriminals target financial sector》/ CISA·FBI·国际伙伴《Communicating Under Pressure》 | 直读 | ✅ **已核（六份）** | ⭐⭐ **库内首次把「国际四方（美加英）+ 两家厂商 + 服务提供者」写成同一份资源清单** → **这解释了为什么 AOF 情报在库内 11-29 只出现瑞士一例：美国官方是 11-30 才发 Alert，而瑞士 BACS 11-26/27 已发** → ⭐⭐ **库内首条「同一威胁的国际发布时序差」的实证（瑞士 11-26 → 美国 11-30），即库内 11-29 那一期并非漏采**。⚠️ **这六份资源本次均未逐份归档 → 其中的 NCSC-UK Alert 与加拿大公告内容库内仍为零** |
| 10 | FBI 11-13 Flash 的存在与时间范围 | 辅源 2：「On **November 13**, the Bureau published a Flash notice warning that attackers were using one of these tools, **ARTEX**, in cyber malicious campaigns targeting organizations globally **since at least August 2026**」 | 直读辅源 2 | ✅ **已核（转述级）** | ⭐⭐ **库内首条「AOF 在野使用的时间下界：至少 2026-08」**。⭐⭐⭐ **与库内 11-29 瑞士 BACS 案的一条待核项直接咬合**：BACS 称「互联网可达的 AI 智能体（如 ARTEX、CyberStrikeAI）**自 2026 年 10 月以来数量几乎翻倍**，但未给基线与计数方法」→ **FBI 的「至少 8 月起在野」与 BACS 的「10 月起翻倍」不冲突（一个是使用时间、一个是工具供给增长），但**库内 11-29 记录的「未给基线」至今仍未闭环** |
| 11 | 我方侧现状 | — | 库内检索：`grep -rl "Countershift\|agentic offensive\|Defending Against Malicious Use" src/security-intel/*.md` → **零命中**；库内已有 AOF 相关记录仅 `swissBacsAiAgentAttacks2026-2026.md`（瑞士 BACS，11-29）一处，且其第 21 条自述「库内检索 ARTEX → 零命中」**（该自述在 11-29 当时成立，本篇入库后不再成立）** | ✅ **已核（此前零覆盖）** | ⭐⭐⭐ **库内首条「国家级 AOF 警报 + 国家级防御战役」**。⭐⭐ **库内 11-29 瑞士 BACS 文档的第 21 条「库内零命中 ARTEX」需在本文档入库后加注失效说明**（该条记的是「库内此前无任何 AOF 工具名记录」，本篇起不再成立）→ **这是库内首条「库内自述因新情报而失效」的显式标注** |
| 12 | 我方是否有 AOF 资产证据 | — | 库内检索：`grep -rl "ARTEX\|Cairn\|PentAGI\|HexStrike\|Cyber Strike AI" src/` → 命中 5 个文件，全部为**对他人事件的转述**（瑞士 BACS 案、agent-framework 投毒案、KEV 批次文档） | ⚠️ **无我方使用证据** | ⚠️ **不得下「我方受影响」结论**。⭐ **但 AOF 是攻击者侧工具，不依赖我方是否安装** → **正确表述是「我方的响应速度假设需要重估」，而不是「我方存在漏洞」** |

**核查小结**：本期新增事实 **12 条可核**，其中 **8 条为快照原文逐字直读**（#1 #2 #3 #4 #5 #6 #7 #8 #9）、**2 条为跨期/跨库比对**（#10 #11）、**1 条为库内检索**（#12）、**1 条为辅源对照**（#1 的日期差）。**六条必须写明的边界**：① **CISA Alert 落款 11-30，CISA 推文 12-01，Infosecurity 写 12-01 → 三个日期各有含义，不可混用**；② **CISA 只点名五款中的「such as」举例，未给受害名单、事件数与归因**；③ **「三小时」是 FBI 11-13 Flash 的旧读数，本篇为复述**；④ **FBI 官网 Countershift 页 403，本篇六个 shift 的定义取自第三方转述**；⑤ **CISA 六份引用资源本次未逐份归档，NCSC-UK Alert 与加拿大公告库内仍为零**；⑥ **库内 11-29 瑞士 BACS 文档第 21 条「库内零命中 ARTEX」因本篇失效，须加注**。

---

## 三、原文归档（快照）

> 本期 **2 份快照已入库**（`raw/snapshots/security/`），SHA256 与抓取时间取自各 `.meta.json` 真实内容。

| 快照文件 | SHA256 | 抓取时间 | 字节数 | 正文字符 | truncated |
|---|---|---|---|---|---|
| `raw/snapshots/security/cisa-aof-alert-20261130.md` | `88ab23f244060886d4d403ec67fe3e02a6c032ba19af0cb0ee279ce1c3edd27c` | 2026-12-03 08:16:14 | 57,590 B | 5,605 | false |
| `raw/snapshots/security/fbi-countershift-20261130.md` | `c988ed4ddaea3e522dcb8fde5e1de8e9e0cb8f9feb2bbfce26535143b0216b21` | 2026-12-03 08:16:16 | 104,759 B | 5,857 | false |

> 关键原文摘录（CISA 官方 Alert）：
>
> > 「CISA has observed cyber threat actors using agentic offensive frameworks (AOFs), such as **ARTEX, Cairn, PentAGI, HexStrike, and Cyber Strike AI**, to increase the **speed and scale** of intrusions relative to traditional offensive cyber campaigns. AOFs are large language model (LLM)-driven offensive frameworks that use super intelligence (SI) agents to automate stages of offensive cyber activities.」
> >
> > 「As of November 2026, CISA has observed and responded to **numerous incidents** involving AOFs in the United States across Federal Civilian Executive Branch (FCEB) agencies; state, local, tribal, and territorial (SLTT) governments; and **critical infrastructure organizations**.」
> >
> > 「**AOFs do not change the tactics, techniques, and procedures (TTPs)** cyber threat actors use **or the vulnerabilities they target**. Instead, AOFs enable cyber threat actors to operate at a greater speed and scale, increasing both the number of organizations targeted and the variety of attack paths pursued.」
> >
> > 「Collect and offload logs. **Centralize security and operational logs in a separate security information and event management (SIEM) platform that network defenders monitor and protect from tampering.**」
> >
> > 「Improve detections for automated intrusions. **Monitor for high-volume bursts of activity and disabled security tools** consistent with AOF-enabled compromise.」
> >
> > 「**Examine outgoing network traffic for activity that deviates from a system’s normal operations** as AOFs may connect to external services while exploiting vulnerabilities or exfiltrating data.」
> >
> > 「Create and rehearse incident response plans. Develop and regularly exercise incident response playbooks for AOF-enabled incidents, including **public-facing exploitation, identity compromise, API authorization abuse, and exposure of secrets or credentials**.」
> >
> > 「Identify system owners. **Designate authorized users to perform preapproved and tested containment actions during an incident.**」
> >
> > 「**Practice forensic collection procedures.** Ensure teams can rapidly preserve forensic evidence across major enterprise platforms.」
> >
> > 「For a framework to prioritize remediation, see CISA's **Binding Operational Directive (BOD) 26-04** and associated implementation guidance.」
> >
> > 「Adopt **phishing-resistant multifactor authentication (MFA)** and eliminate legacy authentication methods.」
>
> 关键原文摘录（Infosecurity Magazine · FBI Countershift）：
>
> > 「This FBI-led initiative, **Countershift**, started on **November 30** and will run until the **beginning of March 2027**.」
> >
> > 「Involving **all 55 FBI field offices**, it will be available to organizations ranging from **Fortune 100** companies and local businesses across several critical industries, including **finance and utilities**, to police departments and county government administrations.」
> >
> > 「These six shifts are: **Defend at machine speed / Secure machine identities / Secure the software / Secure and harness AI / Verify who gets access / Operate through disruption.**」
> >
> > 「**『In November, the FBI warned about a tool attackers were using to automate intrusions. In some cases, they went from targeting an organization to gaining privileged access in under three hours,』** he recalled.」
> >
> > 「On **November 13**, the Bureau published a Flash notice warning that attackers were using one of these tools, **ARTEX**, in cyber malicious campaigns targeting organizations globally **since at least August 2026**.」
> >
> > 「🚨 We've observed threat actors using agentic offensive frameworks, including ARTEX, Cairn, PentAGI, HexStrike, & Cyber Strike AI, to **accelerate and scale intrusions**. — **CISA Cyber (@CISACyber) December 1, 2026**」

---

## 四、概要提取

- ⭐⭐⭐ **库内首条「国家级 AOF 警报 + 国家级防御战役」同日双发布**：CISA 11-30 落款 Alert 点名 ARTEX / Cairn / PentAGI / HexStrike / Cyber Strike AI 五款框架并给出三类动作；FBI 同日启动 90 天 Countershift，覆盖 55 个分局，**受益方明文包含 utilities（公用事业）与金融**。
- ⭐⭐⭐ **库内首条「AOF 不改变 TTP、只放大速度与规模」的官方定性**：这一句直接决定了本篇的处理方式 —— **库内此前 11 期记录的全部技术细节一条都不用重写**，变的只是「同样的细节要用多快的速度去防」，因此**本期不产生任何新的漏洞情报，只产生响应速度假设的重估**。
- ⭐⭐⭐ **「三小时到特权访问」第一次有了国家级量化的时钟**：FBI 网络主管具名转述（限定语 "in some cases"）。这与库内 11-16「单 IP 黑名单覆盖度 ≈ 0」构成因果闭环 —— **当攻击窗口压到三小时，逐 IP 封禁在数学上不可能收敛**。
- ⭐⭐⭐ **官方检测条款可直接抄成三条自查项**：① 日志集中到独立 SIEM 且防篡改；② 监控「高流量突发」与「安全工具被禁用」；③ 检查偏离常态的出站流量。**对照我方现状：只有第一项的部分覆盖（单点 WAF 日志），第二项无指标，第三项完全无视野**，且 WAF 观测面已连续 6 期只有 1/5 轮。
- ⭐⭐ **六个 shift 中至少四项直接命中我方已有缺口**（Secure machine identities / Secure the software / Verify who gets access / Operate through disruption），其中「机器身份」一项与库内 11-25 NSM、11-28 SAP、11-30 React2Keys 三样本完全同向 —— **官方把它写成了战役级清单，我方此前只把它当个案记录**。

---

## 五、主要观点

**原文主张**

- **CISA（11-30 Alert）**：AOF 是 LLM 驱动、用 SI 智能体自动化攻击各阶段的进攻框架；**「不改变攻击者使用的 TTP 及其针对的漏洞，只让攻击者以更高的速度和更大的规模运作」**，从而同时增加被攻击组织数量与尝试的攻击路径数量；截至 2026 年 11 月，已在美国联邦民事机构、州/地方/部落/属地政府与关键基础设施组织中观察到并响应了**众多**此类事件；要求组织立即：减少暴露面（限制互联网暴露资产、按 BOD 26-04 排序修漏、采用**抗钓鱼多因素认证**、最小权限、给公网设备与服务主体只给必要内部资源权限、网络分段）、增强检测（**日志集中到独立 SIEM 并防篡改**、**监控高流量突发与安全工具被禁用**、**检查偏离常态的出站流量**）、**编写并演练** AOF 场景剧本（公网利用、身份失陷、API 授权滥用、密钥/凭据暴露）、**指定预授权处置人**、**演练法证采集**。
- **FBI（11-30 Countershift）**：90 天全国网络防御与韧性战役，至 2027 年 3 月初结束，55 个分局参与，面向从财富 100 强到小企业的各类组织，含**金融与公用事业**；围绕防守方必须完成的六个转向各给一条防御动作 —— **以机器速度防守、保障机器身份、加固软件、安全地使用并驾驭 AI、验证谁能获取访问权、在受扰状态下持续运营**；战役动因是 FBI 11-13 发布的 Flash 通告，其核心读数是**部分案例中从选定目标到获得特权访问不到三小时**。
- **Infosecurity Magazine（第三方转述）**：CISA 12-01 推文扩散同一警报；FBI 11-13 Flash 警告 ARTEX 已被用于**自至少 2026 年 8 月起**针对全球组织的恶意战役。

**我方判断**

- ⭐⭐⭐ **本篇对我方的意义不是「又多了几个坏工具名」，而是「我方的响应速度假设需要重估」**：AOF 不改变 TTP 意味着**库内 11 期情报的技术内容全部继续有效**；官方唯一定性是「更快、更广」→ **我方评审与整改的排序依据应当从「漏洞有多严重」改为「我方能不能在三小时内发现并处置」**。这是库内第一次有外部权威把「速度」而不是「严重性」放到排序的第一位。
- ⭐⭐⭐ **「三小时」与库内 11-16 的结论是因果闭环，不是并列**：库内 11-16 已经算出「扫描器 3,158 实例 / 92 网段 → 单 IP 黑名单覆盖度 ≈ 0」，但当时只当作一条现象；**当攻击方把窗口压到三小时，封 IP 的时间尺度（拉黑生效 + 攻击者换 IP）就比攻击窗口慢一个量级** → **库内自 11-16 起持续 6 期记录的「需拉黑 IP 全部是黑名单存量复读」这一现象，现在有了官方级的解释框架**。⭐ **这条把库内 12-02 立的「WAF 有效性判据须改为『首次访问新 IP 进入量』」从一条建议升级为方向级要求**。
- ⭐⭐⭐ **官方检测条款与我方现状的差距是可量化的，且集中在「出站」**：CISA 三条检测要求里，我方目前**只有第一条的部分覆盖**（日志仅在 WAF 单点，且巡检报告本身存在「判定表与报文节计数冲突」「观测面恒为 1/5 轮」两个库内已记缺陷）；第二条（高流量突发 + 安全工具被禁用）**无任何指标**；第三条（异常出站）**完全无视野** → ⭐⭐ **「出站流量视角」是库内至今从未采集过的一个维度**。⚠️ 但**不因此下「我方存在漏洞」结论** —— 这三条是**自查范围缺口**，不是**已确认的失陷**。
- ⭐⭐ **六个 shift 里「Secure machine identities」这一项，我方库内证据链已经攒够三例却从未上升为方向级动作**：库内 11-25 NSM（客户托管密钥被定向搜寻，且修复「不会自动作废此前可能被访问过的客户凭据」）、11-28 SAP（GitHub 账号 → CI/CD → 恶意后端代码）、11-30 React2Keys（**被盗 AWS 密钥被用于解锁 Claude 模型并支付后续扫描费用**）→ **三例独立样本指向同一个结论：被偷的是身份不是密钥，而密钥轮换无效、必须能撤销信任关系**。⭐ **官方把它写成六个 shift 之一，等于给库内这条一直「只做案例记录」的结论提供了外部权威背书** → **这是本篇最可执行的一条**。
- ⭐ **「Operate through disruption」这一项我方其实已有立场，只是没有被命名**：库内 11-25 Danfoss（官方一致结论「先撤出公网」，CCB/CERT-FR 明言改密码/Strict Mode/恢复出厂都不够）与 11-27 Osaki（OT-ISAC 明确反对一刀切断开现场设备）→ **我方在「断网优先」上已与官方同向**，可作为既有立场的引用支撑，但**不得把「可断网」写成「一断就好」**（库内 12-02 记的 `/preview/` 误拦说明盲目断连会伤业务）。
- ⚠️ **必须守住的三条措辞纪律**：① **不得写「我方受影响」或「我方被 AOF 攻击」** —— CISA 零受害名单、零计数、零归因，且 AOF 是攻击者侧工具，我方零使用证据；② **不得把「three hours」写成普遍值** —— 官方限定语是 "in some cases"；③ **不得把 Countershift 写成对我方有约束力** —— 它是美国境内机构的战役，我方取的是**动作清单**。
- ⚠️ **AOF 的官方清单是举例不是穷举**：CISA 用的是 "such as"，因此**「我方只审了五款工具」是错的审法** —— **正确的审法是审「自动化能力带来的速度与规模」，而不是审工具名**。这与库内 11-29 瑞士 BACS 案的教训（「工具名只是举例」）完全一致，两案由不同机构、不同国家给出同一提醒。

---

## 六、参考意义

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| **网络安全** | CISA 11-30 Alert 点名五款 AOF 并定性「不改变 TTP、只放大速度与规模」；FBI 11-30 启动 90 天 Countershift（至 2027-03 初、55 分局、受益方含 utilities 与金融）；官方三段检测要求（日志集中 SIEM 并防篡改 / 监控高流量突发与安全工具被禁用 / 检查异常出站流量）；「部分案例中三小时内从选定目标到特权访问」；六个 shift 中「Secure machine identities / Secure the software / Verify who gets access / Operate through disruption」四项命中我方已有缺口；CISA 零受害名单零计数零归因 | ✅ **进评审（方向级）** —— **方向：网络安全**。⭐⭐⭐ **本篇不新开产物、不产专项整改**，可算量全部转入**既有方向级产物**作复核观察项（标 🟡 待复核）：① **在 `remediation-defenseTacticCoverage`（攻击手法→防线覆盖度对照）中新增一行「AOF 自动化提速」**，并把该行的问题从「是否防住该技术」改写为「**发现+处置的端到端时长是否 ≤ 3 小时**」—— 依据：官方唯一定性是速度与规模、官方唯一定量是三小时；② **在 `remediation-exposureSurfaceInventory`（对外站点暴露面台账）中把「出站流量视角」列为独立采集维度并标注当前为空** —— 依据：CISA 三条检测要求中的第三条我方完全无视野，且库内 12-02 已记「观测面恒为 1/5 轮」；③ **在 `remediation-exposureHygiene` 中把「机器身份」列为独立自查类目**（而非并入「密钥」），自查判据 = **能否在发现凭据被用后撤销信任关系（吊销签发方）而不只是换值** —— 依据：库内 11-25 NSM / 11-28 SAP / 11-30 React2Keys 三样本同向 + 官方 six shifts 首项「Secure machine identities」；④ **WAF 有效性判据按库内 12-02 已立的「首次访问新 IP 进入量」执行，并补记「封禁生效时延」字段** —— 依据：官方三小时窗口与库内 11-16「单 IP 覆盖度 ≈ 0」的因果闭环。⚠️ **四项均为方向级复核观察项，不得据此宣称我方存在漏洞或已受影响**（CISA 零受害名单 / 零计数 / 零归因；我方零 AOF 使用证据） |
| **信创 / 等保 / 隐私保护 / 护网** | 本篇不涉及信创产品选型、等保条款变化、个人信息处理合规或护网攻防演练安排 | ❌ **不进评审** —— 3′ 方向归属关卡不过（与本阶段五方向无实质映射）→ **退回简报跟踪** |

---

## 七、总结输出

**一句话结论**：⭐⭐⭐ 本篇是**库内首条「威胁方定性（美国 CISA 11-30 Alert 点名 ARTEX / Cairn / PentAGI / HexStrike / Cyber Strike AI 五款 AOF）与防守方战役（FBI 同日启动 90 天 Countershift，覆盖 55 个分局，受益方明文含 utilities 与金融）」同日双发布的一手样本**，其对我方的价值**不在新增漏洞，而在把库内 11 期情报的排序依据整体换掉** —— ⭐⭐⭐ CISA 官方唯一定性是「**AOFs do not change the TTPs … operate at a greater speed and scale**」，因此**库内已记录的全部技术细节一条都不用重写**；⭐⭐⭐ FBI 具名转述的「**部分案例中从选定目标到特权访问不到三小时**」（限定语 "in some cases"）第一次给库内 11-16「单 IP 黑名单覆盖度 ≈ 0」与 12-02「连续 6 期需拉黑 IP 全是黑名单存量复读」这些现象接上了国家级量化的时钟 → **封 IP 的时间尺度已被证实慢于攻击窗口一个量级**；⭐⭐⭐ 官方三段检测条款（**日志集中到独立 SIEM 并防篡改 / 监控高流量突发与安全工具被禁用 / 检查偏离常态的出站流量**）与我方现状逐条对表的结果是：**第一项仅部分覆盖、第二项无指标、第三项完全无视野**，而库内 12-02 已记「观测面恒为 1/5 轮」；⭐⭐⭐ 六个 shift 中「**Secure machine identities**」直接命中库内 11-25 NSM、11-28 SAP、11-30 React2Keys 三样本同向结论（被偷的是身份不是密钥、换值无效须能撤销信任关系）→ **官方第一次把它写成战役级清单**；⭐⭐ **四个可算量全部转入既有方向级产物作复核观察项（`remediation-defenseTacticCoverage` / `remediation-exposureSurfaceInventory` / `remediation-exposureHygiene` + WAF 判据），不新开产物、不产专项整改**；⚠️ **CISA 零受害名单、零事件计数、零归因，我方零 AOF 使用证据 → 不得下「我方受影响」结论，本篇成立的只是「我方的响应速度假设需要重估」**；⚠️ **AOF 清单是「such as」举例，正确审法是审速度与规模、不是审工具名**（与库内 11-29 瑞士 BACS 案「工具名只是举例」同构，两案由不同机构、不同国家给出同一提醒）；⚠️ **FBI 官网 Countershift 页 403，六个 shift 的定义取自第三方转述；CISA 引用的 NCSC-UK Alert 与加拿大公告本次未逐份归档，库内仍为零**；⚠️ **库内 11-29 瑞士 BACS 文档第 21 条「库内零命中 ARTEX」因本篇失效，须加注说明**。

**落地去向**
- [ ] 产品特性
- [ ] 需求变更
- [ ] 专项整改
- [x] **方向级产物复核观察项（网络安全方向 · 🟡 待复核）** —— ① `remediation-defenseTacticCoverage` 新增「AOF 自动化提速」一行，判据改为「发现+处置端到端时长是否 ≤ 3 小时」（依据：CISA 唯一定性是速度与规模、官方唯一定量是三小时）；② `remediation-exposureSurfaceInventory` 新增「出站流量视角」独立采集维度并标注当前为空（依据：CISA 三条检测要求第三条我方无视野、库内 12-02「观测面恒为 1/5 轮」）；③ `remediation-exposureHygiene` 新增「机器身份」独立自查类目，判据 = 能否撤销信任关系而非仅换值（依据：NSM / SAP / React2Keys 三样本 + 官方 six shifts 首项）；④ WAF 有效性判据执行「首次访问新 IP 进入量」并补记「封禁生效时延」（依据：三小时窗口与库内 11-16 单 IP 覆盖度 ≈ 0 的因果闭环）→ **均不新开产物、不产专项整改、不宣称我方存在漏洞或已受影响**

---

## 参考链接

- [瑞士 BACS 首次确认 AI 智能体攻击（2026-11-29 · ARTEX/CyberStrikeAI 仅作举例）](../security-intel/swissBacsAiAgentAttacks2026-2026.md) —— 库内此前唯一的 AOF 侧记录，本篇是国家级版本
- [CloudSEK React2Keys 战役（被偷的是身份不是密钥 · 被盗 AWS 密钥被用于支付攻击费用）](../security-intel/react2KeysCredentialHarvestCampaign-2026-11.md) —— 「Secure machine identities」的库内三样本之一
- [Azure APIM 挪威能源行业客户密钥被定向搜寻](../security-intel/azureApimNorwayEnergyBreach-2026-11.md) —— 同上
- [SAP GitHub 令牌被窃致源码被复制与篡改](../security-intel/sapGithubTokenSupplyChainIncident-2026-11.md) —— 同上
- [CISA KEV 2026-11-30 批次（官方 feed diff 与 ICS 索引连续两日零变化）](../security-intel/cisaKev20261130Batch-2026-11.md) —— 同期 KEV 侧读数
- [EDK II PXEcute（CVE-2026-97631 · 补丁合并 ≠ 资产已修）](../security-intel/edk2PxecuteCve202697631-2026-12.md) —— 「Secure the software」的库内对照
- [暴露面自查的模板化清单](../security-intel/exposureSurfaceTemplateCatalog-2026-12.md) —— 自查范围补全的相邻工作
- [2026-12-03 日报](../briefings/2026-12-03-daily.md)
- [📐 采集与评审规范](../meta/pipeline.md)
