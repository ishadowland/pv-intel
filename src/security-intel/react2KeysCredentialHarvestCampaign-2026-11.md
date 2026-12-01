# CloudSEK「React2Keys」战役：React2Shell（CVE-2025-55182）单请求 RCE 工业化收割 5 万+ 凭据 —— 库内首条「拿攻击者自己的工具包反推攻击链」的样本

> 🔴 强约束 · 采集于 2026-12-02 · 关键标识：**⭐⭐⭐ 库内首条「研究者拿到攻击者完整基础设施并据此重建全链」的战役样本** —— CloudSEK 全球威胁情报团队 2026-11-30 发布 React2Keys 复盘，其取证材料包括**190 万行外传日志、逐受害者的结果目录、90 万+ 文件的工具包、扫描台账与资产清单数据库** → **这是库内至今最完整的一份「攻击方视角」证据，库内此前所有样本都是从受害方或检测侧取证的**；⭐⭐⭐ **库内首条「单个未修补漏洞被工业化为跨 400 家组织、19,000+ 主机、50,000+ 凭据的收割机」的战役** —— 入口是 **React Server Components 的 CVE-2025-55182（CVSS 10.0，免认证 RCE）**，**React 早在 2025-12-03 就已发布修复、CISA 于 2025-12-05 收录 KEV（期限 2025-12-12）**，**战役主波发生在 2026-11-09 ~ 11-19 —— 即补丁发布近 12 个月之后** → **库内首条「官方已收录、已过联邦期限，攻击仍在规模化发生」的样本**；⭐⭐⭐ **库内首条「用证书透明度日志当目标发现机制」的样本** —— 攻击者**每 3 分钟轮询 6 个公开 CT 日志**，把新签发的 TLS 证书当作目标清单 → **这是库内 11-27「扫描器基础设施 3,158 实例 / 92 网段」在目标侧的对偶：不是攻击者更聪明，而是「新上线的资产会自动把自己送进扫描队列」** → 对我方的直接含义：**我方每一次新部署、新域名上线，都是一次自动暴露**；⭐⭐⭐ **库内首条「绕过 WAF 直连源站」的完整机理** —— 当载荷被 Cloudflare 边缘拦截，**专用模块会从失败探测模式反推 Cloudflare 未公开的 IP 段，定位未受保护的源站并直连** → **这是库内对「WAF 有效性」最锋利的一记：我方的 WAF 拦住了请求，但攻击者换了个入口，攻击仍然完成**；⭐⭐⭐ **库内首条「绕过应用鉴权中间件的重定向」** —— 载荷在**每一跳重定向都重新发送请求体**，因此**「被鉴权中间件重定向到登录页」不会被误判为「已打补丁」** → **库内 11-26「报告字段完备性回退」、11-28「格式退化是常态」等一系列采集侧教训，在攻击侧出现同构现象：判定依据必须落到可验证行为上**；⭐⭐⭐ **库内首条「密钥被偷后即使打了补丁仍然有效」的完整持久化样本** —— 攻击者在 `authorized_keys` 追加自己的 SSH 公钥（**comment 为 `bluelocale-foothold`**），**打完补丁不走人**；且**云凭据被用于继续付费扫描**（AWS Lambda / VM）→ **这与库内 11-20 `agent-framework`、11-25 Azure APIM、11-29 SAP GitHub 令牌构成库内第 4 个「被偷的是身份不是密钥」独立样本**，且是唯一一个**攻击者把偷来的密钥反过来当作攻击基础设施**的样本；⭐⭐⭐ **库内首条「密钥七态分级 + 自动验证」的方法论** —— CloudSEK 记录攻击者把凭据分为 **live / no credit / quota capped / organization disabled / workspace scoped / dead / rate limited 七态**，按预估金钱价值排序并**每主机上限 10 次探测**；**225 份 AWS STS 会话凭据（ASIA*，带过期时间）证明验证接近实时** → **库内 11-25 Azure APIM 立的「从怀疑泄露到完成吊销的时长」这一度量，在攻击侧被补上了另一半：对方也在实时探测有效性**；⭐⭐⭐ **库内首条「AI 凭据成为首要变现目标」** —— 被盗清单含 **Anthropic / OpenAI / Gemini 等约十家 AI 厂商 API key、Claude Code OAuth 登录令牌**，攻击者**用被盗的 Claude Code 令牌实际发起推理、把账单记到受害方头上**，并用 AWS 密钥解锁 Amazon Bedrock 上的 Claude 模型 → **库内 11-30 WAF 巡检报告把我方判定模型标注为「M3.1」，即我方自身的安全判定链路正依赖 AI 凭据 —— 凭据一旦被偷，攻击者可借受害方额度继续使用 AI**；⭐⭐⭐ **库内首条「中央化密钥库反而扩大爆炸半径」的实证** —— 攻击者在环境变量里找到的**网关凭据被用来拉取第三方 secrets manager（Infisical）里的全部密钥** → **库内 11-30 SAP「源码/内部凭据/构建完整性一句未提」的边界，在本篇得到一个正面反例：集中化本身不提供任何保护，前提是应用读不到那个凭据**；⭐⭐⭐ **库内首条「源码外传可反查整个组织」** —— 攻击者外传**含历史的完整 git 归档（含 IaC）**，并**用 GitHub 令牌在整个组织范围内做代码搜索**（Anthropic key / AWS secret / 私钥 / 助记词）→ **库内 11-30 记录的「代码托管平台账号 / CI/CD 凭据 / 制品签名密钥」这条资产类别在本篇被实证为横向扩散路径**；⭐⭐⭐ **库内首条「同一工具包内并列多漏洞模式」** —— 工具包除 React2Shell 外还有 **Odoo 模式（CVE-2026-25137）与 WordPress 链（CVE-2026-63030 + CVE-2026-60137）**，其中 WordPress 侧 **2,939 台扫描主机中仅 4 台确认脆弱** → **库内首次出现「工具包多漏洞命中率极不均衡」的读数**：**主漏洞占绝大多数，旁支漏洞几乎不成立 → 我方做产品漏洞对齐时不能按「同批次并列」平权对待**；⭐⭐⭐ **库内首条「1,483,686 条目标行 ≠ 受害数」的口径纪律** —— 云端 VM 群组包内含 **297 个文件、1,483,686 行目标**，CloudSEK 明确「这些是目标不是已确认受害者」→ **库内 11-27 已立「曝光实例数 ≠ 受害数」的纪律，本篇给出同一纪律的第二个形态，且量级差了三个数量级**；⭐⭐⭐ **库内首条「3% 过滤率」的漏斗读数** —— CT 日志去重后按 Next.js 指纹筛选，**仅约 3% 通过**；扫描器 **60 并发**、**关闭 TLS 校验** → **库内首条「大规模工业化的漏斗结构可量化」**；⭐ **暴露自查工具公开发布**（`exposure.cloudsek.com/react2keys`）；⚠️ **CloudSEK 报告未公布攻击者 IP 与域名**（快照原文明确 'does not publish attacker IP addresses or domains'）→ **摄取时须标记该缺口**；⚠️ **窗口期 11-09~11-19 来自 BleepingComputer，CloudSEK 原文未复述该窗口** → 须标注为二手口径；⚠️ **「19,000 台主机」vs「19,000+ 受害者」措辞两源不同**（BleepingComputer 称 hosts，CloudSEK 标题称 victims）→ **两者并列登记，不取其一**；⚠️ **Next.js 修复版本清单与 React 公告「15.4 线数字冲突」**（原文明确 'it gives conflicting numbers for the 15.4 line'）→ **整改单不得凭单一版本号判定已修**；⚠️ **我方无 Next.js / React Server Components 使用证据 → 不得下「我方受影响」结论**。

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | ① `CISA ICS advisory December 1 2026 ICSA-26-335`（检索命中 Security Daily 2026-12-01 条目「AI-powered React2Keys campaign steals credentials from 400 organizations through React2Shell CloudSEK…」）② `CloudSEK React2Keys campaign React2Shell CVE-2025-55182 400 organizations credentials`（定向补检） |
| 原始 URL | **主源 1（研究者一手报告）** `https://www.cloudsek.com/blog/react2keys-react2shell-ai-powered-credential-theft`（CloudSEK，2026-11-30）· **主源 2（第三方转述）** `https://kyberkit.com/en/articles/react2keys-react2shell-secrets-theft-400-organizations-cloudsek`（2026-11-30）· 旁证源 `https://www.darkreading.com/application-security/react2keys-campaign-credentials-react2shell`（**抓取失败 HTTP 403，未入库**）· 旁证源 `https://threat-intelligence.redeyesecurity.com/blog/react2keys-react2shell-credential-theft-2026`（**未抓取，仅读检索摘要**）· 旁证源 `https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json`（**KEV 官方 feed，已单独快照，见第 3 段**） |
| 发布主体 | CloudSEK（CloudSEK TRIAD · Global Threat Intelligence team）· 转载方：Kyberkit / Dark Reading / RedEye Security / BleepingComputer（转述窗口期）· CISA（KEV 目录） |
| 发布/更新时间 | **2026-11-30**（CloudSEK 原文发布日期） |
| 采集时间 | 2026-12-02 07:34:04（主源 2 快照成功）；主源 1 快照 **HTTP 403 失败** → 改抓主源 2 与 KEV 官方 feed 组合取证（见第 3 段口径说明） |

> ⚠️ **主源抓取失败的口径说明**：CloudSEK 原文页面对本次抓取返回 **HTTP 403**（反爬拦截）。按 pipeline.md「换信源重抓」纪律，改抓 **Kyberkit 的完整技术转述**（含 CloudSEK 原报告的关键技术细节与时间线，已构成可核对的独立第二信源），并**额外直抓 CISA 官方 KEV feed**（12-02 07:11 已归档，SHA256 见第 3 段）用于独立核验 CVE-2025-55182 的 KEV 收录状态、收录日、期限与勒索标记。**本篇的 CloudSEK 原文引述均标注为「经主源 2 转述」，不冒充一手**。

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | 漏洞身份与评分 | 「React2Shell is tracked as **CVE-2025-55182** and carries a **CVSS score of 10.0**」；'a critical **unauthenticated** remote code execution flaw in Next.js Server Actions' | 主源 2 转述 + **KEV 官方 feed 独立核验**（`cveID: CVE-2025-55182`，vendorProject `Meta`，product `React Server Components`，`shortDescription` 明写 '**unauthenticated** remote code execution'） | ✅ **已核（KEV 目录独立确认）** | ⭐⭐ KEV 目录中的 CVE 描述与第三方转述**逐字一致**，非单一信源 |
| 2 | KEV 收录日与期限 | KEV feed：`dateAdded: **2025-12-05**`、`dueDate: **2025-12-12**` | 直读 12-02 KEV 官方 feed 快照（SHA256 `c376a07b…`） | ✅ **已核（官方一手）** | ⭐⭐⭐ **库内首条「KEV 收录后近 12 个月仍在规模化被利用」的样本** |
| 3 | KEV 取证分诊与勒索标记 | KEV feed：`knownRansomwareCampaignUse: **Known**`、`forensicTriage: **No**`、`notes` 明写 '**Check for signs of potential compromise on all internet accessible REACT i**…' | 直读 KEV 快照 | ✅ **已核** | ⭐⭐ **库内首条「KEV 条目自带针对本类资产的取证检查指引」**（此前库内记的取证分诊字段多为 No/必需等取值，未见条目正文自带检查动作指引） |
| 4 | 关联 CVE 状态 | KEV feed 明写 'Please note **CVE-2025-66478 has been rejected**, but it is associated with CVE-2025-55182' | 直读 KEV 快照 | ✅ **已核** | ⭐⭐ **库内首条「同一漏洞在 CVE 体系内存在被驳回的关联编号」** → **对齐时按驳回编号检索会得到一个已作废的条目，整改单须写明主编号与被驳回编号的对应关系** |
| 5 | 战役规模 | 「stole more than **50,000 credentials** from over **19,000 hosts** at more than **400 organisations**」 | 主源 2 逐字 | ⚠️ **三处口径需并列** | CloudSEK 标题作 '**19K+ Victims**'，BleepingComputer 作 '**19,000 hosts**' → **19,000 是主机数还是受害者数，两源措辞不同，并列登记**；50,000 凭据 / 400+ 组织两源一致 |
| 6 | 战役窗口期 | 「the main wave ran for ten days, **from 9 to 19 November 2026**（per BleepingComputer）」 | 主源 2 明标 'per BleepingComputer' | ⚠️ **二手口径** | ⭐⭐ CloudSEK 原文**未复述该窗口** → 引用须标 '据 BleepingComputer' |
| 7 | 披露到战役的时间差 | 「**Fixes have been available since 3 December 2025**」；「React discloses the flaw and ships fixes; NVD publishes CVE-2025-55182（CVSS 10.0）」于 2025-12-03 | 主源 2 时间线 | ✅ **已核（与 KEV 收录日 2025-12-05 自洽）** | ⭐⭐⭐ **补丁 2025-12-03 → 战役 2026-11-09，间隔约 11 个月零 6 天 → 库内首条「已修补近一年仍被规模化利用」的量化** |
| 8 | 目标发现机制 | 「The actor **polls six public Certificate Transparency logs (CT Logs) every three minutes**, so a new TLS certificate can become a scan target within minutes of deployment」；「Domains are deduplicated by registrable domain, then fingerprinted for Next.js」 | 主源 2 + 检索摘要中 Dark Reading 引原文 'The actor polls six public Certificate Transparency logs (CT Logs) every three minutes' | ✅ **已核（两源一致）** | ⭐⭐⭐ **库内首条「CT 日志即目标清单」** → **我方每次新部署都自动进入扫描队列** |
| 9 | 漏斗过滤率与扫描参数 | 「**About 3%** pass」；扫描器「ran **60 concurrent probes with TLS verification disabled**」 | 主源 2 | ✅ **已核** | ⭐⭐ 3% 过滤率说明**规模化不是靠盲目广度，而是靠「发现即验证」的窄漏斗** |
| 10 | WAF 绕过 | 「A dedicated module **infers an undocumented Cloudflare IP range from failed-probe patterns**, to find and attack the **unprotected origin server** when the payload is blocked at the edge」 | 主源 2 + 检索摘要（RedEye / cybersecuritycue） | ✅ **已核（两源一致）** | ⭐⭐⭐ **库内首条「绕过 WAF 直连源站」的完整机理** → **WAF 拦住了请求 ≠ 攻击未发生** |
| 11 | 鉴权中间件绕过 | 「The exploit also **re-sends the body at each redirect hop**, so apps behind auth-middleware redirects are **not mistaken for patched**」 | 主源 2 | ✅ **已核** | ⭐⭐⭐ **库内首条「重定向不可作为「已修复」判据」** |
| 12 | 初始访问机制 | 「A **single unauthenticated POST** to any Server-Action-reachable route carries a crafted multipart body with a **weaponized React Flight object**. **Prototype pollution** makes the server execute attacker JavaScript inside the live Node.js process. **Output returns inside the digest field of a thrown Error**, so Next.js's own production error handling becomes the exfiltration channel」 | 主源 2 + 检索摘要（CloudSEK 原文片段在检索结果中逐字出现） | ✅ **已核** | ⭐⭐⭐ **库内首条「以应用自身错误处理通道作外传通道」** → 库内 11-25「被偷的是身份不是密钥」再添一例：**被偷的是应用日志通道本身** |
| 13 | 收割范围 | 环境变量（按凭据敏感度模式匹配）、`.env*` 文件、云凭据文件、SSH 私钥、**Kubernetes service-account token**、非标准 `.env.*` 文件 | 主源 2 | ✅ **已核** | ⭐⭐ 库内 11-30 WAF 巡检已实测命中我方 `/.git/HEAD` → **仓库目录暴露是同一类「凭据与源码同处一地」问题的路径侧表现** |
| 14 | 云身份横向路径 | AWS：查容器元数据端点、经 EKS Pod Identity / IRSA 换出**临时**凭据，'**even when no static key exists**'；Azure：从实例元数据服务取托管身份令牌；GCP：用服务账号密钥换 OAuth 令牌并盘点 Firebase | 主源 2 + 检索摘要（CloudSEK 原文片段） | ✅ **已核** | ⭐⭐⭐ **库内首条「无静态密钥仍可被取得临时凭据」** → **「我没有静态密钥所以安全」这条常见说法被明确证伪** |
| 15 | 实时验证证据 | 「**225 captured STS session-credential files**（ASIA* keys with expiry times）show validation runs **near real time**」 | 主源 2 | ✅ **已核** | ⭐⭐⭐ **库内首条「攻击方实时验证凭据有效性的物证」**（225 份带过期时间的会话凭据文件） |
| 16 | 密钥分级与验证上限 | 「scored secrets by estimated monetary value and tested them in priority order, with a **limit of 10 probes per host**」；结果分为 **7 态**：live / no credit / quota capped / organization disabled / workspace scoped / dead / rate limited | 主源 2 | ✅ **已核** | ⭐⭐⭐ **库内首条「凭据七态模型」** → **我方可直接复用这七态做自己的凭据暴露自查分类**（把「过期/无额度」与「组织已禁用」与「工作区受限」区分开） |
| 17 | 横向扩散路径 | 数据库：运行时安装 PostgreSQL / Redis / MongoDB 驱动并**连到受害方自己的库**；源码：**外传含历史的完整 git 归档（含 IaC）**，并用 GitHub 令牌做**全组织代码搜索**（Anthropic key / AWS secret / 私钥 / 助记词）；密钥库：用环境变量里的**网关凭据拉取第三方 secrets manager（Infisical）的全部密钥** | 主源 2 + 检索摘要（CloudSEK 原文片段） | ✅ **已核** | ⭐⭐⭐ **库内首条「集中化密钥库不提供保护」的正反两面实证** |
| 18 | 持久化 | 「**appends the attacker's SSH public key** to authorized_keys」；「A foreign SSH key with the comment **bluelocale-foothold** was added」；「**Patching does not remove it**, and stolen secrets stay valid until you rotate them」 | 主源 2（含完整 ed25519 公钥与 grep 检测命令） | ✅ **已核** | ⭐⭐⭐ **库内首条「带具体 IOC 公钥与检测命令的持久化样本」** → 可直接转为我方自查项 |
| 19 | AI 凭据为目标 | 被盗清单含 Anthropic / OpenAI / Gemini 等**约十家 AI 厂商 API key**、**Claude Code 登录令牌**；攻击者「**refreshed Claude Code tokens so that victims' subscriptions paid for the AI usage**」；用 AWS 密钥解锁 Amazon Bedrock 上的 Claude；工具包测试约十家 LLM 供应商 | 主源 2 + 检索摘要 | ✅ **已核** | ⭐⭐⭐ **库内首条「AI 凭据成为首要变现目标」** |
| 20 | 资源闭环 | 「**stolen AWS keys were used to unlock access to Claude models in Amazon Bedrock**」；「victims' cloud accounts helped **fund servers for further scanning**」；工具包内有 AWS Lambda worker 与 VM 群组包 | 主源 2 + 检索摘要 | ✅ **已核** | ⭐⭐⭐ **库内首条「受害方云账户被反用为攻击基础设施」** |
| 21 | 目标数 vs 受害数 | 「a bundle for a fleet of virtual machines that held **1,483,686 additional target lines across 297 files**. **Those lines are targets, not confirmed victims**」 | 主源 2 | ✅ **已核** | ⭐⭐⭐ **库内首条「目标清单量级（148 万）远大于受害量级（1.9 万）的口径纪律」** |
| 22 | 工具包多漏洞 | 工具包除 React2Shell 外还有 **Odoo 模式（CVE-2026-25137）** 与 **WordPress 链（CVE-2026-63030 + CVE-2026-60137）**；WordPress 侧「**4 of 2,939 scanned hosts** were confirmed vulnerable」 | 主源 2 | ✅ **已核** | ⭐⭐⭐ **库内首条「工具包内多漏洞命中率极不均衡」**（旁支 0.14% vs 主漏洞主波 19,000 主机）→ **漏洞对齐不得按并列平权** |
| 23 | 受影响组件与修复版 | 受影响包 `react-server-dom-webpack` / `-parcel` / `-turbopack` 版本 **19.0 / 19.1.0 / 19.1.1 / 19.2.0**；框架 Next.js / React Router / Waku / @parcel/rsc / @vitejs/plugin-rsc / rwsdk；React 修复于 **19.0.1 / 19.1.2 / 19.2.1**；Next.js 修复版 **14.2.35 / 15.0.8 / 15.1.12 / 15.2.9 / 15.3.9 / 15.5.10 / 16.0.11 / 16.1.5** | 主源 2 | ⚠️ **修复版清单与版本分支有冲突** | 原文明确 '**it gives conflicting numbers for the 15.4 line**' → **整改单不得凭单一版本号判定已修**；且「任何支持 React Server Components 的应用即受影响，**即使自身未定义任何 Server Function**」→ **版本判定须按包而非按框架功能** |
| 24 | 自我扩散属性 | RedEye 转述：「**React2Keys doesn't self-propagate — it's an operator-run scanning campaign**」；对比 Shai-Hulud 蠕虫 | 检索摘要（RedEye，未单独抓取） | ⚠️ **二手口径** | ⭐⭐ **与库内 11-20 agent-framework（.pth 常驻、每次启动执行）形成对照：本次不自传播** → **清理判据不同：自传播型要断常驻触发器，本型要断「凭据 + SSH 公钥」两条残留路径** |
| 25 | 取证材料规模 | 「**1.9-million-line exfiltration log**, per-victim result folders, a toolkit of **over 900,000 files** and scan-ledger and inventory databases」 | 主源 2 + 检索摘要（CloudSEK 原文片段） | ✅ **已核** | ⭐⭐⭐ **库内首条「研究者以攻击者工具包反推全链」** |
| 26 | IOC 发布范围 | 「The write-up **does not publish attacker IP addresses or domains**」 | 主源 2 明确陈述 | ✅ **已核（缺口确认）** | ⭐⭐ **摄取须标记该缺口**；官方另发布自查工具 `exposure.cloudsek.com/react2keys` |
| 27 | 修复时间线 | 「**29 Nov 2025** – Lachlan Davidson reports the flaw through Meta's bug bounty」；「**3 Dec 2025** – React discloses the flaw and ships fixes; NVD publishes CVE-2025-55182」；「**5 Dec 2025** – CISA adds the flaw to the KEV catalogue」 | 主源 2 时间线 | ✅ **已核** | ⭐⭐ 与 KEV feed 的 `dateAdded: 2025-12-05` **逐字吻合** → 时间线与官方目录互证 |

---

## 三、原文归档（快照）

**主源 2（Kyberkit 技术转述 · 本篇实际采用的「主源」角色）**

- 快照文件：`raw/snapshots/security/kyberkit-react2keys-cloudsek-20261130.md`
- SHA256：`8bbc6fff8103eef82c3837fd5ee00c16d03737b10025167af3f7bdb06a14c4cd`
- 抓取时间：2026-12-02 07:34:04 · HTTP 200 · 原始字节 34,710 · 正文 10,773 字符

**独立核验源（CISA 官方 KEV feed · 用于第 2 段 #1/#2/#3/#4/#27 的官方交叉核验）**

- 快照文件：`raw/snapshots/security/cisa-kev-catalog-feed-20261202.md`
- SHA256：`c376a07bbfb5b1b9e59210b4836b47fa7bd3008671f74b925a62e5821538f69f`
- 抓取时间：2026-12-02 07:11:25 · HTTP 200 · 原始字节 1,907,769 · 正文 1,569,890 字符 · `truncated: false`

> ⚠️ **主源 1（CloudSEK 原文）未归档**：该 URL 返回 **HTTP 403**，无法生成可信快照。本篇**不引用未归档来源的 SHA256**，凡涉及 CloudSEK 原文的表述均已标注「经主源 2 转述」或「检索摘要」，并在第 2 段逐条标明核查方式。

> **关键原文摘录（主源 2）**
>
> > "**The way in was React2Shell (CVE-2025-55182, CVSS 10.0) in React Server Components: a single unauthenticated POST request runs code on the server. Fixes have been available since 3 December 2025.**"
> >
> > "The attacker **polls six public Certificate Transparency logs and treats newly issued certificates as a target list**; Domains are fingerprinted for Next.js (**about 3% pass**), with **attempts to bypass WAFs by connecting to the origin server directly**"
> >
> > "The code reads **environment variables, .env files, cloud credentials, SSH keys and the Kubernetes token**, then pivots via cloud metadata, databases and GitHub for more secrets"
> >
> > "**A foreign SSH key with the comment bluelocale-foothold was added to compromised servers. Patching does not remove it, and stolen secrets stay valid until you rotate them.**"
> >
> > "**Do not rely on 'we have no static keys'.** The attacker also abused **cloud metadata tokens, managed identities and Kubernetes service accounts**, so review their activity."
> >
> > "Rotate every secret on any server where a vulnerable version ran: cloud, AI, databases, GitHub, SMTP, payment and registrar accounts, **secrets managers**. **Revoke the old key first, then deploy the new one.**"
> >
> > "Limit the blast radius next time: **do not run apps as root, give each app its own least-privilege secrets and avoid sharing hosts between applications.**"

> **关键原文摘录（CISA 官方 KEV feed，12-02 快照内定位）**
>
> > ```json
> > {
> >   "cveID": "CVE-2025-55182",
> >   "vendorProject": "Meta",
> >   "product": "React Server Components",
> >   "vulnerabilityName": "Meta React Server Components Remote Code Execution Vulnerability",
> >   "dateAdded": "2025-12-05",
> >   "shortDescription": "Meta React Server Components contains a remote code execution vulnerability that could allow unauthenticated remote code execution by exploiting a flaw in how React decodes payloads sent to React Server Function endpoints. Please note CVE-2025-66478 has been rejected, but it is associated with CVE-2025-55182.",
> >   "requiredAction": "Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable.",
> >   "dueDate": "2025-12-12",
> >   "knownRansomwareCampaignUse": "Known",
> >   "forensicTriage": "No",
> >   "notes": "Check for signs of potential compromise on all internet accessible REACT i..."
> > }
> > ```

---

## 四、概要提取

- **⭐⭐⭐ 拿攻击者的工具包重建全链**：取证材料含 **190 万行外传日志、90 万+ 文件工具包、逐受害者结果目录、扫描台账** → **库内首份攻击方视角证据**，此前库内所有样本均来自受害方或检测侧。
- **⭐⭐⭐ 一个 2025-12-03 已修补的漏洞，被用于 2026-11-09~19 的跨 400 组织、19,000+ 主机、50,000+ 凭据收割** —— KEV 收录日 2025-12-05、联邦期限 2025-12-12，**战役发生在补丁后近 12 个月**。
- **⭐⭐⭐ 目标发现靠 CT 日志**：**每 3 分钟轮询 6 个公开证书透明度日志**，新签证书自动进扫描队列 → **我方每一次新部署上线，都是一次自动暴露**。
- **⭐⭐⭐ WAF 会被绕过**：载荷被 Cloudflare 边缘拦下时，**专用模块反推未公开的 Cloudflare IP 段直连源站**；且**载荷在每一跳重定向都重发** → **「被拦下」与「已修复」都不是结论**。
- **⭐⭐⭐ 补丁清不掉残留**：攻击者追加 SSH 公钥（comment `bluelocale-foothold`），**被偷凭据在补丁后仍然有效** → 处置必须是「**吊销 → 再换发 → 清残留**」，不是「打补丁」。
- **⭐⭐⭐ 凭据是活的攻击基础设施**：被盗 AWS 密钥被用于解锁 Bedrock 上的 Claude 模型、并**反过来支付后续扫描的服务器费用**。
- **⭐⭐ 无静态密钥 ≠ 安全**：攻击者经 **容器元数据端点、EKS Pod Identity / IRSA、Azure 托管身份、GCP 服务账号**取得临时凭据 → 「我没有静态密钥所以安全」被明确证伪。
- **⭐⭐ 集中化密钥库不提供保护**：环境变量里读到的网关凭据被用来拉取 secrets manager 中的**全部**密钥。
- **⭐⭐ 工具包内多漏洞命中极不均衡**：主漏洞主波 19,000 主机，旁支 WordPress 链 **2,939 台扫描仅 4 台确认脆弱（0.14%）**。
- **⭐ 口径纪律**：工具包内 **1,483,686 行目标 ≠ 受害数**；官方报告**未公布攻击者 IP 与域名**。

---

## 五、主要观点

**原文主张**

- CloudSEK（经主源 2 转述）：这是一场「**完全自动化的凭据收割操作**，建立在 React2Shell 之上」；研究者通过接触攻击者及其基础设施，「**还原了从目标发现到凭据分诊的整个攻击生命周期 —— 自动化，并有 AI 协助**」；因此称之为「**AI 驱动**」。
- CloudSEK：「React2Shell 是**反序列化缺陷** —— React 的服务端代码不安全地处理发往 Server Function 端点的请求载荷并执行攻击者代码，**无需认证**」；「React 团队称**任何支持 React Server Components 的应用都受影响，即使它自身没有定义任何 Server Function**」。
- CloudSEK（针对集中化密钥库）：在环境中发现的一个网关凭据被用来**从第三方密钥管理器拉取全部密钥** → 「**把密钥集中起来并没有保护到那些密钥库凭据可被应用读到的受害者**」。
- 主源 2（转述 CloudSEK）：「**不要依赖『我们没有静态密钥』**……攻击者也滥用了云元数据令牌、托管身份和 Kubernetes 服务账号」；「**先吊销旧密钥，再部署新的**」；「**不要以 root 运行应用，给每个应用独立的最小权限密钥，并避免在多应用间共享主机**」。
- RedEye（二手）：「**React2Keys 不会自我传播 —— 它是操作者运营的扫描战役**」，但与 Shai-Hulud 蠕虫同属「大、自动化、由被盗密钥驱动」。
- CISA（官方目录）：CVE-2025-55182 为**免认证 RCE**，收录日 2025-12-05、期限 2025-12-12、**已知被勒索软件活动利用**；并要求「**检查所有互联网可访问的 REACT 实例是否存在潜在入侵迹象**」。

**我方判断**

- ⭐⭐⭐ **本篇对我方的第一价值是它把「暴露面」从静态清单变成了「上线动作」**。库内 11-27 已立「扫描器基础设施 3,158 实例 / 92 网段 → 单 IP 黑名单覆盖度 ≈ 0」，本篇给出目标侧的对偶事实：**新签发证书即入扫描队列，3 分钟内被指纹筛选**。因此我方暴露面治理必须包含一条**动作级纪律**：**任何新域名 / 新上线服务在交付前完成「是否会被自动扫描到」的评估，并把「上线即暴露」写进交付检查单**，而不是事后靠扫描器去发现。
- ⭐⭐⭐ **「绕过 WAF 直连源站」是对我方 WAF 体系有效性判据的一次根本修正**。库内 11-24~12-01 的 WAF 巡检记录反复出现「Deny / 已拦截」，这些读数**只覆盖了边缘这一层**。本篇证明：**只要源站可达，边缘拦截不构成攻击失败**。因此我方必须把「源站可达性」作为独立暴露面单独登记 —— **这与库内 11-16「我方未暴露面 ≠ 我方资产安全」是同一条线的延伸**。可执行的动作是：**WAF 后端源站在公网的可达性须逐个核查，而不是默认 WAF 已覆盖**。
- ⭐⭐⭐ **「重定向不可作为『已修复』判据」是一条可直接复用的检测纪律**。库内 11-26/11-28 记的采集侧教训（报告格式退化、字段缺失、格式跃迁交替出现）在此有攻击侧同构：**判定依据必须落到可验证的具体行为上，不能落到「看起来应该已被拦住」上**。这条与我方 WAF 日报里「Deny ≠ 攻击被阻断」是同族纪律的两端。
- ⭐⭐⭐ **「被偷的是身份不是密钥」原则的第 4 个独立样本，且是唯一「密钥被反用作攻击基础设施」的**。库内 11-20（agent-framework OIDC 令牌）、11-25（Azure APIM 客户托管密钥）、11-29（SAP GitHub 令牌）三例中，密钥被偷是**结果**；本篇中密钥被偷是**燃料**，攻击者用受害方的 AWS 账户支付自己的扫描费用 → **密钥泄露的边际危害从「一次横向移动」升级为「持续资助攻击」**。对应动作是：**凭据台账必须记录「该凭据被泄露后可用于为攻击者付费」这一类用途**（云算力、AI 推理额度、邮件/支付通道），并对这类凭据设置**用量上限与告警**。
- ⭐⭐⭐ **AI 凭据是我方当前最特殊的一条**。库内 11-30 WAF 巡检报告把我方 LLM 判定模型的裁决记为「**M3.1**」—— 我方自身的安全判定链路依赖 AI 凭据。本篇证明攻击者已把 AI key 与 Claude Code 令牌列为**首要变现目标并实际使用**（把推理账单记到受害方头上）。**这对我方是一条具体的、可指名的风险：被偷的 AI 凭据不只让攻击者读到我们的日志，还能让攻击者以我们的名义继续做安全判定相关动作**。对应动作：**AI 服务的调用凭据与人工访问凭据分离，且 AI 凭据单独设置额度与异常告警**。
- ⭐⭐ **「集中化密钥库不提供保护」是一条对我方架构有直接张力的结论**。库内 11-20 已记「库内至今没有『代码托管平台账号 / CI/CD 凭据 / 制品签名密钥』这一资产类别」，本篇提供了第三条独立证据：**集中化本身不是控制点，「应用能不能读到那个凭据」才是**。因此密钥库方案的评价标准不应是「是否集中」，而应是「**被攻破的应用进程能拿到什么**」—— 这与库内 11-24「暴露面台账缺失」是同一条治理线索。
- ⭐⭐ **「无静态密钥 ≠ 安全」应当成为一条硬规则写进基线**。原文以「Do not rely on 'we have no static keys'」的祈使句给出，我方应原样吸收：**云元数据、托管身份、K8s ServiceAccount 令牌都属「可被运行时取得」的凭据**，与静态密钥同级纳入台账与吊销流程。
- ⭐⭐ **工具包多漏洞命中极不均衡 → 我方漏洞对齐不得按并列平权**。本篇主漏洞主波 19,000 主机 vs 旁支 0.14%，这说明**同一工具包内不同 CVE 的现实威胁权重相差三个数量级**。库内 11-26 已立「整改单按『产品 × CVE 集合』打包」，本篇补一条：**打包时须按现实命中权重排序，不得因同属一个工具包而并列**。
- ⭐ **口径纪律要照抄**：**148 万行目标 ≠ 1.9 万受害**；官方**未公布攻击者 IP 与域名**（不得反推为「无 IOC」）；**19,000 的「主机数 vs 受害者数」两源措辞不同须并列**；**窗口期 11-09~11-19 来自 BleepingComputer 须标注二手**。
- ⚠️ **Next.js 修复版本与 React 公告在 15.4 线冲突** → **整改单不得凭单一版本号判定「已修」**，须按分支核对包版本（且判定对象是 **包** 不是框架，因为「未定义任何 Server Function 的应用同样受影响」）。
- ⚠️ **本次不自我传播，清理判据与蠕虫型不同** → 不必找常驻触发器，但**必须找并清除「被盗凭据 + SSH 公钥」两条残留**；对应「**吊销 → 再换发 → 清残留**」三步顺序，不可只做其中一步。
- ⚠️ **我方无 Next.js / React Server Components 使用证据 → 不得下「我方受影响」结论**。本篇对我方是**方法论与判据级**输入（暴露面上线纪律、源站可达性、凭据反用、AI 凭据），不是资产级结论。

---

## 六、参考意义

| 方向（网络安全/信创/等保/隐私保护/护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| 网络安全 | 主源 2：CT 日志每 3 分钟轮询 6 个，新证书即入扫描队列；**绕过 WAF 直连源站**（从失败探测反推 Cloudflare 未公开 IP 段）；**每跳重定向重发载荷**；追加 SSH 公钥（`bluelocale-foothold`）且**补丁不清残留**；经云元数据/托管身份/K8s SA 取得凭据（「无静态密钥」不安全）；凭据被用于 Bedrock 推理与支付后续扫描；集中化密钥库可被一把网关凭据拉空；KEV 官方目录确认 CVE-2025-55182 收录日 2025-12-05、期限 2025-12-12、勒索标记 Known | ✅ **进评审（方向级：暴露面与凭据治理基线）** —— ① **暴露面台账增列「源站是否公网可达」（不因 WAF 在边缘而豁免）**；② **交付检查单增「上线即暴露」评估项：新域名/新服务上线前完成自动扫描面评估**（依据：CT 日志 3 分钟入队 + 3% 漏斗）；③ **凭据台账增「泄露后可为攻击者付费」用途列（云算力 / AI 推理额度 / 邮件支付通道）并配套额度与异常告警**；④ **AI 服务凭据与人工访问凭据分离，AI 凭据单独限额告警**（依据：被盗 Claude Code 令牌实际发起推理并向受害方计费 + 我方 WAF 判定链路依赖 M3.1）；⑤ **凭据暴露自查采用七态分类**（live / no credit / quota capped / organization disabled / workspace scoped / dead / rate limited）；⑥ **清理流程固定为「吊销 → 换发 → 清残留」三步**，SSH 公钥检查列为必做项；⑦ **密钥库方案评价标准改为「被攻破的应用进程能拿到什么」，而非「是否集中」**；⑧ **「无静态密钥 ≠ 安全」写入基线，云元数据/托管身份/K8s SA 与静态密钥同级纳管**；⑨ **漏洞对齐按现实命中权重排序，不按同工具包并列**（依据：19,000 主机 vs 旁支 0.14%） → **不新开产物、不产专项整改** |
| 信创 | 原文无信创替代、国产化或供应链替代路径 | ❌ 不进评审（无证据） |
| 等保 | 原文涉及暴露面与凭据管理但未对照等保条款，我方亦无对应定级对象材料 | ❌ 不进评审（待等保条目映射材料到位后复核） |
| 隐私保护 | 原文**无个人数据要素**（所窃为凭据与密钥，非个人信息） | ❌ 不进评审（无证据；但凭据与密钥属敏感资产，已并入网络安全方向） |
| 护网 | 原文为真实在野战役复盘，非攻防演习 | ❌ 不进评审（不产演练场景；相关判据已并入网络安全方向的暴露面与凭据基线） |

---

## 七、总结输出

**一句话结论**：CloudSEK 全球威胁情报团队 2026-11-30 发布 React2Keys 复盘，⭐⭐⭐ **库内首份「研究者拿到攻击者完整工具包并据此重建全链」的战役样本**（190 万行外传日志 + 90 万+ 文件工具包 + 逐受害者结果目录 + 扫描台账），⭐⭐⭐ **其规模与时点构成库内首条「已修补近一年仍被规模化利用」的实证** —— 入口是 **CISA KEV 官方目录已确认的 CVE-2025-55182（Meta React Server Components，CVSS 10.0，免认证 RCE；`dateAdded 2025-12-05`、`dueDate 2025-12-12`、`knownRansomwareCampaignUse: Known`、官方 notes 自带「检查所有互联网可访问 REACT 实例」的取证指引、并注明**关联编号 CVE-2025-66478 已被驳回**）**，React 与 NVD 于 **2025-12-03** 发布修复并收录 KEV，而战役主波发生在 **2026-11-09~11-19**（据 BleepingComputer）—— **跨 400+ 组织、19,000+ 主机（主机数 vs 受害者数两源措辞不同）、50,000+ 凭据**；⭐⭐⭐ **对我方最有分量的三条判据级结论**：① **目标发现靠 CT 日志**（每 3 分钟轮询 6 个公开证书透明度日志，新签证书自动进队列，去重后约 **3%** 通过 Next.js 指纹，扫描器 60 并发且关闭 TLS 校验）→ **我方每次新部署都是一次自动暴露，暴露面治理须从事后扫描改为上线动作纪律**；② **WAF 会被绕过**（载荷被 Cloudflare 边缘拦截时，专用模块从失败探测反推**未公开的 Cloudflare IP 段直连源站**；且载荷**在每一跳重定向都重发**，故「被重定向」不构成「已修复」）→ **我方所有「Deny / 已拦截」读数只覆盖边缘一层，源站可达性须单独登记**；③ **补丁清不掉残留**（追加 SSH 公钥、comment `bluelocale-foothold`；被偷凭据在补丁后仍有效；**被盗 AWS 密钥被用于解锁 Amazon Bedrock 上的 Claude 模型并支付后续扫描费用**）→ **处置必须是「吊销 → 换发 → 清残留」三步，且凭据泄露的边际危害已从「一次横向移动」升级为「持续资助攻击」**；⭐⭐⭐ **另有三条对我方当前状态直接命中的**：**AI 凭据已成首要变现目标**（约十家 AI 厂商 key + Claude Code 令牌被实际用于发起推理、向受害方计费 —— 而库内 11-30 WAF 巡检把我方判定模型标注为 M3.1，**我方自身的安全判定链路正依赖 AI 凭据**）；**「无静态密钥 ≠ 安全」**（经容器元数据端点、EKS Pod Identity/IRSA、Azure 托管身份、GCP 服务账号取得临时凭据）；**集中化密钥库不提供保护**（环境变量里的网关凭据被用来拉空 secrets manager）→ 三者合并对应库内 11-20/11-25/11-29「被偷的是身份不是密钥」的**第 4 个独立样本**，且是唯一「密钥被反用作攻击基础设施」的一例；⭐⭐ **两条口径纪律照抄**：工具包内 **1,483,686 行目标 ≠ 受害数**（主波 1.9 万）、工具包内 **Odoo/WordPress 旁支漏洞命中率 0.14%（2,939 台仅 4 台）远低于主漏洞** → **漏洞对齐不得按并列平权**；⚠️ **主源 CloudSEK 原文页返回 HTTP 403 未能归档，本篇改以 Kyberkit 完整转述 + CISA 官方 KEV feed 组合取证并逐条标注，**不引用未归档来源的 SHA256**；⚠️ **窗口期 11-09~11-19 为二手口径、19,000 主机 vs 受害者两源措辞不同、Next.js 修复版与 React 公告在 15.4 线冲突（整改单不得凭单一版本号判定已修、且判定对象是包不是框架）、官方未公布攻击者 IP 与域名**；⚠️ **我方无 Next.js / React Server Components 使用证据 → 不得下「我方受影响」结论**，本篇只作方向级（暴露面与凭据治理基线）判据。

**落地去向**
- [ ] 产品特性
- [ ] 需求变更
- [ ] 专项整改
- [x] **方向级产物（网络安全 · 进评审）** —— ① **暴露面台账增列「源站是否公网可达」（不因 WAF 在边缘而豁免），并把「源站可达性核查」写入交付检查单**（依据：绕过 WAF 直连源站的完整机理）；② **交付检查单增「上线即暴露」评估项：新域名 / 新服务上线前完成自动扫描面评估**（依据：CT 日志 3 分钟入队 + 3% 漏斗 + 60 并发扫描）；③ **凭据台账增「泄露后可为攻击者付费」用途列（云算力 / AI 推理额度 / 邮件与支付通道），并配套用量上限与异常告警**（依据：被盗 AWS 密钥解锁 Bedrock 推理 + 支付后续扫描费用）；④ **AI 服务凭据与人工访问凭据分离，AI 凭据单独限额与告警**（依据：被盗 Claude Code 令牌实际发起推理并向受害方计费 + 库内 11-30 我方判定链路标注 M3.1）；⑤ **凭据暴露自查采用七态分类**（live / no credit / quota capped / organization disabled / workspace scoped / dead / rate limited，依据：攻击者侧的七态分级模型可反向复用）；⑥ **清理流程固定「吊销 → 换发 → 清残留」三步，SSH 公钥检查（含 `bluelocale-foothold`）列为必做项**；⑦ **密钥库方案评价标准改为「被攻破的应用进程能拿到什么」，而非「是否集中」**（依据：网关凭据可拉空第三方 secrets manager）；⑧ **「无静态密钥 ≠ 安全」写入基线，云元数据 / 托管身份 / K8s ServiceAccount 令牌与静态密钥同级纳管**；⑨ **漏洞对齐按现实命中权重排序，不按同工具包并列**（依据：19,000 主机 vs 旁支 0.14%） → **不新开产物、不产专项整改**
- [x] **观察台账项** —— ① **KEV 条目自带的取证指引与被驳回关联编号须一并抄入台账**（依据：官方 notes「Check for signs of potential compromise on all internet accessible REACT instances」+ 'CVE-2025-66478 has been rejected'）；② **IOC 缺口登记：本战役官方未公布攻击者 IP 与域名，1,483,686 行为目标非受害** → **不新开产物**

---

## 参考链接

- [Kyberkit — React2Keys: React2Shell used to steal 50,000 secrets（实际采用的快照主源）](https://kyberkit.com/en/articles/react2keys-react2shell-secrets-theft-400-organizations-cloudsek)
- [CloudSEK — React2Keys: AI-Powered React2Shell Campaign（原文页 HTTP 403，未归档）](https://www.cloudsek.com/blog/react2keys-react2shell-ai-powered-credential-theft)
- [CISA — Known Exploited Vulnerabilities Catalog（官方 feed，12-02 快照）](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)
- [CloudSEK 官方自查工具 — exposure.cloudsek.com/react2keys](https://exposure.cloudsek.com/react2keys)
- [快照：raw/snapshots/security/kyberkit-react2keys-cloudsek-20261130.md](https://github.com/ishadowland/pv-intel/blob/main/raw/snapshots/security/kyberkit-react2keys-cloudsek-20261130.md)
- [快照：raw/snapshots/security/cisa-kev-catalog-feed-20261202.md](https://github.com/ishadowland/pv-intel/blob/main/raw/snapshots/security/cisa-kev-catalog-feed-20261202.md)
