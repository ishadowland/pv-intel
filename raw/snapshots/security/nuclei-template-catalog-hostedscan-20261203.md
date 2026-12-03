<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://hostedscan.com/nuclei-vulnerability-scan -->
<!-- fetched_at: 2026-12-03 07:21:09 -->
<!-- sha256: 06413964c230ab1ac3d8d099fb47cc9af80762b9cae4b25a49eba14df39ff4a4 -->

Nuclei online vulnerability scan | HostedScan Nuclei Online Vulnerability Scan
Template-based scanner for CVEs, exposed files, misconfigurations, and default credentials across web apps, APIs, and infrastructure
After you submit, we'll scan your target for a wide range of security vulnerabilities and email you a detailed report with actionable findings.
Scan now for free Scan now for free

10,000+
signed templates in the official nuclei-templates project

1,400+
templates for vulnerabilities on the CISA and VulnCheck KEV lists

31,000+
GitHub stars

Scanner highlights
Nuclei template scanning on HostedScan
Nuclei runs thousands of community-written templates against your targets and reports exact matches. HostedScan hosts the scanner and runs only signed templates, so you get the coverage without maintaining a scanner.

10,000+ signed templates
The official nuclei-templates project, signed templates only

3,500+ CVE templates
Including 1,400+ templates for vulnerabilities on the CISA and VulnCheck KEV lists

Exposures and misconfigurations
Exposed .git and .env files, public Swagger docs, missing security headers, CORS

Default credentials
Grafana, Jenkins, and other admin panels still on factory logins

Web, API, and network
HTTP, DNS, SSL, and network templates in one run

Rate limited
Request rates are capped per scan to keep load on production low

Nuclei
Template-based scanning for known vulnerabilities

Nuclei is an open-source scanner from ProjectDiscovery . Instead of fingerprinting software versions, it runs YAML templates that each describe one check: the requests to send and the response that confirms the issue. The nuclei-templates project maintains more than 10,000 templates, and new ones land within hours of a major disclosure.
HostedScan runs Nuclei against websites, APIs, and hosts, then reports every match as a risk with the template name, severity, and the URL it matched at. Because Nuclei looks for direct evidence of a vulnerability, it pairs well with OpenVAS, which infers vulnerabilities from versions and configurations. Running both catches issues that either one alone would miss.

How HostedScan runs Nuclei
A template describes the exploit:
Each template sends the requests needed to trigger a specific issue and matches on the response. A finding means the target responded the way the vulnerable software does, which keeps false positives low.

Signed templates only:
HostedScan runs the official nuclei-templates project and skips unsigned templates, templates that need a headless browser, and templates that need an out-of-band callback server.

Tuned for production targets:
Every scan runs under a request rate cap, and redirects are followed on the same host only. Scans stay light on the target and never follow redirects to third-party domains.

HostedScan runs 10,000+ signed templates from the official nuclei-templates project.
Template ids, names, and severities as they appear in the project and in HostedScan results.

Actively exploited CVEs Template id
Name
Severity

CVE-2021-44228
Apache Log4j2 Remote Code Injection
Critical

CVE-2024-3400
GlobalProtect - OS Command Injection
Critical

CVE-2024-21887
Ivanti Connect Secure (9.x, 22.x) and Ivanti Policy Secure (9.x, 22.x) - Command Injection
Critical

CVE-2023-4966
Citrix Bleed - Leaking Session Tokens
High

CVE-2021-26855
Microsoft Exchange Server SSRF Vulnerability
Critical

CVE-2021-34473
Exchange Server - Remote Code Execution
Critical

CVE-2022-22965
Spring - Remote Code Execution
Critical

CVE-2023-22515
Atlassian Confluence - Privilege Escalation
Critical

CVE-2024-4577
PHP CGI - Argument Injection
Critical

CVE-2023-34362
MOVEit Transfer - Remote Code Execution
Critical

Exposures and misconfigurations Template id
Name
Severity

git-config
Git Configuration - Detect
Medium

laravel-env
Laravel - Sensitive Information Disclosure
High

springboot-env
Springboot Env Actuator - Detect
Low

docker-compose-config
Docker Compose - Detect
Medium

elasticsearch
ElasticSearch Information Disclosure
Low

swagger-api
Public Swagger API - Detect
Info

cors-misconfig
CORS Misconfiguration
Info

http-missing-security-headers
HTTP Missing Security Headers
Info

Default logins and admin panels Template id
Name
Severity

grafana-default-login
Grafana Default Login
High

jenkins-weak-password
Jenkins Default Login
High

phpmyadmin-panel
phpMyAdmin Panel - Detect
Info

And thousands more templates

Ready to run a Nuclei scan in seconds?
Get the full power of Nuclei without installing a thing. That's HostedScan.
After you submit, we'll scan your target for a wide range of security vulnerabilities and email you a detailed report with actionable findings.
Scan now for free Scan now for free

Six scanners, one dashboard

Nuclei plus five more scanners
Point more than one scanner at a target and work every finding from the same risk list.

Greenbone OpenVAS
Network CVEs and misconfigurations

Run Greenbone OpenVAS Tenable Nessus
Network scanning on the Professional plan

Run Tenable Nessus OWASP ZAP
Web application and API scanning

Run OWASP ZAP Nmap
TCP and UDP port discovery

Run Nmap SSLyze
TLS configuration and certificates

Run SSLyze

Benefits of using HostedScan

What HostedScan adds to Nuclei

Mitigate security vulnerabilities
Discover CVEs, OWASP Top 10 vulnerabilities, and exploitable weaknesses across your entire infrastructure. Get prioritized remediation guidance with CVSS scoring and actionable risk classifications. Fix what matters first.

External scanning

Manage your risk exposure
With regulations such as GDPR and CCPA, failure to maintain reasonable security procedures is grounds for lawsuits and fines.

Get started

Meet compliance requirements
Vulnerability scanning is essential for your compliance with SOC 2, ISO 27001, cyber insurance, and more.

Compliance use cases

Detect misconfigurations
90% of cyber attacks exploit simple misconfigurations, not zero-days. Detect exposed ports, weak credentials, outdated software, and common security gaps before attackers do: automatically, every day.

Get started
Map your attack surface
Your infrastructure changes constantly. Automatically discover and monitor all websites, servers, networks, and APIs, maintaining complete visibility of your attack surface without manual tracking.

Get started

Start your 14-day trial
14 days free. No credit card required.
See a sample report

Our Customers

5,000+ MSPs and IT teams who move faster

Quick Answers

Frequently asked questions
Our knowledge base contains answers to technical questions, and you can always contact us for more details on our plans, pricing, or any questions.
Contact Support

What does a Nuclei scan check for? Nuclei runs the official nuclei-templates project against your targets: 10,000+ signed templates covering 3,500+ CVEs, including 1,400+ templates for vulnerabilities on the CISA and VulnCheck KEV lists, plus exposed configuration files, open admin panels, default credentials, missing security headers, and other misconfigurations.

Which templates does HostedScan run?
Is it safe to run Nuclei against production?
How is Nuclei different from OpenVAS?
Which plan includes Nuclei?
How current are the templates?

Speed and power ,
without the complexity
The world's leading vulnerability scanners, all in one platform.

After you submit, we'll scan your target for a wide range of security vulnerabilities and email you a detailed report with actionable findings.
Scan now Scan now
