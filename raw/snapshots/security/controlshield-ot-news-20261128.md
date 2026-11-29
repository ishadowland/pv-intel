<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://www.controlshield.co.uk/news -->
<!-- fetched_at: 2026-11-29 07:13:38 -->
<!-- sha256: efdfe72a03a0c79a892d1448fd76eb35cd53afc2c7e513f2beb57605132184fa -->

OT & ICS Security News and Vulnerabilities | ControlShield

Skip to main content News OT cyber security news
New ICS vulnerabilities, vendor advisories and OT security incidents, summarised for operators and linked to the original source. For longer reads, see our blog .
Subscribe by RSS Get News by email
CISA adds three Danfoss AK-SM 800A flaws to exploited list as a new critical flaw awaits a fix
On 25 Nov 2026 CISA added three Danfoss AK-SM 800A flaws to its Known Exploited Vulnerabilities catalogue, based on evidence of active exploitation: an authentication bypass that leaks internal IP addresses, usernames and store names, a path traversal that lets an attacker read system files through the XML interface, and an input-validation flaw that lets a remote attacker run arbitrary commands. Fixes for all three already exist.
Ross O'Brien · 27 November 2026

ABB fixes critical Linux kernel flaw in ACF5000 LCS/CCUS gas analysers
ABB has published advisory 3KXG141034R4801 for a use-after-free flaw in the Linux kernel IPv4 TCP stack used in the ACF5000 LCS and ACF5000 CCUS analysers. An attacker with network access to a listening TCP port can crash the kernel by sending crafted IPv4 TCP packets with IP options.
Ross O'Brien · 27 November 2026

Schneider Electric lists energy and data centre products hit by Java4Shell, with fixes still pending for some
Schneider Electric has published security notification SEVD-2026-328-01 on the Java4Shell flaw, CVE-2026-114938, in Oracle Java SE and OpenJDK, and is still checking its products. It is a heap-based buffer overflow that an unauthenticated attacker with network access could use to take over affected Java components, although Schneider describes it as difficult to exploit.
Ross O'Brien · 27 November 2026

Siemens says NGINX2Root flaws affect Industrial Edge devices, with no fix yet
Siemens ProductCERT has published an interim advisory, SSA-935812, on the effect of the NGINX2Root vulnerabilities in NGINX on its Industrial Edge platform. Five CVEs, each rated CVSS v3.1 8.1, can let a remote unauthenticated attacker crash or corrupt an NGINX worker process.
Ross O'Brien · 24 November 2026

Dorsett Controls fixes InfoScan flaws used by water and wastewater operators
CISA has published ICSA-26-321-01 for Dorsett Controls InfoScan, a product CISA lists in the water and wastewater sector and as deployed worldwide. The flaws include improper TLS certificate validation in the Electron desktop client, a hard-coded cryptographic key, missing authentication for a critical function, and exposure of sensitive system information.
Ross O'Brien · 23 November 2026

OpenPLC Runtime flaw lets attackers create unauthenticated admin accounts; update to 4.3.0
CISA has published ICSA-26-323-01 for Autonomy Logic OpenPLC Runtime. A race condition (CVE-2026-126088) lets several concurrent requests pass the check for existing users before any user is saved, so several unauthenticated admin accounts can be created.
Ross O'Brien · 23 November 2026

Siemens confirms "Java4Shell" Java flaw affects Industrial Edge Management and Siveillance Control, with no fix yet
On 17 November 2026 OpenJDK released fixes for CVE-2026-114938, known as "Java4Shell", a heap-based out-of-bounds write in the hardware-accelerated Base64 decoder of the HotSpot JVM. Siemens says it could let a remote, unauthenticated attacker corrupt memory and possibly run arbitrary code.
Ross O'Brien · 20 November 2026

ABB releases patches for Node2Shell and a Linux kernel flaw in ABB Ability OPTIMAX
On 11 Nov 2026 ABB published two advisories for ABB Ability OPTIMAX, its software suite for energy, emissions and process optimisation. 4JXD000118 covers CVE-2026-111497 ("Node2Shell") in the Brotli library in OPTIMAX's DON-Runtime and Node-RED components.
Ross O'Brien · 13 November 2026

Siemens warns of NTLM relay flaw in SIMATIC WinCC, PCS 7 and Process Historian
On 10 Nov 2026 Siemens published SSA-970803 for CVE-2026-58114, a weak authentication flaw in SIMATIC SCADA and PCS 7 systems. Siemens says the systems do not properly secure remote user authentication that uses the deprecated NTLM protocol.
Ross O'Brien · 13 November 2026

Siemens: Node2Shell affects Opcenter MES, Teamcenter and other software products, with no fixes yet
Siemens also published SSA-678870 on 10 Nov 2026, covering Siemens software products affected by CVE-2026-111497 ("Node2Shell"), CVSS v3.1 9.8. Every product listed as affected currently has no fix, and Siemens says it is preparing fixes.
Ross O'Brien · 13 November 2026

Siemens lists WinCC, TIA Administrator and UMC among industrial products hit by Node2Shell
On 10 Nov 2026 Siemens published SSA-242944, covering Siemens industrial products affected by CVE-2026-111497 ("Node2Shell"), the out-of-bounds write in the Brotli decoder bundled with Node.js. Siemens rates it CVSS v3.1 9.8: a remote, unauthenticated attacker could corrupt memory and potentially run arbitrary code.
Ross O'Brien · 13 November 2026

France attributes sabotage of refrigeration controllers at about 700 retail sites to Iran's IRGC
On 9 Nov 2026 CERT-FR published report CERTFR-2026-CTI-009 from France's cyber crisis coordination centre (C4: ANSSI, COMCYBER, DGA, DGSE, DGSI). It attributes an attack on the night of 11 to 12 Oct 2026 to the Shahid Kaveh unit of the IRGC Electronic and Cyber Centre, the unit behind the CyberAveng3rs persona.
Ross O'Brien · 10 November 2026

ABB warns IPEC Standalone iSM servers are affected by PHP2Shell and NTFS-3G flaws
ABB published advisory 4TLB000837 revision A on 6 Nov 2026 for IPEC Standalone iSM local servers. They contain third-party PHP and NTFS-3G components with ten vulnerabilities, led by the PHP2Shell flaws CVE-2026-109618 (CVSS v3.1 9.8) and CVE-2026-109619 (8.1).
Ross O'Brien · 10 November 2026

ABB adds Netcon GW502-iM to PHP2Shell advisory and releases fix for Netcon 200
ABB published revision B of advisory 2NGA003256 on 6 Nov 2026 (first issued 30 Oct 2026). It adds the Netcon GW502-iM to the products affected by the "PHP2Shell" flaws, CVE-2026-109618 (CVSS v3.1 9.8) and CVE-2026-109619 (CVSS v3.1 8.1), in the PHP-based WebGUI.
Ross O'Brien · 10 November 2026

Siemens adds Gridscale X PSS®E and DSA power system software to Node2Shell advisory
On 6 Nov 2026 Siemens updated SSA-045512 to version 1.2 to list Gridscale X PSS®E and Gridscale X DSA as affected by CVE-2026-111497 ("Node2Shell"). This is the same advisory that added the Desigo CC family on 4 Nov.
Ross O'Brien · 10 November 2026

Siemens releases fixes for Node2Shell in Industrial Edge management applications
Siemens updated SSA-443410 to version 1.1 on 6 Nov 2026, adding fixed versions for five Industrial Edge management applications affected by CVE-2026-111497 ("Node2Shell"), the buffer overflow in the Google Brotli decoder. It also added DataXess Configurator to the affected list.
Ross O'Brien · 10 November 2026

ABB updates APROL advisory for actively exploited PHP2Shell flaws
B&R, part of the ABB Group, published SA26P015 revision 1.1 on 3 Nov 2026 for CVE-2026-109618 and CVE-2026-109619 (PHP2Shell) in APROL. An attacker who can reach an affected system node over the network may be able to run code remotely.
Ross O'Brien · 6 November 2026

CISA publishes critical advisory for Subnet Solutions PowerSYSTEM Center
CISA published ICSA-26-307-01 on 3 Nov 2026 for Subnet Solutions PowerSYSTEM Center. CVE-2026-63017 is an incorrect authorization flaw that lets a low-privileged authenticated user reach administrator resources.
Ross O'Brien · 6 November 2026

ABB warns Advanced Batch Management users of Node2Shell; manual Node.js update required
ABB published advisory 4JNO000550-1189 revision A, dated 3 Nov 2026, for CVE-2026-111497 (Node2Shell) in Advanced Batch Management. ABM uses Node.js to run Node-RED, and the default runtimes in ABM 1.0 to 1.2.1 are affected.
Ross O'Brien · 6 November 2026

Siemens updates advisory for missing authentication in Node-RED on SIMATIC IoT2050
Siemens ProductCERT updated SSA-834709 on 4 Nov 2026 (V1.1) to add three more IoT2050 variants to the Advanced model it first disclosed in August. CVE-2026-58115 is a missing authentication flaw in the Node-RED HTTP interface.
Ross O'Brien · 6 November 2026

Siemens adds Desigo CC building management to Node2Shell advisory
On 4 Nov 2026 Siemens updated SSA-045512 (V1.1) to list the Desigo CC family, V8 and V9, as affected by CVE-2026-111497 ("Node2Shell"), the out-of-bounds write in the Google Brotli decoder.
Ross O'Brien · 6 November 2026

Belden fixes critical PHP flaws in macmon and NRSW
CERT-FR issued an advisory on 2 Nov 2026 covering Belden's bulletin from 22 Oct 2026 on critical PHP vulnerabilities in macmon and NRSW.
Ross O'Brien · 3 November 2026

Two more exploited Ivanti Connect Secure flaws added to CISA KEV
On 30 Oct 2026 CISA added CVE-2026-118527 (predictable identifiers that let an authenticated attacker upload files to a known location) and CVE-2026-111357 (missing authentication that allows privilege escalation) to its KEV catalogue.
Ross O'Brien · 3 November 2026

Siemens gives mitigations for exploited Node2Shell flaw in Industrial Edge and RUGGEDCOM APE1808
Siemens ProductCERT published three advisories on 30 Oct 2026 for CVE-2026-111497 ("Node2Shell"), an out-of-bounds write in the Google Brotli decoder (versions 1.0.3 to 1.2.0).
Ross O'Brien · 3 November 2026

ABB warns ASPECT building management systems are exposed to actively exploited PHP flaws
ABB updated its advisory for the ASPECT building management system family on 29 October 2026 (Revision B).
Ross O'Brien · 30 October 2026

Critical memory flaws in EPICS Base control software fixed in 7.0.11
CISA published an advisory on 27 October 2026 for EPICS Base, the open-source control system framework.
Ross O'Brien · 30 October 2026

Exploited PHP flaws added to CISA's Known Exploited Vulnerabilities catalogue
Two critical flaws in PHP, known as "php2shell", let an attacker run code remotely without logging in.
Ross O'Brien · 30 October 2026

Mitsubishi Electric ICONICS GENESIS SCADA products affected by multiple vulnerabilities
CISA republished a Mitsubishi Electric advisory for the ICONICS GENESIS family on 27 October and revised it on 29 October.
Ross O'Brien · 30 October 2026

Siemens flags flaws in SIMATIC S7-1500 PLC web server and WinCC
CISA republished two Siemens advisories on 22 October.
Ross O'Brien · 30 October 2026

Hitachi Energy releases fixes for TRO600 and CoreTec products
Hitachi Energy published two advisories on 27 October, which CISA republished on 29 October.
Ross O'Brien · 30 October 2026

Moxa fixes remote access client flaw and gives mitigations for end-of-life cellular gateway
Moxa released advisory MPSA-269510 on 27 October.
Ross O'Brien · 30 October 2026

Nothing matches these filters. Clear all filters

OT security news, in your inbox
OT and ICS security news by email: new ControlShield News items, sent once a week only when there's something new. Unsubscribe any time.
