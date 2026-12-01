<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://gazewire.com/technology-innovation/cybersecurity/cisa-mandates-federal-agencies-patch-critical-hfs-rce-flaw-by-thursday -->
<!-- fetched_at: 2026-12-02 07:11:56 -->
<!-- sha256: e79addce544cbaae8919f6941b380b9316a6f9a83484d54e592a49db6b63bb4e -->

CISA Orders Federal Patch of Critical HFS RCE Flaw — GazeWire

Skip to content

GazeWire
— Source: Bleeping Computer

Share

The U.S. Cybersecurity and Infrastructure Security Agency (CISA) issued an emergency directive on Monday requiring Federal Civilian Executive Branch agencies to patch a critical remote code execution vulnerability in Rejetto HTTP File Server (HFS) by Thursday, December 3. The order falls under Binding Operational Directive 26-04, which mandates remediation of flaws listed in CISA's Known Exploited Vulnerabilities (KEV) catalog.

Technical Root Cause

#

Tracked as CVE-2026-61500, the vulnerability affects Rejetto HFS versions 3.0.0 through 3.2.0. According to the National Institute of Standards and Technology's advisory, the software derives its session-cookie signing key from the non-cryptographic Math.random() generator and discloses outputs of that same generator to unauthenticated clients during login. An attacker who collects a small number of login responses can reconstruct the generator's state, recover the signing key, and forge a valid administrator session cookie. This grants full administrative access and enables remote code execution via the server_code configuration feature.

Exploitation Activity Observed

#

Threat intelligence firms have documented active exploitation. VulnCheck's Canary Intelligence honeypots detected reconnaissance probing for vulnerable HFS servers beginning in early October, originating from a single China Telecom IP address targeting deployments in Japan and the United States. GreyNoise separately identified a threat group designated GT13 exploiting the flaw to compromise Rejetto HFS servers and use them as operational relays. Between October 17 and November 2, that campaign compromised two dozen Check Point Security management servers across 22 organizations.

Internet Exposure

#

Shadowserver currently tracks more than 900 Rejetto HFS instances exposed to the internet. The largest concentrations appear in China (205 instances) and the United States (121 instances), though the dataset does not distinguish between production servers, honeypots, or already-patched systems.

These types of vulnerabilities are a frequent attack vector for malicious cyber actors and pose significant risks to the federal enterprise.

— CISA advisory

Impact analysis

Middle East enterprises running self-hosted file-sharing infrastructure should audit for Rejetto HFS deployments and apply vendor patches immediately. The vulnerability's low complexity and public exploitation make it a high-probability target for opportunistic access brokers and ransomware affiliates operating in the region. Organizations using Check Point management servers should also verify integrity given the documented GT13 campaign.

Synthesised from

1.

https://www.bleepingcomputer.com/news/security/cisa-orders-feds-to-patch-critical-hfs-flaw-exploited-in-attacks-by-thursday/

Save

Your saved stories →

Share this story

Send it on, or link to it from your own site — this address is permanent.

Share

X

Facebook

LinkedIn

WhatsApp

Telegram

Reddit

Email

Copy link

Copy citation

Cite this story

CISA Mandates Federal Agencies Patch Critical HFS RCE Flaw by Thursday — GazeWire, Dec 1, 2026

Something wrong with this story?

If a fact is wrong, out of date, or unfair to a country, group or side, tell us and an editor will read it. We take no side for or against anyone, and we correct what we get wrong.

Report an issue

Thank you — we have your report.

An editor will read it. If we got something wrong we will correct the story and say what changed; if we stand by it, we will say why.

Your reference:

What happens next is set out in
Our corrections policy

Comments

Related coverage

Cybersecurity, Cybercrime & Data

Important

Market moving

AI Deepfakes Force Service Desk Verification Overhaul as Vishing Surges

Cybersecurity, Cybercrime & Data

Linux Kernel USB2Shell Flaw Allows Root Access via Malicious USB Devices

Cybersecurity, Cybercrime & Data

Docker Sandboxes flaw exposed AI API keys via malicious kit updates

Cybersecurity, Cybercrime & Data

Malicious 2FA and AI Apps Removed from Microsoft Store After Backdoor Discovery

Share

Back to top
