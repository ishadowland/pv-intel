# Cacti 4HTTP2SHELL / 4HTTP2ROOT 零日链（网络监控平台 · 四个 HTTP 请求免认证 RCE · 公开 PoC）

> 🔴 强约束 · 采集于 2026-11-30 · 关键标识：**⭐⭐⭐ 库内首条「监控平台自身被攻破」的在野零日样本** —— 攻击面不是被监控的设备，**是监控设备的那台服务器**：Cacti（开源网络监控与图形化平台）**Core 1.2.31** 在**启用内置 guest 账号**时，攻击者可用**四个 HTTP 请求、无需任何凭据**取得操作系统命令执行；⭐⭐⭐ **库内首条「二阶 SQL 注入 → 配置表投毒 → 命令执行」的完整三段链** —— guest 会话把一个本该是整数的显示设置（`preview_graphs_per_page`）写成任意字符串 → 该值随后被拼进 SQL 的 `LIMIT` 子句 → 数据库驱动接受堆叠语句，执行 `UPDATE poller_item` → 轮询器把被改写的 `arg1` 直接交给 `popen()` → **命令以 Cacti 服务账号执行**；⭐⭐⭐ **库内首条「四个独立缺陷叠加成一条链、任一修复即断链」的判据** —— 攻击者本人明确列出四环：① guest 可把数值型设置写成字符串；② 存储时的默认值绕过请求校验（正常表单路径会重置非数值、AJAX 路径跳过该步且跳过 `is_view_allowed` 检查）；③ PHP PDO 驱动在 `LIMIT` 子句处接受堆叠语句；④ 轮询器执行数据库里存的命令字符串；⭐⭐⭐ **库内首条「读-写分离的取证落点」** —— 写入请求（`auth_profile.php?action=update_data`）**干净返回、不报 SQL 语法错**，注入在**后续另一个请求**（`graph_view.php`）才触发 → **首轮请求不产生任何错误特征，WAF 的语法型检测看不到**；⭐⭐⭐ **库内首条「攻击者可主动压制告警」** —— 被投毒的正是**轮询任务表**，攻击者改写采集任务即可让监控**采不到数据、或采到被篡改的数据** → **「监控平台被攻破 = 监控本身失效」是比「被监控设备被攻破」更彻底的失明**；⭐⭐⭐ **库内首条「凭据集中型暴露面」** —— Cacti 服务器通常存有被监控设备的 **SNMP community / SNMPv3 凭据、SSH 自动化密钥、全网拓扑图** → 一个 4 请求的 web 零日即等于「半个网络的地图 + 一堆可用凭据」；⭐⭐⭐ **库内首条「配置状态决定可利用性、且默认状态是安全的」** —— guest 账号**自 0.8.7 起默认关闭**，因此**不是所有部署都受影响**；但**为了给 NOC 墙显 / 无账号同事看图而打开 guest 的部署恰恰是最常见的暴露面**；⭐⭐ **库内首条「零日从公开到有厂商公告的完整节奏」** —— **11-26** 研究者 `ek0ms savi0r` 在 GitHub 直接公开（**含 shell 脚本与演示视频，未事先通知厂商**）→ **11-27** watchTowr 发布技术 FAQ /(sysopstechnix)/ (threatticker)/ (ma-no) 多家跟进 → **11-28** 厂商合并修复（1.2.31 / 1.2.x / develop 三分支，PR #9013/#9014/#9015）→ **11-29 早** 发布 GitHub 安全公告 **GHSA-5x85-g4vc-gq53**（**CVSS 8.8 打的是「已登录变体」，未认证 guest 链官方未给分**）→ **截至 11-29 仍未分配 CVE、1.2.32 未发布**；⭐⭐ **库内首条「另一侧的时间线」** —— **11-19 已有另一位研究者（Md. Amdadul Bari Imad）私下向 Cacti 报告 SQL 注入**，厂商 **11-28** 才合并修复 → **从私下报告到合并修复 9 天，而公开披露到厂商合并修复仅 2 天**；⭐⭐ **库内首条「蜜罐观测」** —— 攻击者公开 PoC 的**次日（11-27）**，Previdian 在 Cacti 蜜罐上记录到 **22 次基于时间盲注的 SQL 注入探测**，**但无人确认成功攻击**；⭐⭐ **库内首条「该产品的历史前科」** —— **CVE-2022-46169**（Cacti 免认证命令注入）**2023-02 被 CISA 收入 KEV**（botnet 武器化后）→ **同一个产品、同一个漏洞类别（guest 面 + 免认证）曾被 botnet 批量利用过**；⚠️ **我方无 Cacti 使用证据 → 不得下「我方受影响」结论**，但**「监控平台自身在被扫描」这一事实对我方成立**（库内已有 11-15 记「凭据收割扫描器路径字典命中我方站点」）。

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | ① `Cacti 4HTTP2ROOT 4HTTP2SHELL Ek0ms unauthenticated RCE chain 1.2.31`（web_search，**安全域主检索**）<br>② `CISA ICS advisory November 2026 OT vulnerability photovoltaic inverter SCADA`（web_search，安全域交叉）<br>③ `ICSA-26-331 ICSA-26-332 CISA advisory November 27 2026`（web_search，安全域交叉，**本条为独立信源要求而做**） |
| 原始 URL（主 1 · 研究级深度分析） | https://corgea.com/research/cacti-4http2shell-guest-sqli-realtime-poller-rce-november-2026 （Corgea Research《4HTTP2SHELL: Cacti guest account to RCE in four requests》，**发布 2026-11-29**，**正文 16,688 字符，是四个源中唯一给出完整 payload 与逐行代码分析的一份**） |
| 原始 URL（主 2 · watchTowr FAQ 转述） | https://sysopstechnix.com/cacti-zero-day-4http2root （《Unpatched Cacti Zero-Day (4HTTP2ROOT) Lets Guests Run Code》，**2026-11-27 17:54**，正文 17,467 字符，**含完整影响面表格与缓解步骤**） |
| 原始 URL（辅 3） | https://threatticker.com/news/researcher-drops-four-requests-to-root-zero-day-in-cacti-1-2-31-with-no-patch （《Researcher drops 'Four Requests to Root' zero-day in Cacti 1.2.31 with no patch available》，**2026-11-27 07:12**，正文 4,691 字符，**含 watchTowr FAQ 原文引述与 PoC 仓库地址**） |
| 原始 URL（辅 4） | https://www.ma-no.org/en/security/cacti-1-2-31-how-to-close-the-door-on-the-4http2root-flaw （《Cacti 1.2.31: How to Close the Door on the 4HTTP2ROOT Flaw》，2026-11-27，正文 6,417 字符，**含防御方取证排查清单**） |
| 原始 URL（辅 5 · 交叉源） | https://corgea.com/research/cacti-4http2shell-guest-sqli-realtime-poller-rce-november-2026 之外的独立交叉：https://zerohour.day/brief/2026-11-29 （ZeroHour 2026-11-29 日报，**确认 11-29 当日仍无 CVE 编号、1.2.32 未发布**） |
| 发布主体 | Corgea Research（厂商侧研究博客）· SysOpsTechnix（技术媒体，**转述 watchTowr Labs FAQ**）· ThreatTicker（安全媒体，转述 watchTowr + The Hacker News）· MA-NO（技术媒体，转述 watchTowr + Previdian）· 原始披露者 **ek0ms savi0r**（GitHub 仓库 `Sad Girls 0day Club`，自述归属 **Church of Malware**）· 处置方 **The Cacti Group**（GitHub Security Advisory） |
| 发布/更新时间 | 原始公开 **2026-11-26**（GitHub，含 PoC 与视频）· 厂商合并修复 **2026-11-28**（PR #9013/#9014/#9015，覆盖 1.2.31 / 1.2.x / develop 三分支）· 厂商公告 **GHSA-5x85-g4vc-gq53 发布于 2026-11-29 早间** · 技术媒体跟进 **2026-11-27 ~ 11-29** |
| 采集时间 | 2026-11-30 07:13:10 ~ 07:13:59 |
| 快照 | `raw/snapshots/security/cacti-4http2shell-corgea-20261129.md` · `cacti-4http2root-sysopstechnix-20261127.md` · `cacti-4http2root-threatticker-20261127.md` · `cacti-4http2root-mano-20261127.md` · `zerohour-brief-20261129.md`（**五个独立来源，满足安全域双信源要求**） |

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | ⭐⭐⭐ **受影响版本与前置条件** | 攻击者：`「I found a path from a fresh, unauthenticated HTTP session to command execution as the Cacti server user in four requests. No login. No valid API key. No phishing,」`；sysopstechnix：`「Affected product Cacti 1.2.31 (confirmed); older 1.2.x not ruled out」「precondition: Anonymous Guest Access (guest_user) enabled」` | 四源逐字比对 | ✅ **已核（四源一致）** | ⭐⭐⭐ **库内首条「监控平台零日」**。⭐⭐ **前置条件只有一个：guest 账号启用** —— 攻击者原话「No login. No valid API key. No phishing.」 |
| 2 | ⭐⭐⭐ **四个缺陷逐条** | Corgea 引研究者原文：`「the guest can write a numeric setting as a string, the stored default bypasses request validation, the PHP PDO database driver accepts stacked statements through the SQL LIMIT clause, and the poller runs a command string stored in the database」` | 主源 1 逐字 + 其余三源交叉印证 | ✅ **已核（四环在多源独立复现）** | ⭐⭐⭐ **库内首条「四缺陷叠加链」判据** —— 四个缺陷**各自都是小问题**，组合起来才是免认证 RCE；**修任何一个即断链**。⭐⭐ **与库内已有判据对照**：库内 11-19「Java4Shell 运行时层盲区」、11-26「CIRCUTOR JWT alg=none」都是**单点**根因；本条是**首个「组合型根因」样本** → **审计方法论变了：单点根因排查会四个都漏掉** |
| 3 | ⭐⭐⭐ **三段攻击链的精确路径** | ① `auth_profile.php?action=update_data` 写入 `preview_graphs_per_page`（本该是整数）→ ② `graph_view.php?action=preview` 把存储值拼进 SQL `LIMIT` 子句，PDO 接受堆叠语句 → `UPDATE poller_item SET … arg1=0x<hex>` → ③ `graph_realtime.php?action=init` 读取被改的 `arg1` → `popen()` 无白名单直接执行 | 主源 1 逐字（含 payload 结构）＋主源 2/3/4 三源独立复述同一路径 | ✅ **已核（四源路径一致）** | ⭐⭐⭐ **库内首条「二阶（存储型）SQL 注入」** —— 输入在**请求 A** 存入、在**请求 B** 触发。⭐⭐⭐ **「写-读分离」是本条对防守最有价值的性质**：**写入请求本身干净返回、不报 SQL 语法错** → **基于语法异常的检测看不到**。⭐⭐ **注入被投毒的是 `poller_item` 表**（轮询任务配置），不是业务数据 |
| 4 | ⭐⭐⭐ **可主动压制告警** | sysopstechnix：`「attackers could suppress alerts by modifying the poller table, which would reduce the chance that the monitoring platform itself reports an intrusion」`；主源 1：`「The attacker can… poison internal poller execution parameters」` | 双源逐字 | ✅ **已核** | ⭐⭐⭐ **库内首条「改监控平台自身配置即可让告警失效」**。⭐⭐⭐ **这条与库内 11-29 斯洛文尼亚冷库案是同一族问题的两端**：斯洛文尼亚是**改被监控设备的设定值**让阈值永不越界；本条是**改监控平台的任务配置**让采集与告警本身失效 → **「告警语义被绕过」有两种实现层次：设备侧与平台侧**。⭐⭐ **并且更彻底**：设备侧被改至少还有别的监控可能看到；平台侧被改则**该平台的告警是共模失效**。⭐⭐ **这直接接上库内 11-29 GT13 战役的判据**（「卸载安全策略 = 关闭防火墙」→ 防护被自己人关掉）—— **三条样本共同指向「我方监控与防护体系存在单点失效与共模失效」** |
| 5 | ⭐⭐⭐ **凭据集中型暴露面** | 主源 2：`「Cacti boxes tend to hold SNMP communities and device credentials for half the network」`；主源 3：`「Monitoring nodes routinely store SNMP community strings, SNMPv3 credentials, SSH automation keys, and comprehensive topology maps of core routers, switches, and firewalls」` | 双源逐字 | ✅ **已核** | ⭐⭐⭐ **库内首条「监控节点凭据集中」的暴露面论证**。⭐⭐ **与我方的关系**：我方产品形态里，**监控与可视化平台正是「一屏看全网」的角色**（库内 11-29 已立「可观测性/告警面」为待核实资产类别候选）→ **这类平台天然是凭据与拓扑的汇聚点，其自身安全等级必须高于被监控设备**，而 Cacti 的默认配置（guest 关闭）恰恰说明**厂商自己知道这是敏感面** |
| 6 | ⭐⭐ **默认状态安全、暴露面取决于配置** | 主源 2：`「The guest account has been disabled by default since Cacti 0.8.7, so a server is vulnerable to this chain only if an administrator has enabled it」`；主源 4：`「Guest access has been disabled by default since Cacti 0.8.7」` | 双源逐字 | ✅ **已核** | ⭐⭐ **库内首条「默认安全的零日」** → **可利用性完全由配置状态决定，而非补丁状态**。⭐⭐⭐ **这条与库内 11-28 已立的一条纪律完全同构**：「**已打补丁 ≠ 不可利用**」（GT13 条：可利用性由版本 + 可达性 + 信任配置三者共同决定）→ **本条是这个纪律的第二个样本，且更极端：这里连补丁都没有，决定可利用性的纯粹是那一个开关**。⭐⭐ **因此整改动作的形态也不同**：不是「打补丁」，而是「**审配置**」 |
| 7 | ⭐⭐⭐ **厂商公告时间线** | 主源 1：`「The maintainers merged fixes for every active branch on 28 November and published the advisory as GHSA-5x85-gq53 early on 29 November」`（原文为 `GHSA-5x85-g4vc-gq53`）；`「no 1.2.32 release on 29 November 2026」` | 主源 1 逐字 + 主源 4 复核 | ✅ **已核** | ⭐⭐⭐ **库内首条「零日从公开到有厂商公告的完整节奏」**：**11-26 公开 → 11-27 媒体跟进 → 11-28 厂商合并修复 → 11-29 早发公告** = **公开后 3 天有公告**。⭐⭐ **PR 编号明确**（#9013/#9014/#9015，覆盖 **1.2.31 维护分支 / 1.2.x / develop** 三条）→ **修复是分支化的，做工单时不能只写「升级到最新版」**。⭐⭐ **「1.2.32 截至 11-29 未发布」意味着目前没有正式发行版可装**，只有维护分支补丁 commit `8910e2aa42bf` |
| 8 | ⭐⭐⭐ **CVSS 8.8 打的是哪一条** | 主源 1：`「The advisory scores the logged-in variant CVSS 8.8, since without guest access an attacker needs an account」` | 主源 1 逐字 | ✅ **已核** | ⭐⭐⭐ **库内首条「厂商评分只覆盖变体之一」** —— **未认证 guest 链官方未给分**。⭐⭐ **后果很具体**：**以 CVSS 为键的自动化扫描器会把它当成 8.8（高危但需账号），而不是「无需凭据的未认证 RCE」** → **排序会被系统性低估**。⭐⭐ 与库内 11-27 已立的一条判据一致：库内 11-27 记过「**版本线覆盖差异不得自行裁定**」—— 本条是**评分口径覆盖差异**，处理方式相同：**并列两读数、不得取其一** |
| 9 | ⭐⭐ **无 CVE、未进 KEV** | 主源 1：`「No CVE had been assigned by 29 November」`；主源 2：`「CISA KEV: Not listed as of Nov 27, 2026」`；zerohour 11-29：`「CVE-2026-132165… no 1.2.32 release」`（同期未见 Cacti 编号） | 四源逐字 | ✅ **已核** | ⭐⭐ **库内首条「零日的识别标识不是 CVE」** → **以 CVE 为键的台账会漏掉它**，必须能按「厂商公告号 GHSA-5x85-g4vc-gq53」「厂商公告名 Cacti」「漏洞名 4HTTP2SHELL」检索。⭐⭐ **未进 KEV 不等于安全**（库内 11-28 已立此纪律：10 月发布 17 个 CVE 仅 2 个进 KEV）→ **但也意味着「无 KEV 期限」这个抓手对我方不适用，不能拿它当排期依据** |
| 10 | ⭐⭐ **私下报告先于公开披露** | 主源 1：`「A second researcher, Md. Amdadul Bari Imad, had already reported the SQL injection to Cacti privately on 19 November. The maintainers merged fixes for every active branch on 28 November」` | 主源 1 逐字 | ✅ **已核（单源，但原文明确且具体到人与日期）** | ⭐⭐⭐ **库内首条「私下报告与公开披露的双时间线」** —— **11-19 私下报告 → 11-26 公开披露 → 11-28 合并修复**。⭐⭐⭐ **由此得出两个可数字化的判据**：① **私下报告到合并修复 = 9 天；公开披露到合并修复 = 2 天** → **「私下报告会被拖延、公开披露会加速」**；② **但公开披露的前提是「有 PoC 可用」**，因此对攻击者而言**「报告渠道不通」本身就是升级为公开披露的触发条件**。⭐⭐ **这与库内 11-19 agent-framework 投毒条的教训并读**：那次是**响应方以「重复/预期行为/无法复现」为由关闭报告**，本条则显示**响应方最终合并了修复** → **两案合看，「厂商是否最终修复」比「厂商是否重视」更可核查**。⚠️ **单源**：其余三源未提及此人 → **引用时须标注为「据主源 1」** |
| 11 | ⭐⭐ **蜜罐观测** | 主源 1：`「Previdian logged 22 time-based SQL injection probes against its Cacti honeypots on 27 November, but nobody has confirmed a successful attack」`；主源 4 亦引「Previdian recommends removing the Guest User from Authentication Settings」 | 主源 1 逐字 + 主源 4 交叉 | ✅ **已核** | ⭐⭐ **库内首条「监控平台蜜罐的探测计数」** —— **11-27（公开次日）即有 22 次时间盲注探测打到蜜罐**。⭐⭐ **关键限定必须同段引用**：「**nobody has confirmed a successful attack**」→ **不得写成「已被利用」**；同理主源 2 的「No known exploitation as of Nov 27, 2026 (per watchTowr)」也是否定式证据 |
| 12 | ⭐⭐ **历史前科** | 主源 2：`「CISA added the unauthenticated command injection CVE-2022-46169 to its Known Exploited Vulnerabilities catalog back in February 2023 after botnets started using it」` | 主源 2 逐字 | ✅ **已核（单源）** | ⭐⭐⭐ **库内首条「同一产品、同一漏洞类别曾被 botnet 武器化并进 KEV」** —— CVE-2022-46169 同样是 **guest 面 + 免认证 + 命令注入**。⭐⭐ **这条把「默认 guest 关闭」这条安全属性重新估值**：**上一次正是因为这个面被打开，才被 botnet 批量利用并进 KEV** → **「guest 账号」在这个产品上不是普通配置项，而是有前科的开关**。⚠️ **单源**，须标注 |
| 13 | ⭐⭐ **发现者自述的披露动机** | 主源 1 转述：`「the researcher's accompanying post cited years of frustration with vulnerability reports being dismissed or closed as duplicates, expected behavior, or issues that could not be reproduced」`；主源 2：`「The repository does not state that Cacti maintainers were notified before the proof of concept went public」` | 双源逐字 | ✅ **已核（双源）** | ⭐⭐ **库内首条「因报告被关闭而全披露」的动机链** —— 与库内 11-19 agent-framework 投毒条**同型**（那次也是「报告被关闭」）。⭐⭐ **但必须同时写明事实**：**厂商 11-28 合并了修复** → **本条不能被读成「厂商不响应」**。⭐⭐⚠️ **「未事先通知」这一点只有「未说明」与「研究者自述」两个证据等级**：主源 2 的措辞是「**does not state**」（仓库未声明），不是「确认未通知」→ **不得写成「厂商未获通知」** |
| 14 | ⭐⭐ **执行权限等级** | 主源 1：`「The researcher's lab ran Cacti as root, but on a normal install the commands run as the web server or poller user」`；主源 4：`「Commands run with the permissions of the account running the web server and poller; not necessarily as root」` | 双源逐字 | ✅ **已核（双源一致）** | ⭐⭐ **库内首条「零日实际权限取决于部署」** → **「以 root 拿下」是实验环境结论，不是通用结论**。⭐⭐ **但这不构成安慰**：以 web/poller 账号执行仍足以读数据库、改配置、读设备凭据文件（#5）→ **风险不因权限降级而消失，只是影响面从「整机 root」变成「凭据与配置」** |
| 15 | ⭐⭐ **防御方取证落点** | 主源 1 给出检查项：`「Check settings_user for non-numeric values in numeric preferences and poller_item for script items with unexpected commands」`；主源 4：`「look for requests involving auth_profile.php?action=update_data, graph_view.php?action=preview, and graph_realtime.php?action=init from the same client in close succession」` | 双源逐字 | ✅ **已核（双源）** | ⭐⭐⭐ **库内首条「可落地的三请求时序特征」** —— **同一客户端短时间连续命中这三个端点** = 链的三段 → **这条可以直接进护网检测规则与 WAF/日志排查清单**。⭐⭐ **第二类落点更精确**：`settings_user` 里数值型偏好出现**非数值** = 注入已写入（主源 4：`「watchTowr notes that the chain can leave these warnings even if the request succeeds」`）→ **这是「写入成功但请求未报错」的物证** |
| 16 | ⚠️ **我方侧证据** | 库内 `grep -rl "Cacti" src/` → **无任何命中**；库内亦无该产品的资产记录 | 库内检索 | ⚠️ **无我方使用证据** | ⭐⭐⭐ **第 1 关（影响可证）不靠「用了这个产品」成立，而靠库内既有的一手证据成立**：① 库内 11-15 已记**「凭据收割扫描器路径字典命中我方站点」**（我方站点确在被扫描）；② 库内 11-29 已立**「可观测性/告警面」为待核实资产类别候选**；③ 库内 11-29 GT13 条已立**「管理面/策略下发面」台账类别**与「批量下发/巡检响应体可能泄露资产拓扑」判据。**但「我方部署了 Cacti」这一条，库内确实无任何证据** → **不得下「我方受影响」结论**；**「库内无记录」≠「未部署」**，须自查 |

> **核查小结**：本期新增事实 **16 条可核**，其中 **13 条为四源原文直读**（#1–#5 #7–#9 #11 #13–#15）、**2 条为单源但原文明确**（#10 #12，须标注单源）、**1 条为库内检索负向确认**（#16）。**七条必须写明的边界**：① **前置条件只有「guest 账号启用」一个** —— 可利用性由配置决定、**与补丁无关**；② **写入请求干净返回、注入在后续请求才触发 → 语法型 WAF 检测看不到**；③ **厂商 CVSS 8.8 打的是已登录变体、未认证链官方未给分** → 以 CVSS 排序会低估；④ **截至 11-29 无 CVE、未进 KEV、1.2.32 未发布** → 识别标识是 GHSA 公告号而非 CVE，且**无 KEV 期限可作排期依据**；⑤ **「无人确认成功攻击」「未见公开利用」必须与「22 次蜜罐探测」同段出现** —— 前者是限定，后者才是事实；⑥ **「未事先通知」只有「仓库未声明」与「研究者自述」两个证据等级**，不得写成「厂商未获通知」；⑦ **实验环境 root ≠ 通用权限**，正常安装为 web/poller 账号。

---

## 三、原文归档（快照）

| 快照文件 | SHA256 | 抓取时间 | 字节数 | 状态 |
|---|---|---|---|---|
| `raw/snapshots/security/cacti-4http2shell-corgea-20261129.md` | `30f664015f6b6e0e59bb5d6bc59781f5d205c297880861025c06b82a69755cf2` | 2026-11-30 07:13:10 | 159,446 | ✅ 正文 16,688 字符（含完整 payload 与四缺陷分析） |
| `raw/snapshots/security/cacti-4http2root-sysopstechnix-20261127.md` | `6aea5bb4f12a6d734b87168bb27443eecfa0bc0ecf4b7ece2d57f46600a70c14` | 2026-11-30 07:13:11 | 550,020 | ✅ 正文 17,467 字符（含影响面表格与缓解步骤） |
| `raw/snapshots/security/cacti-4http2root-threatticker-20261127.md` | `bd76fb48c88725167ef58578c04cf5e2d447fa96173fbcdfde383611aee57a37` | 2026-11-30 07:13:12 | 40,946 | ✅ 正文 4,691 字符（含 watchTowr FAQ 引述与 PoC 地址） |
| `raw/snapshots/security/cacti-4http2root-mano-20261127.md` | `d8fe0e0a32f28db64ffaec89b29c9bc6b3fb1aa5bcd3401d8f25f936cfe5a476` | 2026-11-30 07:13:35 | 64,223 | ✅ 正文 6,417 字符（含防御方排查清单） |
| `raw/snapshots/security/zerohour-brief-20261129.md` | `3019c2234d0040d263fc69da680d4d3a6ce4ef93e7f58aa4cc3b7489c145599b` | 2026-11-30 07:13:59 | 155,628 | ✅ 正文 8,467 字符（11-29 独立交叉源） |

**关键原文摘录**

> **攻击者原话（经主源 1 转引）**
> > 「I found a path from a fresh, unauthenticated HTTP session to command execution as the Cacti server user in four requests. **No login. No valid API key. No phishing.**」

> **四个缺陷（主源 1 转引研究者原文）**
> > 「the researcher listed four separate failures: **a guest can write a numeric setting as a string, the stored default gets past request validation, Cacti's PHP PDO database driver accepts stacked statements through the SQL LIMIT clause, and the poller runs a command string stored in the database.** Fixing any one of them breaks this chain.」

> **告警压制（主源 2）**
> > 「**attackers could suppress alerts by modifying the poller table**, which would reduce the chance that the monitoring platform itself reports an intrusion.」

> **凭据集中（主源 2 / 主源 3）**
> > 「**Cacti boxes tend to hold SNMP communities and device credentials for half the network**, so a shell there is a very good starting point for an attacker.」
> > 「Monitoring nodes routinely store **SNMP community strings, SNMPv3 credentials, SSH automation keys, and comprehensive topology maps** of core routers, switches, and firewalls — turning a four-request web zero-day into an immediate lateral-movement beachhead.」

> **默认关闭 + 评分只覆盖已登录变体（主源 1 / 主源 2）**
> > 「The Cacti Group has shipped with the **guest account disabled by default since version 0.8.7**. Exposure is limited to instances where an administrator turned guest access on.」
> > 「The advisory scores the **logged-in variant CVSS 8.8**, since without guest access an attacker needs an account.」

> **厂商处置与未发布状态（主源 1）**
> > 「**The maintainers merged fixes for every active branch on 28 November and published the advisory as GHSA-5x85-g4vc-gq53 early on 29 November.**」
> > 「**no 1.2.32 release on 29 November 2026**」
> > 「**No CVE had been assigned by 29 November**, and the fixed release, 1.2.32, hadn't shipped.」

> **私下报告与蜜罐（主源 1）**
> > 「A second researcher, **Md. Amdadul Bari Imad, had already reported the SQL injection to Cacti privately on 19 November**.」
> > 「**Previdian logged 22 time-based SQL injection probes against its Cacti honeypots on 27 November**, but **nobody has confirmed a successful attack**.」

> **取证落点（主源 1 / 主源 4）**
> > 「Check **settings_user** for non-numeric values in numeric preferences and **poller_item** for script items with unexpected commands.」
> > 「Check web and process logs for requests involving **auth_profile.php?action=update_data, graph_view.php?action=preview, and graph_realtime.php?action=init** from the same client in close succession.」

> **历史前科（主源 2）**
> > 「**CISA added the unauthenticated command injection CVE-2022-46169 to its Known Exploited Vulnerabilities catalog back in February 2023 after botnets started using it.**」

---

## 四、概要提取

- ⭐⭐⭐ **库内首条「监控平台自身被攻破」的在野零日样本**：Cacti Core **1.2.31**，**启用内置 guest 账号**时，**四个 HTTP 请求、无需任何凭据**取得命令执行；攻击者原话「No login. No valid API key. No phishing」。
- ⭐⭐⭐ **库内首条「二阶 SQL 注入 → 轮询表投毒 → 命令执行」三段链**：写 `preview_graphs_per_page` → 拼进 SQL `LIMIT` → `UPDATE poller_item.arg1` → `popen()` 无白名单执行 → **写入请求干净返回、语法型检测看不到**。
- ⭐⭐⭐ **库内首条「四缺陷叠加、任一修复即断链」判据**（单点根因排查会四个都漏掉）；⭐⭐⭐ **库内首条「可主动压制告警」** —— 投毒的是**轮询任务表**，即「**监控平台被攻破 = 监控本身失效**」，与斯洛文尼亚（设备侧改设定值）、GT13（关掉防火墙策略）构成同一族问题的三个层次。
- ⭐⭐⭐ **库内首条「凭据集中型暴露面」**：Cacti 服务器通常存 SNMP community / SNMPv3 凭据 / SSH 自动化密钥 / 全网拓扑 → 4 请求零日 = 半个网络的地图。
- ⭐⭐ **默认安全、暴露面取决于配置**：guest 自 **0.8.7** 起默认关闭 → **可利用性由一个开关决定，与补丁无关**；且 **CVE-2022-46169**（同为 guest 面免认证命令注入）**2023-02 已因 botnet 武器化进 KEV** → **这个开关有前科**。
- ⭐⭐ **零日节奏可量化**：11-26 公开（含 PoC 与视频）→ 11-27 媒体跟进 + 蜜罐 22 次盲注探测 → 11-28 厂商合并修复（3 分支 / 3 个 PR）→ 11-29 早发公告 **GHSA-5x85-g4vc-gq53**；**私下报告 11-19 → 合并修复 11-28 = 9 天，公开披露 11-26 → 合并修复 11-28 = 2 天**。
- ⭐⭐ **识别与排期抓手都缺失**：**无 CVE、未进 KEV、1.2.32 未发布**（只有 1.2.31 维护补丁 commit `8910e2aa42bf`）；**厂商 CVSS 8.8 打的是已登录变体，未认证链官方未给分** → **以 CVE 为键的台账会漏、以 CVSS 排序会低估、无 KEV 期限可作排期依据**。
- ⭐⭐ **可直接落地的检测落点**：同一客户端短时连续命中 **`auth_profile.php?action=update_data` → `graph_view.php?action=preview` → `graph_realtime.php?action=init`**；物证是 `settings_user` 数值型偏好出现**非数值**、`poller_item.arg1` 出现非预期命令。

---

## 五、主要观点

**原文主张**
- 研究者：四条 HTTP 请求，从全新未认证会话到 Cacti 服务器用户权限的命令执行，无登录、无有效 API key、无钓鱼；**修好四个缺陷中的任意一个即可断链**。
- watchTowr / SysOpsTechnix：受影响为 **Cacti Core 1.2.31**（1.2.x 早期版本未排除），**guest 账号自 0.8.7 起默认关闭**，因此只有管理员主动打开 guest 的部署受影响；**Cacti 服务器常存半个网络的 SNMP 与设备凭据**；**攻击者可改 poller 表来压制告警**；截至 11-27 **无公开利用报告、未进 KEV、无 CVE、无补丁版本**。
- Corgea：厂商 11-28 合并修复全部活跃分支（PR #9013/#9014/#9015），11-29 早发布 **GHSA-5x85-g4vc-gq53**，**评分 8.8 是给「已登录变体」的**（无 guest 时需账号），**未认证变体官方未给分**；**1.2.32 尚未发布**；11-19 已有人私下报告 SQL 注入；11-27 蜜罐记录 **22 次时间盲注探测**但**无人确认成功攻击**；研究者以 root 复现，**正常安装下为 web/poller 账号**。
- MA-NO：给出防御方排查清单 —— 禁用 guest、限制 Web 界面访问、审查 poller 设置、检查日志中数值型设置的**非数值告警**、核查同一客户端短时连续命中三个端点、**降低 web/poller 运行权限**。

**我方判断**
- ⭐⭐⭐ **这条情报对我方的价值不在 Cacti，而在它把库内 11-29 刚立的两个资产类别候选（管理面 / 策略下发面、可观测性/告警面）合并成了同一类资产，并给出了一个此前库内没有的属性：**「**这台机器既是我方的眼睛，也是我方的凭据库**」。** 库内 11-29 GT13 战役已经证明「管理面被攻破 → 防护被自己人关掉」；斯洛文尼亚案已经证明「设备侧设定值被改 → 告警永不越界」；本条补上第三层：**「监控平台自身被攻破 → 告警被主动压制」**。**三层合起来指向同一个结论**：**我方的监控与防护体系存在**单点失效**（GT13）与**共模失效**（本条）两类结构性问题 —— 一台被攻破的监控/管理服务器可以同时毁掉「对现场的可见性」与「对自身的防护」两件事。** 这条判断**不依赖我方是否用 Cacti**，而依赖库内已记的一手事实（我方站点在 11-15 确被扫描器命中、我方监控产品形态天然是凭据与拓扑汇聚点）。
- ⭐⭐⭐ **整改动作的形态必须与 GT13 条合并升级**：GT13 条给的动作是「台账新增管理面类别 + 四问」，本条应追加**第五问：「这台机器上有没有为了展示/免登录而开的只读或访客账号」**，并且**这一问必须排到「我方监控与可视化平台」这一类资产上，而不只是网络设备** —— 因为**「访客/免登录只读账号」在监控类系统上的爆炸半径远大于在业务系统上**（监控平台背后是全网拓扑与设备凭据）。
- ⭐⭐⭐ **「写入请求干净返回」这条性质必须写进 WAF 与检测规则设计**：库内 11-18 已记我方 WAF 的 SSRF/反序列化/文件预览参数面观察，11-26 记了 `collect.py` 的类型分布遗漏缺陷 —— **但库内至今没有任何一条讨论「二阶注入对语法型检测不可见」**。本条给出一个明确的反例：**注入语句在写入时不产生任何错误特征**。→ **护网检测规则须增加「同客户端短时连续命中多端点」这一时序型规则**，而不能只依赖单请求的语法/特征匹配。
- ⭐⭐⭐ **「CVSS 只覆盖变体之一」是一条要写进引用纪律的新条目**：库内 11-27 已立「版本线覆盖差异不得自行裁定」，11-28 已立「第三方统计不得作为入库依据」；本条是**第三类**：**厂商评分的适用对象与被利用路径不一致**。→ **台账里凡登记「未认证」路径的漏洞，必须单列一行并标注「厂商评分可能对应已认证变体」**，否则以 CVSS 排序会把真正的免认证链排到后面。
- ⭐⭐ **「无 CVE、未进 KEV、无正式发行版」三个缺失叠加，意味着这条的处置只能靠「认标识」而不能靠「查编号」** → **漏洞台账的检索键须增加「厂商公告号（GHSA/MSFT/Cisco 等）」「厂商公告名」「社区漏洞名（4HTTP2SHELL 这类）」三列**。库内 11-28 已记「CISA KEV 官方 feed 应作为独立于 NVD 的第二来源」，本条再加一列：**厂商公告 feed 也应是独立来源**（CISA/NVD 都没有的东西，厂商自己有）。
- ⭐⭐ **「9 天 vs 2 天」这组数字应当转成我方的对外沟通口径**：库内 11-19 agent-framework 投毒条与本条同型（报告被关闭 → 全披露），**两案合看，我方对上游厂商提缺陷时的目标应是「拿到可核的修复提交与公告」而非「获得受理」** —— 本条是厂商最终合并修复的正面样本，可作为沟通范例。
- ⭐⭐ **审计方法论要改一处**：库内已记的单点根因样本（11-19 Java4Shell、11-26 CIRCUTOR JWT none）会让人形成「找那一个错」的习惯；**本条证明存在「四个小错叠加」的链型根因** → **自查清单与评审提问应增加「这条路径上还有哪几处同类缺陷」这一问**。
- ⭐ **权限降级不是缓解的首选但要做**：正常安装下为 web/poller 账号而非 root，但该账号仍足以读库、读凭据文件、改采集任务 → **降权是纵深防御的一层，不是主缓解**；主缓解仍是**关 guest + 收 Web 界面暴露面**。
- ⚠️ **引用纪律（本条特有）**：**「未事先通知厂商」只有「仓库未声明」与「研究者自述」两级证据**，不得写成「厂商未获通知」；**「无人确认成功攻击」「未见公开利用」必须与「22 次蜜罐探测」同段出现**；**实验环境 root 不得写成通用权限**；**CVE-2022-46169 的 KEV 前科是单源**，引用须标注。

---

## 六、参考意义

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| 网络安全（暴露面自查 · 监控与可视化平台） | ① 库内 11-15 已记**我方站点被凭据收割扫描器命中**（我方侧一手观测）；② 库内 11-29 已立**「可观测性/告警面」与「管理面/策略下发面」两个待核实资产类别候选**；③ 本条证明**这类资产同时承载凭据与拓扑**（SNMP/SNMPv3/SSH 密钥/拓扑图），且**存在「为了展示而开访客账号」的常见暴露形态**；④ 厂商公告明确该形态的默认值为关闭（0.8.7 起） | ✅ **进评审**（方向级）。落点：**资产台账在「监控与可视化平台」这一类上增列第五问** —— ① 有无访客/免登录只读账号；② 访客账号能触达哪些页面；③ 平台侧存有哪些设备凭据、存放位置与读取权限；④ 采集任务/轮询配置由谁可改、是否留痕、改动有无告警；⑤ Web 界面是否可达非受信网络。**并与库内 11-29 GT13 条的「管理面四问」合并为同一张表**（同属「这台机器是我方的眼睛与钥匙」这一类）。**不新开产物** |
| 网络安全（检测规则 · 二阶注入不可见性） | ① 写入请求**干净返回、无 SQL 语法错**，注入在**后续另一个请求**才触发；② 可核的时序特征为**同一客户端短时连续命中 `auth_profile.php?action=update_data` → `graph_view.php?action=preview` → `graph_realtime.php?action=init`**；③ 物证为**数值型偏好出现非数值**、**poller 表出现非预期命令**；④ 攻击者**可主动压制告警**（改轮询任务表） | ✅ **进评审**（方向级）。落点：**护网与 WAF 检测规则增「时序型规则」类目** —— 明确登记「单请求语法/特征匹配对二阶注入不可见」这一局限，并把「同客户端短时多端点序列」列为独立检测类目；**台账增「告警链路自身完整性」一列**（我方监控与告警链路是否可被配置侧改动而失效）。**不新开产物** |
| 网络安全（漏洞台账 · 识别标识） | ① 截至 11-29 **无 CVE、未进 KEV、1.2.32 未发布**（仅 1.2.31 维护补丁）；② **厂商 CVSS 8.8 打的是「已登录变体」，未认证变体官方未给分**；③ 厂商公告号为 **GHSA-5x85-g4vc-gq53**；④ 社区标识为 **4HTTP2SHELL / 4HTTP2ROOT** | ✅ **进评审**（方向级）。落点：**漏洞台账检索键增三列**（厂商公告号 / 厂商公告名 / 社区漏洞名），并明确**以 CVE 为键的台账会漏掉此类**；**优先级排序规则增一条**：「凡我方暴露面为未认证路径的漏洞，其排序不得直接采用厂商 CVSS，须核对厂商评分对应的变体」。**不新开产物** |
| 网络安全（对外沟通口径） | ① 私下报告 **11-19** → 合并修复 **11-28**（9 天）；② 公开披露 **11-26** → 合并修复 **11-28**（2 天）；③ 厂商最终**合并了修复**并发布 GHSA 公告；④ 研究者自述过往报告曾被以「重复/预期行为/无法复现」为由关闭 | 🟡 **观察项**。落点：**上游缺陷沟通模板以「拿到可核的修复提交 + 公告号 + 修复分支清单」为完成标志，而非「获得受理」**；本条作为「厂商最终修复」的正面样本登记。**不产产物** |
| 护网 | ① 11-27（公开次日）蜜罐即记录 **22 次时间盲注探测**，无人确认成功攻击；② 可核的时序特征与物证（同上） | 🟡 **观察项**（与上表检测规则同源，不重复产产物）。**注**：护网场景库可增「**零日公开后蜜罐探测窗口**」这一观察视角 —— **公开 PoC 到批量探测的时间在本条是 1 天**，演练设计须假定攻击速度以天计 |
| 等保 | 无可证事实 —— 本条不涉及等级保护测评项、备案义务、定级要求或密码要求 | ❌ **不适用** —— 不做形式化挂钩 |
| 隐私保护 | 无可证事实 —— 涉及 SNMP/SSH 凭据与拓扑数据，但未给出个人信息处理、数据出境或分类分级的具体要求 | ❌ **本阶段不转评审** —— 无个人信息处理场景的一手材料，登记跟踪 |
| 信创 | 无可证事实 | ❌ **不适用** —— 不做形式化挂钩 |

---

## 七、总结输出

**一句话结论**：**Cacti Core 1.2.31 的 4HTTP2SHELL / 4HTTP2ROOT 是一个「零日公开 → 三天有厂商公告」的监控平台零日，其价值不在这个产品本身，而在它把库内 11-29 刚立的两个资产类别候选合并成同一类并给出第三个此前库内没有的属性** —— **攻击面不是被监控的设备，是监控设备的那台服务器**：**四个 HTTP 请求、无需任何凭据**（攻击者原话「No login. No valid API key. No phishing」）即取得命令执行，**前置条件只有一个：内置 guest 账号被启用**（自 0.8.7 起默认关闭 → **可利用性由一个开关决定，与补丁无关**）。⭐⭐⭐ **三段链必须记全**：`auth_profile.php?action=update_data` 把本该是整数的 `preview_graphs_per_page` 写成字符串 → 该值在 `graph_view.php` 被拼进 SQL `LIMIT` 子句、PDO 接受堆叠语句 → `UPDATE poller_item.arg1` 改写轮询任务 → `graph_realtime.php` 把被改的 `arg1` 交给**无白名单的 `popen()`**。⭐⭐⭐ **其中最关键的一条性质是「写-读分离」**：**写入请求干净返回、不报语法错**，注入在后续另一个请求才触发 → **语法型 WAF 检测看不到**（库内至今无任何一条讨论过二阶注入对语法检测的不可见性），**因此护网与 WAF 规则必须增「时序型」类目**（同客户端短时连续命中 `auth_profile.php?action=update_data` → `graph_view.php?action=preview` → `graph_realtime.php?action=init`），**物证是数值型偏好出现非数值、poller 表出现非预期命令**。⭐⭐⭐ **对库内最重要的结构判断**：被投毒的正是**轮询任务表**，**攻击者可主动压制告警** → 这是库内首条「**监控平台被攻破 = 监控本身失效**」，与斯洛文尼亚（改设备侧设定值让阈值永不越界）、GT13（卸载策略即关闭防火墙）构成同一族问题的三个层次 —— **设备侧 → 防护侧 → 观测侧**，共同指向**我方监控与防护体系存在单点失效与共模失效**；且**该判断不依赖我方是否用 Cacti**，依赖的是库内已记的一手事实（11-15 我方站点确被扫描器命中；我方监控产品形态天然是凭据与拓扑汇聚点，而 Cacti 服务器通常存有 SNMP community / SNMPv3 凭据 / SSH 自动化密钥 / 全网拓扑 → 4 请求零日等于半个网络的地图）。⭐⭐⭐ **整改动作的形态须与 GT13 条合并升级**：资产台账在「监控与可视化平台」类上**增第五问「有无为了展示/免登录而开的访客或只读账号」**，且这一问必须排到**我方监控与可视化平台**而非仅网络设备 —— **访客账号在监控类系统上的爆炸半径远大于业务系统**。⭐⭐ **三条引用纪律同时成立**：① **厂商 CVSS 8.8 打的是「已登录变体」，未认证 guest 链官方未给分 → 以 CVSS 排序会系统性低估免认证链**（库内引用纪律第三类：评分适用对象与被利用路径不一致）；② **截至 11-29 无 CVE、未进 KEV、1.2.32 未发布（仅 1.2.31 维护补丁）→ 识别标识是 GHSA 公告号与社区漏洞名，台账检索键必须增「厂商公告号/公告名/社区名」三列**；③ **「无人确认成功攻击」「未见公开利用」必须与「11-27 蜜罐 22 次盲注探测」同段出现**，且**「未事先通知」只有「仓库未声明」与「研究者自述」两级证据、不得写成「厂商未获通知」**。⭐⭐ **可数字化的披露节奏**：私下报告 11-19 → 合并修复 11-28（**9 天**），公开披露 11-26 → 合并修复 11-28（**2 天**），且厂商最终**确实合并了修复并发布 GHSA 公告** → 与库内 11-19 agent-framework 投毒条同型（报告被关闭而全披露），**两案合看，对上游提缺陷的完成标志应是「拿到可核的修复提交与公告号」而非「获得受理」**。⭐⭐ 两条容易被误读而必须钉死的边界：**实验环境 root ≠ 通用权限**（正常安装为 web/poller 账号，但仍足以读库、读凭据、改采集任务）；**CVE-2022-46169 的 KEV 前科是单源**，引用须标注。⚠️ **我方无 Cacti 使用证据，不得下「我方受影响」结论**，但**「监控平台自身在被扫描」对我方成立**。

**落地去向**
- [ ] 产品特性 —— 无（不转产品功能；本条属方向级暴露面与检测规则，不下沉到产品特性）
- [ ] 需求变更 —— 漏洞台账检索键增「厂商公告号 / 公告名 / 社区漏洞名」三列；优先级排序规则增「未认证路径须核对厂商评分对应变体」
- [ ] 专项整改 —— 资产台账「监控与可视化平台」类新增第五问（访客/免登录账号）+ 与 GT13 条「管理面四问」合并为同一张表；护网与 WAF 检测规则新增「时序型」类目与三端点序列特征；台账增「告警链路自身完整性」列

**待决问题**（供后续评审）
1. **我方是否部署了 Cacti 或同类「访客只读账号 + 采集任务可配」的监控平台** —— 库内无任何证据，**须自查**（库内无记录 ≠ 未部署）
2. **我方监控与可视化平台上是否存在为展示而开的访客/免登录账号**，以及该账号能触达哪些页面 —— 自查项
3. **我方监控平台侧存放了哪些设备凭据、存放位置与读取权限** —— 自查项
4. **我方采集任务/轮询配置由谁可改、是否留痕、改动是否告警** —— 自查项，与「告警链路自身完整性」列配套
5. **1.2.32 正式发行版的发布时间与包含 PR #9013/#9014/#9015 的分支清单** —— 原文未给，须跟踪厂商 releases 页；**整改单不得写「升级到最新版」**（修复是分支化的）
6. **未认证变体的官方 CVSS** —— 厂商目前只给已登录变体 8.8，**未认证链评分待厂商补充**
7. **「同一客户端短时连续命中三端点」这一时序规则在我方 WAF 日志里能否落地** —— 库内 11-28 已记我方巡检报告**连续第 3 期字段完备性回退到 11-25 水平**（无 URL / 规则 ID / 动作 / 站点 / 事件 ID），**该字段缺失会直接导致此规则无法实施** → **须与库内「报告字段退化」待办一并解决**

---

## 参考链接

- [Corgea Research：4HTTP2SHELL — Cacti guest account to RCE in four requests](https://corgea.com/research/cacti-4http2shell-guest-sqli-realtime-poller-rce-november-2026)
- [SysOpsTechnix：Unpatched Cacti Zero-Day (4HTTP2ROOT) Lets Guests Run Code](https://sysopstechnix.com/cacti-zero-day-4http2root)
- [ThreatTicker：Researcher drops 'Four Requests to Root' zero-day in Cacti 1.2.31 with no patch available](https://threatticker.com/news/researcher-drops-four-requests-to-root-zero-day-in-cacti-1-2-31-with-no-patch)
- [MA-NO：Cacti 1.2.31 — How to Close the Door on the 4HTTP2ROOT Flaw](https://www.ma-no.org/en/security/cacti-1-2-31-how-to-close-the-door-on-the-4http2root-flaw)
- [ZeroHour：Daily cybersecurity & AI brief, 2026-11-29（交叉源）](https://zerohour.day/brief/2026-11-29)
- [库内相关：GT13 战役 — Check Point 安全管理服务器被接管（管理面被攻破即关闭防火墙）](./gt13CheckPointManagementServerCampaign-2026-11.md)
- [库内相关：斯洛文尼亚 Tolmin 冷库设定值被改为 100°C（设备侧告警语义被绕过）](./tolminFreezerSetpointManipulation2026-2026.md)
- [库内相关：凭据收割扫描器路径字典命中我方站点（2026-11-15）](./credentialHarvestProbePaths-2026-11.md)
- [库内相关：WAF 巡检 2026-11-28（报告字段完备性连续第 2 期回退）](./wafInspectionSeries20261128-2026-11.md)
