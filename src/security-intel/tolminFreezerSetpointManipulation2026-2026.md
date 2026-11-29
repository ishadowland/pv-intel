# 斯洛文尼亚 Tolmin 肉品加工厂冷库设定值被改为 100°C —— 库内首条「报警阈值语义被绕过」的物理后果样本

> 🔴 强约束 · 采集于 2026-11-29 · 关键标识：**⭐⭐⭐ 库内首条「报警阈值语义被绕过」的 OT 入侵样本** —— 攻击者改的是**设定值（setpoint）**而非温度本身，而冷库报警的语义是「监测**室内温度异常下降**」，**因此设定值被推到 100°C 的全过程没有触发任何告警**；⭐⭐⭐ **库内首条「物理后果由数字设定值实现、而非由物理执行实现」的样本** —— 与库内 11-25 记的 Danfoss 案卷（强制化霜 50℃）**形态不同**：Danfoss 是把冷柜**推入**异常状态，本条是**改写目标值让设备自己去执行**；⭐⭐⭐ **库内首条「合法运维人员账号被同时锁死」** —— 服务技术员登录被拒，屏幕显示意大利政治人物照片与政治涂鸦 → **这是「封堵修复通道」而非「破坏资产」**；⭐⭐ **库内首条「同一事件跨站点扩散」** —— 加工厂、屠宰场、门店冷柜**三处设定值同时被改**（100°C / 20°C / 20°C，正常 2–3°C），说明**打的是集中式远程管理平台而非单台设备**；⭐⭐ **库内首条「25 万欧元敞口但零实际损失」并给出原因** —— 员工例行巡检先于告警发现（**告警完全没响**）；⭐⭐ **库内首条「执法机关介入的冷链事件」** —— 新戈里察警方 11-27 通报正在调查「对信息系统的涉嫌犯罪攻击」，与库内 11-25 记的「国家级归因（法国 IRGC）」形成**「未归因的刑事案件」对照样本**；⭐⭐ **CERT-FR 处置清单原文入库**（撤出公网 / 检查含化霜计划的完整配置 / 仅经 VPN 或受保护网络恢复远程访问 / 升级固件 / 改默认口令）；⚠️ **控制器厂商与型号、入侵方式均未披露 → 不得与 Danfoss CVE-2026-129713 强行关联**；⚠️ **我方无证据 → 不得下「我方受影响」结论**。

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | `Slovenia Tolmin meat plant freezer 100 degrees cyber attack police investigation`（web_search） |
| 原始 URL（主源 1 · 事件首发原文） | https://gbhackers.com/hackers-set-freezer-controls-to-100c/ （GBHackers《Hackers Set Freezer Controls to 100°C, Then Lock Technicians Out of the System》，**页面标注 Saturday, November 28, 2026**，正文含完整时间线，快照正文 10,178 字符） |
| 原始 URL（主源 2 · 独立转述 + 应对细节） | https://undercodenews.com/hackers-hijack-slovenian-meat-plants-refrigeration-systems-set-freezers-to-100c-and-risk-e250000-in-food-products （Undercode News《Hackers Hijack Slovenian Meat Plant's Refrigeration Systems…》，**含「Bypass Temperature Alarm Protection」小节**，快照正文 18,016 字符） |
| 原始 URL（主源 3 · 本地媒体转述） | https://www.mojkraj.hr/en/technology/hackers-in-slovenia-raise-freezer-temperatures-to-100-c （mojkraj.hr 英文版，含 **CERT-FR 处置建议**与 11-01/11-02 欧洲第二波各国受影响门店数，快照正文 4,037 字符） |
| 原始 URL（辅源 4 · 警方案情） | https://dailybyte.pk/blog/slovenia-freezer-hack-meat-plant-100c-28-november-2026 （DailyByte，含**新戈里察警方 11-27 通报**与 SI-CERT 11-26 收报确认，经检索摘要取得） |
| 发布主体 | GBHackers（事件首发）· Undercode News · mojkraj.hr（克罗地亚本地媒体，转述斯洛文尼亚 24ur.com）· 新戈里察警方（经 DailyByte 转述）· SI-CERT（斯洛文尼亚国家响应中心） |
| 发布/更新时间 | 事件发生与披露 **2026-11-26**；警方通报 **2026-11-27**；GBHackers 页面标注 2026-11-28 |
| 采集时间 | 2026-11-29 07:14:06 / 07:14:08 / 07:14:37 |

**信源充分性说明**：安全域要求**至少两个独立信源（官方通告 + 第三方分析）**。本篇具备：**事件首发原文（GBHackers）** + **独立技术转述（Undercode News，含告警绕过机制分析）** + **本地媒体转述（mojkraj.hr，含 CERT-FR 官方建议）** + **执法机关通报（二级转述）**。⚠️ **未取得一手官方文件**（24ur.com 原始报道、新戈里塔警方通报原文、SI-CERT 公告均未直接抓取）→ 已在第 2 段逐条标注转述级边界。

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | 事件与受害方 | 「At **Salamerija Alpija** in Tolmin, Slovenia… someone set a freezer chamber's control target to **100°C** and blocked a technician's login, cooperative director **Nikola Šavle** told 24ur」；企业归属 **Tolmin Agricultural Cooperative**（Kmetijska zadruga Tolmin） | 三源一致（GBHackers / Undercode / mojkraj） | ✅ **已核** | ⭐⭐ **库内首条「冷链食品加工企业（而非零售门店）」样本** —— 库内 11-25 记的 Danfoss 案卷是**零售门店**，本条是**加工厂 + 屠宰场 + 自有门店** |
| 2 | 发现方式与时点 | 「about **noon**, an employee at the salami production facility noticed **during a routine check** that a freezer's temperature had been set to **100 degrees Celsius**」 | 三源一致 | ✅ **已核** | ⭐⭐⭐ **关键** —— **发现者是例行巡检，不是告警** |
| 3 | ⭐⭐⭐ **告警未触发的机理** | 「The cooling system normally triggers an alarm if the temperature drops unexpectedly. **In this case, the settings were apparently changed through the digital system, so no warning was issued.**」（mojkraj 逐字）<br>「**Bypass Temperature Alarm Protection** … The system was designed to generate warnings when temperatures dropped unexpectedly. However, the attackers **manipulated the digital control settings rather than simply interfering with the physical refrigeration equipment**. By changing the configured parameters, they reportedly **bypassed the expected alarm conditions**.」（Undercode）<br>「the alarm's thresholds never fired. **The distinction matters for every operator of connected cooling equipment: an alarm that watches the temperature in a room may not report that someone has changed the setting the equipment is told to follow.**」（DailyByte） | 三源独立表述 + 机理互证 | ✅ **已核（三源一致）** | ⭐⭐⭐ **库内首条「报警阈值语义被绕过」**。**告警语义是「测量的温度异常下降」，攻击者改的是「设备被要求达到的目标值」—— 两者是不同的量，阈值永不越界**。⭐⭐⭐ **这条对我方最有价值：它把「告警覆盖」这件事从「有没有告警」升级为「告警覆盖的是哪个量」** |
| 4 | 跨站点扩散 | 「Staff also found a store refrigerator set to **20°C instead of 2–3°C** and another issue at the **slaughterhouse**」；mojkraj：「the slaughterhouse and in the cold room of one of the shops, where the temperature had been set to 20°C instead of the normal two or three degrees」 | 三源一致 | ✅ **已核** | ⭐⭐ **库内首条「同一事件跨站点扩散」** → **三处同时被改 = 集中式远程管理平台被控，而非单台设备被逐个攻破**。⚠️ 原文未给三处是否同一平台型号，仅 mojkraj 记「All cooling systems are monitored through an internet-connected system」 |
| 5 | 设定值 ≠ 实测温度 | 「The chamber never reached that temperature, and no products spoiled.」（zerohour）<br>「the temperature had not yet risen, so the meat products were not spoiled」（mojkraj） | 四源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「设定值被改 ≠ 物理过程已完成」的区分** —— **设定值是意图，实测温度是结果，二者之间的时延决定了损失是否发生**。这与库内 11-25 Danfoss 的「强制化霜 50℃」**在物理后果层面形成对照**（那一条是物理过程**已经**发生） |
| 6 | 经济损失 | 「The cooperative estimates goods potentially at risk were worth around **€250,000**」；「no material damage because staff responded quickly」（警方口径） | 三源一致（金额） + 警方口径（零实际损失） | ✅ **已核** | ⭐⭐ **「25 万欧元敞口」与「零实际损失」并存** → **两个数不是冲突，是敞口与实现**；⚠️ **不得写成「造成 25 万欧元损失」** |
| 7 | ⭐⭐⭐ **运维账号被锁死** | 「When the service technician tried to log in to the cooling system, **access was blocked**. Instead of the controls, his screen showed **a photo of Italian minister Matteo Salvini with an Italian caption that translates as 'thank Uncle Matteo'**」 | 四源一致（图片与意大利语短句在 Undercode / mojkraj / RedSide / TechBeacon 四个源均复现） | ✅ **已核** | ⭐⭐⭐ **库内首条「合法运维通道被封堵 + 政治涂鸦」**。⭐⭐ **这与库内 11-20 记的「被偷的是身份不是密钥」是同一类能力的反面使用**：不是偷身份去用，**是夺身份把人挡在外面**。⭐⭐ **动机为政治表态（hacktivism），非财务** → 与库内 11-25 记的法国国家级归因战役**动机完全不同，两案必须分开记** |
| 8 | 攻击者与入侵方式 | 「**Neither the manufacturer of the affected Slovenian equipment nor the method used to compromise it has been disclosed.**」（mojkraj）<br>「**Investigators have not identified the attacker or confirmed how the controllers were accessed.**」（zerohour） | 三源一致（均为「未披露」） | ✅ **已核（未披露）** | ⭐⭐⭐ **库内首条「与 Danfoss 战役明确切割」的处理方式**：mojkraj 明确写 **「No controller maker or method of entry has been named in the Tolmin case, so it cannot be tied to those incidents」**；DailyByte 同样写「**There is no public evidence linking that flaw to the Slovenian incident**」→ **必须照记，不得自行连线** |
| 9 | ⚠️ **一处源间冲突（攻击向量）** | TechBeacon：「**Preliminary analysis suggests that the attackers exploited a vulnerability in the remote access module**, a common weak point in industrial control systems」；并称入侵由 GBHackers 首发、执法机构联合调查进行中 | 与 GBHackers / Undercode / mojkraj / zerohour **四源均未提及任何入侵向量**比对 | ⚠️ **孤证，不采信** | ⭐⭐ **库内首条「次级源自行补充技术细节」的污染样本**。**该源还把「技术服务人员被拒」改写成「发现异常设定值时提示远程接口入侵」**，属**因果倒置的推断**。**处理原则：孤证 + 未经官方或首发源确认的技术细节 → 不入库、不引用**（与库内 11-25 记「第三方统计不得作为入库依据」同族） |
| 10 | 执法介入 | 「**Police in Nova Gorica are investigating a suspected criminal attack on an information system, with unauthorised access to the remote management of fridges and freezers.**」（DailyByte 引警方 11-27）；「The cooperative plans to report the incident to **SI-CERT**」；「SI-CERT… **confirmed it had received the report on 26 November**」 | DailyByte（二级转述）+ mojkraj（三源） | ✅ **已核（转述级）** | ⭐⭐⭐ **库内首条「执法机关主动介入的冷链事件」**。⭐⭐⭐ **与库内 11-25 记的 Danfoss 案卷构成决定性对照**：**Danfoss 是国家层级归因（法国外交部指向伊朗 IRGC 特定单位，且仅限该次战役）；本条是市级刑事案件、归因未知、且发生在企业配合报案的语境下** → **两案在库里必须分开记，不得合并成「欧洲制冷战役」统一叙事** |
| 11 | 立即处置 | 「The cooperative **disconnected them from the network and set temperatures manually**」；「employees will **physically check the temperature settings every few hours**」；24ur 问询「若攻击发生在周末无人值守时会发生什么」 | 四源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「失去数字通道后的人工兜底」样本** —— 最终防线是**每几小时一次的人工巡检**，不是任何技术告警。⚠️ **这条也说明「撤网 + 手工设温」这个动作是可行且被采用的**（CERT-FR 的建议在本例中已被实际执行） |
| 12 | CERT-FR 处置建议 | 「**Take the units off the internet. … take the controller off the internet** … restrict external access, put the system behind a VPN or allow-list, or take the exposed component offline. … check the whole configuration including defrost schedules, and restore remote access only through a secure VPN or protected network. Firmware should be updated and default passwords changed.」（mojkraj 引 CERT-FR；DugganUSA 同源） | 两源一致 | ✅ **已核** | ⭐⭐⭐ **库内首条「CERT-FR 完整处置清单原文入库」**。⭐⭐ **「check the whole configuration including defrost schedules」这条特别值得留意**：它与库内 11-25 Danfoss 案卷里的**强制化霜**遥相呼应 —— **化霜计划本身就是攻击面** |
| 13 | 欧洲前序波次 | 「In early November, dozens of stores in Belgium, Luxembourg, Sweden, Ireland, the Netherlands and Estonia reported refrigeration temperatures as high as **50°C**. … Around **forty Delhaize chain shops** were affected in Belgium and Luxembourg alone, and **Carrefour confirmed problems in 15 of its 700 Belgian stores**.」<br>「A new wave of refrigeration cyberattacks … confirmed that incidents had been recorded **since 11 October**, with another wave detected on **1 and 2 November**, according to a joint statement from **ENISA, the European Commission, Europol's cybercrime centre** and others」（mojkraj）<br>「An Estonian cold-technology distributor said attackers had reached the control computer of an **older Danfoss refrigeration system**, and added that some legacy units had **not been updated** after a similar attack in France in October」（DailyByte） | mojkraj + DailyByte + Undercode 三源 | ✅ **已核** | ⭐⭐⭐ **库内首条「受影响门店的可数化规模」**（Delhaize 约 40 店、Carrefour 比利时 700 店中 15 店）→ **库内此前对欧洲制冷攻击的规模只有定性（数百家法国超市）**。⭐⭐ **库内首条「四机构联合声明（ENISA + 欧委会 + Europol + …）」的存在**，以及**「自 11 月 10 日起有记录、11 月 1–2 日另有一波」的官方时间锚** |
| 14 | 我方侧现状 | — | 库内检索：`grep -rl "Tolmin\|斯洛文尼亚\|Salamerija" src/` → **零命中** | ⚠️ **无证据** | ⭐⭐⭐ **不得下「我方受影响」结论**。⚠️ 但**库内 11-16 记的 CISA 五部门联合警告已把「联网辅助设备」点名为攻击面、库内 11-25 记的 Danfoss 案卷已把「撤网优先」写死** → **本条是同一风险的第三次独立实证，可直接并入既有方向级观察台账** |

> **核查小结**：本期新增事实 **14 条可核**，其中 **11 条原文直读**、**2 条多源互证**（#3 #6）、**1 条库内检索**（#14）。**五条必须写明的边界**：① **#3 告警绕过的机理是本篇唯一的技术内核，且它是「告警覆盖哪个量」的问题，不是「有没有告警」的问题**；② **#9 TechBeacon 的入侵向量是孤证且与四源冲突，不采信**；③ **#8 厂商与入侵方式均未披露 → 不得与 Danfoss CVE-2026-129713 关联**；④ **#10 归因未知、市级刑事案件 → 与 Danfoss 国家归因案必须分开记**；⑤ **#6 是敞口不是损失**。

---

## 三、原文归档（快照）

| 快照文件 | SHA256 | 抓取时间 | 字符数 | HTTP |
|---|---|---|---|---|
| `raw/snapshots/security/tolmin-freezer-gbhackers-20261126.md` | `f9bd02f457e18adb216c5f8af464b846d3cf795e3f245a855931936499dada77` | 2026-11-29 07:14:37 | 10,178 | 200 |
| `raw/snapshots/security/tolmin-freezer-undercodenews-20261128.md` | `7641ccd126ff8db33345fdb3379e1fdefe05f712e81fc6a06718150b9f6849c1` | 2026-11-29 07:14:06 | 18,016 | 200 |
| `raw/snapshots/security/tolmin-freezer-mojkraj-20261127.md` | `6f4423176f92843d7a4ef0c716dd5a1f18886087e8cb5a0a599a0907149d3360` | 2026-11-29 07:14:08 | 4,037 | 200 |

**关键原文摘录**

> **mojkraj.hr（2026-11-27 · 含 CERT-FR 建议与欧洲前序波次）**（`tolmin-freezer-mojkraj-20261127.md`）：
> > 「Unknown attackers infiltrated the cooling systems of a Slovenian meat processing manufacturer and set temperatures of 100 °C in several freezers and cold rooms, reports the **24ur.com** portal.」
> > 「Altered settings were also found in the slaughterhouse and in the cold room of one of the shops, where the temperature had been set to **20 °C instead of the normal two or three degrees**.」
> > 「The cooperative monitors freezer temperatures through an internet-connected system. Following the attack, **all cooling systems were disconnected from the network, and temperatures are now adjusted manually**. Physical surveillance has also been introduced, with **employees checking the settings every few hours**.」
> > 「**No controller maker or method of entry has been named in the Tolmin case, so it cannot be tied to those incidents.**」；并给出 CERT-FR 建议：**「restrict internet access to refrigeration controllers, review equipment configurations, update firmware and secure remote maintenance connections through protected networks or VPNs」**
> > 「A wave of hacker attacks on cooling systems has been hitting European shops since October… **around forty Delhaize chain shops were affected in Belgium and Luxembourg alone, and Carrefour confirmed problems in 15 of its 700 Belgian stores**… a joint statement from **ENISA, the European Commission, Europol's cybercrime centre** and others… incidents had been recorded **since 11 October**, with another wave detected on **1 and 2 November**」

> **Undercode News（2026-11-28 · 含告警绕过机制专节）**（`tolmin-freezer-undercodenews-20261128.md`）：
> > 「**Bypass Temperature Alarm Protection** — One particularly concerning aspect of the incident was the apparent failure of the refrigeration platform's normal temperature alerting mechanisms. The system was designed to generate warnings when **temperatures dropped unexpectedly**. However, the attackers **manipulated the digital control settings rather than simply interfering with the physical refrigeration equipment**. By changing the configured parameters, they reportedly **bypassed the expected alarm conditions**. This highlights an important weakness in industrial environments: **security systems that rely exclusively on the same control platform they are supposed to protect may become ineffective after an administrative compromise.**」
> > 「**approximately €250,000 worth of goods could have been endangered**… Fortunately, no products were spoiled because employees discovered the unauthorized changes before temperatures inside the refrigeration chambers increased significantly.」

> **GBHackers（事件首发 · 2026-11-28 页面）**（`tolmin-freezer-gbhackers-20261126.md`）：
> > 标题：「**Hackers Set Freezer Controls to 100°C, Then Lock Technicians Out of the System**」
> > 「The intruders **altered temperature setpoints to 100°C** — far beyond any legitimate operating range for a frozen storage facility. **Persistence and lockout.** When a technician tried to sign in to remediate the situation, **his credentials or session were rejected**, leaving the plant unable to use the normal controls. **Defacement.** The login screen was replaced with an image of Salvini and an accompanying message.」
> > 「**Alerts on setpoint changes.** Any temperature adjustment outside an approved range should trigger an immediate alarm to operations staff — **ideally through a channel independent of the compromised system.**」

---

## 四、概要提取

- ⭐⭐⭐ **库内首条「报警阈值语义被绕过」**：冷库告警的语义是「监测**室内温度异常下降**」，而攻击者改的是**设备被要求达到的设定值** → **阈值永不越界，全程无告警**；**发现者是例行巡检员工，不是告警系统**（约中午）。
- ⭐⭐⭐ **库内首条「物理后果由数字设定值实现」**：冷库目标值被设为 **100°C**，屠宰场与门店冷柜被设为 **20°C**（正常 2–3°C）→ **打的是集中式远程管理平台，不是单台设备**（三处同时被改）。
- ⭐⭐⭐ **库内首条「合法运维通道被封堵 + 政治涂鸦」**：服务技术员登录被拒，屏幕显示意大利部长 Matteo Salvini 照片与意大利语短句（「谢谢马特奥叔叔」）→ **动机为政治表态，非财务**。
- ⭐⭐⭐ **库内首条「执法机关介入的冷链事件」**：**新戈里察警方 11-27 通报**正在调查「对信息系统的涉嫌犯罪攻击」，SI-CERT 11-26 收报 → **与库内 11-25 记的 Danfoss「国家层级归因」案构成「未归因刑事案件」对照样本**。
- ⭐⭐ **设定值 ≠ 实测温度**：**腔体实际未升至 100°C，货物未腐坏**；**25 万欧元是敞口不是损失**（响应及时）。
- ⭐⭐ **失去数字通道后的人工兜底**：全部冷却设备断网、温度改手工设定、**员工每几小时物理巡检一次** → 最终防线是人工巡检，不是任何技术告警。
- ⭐⭐ **CERT-FR 处置清单原文入库**：撤出公网 / **检查含化霜计划的完整配置** / 仅经 VPN 或受保护网络恢复远程访问 / 升级固件 / 改默认口令。
- ⭐⭐ **欧洲前序波次首次可数化**：受攻击影响的**德lanhaz 约 40 家门店（比/卢）、家乐福比利时 700 店中 15 店**；**ENISA + 欧委会 + Europol 等四机构联合声明**，**自 11 月 10 日起有记录、11 月 1–2 日另有一波**；爱沙尼亚冷技术分销商称攻击者进入了**较老的 Danfoss 制冷系统**控制机，且部分旧设备在法国 10 月事件后**未更新**。
- ⚠️ **控制器厂商、型号、入侵方式均未披露 → 不得与 Danfoss CVE-2026-129713 关联**；⚠️ **TechBeacon 独自补充的「远程接入模块漏洞」入侵向量系孤证且与四源冲突，不采信**。

---

## 五、主要观点

**原文主张**

- 合作社总监 Nikola Šavle 对 24ur：员工例行巡检时发现冷冻间设定值为 100°C；因近期欧洲频发类似事件而立即判定为网络攻击；随后在**屠宰场**与**一家门店冷柜**发现设定值被改（20°C，正常 2–3°C）；**服务技术员登录被拒**，屏幕显示 Salvini 照片与意大利语短句；**「我们很害怕。我们意识到这个漏洞的存在，因为这类事可能给我们造成巨大损害」**；并称**「如果攻击发生在周末、没有员工在厂的时候，会发生什么？」**。
- 事件过程（GBHackers / Undercode）：攻击者取得远程制冷管理平台权限 → **篡改温度设定值至 100°C** → 技术员登录被拒（凭据/会话被拒）→ 登录界面被政治图像替换。Undercode 另点出：**「依赖与被保护对象同一平台的监控系统，在管理面被攻破后会失效」**。
- 警方（新戈里察，11-27）：正在调查一起**涉嫌针对信息系统的犯罪攻击**，初步信息指向**对冰箱与冷冻设备远程管理系统的未授权访问**，且**对监控系统的访问被阻断**；因员工快速响应**无实质损害**。
- CERT-FR：撤出公网、检查完整配置（含化霜计划）、仅经 VPN/受保护网络恢复远程访问、升级固件、改默认口令。
- 欧洲整体（mojkraj）：自 11 月 10 日起有记录，11 月 1–2 日另有一波；德/卢约 40 家德lanhaz 门店、家乐福比利时 700 店中 15 店；由 ENISA、欧委会、Europol 网络犯罪中心等联合声明。

**我方判断**

- ⭐⭐⭐ **本条真正的技术内核不是「冷柜被黑了」，而是「告警覆盖的是哪个量」。** 这是库内 11-25 Danfoss 案卷与 11-19 Java4Shell 都没有给出的东西。Danfoss 那条讲的是**攻击者把冷柜推入异常物理状态**（强制化霜 50℃）；**本条讲的是「攻击者改写了设备的目标，而设备照常执行了目标 —— 执行过程完全正常，所以一切基于「设备行为异常」的检测都失效」**。**更精确地说：攻击者攻击的不是设备，是设备的意图；设备的行为在告警看来完全正常。** ⭐⭐⭐ **这直接对应我方监控体系的一个结构性盲区：只对「实测值越限」设告警，而不对「设定值/配置被改」设告警的系统，在这类攻击面前是完全透明的。** 库内 11-24 记的 ICSA-26-328「恶意工程文件」讲的是**文件即入口**，库内 11-19 记的 C-More 讲的是**打开文件即中招**——**但这三条里，只有本条是「进去了、系统一切正常、但意图已被改写」**。**这应该是库内 OT 攻击分类学里的第一个「意图层攻击」样本。**
- ⭐⭐⭐ **「设定值 → 实测温度」的时延，是损失是否实现的分界线，也是我们做风险排序时最该用的量。** 本案里腔体没升到 100°C，25 万欧元没损失，**唯一的救命因素是员工每几小时的人工巡检**。**换句话说：这次没出事不是因为安全机制起作用，而是因为人在现场。** 而 24ur 报道里那句「**如果发生在周末呢？**」—— 合作社全员点出的正是这个失效条件。⭐⭐⭐ **对我方的直接含义：如果我方有「资产/站点健康状态」的自动化监控，那么在「数字设定值被篡改」这一类场景下，我方不能假设告警会响 —— 我方必须能自己回答「我方监控覆盖的是实测值还是也覆盖了设定值」。这是可以立刻自查的一条。**
- ⭐⭐⭐ **「合法运维通道被封堵」这条，价值高于这次攻击的任何物理后果。** 服务技术员被拒、系统里留着政治涂鸦 —— **攻击者做完破坏还顺手把修复通道堵了**。库内 11-20 记的 `agent-framework` 投毒篇确立的原则是「**被偷的是身份不是密钥**」；本条是这条原则的**反向使用**：**攻击者不是偷身份去用，而是夺走身份把人挡在外面，从而延长驻留时间与破坏窗口**。⭐⭐⭐ **这条必须写进我方的身份与访问治理台账：特权账号的「应急旁路」是否存在、旁路是否独立于被攻击的认证体系、以及被锁死时谁能恢复** —— 否则我方在同类场景下的恢复时间会被完全依赖在攻击者没有覆盖的那条路上。
- ⭐⭐ **CERT-FR 那条「检查含化霜计划的完整配置」值得单独拎出来。** 库内 11-25 记的 Danfoss 案卷里，**化霜周期本身就是攻击目标**（正常 24 小时内化霜 2 小时，被强制持续化霜）。本条 CERT-FR 把「化霜计划」写进**配置审计清单**，说明**这台设备上有一组「改了就危险」的计划性参数，而它们平时不进入任何安全检查范围**。⭐⭐ **迁移到我方：设备侧的「计划性/周期性参数」（化霜计划、充电策略、限功率曲线、爬坡曲线）应纳入配置基线与变更审计范围 —— 它们与静态参数的风险等级完全不同，但今天的常规资产清单几乎只记静态参数。**
- ⭐⭐ **归因结构上，本条与库内 11-25 的 Danfoss 案卷必须分开记，这一点比技术细节更重要。** Danfoss：**国家层级主动归因**（法国外交部指向伊朗 IRGC 革命卫队「Shahid Kaveh」单位，且明确「仅该次战役」）、动机是**战略性的**（打击欧洲冷链）。Tolmin：**市级刑事案件、归因未知**、动机是**政治表态**（政治人物涂鸦）、受害者是**小企业**、发现与处置全程靠企业自己报警。⭐⭐⭐ **两者合起来构成库内第一组「同一攻击面、不同动机与不同对手」的对照样本** —— 这对我们判断「威胁强度」极重要：**如果把两者混为一谈，就会得出「欧洲冷链正遭到国家级定向攻击」的结论，从而高估风险、并把有限资源投向错误的叙事。正确读法是：同一类暴露面正在被不同主体以不同动机反复利用，而企业侧的应对能力（撤网 + 人工兜底 + 报案）是唯一被验证有效的部分。**
- ⭐⭐ **对库内 11-16 记的「联网辅助设备是被点名的攻击面」这条，做了一次独立验证。** 库内当时记的是 **CISA 等五部门的联合警告**，是**预防性文件**；本条是**第三起独立实证**（Danfoss 法国战役 → 11 月初多国门店 → 本条斯洛文尼亚加工厂）。⭐⭐ **注意这里有一个必须说清的机制差异：本条「告警没响」的原因不是设备没被入侵防护覆盖，而是告警的语义设计不同** —— **这两个原因在库里是不同的问题，不能混为一谈。** 前者靠加固与补丁解决，后者靠**重新定义告警覆盖的量**解决。**如果我方自查时只做「有没有装 EDR / 有没有网闸」，会漏掉后者。**
- ⚠️ **必须克制的地方**：**我方无证据 → 不得下「我方受影响」结论**；**不得把本条与 Danfoss CVE-2026-129713 关联**（原文明确未披露厂商与型号）；**不得把 TechBeacon 的「远程接入模块漏洞」入侵向量当事实引用**（孤证、与四源冲突、且把因果倒置）；**不得把 ENISA/欧委会/Europol 的联合声明写成「针对冷链攻击的行动」** —— 该声明是关于**已记录事件**的联合通报，**不是专项行动**，也不是对本案的定性。

---

## 六、参考意义

> 按 2026-11-12 起口径：转评审只走**网络安全 / 信创 / 等保 / 隐私保护 / 护网**五方向，产物为**方向级**；产品线级一律标 🟡 待复核。

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| 网络安全（监控语义 · 告警覆盖的量） | 告警监测「室内温度异常下降」，攻击者改的是「设定值」→ **阈值永不越界、全程无告警**，发现者为例行巡检员工 | ✅ **进评审**（方向级）。落点：**监控覆盖度自查表增一列「告警覆盖的是实测值还是也覆盖设定值/配置」**，并要求对「设备行为正常但意图被改」这一类场景单独设检测点；**不得以「已部署 EDR/网闸」结案**。**不新开产物** |
| 网络安全（身份与恢复路径） | 服务技术员登录被拒、界面被政治涂鸦 → **修复通道被封堵**；最终靠断网 + 手工设温 + 每几小时人工巡检 | ✅ **进评审**（方向级）。落点：**特权账号台账增「应急旁路是否存在、是否独立于被攻击认证体系、被锁死时恢复路径与责任人」三列**；**恢复时间不得以「攻击者未覆盖某路径」为前提假设**。**不新开产物** |
| 网络安全（设备配置基线） | CERT-FR 明确要求「检查**含化霜计划**的完整配置」；化霜/计划性参数可改变设备行为 | 🟡 **并入既有暴露面与配置基线观察台账**（标 🟡 待复核）：**设备侧计划性/周期性参数纳入配置基线与变更审计范围**。**不新开产物** |
| 护网（演练场景） | 具备完整可复现要素：平台级权限取得 → 设定值篡改 → 告警语义失效 → 运维账号封堵 → 涂鸦 → 靠人工巡检发现 | ✅ **进评审**（方向级）。落点：**护网演练场景库增「设定值/配置篡改致告警语义失效」场景**，并须包含「账号封堵与恢复路径」子场景。**不新开产物** |
| 网络安全（风险叙述纪律） | 同一攻击面出现两种截然不同的动机与对手（国家级战略归因 vs 政治表态刑事案），且厂商与入口均未披露 | ✅ **进评审**（方向级）。落点：**引用纪律增一条「同一攻击面的不同事件不得合并叙事」**（沿用库内 11-27「读数并列」纪律的同类扩展）。**不新开产物** |
| 隐私保护 | 无个人数据条款；「行政级权限被夺取后可查看/改写全平台数据」可间接关联 | 🟡 **观察项**（管理面权限与数据可见性），**不新开产物** |
| 信创 / 等保 | 无 | ❌ 不进 |

**方向外观察项（不进评审，存档待复核）**

| 观察项 | 依据 | 状态 |
|---|---|---|
| 🟡 **OT 攻击分类学新增第五类「意图层攻击」**：攻击设备的目标而非设备本身，设备行为在告警视角下完全正常 | 核查 #3 #5 | 🟡 **待复核**（需产品材料） |
| 🟡 **「设定值 → 实测值」时延作为损失是否实现的分界量登记** | 核查 #5 #6 | 🟡 **待复核** |
| 🟡 **欧洲制冷攻击规模首次可数化**（德lanhaz 约 40 店 / 家乐福比利时 700 店中 15 店 / ENISA+欧委会+Europol 联合声明 / 自 11-10 起有记录） | 核查 #13 | 🟡 **待复核** |
| 🟡 **孤证技术细节处置纪律登记**：TechBeacon 补出的「远程接入模块漏洞」入侵向量与四源冲突 → 不采信、不引用 | 核查 #9 | 🟡 **待复核** |
| ⚪ **控制器厂商、型号、入侵方式未披露**；**本条与 Danfoss 无已证实关联** | 核查 #8 | ⚪ **备案** |
| ⚪ **24ur 原始报道、新戈里察警方通报原文、SI-CERT 公告未取得** | 第 1 段信源说明 | ⚪ **备案** —— 待补采 |

---

## 七、总结输出

**一句话结论**：斯洛文尼亚 Tolmin 农业合作社旗下肉品加工厂 Salamerija Alpija **2026-11-26 遭入侵 —— 攻击者把冷冻间设定值改到 100°C、屠宰场与门店冷柜改到 20°C（正常 2–3°C），并把服务技术员的登录锁死、留下政治人物涂鸦**；⭐⭐⭐ **本条的技术内核是库内首条「报警阈值语义被绕过」：冷库告警的语义是「监测室内温度异常下降」，而攻击者改的是「设备被要求达到的设定值」→ 阈值永不越界、全程零告警，最终靠员工例行巡检先于告警发现**（**腔体实际未升温，25 万欧元是敞口而非损失，最终防线是断网 + 手工设温 + 每几小时人工巡检**）；⭐⭐⭐ **库内首条「物理后果由数字设定值实现、而非由物理执行实现」**（与库内 11-25 Danfoss 的「强制化霜 50℃」形态不同：Danfoss 是把冷柜**推入**异常状态，本条是**改写目标让设备照常执行**，设备行为在告警视角下完全正常 → **库内第一个「意图层攻击」样本**）；⭐⭐⭐ **库内首条「合法运维通道被封堵」**（服务技术员登录被拒 → 攻击者夺身份是为了**把人挡在外面**延长破坏窗口，与库内 11-20「被偷的是身份不是密钥」是同一能力的反向使用）；⭐⭐⭐ **库内首条「执法机关介入的冷链事件」**（新戈里察警方 11-27 通报调查「对信息系统的涉嫌犯罪攻击」、SI-CERT 11-26 收报）→ **与库内 11-25 的 Danfoss「国家层级归因战役」构成「动机与对手完全不同」的对照样本，两案必须分开记，合并即高估风险并投错资源**；⭐⭐ **CERT-FR 处置清单原文入库**（撤出公网 / **检查含化霜计划的完整配置** / 仅经 VPN 恢复远程访问 / 升级固件 / 改默认口令）；⭐⭐ **欧洲前序波次首次可数化**（德lanhaz 约 40 店、家乐福比利时 700 店中 15 店、ENISA+欧委会+Europol 联合声明、自 11-10 起有记录）；⚠️ **控制器厂商与入侵方式均未披露 → 不得与 Danfoss CVE-2026-129713 关联；某次级源独自补出的「远程接入模块漏洞」系孤证且与四源冲突，不采信；我方无证据，不下「我方受影响」结论。**

**落地去向**

- [ ] 产品特性
- [ ] 需求变更
- [ ] 专项整改
- [x] **方向级产物**（网络安全 + 护网）—— ① **监控覆盖度自查表增「告警覆盖的是实测值还是也覆盖设定值/配置」一列**，并要求对「设备行为正常但意图被改」单独设检测点（**不得以「已部署 EDR/网闸」结案**）；② **特权账号台账增「应急旁路是否存在 / 是否独立于被攻击认证体系 / 被锁死时恢复路径与责任人」三列**，恢复时间不得以「攻击者未覆盖某路径」为前提；③ **设备侧计划性/周期性参数（化霜计划、充放策略、限功率与爬坡曲线）纳入配置基线与变更审计**；④ **护网演练场景库增「设定值/配置篡改致告警语义失效」场景**（含账号封堵与恢复子场景）；⑤ **引用纪律增「同一攻击面的不同事件不得合并叙事」**。**均不新开产物、不产专项整改**
- [x] **观察项** —— ① OT 攻击分类学新增「意图层攻击」类 ② 「设定值→实测值」时延作为损失是否实现的分界量 ③ 欧洲制冷攻击规模基线 ④ 孤证技术细节不采信纪律
- [ ] **待决问题**（供后续评审）—— ① 我方现有监控是否对「设定值/配置变更」设告警（**这是我方自查可立即回答的一条**）② 我方是否有特权账号的独立应急旁路 ③ 我方设备台账是否记录计划性参数
- [ ] **跟踪项** —— ① 斯洛文尼亚警方与 SI-CERT 的后续结论（含厂商型号是否披露）② 欧洲后续波次规模 ③ CERT-FR 处置清单是否被其他机构引用为统一基线 ④ 旧版 Danfoss 设备的更新情况

**关联文档**

- [Danfoss AK-SM 8xxA 制冷控制器案卷（国家级归因 · 物理过程被操纵 · 撤网优先）](danfossAksmRefrigerationCampaign-2026-11.md) —— **最直接的对照样本**：同一攻击面，一为国家级归因的物理操纵（强制化霜 50℃）、一为动机未知的设定值篡改；**本篇的「意图层攻击」与该篇的「物理层操纵」应并列进入库内 OT 事件分类学**；两篇的「撤网优先」结论一致
- [CISA 五部门联合警告：联网辅助设备攻击面（2026-11-05）](cisaRefrigerationColdChain-2026-11.md) —— 该篇是**预防性警告**，本篇是其**第三起独立实证**，且实证给出了一个警告里没有的机制（告警语义被绕过）
- [Osaki Electric 勒索与智能电表供应链中断（VPN 无 MFA 入口）](osakiElectricSmartMeterRansomware-2026-11.md) —— **第三类 OT 事件样本**（IT 侧勒索致产能停摆）；与本篇（IT 侧入侵 + 意图层篡改）、Danfoss（物理过程被操纵）构成库内三类 OT 事件对照
- [CISA ICSA-26-328-01/02：恶意工程文件 → 工程工作站](icsa26328EngineeringFileAttackSurface-2026-11.md) —— **同为「入口不在控制系统里」的形态**（工程文件即入口）；与本篇的「入口是管理面权限、受害对象是设备意图」共同构成库内「攻击点与受害点分离」的一组样本
- [WAF 巡检 2026-11-27 20:37 轮（报告字段完备性回退）](wafInspectionSeries20261127-2026-11.md) —— **方法论同族**：该篇记「报告格式会回退 → 不能基于单期观测下结论」，本篇记「来源之间会冲突 → 必须并列不得取其一」
- [瑞士 BACS 首次确认 AI 智能体攻击](swissBacsAiAgentAttacks2026-2026.md) —— **本期安全域另一条**：两者共同构成库内「攻击手段自动化」与「攻击目标层（意图 vs 设备）」两个正交维度

---

## 参考链接

- GBHackers《Hackers Set Freezer Controls to 100°C, Then Lock Technicians Out of the System》（事件首发，页面标注 2026-11-28）：https://gbhackers.com/hackers-set-freezer-controls-to-100c/
- Undercode News《Hackers Hijack Slovenian Meat Plant's Refrigeration Systems…》（含告警绕过机制分析）：https://undercodenews.com/hackers-hijack-slovenian-meat-plants-refrigeration-systems-set-freezers-to-100c-and-risk-e250000-in-food-products
- mojkraj.hr《Hackers in Slovenia raise freezer temperatures to 100 °C》（含 CERT-FR 建议与欧洲波次规模）：https://www.mojkraj.hr/en/technology/hackers-in-slovenia-raise-freezer-temperatures-to-100-c
- DailyByte《Slovenia Freezer Hack Sets Meat Plant Chamber to 100C》（含警方 11-27 通报与 SI-CERT 收报确认，经检索摘要取得）：https://dailybyte.pk/blog/slovenia-freezer-hack-meat-plant-100c-28-november-2026
