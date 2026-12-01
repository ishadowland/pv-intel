<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://softwsp.com/guides/automationdirect-directlogic-productivity-c-more-vulnerabilities-ot-ics -->
<!-- fetched_at: 2026-12-02 07:19:01 -->
<!-- sha256: 902405ab05c7127d0e6a4f04119030ebf0fdaa59a3bdf021382672e61f4b99e8 -->

AutomationDirect PLC and C-more HMI CVEs and Fixes | SoftWSP
Skip to content
OT/ICS security
AutomationDirect vulnerabilities: DirectLOGIC, CLICK, Productivity PLCs, C-more EA9 HMIs and their programming software, fixed versions and hardening
Last updated: 2026-12-01

AutomationDirect's DirectLOGIC, CLICK and Productivity PLCs, the DirectLOGIC H2-DM1E module, C-more EA9 touch panels and the programming software for them had no CVE in CISA's KEV catalog as of 2026-12-01. CISA's advisories group their flaws into four families: weak or cleartext authentication on the PLC programming protocols, memory corruption in PLC firmware, credentials and code exposed through project files, and installer, driver and file parsing flaws in the engineering software.

Most are fixed by a named firmware or software version, but several old DirectLOGIC CPUs and the H2-DM1E module have no fix.

This guide maps the product lines, walks through 30 CVEs with the affected and fixed versions copied from CISA's republished AutomationDirect advisories, names the scorer behind every score, and ends with hardening, version checks, monitoring and a worked example. CISA publishes each advisory as a machine-readable CSAF file, for example ICSA-22-167-03 for DirectLOGIC with Ethernet . AutomationDirect's own network security considerations appendix , shipped with the CLICK user manual, sets out the defence-in-depth advice that its advisories repeat. The AutomationDirect Stride managed switches share a 2016 flaw with Red Lion Sixnet switches, covered in the Red Lion, Sixnet and Crimson guide and not repeated here.

By SoftWSP OT/ICS Desk 15 min read

Key takeaways
AutomationDirect's DirectLOGIC, CLICK and Productivity PLCs, the DirectLOGIC H2-DM1E module, C-more EA9 touch panels and the programming software for them had no CVE in CISA's KEV catalog as of 2026-12-01.
The OT security guide for small manufacturers covers the wider security programme for sites that run controllers like these.
DirectLOGIC flaws centre on the PLC password.
The 2021 CVE records narrow the product to "CLICK PLC CPU Modules: C0-1x CPUs" where CISA's advisory says CLICK PLC CPU modules in general; check C0-0x units against v3.00 too.
Which AutomationDirect products do CISA advisories cover?
CISA lists AutomationDirect as headquartered in the United States (Cumming, Georgia, in the 2017 advisory), with products deployed worldwide; the sectors named are critical manufacturing, commercial facilities and, in older advisories, information technology. CISA's 2012 advisory names the vendor as Koyo, for ECOM Ethernet modules for DirectLogic DL06, DL205 and DL405 PLCs. The product lines in this guide:

Line
Products named in the advisories
Software and firmware that carry the version

DirectLOGIC PLCs
DL05 CPUs (D0-05xx), D0-06xx CPUs, DL105 CPUs (F1-130xx), D2-230 to D2-262, D3-350, D4-430 to D4-454; H0-, H2- and H4-ECOM Ethernet modules; the H2-DM1E
CPU and module firmware; DirectSOFT programming software

Do-more
Do-more Designer software (the 2017 DLL hijacking advisory); CISA names Do-more/BRX as a newer PLC family to migrate to
Do-more Designer version

CLICK PLCs
CLICK CPU modules C0-0x and C0-1x; CLICK PLUS C2-x
CPU firmware; CLICK Programming Software

Productivity PLCs
Productivity 1000 (P1-540, P1-550), 2000 (P2-550, P2-622), 3000 (P3-530, P3-550, P3-550E, P3-622)
CPU firmware; Productivity Suite, which also contains the ProductivityService PLC simulator

C-more HMIs
C-more EA9 panels (EA9-T6CL to EA9-T15CL-R, and EA9-RHMI); C-more Micro
Panel firmware; C-more EA9 Programming Software (EA9-PGMSW), same version number

The OT security guide for small manufacturers covers the wider security programme for sites that run controllers like these.

What are the DirectLOGIC and H2-DM1E vulnerabilities?
DirectLOGIC flaws centre on the PLC password. In 2022, CISA published two advisories for the same CVE: one for the CPU serial port and one for Ethernet.

CVE
Weakness
Scores (scorer)
Affected and fixed (CISA advisory)

CVE-2012-1805
Buffer overflow in the Koyo ECOM Ethernet module through long strings in unspecified parameters
NVD Primary v2 10.0; no CNA score
H0-ECOM, H0-ECOM100, H2-ECOM, H2-ECOM-F, H2-ECOM100, H4-ECOM, H4-ECOM-F, H4-ECOM100; see note below (ICSA-12-102-02)

CVE-2022-2003
A crafted serial message or Ethernet packet makes the CPU reply with its password in cleartext
CISA (CNA) 7.7; NVD Primary 9.1
D0-06 before 2.72, DL05 before 5.41, D2-250-1 before 4.91, D2-260 before 2.71, D2-262 before 1.06, D4-454 before 1.04; fixed in those versions. Obsolete CPUs have no fix (ICSA-22-167-02, ICSA-22-167-03)

CVE-2022-2004
A crafted packet sent continuously blocks DirectSOFT and other devices (denial of service)
CISA (CNA) 7.5; NVD Primary 7.5
Same Ethernet CPU list; no fixed version named, only network mitigations (ICSA-22-167-03)

CVE-2024-43099
H2-DM1E session key can be captured and reused to hijack an authenticated session
CISA (CNA) v3.1 8.8, v4 8.7; NVD none
H2-DM1E 2.8.0 and earlier; no fix (ICSA-24-256-17)

CVE-2024-45368
H2-DM1E authentication accepts multiple distinct packets as valid
CISA (CNA) v3.1 8.8, v4 8.7; NVD none
H2-DM1E 2.8.0 and earlier; no fix

Four details matter. First, the CVSS score for CVE-2022-2003 depends on the path: CISA scores the serial variant 7.7 (local vector) in ICSA-22-167-02 and the Ethernet variant 7.5 in ICSA-22-167-03; the CVE record carries 7.7, and NVD's Primary score is 9.1. Second, the obsolete CPUs differ by advisory: the serial advisory lists D2-230, D2-240, D2-250, D3-350, D4-430, D4-440, D4-450 and all DL105 (F1-130xx) CPUs as unfixable, while the Ethernet advisory lists only D2-240, D2-250 and D4-430 to D4-450. Third, the fixed firmware adds brute-force protection: three wrong passwords lock out password entry for 3 hours, and a power cycle allows new attempts. Fourth, AutomationDirect told CISA that the H2-DM1E "can no longer be supported within the secure development lifecycle" and recommends moving to BRX, segmenting or air gapping the module, and placing it behind a StrideLinx VPN.

The 2012 Koyo ECOM advisory is older and thinner. CISA's CSAF republication of ICSA-12-102-02 lists only the companion denial of service flaw in the ECOM web server, with Koyo's statement that a patch is available for the ECOM modules and that the web server, which still has no authentication, is now disabled by default. The CVE record for CVE-2012-1805 cites the same advisory. Treat any ECOM module with its web server enabled as exposed.

What are the CLICK PLC vulnerabilities and fixed versions?
CLICK advisories have moved from plaintext passwords in 2021 to weak cryptography in 2025 and project file credentials in 2026:

CVE
Weakness
Scores (scorer)
Affected and fixed (CISA advisory)

CVE-2021-32978
Programming protocol lets an attacker read the previously entered password and lock state
CISA (CNA) 7.5; NVD Primary 7.5
CLICK PLC CPU modules before v3.00; fixed in v3.00 (ICSA-21-166-02)

CVE-2021-32980
A second programming connection is accepted while one is active
CISA (CNA) 9.8; NVD Primary 9.8
Same; fixed in v3.00

CVE-2021-32982
Passwords sent in plaintext during unlocking and project transfer
CISA (CNA) 7.5; NVD Primary 7.5
Same; fixed in v3.00

CVE-2021-32984
All programming connections get the same unlocked privileges
CISA (CNA) 9.8; NVD Primary 9.8
Same; fixed in v3.00

CVE-2021-32986
Unlocked state never times out; the PLC relocks only on power cycle or a clean disconnect
CISA (CNA) 9.8; NVD Primary 9.8
Same; fixed in v3.00

CVE-2025-55038
KOPR protocol (Remote PLC application) lets low-privilege users bypass authorization
CISA (CNA) v3.1 6.8, v4 7.6; NVD none
CLICK PLUS C0-0x, C0-1x and C2-x CPU firmware before v3.71; update to V3.80 (ICSA-25-266-01)

CVE-2025-55069
Predictable seed in the pseudo-random number generator
CISA (CNA) v3.1 8.3, v4 8.7; NVD none
Same

CVE-2025-59484
Insecure RSA implementation
CISA (CNA) v3.1 8.3, v4 8.7; NVD none
Same

CVE-2025-67652
Weakly encoded credentials exposed in the project file
CISA (CNA) 6.1; NVD none
CLICK C0-0x, C0-1x and C2-x, no version range given; update to V3.90 (ICSA-26-022-02)

CVE-2025-25051
Plaintext storage of a password, letting an attacker decrypt sensitive data and impersonate users or devices
CISA (CNA) 6.1; NVD none
Same; update to V3.90

The 2021 CVE records narrow the product to "CLICK PLC CPU Modules: C0-1x CPUs" where CISA's advisory says CLICK PLC CPU modules in general; check C0-0x units against v3.00 too. The 2025 advisory lists seven CVEs in all, including a hard-coded AES key protecting the first messages of a KOPS session and two resource exhaustion flaws on the C2-03CPU-2. Note the gap in ICSA-25-266-01: firmware before v3.71 is listed as affected, but the update named is V3.80. AutomationDirect's compensating controls in the 2025 and 2026 CLICK advisories are the same: isolate the PLC from the internet and corporate LAN, restrict physical and logical access, and keep tested backups of the PLC and its configuration.

What are the Productivity PLC and Productivity Suite vulnerabilities?
The Productivity line has the most CVEs. Cisco Talos reported 15 flaws in Productivity CPU firmware in 2024, and CISA published a further 15 in Productivity Suite in 2025 and 2026:

CVE
Weakness
Scores (scorer)
Affected and fixed (CISA advisory)

CVE-2024-21785
Leftover debug code in the Telnet diagnostic interface gives unauthorized access
Talos (CNA) 9.8; NVD none
P3-550E, P3-550, P3-530 firmware 1.2.10.9 and P2-550, P1-550, P1-540 firmware 1.2.10.10 with Productivity Suite 4.1.1.10; update Productivity Suite to 4.2.0.x or higher and the PLC firmware to the latest version (ICSA-24-144-01)

CVE-2024-23601
A crafted scan_lib.bin file leads to code execution
Talos (CNA) 9.8; NVD none
Same

CVE-2024-24962
Unauthenticated stack overflow in the programming connection's FileSelect function
Talos (CNA) 9.8; NVD none
Same

CVE-2025-61934
ProductivityService PLC simulator binds to an unrestricted IP address; unauthenticated read, write or delete of simulator data
CISA (CNA) v3.1 10.0, v4 9.3; NVD none
Productivity Suite 4.4.1.19 and earlier, and P1, P2 and P3 CPUs with software 4.4.1.19 and earlier; update to 4.5.0.x or higher and the PLC firmware to the latest version (ICSA-25-296-01)

CVE-2025-62498
ZipSlip path traversal: a tampered project runs code on the machine that opens it
CISA (CNA) v3.1 8.8, v4 8.6; NVD none
Same

CVE-2026-60063
Kernel out-of-bounds write through a crafted IOCTL request, local privilege escalation
CISA (CNA) v3.1 7.0, v4 7.3; NVD none
Productivity Suite 4.6.2.2 and earlier; fixed in 4.7.0.47 (ICSA-26-197-04)

All three Talos CVEs in the table are "Analyzed" in NVD but carry only the Talos score as Secondary, with no NVD Primary score as of 2026-12-01. The same 2024 advisory lists a write-what-where flaw in remote memory diagnostics and heap and null-byte write flaws in the CurrDir, FiBurn and FileSystem API functions; AutomationDirect's mitigation for PLCs that cannot be upgraded is to disconnect them from external networks, segment them and block traffic with firewall rules or network access control. For ICSA-25-296-01, the CVE records give a narrower range than CISA, "SW V4.2.1.9" and earlier; this guide follows CISA's 4.4.1.19. That advisory also covers a weak project password recovery mechanism, a role change by low-privileged users and five path traversal flaws in the simulator. The 2026 advisory adds out-of-bounds reads, a USB length flaw and a divide-by-zero, all local or physical.

What are the C-more EA9 HMI and programming software vulnerabilities?
C-more EA9 has six CISA advisories since 2020. Panel firmware and C-more EA9 Programming Software share version numbers, and several fixes apply to both:

CVE
Weakness
Scores (scorer)
Affected and fixed (CISA advisory)

CVE-2020-6969
Credentials and other sensitive data can be unmasked from unprotected project files
CISA advisory v3.0 10.0 (no score in the CVE record); NVD Primary 9.8
EA9 panels before 6.53; upgrade to 6.53 (ICSA-20-035-01)

CVE-2022-2005
HMI web server transports credentials insecurely
CISA (CNA) 7.5; NVD Primary 7.5
EA9 panels and EA9-PGMSW before 6.73; fixed in 6.73, which adds TLS options for the web server (ICSA-22-167-01)

CVE-2022-2006
DLL hijacking in the programming software installer
CISA (CNA) 7.8; NVD Primary 7.8
Same; fixed in 6.73

CVE-2024-25136
Path traversal through a relative path in the URL
CISA (CNA) 7.5; NVD none
EA9 panels and EA9-PGMSW 6.77 and earlier; update to V6.78 or later (ICSA-24-086-01)

CVE-2024-25138
Credentials stored as plain text on the device
CISA (CNA) 6.5; NVD none
Same

CVE-2024-11609
Stack overflow when parsing an EAP9 file
ZDI (CNA) v3.0 7.8; NVD none
C-More EA9 Programming Software 6.78 and earlier; update to V6.79 (ICSA-24-340-01)

CVE-2025-0960
A function whose bounds checks can be skipped allows denial of service or remote code execution
CISA (CNA) v3.1 9.8, v4 9.3; NVD none
EA9 panels v6.79 and earlier; update software and firmware to V6.80 (ICSA-25-035-08)

CVE-2026-127280
Heap buffer overrun while opening a crafted project file
CISA (CNA) v3.1 7.8, v4 8.4; NVD none
C-More EA9 Programming Software V6.80 and earlier; update to V6.81 (ICSA-26-328-01)

AutomationDirect's own product advisory PA-CM-011 , issued 10 May 2022, is the vendor source for the two 2022 flaws: it describes the installer DLL hijacking and the credential transport flaw, lists the same panel part numbers and asks owners to update both EA9-PGMSW and panel firmware to 6.73. CISA adds that the web server can be disabled from the programming software. The ZDI advisory ZDI-24-1673 for CVE-2024-11609 says user interaction is required: the target must visit a malicious page or open a malicious file, and the flaw sits in the parsing of EAP9 files. ICSA-24-086-01 also lists a stack overflow in the panel, scored 4.3 by CISA, that leads to denial of service.

Which older programming software flaws still matter?
One 2017 advisory, ICSA-17-313-01 (Update B), covers DLL hijacking (CVE-2017-14020) across seven AutomationDirect software packages. CISA scores it CVSS v3.0 6.7; the CVE record has no score, and NVD's Primary score is v3.0 7.8. The fixed versions show the naming of each package:

Package
Affected
Fixed

CLICK Programming Software (C0-PGMSW)
2.10 and earlier
2.11

C-More Programming Software (EA9-PGMSW)
6.30 and earlier
6.32

C-More Micro Programming Software (EA-PGMSW)
4.20.01.0 and earlier
4.21

DirectSOFT
6.1 and earlier
6.2

Do-more Designer (DM-PGMSW)
2.0.3 and earlier
2.2.1

GS Drives configuration software (GSOFT)
4.0.6 and earlier
4.0.7

SL-Soft SOLO temperature controller configuration software
1.1.0.5 and earlier
1.1.0.6

Engineering workstations that have never been rebuilt can still carry these versions. Two more AutomationDirect advisories fall outside the PLC and HMI lines: Stride Modbus Field I/O modules (ICSA-22-202-05), some of which must be returned for replacement, and the MB-Gateway (ICSA-25-140-09), which has no fix and should be replaced.

Which AutomationDirect products have no fix to install?
Record these as open findings with compensating controls, not as patch tickets:

1 Obsolete DirectLOGIC CPUs (D2-230, D2-240, D2-250, D3-350, D4-430, D4-440, D4-450 and DL105 F1-130xx) for CVE-2022-2003.
2 All Ethernet DirectLOGIC CPUs for CVE-2022-2004 ICSA-22-167-03 names network mitigations only.
3 H2-DM1E 2.8.0 and earlier for CVE-2024-43099 and CVE-2024-45368; migrate to BRX.
4 ECOM modules with the web server enabled , since the web server has no authentication.
5 MB-Gateway , which AutomationDirect says cannot get proper access control and recommends replacing with the EKI-1221-CE.
How do you harden AutomationDirect PLCs and HMIs?
Work from AutomationDirect's and CISA's own mitigations:

1 Update to the named versions: DirectLOGIC CPU firmware per model, CLICK and CLICK PLUS to V3.90, Productivity Suite to 4.7.0.47 with current PLC firmware, and C-more EA9 programming software and panels to V6.81 and V6.80 or later.
2 Keep PLCs and HMIs off the internet and the corporate LAN Most AutomationDirect remediations since 2024 repeat this, and the vendor's security considerations appendix asks for firewalls, isolation from business networks and VPNs for remote access.
3 Disable the C-more EA9 web server if you do not use it, and enable the TLS options from 6.73 if you do.
4 Protect project files CVE-2020-6969, CVE-2025-67652 and CVE-2025-62498 all turn a project file into a credential leak or a code execution path; store projects in access-controlled locations and open only files from trusted sources.
5 Close the ProductivityService simulator on workstations where it is not needed, since CVE-2025-61934 binds it to an unrestricted IP address.
6 Harden engineering workstations : application allowlisting, endpoint protection, host firewalls and logging, as AutomationDirect lists in ICSA-24-340-01, ICSA-25-035-08 and ICSA-26-197-04.
7 End programming sessions cleanly on CLICK CPUs below v3.00, because CVE-2021-32986 leaves the PLC unlocked until a clean disconnect or power cycle.
The Rockwell Logix controller guide and the Unitronics Vision and UniStream guide cover similar PLC programming protocol risks on other brands.

How do you check which version an AutomationDirect device runs?
The advisories mix firmware and software versions, so record both for each device:

1 DirectLOGIC: CPU part number and firmware , for example D0-06DD1 at 2.72 or D2-260 at 2.71. The part number alone tells you whether the CPU is in the unfixable list.
2 CLICK: CPU family (C0-0x, C0-1x or C2-x) and firmware , against v3.00, v3.71, V3.80 and V3.90, plus the CLICK Programming Software version on the workstation.
3 Productivity: CPU model, firmware (four parts, such as 1.2.10.9) and Productivity Suite version (4.4.1.19, 4.7.0.47). CISA's 2024 advisory gives both numbers for each CPU.
4 C-more EA9: panel model, firmware and EA9-PGMSW version , which should match.
5 Do-more: H2-DM1E firmware , and Do-more Designer on the workstation.
6 Do not rely on NVD alone As of 2026-12-01, 18 of the 30 CVEs here had no NVD Primary score, and the CVE records for CVE-2021-32980 and CVE-2025-61934 give narrower product or version ranges than CISA's advisories.
How do you monitor AutomationDirect PLCs and HMIs?
Baseline which hosts talk to each PLC and HMI, then alert on changes. CISA's AutomationDirect advisories describe the attack paths by protocol function, such as the programming connection, the Telnet diagnostic interface, the KOPR and KOPS protocols and the HMI web server, without naming port numbers, so take ports from your own baseline:

New hosts opening programming sessions to DirectLOGIC, CLICK or Productivity CPUs, which fits CVE-2021-32980, CVE-2022-2003 and CVE-2024-24962.

Repeated or continuous connections to a DirectLOGIC CPU, which fits the denial of service in CVE-2022-2004.

Telnet sessions to Productivity CPUs, which fits CVE-2024-21785.

Web sessions to C-more EA9 panels from outside the operator network, which fits CVE-2022-2005, CVE-2024-25136 and CVE-2025-0960.

Remote connections to engineering workstations running Productivity Suite, which fits CVE-2025-61934.

Rank what you find with the KEV and EPSS prioritization guide : none of these CVEs is in KEV, and the highest EPSS score in this guide is 0.05419 (CVE-2012-1805, dated 2026-11-30).

Worked example: what does a review of a packaging line find?
Synthetic example, not a real site. A packaging machine builder's customer runs a line with a DL06 (D0-06DR) at firmware 2.60, a D2-250 in an older palletizer, two CLICK PLUS C2-x CPUs at v3.60, a Productivity P2-550 with Productivity Suite 4.4.1.19 on the engineering laptop, and two C-more EA9-T10CL panels at 6.77 with the web server on.

Observation
Why it matters
Action

D0-06DR firmware 2.60
CVE-2022-2003 is open
Update to 2.72 or later

D2-250 in the palletizer
Obsolete; CVE-2022-2003 cannot be fixed
Isolate it and plan a D2-262 or newer controller

CLICK PLUS v3.60
CVE-2025-55038, CVE-2025-59484, CVE-2025-25051 and others are open
Update to V3.90

Productivity Suite 4.4.1.19 with the simulator on
CVE-2025-61934 exposes the simulator to the network
Update to 4.7.0.47 and the P2-550 firmware to the latest

C-more EA9 6.77, web server on
CVE-2024-25136 and CVE-2025-0960 are open
Update panels and EA9-PGMSW to V6.80 or later, or turn the web server off

Where does passive monitoring fit in an AutomationDirect review?
A passive capture shows who talks to PLCs, HMIs and engineering workstations without logging in to anything. SoftWSP's OT Snapshot reads Zeek and ICSNPP logs from a mirror-port recording and builds a host-by-port inventory at connection level, and lists remote-access sessions that cross from outside the private address range. It does not decode AutomationDirect programming protocols, KOPR or KOPS messages, and it does not read firmware versions from traffic. Component and version identification comes from the asset lists, software inventories and firmware files you share. SoftWSP matches the versions found against CVE, CISA KEV and FIRST EPSS data, and an engineer reviews the AI-written summary before it reaches you.

What are the common pitfalls?

Updating C-more EA9 Programming Software and leaving panel firmware on the old version, or the reverse.

Reading "fixed in V3.80" as covering the 2026 CLICK credential flaws, which need V3.90.

Treating the H2-DM1E or an obsolete DirectLOGIC CPU as patchable.

Trusting a single score: NVD rates CVE-2022-2003 at 9.1 where CISA says 7.7, and CVE-2017-14020 at 7.8 where CISA says 6.7, while most 2024 and later CVEs have only the CNA's score.

Opening project files from email or USB drives on engineering workstations, the path for CVE-2024-11609, CVE-2025-62498 and CVE-2026-127280.

This guide draws on CISA ICS advisories ICSA-12-102-02, ICSA-17-313-01, ICSA-20-035-01, ICSA-21-166-02, ICSA-22-167-01, ICSA-22-167-02, ICSA-22-167-03, ICSA-22-202-05, ICSA-24-086-01, ICSA-24-144-01, ICSA-24-256-17, ICSA-24-340-01, ICSA-25-035-08, ICSA-25-140-09, ICSA-25-266-01, ICSA-25-296-01, ICSA-26-022-02, ICSA-26-197-04 and ICSA-26-328-01 and their CSAF records, which republish AutomationDirect's security advisories; AutomationDirect product advisory PA-CM-011; ZDI-24-1673; NVD and CVE.org records; CISA KEV and FIRST EPSS, all checked as of 2026-12-01.

Put this guide to work
Service OT Snapshot Shop-floor inventory from a passive capture. See the service Scoring CVSS v3.1 / v4.0 calculator Score a vulnerability under CVSS v3.1 and v4.0 Base metrics side by side and get the vector string. Runs in your browser; nothing is uploaded. Free

Frequently asked questions
Are any AutomationDirect vulnerabilities in the CISA KEV catalog? No. As of 2026-12-01, CISA's Known Exploited Vulnerabilities catalog (version 2026.11.30, 1,810 entries) has no entry with AutomationDirect or Koyo as the vendor, and none of the 30 CVEs in this guide is listed. The highest FIRST EPSS score among them, dated 2026-11-30, is 0.05419 for CVE-2012-1805, the 2012 buffer overflow in Koyo ECOM Ethernet modules for DirectLOGIC PLCs. The next highest are 0.02374 for the C-more EA9 project file credential flaw CVE-2020-6969 and 0.01479 for the C-more EA9 HMI bounds-check flaw CVE-2025-0960.
Which DirectLOGIC CPUs cannot be fixed? CISA's ICSA-22-167-02 and ICSA-22-167-03 say the D2-230, D2-240 and D2-250, the D3-350, the D4-430, D4-440 and D4-450, and all DL105 CPUs (F1-130xx) are obsolete and cannot be upgraded, so the password disclosure flaw CVE-2022-2003 stays open on them. AutomationDirect recommends moving to a D2-262 or D4-454, or to the CLICK, Do-more/BRX or Productivity families. The H2-DM1E module, listed by CISA as DirectLogic H2-DM1E 2.8.0 and earlier, also has no fix for CVE-2024-43099 and CVE-2024-45368; AutomationDirect recommends the BRX platform.
Which C-more EA9 version should I run? As of 2026-12-01, the newest CISA advisory, ICSA-26-328-01 (24 November 2026), names C-More EA9 Programming Software V6.81 as the fix for the project file heap overrun CVE-2026-127280 in V6.80 and earlier. The newest panel firmware fix in a CISA advisory is V6.80, for CVE-2025-0960 in panels running v6.79 and earlier (ICSA-25-035-08). AutomationDirect's advisories give one version number for both the programming software and the panel firmware, so update both.
Does the CLICK PLUS V3.80 update fix every CLICK flaw? No. V3.80 is the fix that ICSA-25-266-01 names for seven CLICK PLUS flaws in firmware before v3.71, including the hard-coded AES key that protects the first messages of a KOPS session and an insecure RSA implementation. A later advisory, ICSA-26-022-02 (22 January 2026), covers two credential storage flaws in CLICK C0-0x, C0-1x and C2-x CPUs and names V3.90 as the update. The older CLICK CPU module flaws from 2021 are fixed in firmware v3.00.
Are the Productivity Suite flaws in the PLC or on the engineering workstation? Both, depending on the advisory. The 2024 flaws in ICSA-24-144-01 are in the PLC firmware's programming software connection and Telnet diagnostic interface on Productivity 1000, 2000 and 3000 CPUs. The 2025 flaws in ICSA-25-296-01 are mostly in Productivity Suite and its ProductivityService PLC simulator on the workstation, and the 2026 flaws in ICSA-26-197-04 are local kernel driver flaws in Productivity Suite 4.6.2.2 and earlier, fixed in 4.7.0.47.

Sources
AutomationDirect: Security Considerations for Control Systems Networks (CLICK user manual, Appendix A)
AutomationDirect Product Advisory PA-CM-011: C-more EA9 Installer and Web Server Vulnerabilities
AutomationDirect: Security Advisories (community portal)
CISA CSAF: ICSA-12-102-02 Koyo Ecom Modules Vulnerabilities
CISA CSAF: ICSA-17-313-01 AutomationDirect CLICK, C-More, C-More Micro, Do-more Designer, GS Drives, SL-Soft SOLO, DirectSOFT (Update B)
CISA CSAF: ICSA-20-035-01 AutomationDirect C-More Touch Panels
CISA CSAF: ICSA-21-166-02 Automation Direct CLICK PLC CPU Modules
CISA CSAF: ICSA-22-167-01 AutomationDirect C-More EA9 HMI
CISA CSAF: ICSA-22-167-02 AutomationDirect DirectLOGIC with Serial Communication
CISA CSAF: ICSA-22-167-03 AutomationDirect DirectLOGIC with Ethernet
CISA CSAF: ICSA-24-086-01 AutomationDirect C-MORE EA9 HMI
CISA CSAF: ICSA-24-144-01 AutomationDirect Productivity PLCs
CISA CSAF: ICSA-24-256-17 AutomationDirect DirectLogic H2-DM1E
CISA CSAF: ICSA-24-340-01 AutomationDirect C-More EA9 Programming Software
CISA CSAF: ICSA-25-035-08 AutomationDirect C-more EA9 HMI
CISA CSAF: ICSA-25-266-01 AutomationDirect CLICK PLUS
CISA CSAF: ICSA-25-296-01 AutomationDirect Productivity Suite
CISA CSAF: ICSA-26-022-02 AutomationDirect CLICK Programmable Logic Controller
CISA CSAF: ICSA-26-197-04 AutomationDirect Productivity Suite
CISA CSAF: ICSA-26-328-01 AutomationDirect C-More EA9 Programming Software
Zero Day Initiative: ZDI-24-1673 AutomationDirect C-More EA9 EAP9 File Parsing Stack-based Buffer Overflow
NVD: CVE-2022-2003 (DirectLOGIC password disclosure)
NVD: CVE-2020-6969 (C-More EA9 project file credentials)
CVE.org record (API): CVE-2026-127280 (C-More EA9 Programming Software heap overrun)
CISA Known Exploited Vulnerabilities catalog
FIRST: Exploit Prediction Scoring System (EPSS)
About this guide
SoftWSP OT/ICS Desk
Covers the OT/ICS security cluster: 111 guides.
Pillar guide: NIST SP 800-82 Rev. 3: the Guide to Operational Technology (OT) Security, explained
Industry: Industrial Automation OEMs
Talk to an expert
Huy Nguyen (David)
Founder & CEO, Netbase JSC
WhatsApp hello@softwsp.com

Was this guide helpful? Yes No In this cluster
AVEVA vulnerabilities: InTouch HMI, System Platform, Historian, SuiteLink, PI System, Edge and Plant SCADA, fixed versions and hardening AVEVA InTouch, System Platform, Historian, SuiteLink, PI Server, Edge and Plant SCADA in OT: CVEs, fixed versions, ports, KEV and EPSS status, mitigations. BACnet protocol security: why building automation runs unauthenticated, and what BACnet/SC changes BACnet/IP, the protocol behind most commercial building automation, broadcasts commands in plaintext with no authentication by default. What ASHRAE Addendum 135-2016bj's BACnet/SC actually fixes, and what a decade of CISA advisories against Siemens, KMC Controls and SCADA Engine shows about where BACnet deployments actually fail. Beckhoff TwinCAT ADS protocol security: AMS routes, ports, CVEs and hardening How Beckhoff ADS/AMS reaches TwinCAT PLC runtimes on TCP 48898 and UDP 48899, why routes are the only gate, the CVE families, fixes and Secure ADS. B&R Industrial Automation vulnerabilities: Automation Runtime on X20, X90 and Automation PC, Automation Studio, mapp, APROL, VC4, PVI and SDM, fixed versions and hardening B&R (ABB) Automation Runtime, Automation Studio, mapp, APROL, VC4, PVI and SDM security: CVE families, fixed versions, ports, KEV and EPSS, mitigations.
Questions about this page?
hello@softwsp.com Chat with David on WhatsApp

AutomationDirect vulnerabilities: DirectLOGIC, CLICK, Productivity PLCs, C-more EA9 HMIs and their programming software, fixed versions and hardening

Get a passive read on who reaches your PLCs, HMIs and engineering workstations Chat with David on WhatsApp
