<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://securityonline.info/acronis-backup-plugin-cve-2026-87887-exploited -->
<!-- fetched_at: 2026-12-04 07:13:56 -->
<!-- sha256: 5d38caf256aebcfee9ee6b5d3facc5d1b4e3839afd6806e1e179244f781211f7 -->

CVE-2026-87887: Acronis Backup Data Leak Actively Exploited

Skip to content

Home
News
Vulnerability News
CVE-2026-87887: Acronis Backup Data Leak Actively Exploited, Patch Now

Acronis has confirmed in-the-wild attacks on CVE-2026-87887 , a high-severity flaw in its Acronis Backup plugin for cPanel & WHM. The bug lets attackers read sensitive data because of improper authorization. It also affects the Acronis Backup extension for Plesk.

TL;DR

CVE-2026-87887 scores CVSS 7.5 and needs no login or user interaction. Acronis says attackers exploited it “in limited, targeted attacks” against cPanel & WHM deployments. Fixes exist for 1.9.3 and Plesk, but version 1.9.4 users must downgrade for now.

At a glance

CVE: CVE-2026-87887

CVSS: 7.5 (High · CVSSv3)

Product: Acronis Backup plugin for cPanel & WHM
Affected: unspecified, 1.9.4
Impact: CWE-863
Status: Exploited in the wild

Patched in: 1.9.3.1031, 1.8.12.659
Action: Update to 1.9.3.1031, 1.8.12.659 now

See a CVE's exploit risk spike before it becomes a headline.
Get EPSS spike alerts →

Why It Matters

Exploitation Is Confirmed

The Acronis security advisory SEC-12645 states it plainly: “Exploitation of this vulnerability has been detected in the wild.” However, Acronis has not shared attacker details, timing or indicators of compromise. CISA had not added the flaw to its KEV catalog as of version 2026.11.30.

The Second Exploited Bug This Year

This is not the first attack on the Acronis Backup plugin. In September, Acronis disclosed CVE-2026-87886 , a local privilege escalation in the same plugins. That flaw was also exploited “in limited, targeted attacks,” and CISA added it to KEV on September 16.

Hosting Servers Hold Many Sites

Moreover, cPanel and Plesk servers often host dozens of customer websites. A data leak on one server can expose many tenants at once.

How the Attack Works

This Acronis Backup vulnerability is an improper authorization weakness (CWE-863). According to the CVSS vector, a remote attacker can trigger it over the network without credentials. As a result, the plugin can hand over sensitive information it should protect.

Acronis has not published technical details. Still, its follow-up checks hint at the risk. The company recommends looking for “Unexpected changes to protection plans” and “Unknown pre/post commands configured in Backup Options.”

Affected Versions

Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1031

Acronis Backup plugin for cPanel & WHM version 1.9.4, up to build 1.9.4.1022

Acronis Backup extension for Plesk (Linux) before build 1.8.12.659

Patch and Mitigation

cPanel & WHM 1.9.3: update to build 1.9.3.1031 (1.9.3 HF4).

cPanel & WHM 1.9.4: Acronis is “currently preparing a fixed build.” Until then, downgrade to the patched 1.9.3 build with the root-level rpm command in the advisory.

Plesk: update the extension to build 1.8.12-659. If the catalog lacks it, install it from the command line.

Check for Compromise

Next, review every protection plan for changes you did not make. Then remove any unknown pre- or post-backup commands. Finally, treat servers with unexplained changes as compromised, since the Acronis Backup plugin flaw is already under attack.

×

Support Our Threat Intelligence

Find our vulnerability reports and weekly recaps helpful? Support our work today and unlock a 100% ad-free reading experience!

Buy Me a Coffee

PayPal

Select your plan

Free
Pro
Team

Hover over a plan to see its benefits.

SHARE

SHARE
Share on Facebook Share on X Share on LinkedIn Share on Telegram Share on Bluesky Share on Mastodon Copy Link

Written by

@DdoS · Security Researcher
Do Son
Do Son is the Founder and Editor of Daily CyberSecurity. Working in cybersecurity since 2013, he reports on vulnerabilities, malware, and emerging threats, providing timely analysis to help organizations and individuals stay ahead of evolving risks.

Tags: Acronis Acronis Backup plugin Acronis Backup vulnerability Actively Exploited CPanel CVE-2026-87887 Information Disclosure Plesk

Leave a Reply Cancel reply
You must be logged in to post a comment.

Search

CVE ALERTS

📈

EPSS Spike Alerts
Catch risk spikes before they make headlines.

🎯

Custom EPSS/CVSS
Set score thresholds to effectively filter noise.

🛡️

Exploit Intel
Real-world exploit signals beyond the KEV catalog.

🐙

GitHub Issues
Auto-create alert tickets without duplication.

📬

Weekly Digest
Clean summaries, eliminating email spam.

🏷️

Watchlist Groups
Tag vulnerabilities by team (Infra/AppSec/SOC).

🔀

Smart Routing
Route chat channels based on severity levels.

🚨

RBP Tracker
Early warning detection and tracking system.

Get free CVE alerts
Pro from $7/mo

Daily CyberSecurity

About Daily CyberSecurity

Advertise with us

Submit Press Release

Announcement

Editorial Policy

Corrections Policy

Contact

Login

Disclaimer

DMCA

Privacy Policy
