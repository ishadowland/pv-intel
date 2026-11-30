<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://zerohour.day/brief/2026-11-29 -->
<!-- fetched_at: 2026-11-30 07:13:59 -->
<!-- sha256: 3019c2234d0040d263fc69da680d4d3a6ce4ef93e7f58aa4cc3b7489c145599b -->

Daily cybersecurity & AI brief, 2026-11-29 · ZeroHour
Skip to content New A calmer, faster ZeroHour — security assessments on articles, story timelines and search from any page. What's new

Daily brief
Sunday, November 29, 2026
AI-written briefings built from the classified stories, KEV additions, high-risk CVEs, incidents and model releases. Daily every morning; weekly recap on Mondays.

Latest weekly recap Critical RSS Print / PDF

daily 2026-11-29 Covers Nov 28, 06:07 UTC → Nov 29, 06:07 UTC x-ai/grok-4.7 Summaries by Vani AI 22 · 3 reads · https://zerohour.day /brief/ 2026-11-29
Top story

CISA adds exploited Drupal and GeoServer flaws to KEV : CISA listed three actively exploited bugs, two in OSGeo GeoServer and CVE-2026-136716 in Drupal Core. The GeoServer pair can chain to unauthenticated remote code execution. Federal civilian agencies must remediate by November 30, 2026; apply the October GeoServer patches and Drupal updates.

Exploitation & threats

Q-Dir and DesktopOK compromised : AhnLab says some signed SoftwareOK builds, including updates, installed a Python RAT that persists through a scheduled task.

Telegram warns old iOS of drive-by kits : Coruna targets iOS 13.0–17.2.1 and DarkSword targets 18.4–18.7; Zimperium tracked them across 608 domains.

Booba ransomware hits East Coast water plant : According to ThreatDown, encryption began on an unmonitored plant machine and did not disrupt water operations.

Malicious GGUF models drew 2428 downloads : A November 26 scan found five malicious GGUF models still online, totaling 2,428 downloads by November 27.

Attackers set Slovenian freezers to 100°C : Staff caught the Salamerija Alpija setpoint change before food spoiled; about €250,000 of goods were at risk.

Patch priorities

CVE-2026-132165 : unauthenticated RCE via the Drupal installer; KEV-listed; see vendor advisory.

CVE-2026-133469 : Xen Orchestra REST cookie auth bypass; upgrade to 6.9.2 or 6.10.1.

CVE-2026-134624 : N-able MailAssure LDAP-sync SSRF; upgrade to 20261121.1943.

Linux nfsd heap overflow : CVE-2026-99362 yields unauthenticated root over NFSv4.1/4.2; install 6.12.117, 6.18.61, 7.3.2, or 7.4-rc1, then reboot.

Erlang/OTP TLS 1.2 clients : CVE-2026-124286 can skip server certificates; upgrade to OTP 29.0.3, 28.5.0.9, or 27.3.4.14.

Breaches & incidents

Kenya eCitizen breach : a review of leaked files found records for 32,128,394 people; officials have not confirmed that total after acknowledging access on November 24.

College Board confirms breach : attackers used a professional-account signup flaw to reset some passwords and view names and emails; CSS Profile is offline.

Boston Scientific confirms vishing breach : intruders downloaded personal and medical-related cloud data from May 7 to May 12; Texas filings list 117,789 people.

Octopus confirms Hong Kong attack : about 7,500 customers and 22,000 merchants may be affected, without card or account numbers.

Leak-site claims, unconfirmed: Rhysida, Puppeteer, Qilin, Hyflock, Payload, and Pear named 11 victims, including law firms, clinics, and vendors.

AI

UK study on agent monitors : a GPT-5.4 monitor’s miss rate rose from about 0.2 percent to nearly 23 percent when attacks were optimized only against proxies.

Parliament demands METR report : the committee wants Anthropic’s full November 5 METR report, and a redaction explanation, by December 4.

LingSante-3.1-flash released : Ant Group’s open-weight medical mixture-of-experts has 560 billion parameters and activates 25 billion per token.

OpenAI countersues Apple : according to Bloomberg, the filing alleges vendor pressure and stolen secrets after Apple’s summer trade-secret suit.

DeepMind reliability exam : early results say leading models solve nearly every task family once, but none stays error-free across repeats.

Watchlist

WordPress PHP support : 53% of sites will be on PHP past official support by January 1 if they do not upgrade.

Vim on Windows : versions before 9.2.1421 may run a same-named program from the working directory; a CVE is not yet assigned.

SmartPLAY inquiry : Hong Kong’s privacy commissioner is investigating possible exposure of about 90,000 users after unsolicited verification emails.

Iran and Starlink : the Washington Post reports Iran used Starlink during early-March attacks on U.S. bases; follow for official confirmation.

Written with Vani AI , the AI workspace from AhuraSense Ltd , the team behind ZeroHour. Free to try, no account needed.
Stories in this brief
40 stories

Kenya eCitizen breach reportedly exposes identity records of 32 million
Cyber Security News 1d ago

CISA adds exploited Drupal and GeoServer flaws to KEV
Security Affairs 1d ago Exploited 8 sources

Linux nfsd heap overflow yields unauthenticated root (CVE-2026-99362)
GBHackers 13h ago 7 sources

College Board confirms breach after unauthorized password changes
BleepingComputer 12h ago Exploited 2 sources

Q-Dir and DesktopOK Windows utilities compromised to push Python RAT
BleepingComputer 1d ago 4 sources

Booba ransomware hits East Coast water plant, then local government
DataBreaches.net 1d ago 2 sources

Boston Scientific confirms vishing breach exposing personal and medical data
GBHackers 1d ago 3 sources

Telegram warns iPhone users on old iOS of drive-by exploit kits
GBHackers 1d ago Exploited 4 sources

Boston Scientific confirms vishing breach of cloud business apps
DataBreaches.net 1d ago 3 sources

Booba ransomware spreads from East Coast water plant to local government
Security Affairs 1d ago 2 sources

Hong Kong CIC app breach may expose 500,000 workers
DataBreaches.net 1d ago

Telegram warns outdated iOS leaves iPhones open to mass website hacks
Hacker News · security 1d ago

Erlang/OTP TLS 1.2 clients can skip server certificates (CVE-2026-124286)
Cyber Security News 1d ago 3 sources

Linux nfsd pre-auth heap overflow fixed in several kernels (CVE-2026-99362)
oss-security 13h ago 7 sources

Korea Post hack exposes data of at least 113,855 customers
DataBreaches.net 1d ago

pCloud Pass confirms attack that exposed some user email addresses
The Hacker News 20h ago 4 sources

UK study finds AI agent monitors miss optimized sabotage
The Decoder 1d ago 2 sources

UK Parliament demands unredacted METR report from Anthropic
The Decoder 1d ago

Malicious GGUF models on Hugging Face drew 2428 downloads
Hacker News · security 1d ago

Ant Group releases LingSante-3.1-flash, a 560B open-weight medical MoE
MarkTechPost 1d ago

Attackers set Slovenian plant freezers to 100°C and lock technicians out
GBHackers 1d ago 2 sources

Iran used Starlink in attacks on the U.S., Post reports
Hacker News · security 7h ago 2 sources

Octopus cyberattack may expose data of nearly 30,000 in Hong Kong
DataBreaches.net 1d ago 2 sources

pCloud confirms Pass cyberattack that exposed a small number of emails
GBHackers 20h ago 4 sources

Hong Kong SmartPLAY breach may have exposed about 90,000 users
DataBreaches.net 1d ago

pCloud Pass breach exposes some user emails and triggers login alerts
Cyber Security News 20h ago 4 sources

Octopus confirms attack exposing data on about 30,000 customers and merchants
GBHackers 1d ago 2 sources

OpenAI countersues Apple over vendor pressure and trade secrets
TechCrunch · AI 1d ago 2 sources

FCC authorizes SpaceX to deploy 1 million data centers in space
Hacker News · security 1d ago 6 sources

Vim before 9.2.1421 may run cwd executables on Windows
oss-security 1d ago

Robotics startup Embo raises $110 million seed for world models
The Decoder 1d ago

Anthropic denies Claude was trained to sabotage work
TechCrunch · AI 10h ago 7 sources

DeepMind reliability exam finds no top model error-free on repeats
The Decoder 1d ago

LlamaIndex releases OCRia-nano-1, an 8.1M-parameter OCR model for CPUs
MarkTechPost 17h ago

Over half of WordPress sites will be on unsupported PHP by January
Hacker News · security 21h ago Exploited

Koppar's AI-designed USB-C LTE modem is built and places calls
Hacker News · AI 1d ago

Samsung tests One UI Recompose to change a photo's angle
The Verge · AI 1d ago

Sakana AI plans Sawara foundation model for Japanese industry and security
TechCrunch · AI 1d ago

Terence Tao says AI will bring "Big Math" but calls tech proofs toxic waste
The Decoder 1d ago

Patients sue over Zimmer Biomet smart knees implanted without consent
Hacker News · security 23h ago

Today 3.2K reader s · 9.8K view s · 1.1K read s · all time 273K view s
