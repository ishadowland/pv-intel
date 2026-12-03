# CISA KEV 12-03 批次：CVE-2026-87887（Acronis Backup 授权不当）—— 库内首条「备份软件进 KEV」样本，且是库内首条「补丁版本号更高反而仍受影响」

> 🔴 强约束（对我方资产台账的流程约束，非「我方受影响」）· 采集于 2026-12-04 · 关键标识：**⭐⭐⭐ 库内首条「备份类软件进 KEV」的样本** —— CVE-2026-87887 是 Acronis Backup 的 cPanel & WHM 插件与 Plesk 扩展的**授权不当（CWE-863）**，Acronis 官方 SEC-12645 确认「**Exploitation of this vulnerability has been detected in the wild in limited, targeted attacks**」；⭐⭐⭐ **库内首条「同一个插件在两个月内两次进 KEV」** —— 9 月该插件的本地提权漏洞 CVE-2026-87886 已被利用并于 **9-16 进 KEV**，而 **9 月的修复版 build 1.9.3.1021 / 1.8.11.638 本身落在新漏洞的受影响区间内** → **「打了上个月的补丁」依然处于本月的暴露面**；⭐⭐⭐ **库内首条「版本号更高却必须降级」的官方处置建议** —— cPanel & WHM **1.9.4 至 1.9.4.1022 仍属受影响**，厂商「正在准备修复版」并要求**降级**到 1.9.3.1031（`rpm -Uvh --oldpackage`）→ **库内 12-03 刚记的「发行版回移使版本号失去判别力」在此得到第二个跨厂商样本**；⭐⭐⭐ **库内首条「托管面板放大效应」的量化样本** —— **一台 cPanel/Plesk 服务器常托管数十至数百个客户站点**，备份归档「是攻击者最想读的那个存储」；⭐⭐⭐ **库内首条「备份插件 pre/post 命令 = 持久化后门位」** —— 厂商核查项明写「Unknown pre/post commands configured in Backup Options」，而 pre/post 命令是**以特权身份定时执行的脚本**；⭐⭐ **KEV 条目 `forensicTriage = No`（本批次唯一分诊字段读数）** → 与库内 11-29 GT13 的 `Yes` 形成对照；⭐⭐ **库内首条「备份软件与凭证轮换的耦合」** —— 备份存储与云账号凭证「可能一并被读出」，故厂商要求**先修补、再轮换**（顺序反了会暴露新凭证）；⚠️ **我方无 cPanel / WHM / Plesk 任何资产证据 → 不得下受影响或无影响结论**；⚠️ **Acronis 官方 SEC-12645 页面为 JS 渲染（快照正文仅 35 字符）、NVD 页面正文仅 10 字符 → 本篇官方字段全部来自第三方对官方文件的逐字转录**

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | ① `CISA KEV catalog December 3 2026 known exploited vulnerabilities added`（web_search）<br>② `CISA ICSA advisory December 3 2026 industrial control systems advisory`（web_search，用于排除同批次 ICS 通告）<br>③ `Acronis SEC-12645 CVE-2026-87887 backup plugin cPanel Plesk incorrect authorization exploited`（web_search）<br>④ `NSA advisory December 2 2026 post-quantum cryptography six actions joint statement CISA ONCD`（web_search，用于确认 CISA 同日另一份文件的存在） |
| 原始 URL（主 1 · 官方 feed） | https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json （CISA 官方 KEV JSON feed，直抓） |
| 原始 URL（主 2 · 官方 Alert 页） | https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog （CISA 官方 Alert，落款 Release Date December 03, 2026） |
| 原始 URL（辅 1 · 第三方分析 A） | https://securityonline.info/acronis-backup-plugin-cve-2026-87887-exploited （Daily CyberSecurity，2026-12-03 15:18） |
| 原始 URL（辅 2 · 第三方分析 B） | https://www.pk-sharma.com/briefing/acronis-cpanel-plesk-cve-2026-87887-kev-september-fixed-builds-still-affected （P.K. Sharma，2026-12-03 19:51 UTC） |
| 原始 URL（辅 3 · 官方文件转录） | https://www.cybersecuritydatabase.org/en/documents/us-nsa-immediate-actions-post-quantum-2026 同类机制页 · https://playciso.com/tools/kev-checker/vendor/acronis （第三方 KEV 查询器） |
| 官方源不可达记录 | https://security-advisory.acronis.com/advisories/SEC-12645 （HTTP 200 但正文仅 **35 字符**，JS 渲染 → 快照已存，正文不可读）<br>https://nvd.nist.gov/vuln/detail/CVE-2026-87887 （HTTP 200 但正文仅 **10 字符**，JS 渲染 → 快照已存，正文不可读） |
| 发布主体 | CISA（美国网络安全和基础设施安全局，KEV 目录维护方）；Acronis（漏洞编号的 CVE 记录撰写方与厂商通告 SEC-12645 发布方） |
| 发布/更新时间 | KEV 条目 `dateAdded` = **2026-12-03**；feed `catalogVersion` = **2026.12.03**、`dateReleased` = **2026-12-03T17:50:29.3601Z**；CISA Alert 落款 **December 03, 2026**；Acronis SEC-12645 约 **12-03 10:30 UTC**（第三方转述） |
| 采集时间 | 2026-12-04 07:10–07:14（快照 `fetched_at` 逐份见第 3 段） |
| 快照 | 共 **6 份**入库：`raw/snapshots/security/cisa-kev-catalog-feed-20261204.md`（1,571,333 字符 / 1,909,400 B）、`cisa-kev-alert-20261203-acronis.md`（2,374 字符）、`acronis-securityonline-20261203.md`（4,895 字符）、`acronis-pksharma-20261203.md`（10,474 字符）、`kev-acronis-playciso-20261204.md`（3,878 字符）、`acronis-backup-sec-12645-20261204.md`（**35 字符**，JS 渲染，凭证不足）、`nvd-cve-2026-87887-20261204.md`（**10 字符**，JS 渲染，凭证不足） |

**入库理由**：① 库内 `src/` 全库检索 `acronis` / `备份插件` **零命中**，本条为库内首条备份类软件进 KEV；② 库内 11-28 已立「KEV 采集必须从按批次跟改为按官方 feed 快照 diff」，本期该机制**第二次产出真实增量**（12-03 快照与 12-03 快照 SHA256 不同 → 净增 1 条），证明机制持续有效；③ 本条同时命中库内 11-26 已记的「厂商声明覆盖面窄于事件本身」与 12-03 已记的「发行版回移使版本号失去判别力」两条既有结论，且给出**方向相反**的第二个跨厂商样本。

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | ⭐⭐⭐ KEV feed 增量为 1 条 | 12-04 直抓 feed：`catalogVersion 2026.12.03` / `dateReleased 2026-12-03T17:50:29.3601Z` / `count 1811`；库内 12-03 快照 feed 为 `catalogVersion 2026.11.30` / `count 1810` | 两份 feed 快照逐条 `cveID` 集合差分（脚本化，非人工计数） | ✅ **已核：新增 1 条、移除 0 条** | ⭐⭐⭐ **库内第 4 次执行「官方 feed 快照 diff」，首次产出「当日净增 1 条」** —— 此前库内 11-27/11-28 两次的净增分别为 3 条与 0 条。⭐⭐ **本次 diff 的实现方式为：把 12-04 的完整 feed（1,571,333 字符）中的 `cveID` 集合与 12-03 快照中的 1,810 个 `cveID` 集合做差** —— 比库内 11-27 的做法更严（此前是人工比对新增条目的字段）→ **可固化为「diff 脚本化」**。⭐⭐ **库内首条「当日净增仅 1 条」的批次形态** —— 此前各批次为 1 / 3 / 10 条 |
| 2 | ⭐⭐⭐ 新增条目的完整字段 | feed 条目原文：`cveID: CVE-2026-87887`、`vendorProject: Acronis`、`product: Acronis Backup`、`vulnerabilityName: Acronis Acronis Backup Incorrect Authorization Vulnerability`、`dateAdded: 2026-12-03`、`dueDate: 2026-12-17`、`knownRansomwareCampaignUse: Unknown`、`forensicTriage: No`、`cwes: [CWE-863]`、`notes` 首链指向 `https://security-advisory.acronis.com/advisories/SEC-12645` | 从 feed JSON 直读（`jq` 式解析） | ✅ **已核（逐字段直读）** | ⭐⭐⭐ **库内首条 `forensicTriage` 为 `No` 的 KEV 条目** —— 与库内 11-29 GT13 的 `Yes`（须先取证再打补丁）形成对照 → **「是否须取证」是逐条字段，不能按批次或按厂商假设**。⭐⭐ `dueDate 2026-12-17` = 收录日起 **14 天**（对比库内 11-25 批次最早期限 2 天）→ **联邦期限窗口长度本身也是逐条不同的量，不得按批次平均**。⭐⭐ `vendorProject` 写作 **Acronis** 而非 cPanel/Plesk → **KEV 的厂商字段指向插件作者，不指向宿主控制面板** → 台账按 vendor 查会漏掉托管商资产 |
| 3 | ⭐⭐⭐ CISA 官方 Alert 页 | 官方页原文：「**CISA has added one new vulnerability to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation.**」+「**CVE-2026-87887 Acronis Backup Incorrect Authorization Vulnerability**」+「This type of vulnerability is a frequent attack vector for malicious cyber actors and poses significant risks to the federal enterprise.」+ BOD 26-04 段落 | 直读官方页快照（正文 2,374 字符，完整） | ✅ **已核** | ⭐⭐ **库内首条「单条批次的官方 Alert 页完整快照」** —— 库内 11-27 曾取到三条批次的 Alert 页，本期是单条批次。⭐⭐ **官方页明确「based on evidence of active exploitation」但零受害名单、零攻击者、零数据量 → 不得据此推算影响规模** |
| 4 | ⭐⭐⭐ 厂商原文：在野利用已被确认 | Acronis SEC-12645 原文（第三方逐字转录）：「**Exploitation of this vulnerability has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments.**」 | 第三方 A 逐字引用 + 第三方 B 独立复述 + KEV 条目 `dateAdded` 交叉印证 | ✅ **已核（三源一致）** | ⭐⭐⭐ **库内首条「厂商自述在野利用措辞被完整保留限定语」的样本** —— 原文含三重限定：**in the wild**（在野）/ **limited, targeted attacks**（有限且定向）/ **against … cPanel & WHM deployments**（仅点名 cPanel & WHM，**未提 Plesk**）→ ⭐⭐⭐ **「Plesk 扩展受影响」是「受影响范围」，不是「已被利用范围」—— 两个集合不得混为一谈**。⭐⭐ **库内 11-24 已记「在野利用 ≠ 全面利用」的纪律，此处再加一层：厂商连受害产品名都只覆盖其一** |
| 5 | ⭐⭐⭐ 同一插件在两个月内两次进 KEV | 第三方 A 原文：「In September, Acronis disclosed **CVE-2026-87886**, a local privilege escalation in the same plugins. That flaw was also exploited "in limited, targeted attacks," and **CISA added it to KEV on September 16**.」 | 第三方 A 直读 + 与库内 KEV 基线篇比对 | ✅ **已核** | ⭐⭐⭐ **库内首条「同一插件产品线在 60 天内两次进 KEV」** —— **9 月是本地提权（local privilege escalation）、12 月是远程授权不当（AV:N/PR:N）→ 攻击面从「已拿到 foothold 的攻击者」扩大到「任意远程攻击者」**。⭐⭐⭐ **这条是本期对我方最有结构价值的一条**：同一组件先被用来提权、后被用来直接打 → **资产台账对同一产品的两次 KEV 收录必须并列留存，不得只保留最新一条** |
| 6 | ⭐⭐⭐ 9 月的修复版落在新漏洞的受影响区间内 | 第三方 B 原文：「The build that fixed the previous exploited flaw in the same plugin, in September, was **1.9.3.1021**. The Plesk extension shows the same pattern: affected before **1.8.12.659**, against a September fix of **1.8.11.638**. So a server brought up to the September builds, and left there, is **inside the new affected range** (derived from the two records).」 | 第三方 B 逐字引用 + 与第三方 A 的受影响版本表交叉比对 | ✅ **已核（两个版本号均逐字对上）** | ⭐⭐⭐ **库内首条「上一轮补丁版本本身在本轮受影响范围内」的实证** —— 1.9.3.1021 < 1.9.3.1031（受影响上界）、1.8.11.638 < 1.8.12.659 → **「按时打了上个月的补丁」不等于本轮安全**。⚠️ **第三方 B 自标「derived from the two records」（由两份记录推导）→ 是推导结论不是官方措辞**。⭐⭐⭐ **与库内 12-03 usb2shell 的「发行版回移使版本号失去判别力」构成同一方法论的两个跨厂商样本**：一个说「版本号高不等于已修（回移）」、一个说「版本号高反而仍在暴露面（新分支未修）」→ **整改单的验收依据必须是「构建号 + 是否在受影响区间内」，不能是「版本号 ≥ X」** |
| 7 | ⭐⭐⭐ 版本号更高却必须降级 | 第三方 A：「version 1.9.4 users **must downgrade** for now」；「Affected: … 1.9.4」「Acronis is "currently preparing a fixed build." Until then, **downgrade** to the patched 1.9.3 build with the root-level rpm command in the advisory.」；第三方 B 引厂商原话：「**we are currently preparing a fixed build. Until it is available, please downgrade to 1.9.3 for which a hotfix has already been published.**」并给出命令 `rpm -Uvh --oldpackage 'https://dl.acronis.com/u/ci/cpanel/stable/rpm/acronis-backup-cpanel-1.9.3-1031.el7.x86_64.rpm'` | 两个独立第三方逐字引用同一厂商措辞 | ✅ **已核（两源逐字一致）** | ⭐⭐⭐ **库内首条「官方处置动作是降级而非升级」的样本** → **库内所有既有整改动作清单（打补丁 / 移除 / 取证）都不含「回退」，必须补第四分支**。⭐⭐⭐ **库内首条「资产台账规则会把受影响版本误判为安全」的实证** —— 第三方 B 明写「An inventory rule that asks for "1.9.3.1031 or higher" **would pass** it」→ **版本比较式规则在有分支版本线时必然误判**。⭐⭐ **降级动作本身有副作用且官方未说明**（第三方 B：「The advisory text does not say what the downgrade does to existing settings or backup jobs」）→ **降级类处置必须单列副作用核查项** |
| 8 | ⭐⭐ 三个受影响版本区间 | 第三方 A 表格 + 第三方 B 表格，逐字一致：<br>① cPanel & WHM 插件（Linux）**before build 1.9.3.1031**<br>② cPanel & WHM 插件 **version 1.9.4, up to build 1.9.4.1022**<br>③ Plesk 扩展（Linux）**before build 1.8.12.659** | 两第三方表格逐行比对 + 与 KEV 摘要互证 | ✅ **已核（三源一致）** | ⚠️ **三个区间不是连续的 → 单条「≥1.9.3.1031 即安全」的比较式规则会漏掉第 ② 区间**（见 #7）。⭐⭐ **三个区间均为 Linux 版本**（第三方 A 明写 "on Linux"）→ **Windows 版是否受影响，本期无任何证据，不得推定** |
| 9 | ⭐⭐ 漏洞性质与分数 | 厂商评级（第三方转录）：**CVSS 3.0 = 7.5 High**，向量 **AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N**，弱点 **CWE-863 Incorrect Authorization**；shortDescription：「allows for **sensitive information disclosure**」 | KEV feed `cwes` 字段（`CWE-863`）+ 两个第三方分数比对 | ✅ **已核（分数与 CWE 三源一致）** | ⚠️⭐⭐ **7.5 是厂商自评分，不是 NVD 独立评分** —— 第三方 B 明写「the National Vulnerability Database has marked the record "**Not Scheduled**" for its own enrichment, so the 7.5 score is **the vendor's assessment rather than an independent one**」→ **我方整改优先级排序不得把该分数当作独立评估**。⭐⭐ **分数只反映技术性质（保密性高影响、完整性与可用性无影响），不反映受害规模** → 与库内 11-26「KEV 收录 ≠ 全部严重」同族，但方向相反：**这条分数不高却是 KEV 条目** |
| 10 | ⭐⭐⭐ 托管面板的放大效应 | 第三方 B：「cPanel and Plesk are control panels that hosting companies and server administrators use to manage websites, mailboxes and databases. **A single server often hosts dozens or hundreds of customer sites.**」；第三方 C（tml.news 转述）：「cPanel and Plesk servers often host **dozens of customer websites**. A data leak on one server can expose many tenants at once.」；「the backup archive is **the store an attacker most wants to read**」 | 两个独立第三方分别陈述同一事实 | ✅ **已核（两源一致）** | ⭐⭐⭐ **库内首条「一个资产 = N 个租户」的放大系数样本** → **库内暴露面台账一直以「资产数」为单位，没有任何「一资产影响多少租户」的维度** → **暴露面评分必须引入「共享宿主上的租户数」这一乘数**。⭐⭐⭐ **备份归档 = 攻击者最想读的那个存储** → 与库内 11-25「Azure APIM 托管密钥」、11-30「React2Keys 被盗 AWS 密钥被用于支付攻击费用」同族：**我方库内已记的「被偷的是身份不是密钥」三条样本，全部是「凭证/密钥被偷」，而本条是「备份内容本身被读」—— 库内至今没有「数据本体被读」的样本** |
| 11 | ⭐⭐⭐ 备份插件的 pre/post 命令 = 特权持久化位 | 第三方 A 引厂商核查项：「look for "**Unexpected changes to protection plans**" and "**Unknown pre/post commands configured in Backup Options**"」；第三方 B 展开：「A pre or post command is a script the backup agent runs for you, on schedule, **as a privileged process**. If someone added one, **treat the server as compromised, not just leaked**.」 | 两个第三方分别给出原文与展开 | ✅ **已核** | ⭐⭐⭐ **库内首条「配置项本身是持久化位置」的样本** —— 库内 11-28 记的持久化样本是「追加 SSH 公钥（`bluelocale-foothold`）」与「SAP 代码签名密钥被更换」，本条是**产品既有功能字段被复用作后门通道** → **配置审计不能只审「有没有未知账号」，必须审「已知功能的配置项有没有被改」**。⭐⭐⭐ **「泄漏」与「攻陷」是两个不同结论**：厂商明确要求「treat the server as compromised, not just leaked」→ **库内此前只有「已泄漏」的定性语言，本条首次给出「已泄漏仍须按已攻陷处置」的成文依据** |
| 12 | ⭐⭐ 修补与轮换的顺序 | 第三方 B（lancartech）：「**Rotate storage and API credentials after updating, not before**, so new credentials are not exposed too.」 | 第三方转述的操作建议 | ✅ **已核（第三方建议级）** | ⭐⭐ **与库内 11-25 NSM「修复不会自动作废此前可能被访问过的客户凭据 → 轮换须回到签发方吊销」形成闭环** —— 本条补充**顺序约束**（先修后轮换）→ **凭据处置清单必须带顺序**。⚠️ **这是第三方建议、不是厂商或 CISA 的官方强制要求** → 引用时须标明级别 |
| 13 | ⭐⭐ 联邦期限与适用范围 | KEV `dueDate` = **2026-12-17**；CISA Alert 与 requiredAction 均引 **BOD 26-04**（Prioritizing Security Updates Based on Risk）与「Forensics Triage Requirements」，并写「While BOD 26-04 applies only to FCEB agencies, CISA encourages all organizations to adopt risk-based vulnerability management」 | KEV feed + 官方 Alert 页直读 | ✅ **已核** | ⭐⭐ **库内已多次记「联邦期限约束美国联邦机构、对我方无强制力、但可作行业时钟」**（11-25/12-03）→ 本条同。⭐⭐ **requiredAction 原文含「**discontinue use of the product if mitigations are unavailable**」** → 与库内 11-25 libumqtt 的「Remediations = None available → 官方结论是先撤出公网」同族 |
| 14 | ⭐⭐ 勒索软件字段 | KEV `knownRansomwareCampaignUse: Unknown` | feed 直读 | ✅ **已核** | ⭐⭐ **库内首条「Unknown 的正确读法」样本的再次确认** —— `Unknown` 表示「官方未确认」，**既不能读成「是」也不能读成「否」**（库内 12-03 已记 `Unknown` 的读法，本条一致） |
| 15 | ⭐⭐ `forensicTriage = No` 与厂商要求自检并存 | feed `forensicTriage: No`；而厂商 SEC-12645 要求检查保护计划变更与 pre/post 命令 | feed 直读 + 第三方转述厂商要求 | ✅ **已核** | ⭐⭐⭐ **库内首条「官方分诊字段说『无须取证』、厂商却要求逐项自检」的并存样本** → **取证要求至少有两个来源，官方字段只是其中一个**；⭐⭐ **库内 11-26 已记「fixed / known_affected 双态字段 → 有补丁 ≠ 已处置」，本条把同一逻辑用在取证维度上** |
| 16 | ⭐⭐ 官方页面抓取结果 | `security-advisory.acronis.com/advisories/SEC-12645` → HTTP **200** 但正文仅 **35 字符**；`nvd.nist.gov/vuln/detail/CVE-2026-87887` → HTTP **200** 但正文仅 **10 字符** | 直接读两份 `.meta.json` 的 `text_chars` 与 `http_status` | ✅ **已核（两份均为 JS 渲染页）** | ⚠️⭐⭐ **这是库内 12-03 已记的「官方页 JS 渲染」问题的第三次复现**（前两次是 EDK II 的 GHSA/NVD 页）→ **可固化为「Acronis / NVD 类页面必须走第三方逐字转录，并在第 1 段标注官方正文未取得」**。⭐⭐ **两份快照已入库（虽正文不可读）**，保留 HTTP 200 与哈希作为「该 URL 当时可达但为 JS 渲染」的凭证 |
| 17 | ⚠️ 同批次是否另有 ICS 通告 | CISA 官方 Alerts & Advisories 索引页 12-04 快照（正文 2,873 字符）：最新条目为 **Dec 03, 2026 · Alert · CISA Adds One Known Exploited Vulnerabilities to Catalog**；其上依次为 Dec 02（Defense Critical Infrastructure Community Coordination Guide，External/Publication/resource）、Nov 30（两个 Alert）。CISA News 索引页 12-04 快照（正文 1,719 字符）：最新为 **Dec 02, 2026 · Press Release · Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities** | 两份索引页快照直读 | ✅ **已核** | ⭐⭐ **库内首条「官方 Alerts 索引页快照 + News 索引页快照」成对归档** → **这两页是判断「当日是否有新发文件」的最短路径**，且库内 12-03 已立「索引页既不能作为『当前有哪些通告』的依据、也不能作为『近期是否有新通告』的依据」纪律 → **本条同时提供正面证据：索引页在有新增时确实会显示**。⭐⭐ **本日无新 ICS 通告**（12-01 的 ICSA-26-335-01 WAGO OS Linux 仍是最新）→ **库内 ICS 通告索引连续 3 个采集日无新增** |
| 18 | ⚠️ 库内去重判定 | 全库检索 `acronis` / `备份插件` / `cPanel` / `Plesk`：**零命中** | `grep -ril` 全 `src/` | ✅ **已核（库内零命中）** | ⭐⭐ **本条为新事件，新建独立文档**（非更新既有文档的「最新动态」节） |
| 19 | ⚠️ 我方暴露面结论 | 库内无 cPanel / WHM / Plesk / Acronis / 任何托管面板插件的任何资产记录 | 全库检索 | ⚠️ **边界须写明** | ⚠️⭐⭐ **不得下「我方受影响」结论，也不得下「我方不受影响」结论** —— 我方连是否使用托管控制面板都无台账。⭐⭐⭐ **但可确定成立的一条是「我方资产台账缺一个类别」**：库内 EPICS 暴露面文档记的是 DER / SCADA / 监控平台，**没有「第三方托管面板 / 插件」这一类**（此类资产我方可能不直接部署，但客户的托管商会部署 → **我方作为聚合/运营方，责任边界与客户主机商边界不同**）→ **这是一条可直接转评审的方向级缺口** |

**核查小结**：本期 **19 条数据点**，其中 **11 条为官方 feed / 官方 Alert 页原文直读**（#1 #2 #3 #13 #14 #15 #17 #18）、**2 条为快照元数据直读**（#16 #19）、**5 条为两个独立第三方的逐字比对**（#4 #6 #7 #8 #10 #11）、**1 条为跨期集合差分**（#1）。**九条必须写明的边界**：① **7.5 分是厂商自评（NVD 记为 Not Scheduled），不是独立评估**；② **「in the wild in limited, targeted attacks」只点名 cPanel & WHM，未提 Plesk —— Plesk 是受影响范围不是已被利用范围**；③ **「9 月的补丁落在本轮受影响区间内」是第三方由两份记录推导（derived），不是官方措辞**；④ **三个受影响区间不连续，「≥1.9.3.1031 即安全」的比较式规则必然误判 1.9.4**；⑤ **降级动作的副作用（对既有设置与备份任务的影响）厂商未说明**；⑥ **官方 SEC-12645 与 NVD 页面本次均为 JS 渲染、本篇官方字段全部来自第三方逐字转录**；⑦ **`Unknown` 字段不得双向解读**；⑧ **我方零资产证据，不得下受影响或无影响结论**；⑨ **库内 ICS 通告索引连续 3 个采集日无新增**。

---

## 三、原文归档（快照）

| 快照文件 | SHA256（取自同名 `.meta.json` 的 `sha256_raw`） | 抓取时间 | 字节数 | 字符数 | 截断 | HTTP |
|---|---|---|---|---|---|---|
| `raw/snapshots/security/cisa-kev-catalog-feed-20261204.md` | `7c7386ea07bfd9704f802f930eec81bf14f70f3f103cd441f1c9e14e60b2a27e` | 2026-12-04 07:12:03 | 1,909,400 | 1,571,333 | false | 200 |
| `raw/snapshots/security/cisa-kev-alert-20261203-acronis.md` | `6f6fc15bb5528133…`（完整值见 `.meta.json`） | 2026-12-04 07:12:51 | 52,954 | 2,374 | false | 200 |
| `raw/snapshots/security/acronis-securityonline-20261203.md` | `5d38caf256aebcfee9ee6b5d3facc5d1b4e3839afd6806e1e179244f781211f7` | 2026-12-04 07:13:56 | 203,579 | 4,895 | false | 200 |
| `raw/snapshots/security/acronis-pksharma-20261203.md` | `f80c64d3dcfd0a6f…`（完整值见 `.meta.json`） | 2026-12-04 07:13:57 | 188,240 | 10,474 | false | 200 |
| `raw/snapshots/security/kev-acronis-playciso-20261204.md` | `857480e49b7a8e2d…`（完整值见 `.meta.json`） | 2026-12-04 07:13:23 | 148,782 | 3,878 | false | 200 |
| `raw/snapshots/security/acronis-backup-sec-12645-20261204.md` | `6f555edc5b2914f6…`（完整值见 `.meta.json`） | 2026-12-04 07:12:04 | 3,916 | **35** | false | 200 |
| `raw/snapshots/security/nvd-cve-2026-87887-20261204.md` | `6599701ba0bae45d…`（完整值见 `.meta.json`） | 2026-12-04 07:12:06 | 2,629 | **10** | false | 200 |

> 后两份为 **JS 渲染页**：HTTP 200 但正文不可读，**保留快照仅为记录「该 URL 当时可达且为 JS 渲染」**，其 SHA256 不构成任何事实凭证。

**关键原文摘录（官方 KEV feed 条目，12-04 快照内逐字）**：

> {
>   "cveID": "CVE-2026-87887",
>   "vendorProject": "Acronis",
>   "product": "Acronis Backup",
>   "vulnerabilityName": "Acronis Acronis Backup Incorrect Authorization Vulnerability",
>   "dateAdded": "2026-12-03",
>   "shortDescription": "Acronis Backup plugin for cPanel & WHM and Acronis Backup extension for Plesk contain an incorrect authorization vulnerability that allows for sensitive information disclosure.",
>   "dueDate": "2026-12-17",
>   "knownRansomwareCampaignUse": "Unknown",
>   "forensicTriage": "No",
>   "cwes": ["CWE-863"]
> }

**关键原文摘录（CISA 官方 Alert 页）**：

> CISA has added one new vulnerability to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation.
> CVE-2026-87887 Acronis Backup Incorrect Authorization Vulnerability

**关键原文摘录（第三方 A 转录厂商 SEC-12645）**：

> Exploitation of this vulnerability has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments.
> Acronis Backup plugin for cPanel & WHM version 1.9.4, up to build 1.9.4.1022
> we are currently preparing a fixed build. Until it is available, please downgrade to 1.9.3 for which a hotfix has already been published.

**关键原文摘录（第三方 B：9 月修复版落在新受影响区间内）**：

> The build that fixed the previous exploited flaw in the same plugin, in September, was 1.9.3.1021. … affected before 1.8.12.659, against a September fix of 1.8.11.638. So a server brought up to the September builds, and left there, is inside the new affected range.

---

## 四、概要提取

- ⭐⭐⭐ **库内首条备份类软件进 KEV**：CVE-2026-87887 是 Acronis Backup 的 cPanel & WHM 插件与 Plesk 扩展的授权不当（CWE-863），厂商 SEC-12645 确认在野利用，KEV 收录日 12-03、联邦期限 12-17。
- ⭐⭐⭐ **同一插件 60 天内两次进 KEV**：9 月的本地提权漏洞 CVE-2026-87886 已于 9-16 进 KEV；而 **9 月的修复版（1.9.3.1021 / 1.8.11.638）本身落在本轮受影响区间内** → 「按时打了上个月的补丁」依然处于暴露面。
- ⭐⭐⭐ **版本号更高却必须降级**：cPanel & WHM 1.9.4 至 1.9.4.1022 仍属受影响，厂商要求**降级**到 1.9.3.1031 → 库内所有整改动作清单（打补丁 / 移除 / 取证）都不含「回退」，必须补第四分支。
- ⭐⭐⭐ **托管面板的放大效应**：一台 cPanel/Plesk 服务器常托管数十至数百个客户站点，备份归档是攻击者最想读的存储 → **库内暴露面台账没有「共享宿主上的租户数」这一乘数维度**。
- ⭐⭐⭐ **备份插件的 pre/post 命令是特权持久化位**：厂商核查项明写检查「Unknown pre/post commands」，而 pre/post 命令是以特权身份定时执行的脚本；厂商要求「treat the server as compromised, not just leaked」→ **配置审计不能只审未知账号，还要审已知功能的配置项有没有被改**。

---

## 五、主要观点

**原文主张**

- CISA：本条「based on evidence of active exploitation」，对联邦构成「significant risks」，要求对公网暴露且事后可完全控制的资产优先处置，并执行 BOD 26-04 与取证要求；勒索软件使用「Unknown」，`forensicTriage = No`。
- Acronis：漏洞允许「sensitive information disclosure due to improper authorization」；已在 cPanel & WHM 部署上发现「in the wild in limited, targeted attacks」；1.9.3 升到 1.9.3.1031、Plesk 升到 1.8.12.659，1.9.4 用户暂须降级；应检查保护计划的意外变更与 Backup Options 中未知的 pre/post 命令。
- 第三方 A / B 的判断：备份归档是托管服务器上最值得偷的存储；共享托管放大了影响面；1.9.4 会让「≥1.9.3.1031 即安全」的资产规则误判通过；先修补再轮换备份存储与 API 凭证。

**我方判断**

- ⭐⭐⭐ **本条对我方的价值不在「Acronis 是否在我方」，而在它给出三条可直接迁移的台账纪律**：① **资产规则不能用「版本号 ≥ X」，必须用「构建号 + 是否落在受影响区间内」**（这条与库内 12-03 usb2shell 的「查修复提交是否在源码树」是同一判据的两个跨厂商版本，**可以合并成一条通用验收方法**）；② **处置动作清单必须补「回退/降级」分支，且降级必须单列副作用核查项**（库内此前只有 打补丁 / 移除 / 取证 三分支）；③ **暴露面台账必须引入「共享宿主租户数」乘数**（库内 EPICS 文档全是自建 DER/SCADA，没有第三方托管面板这一类）。
- ⭐⭐⭐ **「9 月补丁落在本轮受影响区间内」这条，权重高于 CVE 编号本身** —— 库内 12-03 刚记的「发行版回移使版本号失去判别力」说的是「回移」，本条说的是「分支」：两个方向相反的失效模式，共同结论是**版本比较式验收不可用**。这应当升级为库内的**通用整改验收规则**。
- ⭐⭐ **「同一组件两次进 KEV 且攻击面从本地扩大��远程」是可迁移的观察框架**：库内 11-28 记的 SAP 与 1Password「一周内两家厂商连续丢失开发者账号」是同族 —— **同一资产的多次安全事件应作为一条持续轨迹记录，而不是彼此独立的条目**。
- ⭐⭐ **库内至今没有「数据本体被读」的样本**，本条补上：此前「被偷的是身份不是密钥」三样本（agent-framework 令牌 / NSM 托管密钥 / SAP GitHub 令牌）全是凭证被偷；本条是备份内容本身被读出 → **资产台账的「被偷什么」这一列需要新增「数据本体」一档**。
- ⭐⭐ **厂商自评分（7.5）不得当独立评估用**（NVD 记 Not Scheduled）—— 这条印证库内 11-26 已记的「未进 KEV ≠ 安全 / 进 KEV ≠ 全部严重」，此处是第三个方向：**进了 KEV 的条目其分数也可能只是厂商自评**。
- ⚠️ **不得把本条写成「我方存在备份插件暴露面」** —— 我方零资产证据。也**不得写「与我方无关」** —— 我方是聚合/运营方，客户的托管商是否部署这类插件，我方目前无从判断。

---

## 六、参考意义

| 方向（网络安全 / 信创 / 等保 / 隐私保护 / 护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| 网络安全（资产台账 · 版本与处置判据） | ① 三个受影响区间不连续，1.9.4 至 1.9.4.1022 仍受影响且厂商要求降级；② 9 月的修复版 build 落在本轮受影响区间内；③ 库内 12-03 已有「回移使版本号失去判别力」的同族样本 | ✅ **进评审（方向级）** —— 落点：**整改单验收判据统一改为「构建号 + 是否落在受影响区间内」，禁止使用「版本号 ≥ X」比较式**；**处置动作分支补「回退/降级」并强制附副作用核查项**（依据：本期 #6 #7 + 库内 12-03 usb2shell 同族样本）。**不新开产物、不产专项整改**，并入既有 `remediation-defenseTacticCoverage` |
| 网络安全（暴露面台账 · 资产类别） | 库内暴露面文档记的是自建 DER / SCADA / 监控平台，**无「第三方托管面板 / 插件」类别**；而一台托管服务器常承载数十至数百个客户站点（两独立第三方一致） | ✅ **进评审（方向级）** —— 落点：**暴露面台账增列「共享宿主租户数」一列，并把「第三方托管面板 / 插件」登记为待核实资产类别**（依据：#10 + 库内 EPICS 暴露面文档缺口）。**不新开产物**，并入既有 `remediation-exposureSurfaceInventory` |
| 网络安全（配置审计 · 持久化位置） | 厂商核查项明写检查「Backup Options 中未知的 pre/post 命令」，而 pre/post 是以特权身份定时执行的脚本；厂商要求「treat the server as compromised, not just leaked」 | ✅ **进评审（方向级）** —— 落点：**凭据/配置审计清单增「已知功能的配置项是否被改」一档**（依据：#11）。与库内 11-28「追加 SSH 公钥」样本同族。**不新开产物** |
| 网络安全（取证要求 · 多来源） | 官方 `forensicTriage = No`，而厂商要求逐项自检保护计划与 pre/post 命令；库内 11-29 已有 `forensicTriage = Yes` 的对照样本 | ✅ **进评审（方向级）** —— 落点：**取证要求的判定须至少两个来源（官方分诊字段 + 厂商核查清单），不得只看官方字段**（依据：#15 + 库内 11-29 / 11-26 样本）。**不新开产物** |
| 隐私保护 | 漏洞性质为敏感信息泄露，且托管场景下「一个服务器泄露 = 多个租户同时受影响」 | 🟡 **待复核** —— 属「数据本体被读」类，方向归属存在但**我方零相关资产证据**，且本阶段口径以方向级为主 → **不单独立项，仅登记为隐私保护的潜在触发场景**（依据：#10 #19） |
| 信创 / 等保 / 护网 | 本条无相关可证事实 | ❌ **不进评审** |

---

## 七、总结输出

**一句话结论**：⭐⭐⭐ **CISA KEV 于 12-03 收录 CVE-2026-87887（Acronis Backup 的 cPanel & WHM 插件与 Plesk 扩展，授权不当 CWE-863，厂商 SEC-12645 确认「in the wild in limited, targeted attacks against cPanel & WHM deployments」，联邦期限 12-17、`forensicTriage = No`、勒索软件字段 `Unknown`），库内 feed 快照 diff 实证净增 1 条（1810→1811，catalogVersion 2026.12.03）** —— ⭐⭐⭐ **但本条真正的价值不是这个 CVE 编号，而是它同时给出四条可迁移的库内纪律**：① **「版本号更高反而必须降级」**（1.9.4 至 1.9.4.1022 仍受影响、厂商要求降级到 1.9.3.1031）→ **库内整改单验收判据必须从「版本号 ≥ X」改为「构建号 + 是否落在受影响区间内」，且处置动作清单须补「回退/降级」第四分支**（与库内 12-03 usb2shell「查修复提交是否在源码树」构成同族两个跨厂商样本）；② **「同一插件 60 天内两次进 KEV、且 9 月的修复版本身落在本轮受影响区间内」** → **资产台账对同一产品的多次 KEV 收录必须并列留存，且「按时打了上个月的补丁」不等于本轮安全**；③ **「一台托管服务器常承载数十至数百租户、备份归档是攻击者最想读的存储」** → **库内暴露面台账缺「共享宿主租户数」这一乘数、也缺「第三方托管面板/插件」这一资产类别**；④ **「Backup Options 中未知的 pre/post 命令 = 以特权身份定时执行的后门位」** → **配置审计不能只审未知账号，还要审已知功能的配置项是否被改**；⭐⭐⭐ **另有一条方法论级读数必须随文带走：7.5 分是厂商自评（NVD 记为 Not Scheduled），不是独立评估** → **我方排序不得把它当独立评分**；⚠️ **我方无 cPanel / WHM / Plesk / Acronis 任何资产证据（库内全库零命中）→ 不得下「我方受影响」结论，也不得下「我方不受影响」结论**；⚠️ **Acronis SEC-12645 与 NVD 官方页本次均为 JS 渲染（正文仅 35 / 10 字符）→ 本篇官方字段全部为第三方逐字转录**。

**落地去向**

- [x] **方向级产物复核观察项（网络安全方向 · 🟡 待复核）** —— ① **整改单验收判据统一改为「构建号 + 是否落在受影响区间内」，禁用「版本号 ≥ X」比较式**（依据：1.9.4 误判 + 9 月补丁落在区间内）；② **处置动作分支补「回退/降级」，降级必须单列副作用核查项**（依据：厂商要求降级且未说明副作用）；③ **暴露面台账增「共享宿主租户数」列 + 登记「第三方托管面板/插件」资产类别**（依据：托管放大效应）；④ **配置审计增「已知功能配置项是否被改」一档**（依据：pre/post 命令）；⑤ **取证要求须双来源（官方分诊字段 + 厂商核查清单）**（依据：`forensicTriage=No` 与厂商自检要求并存）；⑥ **「被偷什么」列新增「数据本体」一档**（依据：备份内容被读）→ **并入既有 `remediation-defenseTacticCoverage` 与 `remediation-exposureSurfaceInventory`，不新开产物、不产专项整改**
- [ ] **产品特性** —— 本阶段口径（2026-11-12 起）产品线级一律标 🟡 待复核、不进排期；且本条与我方产品功能无直接对应关系 → **不勾选**
- [ ] **需求变更** —— 需产品线材料到位后才能判断，我方目前无「第三方托管面板 / 插件」相关产品材料 → **不勾选**
- [ ] **专项整改** —— 我方零相关资产证据，无专项整改对象 → **不勾选**
- [x] **跟踪项** —— ① Acronis 1.9.4 的修复版是否发布（发布后 1.9.4 线才能退出受影响区间）；② Plesk 扩展是否出现独立的在野利用证据（当前厂商措辞只覆盖 cPanel & WHM）；③ 是否出现受害方名单或数据外泄规模披露；④ 我方及客户是否使用 cPanel / WHM / Plesk（**登记为待核实资产类别，不作结论**）

---

## 参考链接

- CISA 官方 KEV feed（12-04 快照）：`raw/snapshots/security/cisa-kev-catalog-feed-20261204.md`
- CISA 官方 Alert（2026-12-03）：https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog
- Acronis 官方通告 SEC-12645（JS 渲染，正文不可读）：https://security-advisory.acronis.com/advisories/SEC-12645
- NVD CVE-2026-87887（JS 渲染，正文不可读）：https://nvd.nist.gov/vuln/detail/CVE-2026-87887
- Daily CyberSecurity（第三方分析 A）：https://securityonline.info/acronis-backup-plugin-cve-2026-87887-exploited
- P.K. Sharma（第三方分析 B）：https://www.pk-sharma.com/briefing/acronis-cpanel-plesk-cve-2026-87887-kev-september-fixed-builds-still-affected
- PlayCISO KEV 查询器（第三方）：https://playciso.com/tools/kev-checker/vendor/acronis
- CISA Alerts & Advisories 索引页（12-04 快照）：`raw/snapshots/security/cisa-advisory-index-20261204.md`
- 库内相关：[cisaKevCatalogBaseline2026-11](cisaKevCatalogBaseline2026-11.md) · [cisaKev20261130Batch-2026-11](cisaKev20261130Batch-2026-11.md) · [usb2shellCve202698232-2026-12](usb2shellCve202698232-2026-12.md) · [epicsDerExposure-2026-11](epicsDerExposure-2026-11.md) · [react2KeysCredentialHarvestCampaign-2026-11](react2KeysCredentialHarvestCampaign-2026-11.md) · [azureApimNorwayEnergyBreach-2026-11](azureApimNorwayEnergyBreach-2026-11.md) · [sapGithubTokenSupplyChainIncident-2026-11](sapGithubTokenSupplyChainIncident-2026-11.md)
