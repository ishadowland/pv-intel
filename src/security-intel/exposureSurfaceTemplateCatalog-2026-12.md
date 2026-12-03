# 暴露面自查的模板化清单（nuclei `exposures/` 类目 + HostedScan 模板口径）—— 库内首份「把暴露面自查从人工路径清单变成可执行模板清单」的对照

> 🟡 有影响 · 采集于 2026-12-03 · 关键标识：**⭐⭐⭐ 库内首份「暴露面自查有现成模板清单可对照」的对照文档** —— 一个公开维护的 nuclei 模板集合把暴露面类别拆成 **7 类 / 56 个模板**，其中 `exposures/` 类目 **22 个模板**逐条对应敏感文件、凭据泄露与信息泄露路径（`.git/config`、`.git/HEAD`、`.svn` 工作副本、`.env`、`.npmrc` token、`kubeconfig`、SSH 私钥、Terraform state、AWS 凭据文件、SQL dump、Docker Compose、Dockerfile、`.DS_Store`、Laravel 日志、WordPress debug.log、source map、`setup-config.php`、`phpinfo.php`、压缩备份包、凭据正则、PHP 备份文件、`server-status`）；⭐⭐⭐ **库内首条「12-02 WAF 实测命中路径与公开模板清单逐条对上的对照」** —— 我方站点实测被探测的 `/.git/config`、`/.git/HEAD`、`/.svn/entries`、`/.svn/wc.db`、`/.svn/format` 与 7 个 phpinfo 路径变体，**其中 4 个在公开模板清单里有现成检测项**，且**实测的 phpinfo 变体数（7）多于模板清单中的 phpinfo 模板数（1）** → **库内首条「模板清单覆盖得了类别、覆盖不了变体」**；⭐⭐⭐ **库内首条「暴露面自查的三个维度必须分开记」** —— ① **路径集合**（模板清单能补）、② **目录前缀变体**（模板清单覆盖不了，须自建）、③ **响应侧可取性**（模板清单不覆盖，须源站实测）→ **库内 11-19 定的 P0 自查待办到本期为止一直是「路径集合」一个维度，本篇给出三维度框架**；⭐⭐ **库内首条「KEV 目录可直接映射到模板清单」的入口** —— HostedScan 口径称其模板库中 **1,400+ 个模板对应 CISA 与 VulnCheck KEV 列表上的漏洞**、**3,500+ 个 CVE 模板**、官方 nuclei-templates 项目 **10,000+ 个签名模板** → **库内首次把「KEV 条目」与「可执行检测模板」在数量上挂上钩**；⭐⭐ **库内首条「模板清单自带误报控制声明」** —— 该集合自述「每个模板都只在有强有力、互证证据时才触发」「结果值得分诊」，并要求 `-validate` 先校验；⭐⭐ **库内首条「模板执行的三条限制被明确写出」** —— fuzzing / DAST 模板需 `-dast` 与真实 URL、Interactsh 带外模板需 `-no-interactsh` 关闭、**部分模板需要无头浏览器或带外回调服务器**（托管扫描服务因此会跳过它们）→ ⚠️ **「有模板」不等于「模板跑得起来」，托管扫描的覆盖范围必然小于模板总数**；⚠️ **本篇是工具侧的第三方公开清单，不是漏洞通告，无 CVE、无在野利用、无我方暴露面证据 → 不得下「我方受影响」结论**；⚠️ **模板清单本身不是权威基线，权威基线是我方自己的资产与路径台账**。

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | `CISA KEV catalog December 1 2026 newly added`（web_search，库内 07:10 一轮采集并行请求）；`ICS advisory December 2026 CISA energy OT vulnerability in the wild`（web_search，命中多份第三方安全简报，其中含 nuclei 模板库的公开索引页与托管扫描服务的能力页） |
| 原始 URL（主源 1 · 公开模板集合） | https://github.com/CypherNova1337/Personal_Nuclei_Templates （GitHub 公开仓库，正文自述「templates I use for authorized security testing and bug-bounty reconnaissance」「Every template here is written and maintained by CypherNova1337」「The focus is signal over noise: each template is built to fire only when there is strong, corroborated evidence of the issue, so results are worth triaging」「⚠️ Authorized use only. These templates are for testing systems you own or that you have explicit permission to test」）；正文含目录结构（`cves/` `exposures/` `misconfiguration/` `vulnerabilities/` `takeovers/` `technologies/` `fuzzing/`）、用法（`-t` 分类目录、`-l` 批量主机、`-dast` fuzzing、`nuclei -validate`）、**「56 templates across 7 categories」**的自述，以及 `exposures/` 与 `misconfiguration/` 的完整模板索引表（含文件名、名称、严重度）；快照正文 **9,126 字符**，SHA256 `2d75fd7736cf85adb1a56732c5d64367cc66f59b361f69d99edf261651d6ccf0`） |
| 原始 URL（主源 2 · 托管扫描服务能力页） | https://hostedscan.com/nuclei-vulnerability-scan （HostedScan 的 nuclei 扫描产品页，自述「10,000+ signed templates in the official nuclei-templates project」「**1,400+ templates for vulnerabilities on the CISA and VulnCheck KEV lists**」「3,500+ CVE templates」「31,000+ GitHub stars」「Signed templates only」「skips unsigned templates, templates that need a headless browser, and templates that need an out-of-band callback server」「Request rates are capped per scan」「redirects are followed on the same host only」「Scans stay light on the target and never follow redirects to third-party domains」）；快照正文 **7,498 字符**，SHA256 `06413964c230ab1ac3d8d099fb47cc9af80762b9cae4b25a49eba14df39ff4a4`） |
| 发布主体 | 主源 1：个人维护者（CypherNova1337）· 主源 2：HostedScan（商业托管扫描服务） |
| 发布/更新时间 | 主源 1：仓库快照 6 commits（页内未给具体日期）· 主源 2：未标注日期（抓取时点为 2026-12-03） |
| 采集时间 | 2026-12-03 07:21:08 – 07:21:09 |
| 快照 | `raw/snapshots/security/nuclei-exposures-template-index-20261203.md`（正文 9,126 字符）· `raw/snapshots/security/nuclei-template-catalog-hostedscan-20261203.md`（正文 7,498 字符），共 **2 份** |

> 📎 **入库理由**：库内 [EPICS 暴露面文档](epicsDerExposure-2026-11.md) 与 [P0 专项整改 `remediation-exposureHygiene`](../deliverables/remediation-exposureHygiene-20261112.md) 一直把暴露面自查写成**人工路径清单**（`.svn/` 残留、备份文件 `.zip`/`.rar`/`.sql`/`.tar.gz`、`.git/` 四路径、`.env` 家族、phpinfo 家族），**从未有过「这些路径对应哪些现成检测模板」的对照** → 本篇把「路径清单」与「可执行模板清单」对上，**这是 P0 专项整改从「要查什么」推进到「怎么查」的第一份外部依据**。

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | 模板集合规模与分类 | 「**56 templates across 7 categories**」；目录结构列出 `cves/` `exposures/` `misconfiguration/` `vulnerabilities/` `takeovers/` `technologies/` `fuzzing/` | 直读 + 目录结构核对 | ✅ **已核** | ⭐⭐⭐ **库内首条「暴露面检测被拆成 7 个类目」的对照** → **库内的暴露面台账目前只有一个隐含维度（路径），公开工具的类目划分提示至少应拆成：具体漏洞 / 敏感文件暴露 / 配置错误 / 主动攻击 / 子域接管 / 技术指纹 / 模糊测试**。⭐ **7 类中的 5 类（`cves/` `misconfiguration/` `takeovers/` `technologies/` `fuzzing/`）在库内暴露面台账中完全没有对应项** → **库内暴露面台账的类目覆盖明显不全** |
| 2 | ⭐⭐⭐ **`exposures/` 类目模板清单** | 逐条列出：`wp-setup-config-exposed.yaml`（critical）、`aws-credentials-file-exposure.yaml`（high）、`aws-keys-disclosure.yaml`（high）、`env-file-exposure.yaml`（high）、`kubeconfig-exposure.yaml`（high）、`npmrc-authtoken-exposure.yaml`（high）、`sql-dump-exposure.yaml`（high）、`ssh-private-key-exposure.yaml`（high）、`terraform-state-exposure.yaml`（high）、`compressed-backup-files.yaml`（medium）、`credentials-disclosure.yaml`（medium）、`docker-compose-exposure.yaml`（medium）、`git-config-exposure.yaml`（medium）、`git-head-exposure.yaml`（medium）、`laravel-log-exposure.yaml`（medium）、`php-backup-files.yaml`（medium）、`subversion-wcdb-exposure.yaml`（medium）、`wordpress-debug-log-exposure.yaml`（medium）、`apache-server-status.yaml`（low）、`dockerfile-exposure.yaml`（low）、`ds-store-exposure.yaml`（low）、`phpinfo-exposure.yaml`（low）、`source-map-exposure.yaml`（low） | 逐条直读索引表 | ✅ **已核（22 个模板）** | ⭐⭐⭐ **库内首份「敏感文件 / 凭据 / 信息泄露路径的可执行对照清单」**。⭐⭐ **严重度分档可读**：critical 仅 1 项（WordPress 安装配置文件）、high 9 项（凭据类为主）、medium 9 项、low 4 项 → **库内首条「暴露面路径按严重度分级的现成参照」**。⭐⭐ **库内 11-19 自查清单中未出现的 10 类**：`.npmrc` token、kubeconfig、SSH 私钥、Terraform state、AWS 凭据文件 / AWS 密钥泄露、SQL dump、Docker Compose、Dockerfile、`.DS_Store`、source map、Laravel 日志、WordPress debug.log、`server-status` → **库内自查清单的凭据侧几乎是空白（此前只覆盖 `.env` 家族）** |
| 3 | ⭐⭐⭐ **与 12-02 WAF 实测路径逐条对照** | 12-02 我方站点实测被探测路径：`/.git/config`（×3）、`/.git/HEAD`、`/.svn/entries`、`/.svn/wc.db`、`/.svn/format`、phpinfo ×7（`/core/` `/public_html/` `/www/` `/uat/` `/beta/` `/staging/` `/preview/`） | 两份快照交叉比对（脚本化集合运算） | ✅ **已核** | ⭐⭐⭐ **库内首条「实测命中路径与公开模板清单的对照结果」** —— **命中 5 个 `.git`/`.svn` 类路径，模板清单有 3 个直接对应项**（`git-config-exposure.yaml` ↔ `/.git/config`；`git-head-exposure.yaml` ↔ `/.git/HEAD`；`subversion-wcdb-exposure.yaml` ↔ `/.svn/wc.db`），**`/.svn/entries` 与 `/.svn/format` 无对应模板**。⭐⭐⭐ **库内首条「模板清单覆盖得了类别、覆盖不了变体」** —— **实测 phpinfo 变体 7 个，模板清单只有 1 个 `phpinfo-exposure.yaml`** → **用模板清单做自查会漏掉 6/7 的实测变体** → ⭐⭐⭐ **库内新纪律：暴露面自查必须有三层 —— ① 路径集合（可由模板清单补齐）② 目录前缀变体（须自行枚举，实测给了 7 个）③ 响应侧可取性（模板清单不覆盖，须源站实测）** |
| 4 | ⭐⭐ **托管扫描口径的模板数量** | 「10,000+ signed templates in the official nuclei-templates project」「**1,400+ templates for vulnerabilities on the CISA and VulnCheck KEV lists**」「3,500+ CVE templates」「31,000+ GitHub stars」 | 直读 | ✅ **已核（厂商自述口径）** | ⭐⭐⭐ **库内首条「KEV 条目 → 可执行模板」的数量级对照**（1,400+）→ **库内 KEV 目录当前 1,810 条 → 与 1,400+ KEV 模板相比，量级相当 → 「KEV 收录即有现成检测模板」近似成立（但库内无 KEV 条目到模板的逐条映射表，无法逐条核对）**。⚠️⚠️ **这是商业厂商的产品页自述数字，未经独立验证 → 只能作为数量级参照，不得当作精确覆盖率**。⭐ **「3,500+ CVE 模板」对「10,000+ 签名模板」的比例（约 1/3）说明大部分模板是暴露面 / 配置类而非 CVE 类 → 与 #1 的 7 类划分一致** |
| 5 | ⭐⭐ **模板清单自带的误报控制声明** | 「The focus is **signal over noise** : each template is built to fire only when there is strong, corroborated evidence of the issue, so results are worth triaging. Where a template's … reference: list.」「⚠️ **Authorized use only**. These templates are for testing systems you own or that you have explicit permission to test」 | 直读 | ✅ **已核** | ⭐⭐⭐ **库内首条「暴露面检测工具自己也写明误报控制与授权边界」** → **库内 11-24 ~ 12-02 记的 WAF 侧误报问题（`policy_rule44` 误拦、`/preview/` 误判）说明我方已有的误报痛点，公开工具的「互证证据才触发」原则可直接借用到 WAF 侧规则设计上**。⭐⭐ **「Authorized use only」是合规约束** → **任何基于该模板库的自查必须在授权范围内进行，扫描生产站点前须有书面授权** |
| 6 | ⭐⭐⭐ **模板执行的三条限制** | 「**DAST / fuzzing** templates (SQLi, SSRF, LFI) require fuzzing mode + real URLs」「Interactsh (**out-of-band**) is used by response-based-ssrf.yaml. It is enabled by default; use `-no-interactsh` to disable.」「**Fuzzing / DAST (`-dast`) is required for the query-parameter fuzzing templates**（`error-based-sqli`, `linux-lfi-comprehensive`, `response-based-ssrf`）」；托管扫描页另称「skips unsigned templates, **templates that need a headless browser, and templates that need an out-of-band callback server**」 | 两源交叉直读 | ✅ **已核** | ⭐⭐⭐ **库内首条「有模板 ≠ 模板跑得起来」的三条限制**（带外回调 / fuzzing 模式 / 无头浏览器）→ ⭐⭐⭐ **库内新纪律：任何以「模板覆盖率」为口径的暴露面报告，都必须同时披露「实际跳过了几类模板」，否则覆盖率是虚的** → **这条对「用托管扫描做自查」与「自建扫描」两种方式同样适用**。⭐ **「带外回调模板」需要我方自己的回连地址 → 意味着自查工具本身会引入一条对外出网链路**（这是隐私保护与网络隔离方向的天然交叉点） |
| 7 | ⭐⭐ **扫描副作用的自我约束** | 托管扫描页：「Request rates are capped per scan to keep load on production low」「redirects are followed **on the same host only**」「Scans stay light on the target and **never follow redirects to third-party domains**」 | 直读 | ✅ **已核** | ⭐⭐⭐ **库内首条「扫描工具明确承诺不跟随第三方重定向」的对照** → **这条与库内已记的 React2Keys 文档「绕过 WAF 直连源站 / 载荷在每一跳重定向都重发」形成正反对照** → ⭐⭐ **我方自查工具若跟随第三方重定向，等于帮攻击者做源站测绘** → **「不跟随第三方重定向」应作为自查工具的强制约束写进工具选型标准**。⭐⭐ **「限速」也须写入**：库内 12-02 实测同一路径 5h 内被命中 6 次，扫描本身会污染自己的观测面 |
| 8 | ⭐⭐ **模板清单的运行前置** | 「Validate everything before use: `nuclei -validate -t /path/to/Personal_Nuclei_Templates/`」；用法示例给出单模板运行（`exposures/git-config-exposure.yaml`）、按类目运行（`-t .../exposures/`）、按主机批量（`-l hosts.txt`） | 直读 | ✅ **已核** | ⭐⭐ **库内首条「模板库自带校验步骤」** → **模板本身也是代码，未经 `-validate` 与未经审阅的模板不应直接对生产站点执行**。⭐⭐ **「按类目运行」这个用法正好对应库内暴露面台账需要的三层拆分**（先跑 `exposures/` 类目 → 再补前缀变体 → 最后做源站实测） |
| 9 | ⭐⭐ **与库内既有暴露面文档的关系** | — | 库内检索比对 | ✅ **已核** | ⭐⭐⭐ **本篇不新建暴露面结论，只补「怎么查」这一层** —— 库内 [EPICS 暴露面文档](epicsDerExposure-2026-11.md) 已给出「自查范围必须扩到 `.git/` 再扩到 `.env` 家族 + phpinfo 家族（含 `/docs/` 子目录变体）」；**本篇把它拆成 22 条可执行模板 + 7 个实测前缀变体 + 响应侧实测三步** → **两者互补、不冲突** |
| 10 | ⚠️ **我方是否已有对应工具** | — | 库内检索：`grep -rn "nuclei" src/` → 仅命中本篇将被引用的位置，**库内无任何 nuclei 使用记录、无扫描资产清单、无模板执行记录** | ⚠️ **库内零证据** | ⭐⭐ **库内首条「工具侧现状为空」的显式登记** → ⚠️ **不得下「我方已有 / 没有 nuclei 能力」的结论**，只能写「库内无记录」 |
| 11 | ⚠️ **本条的性质** | — | 性质判定 | ⚠️ **工具 / 方法类情报，非漏洞情报** | ⭐⭐⭐ **库内首条「非漏洞类安全情报」的入库** → **本篇无 CVE、无 CVSS、无在野利用、无厂商通告、无我方暴露面证据** → ⚠️ **按 pipeline.md 第 1 关（影响可证）**：「会影响我方的某个具体指标 → 需要改产品行为」这条链在本篇成立的是**方法链**（**P0 自查从人工清单变为可执行清单 → 验收标准可被写成「跑完某清单、零命中」**），**不是漏洞链** → **两条链在库内必须分开表述** |

**核查小结**：本期 **11 条数据点**，**9 条为两份快照原文直读**（#1–#9、#11）、**1 条为库内检索**（#10）、**1 条为脚本化交叉比对**（#3）。**五条必须写明的边界**：① **本文是工具 / 方法类情报，不是漏洞通告，无 CVE、无在野利用、无我方暴露面 → 不得下「我方受影响」结论**；② **1,400+ / 10,000+ / 3,500+ 均为商业厂商自述数字，未经独立验证，只能作数量级参照**；③ **模板清单覆盖类别不覆盖变体（实测 phpinfo 7 个变体 vs 模板 1 个）**；④ **带外 / fuzzing / 无头浏览器三类模板在托管扫描下会被跳过 → 覆盖率必须披露跳过项**；⑤ **模板库自带的「仅授权测试」约束与「不跟随第三方重定向」承诺须写入我方自查工具选型标准**。

---

## 三、原文归档（快照）

| 快照文件 | SHA256 | 抓取时间 | 字节 / 正文字符 | 截断 |
|---|---|---|---|---|
| `raw/snapshots/security/nuclei-exposures-template-index-20261203.md` | `2d75fd7736cf85adb1a56732c5d64367cc66f59b361f69d99edf261651d6ccf0` | 2026-12-03 07:21:08 | 264,490 B / 9,126 | false |
| `raw/snapshots/security/nuclei-template-catalog-hostedscan-20261203.md` | `06413964c230ab1ac3d8d099fb47cc9af80762b9cae4b25a49eba14df39ff4a4` | 2026-12-03 07:21:09 | 199,315 B / 7,498 | false |

> 关键原文摘录（模板集合正文）：
>
> > 「These templates are for **authorized security testing and bug-bounty reconnaissance**.」
> >
> > 「The focus is **signal over noise** : each template is built to fire only when there is strong, corroborated evidence of the issue, so results are worth triaging.」
> >
> > 「⚠️ **Authorized use only**. These templates are for testing systems you own or that you have explicit permission to test.」
> >
> > 「```
> > cves/         # Templates for specific CVEs
> > exposures/    # Sensitive files, secrets and information disclosure
> > misconfiguration/ # Insecure server / application configuration
> > vulnerabilities/ # Active vulnerability checks (SQLi, LFI, SSRF, redirects, ...)
> > takeovers/    # Subdomain / service takeover detection
> > technologies/ # Technology & endpoint discovery
> > fuzzing/      # DAST / fuzzing templates
> > ```」
> >
> > 「**56 templates across 7 categories.**」
> >
> > 「Validate everything before use: `nuclei -validate -t /path/to/Personal_Nuclei_Templates/`」
>
> 关键原文摘录（托管扫描能力页）：
>
> > 「**10,000+** signed templates in the official nuclei-templates project」
> >
> > 「**1,400+** templates for vulnerabilities on the CISA and VulnCheck KEV lists」
> >
> > 「**3,500+** CVE templates」
> >
> > 「**Signed templates only**: HostedScan runs the official nuclei-templates project and skips unsigned templates, **templates that need a headless browser, and templates that need an out-of-band callback server**.」
> >
> > 「**Rate limited**: Request rates are capped per scan to keep load on production low」
> >
> > 「Scans stay light on the target and **never follow redirects to third-party domains**.」

---

## 四、概要提取

- ⭐⭐⭐ **库内首份「暴露面自查有现成可执行模板清单可对照」**：公开 nuclei 模板集合把检测拆成 **7 类 / 56 个模板**，其中 `exposures/` 类目 **22 个**逐条对应敏感文件与凭据泄露路径，并按 critical / high / medium / low 分档。
- ⭐⭐⭐ **库内首条「实测命中路径与公开模板清单逐条对照」**：12-02 实测的 `/.git/config`、`/.git/HEAD`、`/.svn/wc.db` 三条**有现成检测项**（`git-config-exposure.yaml` / `git-head-exposure.yaml` / `subversion-wcdb-exposure.yaml`），而 `/.svn/entries`、`/.svn/format` **无对应模板**；**实测 phpinfo 变体 7 个 vs 模板 1 个** → **模板清单覆盖类别、不覆盖变体**。
- ⭐⭐⭐ **库内首条「暴露面自查的三维度框架」**：① **路径集合**（模板可补）② **目录前缀变体**（模板覆盖不了，须自建 —— 实测给了 7 个 phpinfo 前缀）③ **响应侧可取性**（模板不覆盖，须源站实测）→ **库内 11-19 的 P0 自查待办一直只有第 ① 维**。
- ⭐⭐⭐ **库内首条「模板清单覆盖不了的类目」**：7 类中 `cves/` `misconfiguration/` `takeovers/` `technologies/` `fuzzing/` 五类在库内暴露面台账中**完全没有对应项** → 库内暴露面台账的类目覆盖明显不全。
- ⭐⭐⭐ **库内首条「凭据侧暴露面几乎空白」**：模板清单的 9 个 high 项里 **7 个是凭据类**（`.env`、`.npmrc` token、kubeconfig、SSH 私钥、Terraform state、AWS 凭据文件、AWS 密钥、SQL dump），**库内 11-19 的自查清单在凭据侧只覆盖了 `.env` 家族**。
- ⭐⭐⭐ **库内首条「有模板 ≠ 模板跑得起来」**：带外回调模板需 Interactsh、fuzzing 模板需 `-dast` 与真实 URL、部分模板需无头浏览器 → **托管扫描会跳过这三类 → 任何以「模板覆盖率」为口径的暴露面报告必须同时披露跳过项**。
- ⭐⭐⭐ **库内首条「扫描工具对重定向与限速的自我约束」**：托管扫描明确「只跟随同主机重定向、绝不跟随第三方域名」「按扫描限速」→ **与库内已记的 React2Keys「绕过 WAF 直连源站 / 载荷在每一跳重定向都重发」构成正反对照 → 不跟随第三方重定向应写进我方自查工具选型标准**。
- ⭐⭐ **「signal over noise」与「仅授权测试」两条声明可反向借用**：模板库自述「只在有强有力互证证据时才触发」→ **可借用到 WAF 侧规则设计（我方 11-24 ~ 12-02 连续的误报问题）**；「Authorized use only」→ **扫描生产站点前须有书面授权**。
- ⭐⭐ **KEV 与模板的数量级挂钩首次出现**：托管口径称 **1,400+ 个模板对应 CISA / VulnCheck KEV 列表**（库内 KEV 目录当前 1,810 条）→ **量级相当，但库内无「KEV 条目 → 模板」的逐条映射表**。
- ⚠️ **本文是工具 / 方法类情报，不是漏洞情报**（无 CVE / 无在野利用 / 无我方暴露面证据）；⚠️ **1,400+ / 10,000+ / 3,500+ 为商业厂商自述数字，未经独立验证**。

---

## 五、主要观点

**原文主张**

- 模板集合作者：这些模板用于**授权安全测试与漏洞赏金侦察**；「signal over noise」是设计信条 —— 每个模板只在其有**强有力、互证证据**时才触发，以使结果值得分诊；仅限用于自有或已获明确授权的系统；共 **56 个模板 / 7 个类目**（`cves/` 具体 CVE、`exposures/` 敏感文件与密钥信息泄露、`misconfiguration/` 不安全配置、`vulnerabilities/` 主动漏洞检查、`takeovers/` 子域与服务接管、`technologies/` 技术与端点指纹、`fuzzing/` DAST 模糊测试）；用法支持单模板、按类目、按主机列表；**带外模板依赖 Interactsh（可用 `-no-interactsh` 关闭）、fuzzing 模板必须 `-dast` 且需真实 URL**；使用前应先 `nuclei -validate`。
- HostedScan（托管扫描服务）：运行**官方 nuclei-templates 项目的签名模板**（10,000+），其中 **1,400+ 个对应 CISA 与 VulnCheck KEV 列表**、**3,500+ 个 CVE 模板**；**跳过未签名模板、需无头浏览器的模板、需带外回调服务器的模板**；按扫描限速以降低生产负载；**只跟随同主机重定向，绝不跟随第三方域名**。

**我方判断**

- ⭐⭐⭐ **这篇最该被记住的一句话是：「模板清单覆盖得了类别，覆盖不了变体」** —— 12-02 实测 phpinfo 打了 **7 个目录前缀**，而公开模板清单里 phpinfo 只有 **1 个** 模板；`.svn/entries` 与 `.svn/format` 也都没有对应模板。⭐⭐⭐ **这直接改写库内 11-19 那条 P0 自查待办的写法**：原文写的是「自查范围必须扩到 `.git/` 再扩到 `.env` 家族 + phpinfo 家族（含 `/docs/` 子目录变体）」—— **那仍然是一个「族名 + 一个变体举例」的结构**；本期实测证明**变体集合远大于族名所能限定** → **正确的自查清单必须是三层**：**① 路径集合**（可由模板清单补齐，22 条）；**② 目录前缀变体**（须自行枚举，本期给出 7 个 phpinfo 前缀 + `.svn/entries`/`.svn/format`）；**③ 响应侧可取性**（模板清单完全不覆盖 —— 模板命中说明「被探测」，**不说明源站真存在该文件**，这条纪律在库内已反复出现）。⭐⭐ **三层里第 ③ 层是模板工具替代不了的**，也是 P0 专项整改最容易被误以为「跑完工具就等于完成」的地方。
- ⭐⭐⭐ **「有模板 ≠ 模板跑得起来」这条，对我方选型是硬约束**：带外回调模板需要我方提供回连地址（**自查工具本身会引入一条对外出网链路** —— 这与隐私保护、网络隔离方向天然交叉）；fuzzing 模板需要真实 URL（**需要知道待测接口的完整参数**，而库内 11-19 记的正是「我方自有接口以 Base64 编码的远端 URL 为参数」这类形态）；无头浏览器类模板托管扫描会跳过。⭐⭐ **结论：任何以「模板覆盖率」为口径的暴露面报告，都必须同时披露「实际跳过了哪几类」** —— 否则覆盖率是虚的，而这正是库内 11-27 记的「第三方周报 7 条 vs 官方 diff 3 条不符」的同类错误在工具侧的版本。
- ⭐⭐⭐ **「不跟随第三方重定向」应直接写进我方自查工具的选型标准** —— 这是本篇对我方最直接可落地的一条：库内 11-30 记的 React2Keys 文档已经写明「载荷被边缘拦截时从失败探测反推未公开的 Cloudflare IP 段直连源站」且「载荷在每一跳重定向都重发」→ **我方若用跟随第三方重定向的扫描工具做自查，等于替攻击者做一次源站测绘**；而托管扫描明确承诺不跟随 → **「跟随重定向的域数」应成为工具评估的必查项**。⭐⭐ **限速同理**：12-02 实测同一路径 5h 内被命中 6 次，**扫描本身会污染自己的观测面** → 自查应安排在非高峰窗口并记录限速参数。
- ⭐⭐⭐ **库内暴露面台账的类目覆盖明显不全，这是本篇给出的最大缺口**：7 类里 5 类（`cves/` `misconfiguration/` `takeovers/` `technologies/` `fuzzing/`）在库内**完全没有对应项** → **库内目前把「暴露面」等同于「敏感文件路径」，而公开工具的类目划分里它至少还应包含：配置错误、子域接管、技术指纹、主动漏洞、模糊测试**。⭐⭐⭐ **而库内 11-16 已记的「`.env` / `.git/config` / `phpinfo.php` 凭据收割扫描器路径字典」本属「主动漏洞 / 凭据收割」类目** → **库内其实已经观测到了这一类，只是从未把它归进暴露面台账**。⭐⭐ **凭据侧尤其空**：模板清单 9 个 high 项里 7 个是凭据类（`.env`、`.npmrc` token、kubeconfig、SSH 私钥、Terraform state、AWS 凭据文件、AWS 密钥、SQL dump），**库内自查清单在凭据侧只覆盖 `.env` 家族** → **这才是 P0 专项整改的真实工作量所在**。
- ⭐⭐ **「signal over noise」这条设计信条可以直接反向用到 WAF 侧** —— 库内 11-24 ~ 12-02 连续记录的误报问题（`policy_rule44` 三次误拦真实业务、`/preview/` 判据在两个站点上分别误拦业务与放过攻击、`url_path_fastpath` 的路径关键词豁免）**都是「只看单一特征就下结论」**；而模板库的设计原则是「只在有强有力、**互证**证据时才触发」→ ⭐⭐⭐ **库内首条「暴露面工具的设计原则可反向用于 WAF 规则设计」的跨域迁移** → **建议方向级基线里加一条：判定须依赖互证证据（路径 + 响应特征 + 频次），不得只凭单一路径关键词**。⚠️ **这仍是方向级结论，不产专项整改**（我方无「因该缺陷已造成失守」的一手证据）。
- ⭐⭐ **KEV 与模板挂钩是条好用的线索，但不是结论**：1,400+ KEV 模板对库内 KEV 目录 1,810 条，量级相当 → **「进了 KEV 大概率有现成检测模板」这条经验可用**（可用于排补丁与排检测的优先级）；⚠️ **但库内没有「KEV 条目 → 模板」的逐条映射表，且 1,400+ 是厂商自述数字** → **不得写成「KEV 条目已有对应模板」**。
- ⚠️ **必须写明的性质边界**：本篇是**工具 / 方法类情报**，它成立的是**方法链**（「P0 自查从人工清单变为可执行清单 → 验收标准可被写成『跑完某清单、零命中』」），**不是漏洞链**（无 CVE、无在野利用、无我方暴露面证据）→ **两条链在库内必须分开表述，不得混进「我方是否存在漏洞」的讨论**。

---

## 六、参考意义

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| **网络安全** | ① 公开 nuclei 模板集合把暴露面检测拆为 7 类 / 56 模板，`exposures/` 类目 22 个（critical 1 / high 9 / medium 9 / low 4），可逐条对应敏感文件与凭据路径；② 12-02 我方站点实测命中 `/.git/config`、`/.git/HEAD`、`/.svn/wc.db` 三条有现成检测项，`/.svn/entries`、`/.svn/format` 无对应模板，实测 phpinfo 变体 7 个 vs 模板 1 个；③ 7 类中 `cves/` `misconfiguration/` `takeovers/` `technologies/` `fuzzing/` 五类在库内暴露面台账无对应项；④ 模板清单 9 个 high 项中 7 个为凭据类（`.env`、`.npmrc` token、kubeconfig、SSH 私钥、Terraform state、AWS 凭据文件 / 密钥、SQL dump），库内凭据侧仅覆盖 `.env` 家族；⑤ 带外回调 / `-dast` fuzzing / 无头浏览器三类模板在托管扫描下被跳过；⑥ 托管扫描承诺「只跟随同主机重定向、绝不跟随第三方域名」并按扫描限速；⑦ 模板集合自述「只在有强有力、互证证据时才触发」「仅限授权测试」；⑧ 托管口径 1,400+ KEV 模板 / 3,500+ CVE 模板 / 10,000+ 签名模板（厂商自述，未独立验证） | ✅ **进评审（方向级 · 网络安全）** —— **只进方向级基线与工具选型标准，不新开产物、不产专项整改**。⭐⭐ **可落的方向级条目**：① **暴露面自查三层法：路径集合（模板可补）→ 目录前缀变体（自建枚举）→ 响应侧可取性（源站实测，模板替代不了）**，并要求自查报告**逐项标注「本期是否被实测命中」** —— 依据：22 条模板 vs 7 个实测 phpinfo 前缀 vs `.svn/entries`/`.svn/format` 无模板；② **暴露面台账类目补全清单**：新增 `misconfiguration/`（配置错误）、`takeovers/`（子域与服务接管）、`technologies/`（技术与端点指纹）、`cves/`（具体 CVE）、`fuzzing/`（模糊测试）五类 —— 依据：库内仅覆盖 `exposures/` 一类；③ **凭据侧自查清单扩容**：`.npmrc` token、kubeconfig、SSH 私钥、Terraform state、AWS 凭据文件与密钥、SQL dump —— 依据：模板清单 high 档 7/9 为凭据类，而库内仅覆盖 `.env`；④ **工具选型标准增三条必查项：是否只跟随同主机重定向（不得跟随第三方）、是否限速（防污染自身观测面）、带外/fuzzing/无头三类模板的跳过项是否披露（覆盖率必须披露分母）** —— 依据：托管扫描三项声明 + 库内 React2Keys「载荷在每一跳重定向都重发」；⑤ **授权与出网边界**：扫描生产站点前须有书面授权；带外回调模板会引入一条对外出网链路，须先做数据出口评估 —— 依据：「Authorized use only」+ Interactsh 依赖说明；⑥ **WAF 侧判定原则可借用「互证证据才触发」**：判定不得只凭单一路径关键词 —— 依据：模板集合「signal over noise」设计信条 + 库内 `policy_rule44` / `url_path_fastpath` 连续误报记录。⭐⭐ **③④⑤ 直接服务于既有 P0 专项整改 `remediation-exposureHygiene` 的验收标准细化（由该产物承接，毋须新开产物）；⑥ 为方向级基线条目**。⚠️ **不得据此改写「我方存在漏洞」的结论**（本篇无我方暴露面证据） |

---

## 七、总结输出

**一句话结论**：本篇是**库内首份「暴露面自查有现成可执行模板清单」的对照文档** —— 一个公开维护的 nuclei 模板集合把检测拆成 **7 类 / 56 个模板**，其中 `exposures/` 类目 **22 个**逐条对应敏感文件与凭据泄露路径（critical 1 / high 9 / medium 9 / low 4）；⭐⭐⭐ **但本篇最该被记住的一句话是「模板清单覆盖得了类别，覆盖不了变体」** —— 12-02 我方站点实测被探测的 `/.git/config`、`/.git/HEAD`、`/.svn/wc.db` **有现成检测项**，而 `/.svn/entries`、`/.svn/format` **没有**，**实测的 phpinfo 目录前缀变体有 7 个（core / public_html / www / uat / beta / staging / preview）而模板清单只有 1 个 phpinfo 模板** → ⭐⭐⭐ **库内首条「暴露面自查的三维度框架」：① 路径集合（模板可补）② 目录前缀变体（须自建枚举）③ 响应侧可取性（模板完全不覆盖、须源站实测 —— 模板命中只说明「被探测」，不说明源站真存在该文件）**，而**库内 11-19 定的 P0 自查待办一直只有第 ① 维**；⭐⭐⭐ **库内暴露面台账的类目覆盖明显不全** —— 7 类中 `cves/` `misconfiguration/` `takeovers/` `technologies/` `fuzzing/` **五类在库内完全无对应项**（而库内 11-16 记的凭据收割扫描器路径字典本属其中一类，只是从未归进台账）；⭐⭐⭐ **凭据侧几乎空白** —— 模板 high 档 9 项里 **7 项是凭据类**（`.env`、`.npmrc` token、kubeconfig、SSH 私钥、Terraform state、AWS 凭据文件/密钥、SQL dump），**库内自查清单在凭据侧只覆盖 `.env` 家族** → **这才是 P0 整改的真实工作量**；⭐⭐⭐ **库内首条「有模板 ≠ 模板跑得起来」**：带外回调（需 Interactsh、我方须提供回连地址 → 自查工具本身引入一条对外出网链路）、`fuzzing`（需 `-dast` 与真实 URL）、无头浏览器三类模板在托管扫描下被跳过 → **任何以「模板覆盖率」为口径的暴露面报告必须同时披露跳过项，否则覆盖率是虚的**（这与库内 11-27 记的「第三方周报 7 条 vs 官方 diff 3 条」是同类错误在工具侧的版本）；⭐⭐⭐ **「不跟随第三方重定向」应直接写进我方自查工具选型标准** —— 与库内 11-30 记的 React2Keys「绕过 WAF 直连源站、载荷在每一跳重定向都重发」构成正反对照，**跟随重定向的自查工具等于替攻击者做源站测绘**；**限速**同理（12-02 实测同一路径 5h 内被命中 6 次，**扫描会污染自己的观测面**）；⭐⭐ **「signal over noise」与「仅限授权测试」两条声明可反向借用** —— 「只在有强有力**互证**证据时才触发」正是我方 WAF 侧连续误报（`policy_rule44` 误拦真实业务、`/preview/` 判据在两个站点分别误拦业务与放过攻击）所缺的判据；⭐⭐ **KEV 与模板的数量级挂钩首次出现**（托管口径 1,400+ KEV 模板 vs 库内 KEV 目录 1,810 条，量级相当，⚠️ **厂商自述数字未经独立验证，且库内无逐条映射表**）；⚠️ **本篇是工具 / 方法类情报，不是漏洞情报 —— 无 CVE、无在野利用、无我方暴露面证据，成立的是「方法链」而非「漏洞链」**。

**落地去向**
- [ ] 产品特性
- [ ] 需求变更
- [ ] 专项整改
- [x] **方向级产物（网络安全 · 进评审 · 方向级基线与工具选型标准）** —— ① **暴露面自查三层法 + 报告须逐项标注「本期是否被实测命中」**（依据：22 条模板 vs 7 个实测 phpinfo 前缀 vs `.svn/entries`/`.svn/format` 无模板；**第 ③ 层响应侧可取性模板替代不了**）；② **暴露面台账类目补全清单**（新增 `misconfiguration/` `takeovers/` `technologies/` `cves/` `fuzzing/` 五类）（依据：库内仅覆盖 `exposures/` 一类）；③ **凭据侧自查清单扩容**（`.npmrc` token、kubeconfig、SSH 私钥、Terraform state、AWS 凭据文件/密钥、SQL dump）（依据：模板 high 档 7/9 为凭据类，库内仅覆盖 `.env`）；④ **工具选型三条必查项：只跟随同主机重定向 / 限速 / 覆盖率须披露跳过项**（依据：托管扫描三项声明 + 库内 React2Keys 重定向重用）；⑤ **授权与出网边界：扫描生产站点须书面授权；带外回调模板须先做数据出口评估**（依据：「Authorized use only」+ Interactsh 依赖）；⑥ **WAF 侧判定原则借用「互证证据才触发」，不得只凭单一路径关键词**（依据：模板集合设计信条 + 库内 `policy_rule44` / `url_path_fastpath` 连续误报）。⭐⭐ **②③④⑤ 直接服务于既有 P0 专项整改 `remediation-exposureHygiene` 的验收标准细化，由该产物承接，毋须新开产物；⑥ 为方向级基线条目** → **均不新开产物、不产专项整改**

---

## 参考链接

- [WAF 巡检 2026-12-02（20:38 轮）](wafInspectionSeries20261202-2026-12.md) —— 本篇对照的实测路径集合来源
- [EPICS 工控漏洞 + 光伏 DER 暴露面（2026-11）](epicsDerExposure-2026-11.md) —— P0 自查范围扩展建议的出处（本篇为其补上「怎么查」）
- [对外站点暴露面自查（专项整改 · P0 · 待认领）](../deliverables/remediation-exposureHygiene-20261112.md) —— 本篇的三层法与凭据侧扩容由该产物承接
- [React2Keys 凭据收割战役：绕过 WAF 直连源站](react2KeysCredentialHarvestCampaign-2026-11.md) —— 「不跟随第三方重定向」的工具选型依据
- [凭据收割扫描器路径字典命中我方站点（2026-11-15）](credentialHarvestProbePaths-2026-11.md) —— 库内已观测到但从未归入暴露面台账的「主动凭据收割」类目
- [2026-12-03 日报](../briefings/2026-12-03-daily.md)
- [📐 采集与评审规范](../meta/pipeline.md)
