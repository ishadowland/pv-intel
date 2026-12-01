<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-335-01 -->
<!-- fetched_at: 2026-12-02 07:11:55 -->
<!-- sha256: 409dd1f4f3e14e50a809e51754099c5327918610daf2cc540dbd908e52a3739a -->

WAGO OS Linux | CISA

Skip to main content

Official websites use .gov

A .gov website belongs to an official government organization in the United States.

Secure .gov websites use HTTPS

A lock ( Lock A locked padlock ) or https:// means you’ve safely connected to the .gov website. Share sensitive information only on official, secure websites.

Search

Menu

Share:

Opens in a new window

Opens in a new window

Opens in a new window

ICS Advisory

WAGO OS Linux

Release Date
December 01, 2026

Alert Code
ICSA-26-335-01

Related topics:

Industrial Control System Vulnerabilities
,
Industrial Control Systems

View CSAF

Summary

Successful exploitation of these vulnerabilities could allow a low-privileged remote attacker to inject shell commands into routing parameters or to modify root-owned PROFIBUS parameters, including device addressing and SSA settings.

The following versions of WAGO OS Linux are affected:

custom wago_os_linux <4.10.0 (70) installed on CC100 0751-9x01 (CVE-2026-80466, CVE-2026-88850)

custom wago_os_linux <4.10.0 (70) installed on Edge Controller 0752-8303-8000-0002 (CVE-2026-80466, CVE-2026-88850)

custom wago_os_linux <4.10.0 (70) installed on PFC100 G2 0750-811x-xxxx-xxxx (CVE-2026-80466, CVE-2026-88850)

custom wago_os_linux <4.10.0 (70) installed on PFC200 G2 0750-821x-xxx-xxx (CVE-2026-80466, CVE-2026-88850)

custom wago_os_linux <4.10.0 (70) installed on TP600 0762-420x-8000-000x, 0762-430x-8000-000x, 0762-520x-8000-000x, 0762-530x-8000-000x, 0762-620x-8000-000x, 0762-630x-8000-000x (CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850)

custom wago_os_linux <4.10.0 (70) installed on WP400 0762-340x (CVE-2026-80466, CVE-2026-88850)

wago_os_linux <4.10.0 (FW32) installed on CC100 0751-9x01 (CVE-2026-80466, CVE-2026-88850)

wago_os_linux <4.10.0 (FW32) installed on Edge Controller 0752-8303-8000-0002 (CVE-2026-80466, CVE-2026-88850)

wago_os_linux <4.10.0 (FW32) installed on PFC100 G2 0750-811x-xxxx-xxxx (CVE-2026-80466, CVE-2026-88850)

wago_os_linux <4.10.0 (FW32) installed on PFC200 G2 0750-821x-xxx-xxx (CVE-2026-80466, CVE-2026-88850)

wago_os_linux <4.10.0 (FW32) installed on TP600 0762-420x-8000-000x, 0762-430x-8000-000x, 0762-520x-8000-000x, 0762-530x-8000-000x, 0762-620x-8000-000x, 0762-630x-8000-000x (CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850)

wago_os_linux <4.10.0 (FW32) installed on WP400 0762-340x (CVE-2026-80466, CVE-2026-88850)

CVSS
Vendor
Equipment

v3 8.8
WAGO
custom wago_os_linux <4.10.0 (70) installed on CC100

2 Vulnerabilities

Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection'), Missing Authorization

Background

Critical Infrastructure Sectors: Chemical, Critical Manufacturing, Commercial Facilities, Energy, Transportation Systems, Water and Wastewater Systems

Countries/Areas Deployed: Worldwide

Company Headquarters Location: Germany

Vulnerabilities

Expand All +

CVE-2026-80466

A vulnerability in the Web-Based Management (WBM) routing configuration allows a low-privileged remote attacker to inject shell commands into routing parameters. Due to insufficient input validation, these values are stored in a configuration file and later processed by a privileged root helper script.

Read More

22 Affected Products

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-420x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-430x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-520x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-530x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-620x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-630x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on CC100 0751-9x01

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on Edge Controller 0752-8303-8000-0002

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on PFC100 G2 0750-811x-xxxx-xxxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on PFC200 G2 0750-821x-xxx-xxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-420x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-430x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-520x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-530x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-620x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-630x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on WP400 0762-340x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on CC100 0751-9x01

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on Edge Controller 0752-8303-8000-0002

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on PFC100 G2 0750-811x-xxxx-xxxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on PFC200 G2 0750-821x-xxx-xxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on WP400 0762-340x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

Additional Metrics

Relevant CWE: CWE-78 Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')

CVSS Version
Base Score
Base Severity
Vector String

3.1
8.8
HIGH
CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H

4.0
8.7
HIGH
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-88850

The Web-Based Management (WBM) authorization model does not properly enforce permissions for all PROFIBUS configuration operations. A low-privileged remote attacker can abuse an exposed configuration function to modify root-owned PROFIBUS parameters, including device addressing and SSA settings. This allows unauthorized changes to fieldbus-related configuration and violates the intended privilege boundaries within the management interface.

Read More

44 Affected Products

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-420x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-430x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-520x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-530x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-620x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-630x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on CC100 0751-9x01

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on Edge Controller 0752-8303-8000-0002

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on PFC100 G2 0750-811x-xxxx-xxxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on PFC200 G2 0750-821x-xxx-xxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-420x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-430x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-520x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-530x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-620x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-630x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on WP400 0762-340x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on CC100 0751-9x01

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on Edge Controller 0752-8303-8000-0002

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on PFC100 G2 0750-811x-xxxx-xxxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on PFC200 G2 0750-821x-xxx-xxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on WP400 0762-340x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on WP400 0762-340x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on CC100 0751-9x01

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on Edge Controller 0752-8303-8000-0002

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on PFC100 G2 0750-811x-xxxx-xxxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on PFC200 G2 0750-821x-xxx-xxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-420x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-430x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-520x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-530x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-620x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on TP600 0762-630x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO custom wago_os_linux <4.10.0 (70) installed on WP400 0762-340x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on CC100 0751-9x01

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on Edge Controller 0752-8303-8000-0002

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on PFC100 G2 0750-811x-xxxx-xxxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on PFC200 G2 0750-821x-xxx-xxx

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-420x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-430x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-520x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-530x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-620x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

WAGO wago_os_linux <4.10.0 (FW32) installed on TP600 0762-630x-8000-000x

Product Status: known_affected

Remediations

Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

Additional Metrics

Relevant CWE: CWE-862 Missing Authorization

CVSS Version
Base Score
Base Severity
Vector String

3.1
8.1
HIGH
CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:H

4.0
7.2
HIGH
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:H/VA:H/SC:N/SI:N/SA:N

View CVE Details

Acknowledgments

Ievgen Bondarenko reported these vulnerabilities to CISA.

CERT@VDE coordinated with WAGO.

Recommended Practices

CISA recommends users take defensive measures to minimize the risk of exploitation of these vulnerabilities.

Minimize network exposure for all control system devices and/or systems, ensuring they are not accessible from the internet .

Locate control system networks and remote devices behind firewalls and isolating them from business networks.

When remote access is required, use more secure methods, such as Virtual Private Networks (VPNs), recognizing VPNs may have vulnerabilities and should be updated to the most current version available. Also recognize VPN is only as secure as the connected devices.

CISA reminds organizations to perform proper impact analysis and risk assessment prior to deploying defensive measures.

CISA also provides a section for control systems security recommended practices on the ICS webpage on cisa.gov/ics . Several CISA products detailing cyber defense best practices are available for reading and download, including Improving Industrial Control Systems Cybersecurity with Defense-in-Depth Strategies .

CISA encourages organizations to implement recommended cybersecurity strategies for proactive defense of ICS assets .

Additional mitigation guidance and recommended practices are publicly available on the ICS webpage at cisa.gov/ics in the technical information paper, ICS-TIP-12-146-01B--Targeted Cyber Intrusion Detection and Mitigation Strategies .

Organizations observing suspected malicious activity should follow established internal procedures and report findings to CISA for tracking and correlation against other incidents.

CISA also recommends users take the following measures to protect themselves from social engineering attacks:

Do not click web links or open attachments in unsolicited email messages.

Refer to Recognizing and Avoiding Email Scams for more information on avoiding email scams.

Refer to Avoiding Social Engineering and Phishing Attacks for more information on social engineering attacks.

No known public exploitation specifically targeting these vulnerabilities has been reported to CISA at this time.

Revision History

Initial Release Date: 2026-12-01

Date
Revision
Summary

2026-12-01
1
Initial Publication

Legal Notice and Terms of Use

This product is provided subject to this Notification and this Privacy & Use policy.

Vendor

WAGO

Tags

Sector :
Chemical Sector ,
Commercial Facilities Sector ,
Critical Manufacturing Sector ,
Energy Sector ,
Transportation Systems Sector

Topics :
Industrial Control System Vulnerabilities ,
Industrial Control Systems

Please share your thoughts

We recently updated our anonymous product survey ; we welcome your feedback.

Related Advisories

Nov 24, 2026

ICS Advisory | ICSA-26-328-03

Danfoss AK-SM 8xxA Series

Nov 24, 2026

ICS Advisory | ICSA-26-328-01

AutomationDirect C-More EA9 Programming Software

Nov 24, 2026

ICS Advisory | ICSA-26-328-02

Schneider Electric EcoStruxure Power Build Rapsody software

Nov 19, 2026

ICS Advisory | ICSA-26-323-02

Elecbrakes EB2, VM1, ELBC2000
