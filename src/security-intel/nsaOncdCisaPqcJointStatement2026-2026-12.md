# NSA / ONCD / CISA 后量子密码迁移三件套（12-02 同日双文档）—— 库内首条「密码学迁移」国家级文件，且是库内首条「AI 出现在密码学基础侧」的情报

> 🟡 有影响 · 采集于 2026-12-04 · 关键标识：**⭐⭐⭐ 库内首条「后量子密码（PQC）迁移」国家级文件** —— 2026-12-02 同日发布两份官方文档：① **NSA 咨询通告 PP-26-4956《Immediate Actions to Push Toward Post-Quantum》**（Version 1.0，2026 年 12 月，七页，**六项行动、无新期限**）+ NSA 新闻稿；② **ONCD + NSA + CISA 联合声明《Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities》**（CISA News 12-02 列为 Press Release）→ **库内首份「同一威胁由两个国家级机构同日给出不同口径」的密码学样本**（联合声明说「**do not present an immediate and widespread threat**」，NSA 通告说「**immediately accelerate**」）；⭐⭐⭐ **库内首条「AI 首次出现在密码学基础侧」** —— 触发原因是「**美国前沿 AI 公司向政府披露了影响在用密码学安全的发现**」，而两天前 Anthropic 发布了 **4 篇格密码学论文 + Lean 4 形式化证明**（2026-11-30），CIRG 与 Cloudflare 均判定其「渐近且对 ML-KEM / ML-DSA 参数不现实」→ **库内此前 AI 证据全在「攻击工具」与「漏洞发现」两侧，本条是 AI 触及密码学数学基础**；⭐⭐⭐ **库内首条「六项行动按覆盖面排序」的完整可执行清单** —— **① 密码学资产盘点 → ② TLS 1.3 + RFC 10024 混合密钥交换 → ③ 建 PQC CA 与信任根 → ④ 换发证书/PKI/代码签名（含固件重签）→ ⑤ 升级软件与固件 → ⑥ 隔离不可升级系统并加残余弱密码检测**；⭐⭐⭐ **库内首条「标准存在但官方明确不批准」** —— **SLH-DSA（FIPS 205）不是 CNSA 2.0 的一部分，且「not approved for any use in NSS」**，而 CNSA 2.0 明确只含 **ML-KEM-1024 / ML-DSA-87 / AES-256 / SHA-384或512 / LMS 与 XMSS**（后者仅限固件与软件签名）；⭐⭐⭐ **库内首条「固件签名被国家级文件点名」的样本** —— 行动 4 要求「**Re-sign software, firmware, and update packages**」、行动 5 要求装厂商包以便「recognize future updates signed with the new certificates」→ **与库内 12-03 EDK II（PXEcute，绕过 Secure Boot）与 usb2shell（物理接入即 root）两篇直接咬合：固件验签从「版本问题」升级为「密码学资产问题」**；⭐⭐ **库内首条「180 天内的强制汇报节点」** —— EO 14412 要求 NSS 运营方在命令后 **180 天内（2026-12-19）**向总统报告迁移状态、其后每年一次；⭐⭐ **两个并行时间线** —— EO 14412：HVAs 与高影响系统 **2030-12-31 密钥交换 / 2031-12-31 数字签名**；英国 NCSC 同日回应：最高优先级动作 **2031-01-01**；⚠️ **PP-26-4956 的约束对象是美国国家安全系统（NSS），对我方无强制力**；⚠️ **官方 NSA 新闻稿页本次 HTTP 403 不可达 → 本篇全部官方字段来自三个第三方对官方文件的逐字转录**

---

## 一、信源核实

| 项 | 值 |
|---|---|
| 来源请求 | ① `NSA advisory December 2 2026 post-quantum cryptography six actions joint statement CISA ONCD`（web_search）<br>② `CISA KEV catalog December 3 2026 known exploited vulnerabilities added`（web_search，用于确认 CISA 同日另一份文件存在）<br>③ `CISA ICSA advisory December 3 2026 industrial control systems advisory`（web_search，用于排除同批次 ICS 通告） |
| 原始 URL（辅 1 · 官方文件结构化转录） | https://www.cybersecuritydatabase.org/en/documents/us-nsa-immediate-actions-post-quantum-2026 （Cybersecurity Database，记录 PP-26-4956 的官方标题、文号、in force 日期、适用范围与六项行动，并给出 NSA 官方 URL 与 BibTeX 引用） |
| 原始 URL（辅 2 · 六项行动逐条转录） | https://www.exein.io/blog/nsa-post-quantum-cryptography-firmware （Exein，2026-12-03，逐条转录六项行动与算法清单，并说明固件为何是核心难点） |
| 原始 URL（辅 3 · 时间线与范围解读） | https://www.unpanictech.online/2026/12/nsa-post-quantum-cryptography-transition.html （UnpanicTech，2026-12-03 13:56，含 EO 14412 时间线、NCSC 回应、CNSA 2.0 算法映射表） |
| 官方源不可达记录 | https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/ （**HTTP 403**，未取得）<br>https://www.whitehouse.gov/oncd/ （HTTP 200 但正文 1,858 字符为白宫通用页面内容，**未含联合声明正文**） |
| 发布主体 | 美国国家安全局（NSA，PP-26-4956 与新闻稿作者）· 白宫国家网络总监办公室（ONCD）· CISA（三方联合声明作者） |
| 发布/更新时间 | **2026-12-02**（两份文件同日；PP-26-4956 状态记为 In force、Adopted on 2 December 2026） |
| 采集时间 | 2026-12-04 07:12–07:17（快照 `fetched_at` 逐份见第 3 段） |
| 快照 | 共 **4 份**入库：`raw/snapshots/security/nsa-pqc-pp-26-4956-cyberdb-20261204.md`（9,841 字符 / 48,281 B）、`nsa-pqc-six-actions-exein-20261203.md`（13,971 字符 / 168,367 B）、`nsa-pqc-unpanictech-20261203.md`（20,042 字符 / 131,292 B）、`oncd-home-20261204.md`（1,858 字符 / 243,197 B，**白宫首页，正文不含联合声明内容**）；另 `raw/snapshots/security/cisa-news-index-20261204.md`（1,719 字符）**独立证明 CISA 12-02 的 Press Release 存在** |

**入库理由**：① 库内全库检索 `后量子` / `post-quantum` / `PQC` / `CNSA` **零命中**，本条为库内首条密码学迁移情报；② 本条同时给库内 12-03 刚记的 EDK II / usb2shell 两篇固件情报**补上了它们缺失的一维**（固件验签的算法与密钥，而不只是固件版本）；③ 本条是库内首份「同一威胁、两个国家级机构、同日、两种口径」的样本，与库内 11-30「CISA AOF 唯一定性」形成**方向相反的对照样本**（一个说「只放大速度」、一个说「立即加速」）。

---

## 二、事实核查

| # | 数据点 | 原文表述 | 核查方式 | 结论 | 备注 |
|---|---|---|---|---|---|
| 1 | ⭐⭐⭐ **两份官方文件同日发布** | cyberdb 记录：「**In force 2 December 2026**」「**Adopted on 2 December 2026**」「**Official number PP-26-4956**」；CISA News 索引页 12-04 快照：「**Dec 02, 2026 · Press Release · Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities**」 | 两份独立来源分别证实 | ✅ **已核** | ⭐⭐⭐ **库内首条「同威胁、同日、双机构、双文档」样本**。⭐⭐ **PP-26-4956 的官方标题为《Cybersecurity Advisory: Immediate Actions to Push Toward Post-Quantum》，不是 Alert 也不是 Directive** → **它不是 KEV 类强制清单，没有 dueDate** |
| 2 | ⭐⭐⭐ **触发原因的官方措辞** | cyberdb：「The reason given is that **the US companies developing the most advanced artificial intelligence models disclosed to the government discoveries that affect the security of some cryptographic systems in use**」 | 三源逐字比对 | ✅ **已核（三源一致）** | ⭐⭐⭐ **库内首条「AI 出现在密码学基础侧」** —— 库内 11-30 AOF（AI 作攻击工具）、12-03 EDK II（AI 作漏洞发现者）都是 AI 用现有工具；**本条是 AI 产出了影响密码学安全的新数学结果**。⭐⭐⭐ **官方用词是 "frontier SI companies"（复数）、"Super Intelligence"** → **官方刻意不点名 Anthropic，且用复数**（第三方明确指出「it is not clear whether the agencies' warning refers to that research」）→ **不得把本条等同于「Anthropic 的研究被认定为威胁」** |
| 3 | ⭐⭐⭐ **联合声明与 NSA 通告的口径张力** | 联合声明：「recent advances **"do not present an immediate and widespread threat"** to cryptography in use」，但「Industry and government must nonetheless upgrade digital infrastructure **expeditiously**」；NSA 新闻稿：「**immediately accelerate** the transition」，并称延迟会「expose sensitive information, increase costs and disrupt critical mission systems」 | 三源逐字比对 | ✅ **已核** | ⭐⭐⭐ **库内首条「同一威胁在同一日被两个机构给出强弱两个口径」的样本** —— 与库内 11-30 的「CISA 唯一定性：AOF 不改变 TTP」**方向正好相反**：那次是「不要重写技术细节」，这次是「立刻开始迁移」。⭐⭐⭐ **两个口径其实是分工而非矛盾**：联合声明管**威胁评估**（当前不紧急），NSA 通告管**行动要求**（因存在「先收集后解密」的风险，必须现在做）→ **引用时必须两句同段引用，不得只引其中一句** |
| 4 | ⭐⭐⭐ **六项行动（按覆盖面排序）** | cyberdb 摘要：「inventory where cryptography is used (key establishment, signatures, certificates) and which algorithms are not approved under CNSA 2.0 or CNSA 1.0; move TLS services to TLS 1.3 with approved crypto profiles; stand up post-quantum certificate authorities and roots of trust (RSA 3072 or P-384 as the base size); replace or reconfigure certificates, PKI and code signing; update software and firmware; contain what cannot yet be upgraded」；exein：「The six actions are "**ordered to emphasize quick wins with the broadest reach first**"」 | 两源逐条比对 | ✅ **已核（六项，两源一致）** | ⭐⭐⭐ **库内首条「可执行清单型国家级文件」** —— 这六项每项都能直接映射到我方某个具体台账字段。⭐⭐⭐ **「盘点密码学使用位置」这一项，exein 转录出具体算法黑名单**：「DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography」→ **库内首条「国家级算法黑名单清单」**，可直接作为扫描规则的验收依据。⭐⭐⭐ **行动 6「隔离不可升级系统」与库内 11-30 「收缩暴露面才有效」同族** |
| 5 | ⭐⭐⭐ **固件被反复点名** | exein：「**For connected devices, that inventory has to reach into the firmware, which the advisory names repeatedly**」；行动 4：「Re-sign software, **firmware**, and update packages using the new algorithms」；行动 5：「install vendor packages "**to ensure that systems recognize future updates signed with the new certificates**"」；附录：ML-DSA 用于 "signing firmware and software" | 直读转录 | ✅ **已核** | ⭐⭐⭐ **库内首条「固件签名被国家级文件单列为四条行动之一」** → **库内 12-03 EDK II 记的「固件版本」台账字段必须再加一维「该版本的签名算法与验签密钥」**；⭐⭐⭐ **库内 12-03 EDK II 记的「厂商固件到达需 6–12 个月以上」在本条得到第二重代价 —— 即使固件到达，签名体系也可能需要重做**。⭐⭐ **exein 点出固件的关键性**：「The keys that verify firmware updates and anchor a device's root of trust are stored inside the firmware image, **where they are not visible from the network**」→ **库内 EPICS 暴露面（网络侧扫描）原理上测不到这一层** |
| 6 | ⭐⭐⭐ **CNSA 2.0 的确切算法集 + SLH-DSA 被排除** | insightassurance / exein / unpanictech 三源一致的清单：**ML-KEM-1024 (FIPS 203)** 密钥建立 · **ML-DSA-87 (FIPS 204)** 数字签名（含固件与软件签名）· **AES-256 (FIPS 197)** 对称 · **SHA-384 或 SHA-512 (FIPS 180-4)** 哈希 · **LMS 与 XMSS (NIST SP 800-208)** 仅用于签署固件与软件 · SHA3-384/512 仅限内部硬件功能。insightassurance 引 NSA FAQ：「**SLH-DSA (FIPS 205) is a NIST standard but is not part of CNSA 2.0. NSA's FAQ says that it "is not part of CNSA and is not approved for any use in NSS."**」 | 四源比对 | ✅ **已核** | ⭐⭐⭐ **库内首条「标准存在但官方明确不批准」** —— SLH-DSA 是 NIST 标准、却被 CNSA 2.0 明确排除且**不得用于 NSS 任何用途** → **采购与选型场景里「用哈希签名更保险」是错的**。⭐⭐⭐ **LMS/XMSS 被限定为「仅用于签署固件与软件」** → **算法是按用途分派的，不是按「强度」排序** → **算法台账必须带「用途」一维**。⭐⭐ **CNSA 2.0 选的是 ML-KEM-1024 / ML-DSA-87 这两个较高参数档，而非基线档** |
| 7 | ⭐⭐ **180 天强制汇报节点** | unpanictech 引 EO 14412：「Agencies that own or operate NSS NSA reports their migration status to the President **within 180 days of the order (December 19, 2026), then annually**」 | 直读转录 | ✅ **已核（第三方转录 EO 条款）** | ⭐⭐⭐ **库内首条「带具体到期日的密码学汇报节点」：2026-12-19**。⭐⭐ **EO 14412 是 2026 年 6 月签署的，而 180 天后落到 12-19 → 距本篇采集仅 15 天**。⚠️ **该节点只约束 NSS 运营方，我方不在其内** |
| 8 | ⭐⭐ **三条并行时间线** | unpanictech：「The June executive order sets **2030 for moving high-value assets and high-impact systems to PQC for keys, and 2031 for digital signatures**」；「The UK's NCSC points to **January 1, 2031** for completing its highest-priority migration actions」；「NSA's October 2026 announcement had already outlined requirements for **new commercial national security systems to support quantum-resistant algorithms from 2027**, alongside a planned **phase-out of legacy systems ... by 2030**」 | 三源逐字比对 | ✅ **已核** | ⭐⭐⭐ **库内首条「同一迁移的三条并行时间线」** —— **2027（新 NSS 支持）/ 2030（旧 NSS 淘汰 + EO 密钥交换）/ 2031（EO 数字签名 + NCSC 最高优先级）** → **时间线不是一条，是三条，且约束对象各不相同**。⭐⭐ **本条明确「PP-26-4956 本身不设新期限」（第三方：「published a seven-page advisory with six ordered actions and **no new deadline**」）** |
| 9 | ⭐⭐ **Anthropic 研究与官方判断的关系** | unpanictech：「Anthropic said its results carry **no practical, real-world consequences for current systems** and reduce long-term confidence in structured lattices」；「The Record says **it is not clear whether the agencies' warning refers to that research**, since NSA wrote about frontier SI companies in the plural and **left the lattice-based standards unchanged**」；aistackcurrent：「independent reviews from the Cryptography Incident Review Group (CIRG) and Cloudflare classified it as **asymptotic and impractical** against standardized NIST ML-KEM and ML-DSA parameters」 | 三源比对 | ✅ **已核** | ⭐⭐⭐ **库内首条「官方声明与被指研究之间刻意保持不确定」** —— **官方没有点名、CNSA 2.0 没有改、Anthropic 自己说无现实后果** → **本条的成立内容是「AI 披露机制已触发国家级行动」，不是「格密码学已被攻破」**。⭐⭐ **CIRG 与 Cloudflare 的独立审阅是第三方评议层，库内此前无同类样本** |
| 10 | ⭐⭐ **产业侧跟进与厂商表态** | cybersecuritydatabase：「**Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle** state that they strongly support the US government guidance」；thedailydiff：「Cloudflare moved its fully post-quantum goal from **2029 to 2027**, and says **73 percent of human connections** to its network use post-quantum encryption **while certificates are still classical**」 | 两源比对 | ✅ **已核** | ⭐⭐⭐ **库内首条「八家头部厂商同日联合表态」** —— **库内此前记录的 AI 相关方全是攻击方或安全厂商**。⭐⭐⭐ **「73% 连接已用 PQ 加密、但证书仍是经典的」是库内首条「加密已换、信任链未换」的分离读数** → **迁移进度不能用「TLS 已支持 PQ」衡量**。⭐⭐ **八家公司的表态同时构成「采购端将要求 CNSA 2.0」的传导链** |
| 11 | ⭐⭐ **具体实现细节（混合密钥交换）** | thedailydiff：「**RFC 10024 defines three TLS 1.3 hybrids (X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024)**; the advisory points to the RFC **without naming one**」；「**OpenSSH 10.6 enabled ssh-mldsa44-ed25519**; WireGuard offers an optional 256-bit pre-shared key」；「**Filippo Valsorda reads the advisory's algorithm checklist as a sign that 256-bit elliptic curves are weakened; the NSA has not confirmed that**, and the advisory's own 2016 table already excluded those curves」 | 直读转录 | ✅ **已核** | ⭐⭐⭐ **库内首条「官方文件指到 RFC 但不指定具体混合组」** → **合规判定不能只写「支持 RFC 10024」，必须写明具体组名**。⭐⭐ **库内首条「第三方专家的读法与官方口径被明确区分」**（Valsorda 的 P-256 判断被官方未确认）→ **引用专家解读时必须标注未被官方确认**。⭐⭐ **SSH 与 WireGuard 也有对应动作**（SSH 协议本身在库内 EPICS 暴露面文档的协议面清单中） |
| 12 | ⭐⭐ **行动 6 的具体处置形态** | exein 行动 6 标题：「**Triage non-upgradable systems and add live detection for residual weak cryptography.** Isolate what cannot be fixed, and write a mitigation plan per product. An interim solution may be to update to use **CNSA 1.0** algorithms.」 | 直读转录 | ✅ **已核** | ⭐⭐⭐ **库内首条「残余弱密码的持续检测被写进国家级行动」** → **库内 12-03 AOF 记的「官方检测条款清单」中「检查偏离常态的出站流量」是同类，但本条指向的是密码学维度**。⭐⭐⭐ **「过渡方案用 CNSA 1.0」是库内首条「用旧标准兜底」的分级迁移思路** → **台账须有「目标算法 / 过渡算法 / 不可升级」三态而非二态** |
| 13 | ⭐⭐ **采购与供应链要求** | unpanictech 六项之一：「**Specify CNSA 2.0 requirements in acquisitions and favor appropriately validated products**」；「confirm the systems have **the processing power, memory and capacity for future algorithm updates**」；pyramidsystems：「**skipping quantum-resistant protections when buying can create persistent vulnerabilities and force costly hardware replacement later**」 | 三源比对 | ✅ **已核** | ⭐⭐⭐ **库内首条「采购环节成为密码学治理的第一道闸」** → 与库内 11-28 SAP「要求每份代码做密码学签名」同族。⭐⭐⭐ **「算力/内存/容量要为未来算法更新预留」是一条我方可自查的设备入台条件** → **库内设备台账新增「是否预留 PQC 升级余量」一维**。⭐⭐ **本条与库内 11-26 已记的「漏洞对齐不得按并列平权」同族：算法迁移也不得按算法并列平权** |
| 14 | ⚠️ **约束对象与适用范围** | cyberdb：「It applies to **Owners, operators and vendors of US National Security Systems**, for which the CNSA 2.0 suite is the specific post-quantum cryptography guidance; **for other organisations the advisory is a recommendation**」；exein：「its stated purpose concerns the National Security Systems, the Department of War and the Defense Industrial Base, and it adds that the information "**may be shared broadly**"」 | 两源比对 | ✅ **已核** | ⚠️⭐⭐ **PP-26-4956 对我方无强制力** → **本条只能作方向级参考，不得写成我方义务**。⭐⭐ **「may be shared broadly」是官方给出的可引用性依据**，这是本条可被我方引用的成文依据 |
| 15 | ⚠️ **官方源不可达** | `nsa.gov` 新闻稿页 **HTTP 403**；`whitehouse.gov/oncd/` HTTP 200 但正文为白宫通用内容（1,858 字符），**不含联合声明正文**；`nsa.gov` 咨询通告 PDF 本次未取得 | 直接读三条请求结果 | ✅ **已核（403 与正文不可读）** | ⚠️⭐⭐ **本篇全部官方字段来自三个第三方对官方文件的逐字转录** → **不得表述为「已读取 NSA 原文」**。⭐⭐ **库内 12-03 已记「官方页 JS 渲染」问题，本条是同类第三次（本次是 403 而非 JS 渲染）** → **可固化为「NSA / 白宫 / NVD 三类页面须走第三方逐字转录」** |
| 16 | ⚠️ **库内去重判定 | 全库检索 `后量子` / `post-quantum` / `PQC` / `CNSA`：**零命中** | `grep -ril` 全 `src/` | ✅ **已核（库内零命中）** | ⭐⭐ **本条为新事件，新建独立文档** |
| 17 | ⚠️ **我方暴露面结论 | 库内无任何密码学资产清单、无 TLS 版本记录、无证书台账、无固件验签记录 | 全库检索 | ⚠️ **边界须写明** | ⚠️⭐⭐ **不得下「我方受影响」结论，也不得下「我方不受影响」结论** —— 我方连自己用了哪些算法都不知道。⭐⭐⭐ **但可确定成立的是「我方台账缺一类维度」**：库内 11-19 记「组件版本清单缺运行时清单」、12-03 记「固件台账缺型号与版本层」、11-25/11-28/11-30 记「被偷的是身份不是密钥」三条样本 → **本条再加一维「算法与信任链」**。⭐⭐ **PQC 迁移的技术原因是「harvest now, decrypt later」（NOW），这意味着迁移窗口与数据保密期直接相关** —— 但**我方无任何数据保密期台账 → 不得推测我方是否受 NOW 影响** |

**核查小结**：本期 **17 条数据点**，**14 条为三个第三方对官方文件的逐字转录比对**（#1–#14）、**2 条为快照与 HTTP 状态直读**（#15 #16）、**1 条为库内检索**（#17）。**八条必须写明的边界**：① **PP-26-4956 约束美国 NSS，对我方无强制力，只能作方向级参考**；② **官方 NSA 新闻稿页 403、白宫 ONCD 页不含联合声明正文 → 全部官方字段为第三方转录**；③ **联合声明与 NSA 通告强弱两个口径必须同段引用**；④ **官方刻意不点名且用复数「frontier SI companies」→ 不得把本条等同于「Anthropic 的格密码学研究被认定为威胁」**；⑤ **SLH-DSA 虽是 NIST 标准但明确不在 CNSA 2.0 且不得用于 NSS 任何用途**；⑥ **PP-26-4956 本身不设新期限，三条时间线约束对象各不相同**；⑦ **RFC 10024 有三个混合组，官方不指定具体组名 → 合规判定须写组名**；⑧ **我方零密码学资产证据，不得下受影响或无影响结论**。

---

## 三、原文归档（快照）

| 快照文件 | SHA256（取自同名 `.meta.json` 的 `sha256_raw`） | 抓取时间 | 字节数 | 字符数 | 截断 | HTTP |
|---|---|---|---|---|---|---|
| `raw/snapshots/security/nsa-pqc-pp-26-4956-cyberdb-20261204.md` | `ab63455471a757df…`（完整值见 `.meta.json`） | 2026-12-04 07:12:28 | 48,281 | 9,841 | false | 200 |
| `raw/snapshots/security/nsa-pqc-six-actions-exein-20261203.md` | `62c2a7330a82a0a5…`（完整值见 `.meta.json`） | 2026-12-04 07:12:25 | 168,367 | 13,971 | false | 200 |
| `raw/snapshots/security/nsa-pqc-unpanictech-20261203.md` | `1efe4dfd21bdb110…`（完整值见 `.meta.json`） | 2026-12-04 07:16:56 | 131,292 | 20,042 | false | 200 |
| `raw/snapshots/security/oncd-home-20261204.md` | `910d8bde420985f7…`（完整值见 `.meta.json`） | 2026-12-04 07:13:58 | 243,197 | 1,858 | false | 200 |
| `raw/snapshots/security/cisa-news-index-20261204.md` | `91d4990fdc7945a6…`（完整值见 `.meta.json`） | 2026-12-04 07:12:53 | 88,051 | 1,719 | false | 200 |

> `oncd-home-20261204.md` 为白宫 ONCD 栏目页，**正文不含联合声明内容**，仅作「该域名当时可达」的记录；**证明联合声明存在的是 `cisa-news-index-20261204.md`**。

**关键原文摘录（PP-26-4956 六项行动，cyberdb 转录官方通告）**：

> It lists the actions to start now, ordered by reach: inventory where cryptography is used (key establishment, signatures, certificates) and which algorithms are not approved under CNSA 2.0 or CNSA 1.0; move TLS services to TLS 1.3 with approved crypto profiles; stand up post-quantum certificate authorities and roots of trust (RSA 3072 or P-384 as the base size); replace or reconfigure certificates, PKI and code signing; update software and firmware; contain what cannot yet be upgraded. The actions are to be part of the transition plan required by Executive Order 14412.

**关键原文摘录（行动 1 的算法黑名单，exein 转录）**：

> Inventory where cryptography is currently used. Enumerate systems that use cryptography, including TLS, IPsec, SSH, PKI/certificates, code signing, Wi-Fi, and identity credentials, and record the algorithms each uses for key establishment, signatures and certificates. The examples of what to look for are DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography.

**关键原文摘录（联合声明定性，aistackcurrent 与 exein 一致转述）**：

> recent advances "do not present an immediate and widespread threat" to cryptography in use
> Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use.

**关键原文摘录（CNSA 2.0 算法集与 SLH-DSA 排除，insightassurance 引 NSA FAQ）**：

> SLH-DSA (FIPS 205) is a NIST standard but is not part of CNSA 2.0. NSA's FAQ says that it "is not part of CNSA and is not approved for any use in NSS."

---

## 四、概要提取

- ⭐⭐⭐ **库内首份「后量子密码迁移」国家级文件**：12-02 同日发布 NSA 咨询通告 PP-26-4956（六项行动、无新期限）+ ONCD/NSA/CISA 联合声明；触发原因是「美国前沿 AI 公司向政府披露了影响在用密码学安全的发现」。
- ⭐⭐⭐ **两份同日官方文件口径不同**：联合声明说「不构成立即且全面的威胁」，NSA 通告说「立即加速」——两者分工于「威胁评估」与「行动要求」，引用时必须同段并列。
- ⭐⭐⭐ **六项行动按覆盖面排序**：密码学资产盘点（含算法黑名单）→ TLS 1.3 + RFC 10024 混合 → 建 PQC CA 与信任根（RSA 3072 / P-384 基准）→ 换发证书/PKI/代码签名（**含固件重签**）→ 升级软件与固件 → 隔离不可升级系统并加残余弱密码检测（过渡方案用 CNSA 1.0）。
- ⭐⭐⭐ **SLH-DSA 是 NIST 标准却被 CNSA 2.0 明确排除、且不得用于 NSS 任何用途**；CNSA 2.0 只含 ML-KEM-1024 / ML-DSA-87 / AES-256 / SHA-384或512 / LMS 与 XMSS，且 LMS/XMSS **仅限固件与软件签名** → 算法是按用途分派而非按强度排序。
- ⭐⭐⭐ **固件验签从「版本问题」升级为「密码学资产问题」**：行动 4 要求重签固件与更新包、行动 5 要求装厂商包以识别新证书签名的更新；且固件内的密钥与信任根**在网络侧不可见** → 网络侧暴露面扫描原理上测不到这一层。

---

## 五、主要观点

**原文主张**

- NSA（PP-26-4956）：要求 NSS 的所有者、运营方与供应商**立即加速**向 PQC 过渡，优先实现 CNSA 2.0；六项行动按覆盖面排序，「fast wins with the broadest reach first」；行动 4 要求**重签软件、固件与更新包**，行动 5 要求向厂商确认 PQC 准备度，行动 6 要求**隔离不可修复的系统并为其写缓解计划**，过渡方案可用 CNSA 1.0。
- ONCD / NSA / CISA（联合声明）：前沿 SI 公司的相关发现**不构成对在用密码学的即时且全面的威胁**，但政府与产业界**必须加快**升级数字基础设施；文档不点名任何公司或算法。
- CIRG 与 Cloudflare 的独立审阅：Anthropic 的格密码学结果相对标准化的 ML-KEM / ML-DSA 参数是**渐近的、不现实的**；Anthropic 自称对当前系统无现实后果。
- 第三方解读：迁移进度不能只看「TLS 已支持 PQ」（Cloudflare 称 73% 人类连接已用 PQ 加密、**证书仍是经典的**）；RFC 10024 有三个混合组而官方不指定；采购环节若不要求 CNSA 2.0，会造成持久漏洞并被迫硬件更换。

**我方判断**

- ⭐⭐⭐ **本条对我方的价值不在「要不要做 PQC」，而在它给出了一张「密码学资产台账该有哪些字段」的现成清单** —— 六项行动里第 1、4、5、6 项直接对应四个台账维度：**用了哪些算法（密钥建立/签名/证书三分）**、**信任链在哪（CA/根/签发方）**、**固件验签用什么签的**、**哪些设备不可升级**。库内 11-19 记「组件版本清单缺运行时清单」、12-03 记「固件台账缺型号与版本层」—— **本条把它们串成同一件事：缺的不是清单，是「密码学维度」**。
- ⭐⭐⭐ **「加密已换、信任链未换」这条读数必须单独记住** —— 73% 的连接已用 PQ 加密但证书仍是经典的，意味着**迁移的进度指标若只看握手协商会严重高估**。这个误判模式与我方库内 11-26 记的「未进 KEV ≠ 安全」、12-03 记的「已拉黑仍命中」同族：**任何单一信号都不能替代端到端验证**。
- ⭐⭐⭐ **「SLH-DSA 被明确排除」是一条极易踩的采购陷阱** —— NIST 标准 ≠ 批准使用。若我方未来参与涉密或涉政采买，**「我们支持哈希签名所以更安全」是错的**。库内 11-26 已记「漏洞对齐不得按并列平权」，本条是同一条方法论在算法侧的第二个应用。
- ⭐⭐ **固件维度与库内 12-03 两篇固件情报直接咬合，且比它们更进一步** —— EDK II 说「固件修复要问到具体型号的具体固件版本」，usb2shell 说「发行版回移使版本号失去判别力」，本条说「**固件还要问签名算法与验签密钥**」→ **库内固件台账的三维（型号 + 固件版本 + 签名体系）至此完整**。
- ⭐⭐ **「采购端成为治理第一道闸」是可立即落地的方向级动作** —— 八家头部厂商同日表态意味着未来招标与合同条款会开始出现 CNSA 2.0 条款；我方若参与相关采购或被要求证明 PQC 准备度，**「设备台账是否有『是否预留 PQC 升级余量（算力/内存/容量）』一列」**是一个当下就能答的问题。
- ⭐⭐ **「harvest now, decrypt later」意味着迁移窗口与数据保密期直接挂钩** —— 但**我方无任何数据保密期台账**，因此**不得推测我方是否受 NOW 影响**，只能说「若我方持有需保密三年以上的光伏/客户数据，这条开始有现实意义」。
- ⚠️ **不得把本条写成「AI 已攻破我方所用密码学」** —— 官方刻意不点名、CNSA 2.0 未改、Anthropic 自称无现实后果、CIRG 与 Cloudflare 判定不现实。**成立的是「AI 披露机制已触发国家级行动」，不是「格密码学已被攻破」**。
- ⚠️ **PP-26-4956 对我方无强制力** → 只能作方向级参考，不得写成我方义务。

---

## 六、参考意义

| 方向（网络安全 / 信创 / 等保 / 隐私保护 / 护网） | 可证事实 | 本阶段处理 |
|---|---|---|
| 网络安全（密码学资产台账） | 六项行动第 1 项给出算法盘点的**范围与黑名单**（TLS/IPsec/SSH/PKI/代码签名/Wi-Fi/身份凭据；DSA、非 P-384/P-521 椭圆曲线、EdDSA、废弃 DH 组、配对型密码）；第 4 项要求重签证书/PKI/代码签名；第 6 项要求隔离不可升级系统并持续检测残余弱密码；过渡方案可用 CNSA 1.0 | ✅ **进评审（方向级）** —— 落点：**① 新增「密码学资产台账」类目，字段含「用途（密钥建立/签名/证书）× 算法 × 强度档 × 信任链签发方 × 是否可升级」五维**（依据：行动 1/4/6）；**② 台账状态须三态（目标算法 / 过渡算法 / 不可升级），不得二态**（依据：行动 6 的 CNSA 1.0 过渡方案）。**不新开产物、不产专项整改**，并入既有 `remediation-exposureSurfaceInventory` |
| 网络安全（固件台账 · 与 12-03 两篇固件情报的咬合） | 行动 4 要求重签固件与更新包、行动 5 要求装厂商包以识别新证书签名的更新；固件内的验签密钥与信任根**在网络侧不可见**；LMS/XMSS 仅限用于签署固件与软件 | ✅ **进评审（方向级）** —— 落点：**固件台账在库内 12-03 已有「固件分支 + 具体型号 + 固件版本」两维之上再加第三维「签名算法与验签密钥」**；**并明确「网络侧扫描测不到固件内密码学资产」这一盲区**（依据：行动 4/5 + exein 转录）。**不新开产物** |
| 网络安全（采购与供应链） | 行动 5/6 要求在采购中写入 CNSA 2.0 要求并优先选已验证产品；要求设备预留算力/内存/容量以便未来算法更新；八家头部厂商同日表态；「采购时跳过抗量子保护会造成持久漏洞并被迫硬件更换」 | ✅ **进评审（方向级）** —— 落点：**① 设备入台条件增「是否预留 PQC 升级余量」一列**；**② 涉密/涉政采购条款须增 CNSA 2.0 支持性核对项，且核对项须写明具体混合组名（如 RFC 10024 的 X25519MLKEM768 等）而非只写「支持 RFC 10024」**（依据：行动 5 + RFC 10024 三组名）。**不新开产物** |
| 网络安全（算法选型 · 反例） | SLH-DSA 是 NIST 标准但**不在 CNSA 2.0 且不得用于 NSS 任何用途**；LMS/XMSS 被限定仅用于固件与软件签名；CNSA 2.0 选 ML-KEM-1024 / ML-DSA-87 而非基线档 | ✅ **进评审（方向级）** —— 落点：**算法台账必须带「用途」维度与「是否官方批准」标记，不得按「强度」并列平权**（依据：CNSA 2.0 清单 + SLH-DSA 排除）。**不新开产物** |
| 网络安全（引用纪律） | 联合声明与 NSA 通告强弱两个口径同日并存；官方刻意不点名且用复数；CIRG/Cloudflare/Anthropic 均判定不现实；Valsorda 的椭圆曲线解读被官方未确认 | ✅ **进评审（方向级）** —— 落点：**引用本类文件须同段并列「评估口径」与「行动口径」，并标注专家解读未被官方确认**（依据：#3 #9 #11）。**不新开产物** |
| 隐私保护 | 「harvest now, decrypt later」使迁移窗口与数据保密期挂钩 | 🟡 **待复核** —— 方向归属存在，但**我方无数据保密期台账**，不得推测影响 → **仅登记为长期观察项** |
| 信创 / 等保 / 护网 | 本条无相关可证事实 | ❌ **不进评审** |

---

## 七、总结输出

**一句话结论**：⭐⭐⭐ **2026-12-02 同日发布的两份国家级文件构成库内首条「后量子密码迁移」情报 —— NSA 咨询通告 PP-26-4956《Immediate Actions to Push Toward Post-Quantum》（六项行动、无新期限）与 ONCD/NSA/CISA 联合声明《Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities》，触发原因是「美国前沿 AI 公司向政府披露了影响在用密码学安全的发现」（两天前 Anthropic 发布 4 篇格密码学论文 + Lean 4 证明，CIRG 与 Cloudflare 判定其对标准参数「渐近且不现实」）**；⭐⭐⭐ **本条对我方的价值不在「要不要做 PQC」，而在它是一张现成的「密码学资产台账字段清单」**：① **盘点密码学使用位置**（TLS / IPsec / SSH / PKI / 代码签名 / Wi-Fi / 身份凭据，并给出算法黑名单：DSA、非 P-384/P-521 椭圆曲线、EdDSA、废弃 DH 组、配对型密码）→ **台账字段应为「用途 × 算法 × 强度档 × 信任链签发方 × 是否可升级」五维**；② **换发证书/PKI/代码签名并重签固件与更新包** → **库内 12-03 EDK II 与 usb2shell 两篇固件情报到此补全第三维「签名算法与验签密钥」，且固件内的信任根在网络侧不可见 → 网络侧暴露面扫描原理上测不到这一层**；③ **隔离不可升级系统 + 持续检测残余弱密码，过渡方案用 CNSA 1.0** → **状态须三态而非两态**；⭐⭐⭐ **两条必须单独记住的反直觉读数**：**SLH-DSA（FIPS 205）是 NIST 标准却被 CNSA 2.0 明确排除、且不得用于 NSS 任何用途**（CNSA 2.0 只含 ML-KEM-1024 / ML-DSA-87 / AES-256 / SHA-384或512 / LMS 与 XMSS，且后者仅限固件与软件签名 → **算法是按用途分派而非按强度排序，「用哈希签名更保险」是错的**）；**Cloudflare 称 73% 人类连接已用 PQ 加密、但证书仍是经典的 → 「加密已换、信任链未换」，迁移进度若只看握手协商会严重高估**；⭐⭐ **三条并行时间线**（2027 新 NSS 支持 / 2030 旧 NSS 淘汰 + EO 密钥交换 / 2031 EO 数字签名 + NCSC 最高优先级，且 EO 14412 的 180 天汇报节点落在 **2026-12-19**）**约束对象各不相同，不可混用**；⭐⭐ **官方刻意不点名且用复数「frontier SI companies」、CNSA 2.0 未改、Anthropic 自称无现实后果 → 成立的是「AI 披露机制已触发国家级行动」，不是「格密码学已被攻破」**；⚠️ **PP-26-4956 约束美国国家安全系统、对我方无强制力，只能作方向级参考**；⚠️ **NSA 官方新闻稿页本次 HTTP 403、白宫 ONCD 页正文不含联合声明 → 本篇全部官方字段为第三方逐字转录**；⚠️ **我方无任何密码学资产清单、无 TLS 版本记录、无证书台账 → 不得下「我方受影响」或「我方不受影响」结论**。

**落地去向**

- [x] **方向级产物复核观察项（网络安全方向 · 🟡 待复核）** —— ① **新增「密码学资产台账」类目，字段含「用途（密钥建立/签名/证书）× 算法 × 强度档 × 信任链签发方 × 是否可升级」五维**（依据：行动 1/4/6）；② **台账状态三态化（目标算法 / 过渡算法 / 不可升级）**（依据：行动 6 的 CNSA 1.0 过渡方案）；③ **固件台账在 12-03 已有两维之上加第三维「签名算法与验签密钥」，并标注「网络侧扫描测不到固件内密码学资产」这一盲区**（依据：行动 4/5 + 库内 12-03 两篇固件情报）；④ **设备入台条件增「是否预留 PQC 升级余量（算力/内存/容量）」一列**（依据：行动 5/6）；⑤ **涉密/涉政采购条款增 CNSA 2.0 支持性核对项，且须写明具体混合组名而非只写「支持 RFC 10024」**（依据：RFC 10024 三组名 + 行动 5）；⑥ **算法台账带「用途」维度与「是否官方批准」标记，不得按强度并列平权**（依据：SLH-DSA 被排除 + LMS/XMSS 用途限定）；⑦ **引用本类文件须同段并列「评估口径」与「行动口径」，专家解读须标注未被官方确认** → **并入既有 `remediation-exposureSurfaceInventory`，不新开产物、不产专项整改**
- [ ] **产品特性** —— 本阶段口径下产品线级一律标 🟡 待复核、不进排期；本条与我方产品功能无直接对应关系 → **不勾选**
- [ ] **需求变更** —— 「密码学资产台账」是既有台账的字段扩展而非产品功能，且我方产品线材料尚未积累 → **不勾选**
- [ ] **专项整改** —— 无专项整改对象 → **不勾选**
- [x] **跟踪项** —— ① Acronis 1.9.4 修复版与 PQC 无关，另见 KEV 篇（本篇不重复）；② **EO 14412 的 2026-12-19 汇报节点**（仅约束 NSS，但可作为时间线参照）；③ RFC 10024 混合组的实际部署情况与 Cloudflare「73% PQ 连接 / 经典证书」的分离度变化；④ Anthropic 格密码学后续评议与 CIRG / Cloudflare 结论是否变化；⑤ 官方 NSA PDF 与白宫 ONCD 联合声明正文（本次均未取得，需在可访问时补齐）

---

## 参考链接

- NSA 官方新闻稿（**本次 HTTP 403，未取得**）：https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
- Cybersecurity Database（PP-26-4956 结构化记录，含官方 URL 与 BibTeX）：https://www.cybersecuritydatabase.org/en/documents/us-nsa-immediate-actions-post-quantum-2026
- Exein（六项行动逐条转录 + 固件维度分析）：https://www.exein.io/blog/nsa-post-quantum-cryptography-firmware
- UnpanicTech（时间线、CNSA 2.0 算法映射、NCSC 回应）：https://www.unpanictech.online/2026/12/nsa-post-quantum-cryptography-transition.html
- The Daily Diff（RFC 10024 三组名、OpenSSH 10.6、Cloudflare 目标前移、专家读法未确认）：https://thedailydiff.dev/video/2026-12-03-nsa-post-quantum-advisory
- CISA News 索引页（12-04 快照，证明 12-02 联合声明存在）：`raw/snapshots/security/cisa-news-index-20261204.md`
- 库内相关：[edk2PxecuteCve202697631-2026-12](edk2PxecuteCve202697631-2026-12.md) · [usb2shellCve202698232-2026-12](usb2shellCve202698232-2026-12.md) · [cisaAofAlertCountershift2026-2026-12](cisaAofAlertCountershift2026-2026-12.md) · [epicsDerExposure-2026-11](epicsDerExposure-2026-11.md) · [nistSp80082r4OtSecurity-2026-11](nistSp80082r4OtSecurity-2026-11.md) · [azureApimNorwayEnergyBreach-2026-11](azureApimNorwayEnergyBreach-2026-11.md)
