<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://gbhackers.com/hackers-set-freezer-controls-to-100c/ -->
<!-- fetched_at: 2026-11-29 07:14:37 -->
<!-- sha256: f9bd02f457e18adb216c5f8af464b846d3cf795e3f245a855931936499dada77 -->

Hackers Set Freezer Controls to 100°C, Then Lock Technicians Out of the System

gbhackers.

Saturday, November 28, 2026

Linkedin
RSS
Twitter

gbhackers.

Home

Threats

Cyber Attack

Data Breach

Vulnerability

What is

DFIR

Top 10

Follow us On Linkedin

Cyber Security News

2 min. Read

Hackers Set Freezer Controls to 100°C, Then Lock Technicians Out of the System

By Eswar

November 28, 2026

Share

Facebook

Twitter

Pinterest

WhatsApp

Attackers compromised the remote cold-chain management platform of Salamerija Alpija, a meat-processing plant run by the Tolmin Agricultural Cooperative in Slovenia.

They pushed freezer chamber setpoints to 100°C. The intrusion was disclosed on November 26, 2026, and is the latest in a run of attacks on European refrigeration infrastructure.

Around noon, an employee on a routine inspection noticed the abnormal setpoint in a freezer chamber. Suspecting a cyberattack, staff checked other sites. They found tampered setpoints of 20°C instead of 2–3°C in a slaughterhouse and a retail store refrigerator.

Hackers Set Freezer Controls to 100°C

A service technician then tried to authenticate to the supervisory control interface. The session was blocked, and the screen showed an image of Italian politician Matteo Salvini with an Italian caption.

The lockout and defaced login screen point to administrative takeover of the web-based management console. This tradecraft resembles Iranian-affiliated actors who exploit industrial PLCs and manipulate HMI displays so that operators lose reliable visibility into process state.

The setpoint change also bypassed the plant’s alarm logic. The system raises alerts when temperatures fall unexpectedly. The attacker changed the parameter in the digital control layer, so the deviation thresholds never fired.

Slovenian police are investigating unauthorized intervention in the remote-control system for cooling and freezing devices. The cooperative disconnected all refrigeration controllers from the network and switched to manual setpoints. Staff now check temperatures every few hours.

Tolmin said the goods at risk were about €250,000. No product spoiled, because staff caught the change before chamber temperature climbed. Director Nikola Šavle said the outcome could have been far worse if the attack had landed over a weekend, when the facilities are unstaffed.

Internet-reachable controllers without strong authentication remain the dominant entry point in this class of attack. Passive Shodan analysis found 6,330 internet-exposed ICS devices near U.S. data centers , including BACnet controllers and Niagara Framework instances that expose cooling and power management planes.

Exposed HMI services of this kind can give remote operators full read/write control, including creating accounts and locking out legitimate users.

The Tolmin incident follows earlier attacks across Europe. In early November, dozens of stores in Belgium, Luxembourg, Sweden, Ireland, the Netherlands, and Estonia reported refrigeration temperatures as high as 50°C.

An Estonian cold-technology distributor said attackers reached the control computer of an older Danfoss refrigeration system. It added that some legacy units were not updated after a similar French attack in October, which affected hundreds of stores.

Investigators have not attributed the Slovenian attack. The pattern is consistent with opportunistic abuse of exposed OT management planes. It resembles CyberAv3ngers operations against PLCs , where actors authenticate with default or weak credentials, alter setpoints, and manipulate HMI/SCADA displays.

Defenders should remove refrigeration controllers from direct internet exposure. Remote access should sit behind VPN gateways with multi-factor authentication.

Organizations should also enforce unique credentials and segment OT from corporate IT networks. Monitoring should flag out-of-band setpoint changes, unexpected writes over Modbus TCP (port 502), and EtherNet/IP (port 44818).

Independent temperature sensors that do not depend on the control platform would restore alarm coverage if the primary system is compromised.

Teams should also keep offline, integrity-checked backups of controller configurations. They should also disable default administrative interfaces and keep firmware current on legacy units.

Join 16,000+ SOC teams using ANY.RUN to streamline threat investigations and reduce manual effort. Explore for your team

Tags
cyber security
Cyber Security News

Eswar Eswar is a Cyber security content editor with a passion for creating captivating and informative content. With years of experience under his belt in Cyber Security, he is covering Cyber Security News, technology and other news.

Hot this week

Infosec- Resources
How To Access Dark Web Anonymously and know its Secretive and Mysterious Activities

June 4, 2023 1

What is Deep Web

The deep web, invisible web, or...

SOC Architecture
How to Build and Run a Security Operations Center (SOC Guide) – 2023

June 3, 2023 12

Today’s Cyber security operations center (CSOC) should have everything...

Cyber Security News
Russian Hackers Bypass EDR to Deliver a Weaponized TeamViewer Component

October 18, 2023 0

TeamViewer's popularity and remote access capabilities make it an...

Checklist
Web Server Penetration Testing Checklist – 2026

January 6, 2026 0

Web server pentesting is performed under three significant categories: identity,...

Infosec- Resources
ATM Penetration Testing – Advanced Testing Methods to Find The Vulnerabilities

June 4, 2023 4

ATM Penetration testing, Hackers have found different approaches to...

Topics

Acquisition
Adobe
Adware
AI
Amazon
Amazon AWS
AMD
Android
Anti Virus
Antimalware
ANY RUN
Apache
API
Apple
APT
Artificial Intelligence
Avast
AWS
Azure
Backdoor
Bitcoin
Bluetooth
Botnet
Browser
Buffer over flow
Bug Bounty
Business
Chatbots
ChatGPT
Checklist
Chrome
Cisco
CISO
CISO Advisory
Cloud
Cloud Security
Cloudflare
Computer Security
Course
CPU
Cross site Scripting
cryptocurrency
Cryptocurrency hack
CVE/vulnerability
Cyber Advisory
Cyber AI
Cyber Attack
Cyber Crime
cyber security
Cyber security Course
Cyber Security News
Cyber Security Resources
Cybersecurity Newsletter
Dark Web
Data Breach
Data Governance
DDOS
Deals
DeepSeek
Discord
DNS
Dos Attack
Drive
Dropbox
Education
Email
Email Security
Ethical Hacking
Exploit
Exploitation Tools
Extratorrents
FACEBOOK
Featured
Firefox
Firefox News
Firewall
Forensics Tools
game
GenAI
GitHub
GitLab
Gmail
Google
Google dorks
Governance
GRC
Hacking Books
Hacks
Hardware Hacking
HBO
HTML
HTTP
IBM
IIS
Incident Response
Information Gathering
Information Security Risks
Infosec- Resources
Insider Threats
Instagram
More

Cyber Security News
pCloud Pass Hit by Cyberattack, Exposing User Emails and Triggering Suspicious Login Alerts

0

pCloud has confirmed a cyberattack on its pCloud Pass...

Cyber Security News
Boston Scientific Data Breach – Hackers Steal Personal Information via Voice Phishing Attack

0

Boston Scientific has confirmed that a voice phishing (vishing)...

Cyber Security News
Hong Kong’s Octopus Payment System Hit by Cyberattack, Exposing Data of Nearly 30,000 Customers and Merchants

0

Octopus Cards Limited, the Hong Kong smart-card and payments...

Cyber Security News
12-Year-Old Linux Kernel Flaw Allows Hackers to Take Over Servers Without Passwords

0

A pre-authentication heap overflow in the Linux kernel's in-kernel...

Cyber Security News
Telegram Warns iPhone Users of Widespread Cyberattacks Exploiting Outdated iOS Versions

0

Telegram pushed an in-app notice on November 27 telling...

cyber security
Hackers Use Fake Facebook Ads to Spread Malware That Steals Business Accounts and Emails

0

Cybercriminals are buying the same Meta ad inventory that...

cyber security
Hackers Hide Malware as Google Sheets to Secretly Read Your Gmail Messages

0

Remus Stealer's operators are advertising a way to open...

CVE/vulnerability
GitHub RCE Vulnerability Allows Hackers to Compromise Servers With a Single Git Push Command

0

A serious vulnerability in GitHub's internal Git infrastructure allowed...

Related Articles

pCloud Pass Hit by Cyberattack, Exposing User Emails and Triggering Suspicious Login Alerts

Cyber Security News

November 28, 2026

Boston Scientific Data Breach – Hackers Steal Personal Information via Voice Phishing Attack

Cyber Security News

November 28, 2026

Hong Kong’s Octopus Payment System Hit by Cyberattack, Exposing Data of Nearly 30,000 Customers and Merchants

Cyber Security News

November 28, 2026

12-Year-Old Linux Kernel Flaw Allows Hackers to Take Over Servers Without Passwords

Cyber Security News

November 28, 2026

Telegram Warns iPhone Users of Widespread Cyberattacks Exploiting Outdated iOS Versions

Cyber Security News

November 28, 2026

Recent News

pCloud Pass Hit by Cyberattack, Exposing User Emails and Triggering Suspicious Login Alerts

Eswar - November 28, 2026

Boston Scientific Data Breach – Hackers Steal Personal Information via Voice Phishing Attack

Eswar - November 28, 2026

Hong Kong’s Octopus Payment System Hit by Cyberattack, Exposing Data of Nearly 30,000 Customers and Merchants

Eswar - November 28, 2026

12-Year-Old Linux Kernel Flaw Allows Hackers to Take Over Servers Without Passwords

Eswar - November 28, 2026

Telegram Warns iPhone Users of Widespread Cyberattacks Exploiting Outdated iOS Versions

Eswar - November 28, 2026

Hackers Use Fake Facebook Ads to Spread Malware That Steals Business Accounts and Emails

Mayura Kathir - November 27, 2026

gbhackers.

GBHackers on Security is a top cybersecurity news platform, delivering up-to-date coverage on breaches, emerging threats, malware, vulnerabilities, and global cyber incidents.

Company

Advertise

Vulnerability

Contact Us

Terms of Service

Resources

Web Server Penetration Testing Checklist – 2026

10 Best Deep Web Search Engine Alternatives for Google and Bing – 2026

SN1PER – Most Advanced Automated Penetration Testing Tool – 2026

Subscribe

Advertise

Vulnerability

Contact Us

Terms of Service

Copyright @ 2016 - 2026 GBHackers On Security - All Rights Reserved

Linkedin
RSS
Twitter
