<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://community.opentextcybersecurity.com/vulnerability-vault-228/google-and-anthropic-ai-found-an-18-year-old-uefi-flaw-that-can-bypass-secure-boot-366338 -->
<!-- fetched_at: 2026-12-03 07:43:21 -->
<!-- sha256: 0794951bd8172a5ad3b023c1258eed50cdf70efa4ae46e726065f895d35ddc76 -->

Google and Anthropic AI Found an 18-Year-Old UEFI Flaw That Can Bypass Secure Boot | OpenText Cybersecurity Community

Skip to main content

Customer Support

Customer Support

Create topic
Login

Home
Community overview
Threat Intel Hub
Vulnerability Vault
Google and Anthropic AI Found an 18-Year-Old UEFI Flaw That Can Bypass Secure Boot

+63

TripleHelix

Moderator

Swati Khandelwal Dec 01, 2026 Vulnerability / Firmware Security

AI models at Google and Anthropic independently found a critical flaw in EDK II's network-boot code months before its October disclosure, the two companies said in accounts published last week and on Monday.
The 18-year-old bug, tracked as CVE-2026-97631 , allows an attacker who can reach a machine over the network while it boots to run code on it before the operating system loads. In lab testing, Google's researchers used it to boot a machine past Secure Boot .
The code fix already exists. What is still arriving, model by model, is the vendor firmware that carries that fix onto servers.
EDK II is open-source code that most hardware makers use to build their UEFI firmware, the software that runs first when a computer switches on. The flaw lies in its PXE driver, which allows a machine to load its operating system over the network rather than from a local disk, a routine step when companies set up or reimage servers in bulk.
An attacker needs no password, but must reach the machine during the short window while it is network-booting, using oversized error messages that overflow a fixed memory buffer. A crash that stops the machine from booting is the guaranteed result. Running code also requires knowing the target's firmware build.
TianoCore, the open-source project that maintains EDK II, published its advisory on October 22 and rated the flaw 9.5 out of 10. The Hacker News covered the October disclosure at the time.
That earlier coverage called the bug 16 years old, dating it to the November 2010 code that carried it into the IPv6 path. The two companies trace the broken-length calculation further back to April 2008, which is the basis for the 18-year figure.
The same networking package was also the home of the PixieFail flaws , nine bugs disclosed in its IPv6 code in January 2024.
The two discoveries ran on different tooling and proved different things. Google's firmware security team found the bug in May with a review pipeline built on its Gemini models, one that cross-checks candidate findings, filters duplicates, and tests reachability before an engineer sees them, the company wrote in a technical analysis last week.

https://thehackernews.com/2026/12/google-and-anthropic-ai-found-18-year.html

Daniel - Microsoft MVP Consumer Security (2012-2016) Windows 10 Pro x64 22H2 on my 👽 Alienware 17R2 and Windows 11 Pro x64 26H2 for Workstations on my 👽 Alienware 17R5 Laptops with Webroot SecureAnywhere Complete Beta Tester for PC & Android Samsung Galaxy A16 5G OS 17.

3 people like this

Like

Share

Powered by Gainsight
Terms & Conditions Accessibility statement

Sign up

Already have an account? Login

Login to the community

No account yet? Create an account

Enter your E-mail address. We'll send you an e-mail with instructions to reset your password.
