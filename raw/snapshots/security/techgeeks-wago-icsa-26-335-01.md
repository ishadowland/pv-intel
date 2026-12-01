<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://www.techgeeks.org/security-notice-wago-os-linux-icsa-26-335-01 -->
<!-- fetched_at: 2026-12-02 07:13:32 -->
<!-- sha256: 08fa00749f99d5427bb04b1e561f8d69652690f84a1ddc60b08048a180683f7a -->

CISA Reports WAGO OS Linux Management Command Injection And PROFIBUS Authorization Flaws - TechGeeks

Skip to the content
Skip to the Navigation

Blog

Home
Blog
Security Notices
CISA Reports WAGO OS Linux Management Command Injection And PROFIBUS Authorization Flaws

P1 — VALIDATE AND UPDATE High (maximum CVSS 3.1 rating) · 8.8 (maximum CVSS 3.1 base score published by CISA; CVE-2026-80466) EXPLOITATION: NOT STATED

Quick Answer

Match the exact WAGO model and firmware, limit access to Web-Based Management, and deploy supported firmware 4.10.0 or the vendor-qualified custom correction during an OT maintenance window.

Confirm Scope And Apply The Supported Remediation

What to do now: Record controller or panel model, standard or custom firmware build, WBM exposure, low-privilege accounts, fieldbus settings, process owner and a tested recovery path. Validate routing-configuration and PROFIBUS management privileges separately. A low-privileged management account is a prerequisite; inventory presence alone does not establish exposure or compromise. Update the affected model to supported firmware 4.10.0 (FW32) or higher. Obtain the appropriate custom firmware from WAGO support. Minimize external management exposure and isolate control networks according to the CISA recommendations. Back up the device configuration and preserve management and network logs. Validate authorized administration, routing, PROFIBUS addressing/SSA settings and the controlled process after the supported update; retain firmware and commissioning evidence.

Open the authoritative advisory

Last verified: 2026-12-01 UTC. Recheck the authoritative advisory and supported distribution channel before changing production.

Scope And Authority

Product scope WAGO OS Linux on CC100, Edge Controller, PFC100 G2, PFC200 G2, TP600 and WP400
Advisory ICSA-26-335-01
CVEs CVE-2026-80466 , CVE-2026-88850
Authoritative release date 2026-12-01 12:00:00 UTC — CISA release-date time element; the visible release date is December 1, 2026.
Authority revision date CISA revision history lists initial publication on December 1, 2026; no separate revision is stated.
Affected versions wago_os_linux before 4.10.0 (FW32) and custom wago_os_linux before 4.10.0 (70) on the exact controller and panel models in the matrix. The described attackers have low-privileged remote WBM access.
Fixed version WAGO firmware 4.10.0 (FW32) or higher. Contact WAGO support for the latest appropriate custom firmware.
CVSS base score 8.8 (maximum CVSS 3.1 base score published by CISA; CVE-2026-80466)
CVSS severity High (maximum CVSS 3.1 rating)
Exploitation status The cited authority does not confirm exploitation in the wild.; no exploitation claim is inferred.

Affected WAGO Device Families

Device family Model patterns
CC100 0751-9x01
Edge Controller 0752-8303-8000-0002
PFC100 G2 0750-811x-xxxx-xxxx
PFC200 G2 0750-821x-xxx-xxx
TP600 0762-420x-8000-000x; 0762-430x-8000-000x; 0762-520x-8000-000x; 0762-530x-8000-000x; 0762-620x-8000-000x; 0762-630x-8000-000x
WP400 0762-340x

What Changed

CISA issues ICSA-26-335-01 for WAGO Web-Based Management. Low-privileged routing configuration can inject commands later processed by a root helper; a separate authorization flaw permits modification of root-owned PROFIBUS addressing and SSA settings.

What To Validate Now

Inventory. Record controller or panel model, standard or custom firmware build, WBM exposure, low-privilege accounts, fieldbus settings, process owner and a tested recovery path.
Establish applicability. Validate routing-configuration and PROFIBUS management privileges separately. A low-privileged management account is a prerequisite; inventory presence alone does not establish exposure or compromise.
Remediate. Update the affected model to supported firmware 4.10.0 (FW32) or higher. Obtain the appropriate custom firmware from WAGO support. Minimize external management exposure and isolate control networks according to the CISA recommendations.
Validate. Back up the device configuration and preserve management and network logs. Validate authorized administration, routing, PROFIBUS addressing/SSA settings and the controlled process after the supported update; retain firmware and commissioning evidence.
Retain evidence. Preserve asset and owner identifiers, the applicability decision, before-and-after versions, change approval, installation output, validation results, and any exception or rollback record.

Operational Cautions

Coordinate firmware changes and validation with OT operations; do not run disruptive exploit tests on process equipment. A firmware fix does not establish that prior unauthorized routing or fieldbus configuration changes have been removed. CISA reports no known public exploitation specifically targeting these vulnerabilities.

Evidence To Retain

Exact product, release stream, package or application version, enabled feature, environment, and accountable owner.
UTC timestamps, authority revision, approved change record, installer or package-manager output, and resulting version.
Relevant logs and monitoring evidence, test results, exceptions, compensating controls, and rollback decisions.

Related TechGeeks Resources

TechGeeks Security Notice Center
All Security Notices

Authoritative References

https://www.cisa.gov/news-events/ics-advisories/icsa-26-335-01

Correction policy: If the authority changes affected versions, fixed versions, severity, exploitation information, mitigations, or required action, TechGeeks will update this notice and its verification date.

Categories Security Notices

Tags
CISA ICS Advisory OT & Industrial Systems WAGO

Previous article

Red Hat Fixes libgsf OLE2 Parsing Overflow On RHEL 8 Support Streams New!!
12/01/2026

Next article

Red Hat Updates RHEL 9 OCI Seccomp Hook For Go Resource-Exhaustion Flaws New!!
12/01/2026

MENU
