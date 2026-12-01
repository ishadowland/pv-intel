<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://www.defconlevel.com/alert/2026-12-01-cisa-wago-os-linux-icsa-26-335-01 -->
<!-- fetched_at: 2026-12-02 07:13:29 -->
<!-- sha256: 17cbfd64c6618eed9cd2b422bfe97e80f227cd56390f1fa3fbc491aaf0339968 -->

WAGO OS Linux (ICSA-26-335-01) | Defcon Level

Skip to main content

Summary

Successful exploitation of these vulnerabilities could allow a low-privileged remote attacker to inject shell commands into routing parameters or to modify root-owned PROFIBUS parameters, including device addressing and SSA settings.
The following versions of WAGO OS Linux are affected:
custom wago_os_linux &lt;4.10.0 (70) installed on CC100 0751-9x01 (CVE-2026-80466, CVE-2026-88850) custom wago_os_linux &lt;4.10.0 (70) installed on Edge Controller 0752-8303-8000-0002 (CVE-2026-80466, CVE-2026-88850) custom wago_os_linux &lt;4.10.0 (70) installed on PFC100 G2 0750-811x-xxxx-xxxx (CVE-2026-80466, CVE-2026-88850) custom wago_os_linux &lt;4.10.0 (70) installed on PFC200 G2 0750-821x-xxx-xxx (CVE-2026-80466, CVE-2026-88850) custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-420x-8000-000x, 0762-430x-8000-000x, 0762-520x-8000-000x, 0762-530x-8000-000x, 0762-620x-8000-000x, 0762-630x-8000-000x (CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850) custom wago_os_linux &lt;4.10.0 (70) installed on WP400 0762-340x (CVE-2026-80466, CVE-2026-88850) wago_os_linux &lt;4.10.0 (FW32) installed on CC100 0751-9x01 (CVE-2026-80466, CVE-2026-88850) wago_os_linux &lt;4.10.0 (FW32) installed on Edge Controller 0752-8303-8000-0002 (CVE-2026-80466, CVE-2026-88850) wago_os_linux &lt;4.10.0 (FW32) installed on PFC100 G2 0750-811x-xxxx-xxxx (CVE-2026-80466, CVE-2026-88850) wago_os_linux &lt;4.10.0 (FW32) installed on PFC200 G2 0750-821x-xxx-xxx (CVE-2026-80466, CVE-2026-88850) wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-420x-8000-000x, 0762-430x-8000-000x, 0762-520x-8000-000x, 0762-530x-8000-000x, 0762-620x-8000-000x, 0762-630x-8000-000x (CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850, CVE-2026-80466, CVE-2026-88850) wago_os_linux &lt;4.10.0 (FW32) installed on WP400 0762-340x (CVE-2026-80466, CVE-2026-88850)
CVSS
Vendor
Equipment v3 8.8
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on CC100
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
22 Affected Products
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-420x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-430x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-520x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-530x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-620x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-630x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on CC100 0751-9x01
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on Edge Controller 0752-8303-8000-0002
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on PFC100 G2 0750-811x-xxxx-xxxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on PFC200 G2 0750-821x-xxx-xxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-420x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-430x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-520x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-530x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-620x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-630x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on WP400 0762-340x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on CC100 0751-9x01
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on Edge Controller 0752-8303-8000-0002
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on PFC100 G2 0750-811x-xxxx-xxxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on PFC200 G2 0750-821x-xxx-xxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on WP400 0762-340x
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
High
CVSS:3.1/av:N/ac:L/PR:L/ui:N/S:U/C:H/I:H/a:H
4.0
8.7
High
CVSS:4.0/av:N/ac:L/at:N/PR:L/ui:N/VC:H/vi:H/va:H/SC:N/si:N/sa:N
View CVE Details
CVE-2026-88850
The Web-Based Management (WBM) authorization model does not properly enforce permissions for all PROFIBUS configuration operations. A low-privileged remote attacker can abuse an exposed configuration function to modify root-owned PROFIBUS parameters, including device addressing and SSA settings. This allows unauthorized changes to fieldbus-related configuration and violates the intended privilege boundaries within the management interface.
44 Affected Products
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-420x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-430x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-520x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-530x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-620x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-630x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on CC100 0751-9x01
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on Edge Controller 0752-8303-8000-0002
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on PFC100 G2 0750-811x-xxxx-xxxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on PFC200 G2 0750-821x-xxx-xxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-420x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-430x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-520x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-530x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-620x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-630x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on WP400 0762-340x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on CC100 0751-9x01
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on Edge Controller 0752-8303-8000-0002
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on PFC100 G2 0750-811x-xxxx-xxxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on PFC200 G2 0750-821x-xxx-xxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on WP400 0762-340x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on WP400 0762-340x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on CC100 0751-9x01
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on Edge Controller 0752-8303-8000-0002
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on PFC100 G2 0750-811x-xxxx-xxxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on PFC200 G2 0750-821x-xxx-xxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-420x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-430x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-520x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-530x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-620x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on TP600 0762-630x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO custom wago_os_linux &lt;4.10.0 (70) installed on WP400 0762-340x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on CC100 0751-9x01
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on Edge Controller 0752-8303-8000-0002
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on PFC100 G2 0750-811x-xxxx-xxxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on PFC200 G2 0750-821x-xxx-xxx
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-420x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-430x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.
WAGO wago_os_linux &lt;4.10.0 (FW32) installed on TP600 0762-520x-8000-000x
Product Status: known_affected
Remediations
Vendor fix
Update to firmware Version 4.10.0 (FW32) or higher. For the latest custom firmware please contact the WAGO support.

Share:

Share:

X

Facebook

WhatsApp

Reddit

Telegram

Email

Substack

Patreon

LinkedIn

Bluesky

Threads

Copy

Bookmark

Notify
On

Save for quick access. If the button does not work, press Ctrl+D

Link copied to clipboard!

Save for quick access. If the button does not work, press Ctrl+D

Source:
CISA

Understanding Global Threats

Nuclear War Calculators & Tools

☢️
Blast Radius Calculator

Calculate effects at any distance

📚
All Tools & Resources

Maps, calculators, and more

🛡️
Survival Guide

How to survive nuclear attack

DEFCON System

🚨
DEFCON Hub

All DEFCON information

❓
What is DEFCON?

Learn the alert system

🔴
DEFCON Levels

All 5 levels explained

📅
Historical Events

Critical moments in history

Browse All Topics & Pages

Complete sitemap with all intelligence resources

View Sitemap →

Related Preparedness Gear

Be prepared for evolving situations

📦
Emergency Kit

📻
Emergency Radio

🩹
First Aid

🔦
Flashlight

View All Preparedness Supplies →

Affiliate links support our mission

Global Conflict Map

Live snapshot of conflict locations and tension zones worldwide.

Map data last updated: December 1, 2026

Preview · Click to explore →

Open Conflict Map Page →

Open Conflict Map Page
→

Go deeper with the data

Guides, timelines, and calculators to help you understand today's risks.

Open Conflict Map Page

Information Library

Calculators & Tools

Raised Alerts

Related Alerts

CYBERCOM

ALERT

Dec 1, 2026 · 12:00 PM · 11 h ago

CISA: OFFIS DCMTK (DICOM Toolkit) (ICSMA-26-335-02)

Successful exploitation of these vulnerabilities could allow an attacker to make unauthorized changes, which would impact the integrity and availability of the product.

Read Full Alert →

CYBERCOM

ALERT

Dec 1, 2026 · 12:00 PM · 11 h ago

CISA: Nextgen Healthcare Mirth Connect (ICSMA-26-335-01)

Successful exploitation of these vulnerabilities could allow an attacker to execute arbitrary scripts, obtain credentials, and...

Read Full Alert →

ALERT

Nov 27, 2026 · 9:04 AM · 4 d ago

NCSC-2026-0525 [1.00] [M/H] Vulnerabilities resolved in Linux kernel

The Linux kernel developers have resolved multiple vulnerabilities in various subsystems and drivers, including IPv6, KVM, SUNRPC, NFS, SMB, XFS, overlayfs, OCFS2, media drivers, network drivers, memory management, and more. The vulnerabilities include, a

Read Full Alert →

ALERT

Nov 27, 2026 · 12:00 AM · 4 d ago

Multiple vulnerabilities in the SUSE Linux kernel (27 November 2026)

CERT-FR Advisory

Subject: Multiple vulnerabilities in the SUSE Linux kernel

Document management

A detailed version history is provided at the end of this document.

Risks

Impact on data integrity

Impact on data confidentiality

Security policy bypass

Read Full Alert →

See all Rapid Alerts
All Alerts

Keep Exploring

Security Alerts

All Alerts

Raised Alert Levels

All Commands

Maps & Tracking

Global Conflict Map

DEFCON Clock

Cyber Threat Maps

Current Status

Current Global Level

Level Change History

About This Site

Enable Push Notifications

×

1

Click "Allow" in the browser popup

Your browser will ask for permission to send notifications. Click "Allow" to continue.

💡
Look for a popup near your address bar

2

Setting up notifications...

Please wait while we configure your notifications.

3

Choose Your Notification Preferences

Select which types of notifications you want to receive:

💡 Before you save:

Customize your alerts : Only Critical and High alert levels are ticked to start. Tick more to hear about more, or untick any you don't want.

Limits : So readers are never flooded, this site sends no more than 10 notifications an hour and 50 a day, and a level change notification no more than once every 6 hours. At very busy times some alerts, even critical ones, are not sent as notifications, but every alert is still posted on the site. Your own choices under Quiet times and limits can lower this further.

Browser-specific : You'll need to subscribe again if you clear browser data or switch browsers.

Scroll down to view all options

What would you like to receive?

Loading options...

Filter by Priority Level
Only receive alerts of selected priority levels

Filter by Region
Only receive alerts for selected geographic commands

All Regions

Filter by Category
Only receive alerts from selected categories

Quiet times and limits
Optional. These apply only to you.

Quiet hours
No alerts during these hours, in your own time.

From
To

Most alerts per day

No limit

Still send the most urgent alerts
Critical alerts still reach you during your quiet hours or past your daily limit.

✓

Notifications enabled

You'll now receive alerts based on your preferences.

⚠️

Unable to enable notifications

An error occurred. Please try again.

Start Setup
Cancel

Get Instant Alerts

Receive notifications when important updates are published.

Click to enable notifications
Notifications are ON - click to disable

Works even when browser is closed

↑
