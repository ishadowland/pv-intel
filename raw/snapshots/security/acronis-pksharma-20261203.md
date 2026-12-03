<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://www.pk-sharma.com/briefing/acronis-cpanel-plesk-cve-2026-87887-kev-september-fixed-builds-still-affected -->
<!-- fetched_at: 2026-12-04 07:13:57 -->
<!-- sha256: f80c64d3dcfd0a6f74356bde9bdce27cf35bf6bc1a02e6db7a6b866a29288606 -->

CVE-2026-87887: Acronis cPanel and Plesk builds to install | P.K. Sharma
Zoom
A September patch does not cover this one

The CVE record for CVE-2026-87887 , written by Acronis, marks the Acronis Backup plugin for cPanel & WHM as affected before build 1.9.3.1031 . The build that fixed the previous exploited flaw in the same plugin, in September, was 1.9.3.1021 . The Plesk extension shows the same pattern: affected before 1.8.12.659 , against a September fix of 1.8.11.638 . So a server brought up to the September builds, and left there, is inside the new affected range (derived from the two records).

CISA added CVE-2026-87887 to its Known Exploited Vulnerabilities (KEV) catalogue on 3 December 2026. Acronis's own advisory says exploitation was detected in the wild. Neither says how many servers were reached, when, by whom or what was taken. The sources here were read between 19:44 and 19:48 UTC the same day.

Which product this is

The KEV entry names the product "Acronis Backup". Read alone, that could send a team to check every Acronis backup server and agent. The entry's own short description is narrower: the "Acronis Backup plugin for cPanel & WHM and Acronis Backup extension for Plesk". These are add-ons inside web hosting control panels. The CVE record lists those two, on Linux, and no other Acronis product.

The record describes the flaw in one line: "Sensitive information disclosure due to improper authorization". It is classed as CWE-863, incorrect authorisation. Acronis scores it 7.5, high, on CVSS 3.0. The vector says it can be reached over a network, with low complexity, no privileges and no user action, with a high effect on confidentiality and none on integrity or availability.

Zoom
This site's drawing of the ranges in the CVE record and the actions in Acronis advisory SEC-12645.

CVE-2026-87887: what to compare your installed build with (CVE record, read 3 December 2026)
Add-on (Linux) Affected Where to go
Plugin for cPanel & WHM, 1.9.3 and earlier Before build 1.9.3.1031 Build 1.9.3.1031 or later
Plugin for cPanel & WHM, version 1.9.4 1.9.4 up to 1.9.4.1022 Downgrade to 1.9.3.1031 while a fixed 1.9.4 build is prepared
Extension for Plesk Before build 1.8.12.659 Build 1.8.12.659 or later

On 1.9.4, the advice is to go back

Version 1.9.4 of the cPanel & WHM plugin looks newer than 1.9.3, and an inventory rule that asks for "1.9.3.1031 or higher" would pass it. The CVE record lists 1.9.4, up to build 1.9.4.1022, as affected.

Acronis advisory SEC-12645 says of 1.9.4: "we are currently preparing a fixed build. Until it is available, please downgrade to 1.9.3 for which a hotfix has already been published." It says to run the command below with root privileges, for example with sudo. That was the position at 19:48 UTC on 3 December.

bash
rpm -Uvh --oldpackage 'https://dl.acronis.com/u/ci/cpanel/stable/rpm/acronis-backup-cpanel-1.9.3-1031.el7.x86_64.rpm'

The downgrade command as printed in Acronis advisory SEC-12645, read 3 December 2026. The package named is build 1.9.3-1031, el7, x86_64.
The advisory text does not say what the downgrade does to existing settings or backup jobs. Check the advisory for a newer 1.9.4 build before running it.

The fix is new, not an old one resurfacing

A KEV listing often points back to a patch that shipped months earlier. This one does not appear to. The Acronis advisory feed shows the advisory, SEC-12645 , and two product updates, "1.9.3 HF4" for the cPanel & WHM plugin and "1.8.12" for the Plesk extension, all dated 10:30 UTC on 3 December. The advisory page and its two update entries also print 3 December as their publication date. The CVE record was published at 14:18 UTC and the KEV catalogue carrying it was released at 17:50 UTC (both from the files' own fields).

The feed's times are "updated" times, so the hour of first release is not established. The update titles also do not print build numbers: check the number on the server, not the label "HF4".

Zoom
This site's timeline from the two CVE records, the KEV catalogue and the Acronis feed.

The two hosting panel flaws side by side (CVE records, KEV catalogue, Acronis feed)
Field September: CVE-2026-87886 December: CVE-2026-87887
Flaw Local privilege escalation, insecure file permissions Information disclosure, improper authorisation
Acronis CVSS 3.0 7.8 7.5
Add-ons listed cPanel & WHM, Plesk, DirectAdmin cPanel & WHM, Plesk
Added to KEV 16 September 3 December
KEV due date 19 September 17 December
KEV forensicTriage field Yes No

The two listings are 78 days apart (derived). Both CVE identifiers carry the same reservation time on 9 September. That does not show when either flaw was found, or that they are connected beyond sharing a vendor and add-ons. The September details are from its own CVE record . DirectAdmin is absent from the December record; absence is not a statement that it was tested and found safe.

What is said about the attacks

The advisory states: "Exploitation of this vulnerability has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments." The sentence names the cPanel & WHM plugin only. The Plesk extension has the flaw and needs the update, but the advisory reports no attack on it.

Zoom
The source's own wording: Description section of Acronis advisory SEC-12645, read 3 December 2026.

Acronis also recommends checking for two things: "Unexpected changes to protection plans" and "Unknown pre/post commands configured in Backup Options". Protection plans are the settings that govern what is backed up and how; pre and post commands run before or after a backup (this site's plain reading). The advisory does not say how either relates to the disclosure flaw, so do not read a mechanism into them. A clean result on both does not establish that a server was left alone.

The KEV entry marks ransomware campaign use as "Unknown". CISA's added data inside the CVE record, timestamped 18:42 UTC, gives exploitation as "active", automatable as "yes" and technical impact as "partial". Acronis sells backup and security software and is the party reporting and scoring its own flaw.

Stated and not stated, as read on 3 December 2026
Question Stated Not stated in the sources read
Is it exploited? Acronis: detected in the wild, limited and targeted; CISA lists it Start date, number of victims, sectors
Which add-on was attacked? cPanel & WHM plugin deployments Any attack on the Plesk extension
Who is attacking? Ransomware use: Unknown Any actor or campaign
What leaks? "Sensitive information" Which data, whether passwords or backup contents are involved
What to check? Protection plan changes; unknown pre/post commands Addresses, hashes, log entries or other indicators
Short of a fixed build? On 1.9.4, downgrade to 1.9.3 Any other workaround

What the KEV entry asks

The required action is to apply mitigations according to vendor instructions, in line with CISA's Binding Operational Directive 26-04 and its forensics triage requirements, to follow the directive's cloud service guidance, or to stop using the product if mitigations are unavailable. It also puts on stakeholders the job of judging each asset's internet exposure. The due date is 17 December, 14 days after listing (derived). Treat that as a ceiling set for the directive's audience, not as a target for a hosting server that faces the internet.

What to do, in order

Take this with you
This site's suggested order
Find every Linux server running cPanel & WHM or Plesk, including ones run for you by a hosting provider, and check whether the Acronis add-on is installed.
Record the full build number of each. Do not accept "patched in September" as an answer.
Move cPanel & WHM 1.9.3 and earlier installs to build 1.9.3.1031 or later, and Plesk installs to 1.8.12.659 (printed as 1.8.12-659). If Plesk's Extension Catalog does not yet offer it, SEC-12645 links command line instructions.
On cPanel & WHM 1.9.4, downgrade to 1.9.3-1031 as SEC-12645 sets out.
Until updated, limit who can reach the control panel over the network. This is general practice, not Acronis advice, and it may not close the flaw.
Check for unexpected changes to protection plans and unknown pre/post commands in Backup Options. Record anything found before changing it.
Keep panel and web server logs from before the update. No indicators were published to search them with, as read.
If a hosting provider runs the server, ask for the installed build number in writing.

The question to close on

A team that dealt with the September listing may well have a ticket marked done against these same add-ons. Does the asset record hold the build number that was installed, or only the fact that someone patched?

Key facts

Sources
Primary Known Exploited Vulnerabilities catalogue 2026.12.03 CISA accessed 2026-12-03
Primary CVE-2026-87887: affected builds, CVSS score and CISA ADP data CVE Program (record by Acronis) accessed 2026-12-03
Primary CVE-2026-87886: the September flaw and its fixed builds CVE Program (record by Acronis) accessed 2026-12-03
Primary Advisory Database feed: dates of advisories and product updates Acronis accessed 2026-12-03
Primary Security advisory SEC-12645: exploitation statement, recommended actions and checks Acronis accessed 2026-12-03
Share this briefing
Know someone who owns this problem? Send it to them.
LinkedIn X WhatsApp Email Copy link

Related briefings
Threat Intel 3 Dec 2026
TeamCity flaw lets an attacker with no account impersonate a build agent, JetBrains says
Who is affected, what an attacker needs, the fixed releases and the patch plugin route for each version band, the log check JetBrains gives, and what the advisory leaves unsaid.

Threat Intel 3 Dec 2026
Django's CVE records score an SQL flaw 9.8, above the 8.8 file write others call Django4Shell
What each of Django's two high severity flaws needs before it applies, where the Django4Shell name comes from, which branches have fixes and what the upgrade leaves open.

Threat Intel 3 Dec 2026
University paper says one reused file name led to six new LapDogs relay servers; its state link is inference
The paper's new servers were found from one matching file name and the references inside it. Its contractor claim rests on a hosting registration and a map distance, and Help Net's summary differs on ports, watching and the client.

The briefing, in your inbox
Practitioner analysis of cyber and AI security news. No vendor noise.
