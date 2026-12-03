<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://www.pk-sharma.com/briefing/tianocore-edk2-pxe-flaw-2010-code-runs-before-secure-boot-no-stable-fix -->
<!-- fetched_at: 2026-12-03 07:49:19 -->
<!-- sha256: e464dfec526bceeefb1d08df47a8af8ae17c54ed589af7e5006bb924adbf8be8 -->

EDK II boot flaw: Red Hat lists VM fixes, AMD says ask for BIOS updates | P.K. Sharma
Zoom
47 days after the reference fix, the hardware pages read name no fixed server BIOS

Anthropic says the maintainers of EDK II, the open source code under most server firmware, merged a fix for a network boot flaw into the reference code on 15 October. By Tuesday 1 December that was 47 days old (derived). The flaw is CVE-2026-97631, in the driver behind PXE, the standard way a machine starts from the network. On 1 December, from about 16:25 UTC, this briefing found one chip maker's brief for it, from AMD, which tells customers to ask their computer maker for a BIOS update. The AMI and Insyde advisory indexes showed no entry for it. None of those three companies' pages named a server model or a fixed BIOS version.

That does not show that no server maker has shipped a fix. The websites of Intel and Supermicro and Lenovo's support site refused automated access and were not read. Dell's security page answered 403. HPE's bulletin library returned no readable text without running scripts. This briefing therefore says nothing either way about what Intel, Dell, Supermicro, Lenovo or HPE have published.

Virtual machine firmware is further along, at least at Red Hat. Its security data lists fixed edk2 packages under 12 advisory numbers dated 9 November to 1 December (derived count), six of them dated 1 December. Among the Debian releases listed, only unstable is marked fixed. Ubuntu's page, and SUSE's listing for its own ovmf package, showed no fix.

This is the patch status as read on 1 December: what has reached products, and what an operator can do meanwhile. Anthropic, whose post is one source here, sells AI models, says it found the flaw with an unreleased internal research model, says its Claude model wrote a patch that was later refined, and says it is investing significantly in hardening system firmware, so it has an interest in how the finding is told.

What has moved since 28 October

This site's briefing of 28 October 2026 compared with pages read on 1 December 2026. The left column describes only what was read then.
Question Read 28 October Read 1 December
Stable EDK II release with the fix? None found edk2-stable202611, published 23 November. Debian's tracker ties the fix to that tag
Fixed distributor package? None read Red Hat across RHEL 8, 9 and 10 streams; Debian unstable
Chip or firmware vendor brief? No entry on AMI's index AMD-SB-7081, dated 3 November. Still no entry on AMI's index
Advice on exposure? No mitigation in the TianoCore advisory Anthropic's post advises isolating setup networks and turning off unneeded network boot
TianoCore's patched versions field Not patched currently Not patched currently

When a machine can be reached, and what has been shown

PXE, the Preboot Execution Environment, lets a machine start from the network instead of a local disk. Data centres use it to install, rebuild and recover servers. Put at the level a defender needs: an attacker who can send network traffic to a machine while it boots over the network can corrupt firmware memory. The affected code runs, in Anthropic's account, before the operating system loads and before Secure Boot can block untrusted software. Anthropic adds that many servers ship with network boot first in the boot order, so the code can run at every power on.

Reach and timing both matter. These conditions are Anthropic's:

The window runs while the machine is network booting, typically seconds to a few minutes per boot.

The most realistic attacker already controls another machine on the same network segment, such as a compromised server waiting to be reimaged.

If the provisioning network is not isolated , a host elsewhere can reach the flaw too, though it has to learn the target's address and the timing some other way.

Virtual machines that network boot with OVMF, the EDK II firmware for virtual machines, are exposed to anything that can reach their virtual network.

Hang or code: Anthropic says "reach and timing are enough to hang the boot". Running code also requires tailoring the attack to the target's firmware build.

Anthropic says it reproduced the flaw on reference firmware in a controlled lab and "confirmed code execution using a test harness". That is not a demonstrated attack on a shipping server from any maker. TianoCore, the EDK II project, rates the flaw 9.5 Critical under CVSS 4.0 . That is the project's own score. Anthropic says a team at Google found the same flaw independently, using one of Google's models.

No page read for this briefing reports exploitation. CISA's Known Exploited Vulnerabilities catalogue, version 2026.11.30, re-read on 1 December, does not list the CVE. A separate CISA assessment inside the CVE record, dated 30 October, gives exploitation as none, automatable as no and technical impact as total. Neither is a search of your estate, and neither shows that nobody has tried since.

In the reference code: merged and released, with a field that says otherwise

Five records about the reference code, read on 1 December 2026. The last column is what each record does not settle.
Record What it says What it does not say
TianoCore advisory GHSA-99cj-7hg9-mp4m Affected: "EDK II master as of 2026-09-14". Patched: "Not patched currently". Published 22 October; update time one second later A fixed version or a mitigation
CVE record, assigned by TianoCore Affected: from 0 up to and including edk2-stable202608. One reference from the assigner: the advisory A fixed release, or any server maker's model or BIOS version
Anthropic's post, dated 30 November A refined patch was merged into the reference code on 15 October Which release or product carries it
EDK II release notes, edk2-stable202611 Release date 23 November. Links to breaking changes and a list of merged work The notes themselves name no CVE
Debian security tracker Notes three upstream fixes, each marked edk2-stable202611 Anything about vendor BIOS

The advisory's version fields have not moved. The GitHub API gives its update time as 14:34:30 UTC on 22 October, one second after publication, and the page still read "Not patched currently" on 1 December. Anthropic says the reference code is fixed. One possible reading is that the field speaks of released versions: no EDK II stable release in the project's release list falls between the 15 October merge and 22 October (inference). This briefing keeps both statements.

The new stable release was not treated as fixed just because it came after the merge. Its notes name no CVE, and their list of merged work is a search of pull requests that this briefing did not open. No code or commit was inspected for this update. The link between the fix and edk2-stable202611 rests here on Debian's tracker , which also marks its package built on 2026.11 as fixed.

There is a trap for vulnerability scanners. The CVE record's only listed product is TianoCore's EDK2. The National Vulnerability Database showed the record as Deferred, with no affected product configurations. A tool that relies on those two records has no server model or BIOS version to match (inference). Do not read a scan that is silent on this CVE as proof that your server firmware is fixed.

Zoom
This site's drawing from Anthropic's post, the TianoCore advisory and the vendor and distributor pages listed in the sources, read 1 December 2026. A dashed arrow means delivery was not shown on the pages read.

Virtual machine firmware: Red Hat lists fixes, other pages show less

Red Hat says that in Red Hat Enterprise Linux and OpenShift environments, EDK II provides UEFI firmware for virtualised guests. These packages supply firmware to guests. They are not a BIOS for the physical server. The table lists every fixed release in Red Hat's data for this CVE: 15 product rows under 12 advisory numbers (derived count). Match your exact stream and build, not the highest version number.

Fixed edk2 builds in Red Hat's security data for CVE-2026-97631, read at 16:27 UTC on 1 December 2026. Stream labels are shortened; 10.2 and 10.3 come from Red Hat's platform identifiers. Dates are 2026.
Stream Fixed build Advisory and date
RHEL 10 (10.2 stream) edk2 20251114-5.el10_2.3 RHSA-2026:96240, 9 Nov
RHEL 9 edk2 20241117-9.el9_9.2 RHSA-2026:100717, 19 Nov
RHEL 9.8 Extended Update Support edk2 20241117-8.el9_8.2 RHSA-2026:100642, 20 Nov
RHEL 10 (10.3 stream) edk2 20260221-7.el10_3.2 RHSA-2026:100687, 20 Nov
RHEL 8.4 AMC and EUS Long-Life edk2 20200602gitca407c7246bf-4.el8_4.10 RHSA-2026:102278, 23 Nov
RHEL 9.2 for SAP Solutions edk2 20221207gitfff6d81270b5-9.el9_2.11 RHSA-2026:104707, 30 Nov
RHEL 8.8 Telecommunications and SAP edk2 20220126gitbb1bba3d77-4.el8_8.10 RHSA-2026:104701, 1 Dec
RHEL 8.6 AMC and EUS Long-Life edk2 20220126gitbb1bba3d77-2.el8_6.10 RHSA-2026:104702, 1 Dec
RHEL 10.0 Extended Update Support edk2 20241117-2.el10_0.3 RHSA-2026:104708, 1 Dec
RHEL 9.4 for SAP Solutions edk2 20231122-6.el9_4.11 RHSA-2026:104709, 1 Dec
RHEL 9.6 Extended Update Support edk2 20241117-2.el9_6.3 RHSA-2026:104710, 1 Dec
RHEL 8 edk2 20220126gitbb1bba3d77-13.el8_10.12 RHSA-2026:105069, 1 Dec

Three limits come from Red Hat's own material. It says: "Virtual machines booting strictly from local storage or operating in their normal post-boot runtime are not exposed to this flaw." Its data marks the listed RHEL CoreOS packages in OpenShift Container Platform 4 and 5 as not affected. And the general note on its CVE page says that layered products, such as container based offerings, which consume affected components "may be affected and are not represented". The data read had no RHEL 7 entry of either kind, which is not a statement that RHEL 7 is unaffected.

Check how your patch tooling ranks this. Red Hat rates the CVE Critical , and the advisory files read for RHEL 10 (RHSA-2026:96240) and RHEL 8 (RHSA-2026:105069) are headed Critical. The RHEL 9 file, RHSA-2026:100717, is headed Low although it lists this CVE beside an OpenSSL one. Only those three advisory files were opened. A rule that installs by advisory severity could leave the RHEL 9 update waiting (inference).

Debian, Ubuntu and SUSE pages for CVE-2026-97631, read from 16:26 to 16:29 UTC on 1 December 2026.
Distributor What the page showed What it did not show
Debian Unstable (sid) 2026.11+ds-1 fixed. Bookworm 2022.11, trixie 2025.02 and forky 2026.08 builds vulnerable. Trixie noted no-dsa, "Minor issue" A fixed build for the other releases listed, or a date for one
Ubuntu Priority Medium. edk2 Needs evaluation from 16.04 to 26.10; edk2-hwe the same on 26.04 and 26.10. Page last updated 28 October Any fixed package or security notice
SUSE State Pending, rated important. All 123 ovmf rows in its status table read Affected (derived count, old products included). Page last modified 25 November A fixed build of SUSE's own ovmf package
SUSE Liberty Linux 9 and 10 Fixed edk2-ovmf packages listed, referring to Red Hat advisory numbers The same for SUSE Linux Enterprise Server

None of the Red Hat, Debian, Ubuntu or SUSE material read here says whether a running guest picks up new firmware after the host package changes, or needs to be fully stopped and started. Confirm that with your platform before counting a guest as fixed. Other distributions, hypervisors and cloud providers were not checked.

Server hardware: what could be read, and what could not

Chip, firmware and server vendor pages, and CERT/CC, tried on 1 December 2026 between 16:28 and 16:31 UTC. Not found on a page read does not mean not fixed.
Company or body What was found What that does not tell you
AMD Brief AMD-SB-7081, severity Medium, 3 November, revised 5 November. Ask your OEM for the BIOS update Affected product names or fixed versions
AMI Advisory index: newest entry read dated 10 November; no entry for this CVE Whether AMI has sent customers a fix another way
Insyde Security page: newest BIOS advisory shown dated 8 September; this CVE not found Whether Insyde products are affected or fixed
Intel, Supermicro, Lenovo Not read: each site refused automated access with a 403 Anything, either way
Dell Not read: security page answered 403 Anything, either way
HPE Not read: bulletin library needs scripts to show text Anything, either way
CERT/CC No note for this CVE found in its feed or its October and November 2026 notes It is not a vendor status list

AMD's brief covers "Products using EDK II PXE Driver and network booting with IPv4 or IPv6." Its action line says: "AMD recommends contacting your OEM for the BIOS update specific to your product(s)." The 5 November revision says the impact includes BIOS images. The brief names no AMD platform, firmware package or version. It does not say which OEMs have an update ready.

Anthropic says it has been coordinating with TianoCore and vendors including AMI, Insyde, AMD, Intel, Dell and Supermicro, and that numerous downstream hardware vendors took part in the disclosure workflow. Coordination is not a shipped update. The delay is structural in its account: TianoCore publishes reference code, chip vendors build platform packages, independent BIOS vendors build on those, and computer makers produce an image for each model and BIOS version. Each layer has to merge and test, partly because a bad firmware update can stop a machine from booting. Anthropic says: "we expect this process to take months". That is its forecast, not a vendor's schedule.

Fixed, stable and mitigation: three words that do not flash a server

Fixed in the reference code describes TianoCore's source. It does not change the image stored on a server's board.

Stable release describes an EDK II source release. It is not a BIOS version for any model.

Mitigation appears in AMD's heading, "Affected Products and Mitigation". The text under it points to the TianoCore patch and to your OEM. It gives no setting to change today.

Severity words differ too. A queue sorted on one supplier's label can place the same CVE very differently.

How each source rates CVE-2026-97631, read on 1 December 2026. Scores and labels belong to whoever assigned them.
Source Score or label What to keep in mind
TianoCore 9.5 Critical, CVSS 4.0, network attack vector The project's own score
Red Hat, CVE page Critical; 8.8 CVSS 3.1, adjacent network Red Hat's score for its products
Red Hat, RHEL 9 advisory file Low The update also carries an OpenSSL fix
SUSE Important; 8.8 CVSS 3.1, adjacent network State was Pending
Ubuntu Priority Medium Page also shows the 9.5 score
AMD Severity Medium The brief read prints no score

Stated and not stated on 1 December

What the pages read state about CVE-2026-97631, and what they do not. Not stated means not found in those pages or in the trimmed copy of Anthropic's post.
Question Stated Not stated
How old is it? Since April 2008, in every EDK II release until the merge (Anthropic) The advisory and CVE record give no start date
Is it exploited? CISA's record assessment of 30 October: exploitation none Any search of real fleets, or events after that assessment
Shown on a real server? Code execution on reference firmware in a lab, with a test harness A demonstration on any shipping server
Which servers are affected? AMD: products using the EDK II PXE driver and network booting over IPv4 or IPv6 A list of models from any page read
Which BIOS fixes it? AMD: ask the OEM A fixed server BIOS version
What can be done now? Anthropic: limit exposure by isolating setup networks or turning off unneeded network boot That either step removes the flaw
Can it be detected? Anthropic says its model also produced detection rules Any rule in the copy read

One difference concerns age. This site's 28 October briefing traced the code in one EDK II folder back to its import in November 2010 and said any earlier history was not in the repository. Anthropic's date, April 2008, is earlier, so that last remark should not be relied on. The code history was not reopened for this update.

Zoom
This site's drawing from Anthropic's post, the TianoCore advisory and release record, the CVE record, AMD-SB-7081 and Red Hat's security data.

What to do, in order

Take this with you
For server and virtual machine operators
This site: find which physical servers and virtual machines have network boot enabled, over IPv4 or IPv6, and where it sits in the boot order. Check the setting itself, not the build standard. A fallback entry still counts until you have ruled it out.
Anthropic: turn network boot off where it is not needed. This site: then confirm the setting survives a reboot and a firmware update, and that the machine starts from local storage.
Anthropic: isolate the networks used to set up machines. This site: check that the provisioning network is not flat or routed to user, guest, management or internet facing segments, and limit which systems can join it. By Anthropic's account, an attacker on the same segment can still matter.
This site: treat a compromised or untrusted machine waiting to be rebuilt as a risk to its neighbours. Anthropic names that case. Keep suspect machines off the segment where other machines network boot.
This site: for virtual machines, record which guests use UEFI firmware from OVMF and can network boot. Compare each host's firmware package with its distributor's page. Install a listed fix. Where none is listed, apply the exposure steps above.
This site: after a host update, ask your platform supplier whether guests need a full stop and start, or recreation, to load the new firmware, then verify it on a sample.
This site: ask each server maker in writing for its advisory for CVE-2026-97631, the affected models, the first fixed BIOS version for each, and a date where none exists. Ask again for appliances that are servers inside. AMD says to contact your OEM.
This site: test the new BIOS on one machine of each model, keep a recovery route, then roll out. After flashing, read the running BIOS version from every machine and record it against the maker's fixed version.
This site: do not close the ticket on Secure Boot, a silent scan or an advisory severity label. Anthropic says the affected code runs before Secure Boot can block untrusted software.
This site: until every machine is accounted for, re-read your vendors' and distributors' pages and the CISA catalogue weekly.

The question to put to each server

A merged fix, a stable source release and a vendor brief are all progress, and none of them tells you what is running on the board in your rack. For each machine that can still boot from the network, which firmware version carries this fix, who told you, and have you read that version back from the machine? Where there is no answer, the exposure steps are what you have.

Key facts

Sources
Primary Finding and fixing an 18-year-old vulnerability in server firmware, dated 30 November 2026 on the page. Read as a trimmed copy saved from a browser: discovery, conditions, lab result, merge date, advice, supply chain and coordination. The maker of the finding, which sells AI models Anthropic accessed 2026-12-01
Primary Security advisory GHSA-99cj-7hg9-mp4m, published 22 October 2026: the affected and patched versions fields and the project's score TianoCore (EDK II) accessed 2026-12-01
Primary The same advisory as data: publication and update times TianoCore, GitHub API accessed 2026-12-01
Primary CVE record: affected range, references, CVSS 4.0 score and the CISA assessment of 30 October 2026 CVE Program, assigned by TianoCore accessed 2026-12-01
Primary NVD record: status Deferred and no affected product configurations NIST National Vulnerability Database accessed 2026-12-01
Primary Release notes page for edk2-stable202611, release date 23 November 2026 TianoCore (EDK II) accessed 2026-12-01
Primary The six newest EDK II releases as data, with publication times and note text TianoCore, GitHub API accessed 2026-12-01
Primary CVE page: rating, statement on virtualised guests and the general note on layered products Red Hat accessed 2026-12-01
Primary Fixed releases, builds, advisory numbers, dates and not affected entries Red Hat security data accessed 2026-12-01
Primary Machine readable status for the CVE, including the edk2 firmware package names Red Hat security data accessed 2026-12-01
Primary Advisory file RHSA-2026:96240 for RHEL 10, headed Critical Red Hat security data accessed 2026-12-01
Primary Advisory file RHSA-2026:100717 for RHEL 9, headed Low, listing this CVE and an OpenSSL one Red Hat security data accessed 2026-12-01
Primary Advisory file RHSA-2026:105069 for RHEL 8, headed Critical Red Hat security data accessed 2026-12-01
Primary Status of the edk2 package by release, and the note tying the upstream fix to edk2-stable202611 Debian Security Tracker accessed 2026-12-01
Primary CVE page: priority and package status, last updated 28 October 2026 Canonical (Ubuntu) accessed 2026-12-01
Primary The same record as data: statuses and the empty list of security notices Canonical (Ubuntu) accessed 2026-12-01
Primary CVE page: state, rating, product status table and Liberty Linux packages, last modified 25 November 2026 SUSE accessed 2026-12-01
Primary Security brief AMD-SB-7081, 3 November 2026, revised 5 November AMD accessed 2026-12-01
Primary Security advisory index, searched for the CVE AMI accessed 2026-12-01
Primary Security page and list of recent advisories, searched for the CVE Insyde Software accessed 2026-12-01
Primary Vulnerability notes feed, searched for the CVE CERT Coordination Center accessed 2026-12-01
Primary List of notes for October 2026 CERT Coordination Center accessed 2026-12-01
Primary List of notes for November 2026 CERT Coordination Center accessed 2026-12-01
Primary Known Exploited Vulnerabilities catalogue, version 2026.11.30: the CVE is not listed CISA accessed 2026-12-01
Reported by This site's earlier briefing of 28 October 2026, used for what was and was not found then P.K. Sharma accessed 2026-12-01
Share this briefing
Know someone who owns this problem? Send it to them.
LinkedIn X WhatsApp Email Copy link

Related briefings
AI Security 2 Dec 2026
US agencies say SI advances pose no "immediate and widespread threat" to cryptography, but name no firm
What the US joint statement of 2 December says and leaves out, what the NSA advisory is reported to ask, what the NCSC asks by 1 January 2031, and where the sources differ.

AI Security 2 Dec 2026
AISI says GPT-6.2 Astra solved its hardest cyber range in 12 of 12 runs, safeguards off
What AISI's own page says about the Zero Energy cyber range results, the limits it prints, where a secondary says more, and what the NCSC asks organisations to do.

AI Security 2 Dec 2026
Amazon says Ergo leads open-weights models on 4 of 7 coding tests; all 7 Ergo scores are Amazon's own runs
What Amazon's Ergo launch claims, who ran each number, the licence terms including a US$20 million hosting threshold, what an independent leaderboard shows with cost per task, the memory arithmetic, and a checklist.

The briefing, in your inbox
Practitioner analysis of cyber and AI security news. No vendor noise.
