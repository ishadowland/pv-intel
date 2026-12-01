<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://kyberkit.com/en/articles/react2keys-react2shell-secrets-theft-400-organizations-cloudsek -->
<!-- fetched_at: 2026-12-02 07:34:04 -->
<!-- sha256: 8bbc6fff8103eef82c3837fd5ee00c16d03737b10025167af3f7bdb06a14c4cd -->

React2Keys: React2Shell used to steal 50,000 secrets

Skip to content

Key points

CloudSEK, 30 Nov 2026: the React2Keys campaign stole more than 50,000 credentials from over 19,000 hosts at more than 400 organisations in dozens of countries. The researchers gained access to the attacker's infrastructure and logs.
The way in was React2Shell (CVE-2025-55182, CVSS 10.0) in React Server Components: a single unauthenticated POST request runs code on the server. Fixes have been available since 3 December 2025.
The attacker found targets in Certificate Transparency logs and read environment variables, .env files, cloud credentials and the Kubernetes token, then validated and abused the keys – including Claude Code tokens and AI API keys billed to victims.
A foreign SSH key with the comment bluelocale-foothold was added to compromised servers. Patching does not remove it, and stolen secrets stay valid until you rotate them.

Vulnerabilities: CVE-2025-55182

The campaign was documented by CloudSEK 's Global Threat Intelligence team in its write-up of 30 November 2026. The researchers gained access to the attacker's infrastructure – a toolkit of more than 900,000 files and an exfiltration log of 1.9 million lines – and used it to reconstruct what the operator did. According to BleepingComputer , the main wave ran for ten days, from 9 to 19 November 2026.

What happened

The attacker stole more than 50,000 credentials from over 19,000 hosts at more than 400 organisations . Victims are not concentrated in one sector: they range from enterprise to small-business infrastructure in dozens of countries, typically CI/CD, cloud and AI systems.

The entry point was React2Shell (CVE-2025-55182) in React Server Components, which the React team fixed on 3 December 2025 and CISA added to its Known Exploited Vulnerabilities (KEV) catalogue two days later.

Automation did most of the work: finding targets, ranking the most valuable keys, validating them and abusing them. That is why CloudSEK calls the campaign "AI-powered".

Technical details

React2Shell is a deserialisation flaw: React's server code unsafely processes the payload of an HTTP request to a Server Function endpoint and executes the attacker's code, without authentication . The React team says any app that supports React Server Components is vulnerable, even if it defines no Server Function of its own.

How the React2Keys campaign worked, according to CloudSEK 1. Every three minutes the attacker polls six Certificate Transparency logs and treats newly issued certificates as a target list; 2. Domains are fingerprinted for Next.js (about 3% pass), with attempts to bypass WAFs by connecting to the origin server directly; 3. A single unauthenticated POST request exploits CVE-2025-55182 and runs code on the server; 4. The code reads environment variables, .env files, cloud credentials, SSH keys and the Kubernetes token, then pivots via cloud metadata, databases and GitHub for more secrets; 5. Keys are ranked by value, validated and abused; the attacker's own SSH key is added to the server 1 Every three minutes the attacker polls six Certificate Transparency logs and treats newly issued certificates as a target list 2 Domains are fingerprinted for Next.js (about 3% pass), with attempts to bypass WAFs by connecting to the origin server directly 3 A single unauthenticated POST request exploits CVE-2025-55182 and runs code on the server 4 The code reads environment variables, .env files, cloud credentials, SSH keys and the Kubernetes token, then pivots via cloud metadata, databases and GitHub for more secrets 5 Keys are ranked by value, validated and abused; the attacker's own SSH key is added to the server Simplified from CloudSEK, 30 Nov 2026
CloudSEK lists AWS keys and temporary sessions, Azure managed-identity tokens, Google Cloud service-account keys, API keys for around ten AI providers (Anthropic, OpenAI, Gemini and others), Claude Code login tokens, GitHub , Slack and Telegram tokens, PostgreSQL, Redis and MongoDB credentials, secrets pulled from Infisical vaults, crypto exchange keys and wallet private keys among the stolen data.

The attacker validated stolen AI keys through several services (OpenRouter, Azure AI Foundry, Gemini) and refreshed Claude Code tokens so that victims' subscriptions paid for the AI usage. CloudSEK says stolen AWS keys were also used to unlock access to Claude models in Amazon Bedrock, and victims' cloud accounts helped fund servers for further scanning.

Who is affected

The vulnerable packages are react-server-dom-webpack , react-server-dom-parcel and react-server-dom-turbopack at versions 19.0, 19.1.0, 19.1.1 and 19.2.0 , along with frameworks that use them: Next.js , React Router, Waku, @parcel/rsc , @vitejs/plugin-rsc and rwsdk. React is fixed in 19.0.1, 19.1.2 and 19.2.1 . Fixed Next.js releases include 14.2.35, 15.0.8, 15.1.12, 15.2.9, 15.3.9, 15.5.10, 16.0.11 and 16.1.5; check the exact version for your branch in the React advisory (it gives conflicting numbers for the 15.4 line).

Those most at risk left a vulnerable app exposed to the internet after December 2025, especially if the same server holds keys to cloud and other services.

How to tell if you were compromised

CloudSEK published one concrete indicator: the SSH key the attacker appended to authorized_keys files.

ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAINiNfAw552VRo+E3mBu/MHaVsRDcN0BMGuVCjgIyHbb3 attacker public key
bluelocale-foothold key comment
To search a server (read-only):

grep -rn "AAAAINiNfAw552VRo+E3mBu" /root/.ssh /home/*/.ssh 2>/dev/null
grep -rn "bluelocale-foothold" /root/.ssh /home/*/.ssh 2>/dev/null
A key comment is trivial to change, so review every other key, cron job and SSH login too. CloudSEK also recommends checking CloudTrail and cloud audit logs for new IAM users, Bedrock model-access changes, unexpected instances, unusual managed-identity and Kubernetes service-account activity, and unexpected AI provider spend. The write-up does not publish attacker IP addresses or domains. Our IOC extractor pulls indicators out of logs.

What to do

Update React (the react-server-dom-* packages) and your framework to a fixed version. The React team says hosting-provider mitigations are temporary and no substitute for upgrading.

Rotate every secret on any server where a vulnerable version ran: cloud, AI, databases, GitHub, SMTP, payment and registrar accounts, secrets managers. Revoke the old key first, then deploy the new one.

Remove foreign access – SSH keys, cron jobs, new IAM users and roles.

Do not rely on "we have no static keys". The attacker also abused cloud metadata tokens, managed identities and Kubernetes service accounts, so review their activity.

Limit the blast radius next time: do not run apps as root, give each app its own least-privilege secrets and avoid sharing hosts between applications.

Timeline

29 Nov 2025 – Lachlan Davidson reports the flaw through Meta's bug bounty.

3 Dec 2025 – React discloses the flaw and ships fixes; NVD publishes CVE-2025-55182 (CVSS 10.0).

5 Dec 2025 – CISA adds the flaw to the KEV catalogue.

9–19 Nov 2026 – main wave of the React2Keys campaign (per BleepingComputer).

30 Nov 2026 – CloudSEK publishes its write-up and an exposure check.

FAQ

I patched back in December 2025. Am I safe? If the vulnerable version was exposed for only a few hours after disclosure, the risk is low but not zero – React2Shell has been exploited since December 2025. If you patched later, treat the server as possibly compromised: rotate secrets and check authorized_keys and your cloud logs.

My app doesn't use Server Functions. Does this affect me? It can. According to the React team, any app that supports React Server Components is vulnerable even if it defines no Server Function endpoints itself. Purely client-side apps with no server are not affected.

Why isn't patching enough? The patch closes the door but does not undo what was already taken. Cloud, AI and database keys stay valid until you revoke them, and a planted SSH key gives the attacker access even to a patched server.

What is CloudSEK's exposure check? CloudSEK launched a page where you enter a domain or work email to see whether your organisation appears in the attacker's data. It is a third-party service, so you are sharing details about your organisation with it. The on-host checks below work without it.

Sources

CloudSEK – React2Keys: React2Shell exploitation and AI-powered credential theft (30 Nov 2026)
React – Critical Security Vulnerability in React Server Components (3 Dec 2025, updated 26 Jan 2026)
NVD – CVE-2025-55182
CISA – Known Exploited Vulnerabilities Catalog, CVE-2025-55182
BleepingComputer – AI-powered React2Keys campaign steals secrets from 400 organizations (30 Nov 2026)

Spotted a mistake? Let us know and we will correct it openly.

Related

Actively exploited

Mitel MiCollab: five AWV conferencing flaws exploited, attackers pivoted from the server into Active Directory

On 25 November 2026 CISA added five vulnerabilities in the Mitel MiCollab unified communications platform to its Known Exploited Vulnerabilities (KEV) catalog. All five sit in the Audio, Web and Video Conferencing (AWV) component and need no authentication. Mitel fixed them on 16 November, but according to Accenture attackers were already exploiting them the day before, and went on from the compromised server to domain controllers and databases.

Security news · 26 November 2026 · CVSS 10.0

Actively exploited

PAN-OS: Palo Alto fixes the Fragnesia kernel flaw attackers chained with PHP2Shell to root firewalls

On 24 November 2026 Palo Alto Networks published bulletin PAN-SA-2026-0015: fixed PAN-OS releases now include a patch for the Linux kernel flaw known as Fragnesia (CVE-2026-46300). In October, attackers chained it with the PHP2Shell bugs to get root on firewalls whose management web interface was reachable from the internet. If you run PAN-OS, install a release from the bulletin, take management off the internet and hunt for the indicators below.

Security news · 25 November 2026 · CVSS 7.8

Actively exploited

REDCap flaw CVE-2026-90817 allows unauthenticated code execution, and CISA now lists it as exploited

On 18 November 2026 CISA added CVE-2026-90817 to its Known Exploited Vulnerabilities (KEV) catalog. The flaw is in REDCap, the platform universities and hospitals use to collect research and clinical trial data. Anyone who knows the link to a single public survey can run code on the server without logging in (CVSS 9.8). The bug has been public since September and fixed versions exist. Palo Alto Networks Unit 42 described a campaign using it to install XMRig cryptominers back in October.

Security news · 19 November 2026 · CVSS 9.8
