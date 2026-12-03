<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://brandefense.io/knowledge-hub/vulnerabilities/cve-2026-97631 -->
<!-- fetched_at: 2026-12-03 07:49:17 -->
<!-- sha256: 3e4426aeb2947ddb05663fc7c8bb5e87746d5b27636972ca82ee4e4549426e9a -->

CVE-2026-97631: EDK II PXE Pre-Boot RCE (CVSS 9.5)

Skip to content New Cybercrime Report 2026 · Eight Chapters · A Post Is Not An Incident → Explore The Chapters Cybercrime Report 2026 → Explore

Vulnerability
TianoCore EDK II PXE Pre-Boot RCE (CVE-2026-97631)
CVE-2026-97631 is a buffer overflow in the PXE driver of TianoCore EDK II, the open source base of much UEFI firmware.

By Brandefense Research Team
Reviewed by Brandefense Analyst Team
Published Oct 28, 2026
Updated October 30, 2026
Reading Time 6 min read

CVE ID CVE-2026-97631
Vendor TianoCore
Affected Product EDK II, NetworkPkg PXE Base Code driver (UefiPxeBcDxe), up to edk2-stable202608
Exploitation Not confirmed
Published 22 October 2026 (TianoCore advisory GHSA-99cj-7hg9-mp4m and CVE record)

A network attacker can send an oversized ICMP error message to a machine that is network booting and corrupt memory before the operating system loads. TianoCore rates it Critical, CVSS v4.0 9.5.

What it allows

TianoCore describes CVE-2026-97631 as a "Pre-boot RCE in EDK II PXE driver". It rates the flaw Critical, with a CVSS v4.0 score of 9.5. The vector is AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H. Red Hat scores it 8.8 under CVSS 3.1.

The CVE record lists CWE-120, CWE-131 and CWE-787. The advisory credits Alex Matrosov of Anthropic and Dan Holmes-Mitra of Google with finding the flaw and providing the recommended fix.

How the Bug Works

During a network boot, the PXE Base Code driver (NetworkPkg/UefiPxeBcDxe) keeps a receive request open for ICMP error messages. It copies each message into a fixed 504-byte field named Mode.IcmpError. The advisory says the bounds handling is wrong in both the IPv4 and the IPv6 handler.

A message longer than 504 bytes is still copied. The driver also moves the destination pointer by the cumulative length instead of the length of each fragment. An oversized message therefore writes attacker-controlled bytes past the end of the field.

What an Attacker Gets

TianoCore says the attacker is unauthenticated. The attacker only has to deliver a unicast ICMP error message addressed to the client's IP address, "from any network distance". The exposure window is the length of the PXE boot, over IPv4 or IPv6.

The advisory names two outcomes. The first is a CPU exception in the DXE core on the next ICMP error, so the boot hangs and OS provisioning or recovery fails.

The second applies to an attacker who knows the target firmware build. That attacker can plant a counterfeit event in the same packet, and CoreSignalEvent() then dispatches attacker-supplied bytes in the DXE phase. This is ring 0, before any OS security control exists.

That is the same early layer where a bootkit runs, but the advisory does not describe persistence . Our BlackX UEFI bootkit post shows what an attacker does at that layer once in.

Where Reports Differ

Ars Technica quotes Jesse Michael of Eclypsium, who says an exploit has to be tuned for each target model, version and configuration, because the memory addresses change between them. Ars also writes that a malicious insider or an attacker with low-level access to a local network can send the message. The advisory says "any network distance". Both agree that the message must arrive while the target is PXE booting.

What Our Checks Showed

Exploit signals
CISA KEV Not seen The catalog release of 29 October 2026 does not list the flaw 29 Oct
Exploitation described by TianoCore Unknown The advisory describes no exploitation 22 Oct
Fix code public Yes Pull request #13302 was merged on the master branch 15 Oct
Proof-of-concept code Yes Three GitHub repositories created on 28 and 29 October publish proof-of-concept or lab code; not verified by us 29 Oct
Alerts on X Yes 153 public posts from 22 to 30 October, most of them on 28 October 30 Oct
Brandefense Blackhole Yes 11 Telegram posts since 22 October in news and CVE alert channels 30 Oct
Verdict Not in CISA KEV; proof-of-concept code on GitHub

We are not saying this flaw is exploited. A public pull request, #13200, opened on 28 September, already carried the CVE id in its title and described the root cause. TianoCore closed it unmerged on 14 October.

Two of the three GitHub repositories target OVMF, the EDK II firmware for virtual machines, in a QEMU lab. One of them says its scripts are for a local lab only, and that in its own run the attack never reached the vulnerable code. The third README describes a tool that reads firmware memory through the overflow before boot, tested only in a simulator. We have not run any of them, and we do not link them.

On X, the SANS Internet Storm Center covered the flaw in its Stormcast podcast on 29 October. Open the SANS ISC post on X (@sans_isc, 29 October).

In Brandefense Blackhole, the 11 posts sit in Telegram news and CVE alert channels and repeat the advisory or news reports. One alert channel relayed a link to one of the GitHub repositories. We have not verified any claim in them.

Ars Technica writes that public patch code makes it easier for skilled attackers to learn how the bug is triggered. Our news post on the vendor patch status tracks who has a fix.

Who is affected

The CVE record lists TianoCore EDK2 (package NetworkPkg) from version 0 up to and including edk2-stable202608 as affected. The advisory names "EDK II master as of 2026-09-14" and gives the patched versions as "Not patched currently". NVD marks the record Deferred and shows only TianoCore's 9.5 score.
The advisory ties the exposure to a PXE boot, so a machine that never network boots does not open that window. This is our reading. Ars Technica reports that machines which boot only from disk are not affected and that the firmware must be built on EDK II.
Some headlines say the flaw hits most servers. That rests on how widely EDK II is used, not on a count. The advisory gives no number of affected machines.
The fix is pull request #13302, merged into the master branch on 15 October 2026. The newest stable tag, edk2-stable202608, is dated 21 August 2026, so no stable release contains the fix yet. It was still the newest tag when we checked on 30 October.
Microsoft's Project Mu, which Microsoft describes as "a modular adaptation of TianoCore's edk2", has taken the fix. Its mu_basecore repository merged a backport for the release/202608 branch on 22 October and one for release/202511 on 23 October. Firmware makers that build on those branches still have to ship an update.
On 30 October, distribution trackers still listed the edk2 and ovmf packages as affected. Red Hat lists RHEL 8, 9 and 10 and OpenShift Container Platform 4 and 5 with no fix. Debian lists bookworm, trixie and forky as vulnerable. SUSE shows the state Pending.
Red Hat says EDK2 provides the UEFI firmware for virtualized guests in RHEL and OpenShift. It says virtual machines that boot strictly from local storage, or run in their normal post-boot state, are not exposed.
OVMF is the EDK II based UEFI firmware for virtual machines. Firmware makers must build the fix into their own firmware and ship it as a BIOS or UEFI update.

Timeline

24 Sep 2026 The CVE id is reserved by TianoCore, the CVE numbering authority for the record.

28 Sep 2026 A public pull request, #13200, is opened in the EDK II repository with the CVE id in its title. TianoCore closes it unmerged on 14 October.

14 Oct 2026 TianoCore maintainer pull request #13302 is opened with unit tests that fail before the change and pass after it.

15 Oct 2026 Pull request #13302 is merged into the EDK II master branch. No stable release contains it yet.

22 Oct 2026 TianoCore publishes advisory GHSA-99cj-7hg9-mp4m and the CVE record. Patched versions are listed as not patched currently. Microsoft's Project Mu merges its first backport the same day.

28 Oct 2026 The CISA Known Exploited Vulnerabilities catalog release of 27 October does not list the flaw. Red Hat, Debian and SUSE trackers list edk2 or ovmf as affected, with no fix.

29 Oct 2026 Three public GitHub repositories created on 28 and 29 October publish proof-of-concept or lab code for the flaw; we have not verified them. The CISA KEV catalog release of 29 October does not list the flaw.

What to do

Ask your firmware vendor
Ask the maker of your servers, boards and appliances whether the firmware is built on EDK II and when an update for CVE-2026-97631 ships.

Turn off network boot where unused
On machines that never PXE boot, disable PXE or the UEFI network stack in firmware setup. Ars Technica suggests turning off network boot at least temporarily.

Isolate provisioning networks
Keep PXE and provisioning networks apart from other networks. This is our advice, not a vendor workaround.

Watch the logs
During provisioning, look for unusual ICMP error traffic aimed at hosts that are PXE booting. Ars Technica advises monitoring logs for exploitation attempts.

Plan the firmware update
The fix needs a BIOS or UEFI update. Eclypsium told Ars Technica it needs no revocations or key updates. Secure Boot and TPM do not stop this flaw.

What Brandefense can do
Watch your stack for exploited flaws → Name the vendors and products you run, and Brandefense alerts you when a CVE in them is exploited.

See CVE-2026-97631 in Brandefense Atlas → The Atlas record of CVE-2026-97631: severity, exploitation status and the sources behind it.

Vulnerability intelligence platform → Brandefense Vulnerability Intelligence follows which vulnerabilities attackers are using, so your team can patch what is under attack first.

Frequently Asked Questions
Does CVE-2026-97631 affect machines that boot from disk? + TianoCore ties the exposure window to the duration of a PXE boot. Ars Technica reports that machines which boot only from disk are not affected.

Is there a patch for CVE-2026-97631? + The fix is on the EDK II master branch since 15 October 2026, and Microsoft's Project Mu backported it on 22 and 23 October. No stable EDK II release contains it, and Red Hat, Debian and SUSE list no fixed package as of 30 October.

Do Secure Boot and TPM stop it? + No. The advisory says the code runs before Secure Boot or measured boot has verified or measured any OS component. Ars Technica reports that those defenses do not protect against it.

Can the attacker be anywhere on the internet? + The advisory says the attacker can be at any network distance. Ars Technica writes that an insider or someone with low-level access to a local network can send the message. We show both.

Do I need to revoke keys or update the dbx? + Eclypsium's Jesse Michael told Ars Technica that this flaw needs a BIOS or UEFI update but no revocations or key database updates.

Sources
Pre-boot RCE in EDK II PXE driver (GHSA-99cj-7hg9-mp4m) TianoCore
Fix ICMP buffer overflow in IPv4/IPv6 handle (pull request 13302) TianoCore
Pull request 13200 (closed unmerged) TianoCore
CVE-2026-97631 record CVE Program
CVE-2026-97631 Red Hat
CVE-2026-97631 Debian Security Tracker
CVE-2026-97631 SUSE
Known Exploited Vulnerabilities catalog CISA
Where To Next
All Articles → Vulnerabilities →

Related · Article EDK II PXE Vulnerability CVE-2026-97631: Patch Status by Vendor CVE-2026-97631 is a pre-boot flaw in EDK II network boot code. See which vendors and distributions have a fix as of 28 October 2026,…
Open → In plain words · Glossary term Bootkit A bootkit is malware that runs while a computer starts, before the operating system loads.
Open →

Share LinkedIn X Copy Link

Stay Ahead of Digital Threats.
Take control of your digital security with an exclusive demo of our AI-driven threat intelligence platform.
