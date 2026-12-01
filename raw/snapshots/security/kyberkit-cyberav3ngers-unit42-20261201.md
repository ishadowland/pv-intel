<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://kyberkit.com/en/articles/cyberav3ngers-plc-water-energy-unit42-ioc -->
<!-- fetched_at: 2026-12-02 07:34:03 -->
<!-- sha256: 936360195dd3325a53edc774e2f67650ab8d935051f63ce1bb71257a6fd5c439 -->

CyberAv3ngers: Unit 42 details attacks on water utility PLCs

Skip to content

Key points

Unit 42 and Siemens ProductCERT, 30 Nov 2026: CyberAv3ngers (TGR-STA-1128) spent about 18 months attacking PLCs and operator panels at US water utilities and UK energy sites.
No vulnerability or CVE was involved - the attackers connected over the internet and used legitimate engineering software to download, alter and delete control logic, including safety functions.
The report publishes attacker IP addresses, RDP certificate fingerprints and host names; it lists no file hashes or domains.
It builds on joint advisory AA26-097A from CISA, the FBI and other agencies (April 2026, updated 22 July 2026) on Iranian-affiliated attacks on Rockwell, Schneider and Siemens PLCs.

Palo Alto Networks' Unit 42 published an analysis of a CyberAv3ngers campaign on 30 November 2026, produced with Siemens ProductCERT. Unit 42 tracks the group as TGR-STA-1128; Microsoft calls it Storm-0784. Over roughly 18 months, from early 2025 to August 2026, the group targeted industrial control systems at US water and wastewater utilities and in the UK energy sector .

What happened

The attackers connected to PLCs, operator panels (HMIs) and engineering workstations exposed directly to the internet. They exploited no vulnerability - internet exposure and weak configuration were enough.

They pulled project files from PLCs, altered or deleted control logic including safety functions, degraded alarms and changed values on operator screens, which can leave staff without visibility or control of the process.

They used legitimate engineering software , so their activity looked like an authorised engineer at work, and they scanned from many sources at once to stay under detection thresholds.

Their infrastructure ran on hosting providers in the Netherlands, Bulgaria, Switzerland, Germany, Romania and Moldova: cloned virtual machines and rotating VPS servers with RDP on non-standard ports. In a single scan on 24 November 2025, Unit 42 counted 4,423 connections to 16 organisations.

The report follows joint US advisory AA26-097A from April 2026, which CISA, the FBI and the EPA updated on 22 July 2026 to cover Schneider Electric and Siemens PLCs alongside Rockwell Automation, with new guidance on spotting unauthorised changes in reusable program modules. According to Unit 42, Siemens has seen no rise in attacks and no new vulnerabilities in its products.

How CyberAv3ngers operated, according to Unit 42 1. Internet scan for industrial ports (EtherNet/IP 44818, OPC UA 4840, 102, 8088); 2. Connection to an exposed PLC or HMI using legitimate engineering software; 3. Project download, then altered or deleted logic and safety functions; 4. Suppressed alarms and misleading values on operator screens 1 Internet scan for industrial ports (EtherNet/IP 44818, OPC UA 4840, 102, 8088) 2 Connection to an exposed PLC or HMI using legitimate engineering software 3 Project download, then altered or deleted logic and safety functions 4 Suppressed alarms and misleading values on operator screens Simplified from Unit 42, 30 Nov 2026
How to tell if you were hit

Check firewall and NetFlow logs for connections to industrial ports from the addresses below, unexpected project uploads or downloads on PLCs, and differences between the running PLC program and your backup. Unit 42 published these indicators (defanged, selection; the report lists no file hashes or domains):

# IP addresses (Cluster 1, range 185.82.73.0/24)
185.82.73[.]161 to 185.82.73[.]175
# other infrastructure
175.110.121[.]39 175.110.121[.]41 175.110.121[.]42
175.110.121[.]107 175.110.121[.]108
88.80.150[.]199 88.80.150[.]200 88.80.150[.]202
141.11.164[.]153 185.225.17[.]225
193.187.148[.]113 194.5.212[.]153 135.136.1[.]133 5.252.179[.]25
# RDP certificate SHA-256
6641e154aeabb9bd9a19ac385a90233c177541635f8c1d873365f434c580d4aa
8a4dda1f502269be2d2c21ad97fdbe732a8bb17936c04eb75ed680c553178529
# host names / certificate CNs
DESKTOP-BOE5MUC WIN-UIFT12B70G4 WIN-BB892MB2CEH WIN-H1H07MIVESP
# hosting ASNs
AS214036 AS49981 AS44901 AS212238 AS39798 AS9009
Our IOC extractor pulls addresses like these out of your own logs in seconds.

What to do

No PLC, HMI or engineering workstation should be directly reachable from the internet. Check from the outside too, for example with an internet-scanning service or through your provider.

Allow remote access only through a secure gateway with multi-factor authentication and out-of-band management, and make sure maintenance contractors know about the threat.

Compare PLC projects against backups and look for unauthorised changes to logic and safety functions.

Where the vendor supports it, enable protocol security (such as CIP Security) and segment the network.

Report suspicious activity - in the US to CISA , in the UK to the NCSC .

FAQ

Which vulnerability was exploited? None. According to Unit 42, it was enough that PLCs, operator panels and engineering workstations were directly reachable from the internet, often with no further authentication. Patching will not help here - only removing internet exposure and locking down remote access will.

Does this affect organisations outside the US and UK? Unit 42 names targets in the US and the UK, but says the scanning also covered Europe and Asia-Pacific. The same vendors' devices are used worldwide, so any operator with an internet-facing PLC is at risk.

Who is behind the group? Unit 42 refers only to the group's 'geopolitical associations' and points to CISA's advisories. In AA26-097A, US agencies describe the actors as 'Iranian-affiliated'. We do not go beyond that here.

Sources

Unit 42 (Palo Alto Networks) - The Evolution of CyberAv3ngers Water and Wastewater Systems Targeting (30 Nov 2026)
CISA - Update to Joint Advisory on Iran-Affiliated Targeting of PLCs (AA26-097A, 22 Jul 2026)
CISA - Iranian-Affiliated Cyber Actors Exploit Programmable Logic Controllers Across US Critical Infrastructure (AA26-097A)

Spotted a mistake? Let us know and we will correct it openly.

Related

Actively exploited

More than 3,500 Hugging Face Spaces and 1,559 GitHub repositories push fake game cheats that install a password stealer

On 1 December 2026 JFrog researchers described a campaign that flooded Hugging Face and GitHub with fake game cheats and bots. They found 3,501 Hugging Face Spaces linked to 1,559 GitHub repositories. Anyone who installs a “cheat” runs a program that steals browser passwords and cookies, Steam and Roblox sessions, clipboard text and a screenshot. Hugging Face has disabled the affected Spaces.

Security news · 1 December 2026

Actively exploited

UltraMob: Italian iPhone and Android spyware spent six months in the App Store disguised as a network diagnostic tool

On 30 November 2026 the Italian group Osservatorio Nessuno published an analysis of previously unknown spyware it calls UltraMob. The iPhone version was in the App Store from April to October 2026 as an unremarkable utility called MySupport. It could record the microphone, track location, copy photos and, in its last version, read the WhatsApp database. The Android version spread through fake Italian carrier support pages. The researchers link the spyware to the Italian company Robco SpA.

Security news · 1 December 2026

Actively exploited

TZRat: Android malware posing as Chrome enables wireless debugging on its own and secretly streams your screen

On 1 December 2026 ESET researchers published an analysis of a new Android trojan they call TZRat. It poses as the Chrome browser and, once granted Accessibility access, unlocks Developer options, switches on wireless debugging and pairs the phone with itself. It then streams the screen to its operators with no system prompt and no recording icon. ESET saw it deployed in Romania and the United Arab Emirates; it has never been on Google Play.

Security news · 1 December 2026
