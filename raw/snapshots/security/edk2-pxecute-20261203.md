<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://threatticker.com/news/google-and-anthropic-surface-pxecute-flaw-in-edk-ii-an-18-year-old-pxe-bug-in -->
<!-- fetched_at: 2026-12-03 07:42:47 -->
<!-- sha256: f3eed8fd073dcc3116855300b3d69ae56b32e523599fad1b18bb55832ada666f -->

Google and Anthropic surface 'PXEcute' flaw in EDK II: an 18-year-old PXE bug in reference UEFI code that can bypass Secure Boot | ThreatTicker

Skip to content

At a glance

A buffer overflow in EDK II's NetworkPkg PXE driver (UefiPxeBcDxe), present since 2008, lets an unauthenticated attacker on the local network corrupt firmware memory with a single oversized ICMP error message during PXE boot (GHSA-99cj-7hg9-mp4m, CVSS 4.0 9.5).
Google's reproduction showed that with the right build knowledge, the attacker can run code at the DXE stage and boot an unsigned OS image while Secure Boot is reported as enabled.
A fix merged into EDK II master on October 15 (PR #13302); firmware updates are landing per vendor (HPE Nov 11-13 BIOS, Supermicro, Microsoft Project Mu, AMD medium, Red Hat critical) while Debian and Ubuntu are still pending.
No in-the-wild exploitation has been observed, but an accidental public patch commit on September 28 (PR #13200) effectively ended the coordinated embargo.

A critical pre-boot vulnerability tracked as CVE-2026-97631, named 'PXEcute' by Google, lets an unauthenticated attacker on the same network as a booting server corrupt firmware memory and, in laboratory conditions, bypass Secure Boot. The bug sits in the reference UEFI codebase EDK II maintained by the TianoCore community and used by firmware vendors including AMI, Insyde and Phoenix, so it is present on servers from many vendors shipping x86 and Arm boards. Google published its write-up on November 25 and Anthropic followed on November 30; the TianoCore advisory GHSA-99cj-7hg9-mp4m has been public since October 22.

What the bug is

According to the TianoCore advisory, the flaw is in NetworkPkg/UefiPxeBcDxe , EDK II's PXE boot client. During PXE network boot the client receives ICMP error messages and copies them into a fixed 504-byte buffer named Mode.IcmpError . The copy loop has two mistakes: when a chunk would overflow the buffer, the code keeps copying the remaining bytes instead of truncating, and it advances the write pointer by the full chunk length rather than by how much actually fit. Both the IPv4 and IPv6 handlers are affected. GitHub's security advisory rates the issue CVSS 4.0 9.5 (Critical) with CWEs 120, 131 and 787.

Who is affected

According to Anthropic's research write-up, the bug has been in EDK II since IPv6 support landed in NetworkPkg in November 2010, and the underlying pattern was introduced in April 2008. Google's write-up puts the window the same way: eighteen years of releases. The TianoCore GHSA entry lists EDK II master as of 2026-09-14 as affected, and most downstream firmware images built on EDK II inherit the code. Anthropic says it coordinated disclosure with AMI, Insyde, AMD, Intel, Dell and Supermicro. According to The Hacker News, HPE has posted BIOS updates on November 11-13, Supermicro has rolling BIOS releases (some marked as By request ), Microsoft Project Mu merged a fix on October 26, AMD rates the issue medium, Red Hat rates it critical, Amazon Linux 2 is fixed, Amazon Linux 2023 is not affected, and Debian and Ubuntu are still working on packages.

Secure Boot impact

Dan Holmes-Mitra of Google is quoted in the Google Cloud Community write-up: "With Secure Boot still enabled, the firmware booted an unsigned OS image without complaint." Google's proof-of-concept required knowledge of the specific firmware build, since the overflow corrupts memory structures whose layout depends on vendor and version, so a drive-by attack against arbitrary machines is not practical. The realistic threat is an attacker who already sits on the same broadcast domain as a server during network provisioning and has mapped the target image.

Timeline and the broken embargo

Google traces the bug to EDK II code committed in April 2008, with IPv6 reach added in November 2010. Google's Gemini-based security pipeline surfaced it in May 2026; Anthropic's unnamed internal research model independently reached the same function in early September 2026. On September 28, an EDK II pull request ( #13200 ) landed publicly with language that effectively exposed the fix pattern, breaking the coordinated embargo. The actual security fix was merged on October 15 as PR #13302, and the GHSA entry went public on October 22. Google and Anthropic held their write-ups until late November to give firmware vendors time to ship BIOS updates. Kevin Davis of Insyde is quoted in The Hacker News objecting to the length of the embargo relative to the firmware supply chain.

What to do

Check for a UEFI/BIOS update from the server vendor that references CVE-2026-97631 or GHSA-99cj-7hg9-mp4m, and apply it before enabling PXE boot in production segments.

Where PXE boot is only used for provisioning, disable PXE in the production boot order after imaging, or restrict PXE to an isolated management VLAN so an attacker cannot send ICMP into the client during the vulnerable window.

For firmware integrators and vendors shipping EDK II derivatives: pull EDK II PR #13302, rebuild, and ship the updated BIOS/UEFI; confirm both the IPv4 and IPv6 ICMP paths are patched.

Treat Mode.IcmpError memory corruption as a likely boot crash symptom: if network boot starts failing on only some hosts, consider whether the host is being actively targeted on the provisioning segment.

No in-the-wild exploitation has been observed by Google or Anthropic, and no public proof-of-concept exploit code has been released beyond the researchers' lab demonstration. Anthropic warns that the September public patch may have given sophisticated attackers a head start on building an exploit.

Related CVEs

CVE-2026-97631

Sources

Pre-boot RCE in EDK II PXE driver — TianoCore EDK II Security Advisory
PXEcute (CVE-2026-97631): Eighteen years in plain sight and the new reality of firmware embargoes — Google Cloud Community Blog
Finding a critical server firmware vulnerability with an AI research model — Anthropic Research
Google and Anthropic AI Found 18-Year-Old UEFI Flaw That Lets Attackers Bypass Secure Boot — The Hacker News

#Anthropic #EDK II #Google #PXE #Secure Boot #UEFI

Share

This story is based on the sources listed above. Always check the vendor’s official advisory before acting on critical systems.

Related news

Vulnerabilities High

16-year-old EDK II flaw can run code before Secure Boot on network-booting servers

October 29, 2026

APT High

BlackX UEFI bootkit bypasses Secure Boot on patched Windows systems

October 24, 2026

AI High

OpenCode breach may have exposed users' OpenAI, Anthropic and Google API keys

October 18, 2026

Vulnerabilities Critical

Google patches an actively exploited Chrome zero-day, the eighth of 2026

November 10, 2026
