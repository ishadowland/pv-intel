<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://intel.neosec.eu/en/cve/CVE-2026-125160 -->
<!-- fetched_at: 2026-12-02 07:21:34 -->
<!-- sha256: fcd0960763b32c09c605d39ecff6f2c7af55b706e8e2efcc56dfe07087f28cdc -->

TYPO3 CMS - Information Disclosure in Form Framework (CVE-2026-125160) | NEOSEC Intel
Skip to main content

What is affected, what to do
Files uploaded through FileUpload or ImageUpload elements are stored in an unguessable sub-folder that remains the same for the whole form session. If storing an uploaded file failed, for example because of a file name exceeding the file system's length limit, the raw error message was shown to the frontend user disclosing the storage path including the unguessable folder name and the server's temporary upload directory.
The vulnerability is being actively exploited; treat it as a priority. Update TYPO3 CMS to version 14.3.12, TYPO3 CMS to version 13.4.40, TYPO3 CMS to version 12.4.52. Immediate actions, mitigation and detection rules are in the runbook below.
Affected TYPO3 CMS lt 14.0.0..14.3.12
TYPO3 CMS lt 13.0.0..13.4.40
TYPO3 CMS lt 12.0.0..12.4.52
TYPO3 CMS lt 11.0.0..11.5.57
TYPO3 CMS lt 10.0.0..10.4.63

Fixed in TYPO3 CMS 14.3.12
TYPO3 CMS 13.4.40
TYPO3 CMS 12.4.52
TYPO3 CMS 11.5.57
TYPO3 CMS 10.4.63

Not sure whether and how you are affected? Ask a question about this vulnerability
Metrics
6.3
XIEM Effective CVSS

Highest available CVSS rating from NVD and vendor data.
Source: Vendor (CNA), CVSS v4

5.3
CVSS v3

Severity Medium on the scale from 0 to 10.
Source: CVE.org, TYPO3, BSI, EUVD

0.5 %
EPSS score

Low — model estimates < 1% exploitation likelihood.
Source: FIRST EPSS, percentile 37.8

Show all metrics Severity Critical
Priority (0–325) The priority score is a consolidated metric that condenses several individual signals into a single, action-guiding ranking: technical severity (CVSS), exploitation likelihood (EPSS), known-exploited status (KEV) and the context of the affected asset. The aim is to answer the only truly important question in vulnerability management: what first?
Read in glossary
172.95 Methodology
Exploit maturity An exploit is code or a technique that specifically uses a concrete vulnerability to force unintended behaviour — such as executing code or escalating privileges. It is the tool that turns a theoretical flaw into a practical attack.
Read in glossary
actively exploited Source: VulnCheck KEV (opens in a new tab) How we classify
XIEM Effective CVSS XIEM® is the tiered managed-security operating model from NEOSEC and a registered trademark of NEOSEC GmbH. It extends classic SIEM — the central collection, normalisation and correlation of security-relevant events — with endpoint forensics, network visibility and deception technology, and consolidates them into three building tiers: Sentry, Orchestrate and Command.
Read in glossary
6.3 Methodology
CVSS v3 CVSS is the globally established, open standard for assessing the technical severity of a vulnerability on a scale from 0 to 10. It describes how easily a flaw can be exploited and what damage it can cause — but not how likely its actual exploitation is. CVSS and the complementary EPSS deliberately answer different questions.
Read in glossary
5.3
CVSS v4 CVSS is the globally established, open standard for assessing the technical severity of a vulnerability on a scale from 0 to 10. It describes how easily a flaw can be exploited and what damage it can cause — but not how likely its actual exploitation is. CVSS and the complementary EPSS deliberately answer different questions.
Read in glossary
6.3
EPSS score The EPSS score is the absolute model output for an individual vulnerability: the estimated probability of real-world exploitation within the next 30 days, expressed as a value between 0 and 1 (i.e. 0 % to 100 %). A score of 0.42 means „the model estimates a 42 % chance of real-world exploitation within 30 days“.
Read in glossary
0.5 % Low — model estimates < 1% exploitation likelihood.
EPSS percentile The EPSS percentile is the relative position of a vulnerability within all EPSS-scored CVEs, expressed as a value between 0 and 1. A percentile of 0.90 means „this CVE has a higher EPSS score than 90 % of all other scored CVEs“. Unlike the EPSS score, it is not a probability — but a positioning within a ranking.
Read in glossary
37.8 High — this CVE ranks above the median of all CVEs scored today (rank ≥ 36%).
KEV status The KEV catalogue is a list maintained by the US authority CISA of vulnerabilities for which active exploitation in the wild has been confirmed. It answers not the question „how severe?“ but „is it already being attacked?“ — thereby sharply prioritising patching.
Read in glossary
Actively exploited
Published 17.11.2026, 11:11 UTC
In CISA KEV since The KEV catalogue is a list maintained by the US authority CISA of vulnerabilities for which active exploitation in the wild has been confirmed. It answers not the question „how severe?“ but „is it already being attacked?“ — thereby sharply prioritising patching.
Read in glossary
30.11.2026
CISA assessment (SSVC) Exploitation: active · not automatable · Technical impact: partial Source: CISA Vulnrichment, as of 30 November 2026
CWE CWE is a catalogue of typical weakness types in software and hardware — such as flawed input validation, unsafe memory handling or poor authentication. Where a CVE names a concrete vulnerability in a concrete product, a CWE describes the underlying class of defect.
Read in glossary
CWE-209
Response and mitigation
Why act now?
Prioritisation rationale
The flaw is reachable over the network without authentication, but on its own it is only an information leak. It becomes dangerous when chained with upload forms that accept browser-executable file types on servers lacking the recommended CSP on the upload folder. In that case it yields stored XSS under your own domain, usable for phishing, session theft or attacks on CMS editors. Modelled exploitation likelihood is fairly low and CISA does not flag ransomware use, yet the KEV listing confirms real-world abuse. Likely targets are public TYPO3 portals with application or reporting forms, which are common across DACH municipalities, universities and critical-infrastructure operators. Patch instances with public upload forms within 24–72 h; instances without upload elements can follow the regular patch cycle.

01 Runbook step 1
Immediate response (0-24 h)

Inventory first: Enumerate all TYPO3 instances and identify every public form (EXT:form) that uses FileUpload or ImageUpload elements, such as job application, contact or incident-report forms. Handle those instances first.

Patch: Upgrade to the fixed release for your branch: 14.3.12, 13.4.40, 12.4.52, 11.5.57 or 10.4.63. Branches 10.4 and 11.5 require an ELTS subscription; Extension LTS users move to 14.3.12 or 13.4.40. Flush caches afterwards and smoke-test form submission.

If you cannot patch today: Disable the affected upload forms or temporarily remove the upload element. Alternatively, restrict the form to known user groups via WAF or IP allow-listing.

Hunt the upload folders: Search the form upload targets (by default under fileadmin/user_upload/ , sub-folders form_<hash> ) for browser-executable files ( .html , .htm , .svg , .xhtml , .xml , .js ). Preserve evidence (hash, timestamps, source IP from access logs), then remove the files.

Kill verbose errors in the frontend: Set displayErrors to 0 , clear devIPmask and enforce TYPO3_CONTEXT=Production so raw exception text never reaches visitors.

02 Runbook step 2
Mitigation layers

Web server config (CSP): Serve the TYPO3-recommended restrictive Content-Security-Policy on all upload target folders, e.g. Content-Security-Policy: default-src 'self'; script-src 'none'; style-src 'none'; object-src 'none' . Also set X-Content-Type-Options: nosniff and Content-Disposition: attachment for form uploads. Verify with curl -I that the shipped .htaccess or your nginx location block actually applies.

Application hardening (form definitions): In each form YAML, restrict allowedMimeTypes on upload elements to what the business needs, e.g. application/pdf , image/jpeg and image/png . Explicitly exclude text/html , image/svg+xml and application/xhtml+xml .

WAF/reverse proxy: Deny multipart requests to form endpoints whose filename= parameter exceeds roughly 200 characters, since this is the typical error trigger. Block .html , .htm and .svg uploads as well. ModSecurity example: SecRule FILES_NAMES "@rx ^.{200,}$" "id:1026160,phase:2,deny,log" .

Response filtering: Inspect outbound responses at the proxy for path leakage such as /var/www/ , /tmp/php , typo3temp or user_upload/form_ , and mask or block matching responses. This acts as a safety net against further information disclosure.

Delivery isolation: Serve user uploads from a separate cookieless domain, or keep them non-public (private file storage). That way, script execution cannot reach session cookies on the main domain.

Session protection: Run backend cookies with SameSite=Strict , HttpOnly and Secure , and require MFA for backend logins. This limits the impact of XSS aimed at editors.

03 Runbook step 3
Detection rules

Access logs, trigger-then-fetch: Look for a POST to a form page answered with a 200 or 500 and an unusually large body, followed shortly by a GET from the same source IP to /fileadmin/user_upload/form_ . SPL: index=web method=POST | join src_ip [search index=web method=GET uri_path="*/form_*/*.htm*" OR uri_path="*/form_*/*.svg"]

Direct fetch of executable uploads: Treat any GET on form_<hash>/*.(html|htm|svg|xhtml) as high-fidelity, because legitimate users never learn these paths. Sigma shape: cs-uri-stem|re: '/form_[0-9a-f]{20,}/.*\.(html?|svg|xhtml)$' .

Network telemetry ( Zeek / Suricata ): Hunt http.log and fileinfo for multipart uploads to form pages with filename length above 200 characters, or with MIME type text/html or image/svg+xml .

TYPO3 application log: Search var/log/typo3_*.log for upload storage failures, such as "File name too long" or errors moving files out of the temp directory. Repeated failures from one IP indicate active probing.

Filesystem (auditd/FIM): Watch the upload root ( -w /var/www/html/fileadmin/user_upload -p wa -k typo3_upload ). Alert when the web server user creates new HTML or SVG files.

Detection rules
No NEOSEC detection rule is available for this vulnerability yet.
Request a rule
Classification under NIS2 and CRA
Rule-based classification from exploitation status and severity. It does not replace a case-by-case assessment.
NIS2 NIS2 is EU Directive (EU) 2022/2555 to raise the level of cybersecurity across the Union. It substantially broadens obligations compared with the first NIS directive: more sectors, mandatory risk management, staged reporting duties and personal accountability of senior management.
Read in glossary
Actively exploited: treat the vulnerability as a priority in vulnerability handling under Art. 21(2)(e) NIS2. If it is exploited in your environment, check the reporting obligation under Art. 23 (early warning within 24 hours).
CRA The CRA is EU Regulation (EU) 2024/2847 setting horizontal cybersecurity requirements for „products with digital elements“ — from industrial controllers and software to connected consumer devices. For the first time manufacturers must ensure security across the entire product lifecycle, handle vulnerabilities and provide security updates.
Read in glossary
Since 11.09.2026, manufacturers of affected products with digital elements must report actively exploited vulnerabilities under Art. 14 CRA, with an early warning within 24 hours via ENISA 's single reporting platform.
ISO/IEC 27001 ISO/IEC 27001 is the internationally leading standard for an information security management system (ISMS). It describes a risk-based, process-oriented framework to systematically plan, implement, review and improve information security.
Read in glossary
Control A.8.8, management of technical vulnerabilities: assess relevance to your systems, plan remediation and keep evidence.
Description
Files uploaded through FileUpload or ImageUpload elements are stored in an unguessable sub-folder that remains the same for the whole form session. If storing an uploaded file failed, for example because of a file name exceeding the file system's length limit, the raw error message was shown to the frontend user disclosing the storage path including the unguessable folder name and the server's temporary upload directory. With this information, attackers could determine the public URL of files they upload through the form.

If a form allows uploading files that browsers can execute, such as HTML documents, this could lead to Cross-Site Scripting on web servers that do not apply the Content-Security-Policy recommended by TYPO3 to the form upload target folder. This vulnerability is known to be actively exploited.
Source: cvelistv5 , NVD (NIST) , typo3_advisory , CISA KEV Catalog , CVE.org (MITRE) , BSI WID Portal , BSI CSAF , ENISA EUVD
Affected products
The following versions are affected. Older releases of the same product line are also vulnerable unless stated otherwise.

Affected products Vendor Product Affected versions Fixed in
TYPO3 TYPO3 CMS 12.0.0 – < 12.4.52
10.0.0 – < 10.4.63
14.0.0 – < 14.3.12
11.0.0 – < 11.5.57
13.0.0 – < 13.4.40
12.4.52
10.4.63
14.3.12
11.5.57
13.4.40

typo3 typo3 11.0.0 – < 11.5.57
14.0.0 – < 14.3.12
13.0.0 – < 13.4.40
10.0.0 – < 10.4.63
12.0.0 – < 12.4.52
11.5.57
14.3.12
13.4.40
10.4.63
12.4.52

TYPO3 Extension LTS < 13.4.40
< 14.3.12
13.4.40
14.3.12

Vendors and products
TYPO3 Extension Lts
TYPO3 TYPO3
TYPO3 Typo3 CMS
Weakness classes (CWE)
CWE-209 Generation of Error Message Containing Sensitive Information
Base
The product generates an error message that includes sensitive information about its environment, users, or associated data.
Entry at MITRE CWE-209
Public exploit references
Publicly reported proof-of-concepts, exploit modules and detection templates for this vulnerability. NEOSEC links to the original sources only and does not provide any exploit code.

Public exploit references Source Reference Maturity Published
CISA KEV Catalog CISA Known Exploited Vulnerability (opens in a new tab) cisa.gov actively exploited 30.11.2026

References & sources
news.typo3.com security/advisory/typo3-core-sa-2026-029 Vendor advisory, euvd, Vendor advisory
github.com Git commit of 13.4 branch euvd, Patch, Patch
github.com Git commit of 14.3 branch euvd, Patch, Patch
github.com Git commit of main branch euvd, Patch, Patch
cisa.gov known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-1251… government-resource, Third-party advisory, US government resource
Changes to this CVE
Who changed this CVE and when: NVD (analysis, affected products, CVSS ), the CVE publisher ( CNA ) and additional providers such as CISA (ADP).
01.12.2026 Record modified CISA ADP
CISA assessment (SSVC) : exploitation: active, automatable: no

Show 2 original changes Individual changes of this event as published by NVD Type Action Before After
SSVC assessment removed {"id":"CVE-2026-125160","role":"CISA Coordinator","options":[{"exploitation":"active"},{"automatable":"no"},{"technicalImpact":"total"}],"version":"2.0.3","timestamp":"2026-11-30T00:00:00+00:00"}
—

SSVC assessment added —
{"id":"CVE-2026-125160","role":"CISA Coordinator","options":[{"exploitation":"active"},{"automatable":"no"},{"technicalImpact":"partial"}],"version":"2.0.3","timestamp":"2026-11-30T20:42:05.754718Z"}

Source identifier : 134c704f-9b21-4f2e-91b3-4a467353bcc0

01.12.2026 Initial analysis by NVD NVD
Newly listed as affected: TYPO3 ( 10.0.0 – before 10.4.63; 11.0.0 – before 11.5.57; 12.0.0 – before 12.4.52; 13.0.0 – before 13.4.40; 14.0.0 – before 14.3.12 )

CVSS V3.1 : AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
New references: https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-125160
https://github.com/TYPO3/typo3/commit/9a6ee621672ab2b5cdf49dd9f32ff83dc69b941e
https://github.com/TYPO3/typo3/commit/a85657b507e3f4c6fb62a94c1a41ad13441af655
https://github.com/TYPO3/typo3/commit/aecfd9afaffdb9c924df7b62ef39aacd26a34c3c
and 1 more reference

Show 7 original changes Individual changes of this event as published by NVD Type Action Before After
CVSS added —
AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N

Product configuration added —
OR
*cpe:2.3:a:typo3:typo3:*:*:*:*:*:*:*:* versions from (including) 10.0.0 up to (excluding) 10.4.63
*cpe:2.3:a:typo3:typo3:*:*:*:*:*:*:*:* versions from (including) 11.0.0 up to (excluding) 11.5.57
*cpe:2.3:a:typo3:typo3:*:*:*:*:*:*:*:* versions from (including) 12.0.0 up to (excluding) 12.4.52
*cpe:2.3:a:typo3:typo3:*:*:*:*:*:*:*:* versions from (including) 13.0.0 up to (excluding) 13.4.40
*cpe:2.3:a:typo3:typo3:*:*:*:*:*:*:*:* versions from (including) 14.0.0 up to (excluding) 14.3.12

Reference type added —
CISA-ADP: https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-125160 Types: Third Party Advisory, US Government Resource

Reference type added —
TYPO3: https://github.com/TYPO3/typo3/commit/9a6ee621672ab2b5cdf49dd9f32ff83dc69b941e Types: Patch

Reference type added —
TYPO3: https://github.com/TYPO3/typo3/commit/a85657b507e3f4c6fb62a94c1a41ad13441af655 Types: Patch

Reference type added —
TYPO3: https://github.com/TYPO3/typo3/commit/aecfd9afaffdb9c924df7b62ef39aacd26a34c3c Types: Patch

Reference type added —
TYPO3: https://news.typo3.com/security/advisory/typo3-core-sa-2026-029 Types: Vendor Advisory

Source identifier : nvd@nist.gov

01.12.2026 Record modified CISA ADP
CISA assessment (SSVC) : exploitation: active, automatable: no

Show 2 original changes Individual changes of this event as published by NVD Type Action Before After
SSVC assessment removed {"id":"CVE-2026-125160","role":"CISA Coordinator","options":[{"exploitation":"active"},{"automatable":"no"},{"technicalImpact":"partial"}],"version":"2.0.3","timestamp":"2026-11-30T20:42:05.754718Z"}
—

SSVC assessment added —
{"id":"CVE-2026-125160","role":"CISA Coordinator","options":[{"exploitation":"active"},{"automatable":"no"},{"technicalImpact":"total"}],"version":"2.0.3","timestamp":"2026-11-30T00:00:00+00:00"}

Source identifier : 134c704f-9b21-4f2e-91b3-4a467353bcc0

30.11.2026 CISA KEV entry updated 9119a7d8…
4 individual changes : Date Added, Due Date, Required Action, Vulnerability Name

Show 4 original changes Individual changes of this event as published by NVD Type Action Before After
Date Added added —
2026-11-30

Due Date added —
2026-11-30

Required Action added —
2026-11-30

Vulnerability Name added —
2026-11-30

Source identifier : 9119a7d8-5eab-497f-8521-727c672e3725

30.11.2026 Record modified CISA ADP
CISA assessment (SSVC) : exploitation: active, automatable: no
New references: https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-125160

Show 3 original changes Individual changes of this event as published by NVD Type Action Before After
Reference added —
https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-125160

SSVC assessment removed {"id":"CVE-2026-125160","role":"CISA Coordinator","options":[{"exploitation":"none"},{"automatable":"no"},{"technicalImpact":"partial"}],"version":"2.0.3","timestamp":"2026-11-17T11:30:05.544966Z"}
—

SSVC assessment added —
{"id":"CVE-2026-125160","role":"CISA Coordinator","options":[{"exploitation":"active"},{"automatable":"no"},{"technicalImpact":"partial"}],"version":"2.0.3","timestamp":"2026-11-30T20:42:05.754718Z"}

Source identifier : 134c704f-9b21-4f2e-91b3-4a467353bcc0

Show 3 older changes 17.11.2026 Record modified TYPO3
New references: https://github.com/TYPO3/typo3/commit/9a6ee621672ab2b5cdf49dd9f32ff83dc69b941e
https://github.com/TYPO3/typo3/commit/a85657b507e3f4c6fb62a94c1a41ad13441af655
https://github.com/TYPO3/typo3/commit/aecfd9afaffdb9c924df7b62ef39aacd26a34c3c

Show 3 original changes Individual changes of this event as published by NVD Type Action Before After
Reference added —
https://github.com/TYPO3/typo3/commit/9a6ee621672ab2b5cdf49dd9f32ff83dc69b941e

Reference added —
https://github.com/TYPO3/typo3/commit/a85657b507e3f4c6fb62a94c1a41ad13441af655

Reference added —
https://github.com/TYPO3/typo3/commit/aecfd9afaffdb9c924df7b62ef39aacd26a34c3c

Source identifier : f4fb688c-4412-4426-b4b8-421ecf27b14a

17.11.2026 Record modified CISA ADP
CISA assessment (SSVC) : exploitation: none known, automatable: no

Show the original change Individual changes of this event as published by NVD Type Action Before After
SSVC assessment added —
{"id":"CVE-2026-125160","role":"CISA Coordinator","options":[{"exploitation":"none"},{"automatable":"no"},{"technicalImpact":"partial"}],"version":"2.0.3","timestamp":"2026-11-17T11:30:05.544966Z"}

Source identifier : 134c704f-9b21-4f2e-91b3-4a467353bcc0

17.11.2026 Received TYPO3
CVSS V4.0 : AV:N/AC:L/AT:P/PR:N/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N/E:A
Weakness type : CWE-209
Description added or changed
New references: https://news.typo3.com/security/advisory/typo3-core-sa-2026-029

Show 5 original changes Individual changes of this event as published by NVD Type Action Before After
Description added —
Files uploaded through FileUpload or ImageUpload elements are stored in an unguessable sub-folder that remains the same for the whole form session. If storing an uploaded file failed, for example because of a file name exceeding the file system's length limit, the raw error message was shown to the frontend user disclosing the storage path including the unguessable folder name and the server's temporary upload directory. With this information, attackers could determine the public URL of files they upload through the form.

If a form allows uploading files that browsers can execute, such as HTML documents, this could lead to Cross-Site Scripting on web servers that do not apply the Content-Security-Policy recommended by TYPO3 to the form upload target folder. This vulnerability is known to be actively exploited.

CVSS added —
AV:N/AC:L/AT:P/PR:N/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N/E:A/CR:X/IR:X/AR:X/MAV:X/MAC:X/MAT:X/MPR:X/MUI:X/MVC:X/MVI:X/MVA:X/MSC:X/MSI:X/MSA:X/S:X/AU:X/R:X/V:X/RE:X/U:X

Weakness type (CWE) added —
CWE-209

Affected versions (publisher) added —
New affected value received. <a href="https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/125xxx/CVE-2026-125160.json">CVE-2026-125160</a>

Reference added —
https://news.typo3.com/security/advisory/typo3-core-sa-2026-029

Source identifier : f4fb688c-4412-4426-b4b8-421ecf27b14a

Embed badge Show the severity and KEV status of this vulnerability on your site – with a link back here. The image is updated hourly.
<a href="https://intel.neosec.eu/en/cve/CVE-2026-125160"><img src="https://intel.neosec.eu/badge/cve/CVE-2026-125160.svg?lang=en" alt="CVE-2026-125160 – NEOSEC Intel" height="20"></a>
