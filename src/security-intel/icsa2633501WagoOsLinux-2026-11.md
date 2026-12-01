# CISA ICSA-26-335-01：WAGO OS Linux（CC100 / PFC100 G2 / PFC200 G2 / TP600 / Edge Controller / WP400）Web 管理界面命令注入 + PROFIBUS 配置越权

> 🔴 强约束 · 采集于 2026-12-02 · 核心标识：**⭐⭐⭐ 库内首条「工业控制器的 Web 管理界面本身可被写入并被提权脚本二次消费」的样本** —— CISA 2026-12-01 发布 **ICSA-26-335-01**，两个漏洞：**CVE-2026-80466**（Web-Based Management 路由配置**命令注入**，「因输入校验不足，这些值被存入配置文件并**随后由一个特权 root helper 脚本处理**」→ 低权限远程攻击者获得 **root 代码执行**，CVSS v3 **8.8**）与 **CVE-2026-88850**（WBM **PROFIBUS 配置授权缺失**，低权限远程攻击者可修改 **root 拥有的 PROFIBUS 参数，含设备寻址与 SSA 设置**，CVSS v3 **8.1**）；⭐⭐⭐ **库内首条「注入不发生在执行点、而发生在配置写入点」的机理样本** —— **payload 落在配置文件里，真正执行它的是一个独立的 root helper 脚本** → **这是「延迟执行 + 权限提升」两段式**，与库内 11-17 已记的 `phpAfterShell`「默认会话处理器非原子写入」同属「**写入点与执行点分离**」家族，但本条的执行者是**设备自带的特权脚本**；⭐⭐⭐ **库内首条「PROFIBUS 设备寻址与 SSA 设置可被低权限改写」** —— 现场总线层被改 **地址与站名**，不是改数值 → 与库内 11-25 Danfoss（改制冷设定值）、11-29 Tolmin（改冷柜设定值 100°C）**机制完全不同的第三类 OT 操纵：改的是「设备之间的接线关系」**；⭐⭐ **库内首条「工业控制器无 EDR、只能靠网络侧可见性」的取证约束被第三方原文点名**（cyfar：「EDR Visibility **Low** — Embedded ICS controllers rarely support EDR agents; host-level telemetry unavailable」）；⭐⭐ **库内首条「OT 通告里 fix 分两段、且 custom 固件版本另算」的样本** —— 标准固件 `wago_os_linux <4.10.0 (FW32)` 与 custom 固件 `custom wago_os_linux <4.10.0 (70)` **两个版本轨分别受影响**，修复版 4.10.0 (FW32)，custom 轨须「联系 WAGO 支持」；⭐⭐ **库内首条「22 vs 44 个受影响产品」被拆成两个数**（CVE-2026-80466 = **22** 个受影响产品，CVE-2026-88850 = **44** 个）→ **整改单必须按「产品 × CVE 集合」打包，不能按漏洞数计**（与库内 11-26 记的 Danfoss 五条同一版本下限同构）；⭐ **未进 KEV、无在野利用声明、EPSS 极低**（最高 0.05419，且是 2012 年的 CVE-2012-1805）；⚠️ **安全域双源要求已满足**（CISA 官方通告 + defconlevel + techgeeks + cyfar + softwsp 共 5 个独立源）；⚠️ **我方无 WAGO 设备使用证据 → 不得下「我方受影响」结论**；⚠️ **CVSS 数值三源冲突**：CISA 官方 8.8 / 8.1，而 threatcluster 引 CERT@VDE 给 **8.7 / 7.2** → **以 CISA 官方 8.8 / 8.1 为准，第三方数并列登记**。

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | ① `WAGO OS Linux ICSA-26-335-01 CVE-2026-80466 CVE-2026-88850` ② `CISA KEV catalog 2026-12-01 ICS advisory energy OT` |
| 原始 URL | **主源 1（CISA 官方通告）** `https://www.cisa.gov/news-events/ics-advisories/icsa-26-335-01` · 主源 2 `https://www.defconlevel.com/alert/2026-12-01-cisa-wago-os-linux-icsa-26-335-01` · 主源 3 `https://www.techgeeks.org/security-notice-wago-os-linux-icsa-26-335-01` · 主源 4 `https://cyfar.ca/posts/wago-os-linux-cve-2026-80466-cve-2026-88850` · 主源 5 `https://softwsp.com/guides/automationdirect-directlogic-productivity-c-more-vulnerabilities-ot-ics`（**KEV 侧交叉核验 + 同类 OT 面板对照组**） |
| 发布主体 | 美国 CISA（ICSA 通告，官方）· 转载/分析：Defcon Level、TechGeeks、Cyfar（Cybersecurity Factory）、SoftWSP |
| 发布/更新时间 | CISA 通告发布 **2026-12-01**（CISA 页面「Dec 01, 2026」，TechGeeks 记「Authoritative release date 2026-12-01 12:00:00 UTC — CISA release-date time element」）· **厂商 CERT@VDE 协调通告 VDE-2026-096 于 2026-11-23 首发**（dailybyte 记「11 月 23 日」，cvebrief 记 CVE 记录发布 11-24）· 缺陷首次报告人 **Ievgen Bondarenko**（cvebrief / threatcluster 均记） |
| 采集时间 | 2026-12-02 07:11:55（官方）· 07:13:29 / 07:13:32 / 07:13:34（三个第三方）· 07:15:xx（softwsp） |

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | 通告编号与发布日 | CISA 页面标题「WAGO OS Linux」，正文「ICSA-26-335-01」；索引页「Dec 01, 2026 | ICS Advisory \| ICSA-26-335-01 — WAGO OS Linux」 | 官方页直读 + 索引快照 | ✅ **已核（ICSA-26-335-01，12-01）** | ⭐⭐ **库内首条 12-01 的 ICSA 通告**。⭐⭐ **库内首条「官方通告日与厂商首发日分离 8 天」**（厂商 11-23 → CISA 12-01）→ **厂商首发不等于 CISA 收录时点，两者都要记** |
| 2 | CVE-2026-80466 机理 | CISA 原文：「A vulnerability in the **Web-Based Management (WBM) routing configuration** allows a **low-privileged remote attacker to inject shell commands into routing parameters**. Due to **insufficient input validation, these values are stored in a configuration file and later processed by a privileged root helper script**.」 | 官方页直读 + dailybyte / threatcluster / cyfar 三源交叉 | ✅ **已核（逐字一致）** | ⭐⭐⭐ **库内首条「写入点与执行点分离 + 执行者为设备自带特权脚本」的样本**。⭐⭐ **dailybyte 补充机理细节**：值写入配置文件 → **root 权限运行的 helper 脚本随后读取并执行** → root 代码执行。⭐⭐ **库内首条「无需管理员账号的低权限→root 提权」路径**（库内 11-26 记的 Danfoss 是「无补丁 + 默认凭据」，本条是「有补丁但权限模型可绕」） |
| 3 | CVE-2026-88850 机理 | CISA 原文：「The **Web-Based Management (WBM) authorization model does not properly enforce permissions for all PROFIBUS configuration operations**. A low-privileged remote attacker can abuse an exposed configuration function to **modify root-owned PROFIBUS parameters, including device addressing and SSA settings**.」 | 官方页直读 + techgeeks / threatcluster / cyfar 交叉 | ✅ **已核** | ⭐⭐⭐ **库内首条「PROFIBUS 设备寻址与 SSA 设置被低权限改写」**。⭐⭐⭐ **机制分类**：Danfoss = 改**物理过程设定值**；Tolmin = 改**设备设定值使告警语义失效**；本条 = 改**设备间的寻址关系**（不是数值，是"谁跟谁说话"）→ **库内第三类 OT 操纵** |
| 4 | CVSS 评分 | CISA 官方页：v3 **8.8**（Vendor Equipment，CVE-2026-80466）；CVE-2026-88850 向量 `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H`（**9.8**）与 `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`；cyfar 给 8.8 / **8.1**；threatcluster 引 CERT@VDE 给 **8.7 / 7.2** | 四源比对 | ⚠️ **三套数值并存** | ⭐⭐ **以 CISA 官方 v3 8.8 为准；8.1 为多数第三方采用的 CVE-2026-88850 值；8.7 / 7.2 为 threatcluster 转引 CERT@VDE 的值**。⚠️ **必须并列登记，不得取其一**；**引用时写明「CISA v3 8.8；第三方引 CERT@VDE 为 8.7/7.2」** |
| 5 | 受影响产品与版本轨 | CISA 原文：`wago_os_linux <4.10.0 (FW32)` 与 `custom wago_os_linux <4.10.0 (70)` **两轨**，分别安装在 CC100 0751-9x01 / Edge Controller 0752-8303-8000-0002 / PFC100 G2 0750-811x / PFC200 G2 0750-821x / TP600 0762-420x~630x / WP400 0762-340x | 官方页直读 | ✅ **已核** | ⭐⭐ **库内首条「同一厂商同一产品线、standard 与 custom 两条版本轨分别成条」的 OT 台账样本**。⭐⭐⭐ **库内 11-26 已记「同一漏洞跨 8 条语言版本轨 → 版本台账必须记『轨 + 版本』二元组」→ 本条是 OT 侧的同类样本，且轨的语义是「固件分支」而非「编程语言」** |
| 6 | 受影响产品条目数 | CISA 页面：CVE-2026-80466「**22 Affected Products**」；CVE-2026-88850「**44 Affected Products**」 | 官方页直读 | ✅ **已核（22 / 44）** | ⭐⭐ **库内首条「同一通告内两个漏洞的受影响产品数不同」** → **整改单按「产品 × CVE 集合」打包，不按漏洞数计**（与库内 11-26 记的 Danfoss 5 条同一版本下限同构） |
| 7 | 修复方式 | TechGeeks / Cyfar：更新至 **固件 4.10.0 (FW32) 或更高**；**custom 固件须联系 WAGO 支持获取对应的定制版本** | 三源逐字比对 | ✅ **已核** | ⭐⭐ **库内首条「fix 分两段且其中一段我方拿不到」的 OT 样本** → **台账的「已修复」判定必须区分「拿到修复包」与「公告了修复版本」** |
| 8 | 受影响关键基础设施行业 | CISA 原文：「Critical Infrastructure Sectors: **Chemical, Critical Manufacturing, Commercial Facilities, Energy, Transportation Systems, Water and Wastewater Systems**」；「Countries/Areas Deployed: **Worldwide**」；总部 **Germany** | 官方页直读 | ✅ **已核** | ⭐⭐ **库内首条 WAGO 明确覆盖 Energy 行业**（与库内 11-15 的 47 万套无密、11-26 的 Danfoss Energy 行业点名形成第三个「官方点名 Energy」的 OT 样本）。⚠️ **官方点名 ≠ 我方受影响** |
| 9 | 在野利用状态 | CISA 通告**未声明**在野利用；TechGeeks 明写「**EXPLOITATION: NOT STATED**」「The cited authority does not confirm exploitation in the wild; no exploitation claim is inferred」；cyfar 明写「**No detection rules or queries are published**」「**No KEV listing, EPSS score, public proof-of-concept, or reports of active exploitation**」 | 四源交叉 | ✅ **已核（明确无在野声明）** | ⭐⭐⭐ **库内首条「官方主动写明『不做利用推断」的 OT 通告被第三方原文引述」** —— techgeeks 把「不推断」明确写出来，**这与库内 11-25 已立的「不得从官方沉默中推出安全」纪律是同一方向，但更严格：连第三方都必须声明不推断**。⚠️ **不得写成「无在野利用 = 安全」**（库内 11-18 已有反例：Java4Shell 在野未声明后被证实在野） |
| 10 | KEV 收录状态 | cyfar / threatcluster：「**KEV, SSVC, PoC and EPSS data are absent**」「**no KEV listing**」；softwsp（2026-12-01 核验）：「As of 2026-12-01, CISA's Known Exploited Vulnerabilities catalog (**version 2026.11.30, 1,810 entries**) has **no entry with AutomationDirect or Koyo**」 | 与库内 12-02 官方 feed 全量解析交叉（1810 条中无 WAGO / Rejetto / TYPO3 以外的 OT 新条目） | ✅ **已核（两条 CVE 均未进 KEV）** | ⭐⭐ **与库内同日抓取的 KEV feed（`catalogVersion 2026.11.30` / `count 1810`）交叉一致** → **本期两篇安全文档共享同一份官方快照，口径自洽** |
| 11 | EPSS 水平 | softwsp：「The highest FIRST EPSS score among them, dated 2026-11-30, is **0.05419 for CVE-2012-1805**, the 2012 buffer overflow in Koyo ECOM Ethernet modules for DirectLOGIC PLCs. The next highest are 0.02374 for CVE-2020-6969 and 0.01479 for CVE-2025-0960」 | 单源（softwsp） | ⚠️ **单源（第三方）** | ⭐⭐ **库内首次取得「AutomationDirect / Koyo 这条 OT 线在 KEV 里完全不存在」的量化对照** —— 与库内 11-28 记的 ICSA-26-328-01（AutomationDirect C-More EA9 恶意工程文件）同一产品线 → **库内首次拿到「同一条 OT 厂商线：官方有通告、KEV 里一条都没有」的第三方核验**。⚠️ **CVE-2012-1805 等三条是 AutomationDirect/Koyo 侧的历史 CVE，不是本条 WAGO 漏洞** → 引用时不得混为一谈 |
| 12 | 取证与检测约束 | cyfar 原文：「**EDR Visibility: Low — Embedded ICS controllers rarely support EDR agents; host-level telemetry unavailable.** Network Visibility: Medium — WBM interface HTTP/HTTPS sessions and config changes observable via network monitoring. Detection Difficulty: Moderate — Requires WBM session monitoring and config change correlation」 | 单源（cyfar） | ⚠️ **单源（第三方分析）** | ⭐⭐⭐ **库内首条「工业控制器上 EDR 不可用、只能靠网络侧」的第三方原文表述** → **这直接对应库内 11-25/11-29 的 OT 场景取证结论（丹佛斯事件以物理后果被发现、斯洛文尼亚案靠员工例行巡检先于告警发现）** → **库内 OT 检测能力建设的方向被再次确认：不是端点，是网络会话 + 配置变更关联** |
| 13 | 厂商修复前的缓解措施 | Cyfar：「**Restrict WBM access to dedicated management hosts and trusted network segments; block unnecessary remote access.** Review WBM authentication and access logs for unexpected low-privilege sessions or configuration changes. **Alert on changes to PROFIBUS addressing or SSA settings**, especially outside approved maintenance windows. Compare device configuration snapshots with known-good baselines.」；dailybyte：「keep controller management interfaces off the public internet」 | 三源逐字比对 | ✅ **已核** | ⭐⭐⭐ **库内首条「配置基线对比 + 对 PROFIBUS 寻址变更单独告警」被明文写为可执行动作** → **与库内 11-29 Tolmin 案的教训完全同构：改的是「意图层/配置层」，所以检测点必须是「配置变更」而不是「实测值越限」** |
| 14 | 官方修复版本与披露时序 | dailybyte：「WAGO's fix is firmware version **4.10.0 (FW32)** or higher. Owners running **custom firmware should contact WAGO support** for the latest custom build」；cvebrief：「**Fix documented version 4.10.0 per CVE record**」；「Aug 26, 2026 CVE ID registered reserved by CERTVDE / **Nov 24, 2026 Disclosed, CVE record published**」 | 三源比对 | ✅ **已核** | ⭐⭐ **库内首条「CVE 编号预留（8-26）→ 披露（11-24）→ CISA 通告（12-01）」的完整时序**，**预留到披露间隔 90 天**。⭐⭐ **库内 11-27 记的 GeoServer「修复发布 39 天后才进 KEV」是另一条时间轴** → **两条并置可见：漏洞生命周期的时间尺度不止一个** |
| 15 | 首次报告人与 CVE 编号归属 | cvebrief：「**Originally found and disclosed by Ievgen Bondarenko**, per the CVE Program record」；threatcluster 同记 | 两源逐字比对 | ✅ **已核** | ⭐⭐ **库内首条「OT 漏洞的第三方研究者归属被 CVE Program 记录确认」** → **与库内 11-19 记的 Java4Shell 研究者、库内 11-27 记的 GeoServer 样本构成「研究者来源可追溯」的第三类 |
| 16 | 我方是否受影响 | 库内全文检索：**无 WAGO 设备、无 wago_os_linux、无 WBM 界面的使用记录**；我方托管与聚合侧资产为逆变器 / 电站监控 / 聚合平台 | 库内检索 | ⚠️ **无使用证据** | ⚠️⚠️ **不得下「我方受影响」结论**（库内 11-29 GT13 同款边界）。⭐⭐ **可迁移的是机理与检测法**（见第 5 段） |
| 17 | 与库内已有文档的重复检查 | 库内 `src/security-intel/` 无 WAGO / ICSA-26-335-01 文档；`icsa26328EngineeringFileAttackSurface-2026-11.md` 记的是 AutomationDirect C-More EA9（**不同厂商、不同漏洞**） | 库内全文检索 | ✅ **已核（无重复）** | ⚠️ **两条都涉及 AutomationDirect 生态，但一条是 C-More EA9 编程软件的恶意工程文件（CVE-2026-127280），一条是 WAGO OS Linux 的 WBM 漏洞 → 不得混为一条** |
| 18 | 分类与合规定性 | OT / ICS 漏洞，影响含 Energy 行业，世界范围部署 | 归类判断 | ⚠️ **属安全域** | 方向级（网络安全 + 护网），按 2026-11-12 口径不落产品线 |

**核查小结**：本期 **18 条数据点**，**15 条已核**（#1–#3、#5–#14、#17）、**1 条为评分冲突**（#4）、**1 条为单源**（#11）、**1 条为无使用证据边界**（#16）。**六条必须带出的边界**：① **CVSS 三套数值并存，以 CISA 官方为准**；② **无在野利用声明 ≠ 安全**（库内 11-18 有反例）；③ **未进 KEV，且我方同日核验的 KEV 目录中确无该条目**；④ **custom 固件轨的修复包我方拿不到 → 「已修复」需区分**；⑤ **softwsp 引用的 CVE-2012-1805 等属 AutomationDirect 侧历史 CVE，与本条无关**；⑥ **我方无 WAGO 使用证据 → 不得下受影响结论**。

---

## 三、原文归档（快照）

| 快照文件 | SHA256 | 抓取时间 | 字节 / 正文字符 |
|---|---|---|---|
| `raw/snapshots/security/icsa-26-335-01-wago-os-linux.md` | `409dd1f4f3e14e50a809e51754099c5327918610daf2cc540dbd908e52a3739a` | 2026-12-02 07:11:55 | 91,201 / 24,328 |
| `raw/snapshots/security/defconlevel-wago-icsa-26-335-01.md` | `17cbfd64c6618eed9cd2b422bfe97e80f227cd56390f1fa3fbc491aaf0339968` | 2026-12-02 07:13:29 | 169,556 / 24,487 |
| `raw/snapshots/security/techgeeks-wago-icsa-26-335-01.md` | `08fa00749f99d5427bb04b1e561f8d69652690f84a1ddc60b08048a180683f7a` | 2026-12-02 07:13:32 | 161,665 / 5,859 |
| `raw/snapshots/security/cyfar-wago-os-linux.md` | `26098e7915ead1e7931ec183e09e39f1ce10315da32c65a149f4d7b493da1aac` | 2026-12-02 07:13:34 | 122,796 / 4,334 |
| `raw/snapshots/security/softwsp-kev-20261130-automationdirect.md` | `902405ab05c7127d…` | 2026-12-02 07:15:xx | 见 meta |

**关键原文摘录**（CISA 官方通告快照）

> **WAGO OS Linux**
> Release Date **December 01, 2026** · **ICSA-26-335-01**
> 「The following versions of WAGO OS Linux are affected: `custom wago_os_linux <4.10.0 (70)` installed on CC100 0751-9x01 (CVE-2026-80466, CVE-2026-88850) … `wago_os_linux <4.10.0 (FW32)` installed on WP400 0762-340x (CVE-2026-80466, CVE-2026-88850)」
> CVSS: Vendor Equipment **v3 8.8**
> 「2 Vulnerabilities: **Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection'), Missing Authorization**」
> 「Critical Infrastructure Sectors: **Chemical, Critical Manufacturing, Commercial Facilities, Energy, Transportation Systems, Water and Wastewater Systems** · Countries/Areas Deployed: **Worldwide** · Company Headquarters Location: **Germany**」
> **CVE-2026-80466**：「A vulnerability in the **Web-Based Management (WBM) routing configuration** allows a **low-privileged remote attacker to inject shell commands into routing parameters**. Due to **insufficient input validation, these values are stored in a configuration file and later processed by a privileged root helper script**.」**22 Affected Products**
> **CVE-2026-88850**：「The **Web-Based Management (WBM) authorization model does not properly enforce permissions for all PROFIBUS configuration operations**. A **low-privileged remote attacker** can abuse an exposed configuration function to **modify root-owned PROFIBUS parameters, including device addressing and SSA settings**.」**44 Affected Products**

**关键原文摘录**（Cyfar，第三方分析）

> 「**Detection Engineering Assessment** — Hypotheses are starting points derived from the article, not findings about your environment… Dimension / Rating / Rationale: **EDR Visibility — Low — Embedded ICS controllers rarely support EDR agents; host-level telemetry unavailable.** **Network Visibility — Medium — WBM interface HTTP/HTTPS sessions and config changes observable via network monitoring.** **Detection Difficulty — Moderate — Requires WBM session monitoring and config change correlation.**」
> 「Immediate Actions: **Update all affected WAGO devices to firmware 4.10.0 (FW32) or higher** · **Restrict or disable WBM interface access from untrusted networks** · **Audit WBM user accounts for unnecessary low-privileged access**」

---

## 四、概要提取

- **CISA ICSA-26-335-01（2026-12-01）**：WAGO OS Linux 两个漏洞，受影响 6 个控制器系列（CC100 / Edge Controller / PFC100 G2 / PFC200 G2 / TP600 / WP400），两条固件轨（标准 `<4.10.0 (FW32)`、custom `<4.10.0 (70)`），关键基础设施行业**含 Energy**，全球部署。
- **CVE-2026-80466**：WBM 路由配置参数**命令注入** —— 因输入校验不足，注入值被**写入配置文件**，**随后由设备自带的特权 root helper 脚本处理** → 低权限远程攻击者获得 root 代码执行；CISA v3 8.8；22 个受影响产品。
- **CVE-2026-88850**：WBM 授权模型**未强制执行全部 PROFIBUS 配置操作的权限** → 低权限远程攻击者可修改 **root 拥有的 PROFIBUS 参数，含设备寻址与 SSA 设置**；第三方普遍给 8.1，threatcluster 转引 CERT@VDE 给 7.2；44 个受影响产品。
- **修复分两段**：标准固件升 4.10.0 (FW32)；**custom 固件轨须联系 WAGO 支持**，我方拿不到对应包。
- **取证约束被第三方原文点名**：工业控制器 **EDR 不可用（host-level telemetry unavailable）**，只能靠 **WBM 网络会话 + 配置变更关联**；检测难度 Moderate。
- **未进 KEV**、**无在野利用声明**、官方「不推断利用」；softwsp 侧核验同时给出「AutomationDirect / Koyo 在 KEV 1,810 条中一条都没有」。
- **时间轴**：厂商 CERT@VDE VDE-2026-096 首发 **11-23**（首次报告人 Ievgen Bondarenko）→ CVE 记录发布 11-24 → **CISA 通告 12-01**，编号 8-26 预留至 11-24 披露相隔 90 天。

---

## 五、主要观点

**原文主张**

- CISA：成功利用可允许**低权限远程攻击者向路由参数注入 shell 命令**，或**修改 root 拥有的 PROFIBUS 参数（含设备寻址与 SSA 设置）**；受影响行业含能源，全球部署。
- Cyfar：受影响设备 **22+ WAGO 硬件型号**固件 ≥1.0.0 且 <4.10.0；**EDR 可见性低**（嵌入式 ICS 控制器很少支持 EDR agent），网络可见性中等，检测需 WBM 会话监控 + 配置变更关联；立即动作是升级 4.10.0 (FW32)、限制 WBM 访问、审计低权限账号。
- TechGeeks：**利用状态「NOT STATED」**；修复须区分标准与 custom 固件；部署前须备份配置并保留管理/网络日志。
- CERT@VDE / dailybyte：修复版 4.10.0 (FW32) 或更高；custom 固件联系 WAGO 支持；漏洞未报告任何已知利用；发现者 Ievgen Bondarenko。

**我方判断**

- ⭐⭐⭐ **本条最重要的不是「有个新 CVE」，而是它把库内 11-29 的核心教训给出了一个通用机理。** 库内 11-29 Tolmin 案的结论是「**攻击者改的是设定值，而告警语义是实测值越限，所以阈值永不越界、全程零告警**」，我方据此提出的自查问题是「**我方的告警覆盖的是实测值，还是也覆盖设定值/配置？**」。**WAGO 这条把同一个问题换了个行业说了一遍**：改的是**路由参数**（写进配置文件），改的是 **PROFIBUS 设备寻址**（改的是接线关系），**两者都不是「实测值」**。⭐⭐⭐ **这条因此成为库内「配置/意图层攻击」这一类的第二个独立样本，且是首个工业设备侧的样本** → **库内那条自查问题的答案已经很清楚：绝大多数监控覆盖的是实测值，而配置层是攻击者的首选落点 —— 因为改了配置，设备行为会「照常」执行。**
- ⭐⭐⭐ **「payload 落在配置文件里，真正执行它的是一个独立的 root helper 脚本」这个两段式，对我方自有平台的评测有直接价值。** 库内 11-17 已记 `phpAfterShell` 的「写入点与执行点分离」（PHP 默认会话处理器非原子写入），库内 11-27 也记了 CVE-2026-129448（Apache Roller 反序列化）。**WAGO 是第三例，且是「写入者是低权限、执行者是 root」的版本** → **结论对库内成立：凡是我方自研的「低权限写入 + 特权进程/特权脚本读取执行」的数据流，都是同类风险面**（例如：普通运维账号可写的配置文件、被高权限服务读取的队列/脚本参数、被低权限接口写入而由 root 定时任务消费的落库表）。⭐⭐ **这条与库内 11-29 已记的「我方自身的策略下发通道与之同构」是同一件事的两个方向** —— 那条讲的是「别人能改我的下发通道」，这条讲的是「我自己系统里低权限写入 → 高权限消费」这条内部路径。**两者的检测点相同：配置/参数变更审计。**
- ⭐⭐⭐ **「改 PROFIBUS 设备寻址」是我方此前完全没有的一类威胁语义，值得单独立一个认知。** 库内 11-25 Danfoss（改冷柜设定值）、11-29 Tolmin（改设定值使告警失效）改的都是「数值」；**改寻址改的是「拓扑」** —— 设备 A 的数据被送到设备 B，或者设备换了站名。⭐⭐ **在 DER 侧（我方托管的逆变器、站端设备）的对应形态不是 PROFIBUS，而是任何"标识/地址/映射关系"字段** —— 比如采集点号与设备实体的映射表、网关与站端的对应关系、Modbus 单元地址与实际设备的对齐。⭐⭐⭐ **可执行结论**：我方若维护「采集点 ↔ 物理设备」的映射关系，**该映射表就是寻址层**，它的每次变更都应与设备参数变更同级审计。**这是本条对我方最有价值的一条迁移。**
- ⭐⭐⭐ **官方与第三方都写明「不做利用推断」，而库内 11-18 已有一个反例（Java4Shell 官方未声明在野，后被证实）** —— 所以正确姿势是：**「官方未声明在野」不等于「安全」，只等于「当前无官方在野证据」**。⭐⭐ **这条的纪律价值在于防止我方把「未进 KEV」当成降级理由**：库内 11-18 已写「未进 KEV ≠ 安全」，本条再补一个具体案例：**两条 CVSS 8.8 / 8.1 的高危漏洞、涉及 Energy 行业、全球部署，但 KEV 里一条都没有、EPSS 最高 0.05419（且是别的产品的历史 CVE）**。⭐⭐ **对我方的实际含义恰恰在这里：既然这类漏洞不会被 KEV 提醒，我方的补丁优先级就更不能只依赖 KEV 目录** —— 库内 11-25 记的「官方取证分诊字段分级」与 11-26 记的「版本基线矩阵」必须自己维护，不能等目录推。
- ⭐⭐ **「custom 固件轨的修复包拿不到」这条，是台账结构问题不是技术问题。** 库内 11-26 已记「同一漏洞跨 8 条语言版本轨 → 版本台账必须记『轨 + 版本』二元组」，**本条给出 OT 侧的对应形态：轨 = 固件分支（standard / custom）**，且 **custom 轨的修复动作是「联系厂商」而不是「下载安装」** → **台账的「已修复」判定必须拆成「已公告修复版本」「我方已取得修复包」「我方已部署」三态**，否则我方会得到一份把「拿不到补丁」记成「已修复」的假绿账 —— **与库内同日 KEV 文档中 TYPO3「修复只在付费 ELTS」是同一条纪律的两个实例**。
- ⭐⭐ **22 与 44 两个受影响产品数被 CISA 分开给出，再次证明整改单不能按漏洞数计。** 库内 11-26 记 Danfoss 五条同一版本下限时应「按产品 × CVE 集合」打包；**本条是同一通告内两条漏洞、覆盖面差一倍（22 vs 44）的实例** → **一条通告的整改单应是矩阵（产品 × CVE），不是列表。**
- ⭐⭐ **第三方关于检测侧的表述值得整段引用，因为它与库内近三期的 OT 取证结论完全一致**：「EDR 不可用 → 只能靠网络会话 + 配置变更关联」。库内 11-25（丹佛斯：物理后果被发现）、11-29（斯洛文尼亚：员工例行巡检先于告警）都指向同一件事：**OT 现场的真实发现路径不是端点告警**。⭐⭐ **这为库内已提的「监控覆盖度自查表」再添一条硬依据：检测点必须落在配置变更与会话审计上，而不是只落在实测值越限上。**
- ⚠️ **必须守住的边界**：① **我方无 WAGO 使用证据 → 不得下「我方受影响」结论**；② **官方点名 Energy 行业 ≠ 我方受影响**；③ **CVSS 三套数值并列**；④ **「未进 KEV / 无在野声明」不得写成安全**；⑤ **softwsp 引用的 CVE-2012-1805 / CVE-2020-6969 / CVE-2025-0960 属 AutomationDirect-Koyo 侧历史 CVE，与本条 WAGO 无关**；⑥ **不得把本条与库内 11-28 记的 AutomationDirect C-More EA9 恶意工程文件混为一条**（不同厂商、不同漏洞、不同类型）。

---

## 六、参考意义

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| 网络安全（配置层 / 寻址层攻击的检测能力） | ① CVE-2026-80466：低权限 → 写配置 → root helper 脚本执行（两段式）；② CVE-2026-88850：低权限 → 改 **PROFIBUS 设备寻址与 SSA**；③ 第三方原文：EDR 不可用，只能靠 WBM 会话 + 配置变更关联；④ 官方缓解首条即「限制 WBM 访问 / 审计低权限账号」 | ✅ **进评审**（方向级·网络安全 + 护网）。落点：① **监控覆盖度自查表增一列「告警覆盖的是实测值还是也覆盖设定值/配置/映射关系」**（与库内 11-29 Tolmin 条同列，本条提供第二个独立样本 + OT 侧通用机理）；② **「低权限写入 + 特权进程/脚本消费」的数据流列入自查**（配置写入点、被高权限定时任务/服务读取的参数与表、队列消息）；③ **「采集点 ↔ 物理设备」映射表列为与设备参数同级审计对象**（依据：PROFIBUS 寻址被改的 OT 侧对应形态）；④ **自研服务凡存在「会话签名密钥可由客户端可见值推导」的设计，须具备「该会话是否已被伪造使用」的取证手段**（与同日 KEV 文档 CVE-2026-61500 同项合并）；⑤ **补丁优先级不得只依赖 KEV 目录**（依据：本条 8.8 / 8.1 且官方点名 Energy，却未进 KEV、EPSS 最高 0.05）。**不新开产物、不产专项整改** |
| 网络安全（台账结构与整改单形态） | 两条固件轨（standard / custom），custom 轨修复须联系厂商；受影响产品数 22 vs 44；无在野声明 | 🟡 **观察台账项（结构修正）**。落点：① **「已修复」拆三态：已公告修复版本 / 已取得修复包 / 已部署**；② **版本台账「轨 + 版本」二元组在 OT 侧的具体语义 = 固件分支**；③ **整改单按「产品 × CVE 矩阵」出，不按漏洞列表**。**不新开产物** |

---

## 七、总结输出

**一句话结论**：CISA 2026-12-01 发布 **ICSA-26-335-01**，WAGO OS Linux 两个漏洞覆盖 6 个控制器系列（CC100 / Edge Controller / PFC100 G2 / PFC200 G2 / TP600 / WP400）与两条固件轨（标准 `<4.10.0 (FW32)`、custom `<4.10.0 (70)`），关键基础设施行业**明确含 Energy**、全球部署，⭐⭐⭐ **库内首条「注入发生在配置写入点、执行发生在设备自带 root helper 脚本」的样本** —— **CVE-2026-80466**（WBM 路由配置命令注入，因输入校验不足，注入值被写入配置文件并**随后由特权 root helper 脚本处理** → 低权限远程攻击者获得 root 代码执行，CISA v3 **8.8**，22 个受影响产品）与 **CVE-2026-88850**（WBM 授权模型未强制全部 PROFIBUS 配置权限 → 低权限远程攻击者可改写 **root 拥有的 PROFIBUS 参数，含设备寻址与 SSA 设置**，第三方 8.1 / 转引 CERT@VDE 7.2，**44 个受影响产品**）；⭐⭐⭐ **本条对我方的价值是给库内 11-29 Tolmin 案的核心教训补上了第二个独立样本与通用机理 —— 「改的不是实测值，是配置与拓扑」**：改寻址改的是**设备之间的接线关系**（库内第三类 OT 操纵，前两类是改物理过程设定值与改设定值使告警语义失效），**其 DER 侧对应形态是我方的「采集点 ↔ 物理设备」映射表 → 该表须与设备参数同级审计**；⭐⭐⭐ **「低权限写入 + 特权消费」的两段式在我方自研平台同样成立**（低权限可写的配置、被高权限服务/定时任务读取的参数与落库表）→ **与库内 11-17 `phpAfterShell` 的「写入点与执行点分离」同族，且是「写入者低权限、执行者 root」版本**；⭐⭐⭐ **检测侧被第三方原文点名：工业控制器 EDR 不可用、只能靠「WBM 会话 + 配置变更关联」**（与库内 11-25、11-29 两案的真实发现路径一致）→ **监控覆盖度自查表的「告警覆盖的是实测值还是设定值/配置/映射关系」这一列，本期从个案升级为通用必答项**；⭐⭐ **台账结构三条修正**：custom 固件轨的修复包我方拿不到 → **「已修复」拆三态（已公告 / 已取得 / 已部署）**、**整改单按「产品 × CVE 矩阵」出（22 vs 44 说明覆盖面差一倍）**、**「轨 + 版本」二元组在 OT 侧的语义 = 固件分支**；⭐⭐ **补丁优先级不得只依赖 KEV 目录** —— 本条 CVSS 8.8 / 8.1、官方点名 Energy，却**未进 KEV、无在野声明**，而库内 11-18 已有「官方未声明在野后被证实在野」的反例（Java4Shell）；⚠️ **CVSS 三套数值并列（官方 8.8 / 第三方 8.1 / CERT@VDE 8.7·7.2）；我方无 WAGO 使用证据不得下受影响结论；官方点名 Energy ≠ 我方受影响；softwsp 引用的 CVE-2012-1805 等属 AutomationDirect-Koyo 侧历史 CVE 与本条无关；不得与库内 11-28 的 AutomationDirect C-More EA9 恶意工程文件混为一条**。

**落地去向**
- [ ] 产品特性
- [ ] 需求变更
- [ ] 专项整改
- [x] **方向级产物（网络安全 · 进评审）** —— ① **监控覆盖度自查表增列「告警覆盖的是实测值，还是也覆盖设定值 / 配置 / 映射关系」**（依据：Tolmin 与 WAGO 两个独立样本 + 第三方 OT 检测约束）；② **「低权限写入 + 特权进程消费」的数据流列入自查**（配置写入点、高权限服务/定时任务读取的参数与落库表）；③ **「采集点 ↔ 物理设备」映射表列入与设备参数同级的审计对象**（依据：PROFIBUS 寻址被改的 OT 侧对应形态）；④ **自研服务「会话签名密钥可由客户端可见值推导」者，须具备「该会话是否已被伪造使用」的取证手段**（与同日 KEV 文档 CVE-2026-61500 合并为同一项）；⑤ **补丁优先级不得只依赖 KEV 目录**（依据：8.8/8.1 且官方点名 Energy 却未进 KEV） → **不新开产物、不产专项整改**
- [x] **观察台账项（台账结构修正）** —— ① **「已修复」拆三态：已公告修复版本 / 已取得修复包 / 已部署**（依据：custom 轨修复须联系厂商）；② **整改单按「产品 × CVE 矩阵」出**（依据：同一通告内 22 vs 44）；③ **版本台账「轨 + 版本」二元组在 OT 侧的语义 = 固件分支（standard / custom）** → **不新开产物**

---

## 参考链接

- [CISA KEV 2026-11-30 批次两条（Rejetto HFS + TYPO3 CMS）](cisaKev20261130Batch-2026-11.md) —— 同日共享同一份官方 feed 快照
- [Danfoss AK-SM 8xxA 制冷控制器案卷（国家级归因 · 物理过程被操纵 · 撤网优先）](danfossAksmRefrigerationCampaign-2026-11.md) —— 改「物理过程设定值」的第一类
- [Tolmin 冷库设定值被改 100°C（告警语义被绕过）](tolminFreezerSetpointManipulation2026-2026.md) —— 改「设定值使告警失效」的第二类
- [EPICS 工控漏洞 + 光伏 DER 暴露面](epicsDerExposure-2026-11.md) —— 「采集点 ↔ 物理设备」映射类的既有库内样本
- [CISA ICSA-26-328 恶意工程文件 → 工程工作站](icsa26328EngineeringFileAttackSurface-2026-11.md) —— 同为 AutomationDirect 生态但不同漏洞，不得混为一条
- [CISA ICSA-26-323-03：libumqtt 整数下溢（无补丁 · 维护者失联）](libumqttCve2026125132-2026-11.md) —— 「通用库不修」的最坏形态
- [2026-12-02 日报](../briefings/2026-12-02-daily.md)
- [📐 采集与评审规范](../meta/pipeline.md)
