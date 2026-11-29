<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://expertinsights.com/news/greynoise-check-point-management-servers-gt13 -->
<!-- fetched_at: 2026-11-29 07:26:33 -->
<!-- sha256: ca0b2456de870dbfc022a9355a32c57bd4a50a6f8187d1f04de3f44503d87f98 -->

Attackers Hijacked Check Point Firewall Management Servers at 22 Organizations, GreyNoise Says

Attackers Hijacked Check Point Firewall Management Servers at 22 Organizations, GreyNoise Says

The unattributed campaign stole firewall data while hiding behind VPN exits and victims' own devices, and GreyNoise expects it is still active.

Published on Nov 25, 2026

Written by

Alessandro Mascellino

Update, November 25, 2026: This article has been updated with a statement from Check Point.

GreyNoise has uncovered an unattributed campaign that compromised the Check Point Security Management Servers of at least 22 organizations worldwide and took data from 24 of those servers. The company, which tracks the activity as GT13, detailed it in a Nov. 23 report .

Confirmed activity ran from Oct. 17 to Nov. 2 and hit organizations with assets in 17 countries, including the UK, France, Germany, India, South Korea, Australia and the US.

Victims spanned financial services, energy, government, transportation, mining, engineering and manufacturing, with no clear regional or industry pattern. GreyNoise has not linked GT13 to a known group or reached a view on its motive or origin, and said it was working with government partners and CERTs to alert victims.

In a statement to Expert Insights, Check Point said the activity involves CVE-2026-16232, “a previously disclosed vulnerability with patches already available,” and “does not represent a new vulnerability or exploitation technique.”

“Our priority remains ensuring customers apply the available updates and follow Check Point’s published hardening guidance to restrict management access and identify suspicious activity,” the company said.

Check Point said successful remote exploitation depends on the management server being accessible from the internet and Trusted Clients not being properly restricted. It advised customers to patch, restrict management access to trusted networks and IP addresses, avoid setting Trusted Clients to “Any,” and review SmartConsole Audit Logs for suspicious application-token authentication activity.

Management Access Exposed Firewall Data

According to the GreyNoise write-up, at one victim, the attacker abused a Check Point SmartConsole authentication bypass, CVE-2026-16232, to run more than 100 administrative jobs on its management servers. Among them, it copied the firewall database and the internal certificate authority, issued itself a new certificate and unloaded security policies, a step GreyNoise said would switch off the firewall.

It went on to probe Citrix NetScaler, Ivanti Connect Secure, VMware vCenter, Microsoft Exchange and domain controllers with older exploits, and its password-spraying scripts used usernames and passwords tailored to the organization.

On Oct. 26, a bulk certificate job ran across 24 compromised management servers. It failed, but the errors it sent back gave GreyNoise enough detail to work out who many of the victims were and alert them, in some cases via government partners.

Firewall vendors have been in attackers’ sights elsewhere too: last month, Palo Alto Networks urged updates as hackers exploited the PHP2Shell vulnerability .

Hiding Behind VPN Exits and Victims’ Own Devices

Every one of the 99 IP addresses GreyNoise saw belonged either to ExpressVPN’s exit points or to victims’ compromised Check Point devices. The attacker also took over a separate server through what GreyNoise believes was an unpatched Rejetto HFS flaw, CVE-2026-61500, and turned it into a staging point for command output and stolen data.

When other attackers began scanning that server in early November, GT13 checked it for a Linux networking flaw, CVE-2026-98432, and tried to filter out traffic that could trigger it, protecting its relay from anyone else exploiting the bug.

GreyNoise also suspects much of the scanning, exploitation and tool-building was automated with AI models and agents, alongside hands-on work. AI tools have featured in other intrusions too, including a case where Anthropic’s Claude helped an adversary map a path into OT systems .

GreyNoise said it lost sight of the activity around Nov. 2, but because the attacker still had a foothold on victims’ Check Point devices, it expects the campaign has continued.

The company added it had not been able to establish when or how the attacker first got into the Check Point servers, which it had reached before taking over the relay.

Top Stories

Cybercrime

How KadNap Turns Hacked Routers and Storage Drives Into Proxies for Sale

Vulnerabilities

Microsoft Says an Entra Connect Health Flaw Exposed Admin Emails and Tenant Details

Vulnerabilities

How a Single Pull Request Could Have Exposed a Microsoft WinGet Moderator's GitHub Token

Written By

Alessandro Mascellino

Cybersecurity Reporter

Alessandro Mascellino is a British-Italian freelance journalist specializing in technology and gaming. He has contributed to several publications, including Wired, The Independent, and Android Police. By day, he works as a journalist. By night, he co-manages a game studio that creates narrative games.

Top Stories

How KadNap Turns Hacked Routers and Storage Drives Into Proxies for Sale

Microsoft Says an Entra Connect Health Flaw Exposed Admin Emails and Tenant Details

How a Single Pull Request Could Have Exposed a Microsoft WinGet Moderator's GitHub Token

Industry Perspectives

How to Choose an AI Security Solution: 7 Things CISOs Should Check

CISO Q&A: Jake Bernardes On Why Your Resilience Tests Aren’t Working

CISO Q&A: Netskope CISO James Robinson On Project Glasswing And The Reality Of Frontier AI
