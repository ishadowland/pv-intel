<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://cyfar.ca/posts/wago-os-linux-cve-2026-80466-cve-2026-88850 -->
<!-- fetched_at: 2026-12-02 07:13:34 -->
<!-- sha256: 26098e7915ead1e7931ec183e09e39f1ce10315da32c65a149f4d7b493da1aac -->

WAGO OS Linux (CVE-2026-80466, CVE-2026-88850) · cyfar.ca
Skip to content
Indicators of Compromise 2
View list .txt .json

2 cve
Improve this report Send corrections, useful missing information, or quality feedback. It is private and will not appear as a comment.

Detection / Hunter CISO Brief SOC View Plain English

Detection / Hunter · Z.ai
Immediate Actions

Update all affected WAGO devices to firmware 4.10.0 (FW32) or higher

Restrict or disable WBM interface access from untrusted networks

Audit WBM user accounts for unnecessary low-privileged access

Key Takeaways

22+ WAGO hardware models running firmware >=1.0.0 and <4.10.0 are affected

CVSS v3.1 scores: 8.8 (CVE-2026-80466) and 8.1 (CVE-2026-88850), both HIGH

Affects Chemical, Energy, Manufacturing, Transportation, Water sectors worldwide

Remediation: update to firmware 4.10.0 (FW32) or contact WAGO support for custom firmware

Initial release date 2026-10-20; advisory VDE-2026-096 coordinated by CERT@VDE

Attack Chain

Initial Access: Low-privileged authenticated access to WBM interface

Exploitation (CVE-2026-80466): Shell commands injected into routing parameters and stored in config file

Privilege Escalation: Root helper script processes injected commands with elevated privileges

Exploitation (CVE-2026-88850): Unauthorized PROFIBUS parameter modification bypassing authorization model

Affected Systems

WAGO OS Linux firmware >=1.0.0 <4.10.0 on hardware 0751-9x01

WAGO OS Linux firmware >=1.0.0 <4.10.0 on hardware 0750-811x

WAGO OS Linux firmware >=1.0.0 <4.10.0 on hardware 0750-821x

WAGO OS Linux firmware >=1.0.0 <4.10.0 on hardware 0762-420x/430x

WAGO OS Linux firmware >=1.0.0 <4.10.0 on hardware 0762-520x/530x/620x/630x

WAGO OS Linux firmware >=1.0.0 <4.10.0 on hardware 0752-8303 and 0762-340x

Vulnerabilities (CVEs)

copy: tsv md
CVE Product Severity Description
CVE-2026-80466 WAGO OS Linux Web-Based Management (WBM) routing configuration 8.8 (HIGH) Shell command injection via routing parameters processed by root helper script.
CVE-2026-88850 WAGO OS Linux WBM PROFIBUS configuration management 8.1 (HIGH) Missing authorization allows low-privileged modification of root-owned PROFIBUS parameters.

Detection Engineering Assessment

Hunting Hypotheses

copy: tsv md
Hypothesis Telemetry Stage FP Risk
Low-privileged WBM sessions access routing configuration endpoints with shell metacharacters in parameters (T1059.004) WBM HTTP request logs, network captures Execution Medium — legitimate admin routing changes may contain special characters
Non-admin WBM users modify PROFIBUS parameters indicating authorization bypass (T1068) WBM audit logs, device config change records Privilege Escalation Low — PROFIBUS config changes by low-priv users are atypical

Required Log Sources

WBM access logs

Network flow logs

Device configuration change logs

Firewall logs

Authentication logs

Control Gaps

WBM lacks input validation on routing configuration parameters

WBM authorization model incomplete for PROFIBUS operations

Root helper script processes unvalidated user-supplied config values

Recommendations

Infrastructure Hardening

Isolate control system networks behind firewalls separate from business networks

Remove internet exposure for all WAGO controller management interfaces

Use VPN with multi-factor authentication for remote WBM access

Monitor WBM interface traffic for routing config changes by low-priv users

User Protection

Enforce strong unique credentials on all WBM accounts

Implement role-based access to limit low-priv account creation

Disable unused WBM user accounts on industrial controllers

MITRE ATT&CK Mapping

MITRE ATT&CK Mapping 2 technique s
Tactic Execution

T1059.004 Unix Shell

Tactic Privilege Escalation

T1068 Exploitation for Privilege Escalation

IOCs · 2 copy all show refanged .txt .json

Showing defanged values cve CVE-2026-80466 Shell command injection via routing parameters processed by root helper script.

cve CVE-2026-88850 Missing authorization allows low-privileged modification of root-owned PROFIBUS parameters.

Related
Elecbrakes EB2, VM1, ELBC2000 (CVE-2026-124281, CVE-2026-125273, CVE-2026-96805) · 2
Siemens meta-iot2050 (CVE-2026-109830) · 2
Ten Operators, One Ivanti Sentry Command-Injection Endpoint Engagement · 1

Follow Subscribe via RSS

Contents
