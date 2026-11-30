# 油轮船队网络攻击调查（最多 50 艘 · FortiGate 为入口 · IT 网被破而 OT 经检查完好）

> 🔴 强约束 · 采集于 2026-11-30 · 关键标识：**⭐⭐⭐ 库内首条「能源运输（海运）侧的成规模网络攻击调查」** —— 美国当局调查**最多 50 艘**载油、液化气与化学品的商业船舶遭入侵，**入口指向未打补丁的 Fortinet FortiGate**（9 月 4 日 USCG 网络司令部 + FBI 联合发布 **MCA 02-26** 警报，引 CISA 认定 **约 74,000 台** Fortinet 设备凭据泄露）；⭐⭐⭐ **库内首条「业务 IT 被彻底摧毁、而 OT 经登船检查未发现异常」的对照样本** —— IMCA 安全快报 19/26（11-05）记录一艘埃及→加尔维斯顿油轮：**业务计算机操作系统与存储数据被删、外部邮件与船舶管理应用中断**，而**登船检查「关键 OT 系统未见异常」、损害被评估为限于业务 IT 网络**，且**初始入口始终未确认**（尽管攻击者声称已控制该船）→ **这与库内 Danfoss（物理过程被操纵）、斯洛文尼亚（设定值被篡改）构成完全相反的第三类**，**库内至此第一次有了「入侵成功但物理过程未受影响」的实证**；⭐⭐⭐ **库内首条「媒体与官方机构对同一事实给出不同可证物」的样本** —— 官方（USCG + FBI）经登船检查后称**无运营中断、无船舶失稳、无船员危险、无环境影响**；而 Bloomberg（10-05）报道称在 **VL Prosperity 的推进系统**上发现**临时未授权访问**证据（但**未确定持续时间、也未确立攻击者实际能控制什么**）→ **两个读数必须并列，不得只取其一**；⭐⭐⭐ **库内首条「归因被官方官员公开否认」的样本** —— WSJ 报道伊朗为主要嫌疑、俄罗斯亦在考虑，**但一名特朗普政府官员对 WSJ 明确表示调查人员未发现指向伊朗的证据**，并将其中四起描述为「无实际影响的小干扰」；⭐⭐⭐ **库内首条「能源运输链路的 OT 暴露面统计」** —— USCG 网络司令部 2025 年记录 **42 起**海事运输系统（MTS）网络事件（较 2024 年 36 起 **+17%**）、**OT 出现在 62% 的任务中**（上年 46%）、**OT 测试需求 +35%**、**53% 的初始访问来自钓鱼**、**破解 4,605 个密码**、**识别 273 个已知可利用缺陷**；⭐⭐⭐ **库内首条「远程接入后门占船上检出恶意软件超 60%」** —— CyberOwl 负责人 Kempley：这仍是**访问中介的生意**（拿到立足点后转手给勒索或数据窃取方）；⭐⭐⭐ **库内首条「货物系统与业务网共用网络的实拍样本」** —— 某集装箱船的**远程接入恶意软件所在业务电脑与货物装载系统共用网络**（该系统处理舱单、计算装载与配重），**未发现攻击者瞄准它的证据，但通道存在** → **这是库内第一例「共网即通道」的取证级描述**；⭐⭐⭐ **库内首条「卫星链路边界设备作为入口类别」** —— Marshall Islands 安全通告 08-26（10-30）点名**互联网暴露的防火墙、路由器与 VPN 集中器位于卫星通信边界**、设备常由第三方远程管理、固件陈旧、桥楼工作站无端点防护；⭐⭐ **「打补丁不等于失效」的第三个样本** —— FortiBleed 被定性为**凭据复用而非漏洞**（**没有 CVE、没有补丁，只有改密码**）；⭐⭐ **「外籍船豁免基线要求」的合规缺口** —— 外籍船**不受 USCG 基线网络安全要求约束**，杠杆在**港国控制**（可要求整改、严重时扣留或拒绝入境），**MTS 网络安全规则的合规期限在 2027 年 7 月**；⭐ **两支已知 CVE 明确列出**（CVE-2026-24858 FortiCloud SSO 绕过 CVSS 9.8 已进 KEV、1-27 修复；CVE-2025-25252 SSL VPN SAML 会话重放 CVSS 4.8、FortiOS 6.4 无修复）；⭐ **IMO 2026-05-28 网络风险指南已区分 IT 与 OT**（桥楼设备、货物装卸、压载、推进、电力管理、船岸连接）；⚠️ **归因未成立、50 艘是调查人口而非逐船确认、不得写成「OT 已被攻破」**。

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | ① `tanker cyberattack 50 vessels Wall Street Journal Iran shipping companies October November 2026`（web_search，**安全域主检索**）<br>② `Coast Guard Cyber Command FBI joint maritime advisory Fortinet FortiGate ships September 2026 CVE-2026-24858`（web_search，**取官方通告 MCA 02-26 的一手转述与两支 CVE 的修复版本线**）<br>③ `CISA ICS advisory November 2026 OT vulnerability photovoltaic inverter SCADA`（web_search，安全域交叉） |
| 原始 URL（主 1 · 行业深度分析） | https://tanktransport.com/2026/11/oil-tanker-cyberattacks （Tank Transport《Oil Tanker Cyberattacks: What's Known About the Threat to Energy Shipping》，**2026-11-25 16:01**，**正文 27,112 字符 —— 五个源中唯一逐条拆解「哪些已知、哪些未证实」的分析稿**） |
| 原始 URL（主 2 · 官方通告转述） | https://agentbeam.com/blog/fortigate-maritime-tanker-cyberattacks-fortibleed-november-2026 （AgentBeam《FortiGate Maritime Tanker Attacks: FortiBleed, CVE-2026-24858, and WSJ Probe》，**2026-11-24**，正文 14,839 字符，**含 MCA 02-26 的条目级复述与两支 CVE 的修复版本矩阵**） |
| 原始 URL（辅 3 · MCA 周报转述） | https://cydome.io/maritime-cybersecurity-bulletin-september-11th-2026 （Cydome《Maritime Cybersecurity Bulletin – September 11th, 2026》，2026-09-11，正文 4,135 字符，**含 MCA 02-26 要点复述**） |
| 原始 URL（辅 4 · 官方声明与行业统计） | https://maritime-executive.com/magazine/when-the-hacker-comes-aboard （The Maritime Executive《When the Hacker Comes Aboard》，**2026-09/10 月刊**，正文 9,592 字符，**逐字引用 FBI + USCG 联合声明与 USCG 2025 年统计**） |
| 原始 URL（辅 5 · WSJ 报道复述） | https://eckergeopolitics.com/news/iran-suspected-cyberattacks-50-ships-fortinet-wsj-2026-11-24 （Ecker Geopolitics，**2026-11-24 06:07**，正文 3,448 字符，**含完整时间线表**） |
| 原始 URL（辅 6 · 多源交叉） | https://www.timesnownews.com/world/us/us-news/iran-suspected-of-hacking-up-to-50-commercial-ships-as-us-launches-investigation-article-156566291 （Times Now，2026-11-25，正文 5,187 字符）· https://www.enigma-global.com/preview/news/50432 （Enigma Global《Nation-State Hackers Target Commercial Ships by Exploiting Fortinet FortiGate Vulnerabilities》，2026-11-26，**正文仅 1,913 字符（平台付费墙，正文不可全取，已在第 2 段标注）**） |
| 发布主体 | The Wall Street Journal（原始报道方，**本期未能直接抓取原文，经四家独立源转述**）· The Maritime Executive（行业媒体，**直接引用 FBI + USCG 联合声明**）· Tank Transport（行业分析）· AgentBeam（安全厂商博客）· Cydome（海运安全厂商周报）· Ecker Geopolitics / Times Now / Enigma Global（转述）· 官方文件：**USCG Cyber Command + FBI 联合 Maritime Cyber Alert MCA 02-26（2026-09-04）**、**Marshall Islands Ship Security Advisory 08-26（2026-10-30）**、**IMCA Safety Flash 19/26（2026-11-05）**、**FBI + US Secret Service 联合通告 JCSA-20261006-01（2026-10-06）** |
| 发布/更新时间 | WSJ 首发 **2026-11-23** · 主流媒体跟进 **11-24 ~ 11-25** · 本期新信号：**The Telegraph 于 2026-11-29 10:00 GMT 跟进报道**（据 securityboulevard《Daily OT Security News: November 29, 2026》转述，**该站原文 HTTP 403 未取得快照**）· 官方文件时间轴见第 2 段 #12 |
| 采集时间 | 2026-11-30 07:15:18 ~ 07:20:33 |
| 快照 | `raw/snapshots/security/tanker-cyberattacks-analysis-20261125.md` · `fortigate-maritime-mca-20261124.md` · `cydome-mca-0226-20260911.md` · `maritime-executive-tanker-20261122.md` · `tanker-cyberattacks-timeline-20261124.md` · `tanker-cyberattacks-timesnow-20261125.md` · `enigma-fortigate-maritime-20261126.md`（**七个来源，满足安全域双信源要求**） |

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | ⭐⭐⭐ **受影响规模** | WSJ（经四源转述）：「as many as **50** ships carrying oil, liquefied gas, chemicals and other hazardous cargo」；Ecker：「**reported Monday, Nov. 23, 2026**」；Tank Transport：「**50 is an investigative population, not a body count**」 | 四源逐字比对 | ✅ **已核（四源一致）** | ⭐⭐⭐ **库内首条「能源运输侧成规模网络攻击调查」**。⭐⭐⭐ **50 艘必须写成「调查人口」不是逐船确认** —— Tank Transport 明确指出 WSJ 的报告**没有随附逐船清单**，且其分母算术显示 50 艘约为 5,760 艘油轮船队的 **0.87%**（更远小于全球商船队占比）→ **引用必须写「最多 50 艘、最多」** |
| 2 | ⭐⭐⭐ **IT 网被破而 OT 完好的官方样本** | IMCA 安全快报 19/26（经 Tank Transport 与 AInvest 转述）：油轮航行**埃及→加尔维斯顿**途中，**业务计算机的操作系统与存储数据被删除**，**外部邮件与船舶管理应用中断**；**海岸警卫队与 FBI 人员登船**；**检查发现关键 OT 系统未见异常**，损害**被评估为限于业务 IT 网络**；**初始入口仍未确认**，尽管攻击者声称已夺取该船控制权 | Tank Transport 逐字 + AInvest 独立转述一致 | ✅ **已核（双源一致）** | ⭐⭐⭐ **库内首条「入侵成功但物理过程未受影响」的实证** —— **与库内 Danfoss（国家级归因、强制化霜致物理过程改变）、斯洛文尼亚（设定值被改为 100°C）构成三分类中的第三类**。⭐⭐⭐ **这条对我方价值极大**：它给出**一条可证伪的判据** —— **「业务 IT 全面沦陷」不等于「OT 已失守」**，而这个判据此前库内只能靠推测。⭐⭐ **同时它给出了取证分诊的第一个检查点**：**登船/现场检查发现的 OT 异常才是 OT 受影响的可证事实**，不是「网络被攻破」 |
| 3 | ⭐⭐⭐ **官方结论与媒体报道的分歧** | 官方（USCG + FBI，经 Maritime Executive 逐字引用）：「**The measures were designed to ensure the integrity of the vessel's operational and information technology systems following indications that the networks of both vessels were compromised**」「**No operational disruptions, vessel instability, danger to crews, or environmental impacts were reported.**」；Bloomberg（10-05，经 Tank Transport 转述）：调查人员**在 VL Prosperity 的推进系统上发现临时未授权访问的证据**，但**未确定持续时间、也未确立攻击者实际能控制什么** | 官方声明逐字（Maritime Executive 引 FBI + USCG）+ Bloomberg 转述逐字 | ⚠️ **两个读数并存，必须并列** | ⭐⭐⭐ **库内首条「官方现场检查结论 vs 媒体引述的取证结论」并置样本**。⭐⭐⭐ **官方口径明显更保守**（「检查 IT 与 OT 系统以确保完整性」是**措施**，「未报告运营中断」是**在该检查时点未观测到**）→ **两者不是互相矛盾，而是时点与口径不同**。⭐⭐ **库内 11-19 的斯洛文尼亚案正相反**（物理后果确已发生、被员工巡检发现）→ **两案合看得出库内至今最完整的一条 OT 事件分级**：**① 物理过程已被改变（Danfoss / 斯洛文尼亚）；② 网络已破但 OT 经现场检查未见异常（本条）；③ 物理后果由设定值篡改实现且告警失效（斯洛文尼亚）**。⭐⭐ **结论纪律：不得写「OT 已被攻破」，也不得写「攻击者未触及 OT」** |
| 4 | ⭐⭐⭐ **归因被官方否认** | WSJ：伊朗为主要嫌疑，**俄罗斯亦被考虑**；**但一名特朗普政府官员对 WSJ 表示调查人员未发现指向伊朗的证据**，并把**四起**事件描述为「无实际影响的小干扰」；Ecker：「**US authorities have not publicly attributed the attacks to any country**」；Fortinet、伊朗、俄罗斯均未回应置评请求 | 三源逐字比对 | ⚠️ **归因未成立** | ⭐⭐⭐ **库内首条「归因被本国官员公开否认」的样本**。⭐⭐ **与库内 11-19 瑞士 BACS 条的差异要写清**：瑞士那条是**国家级机构确认了案例计数但未具名**（无归因）；本条是**媒体给出嫌疑方向、官方官员当场否认证据** → **「疑似伊朗」与「无证据指向伊朗」必须同段出现**。⭐⭐ 与库内 Danfoss 的**国家级正式归因**（法国归因 Shahid Kaveh）构成完整光谱：**正式归因 / 媒体怀疑但官方否认 / 国家级计数但不具名** |
| 5 | ⭐⭐⭐ **入口：FortiGate** | MCA 02-26（2026-09-04，USCG 网络司令部 + FBI 联合）：**国家行为体在海事运输系统使用的 Fortinet FortiGate 设备上利用漏洞**；引 CISA：**与约 74,000 台 Fortinet 设备（含防火墙与 VPN 网关）关联的凭据已泄露**；攻击手法：**窃取或暴力猜解凭据 + 利用已知漏洞**，随后**横向移动、提权、建立持久化** | 三源逐字（AgentBeam / Cydome / Ecker） | ✅ **已核** | ⭐⭐⭐ **库内首条「能源运输链路 OT 的入口是互联网边界设备」**。⭐⭐⭐ **74,000 与 86,000+ 是两个口径**（前者为 CISA 认定、MCA 引用；后者为 FortiBleed 研究方确认的**可用**凭据数，覆盖 194 国）→ **并列，不得取其一**。⭐⭐ **库内首条「凭据泄露被定性为凭据复用而非漏洞」的样本** —— **没有 CVE、没有补丁，只有改密码** → **与库内 11-28 已立「已打补丁 ≠ 不可利用」构成第三个方向**：那次是**版本线覆盖差异**、这次是**根本不是漏洞**，**第三次是 Cacti 的「配置决定可利用性」** → **库内「不可利用」这个判断至少有三个独立反例**，**资产台账的「已修补」列必须拆成三列**（版本线已覆盖 / 凭据已轮换 / 配置已收敛） |
| 6 | ⭐⭐ **两支已知 CVE 与修复版本线** | CVE-2026-24858：**FortiCloud SSO 认证绕过，CVSS 9.8**，2026-01 起被利用，Fortinet **2026-01-27** 出修复，**同日进 CISA KEV**；受影响含 FortiOS 7.4.0–7.4.10、7.2.0–7.2.12、7.6.0–7.6.5 等，修复版 **7.4.11 / 7.2.13 / 7.6.6**；CVE-2025-25252：**SSL VPN SAML 会话重放，CVSS 4.8**，2025-10 已修，**FortiOS 6.4 无修复、须迁移** | AgentBeam 逐字 + Cydome 交叉 | ✅ **已核（两源）** | ⭐⭐ **CVE-2026-24858 库内未记**（`grep "24858" src/` 无命中）→ **本条补齐库内首个 Fortinet CVE**。⭐⭐ **注意 CVSS 与实际风险的错位**：4.8 分的会话重放在持久化价值上远高于其评分（**攻击者可重开已被删除账号的会话**）→ **排序必须结合暴露面与功能，不得单看 CVSS** |
| 7 | ⭐⭐⭐ **OT 暴露面统计** | USCG 网络司令部：**2025 年记录 42 起 MTS 网络事件，较 2024 年 36 起 +17%**；**OT 出现在 62% 的任务中**（上年 46%）；**OT 测试需求 +35%**；**53% 的初始访问来自钓鱼**；**破解 4,605 个密码**；**识别 273 个已知可利用缺陷** | Maritime Executive 逐字 | ✅ **已核** | ⭐⭐⭐ **库内首条「能源运输侧 OT 暴露面的可量化基线」** —— 库内已有我方侧 WAF 观测，但**没有「行业侧 OT 事件占比」这类基线**。⭐⭐⭐ **「OT 出现在 62% 的任务中」这一条对我方最有价值**：它说明**监管方的 OT 任务是常态而非例外** → **「我方现场是否属于会被专项测试的对象」是一个必须回答的问题**（对应库内 11-29 已立的「资产类别」框架：只有被测试过的资产才知道自己是什么类别）。⭐⭐ **53% 初始访问来自钓鱼 + 4,605 个被破解密码 + 273 个可利用缺陷** → **密码与漏洞是两个独立的失效通道** |
| 8 | ⭐⭐⭐ **远程接入后门占船上检出恶意软件超 60%** | CyberOwl 负责人 Russell Kempley：「**Malware that creates a backdoor or remote access is the most common type of malware**」，估计**占 CyberOwl 检出恶意软件的 60% 以上**；并说明常见模式是**首个攻击者建立立足点后把访问权卖给出价更高的 ransomware 或 data-theft 操作方** | Maritime Executive 逐字 | ✅ **已核** | ⭐⭐⭐ **库内首条「访问中介（access broker）作为独立角色」的证据**。⭐⭐⭐ **与库内 11-19/11-25 已记的「被偷的是身份不是密钥」形成同族但不同层**：库内那条讲的是**身份被偷**；本条讲的是**立足点被商品化转卖** → **两者叠加意味着「拿下一个入口」与「 monetize 这个入口」在攻击链上已彻底分工**，**我方的暴露面治理对象因此是两个：入口与凭据**。⭐⭐ **对我方的直接含义**：**我方站点若被拿下并被挂上远程接入后门，我方可能不是最终受害者而是「中间商」** → **这条与库内 11-15「凭据收割扫描器路径字典命中我方站点」直接咬合**：我方站点本就在被扫描，**若被成功拿下，我方就成了访问中介的商品** |
| 9 | ⭐⭐⭐ **货物系统与业务网共网的取证样本** | Kempley：在**某集装箱船**上，CyberOwl 发现**远程接入恶意软件在业务计算机上**，而**一个货物系统也被不当地接入同一网络**（该系统**处理舱单、计算装载与配重**）；**未发现攻击者瞄准该货物系统的证据**，且恶意软件与物理后果之间**仍隔着若干道屏障**；他称之为「**a very common thing**（远程接入恶意软件）+ **a less common thing（通往 OT 风险的可信通道）**」；另述 CyberOwl **在单艘船上可发现多达 20 个意外接入的设备**（个人设备、摄像头、未经 IT 部门知晓即安装的 IoT 传感器） | Maritime Executive 逐字 | ✅ **已核** | ⭐⭐⭐ **库内首条「共网即通道」的取证级描述** —— 库内已记 EPICS/DER 暴露面、已记 GT13 的管理面被攻破，但**没有任何一条是「现场发现业务网与某个物理系统共用网络」的实拍**。⭐⭐⭐ **这条对我方产品形态的指向极具体**：**我方产品正是「把发、输、配、用、储、充连起来」的角色 → 我方部署本身就会制造「共网」** → **因此我方的隔离设计不能只按「业务系统 vs 现场系统」两分，必须按「哪个物理过程被连进了哪张网」逐条核**。⭐⭐ **Kempley 的分法值得照抄**：「常见的是远程接入恶意软件，不常见的是通往 OT 风险的可信通道」→ **两者要分别度量，不能合并成一个「设备接入风险」指标** |
| 10 | ⭐⭐ **卫星链路边界作为入口类别** | Marshall Islands 安全通告 08-26（2026-10-30，经 SAFETY4SEA 摘要、AgentBeam 转述）：将事件定性为**蓄意针对而非机会性商品恶意软件**；点名的入口类别是**位于卫星通信边界的互联网暴露防火墙、路由器与 VPN 集中器**；设备**常由第三方远程管理**、**可能运行陈旧固件**、**桥楼工作站可能没有端点防护**；FortiGate 与 FortiBleed 被点名为**管理门户凭据暴露的实例**；并明确「**固件升级本身不足以应对凭据可能已失陷**」 | AgentBeam 逐字 | ✅ **已核（经转述，未取得 SAFETY4SEA 原文快照）** | ⭐⭐⭐ **库内首条「卫星链路边界设备」作为 OT 入口类别** —— 库内已记的 OT 暴露面（EPICS、DER、Danfoss 冷柜、CIRCUTOR SCADA）**全部在局域网内**，**没有一条涉及「跨洋卫星链路上的边界设备」**。⭐⭐⭐ **这条对我方的指向比前几条都远**：**我方的光伏站场与集控中心之间的通信、以及站场到云端的接入，其边界设备就是「互联网暴露的防火墙/路由器/VPN 集中器」** → **这恰好是我方与「互联网可达的 OT 资产」之间的唯一必经之路** → **我方必须能回答「我方站场与集控之间、站场与云之间的边界设备清单是什么、有无访客/默认账号、有无第三方远程管理通道」**。⭐⭐ **「固件升级不足以应对凭据失陷」这句话，正是库内 11-28「已打补丁 ≠ 不可利用」在海运侧的原话版本** |
| 11 | ⭐⭐ **合规缺口与时间表** | 外籍船**豁免** USCG 基线网络安全要求；**杠杆在港国控制** —— 自 11 月起检查员可要求船舶整改网络缺陷，**严重时可扣留或拒绝入境**；**MTS 网络安全规则的合规期限（网络安全计划提交与首次强制评估）在 2027 年 7 月**；IACS 统一要求 **E26 / E27** 覆盖 2024-07-01 起签约的新船，**因此大量老旧船队暴露在外** | Ecker 逐字 + AgentBeam 逐字 | ✅ **已核** | ⭐⭐ **库内首条「外籍船豁免导致合规杠杆落在港而非船」的样本** → **对我方的通用含义：在跨境场景里，**合规要求的落点可能是港口国家而非运营方**，我方若为境外项目提供监控/接入服务，**须核对当地是否才是合规义务方**。⭐⭐ **2027-07 这个期限对库内护网方向有意义**：**离我方相关的时间点已不到 8 个月**，且该期限与库内 11-29 已立「护网补丁优先级」是同一类日历型抓手 |
| 12 | ⭐ **完整时间线** | 2026-06-18 CISA 建议加固 Fortinet 设备（约 **74,000** 台凭据暴露）→ 2026-08-21 USCG + FBI 登船首艘（后确认为 VL Prosperity）→ 2026-08-24 第二次登船（LPG 船 Kohaku 为其一）→ 2026-09-04 **MCA 02-26 发布** → 2026-10-05 Bloomberg 报道推进系统未授权访问 → 2026-10-06 FBI + 美国特勤局联合通告 JCSA-20261006-01（FortiBleed）→ 2026-10-30 Marshall Islands 安全通告 08-26 → 2026-11-05 IMCA 安全快报 19/26 → **2026-11-23 WSJ 首发（最多 50 艘）** → 2026-11-29 The Telegraph 跟进 | Ecker 时间线表 + 各源交叉 | ✅ **已核** | ⭐⭐ **库内首条「跨六个月、跨越多个官方文件与一次媒体首发的完整攻击战役时间线」** → **时间线的价值不在事件本身，而在「官方警报（9-04）比媒体首发（11-23）早了 2.5 个月、而船只是 8 月就被登船检查」** → **这个次序说明：当官方已发布针对性警报时，媒体还在当「调查中的大规模事件」报道 —— 因此我方采集管线若只盯媒体报道，会晚于官方警报两个半月**。⭐⭐ **这是一条采集管线级教训** |
| 13 | ⭐ **IMO 的 IT/OT 划分已成文** | 国际海事组织（IMO）**2026-05-28** 网络风险指南**区分 IT（处理信息）与 OT（监测或控制物理过程）**，相关船载系统包括**桥楼设备、货物装卸、压载、推进、电力管理与船岸连接** | Tank Transport 逐字 | ✅ **已核** | ⭐⭐ **库内首条「IT/OT 划分进入国际海事组织级指南」** → 说明**「什么算 OT」在海运侧已有国际共识口径** → 与库内 11-25 已记 77 号文「数字化能碳管理中心」并列，**OT 边界的定义正在从工业侧向运输侧扩展**。⭐⭐ **对我方的具体用处**：船岸连接与推进、压载在船舶侧，而**光伏在能源侧** → **两者在「船—岸—电网」这条链上会相遇** → 我方产品一旦接入船岸数据，**OT 义务边界就跨过来了** |
| 14 | ⚠️ **本期新增信号：Telegraph 跟进** | 据 securityboulevard《Daily OT Security News: November 29, 2026》：**The Telegraph 于 2026-11-29 10:00 GMT 发布跟进报道**，称美方正在调查**涉多至 50 艘**载油、液化气与化学品的船舶的疑似网络攻击；**该报道把「干扰推进或货物制冷」框定为潜在风险、而非已证实的后果**；并明确指出 **AP 描述的 8-21 与 8-24 响应、IMCA 11-05 安全快报**均属**背景而非 11 月 29 日新事件** | 转述核对（该站原文 HTTP 403 未取得） | ⚠️ **本期跟进报道本身没有新增可证事实** | ⭐⭐ **它的价值是「口径纪律」的示范**：**把「潜在风险」与「已证实后果」分开，把「背景事件」与「当日新增」分开** → **这正是库内 11-19 斯洛文尼亚条与 11-26 Danfoss 条一直在做的区分**。⭐⭐ **本次采集中该站 403 未取得快照，故本条以转述方式登记，不作为独立事实来源** |
| 15 | ⚠️ **WSJ 原文未取得** | 全部 50 艘、归因、船只名次等核心数字均经 WSJ 转述获得 | 七个来源中无一取得 WSJ 原文 | ⚠️ **核心事实为多源转述，非一手** | ⭐⭐ **四家独立转述对「最多 50 艘」「伊朗为主要嫌疑但官员称无证据」「四起为轻微干扰」三处表述一致**，**因此可信度较高**；但**逐船清单、逐船时间线始终缺失** → **不得虚构任何船名与时间**。⭐⭐ **库内纪律沿用**：库内 11-19 斯洛文尼亚条对「某次级源独自补出的入侵向量系孤证且与四源冲突 → 不采信」的处理方式同样适用 |

> **核查小结**：本期新增事实 **15 条可核**，其中 **12 条为多源原文直读**（#1–#11 #13）、**2 条为转述核对**（#12 #14）、**1 条为证据等级标注**（#15）。**六条必须写明的边界**：① **50 艘是「调查人口」不是逐船确认，不得写成「50 艘已被攻破」**；② **归因未成立，官方官员明确表示未发现指向伊朗的证据，「疑似伊朗」与「无证据」必须同段出现**；③ **不得写「OT 已被攻破」，也不得写「攻击者未触及 OT」** —— 官方口径是「登船检查 IT 与 OT 系统以确保完整性、该时点未报告运营中断」，Bloomberg 口径是「推进系统发现临时未授权访问证据、但未确立能控制什么」，**两者是时点与口径差异，不是矛盾**；④ **74,000 与 86,000+ 是两个口径（泄露 vs 确认可用），并列不得取其一**；⑤ **FortiBleed 不是漏洞、无 CVE、无补丁，只有改密码**；⑥ **CVE-2025-25252 的 CVSS 4.8 与其持久化价值严重错位，排序不得单看评分**。

---

## 三、原文归档（快照）

| 快照文件 | SHA256 | 抓取时间 | 字节数 | 状态 |
|---|---|---|---|---|
| `raw/snapshots/security/tanker-cyberattacks-analysis-20261125.md` | `71b3f9795b366d6faab58505983e813eb3428dadc52d1885bcdad472cc259783` | 2026-11-30 07:15:18 | 430,182 | ✅ 正文 27,112 字符（唯一逐条拆解「已知 / 未证实」的分析稿） |
| `raw/snapshots/security/fortigate-maritime-mca-20261124.md` | `4dbaad498607d1343a4e52d3a8f46bdc25942e3710129ab597a9a7f245ce31d9` | 2026-11-30 07:18:33 | 599,412 | ✅ 正文 14,839 字符（含 MCA 02-26 条目级复述与修复版本矩阵） |
| `raw/snapshots/security/cydome-mca-0226-20260911.md` | `d954f3e70123ca271d1330bebb35a07e4cc49ef3d7e320b9d75e69477fce489c` | 2026-11-30 07:20:33 | 164,985 | ✅ 正文 4,135 字符（MCA 02-26 要点复述） |
| `raw/snapshots/security/maritime-executive-tanker-20261122.md` | `d64a53e8f9d4fd29682b6bcebec72c96d73386901056a06d9a5c3b98056387ca` | 2026-11-30 07:19:01 | 182,306 | ✅ 正文 9,592 字符（逐字引用 FBI + USCG 声明与 USCG 2025 统计） |
| `raw/snapshots/security/tanker-cyberattacks-timeline-20261124.md` | `d3a84b22ec628a6feb115b4077f58219d0f2c75872cada2e721fa46c1be645ef` | 2026-11-30 07:15:19 | 12,570 | ✅ 正文 3,448 字符（完整时间线表） |
| `raw/snapshots/security/tanker-cyberattacks-timesnow-20261125.md` | `00dddbca9c75af9b2f3358d23c977c91e6974fc2441e79682d3f972c45f66e4f` | 2026-11-30 07:18:33 | 408,849 | ✅ 正文 5,187 字符 |
| `raw/snapshots/security/enigma-fortigate-maritime-20261126.md` | `4b9e243c8d5698eda7a223e40902cb36a665c7799b6dcc62762e68ddedf09bee` | 2026-11-30 07:19:03 | 10,696 | ⚠️ **正文仅 1,913 字符（平台付费墙，仅取到导语段）** |

**关键原文摘录**

> **官方（USCG + FBI）联合声明 —— 经 Maritime Executive 逐字引用**
> > 「**The measures were designed to ensure the integrity of the vessel's operational and information technology systems following indications that the networks of both vessels were compromised.**」
> > 「**No operational disruptions, vessel instability, danger to crews, or environmental impacts were reported.**」
> > 「On **August 21**, U.S. authorities boarded the first of two inbound foreign-flagged commercial vessels after indications their networks had been compromised. **Three days later**, another multi-agency team boarded the second vessel. The Maritime Executive reached out to the FBI which, together with the Coast Guard, confirmed the operations.」

> **USCG 网络司令部 2025 年统计 —— 同源逐字**
> > 「**Coast Guard Cyber Command recorded 42 reported MTS cyber incidents in 2025, up 17 percent from 36 in 2024.**」
> > 「**Operational technology (OT) was included in 62 percent of its cyber missions, compared with 46 percent a year earlier**, while demand for Coast Guard OT testing increased **35 percent**.」
> > 「During 2025 missions, its teams gained initial access through **phishing in 53 percent** of attempts, cracked **4,605 passwords** and identified **273 known exploitable flaws**.」

> **CyberOwl 负责人 Kempley —— 同源逐字**
> > 「**Malware that creates a backdoor or remote access is the most common type of malware**,」他估计**占 CyberOwl 检出恶意软件的 60% 以上**，「Often, the first attacker establishes a foothold and **sells access to another actor for ransomware, data theft, or another objective**.」
> > 「On one container vessel, CyberOwl discovered remote-access malware on business computers while **a cargo system was also improperly connected to that network. The cargo computers receive manifests and calculate loading and weight distribution**… 「**We're talking about a very common thing,**」即远程接入恶意软件，「**and a less common thing, which is a credible pathway to an OT risk.**」」

> **IMCA 安全快报 19/26（经 Tank Transport 逐字）**
> > 「A November 5 safety notice from the International Marine Contractors Association describes a different account: an unnamed member's oil tanker suffered an incident during a voyage from **Egypt to Galveston**. **Operating systems and stored data were deleted from business computers, disrupting email and vessel-management applications.** A subsequent federal boarding added delay. IMCA characterized the damage as consistent with a **destructive wiper** attack. It said **inspections found no abnormalities in key operational-technology systems** — the systems that monitor or control physical equipment — and assessed the damage as **confined to the business IT network**. **The initial entry point remained unconfirmed, despite an attacker's claim to have seized control.**」

> **Bloomberg 口径（经 Tank Transport 逐字）**
> > 「An October 5 Bloomberg report… said investigators had found evidence of **temporary unauthorized access to the propulsion system of the VL Prosperity**. The report left unresolved **how long that access lasted and what the intruders could control**… The report did not establish **what commands, if any, were issued or whether equipment responded.**」

> **MCA 02-26 与 FortiBleed（AgentBeam 逐字）**
> > 「**Maritime Cyber Alert MCA 02-26 (September 4, 2026)** Secondary maritime bulletins attribute MCA 02-26 to **USCG Cyber Command and the FBI**, warning that nation-state actors target FortiGate devices on vessels and shore MTS facilities.」
> > 「**Firmware upgrade alone is insufficient when credentials may already be burned.**」
> > 「**CVE-2026-24858 is a CVSS 9.4 authentication bypass in FortiCloud SSO**」（另一来源记为 9.8）· 「**CVE-2025-25252**… FortiOS SSL VPN sessions don't properly expire, so an attacker holding a captured SAML record can reopen a session — **even for an admin account that has since been deleted.**」
> > 「**Ship Security Advisory No. 08-26 (October 30, 2026)**… **Internet-facing firewalls, routers, and VPN concentrators at the satcom boundary are the cited entry class.** Equipment is often managed remotely by third parties, may run stale firmware, and may lack endpoint AV on bridge workstations.」

> **归因与官方否认（Ecker / Times Now 逐字）**
> > 「**Iran is the primary suspect, but U.S. investigators have not established who carried out the attacks** and also consider Russia a possible culprit… **a Trump administration official told the Journal that the U.S. has found no evidence of Iranian involvement.**」
> > 「The official described four incidents as **minor disruptions with no significant consequences**.」

> **IMO 的 IT/OT 划分（Tank Transport 逐字）**
> > 「The **International Maritime Organization's May 28, 2026, cyber-risk guidelines distinguish information technology, which handles information, from operational technology, which monitors or controls physical processes.** Relevant shipboard systems include **bridge equipment, cargo handling, ballast, propulsion, power management, and ship-to-shore connections.**」

---

## 四、概要提取

- ⭐⭐⭐ **库内首条「能源运输（海运）侧成规模网络攻击调查」**：美国当局调查**最多 50 艘**载油、液化气与化学品船舶遭入侵，入口指向**未打补丁的 Fortinet FortiGate**；**50 艘是调查人口，不是逐船确认**（约占 5,760 艘油轮船队 0.87%）。
- ⭐⭐⭐ **库内首条「业务 IT 全面沦陷而 OT 经现场检查完好」的实证**：IMCA 安全快报 19/26（11-05）—— 埃及→加尔维斯顿油轮**业务计算机操作系统与存储数据被删、邮件与船舶管理中断**，而**登船检查关键 OT 系统未见异常、损害限于业务 IT 网络、初始入口始终未确认**。
- ⭐⭐⭐ **库内首条「官方现场检查结论 vs 媒体引述结论」并置**：USCG + FBI 称**无运营中断、无失稳、无船员危险、无环境影响**；Bloomberg（10-05）称**VL Prosperity 推进系统发现临时未授权访问证据、但未确立能控制什么** → **两者是时点与口径差异，不是矛盾**。
- ⭐⭐⭐ **库内首条「归因被本国官员公开否认」**：媒体指伊朗为主要嫌疑、俄罗斯亦在考虑，**但白宫官员明确称调查人员未发现指向伊朗的证据**，并把其中四起描述为「无实际影响的小干扰」。
- ⭐⭐⭐ **库内首条「卫星链路边界设备」作为 OT 入口类别**（库内既有 OT 暴露面全在局域网内）：通告 08-26 点名**互联网暴露的防火墙/路由器/VPN 集中器位于卫星链路边界**、常被第三方远程管理、固件陈旧、桥楼工作站无端点防护。
- ⭐⭐⭐ **库内首条「共网即通道」实拍取证**：集装箱船**远程接入恶意软件所在的业务电脑与货物装载系统共用网络**（该系统处理舱单、计算装载与配重）——**未发现攻击者瞄准它的证据，但通道存在**；CyberOwl 另称单船可发现**多达 20 个**意外接入设备。
- ⭐⭐⭐ **库内首条「能源运输侧 OT 暴露面统计基线」**：2025 年 **42 起** MTS 网络事件（+17%）、**OT 出现在 62% 的任务**（上年 46%）、**OT 测试需求 +35%**、**53% 初始访问来自钓鱼**、**破解 4,605 个密码**、**273 个可利用缺陷**。
- ⭐⭐ **「已修补 ≠ 不可利用」的第三个反例**：FortiBleed 被定性为**凭据复用而非漏洞** → **无 CVE、无补丁，只有改密码**；「固件升级本身不足以应对凭据可能已失陷」为官方通告原话。
- ⭐⭐ **「打补丁 ≠ 不可利用」在海运侧的第二支 CVE 与严重错位**：CVE-2026-24858（FortiCloud SSO 绕过、CVSS 9.8、已进 KEV、1-27 修复）与 CVE-2025-25252（SAML 会话重放、**CVSS 仅 4.8**，但可**重开已删除管理员的会话**、**FortiOS 6.4 无修复**）→ **评分与持久化价值严重错位**。
- ⭐⭐ **库内首条「访问中介」角色**：远程接入后门占船上检出恶意软件 **60%+**，常见模式是**首个攻击者建立足点后把访问权转卖给出价更高的勒索或数据窃取方** → 与库内 11-15「我方站点正被扫描器命中」直接咬合：**我方可能被拿下后成为中间商**。
- ⭐⭐ **合规杠杆落在港国而非船**：外籍船**豁免** USCG 基线要求，杠杆是**港国控制**（可扣留或拒绝入境）；**MTS 规则首个期限在 2027 年 7 月**（距今不到 8 个月）；IACS E26/E27 只覆盖 2024-07-01 后签约新船。
- ⭐ **IMO 2026-05-28 指南已把 IT/OT 划分写进国际规则**，相关系统含桥楼设备、货物装卸、压载、推进、电力管理与**船岸连接** → **OT 义务边界正在从工业侧向运输侧扩展**。

---

## 五、主要观点

**原文主张**
- WSJ：美方调查最多 50 艘载危险品的商业船舶遭网络攻击，伊朗为主要嫌疑（俄罗斯亦被考虑），但**政府官员称未发现证据指向伊朗**，四起为「无实际影响的小干扰」；部分船员收到炸弹威胁、赎金要求与「不要运输美国产品」的警告；**攻击者利用 Fortinet 路由器/网络设备漏洞**，这些设备把船舶的 OT 与通信网连在一起。
- USCG + FBI：8 月两次登船是**为核查 IT 与 OT 系统完整性**而采取的措施；**未报告运营中断、船舶失稳、船员危险或环境影响**；9 月 4 日与 FBI 联合发布 MCA 02-26，警告国家行为体利用 FortiGate，并引用 CISA「约 74,000 台设备凭据泄露」。
- MCA / 行业通告：初始访问靠**窃取或暴力猜解的凭据 + 已知漏洞**，随后横向移动、提权、建立持久化；**互联网暴露的防火墙/路由器/VPN 集中器（卫星链路边界）是入口类别**；**固件升级不足以应对凭据已失陷**；处置建议为打补丁、查防火墙与 VPN 日志、重置凭据、强制 MFA、替换 EOL 设备、**验证 IT/OT 分段**。
- IMCA：油轮业务计算机被擦除，**OT 检查未见异常**，损害限于业务 IT 网络，**初始入口未确认**。
- Bloomberg：VL Prosperity 推进系统有临时未授权访问证据，**但持续时间与可控范围未确立、也未证明发出过任何指令**。
- CyberOwl：远程接入后门是最常见恶意软件（60%+），**访问权被转卖**是常见变现方式；货物系统与业务网共网是「常见 + 不常见」的组合。

**我方判断**
- ⭐⭐⭐ **这条情报对我方最有价值的不是「50 艘船被黑」，而是它第一次给出了「网络被攻破」与「物理过程受影响」之间的可证伪分界** —— IMCA 样本里**业务 IT 被彻底摧毁（操作系统与数据被删、邮件与船舶管理中断）而关键 OT 系统经登船检查未见异常**，Bloomberg 样本里**推进系统出现临时未授权访问但未确立可控范围**。**两案合看，库内终于有了一条能写进我方方法论的取证纪律**：**「OT 受影响」的证据等级是三级的 —— ① 物理后果已发生并被观测（丹佛斯：化霜被强制改变；斯洛文尼亚：设定值被改）；② 现场检查发现 OT 异常（本条是反例：无异常）；③ 仅有网络层或媒体层推断（本条：Bloomberg 口径）**。**库内 11-19 斯洛文尼亚条立的「告警是否覆盖实测值还是也覆盖设定值」那一问，与本条合起来才构成完整的 OT 事件判别框架** → **我方的 OT 事件台账必须有「影响证据等级」列，而不能只有「是/否受影响」**。
- ⭐⭐⭐ **「卫星链路边界设备是入口类别」这一条，其指向比我方的直觉更具体**：库内已记的 OT 暴露面（EPICS、DER、Danfoss 冷柜、CIRCUTOR）**全部在站内局域网**，而本条点名的入口是**互联网可达的防火墙/路由器/VPN 集中器**。**我方站场与集控之间、站场与云之间的边界设备，就是这个类别** —— **它是「我方」与「互联网可达的 OT 资产」之间唯一的必经之路**。⭐⭐⭐ **因此本条给台账补上了一个此前库内完全没有的资产类别：「跨域边界设备（站场 ↔ 集控 ↔ 云）」**，且它同时具备三个高危属性：**互联网可达 / 常由第三方远程管理 / 承载全网凭据** → **台账这一类别的第一问必须是「这些设备有没有访客/默认账号、有无第三方远程管理通道、凭据在哪」**。
- ⭐⭐⭐ **「固件升级不足以应对凭据已失陷」必须写进我方资产台账的字段结构** —— 库内至此「不可利用」这个判断已有三个独立反例：**版本线覆盖不一致**（库内 11-27 GeoServer）、**根本不是漏洞而是凭据复用**（FortiBleed）、**配置决定可利用性**（Cacti guest）。→ **台账的「已修补」一列必须拆为三列：版本线已覆盖 / 凭据已轮换 / 配置已收敛**，**且三列须分别标注时点**（凭据轮换的时点比补丁时点更关键，而它恰恰最容易被漏记）。
- ⭐⭐⭐ **「访问中介」这条对我方的紧迫性高于其新闻价值**：库内 11-15 已记**我方站点确实正被凭据收割扫描器命中**，而本条证明**「拿下入口后转手变现」是攻击链上的标准动作** → **我方若被成功拿下并被挂上远程接入后门，我方可能不是最终受害者，而是中间商** → **这一条直接改变了「我方站点被扫描」这件事的优先级**：它不再只是「暴露面卫生问题」，而是**「我方可能被用作攻击链的一环」**。⭐⭐ **可执行动作**：把我方站点的**远程接入后门/异常外联**纳入监控视野，而不只是「是否被打到」—— 库内 11-15 的扫描器命中记录已说明攻击面暴露是事实。
- ⭐⭐ **「货物系统与业务网共网」这条是对我方产品形态最直接的警告**：我方产品的职责就是把发、输、配、用、储、充连起来 —— **我方部署本身就在制造「共网」** → **隔离设计不能停在「业务系统 vs 现场系统」的二分，必须逐条核「哪个物理过程被连进了哪张网、那张网有没有访客面、有没有第三方维护通道」**。⭐⭐⭐ **并且 Kempley 的分法要照抄进我方指标体系**：「**常见的**是远程接入恶意软件，**不常见的**是通往 OT 风险的可信通道」→ **两者必须分别度量**，因为**前者决定我们被黑几次，后者决定被黑一次会怎样**；库内至今的暴露面指标（如 DER/EPICS 计数）全部是「有多少暴露面」这一类**数量型**指标，**没有一条衡量「暴露面到物理过程之间的连通性」** —— 这是本条指出的、我方指标体系的第二个缺口（第一个是 11-29 立的「资产类别未知」）。
- ⭐⭐ **「62% 的任务涉及 OT」是一条应当被认真对待的基线**：它说明**监管方的 OT 专项测试是常态** → **「我方现场属于会被专项测试的对象吗」是一个必须回答的问题**，而不是等到被通知。对应库内 11-29 已立的资产类别框架：**只有被测试过的资产才知道自己是什么类别**。
- ⭐⭐ **「53% 初始访问来自钓鱼 + 4,605 个被破解密码 + 273 个可利用缺陷」说明密码与漏洞是两个独立失效通道**，二者不可互相替代 —— 我方若只做漏洞管理，等于只堵了 47% 的入口。
- ⭐ **归因这条的处理必须严格**：**「疑似伊朗」与「官员称无证据」必须同段出现**，且**与库内丹佛斯（法国正式归因某组织）构成完整光谱** —— 我方对外引用时**不得把媒体的嫌疑方向写成攻击方**。同理**不得写「50 艘被攻破」**，只能写「调查涉及最多 50 艘」。
- ⭐ **IMO 已把 IT/OT 划分写进国际指南（含船岸连接）** → **OT 义务边界正在从工业侧向运输侧扩展** → 我方产品一旦接入船岸数据、或为跨境项目提供接入服务，**须核对当地是否才是合规义务方**（外籍船豁免 USCG 基线、杠杆在港国控制就是这个结构的样本）。
- ⭐⭐ **一条采集管线级教训（本条最可复用的部分）**：**官方警报（MCA 02-26，09-04）比媒体首发（WSJ，11-23）早了 2.5 个月，而船只在 8 月就已被登船检查** → **我方采集管线若只盯媒体报道，会比官方警报晚两个半月**。⭐⭐⭐ **这条与库内 11-28 已立的「凡涉『工作日/周末/窗口期』必须用日历工具核对」是同一类纪律** —— 前者管日期计算，后者管**信源优先级**：**凡某机构已发布针对性安全通告（ICS advisory / CERT 警报 / 行业安全通告）的事件，采集必须优先取该官方通告，而非媒体转述**。**MCA 02-26 有两个直接可取的一手源（Cydome 周报、AgentBeam 复述）且都免费可抓 —— 本期证明「官方通告在本次采集窗口内是可获取的」**。

---

## 六、参考意义

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| 网络安全（资产台账 · 新增资产类别） | ① 通告 08-26 点名**互联网暴露的防火墙/路由器/VPN 集中器（卫星链路边界）**为入口类别，**常由第三方远程管理、固件陈旧**；② 该类设备承载**全网凭据**（FortiBleed 波及约 74,000 台 / 确认可用凭据 86,000+ / 194 国）；③ 库内 11-29 已立「管理面/策略下发面」「可观测性/告警面」两个待核实资产类别候选，**本条提供第三个：跨域边界设备** | ✅ **进评审**（方向级）。落点：**资产台账新增第三类「跨域边界设备（站场 ↔ 集控 ↔ 云 / 站场 ↔ 站场）」**，并与库内 11-29 的另两类合并为一张表；该类字段固定四项：**① 互联网可达性与访客/默认账号；② 第三方远程管理通道与凭据持有方；③ 凭据是否已轮换及其时点；④ 固件版本与是否在受影响版本线内**。**并新增第四类待核实资产类别「共网连接点（现场物理系统与业务网的共用网络）」**（依 IMCA 与 CyberOwl 样本）。**不新开产物** |
| 网络安全（整改字段结构） | ① **「固件升级本身不足以应对凭据可能已失陷」**（官方通告原话）；② FortiBleed 被定性为**凭据复用而非漏洞** → 无 CVE、无补丁，只有改密码；③ 库内既有反例：11-27「版本线覆盖不一致」、11-30「配置决定可利用性」（Cacti） | ✅ **进评审**（方向级）。落点：**资产台账「已修补」一列拆为三列 —— 版本线已覆盖 / 凭据已轮换 / 配置已收敛，各自标注时点**；**且明确「凭据轮换时点」为优先字段**（FortiBleed 的教训是补丁解决不了凭据失陷，而凭据失陷无法从版本号看出）。**不新开产物** |
| 网络安全（暴露面指标结构） | ① CyberOwl 分法：**常见的是远程接入恶意软件，不常见的是通往 OT 风险的可信通道**；② 实拍样本：货物装载系统与业务电脑共网（处理舱单、计算装载与配重），**未发现攻击者瞄准证据但通道存在**；③ 单船可发现**多达 20 个**意外接入设备；④ 库内既有 OT 暴露面指标（DER/EPICS 计数）全为数量型，**无一条衡量「暴露面到物理过程的连通性」** | ✅ **进评审**（方向级）。落点：**暴露面指标新增「连通性维度」** —— 把「有多少暴露面」与「有多少条通往物理过程的连通路径」**分成两个指标**，后者按「哪个物理过程被连进了哪张网」逐条登记；**并登记「共网连接点」为独立对象**。**不新开产物** |
| 网络安全（优先级排序） | ① CVE-2025-25252 **CVSS 仅 4.8**，但可**重开已删除管理员的会话**、**FortiOS 6.4 无修复**；② CVE-2026-24858 **CVSS 9.8** 且已进 KEV；③ 库内 11-30 已立「未认证路径须核对厂商评分对应变体」的同型纪律 | ✅ **进评审**（方向级）。落点：**补丁优先级排序规则增一条**：「**排序不得单看 CVSS，须结合暴露面、可达性与持久化价值**；会话/凭据类缺陷即使评分中等亦须前置」；**并明确「EOL 且无修复分支」须单列为最高处置档**（FortiOS 6.4）。**不新开产物** |
| 网络安全（站点被攻击后的角色） | ① 远程接入后门占船上检出恶意软件 **60%+**；② **首个攻击者建立足点后把访问权转卖给出价更高的勒索/数据窃取方**；③ 库内 11-15 已记**我方站点确被凭据收割扫描器命中** | ✅ **进评审**（方向级）。落点：**我方站点监控目标增「被拿下后是否被挂远程接入后门 / 是否有异常外联」**，不再只看「是否被打到」；并明确**记录「我方是否可能成为他人攻击链的一环」这一风险**（库内 11-15 的扫描器命中记录已使该风险具备事实基础）。**不新开产物** |
| 护网 | ① **OT 出现在 62% 的 USCG 网络任务中**（上年 46%）、**OT 测试需求 +35%**、2025 年 **42 起** MTS 网络事件（+17%）；② **53% 初始访问来自钓鱼**、**4,605 个密码被破解**、**273 个可利用缺陷**；③ **MTS 网络安全规则首个期限在 2027 年 7 月**（距今不到 8 个月），**IACS E26/E27 只覆盖 2024-07-01 后签约新船**；④ 外籍船**豁免** USCG 基线要求，**杠杆在港国控制**（可扣留或拒绝入境） | 🟡 **观察项**。落点：**护网优先级表新增「行业监管方 OT 测试强度」一列参考**（含「监管方测试是常态」这一事实），并登记 **2027-07 MTS 合规期限**为可跟踪日历项；**口令与漏洞须作为两个独立失效通道分别度量**（53% vs 47%）。**不产产物** |
| 网络安全（信源优先级纪律） | ① **官方警报 MCA 02-26（2026-09-04）早于媒体首发 WSJ（2026-11-23）达 2.5 个月**，而船只 8 月已被登船检查；② 官方通告在本次采集窗口内**确实可免费抓取**（Cydome 周报、AgentBeam 复述） | ✅ **进评审**（方向级 · 采集管线）。落点：**采集管线新增信源优先级规则** —— 「**凡某机构已发布针对性安全通告（ICS advisory / CERT 警报 / 行业安全通告）的事件，采集必须优先取该官方通告原文，而非媒体转述**」；并登记本条为该规则的**首个实证样本**。**不新开产物** |
| 等保 | 无可证事实 —— 本条不涉及等级保护测评项、备案义务、定级要求或密码合规期限 | ❌ **不适用** —— 不做形式化挂钩 |
| 隐私保护 | 无可证事实 —— 涉及舱单、配重、船员手机收到的威胁信息与港口国扣留权，但**未给出个人信息处理、数据出境或分类分级的具体要求** | ❌ **本阶段不转评审** —— 无个人信息处理场景的一手材料，登记跟踪 |
| 信创 | 无可证事实 —— 全文未点名任何信创目录、国产化替代或供应链自主要求 | ❌ **不适用** —— 不做形式化挂钩 |

---

## 七、总结输出

**一句话结论**：**美方调查的「最多 50 艘商业船舶遭网络攻击」是库内首条能源运输（海运）侧的成规模攻击调查**（WSJ 11-23 首发，**The Telegraph 11-29 跟进**），入口指向**未打补丁的 Fortinet FortiGate**（USCG 网络司令部 + FBI 联合 **MCA 02-26**，2026-09-04，引 CISA 认定**约 74,000 台** Fortinet 设备凭据泄露）—— ⭐⭐⭐ **但本条真正的价值不在规模，而在于它第一次为库内提供了「网络被攻破」与「物理过程受影响」之间的可证伪分界**：**IMCA 安全快报 19/26 记录一艘埃及→加尔维斯顿油轮的业务计算机操作系统与存储数据被删、外部邮件与船舶管理中断，而登船检查「关键 OT 系统未见异常」、损害被评估为限于业务 IT 网络、初始入口始终未确认**（与库内丹佛斯、斯洛文尼亚构成**完全相反的第三类**），而 Bloomberg（10-05）另称在 **VL Prosperity 推进系统**上发现临时未授权访问证据但**未确立持续时间与可控范围** —— **官方口径（USCG + FBI：无运营中断、无失稳、无船员危险、无环境影响）与媒体口径是时点与措辞差异，不是矛盾**，⭐⭐⭐ **两者合看才使库内 11-19 斯洛文尼亚条立的「OT 事件判别框架」完整**：**「OT 受影响」必须有证据等级 —— ① 物理后果已发生并被观测（丹佛斯强制化霜、斯洛文尼亚设定值被改）；② 现场检查发现 OT 异常；③ 仅网络层或媒体层推断** → **我方 OT 事件台账必须增「影响证据等级」列，不能只有「是/否受影响」**。⭐⭐⭐ **对我方最具体的指向是通告 08-26 点名的入口类别 ——「互联网暴露的防火墙/路由器/VPN 集中器位于卫星链路边界、常由第三方远程管理、固件陈旧」**：库内已记的 OT 暴露面（EPICS、DER、丹佛斯冷柜、CIRCUTOR）**全部在站内局域网内**，而**跨域边界设备正是我方站场与集控、站场与云之间唯一的必经之路** → **台账须新增第三个资产类别「跨域边界设备」，固定四问：互联网可达性与访客/默认账号、第三方远程管理通道与凭据持有方、凭据是否已轮换及时点、固件是否在受影响版本线内**；并新增第四类「**共网连接点**」—— 依 CyberOwl 实拍（货物装载系统与业务电脑共网、**未发现攻击者瞄准证据但通道存在**，单船可发现多达 20 个意外接入设备）。⭐⭐⭐ **「已修补 ≠ 不可利用」现在有三个独立反例**：版本线覆盖不一致（库内 11-27）、**根本不是漏洞而是凭据复用**（FortiBleed，无 CVE 无补丁，官方原话「固件升级本身不足以应对凭据可能已失陷」）、**配置决定可利用性**（Cacti guest）→ **台账「已修补」一列必须拆为「版本线已覆盖 / 凭据已轮换 / 配置已收敛」三列并各自标时点，其中凭据轮换时点最关键也最易漏记**。⭐⭐⭐ **一条紧迫性高于新闻价值的事实**：远程接入后门占船上检出恶意软件 **60%+**，常见模式是**首个攻击者建立足点后把访问权转卖给出价更高的勒索或数据窃取方**，而库内 11-15 已记**我方站点确被凭据收割扫描器命中** → **我方若被拿下并挂上远程接入后门，可能不是最终受害者而是中间商** → **我方站点监控目标必须从「是否被打到」扩到「是否被挂后门 / 是否有异常外联」**。⭐⭐ **采集管线级教训（最可复用）**：**官方警报（MCA 02-26，09-04）比媒体首发（WSJ，11-23）早 2.5 个月，而船只在 8 月已被登船检查** → **采集必须优先取官方安全通告原文而非媒体转述**，且本次证明该官方通告**确实可免费抓取**（Cydome 周报 + AgentBeam 复述两个独立源）。⭐ **另登记两条纪律**：**归因必须写「媒体指伊朗为主要嫌疑 + 官员称未发现证据」的双读数**（与库内丹佛斯的正式国家级归因、瑞士 BACS 的国家级计数不具名构成完整光谱）；**「50 艘」是调查人口不是逐船确认**（约占 5,760 艘油轮船队 0.87%），**不得写成「50 艘被攻破」**。⭐⭐ **另两条对我方有实际影响的次级事实**：**CVE-2025-25252 的 CVSS 仅 4.8 却可重开已删除管理员的会话、且 FortiOS 6.4 无修复** → **排序不得单看 CVSS，EOL 无修复分支须单列最高处置档**；**外籍船豁免 USCG 基线要求、杠杆在港国控制（可扣留或拒绝入境），且 MTS 规则首个期限在 2027 年 7 月**（距今不到 8 个月）→ **跨境项目中「合规义务方可能是港口国而非运营方」**。⚠️ 三条边界：**本条核心事实为多源转述 WSJ 原文未取得，逐船清单始终缺失，不得虚构船名与时间**；**归因未成立**；**不得写「OT 已被攻破」，也不得写「攻击者未触及 OT」**。

**落地去向**
- [ ] 产品特性 —— 无（属方向级暴露面与整改字段结构，不下沉到产品特性）
- [ ] 需求变更 —— 资产台账「已修补」列拆为三列（版本线已覆盖 / 凭据已轮换 / 配置已收敛，各标时点）；补丁优先级排序规则增「不单看 CVSS + EOL 无修复分支单列最高档」；暴露面指标新增「连通性维度」与「共网连接点」对象
- [ ] 专项整改 —— 台账新增「跨域边界设备」与「共网连接点」两个资产类别（与 11-29 已立的两类合并成一张表）；我方站点监控目标增「被挂远程接入后门 / 异常外联」；采集管线增信源优先级规则「官方安全通告优先于媒体转述」

**待决问题**（供后续评审）
1. **我方站场 ↔ 集控 ↔ 云之间的边界设备清单**（型号、暴露面、访客/默认账号、第三方远程管理通道、凭据轮换时点、固件版本）—— **库内无任何证据，须自查**
2. **我方是否存在「现场物理系统与业务网共用网络」的共网连接点**（对应货物系统与业务电脑共网样本）—— 自查项
3. **我方站场与集控之间的通信是否经过卫星链路**，若经过则该边界设备属公告点名的入口类别 —— 自查项
4. **我方现场是否属于会被监管方 OT 专项测试的对象**（OT 出现在 62% 的监管任务中）—— 自查项
5. **我方资产中是否存在「FortiOS 6.4 等 EOL 且无修复分支」的版本线** —— 自查项，须单列最高处置档
6. **WSJ 原文与逐船清单** —— 未取得；**在取得前不得引用任何船名与逐船时间**
7. **2027-07 MTS 网络安全规则期限是否适用于我方境外项目** —— 须核对当地合规义务方（外籍船豁免、杠杆在港国控制的结构可能同样适用于我方）

---

## 参考链接

- [Tank Transport：Oil Tanker Cyberattacks — What's Known About the Threat to Energy Shipping](https://tanktransport.com/2026/11/oil-tanker-cyberattacks)
- [AgentBeam：FortiGate Maritime Tanker Attacks — FortiBleed, CVE-2026-24858, and WSJ Probe](https://agentbeam.com/blog/fortigate-maritime-tanker-cyberattacks-fortibleed-november-2026)
- [Cydome：Maritime Cybersecurity Bulletin – September 11th, 2026（MCA 02-26 要点）](https://cydome.io/maritime-cybersecurity-bulletin-september-11th-2026)
- [The Maritime Executive：When the Hacker Comes Aboard（USCG + FBI 声明与 USCG 2025 统计）](https://maritime-executive.com/magazine/when-the-hacker-comes-aboard)
- [Ecker Geopolitics：US Probes Possible Iranian Role in Tanker Cyberattacks on Up to 50 Ships（完整时间线）](https://eckergeopolitics.com/news/iran-suspected-cyberattacks-50-ships-fortinet-wsj-2026-11-24)
- [Times Now：Iran Suspected Of Hacking Up To 50 Commercial Ships As US Launches Investigation](https://www.timesnownews.com/world/us/us-news/iran-suspected-of-hacking-up-to-50-commercial-ships-as-us-launches-investigation-article-156566291)
- [Enigma Global：Nation-State Hackers Target Commercial Ships by Exploiting Fortinet FortiGate Vulnerabilities（付费墙，仅导语）](https://www.enigma-global.com/preview/news/50432)
- [库内相关：丹佛斯 AK-SM 制冷控制器案卷（物理过程被操纵 · 国家级正式归因）](./danfossAksmRefrigerationCampaign-2026-11.md)
- [库内相关：斯洛文尼亚 Tolmin 冷库设定值被改为 100°C（设定值篡改致告警语义失效）](./tolminFreezerSetpointManipulation2026-2026.md)
- [库内相关：凭据收割扫描器路径字典命中我方站点（2026-11-15）](./credentialHarvestProbePaths-2026-11.md)
- [库内相关：EPICS 工控漏洞 + 光伏 DER 暴露面（2026-11）](./epicsDerExposure-2026-11.md)
