<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/ -->
<!-- fetched_at: 2026-12-02 07:33:28 -->
<!-- sha256: d82483fc2a4348e125ad04c3ef453874371b93fbb89ee8961d61c0c5e37b177f -->

The Evolution of CyberAv3ngers Water and Wastewater Systems Targeting

Threat Research Center
Threat Research
Nation-State Cyberattacks

Nation-State Cyberattacks
The Evolution of CyberAv3ngers Water and Wastewater Systems Targeting

12 min read

Related Products Advanced DNS Security Advanced URL Filtering Cloud-Delivered Security Services Idira IoT Security Unit 42 Deep and Dark Web Service Unit 42 Incident Response Unit 42 Threat Intelligence Services

By: Unit 42

Published: November 30, 2026

Categories: Nation-State Cyberattacks
Threat Research

Tags: CyberAv3ngers
MFA
Node
Operational Technology
RDP

Share

Executive Summary

We identified and analyzed a sustained campaign by a group we have identified as TGR-STA-1128 (aka CyberAv3ngers, Storm-0784). This group targeted internet-exposed industrial control systems (ICS) for water, wastewater and energy organizations in the U.S. and the UK.

Our research, conducted as part of our OT Threat Research Lab in partnership with Siemens ProductCERT , shows the group’s evolution from highly visible human-machine interface (HMI) defacement to manipulation of safety controls. Actors rely on programmable logic controllers (PLCs) and other endpoints being internet-facing. When these devices are internet-facing, it enables unintended actors to manipulate control logic, alarms and other operational functions.

We provide new visibility into the actor’s infrastructure and their capability evolution over the course of 18 months, including pre-positioned infrastructure and expansion across multiple industrial technologies. Given the targeting of critical infrastructure and the actor’s geopolitical associations , this evolution raises concerns about potential cyber-physical impacts.

Organizations can mitigate this risk by:

Adopting a defense-in-depth strategy , which includes eliminating direct internet exposure of operational technology (OT) assets

Securing remote access with multi-factor authentication (MFA)

Implementing vendor-recommended security controls and configurations, including Common Industrial Protocol (CIP) security where supported, to help protect industrial communications and restrict unauthorized access

Monitoring for the infrastructure and indicators detailed in this research

Enforcing zero trust microsegmentation using device ID

Deploying network-layer virtual patching for legacy PLCs and human-machine interfaces (HMIs)

Palo Alto Networks customers can enhance their defenses for the threats discussed above through the following products and services:

Advanced URL Filtering and Advanced DNS Security

Idira Privileged Access Management (PAM)

Idira Identity and Access Management (IAM)

Device Security

Organizations can access tailored adversary intelligence, direct analyst consultations, and specialized exposure tracking through Unit 42 Threat Intel Services and its Deep and Dark Web Service .

If you think you might have been compromised or have an urgent matter, contact the Unit 42 Incident Response team .

Related Unit 42 Topics
Industrial Control System (ICS) , SCADA

Technical Analysis

We observed an OT intrusion campaign by TGR-STA-1128 targeting internet-exposed ( T0883 ) ICS in critical infrastructure in the U.S. water and wastewater systems and the UK energy sector. This campaign involved hands-on-keyboard interference with the control and safety logic that governs physical processes.

The attack pattern is notable because it relied only on PLCs being internet-facing. The actor identified internet-exposed PLCs . Threat actors often misuse, take advantage of or subvert internet-facing products for malicious purposes. This does not imply that the legitimate product is flawed.

The attacker then leverages the network misconfiguration that left the PLCs open to the internet to complete their actions on objectives. Once connected, the actor could:

Extract device project files

Modify and delete the project logic, including add-on instructions (AOIs)

Manipulate the values presented on HMI as well as supervisory control and data acquisition (SCADA) displays

Unlike earlier TGR-STA-1128 operations, recent threat activity marks a significant escalation from late-2023 opportunistic attacks that posted splash-screen defacements of OT systems with an ideological message. The actor now employs a methodical, multi-vendor campaign targeting internet-exposed devices across major manufacturers.

According to the CISA advisory CSA AA26-097A , the actors also modified and rewrote underlying control and safety logic. This degraded the alarm mechanisms and induced a loss of view and control, which poses serious physical safety consequences.

An automated Cortex Xpanse analysis of one host documented a deliberate, staged assembly of ICS protocol capability over roughly 11 weeks. This included opening ports associated with commercially available engineering workstation, operational protocols and software, as well as more generic OT protocols, e.g. OPC-UA on the TGR-STA-1128-controlled virtual private server (VPS). After this, the host went dark within days of the corresponding CISA advisory.

The infrastructure analysis that follows is the product of Palo Alto Networks research. We drew the operational impact described above from CISA reporting, Palo Alto Networks telemetry and other open-source intelligence.

Current Scope of TGR-STA-1128 Infrastructure

TGR-STA-1128 relies on a consistent set of servers leased from European VPS providers to stage and operate this campaign. We have identified a recurring provider footprint spanning several autonomous systems:

BelCloud (AS44901)

Ultahost (AS214036)

MivoCloud (AS39798)

CDNEXT/Datacamp (AS212238)

WorldStream (AS49981)

M247 (AS9009)

The repeated, independent reuse of these same hosting operators across separate sighting waves is a strong indicator of a single, coordinated actor. It gives defenders a clear focus for network-level monitoring.

This infrastructure reflects deliberate, long-term pre-positioning rather than opportunistic activity. Within the BelCloud 88.80.150[.]0/24 block, the host 88.80.150[.]200 had been under the actor's control since January 2024, more than two years before the associated public advisory.

Our certificate analysis independently places actor activity on this block as early as February 2024. At least one node, 185.225.17[.]225 (MivoCloud), remains active as of late September and is tied to targeting port 44818.

Multi-Vendor Capability Evolution over 18 Months

TGR-STA-1128 transitioned from a single-vendor footprint into multi-vendor industrial control system tooling over the 18-month period of February 2025–August 2026. The attacks connected to exposed PLCs, likely via standard engineering workstation software suites rather than custom malware.

Our analysis identified over 65 hosts across 11 distinct ports associated with:

Commercially available engineering workstation software

Licensing services

Administrative interfaces

Industrial communication protocols

These services were observed within the threat actor's infrastructure and could enable connections to exposed OT devices using legitimate industrial communication protocols. Such connections could resemble authorized engineering activity and potentially allow the threat actor to interact with or manipulate OT devices.

A standardized middleware layer underpins this industrial surface. Across 17 hosts, Microsoft Message Queuing (MSMQ) listeners operated on port 1801 alongside RPC helper ports (2103, 2105, 2107). Additionally, 15 hosts exposed a .NET Remoting endpoint on port 8082.

Scope of the Infrastructure and Deployment Clusters

TGR-STA-1128 activity reveals a structured, multi-tier infrastructure footprint across servers leased from European VPS providers. Figure 1 shows a representation of that infrastructure.

Figure 1. TGR-STA-1128 infrastructure.
Deployment Cluster 1 (UltaHost / LayerSwitch - AS214036, NL)

This cluster housed an active commercial engineering workstation environment for 13 months, occupying at least nine IP addresses in a /24 subnet ( 185.82.73[.]0 – .255 ):

Host naming and queues: Eight hosts broadcast DESKTOP-BOE5MUC across RDP TLS certificates, NetBIOS tables and CIP identity responses. Static MSMQ queue telemetry on TCP port 1801 was identical across 185.82.73[.]164, .167, .168 , .170 and .171

Synchronized fleet changes: Centralized administration was demonstrated by aligned port shifts (e.g., shifting RDP from TCP ports 3389–43589 across eight hosts simultaneously in August 2025)

EtherNet/IP profiles: Six hosts returned full CIP identity records (Capability 32) identifying as hardware from a specific vendor.

The Bridge Host (185.82.73[.]175)

Positioned within Cluster 1, 185.82.73[.]175 served as the bridge linking Clusters 1 and 2. While decommissioning concurrently with Cluster 1 in March 2026, it served the WIN-UIFT12B70G4 certificate on TCP port 3389 and hosted a vendor-specific banner on TCP port 54756.

RDP lock-screen captures from March 2026 revealed the following text:

Пользователь Удаленный вход с WIN-H1H07MIVESP Пароль Отмена Windows 7 Максимальная

This translates to: User — Remote logon from WIN-H1H07MIVESP — Password — Cancel. Windows 7 Ultimate .

This lock screen text leaked the operator's local workstation identifier ( WIN-H1H07MIVESP ), OS version and Russian-language interface.

Deployment Cluster 2 (WorldStream - AS49981, NL and BelCloud - AS44901, BG)

This cluster was deployed across WorldStream (March–May 2026) and BelCloud (July 2026), operating as eight identical instances of a cloned virtual machine image:

All eight nodes exhibited:

Identical SMB machine names ( WIN-UIFT12B70G4 )

Byte-matching MSMQ queue responses

An IIS 7.5 welcome page (ETag " 787714d04d95d51:0 ")

Russian ASP.NET error pages on port 8082

Shared RDP private key files ( 6641e154... in WorldStream; 8a4dda1f... in BelCloud)

Node .108 served as an active sandbox, undergoing multiple host renames ( DESKTOP-0JM8BAV, DESKTOP-T7AM4UD ), certificate rotations and temporary OPC-UA deployments (TCP port 4840).

Dedicated Engineering Workstation ( 141.11.164[.]153 - CDNEXT, CH)

This standalone host ( WIN-BB892MB2CEH ) represented a complete industrial workbench. Between March and July 2026, attackers deployed four vendor ecosystems sequentially, at one-month intervals:

March 2026: OPC Foundation Discovery Server (TCP port 4840)

April 2026: Commercially available engineering workstation administrator console (TCP port 8888) and ISO-TSAP (TCP port 102)

May 2026: EtherNet/IP stack with full CIP identity (TCP port 44818) and a third party licensing software (TCP port 22350)

June 2026: Commercially available SCADA gateway (TCP port 8088)

Disposable OT Nodes

Four short-lived Windows Server 2022 instances operated across Germany, Romania and Moldova. They maintained a minimal footprint including:

Web Services for Devices (TCP port 5357)

A non-standard 4-byte responder on port 3060 (*#)

.NET Remoting

Ephemeral EtherNet/IP listeners

Geographic Analysis

The operational footprint of TGR-STA-1128 exhibits a distinct structural duality, including a behind-the-scenes staging layer and an outbound attack layer. The adversary uses leased European VPS hosting to stage operations while directing multi-protocol scanning, enumeration and interference. They run this against critical infrastructure, government and academic networks in North America, Europe and the Asia-Pacific region.

Infrastructure Staging Regions (Operator Hosting)

The threat actor strictly leverages European bulletproof and commercial VPS hosting providers to build and manage its operational infrastructure:

The Netherlands (AS214036 / AS49981): This serves as the primary long-term command-and-control hub, hosting Cluster 1 ( 185.82.73[.]0/24 ) for 13 months and Cluster 2 Phase A ( 175.110.121[.]0/24 )

Bulgaria (AS44901): This hosts Cluster 2 Phase B ( 88.80.150[.]0/24 ), maintaining hosts under actor control since early 2024

Switzerland (AS212238): This houses the multi-vendor engineering workstation ( 141.11.164[.]153 )

Germany, Romania, Moldova (AS9009 / AS39798): This hosts short-lived disposable OT nodes used for staging and probing without risking core assets

Temporal Analysis

Analyzing TGR-STA-1128’s activity across the 18 months between January 2025 and August 2026 illustrates a structured lifecycle:

Phase 1: Cluster 1 fleet deployment and infrastructure foundation

Phase 2: Administrative alignment and coordinated fleet changes

Phase 3: Master image rebuild and bridge system staging

Phase 4: Multi-vendor engineering workstation expansion

Phase 5: Cluster 2 rollout, active CIP exploitation and decommissioning

Phase 6: Likely decommissioning

Figure 2 below illustrates the activities within six phases.

Figure 2. Attack campaign timeline.
Phase 1: Cluster 1 Fleet Deployment and Infrastructure Foundation

January–June 2025

Attackers brought Cluster 1 ( 185.82.73[.]0/24 ) online across four distinct waves in the Netherlands. Initial nodes focused on commercially available engineering workstation on TCP port 44818.

Phase 2: Administrative Alignment and Coordinated Fleet Changes

August–November 2025

Aug. 18–20, 2025: Centralized operator shifts RDP from standard port 3389 to non-standard TCP 43589 across eight hosts simultaneously

Nov. 24, 2025: Synchronized single-day scan targeting 16 global organizations (4,423 connections) distributed randomly across nine source IPs

Phase 3: Master Image Rebuild and Bridge System Staging

December 2025–February 2026

Dec. 6–17, 2025: Fleetwide OS rebuild across Cluster 1, generating nine fresh self-signed RDP TLS certificates under DESKTOP-BOE5MUC

Feb. 6, 2026: Bridge host 185.82.73[.]175 begins serving the WIN-UIFT12B70G4 certificate — five months prior to its rollout in Bulgaria

Phase 4: Multi-Vendor Engineering Workstation Expansion

March–July 2026

The actor built out a dedicated workstation on 141.11.164[.]153 , introducing a new vendor ecosystem monthly:

March 2026: OPC-UA Discovery Server (TCP port 4840)

April 2026: Commercially available engineering workstation administrator services (TCP port 8888) and data transport (port 102)

May 2026: Commercially available engineering workstation over EtherNet/IP (TCP port 44818) and third-party licensing software

June 2026: Commercially available SCADA gateway (TCP port 8088)

Phase 5: Cluster 2 Rollout, Active CIP Exploitation and Decommissioning

March–July 2026

March–May 2026: Cluster 2 Phase A deploys in the Netherlands. Staging node .108 undergoes testing with OPC-UA.

March 8–17, 2026: Confirmed SendRRData CIP protocol transactions target U.S. state government and academic OT networks.

July 4–24, 2026: Cluster 2 Phase B emerges at BelCloud (Bulgaria) using pre-fabricated key 8a4dda1f....

Phase 6: Likely Decommissioning

July 2026

July 24, 2026: Engineering workstation closes all administration ports and goes dark, marking the end of the observed infrastructure cycle

Current Scope of the Scanning on Port 44818

Cortex Xpanse telemetry shows the actor tooled for this specific commercially available engineering workstation and OT protocols across two hosts operating in parallel:

141.11.164[.]153 : EtherNet/IP active from May 2–July 23, 2026, one stage of a phased, 11-week ICS capability buildup on this host that also included proprietary protocols available on TCP port 102, OPC-UA and a deployed proprietary SCADA gateway

185.225.17[.]225 : EtherNet/IP active from June 6–July 3, 2026, overlapping the first host and still live as of this publication

The overlap between these hosts indicates a sustained, parallel effort to reach devices on port 44818. The presence of a configured SCADA gateway on 141.11.164[.]153 shows the actor was equipped to communicate with controllers as well as manipulate the HMI and supervisory layer above them.

Figure 3 below shows a flow chart of the attack chain.

Figure 3. Flow chart of the CIP attack chain.
Reconnaissance and Active CIP Probing Operations

Telemetry confirms TGR-STA-1128 executed wide-scale network scanning and active CIP protocol transactions against real-world infrastructure:

Coordinated multi-source scanning (Nov. 24, 2025): All nine Cluster 1 hosts issued 4,423 outbound probes across 2,268 distinct ports targeting 16 organizations. Target verticals included U.S. state and local government, healthcare and higher education. Attackers distributed work randomly across all source IP addresses to evade threshold-based port-scan alerts.

Confirmed application-layer CIP transactions: Host 185.82.73[.]164 engaged in confirmed CIP protocol interactions:

cip-ethernet-ip-list-identity : Discovery probes querying device hardware, vendor ID and firmware

cip-ethernet-ip-send-rr-data : Encapsulated request/reply transactions delivering explicit CIP service payloads

On Oct. 4, 2025, the same host probed port 9600 alongside port 44818, demonstrating active multi-protocol discovery

A Durable Detection Anchor

The most resilient indicator in this campaign was a self-signed TLS certificate bearing the subject CN=WIN-UIFT12B70G4 , served over RDP (TCP port 3389). We confirmed that only 11 such certificates existed across the entire internet.

Each of the actor's hosts regenerated its own copy of this certificate, producing an identical subject name but a unique fingerprint per host. This reveals a shared Windows build image redeployed across the actor's rotating VPS estate. A second self-signed certificate, CN=DESKTOP-BOE5MUC , exhibited the same pattern.

Because the actor's hosts are short-lived and rotate quickly, previously identified certificate-bearing servers are already offline. Defenders should therefore use this indicator as a standing certificate-transparency watch rather than a one-time scan. An alert on any newly appearing WIN-UIFT12B70G4 certificate will surface a freshly provisioned actor host during the narrow window before it is rotated out.

Conclusion

Over the 18-month analysis period, TGR-STA-1128 transitioned from focusing on internet-exposed products from a single vendor to expanding to focus on internet-facing products from multiple vendors. This group's systematic capability expansion demonstrates a strategic effort to target critical infrastructure regardless of the underlying vendor ecosystem. Their operational strategy includes automated disk-image cloning, pre-positioning replacement VPS clusters months in advance and misusing legitimate vendor software to bypass traditional endpoint security.

This transition to a multi-vendor, persistent threat model signals that defenders can no longer rely on perimeter-based defenses or single-vendor awareness. The adversary’s strategy of pre-positioning infrastructure (leasing VPS clusters months in advance) and cloning master disk images demonstrates a level of operational discipline that mirrors state-backed intelligence operations.

For critical infrastructure owners, the threat is no longer just the immediate act of disruption. It is the silent, ongoing existence of this pre-positioned access, waiting for attackers to activate it when the next flashpoint occurs.

We recommend that organizations operating OT environments take immediate steps to reduce their internet attack surface:

Eliminate internet exposure: Remove PLCs, HMIs and engineering workstations from public internet routing. Use out-of-band management with strict MFA controls

Operationalize artifact detection: Implement network monitoring for the following:

Non-standard RDP ports

Russian-language ASP.NET fault responses on port 8082

Certificate transparency watches for CN=WIN-UIFT12B70G4 and CN=DESKTOP-BOE5MUC

Organizations are also encouraged to report suspected malicious activity to relevant cybersecurity authorities.

Siemens has provided the following statement:

This research and the CISA Alert AA26-231A issued on the matter reflect threat actors employing new techniques to exploit potential misconfigurations or insecure operations that Siemens identified recently in SSB-104599 . Siemens will provide updates around this issue to potentially affected customers through our ProductCERT team. At this point in time, we have not identified increased attack levels or unknown vulnerabilities in Siemens ICS products.

Siemens recommends that customers follow the Siemens' Operational Security Guidelines [PDF].

Siemens provides cybersecurity assistance to customers through its Industrial Cybersecurity offerings .

Palo Alto Networks customers can enhance their defenses for the threats discussed above through the following products:

Advanced URL Filtering and Advanced DNS Security identify known domains and URLs associated with this activity as malicious.

Idira Privileged Access Management (PAM) can help unify privileged access across human, machine and agentic identities to secure cloud access across multi-cloud environments. Building on proven PAM, it is designed to deliver centralized secrets management alongside modern controls like Just-in-Time access and Zero Standing Privileges. This enforces consistent least-privilege security across on-premises, cloud and SaaS targets.

Idira Identity and Access Management (IAM) can help enable secure, unified access across human, machine and AI identities, balancing granular control with a seamless user experience. Powered by SSO, phishing-resistant MFA, passwordless login and enterprise password management, Idira IAM extends intelligent privilege controls and session security across the broader workforce to meet the security demands of today and tomorrow.

Device Security is designed to proactively protect the specialized device attack surface of operational environments, providing deep visibility into industrial protocols, actionable risk insights, and adaptive security enforcement across all OT and IoT assets.

Organizations can access tailored adversary intelligence, direct analyst consultations, and specialized exposure tracking through Unit 42 Threat Intel Services and its Deep and Dark Web Service .

If you think you may have been compromised or have an urgent matter, get in touch with the Unit 42 Incident Response team or call:

North America: Toll Free: +1 (866) 486-4842 (866.4.UNIT42)

UK: +44.20.3743.3660

Europe and Middle East: +31.20.299.3130

Asia: +65.6983.8730

Japan: +81.50.1790.0200

Australia: +61.2.4062.7950

India: 000 800 050 45107

South Korea: +82.080.467.8774

Palo Alto Networks has shared these findings with our fellow Cyber Threat Alliance (CTA) members. CTA members use this intelligence to rapidly deploy protections to their customers and to systematically disrupt malicious cyber actors. Learn more about the Cyber Threat Alliance .

Indicators of Compromise

Network Indicators (IP Addresses)

Deployment Cluster 1: UltaHost/LayerSwitch (AS214036, NL)

185.82.73[.]161 - Engineering Workstation EtherNet/IP node

185.82.73[.]162 - MSMQ / .NET Remoting node

185.82.73[.]164 - Active CIP probing node

185.82.73[.]165 - Engineering Workstation EtherNet/IP node

185.82.73[.]167 - Engineering Workstation EtherNet/IP node

185.82.73[.]168 - Engineering Workstation EtherNet/IP node

185.82.73[.]170 - Engineering Workstation Enterprise Desktop node

185.82.73[.]171 - Engineering Workstation EtherNet/IP node

185.82.73[.]175 - Bridge node to Cluster 2

Deployment Cluster 2A: WorldStream (AS49981, NL)

175.110.121[.]39 - Cloned image node

175.110.121[.]41 - Cloned image node

175.110.121[.]42 - Cloned image node

175.110.121[.]107 - Cluster node

175.110.121[.]108 - Sandbox node (OPC-UA / Renames)

Deployment Cluster 2B: BelCloud/Redcluster (AS44901, BG)

88.80.150[.]199 - Cloned image node (TCP port 57321)

88.80.150[.]200 - Cloned image node (Active since January 2024)

88.80.150[.]202 - Cloned image node

Engineering Workstation and Active Threat Infrastructure

141.11.164[.]153 - Dedicated Engineering Workstation (CDNEXT AS212238, CH)

185.225.17[.]225 - Active EtherNet/IP targeting host

Disposable OT Nodes

193.187.148[.]113 - M247 (DE) OT scanning node

194.5.212[.]153 - M247 (DE) OT scanning node

135.136.1[.]133 - M247 (RO) OT scanning node

5.252.179[.]25 - MivoCloud (MD) OT scanning node

Host and Certificate Artifacts

RDP Certificate SHA-256 (Cluster 2 - WorldStream): 6641e154aeabb9bd9a19ac385a90233c177541635f8c1d873365f434c580d4aa

RDP Certificate SHA-256 (Cluster 2 - BelCloud): 8a4dda1f502269be2d2c21ad97fdbe732a8bb17936c04eb75ed680c553178529

Windows computer name: DESKTOP-BOE5MUC (Cluster 1 RDP/CIP product name)

Windows computer name: WIN-UIFT12B70G4 (Cluster 2 SMB target name/RDP CN)

Windows computer name: WIN-BB892MB2CEH (engineering workstation CIP/OPC-UA/Ignition title)

Operator local workstation: WIN-H1H07MIVESP (leaked via RDP lock screen)

Additional Resources

Intelligence-Driven Active Defense Report 2026 - Palo Alto Networks

OT Threat Research - Unit 42

Back to top

Tags
CyberAv3ngers
MFA
Node
Operational Technology
RDP

Threat Research Center

Next: The AI Threat Horizon: Why Speed, Edge AI and Baselines Are Our Best Defense

Table of Contents

Related Articles

The Current Landscape of OAuth Attacks

The Machine With Many Faces: Post-Exploitation Identity Misuse in SPIFFE/SPIRE

Identity Abuse Through Trusted Communication Channels

Related Nation-State Cyberattacks Resources

Threat Research March 16, 2026

Boggy Serpens Threat Assessment

Advanced Persistent Threat

Boggy Serpens

C2

Read now

Threat Research March 12, 2026

Suspected China-Based Espionage Operation Against Military Targets in Southeast Asia

Advanced Persistent Threat

AppleChris

Backdoor

Read now

Threat Actor Groups February 5, 2026

The Shadow Campaigns: Uncovering Global Espionage

Espionage

Government

Phishing

Read now

Threat Actor Groups August 1, 2025

Threat Actor Groups Tracked by Palo Alto Networks Unit 42 (Updated Aug. 1, 2025)

Academic Serpens

Agent Serpens

Agonizing Serpens

Read now

Threat Actor Groups July 31, 2025

Introducing Unit 42’s Attribution Framework

Advanced Persistent Threat

Bookworm

Nomenclature

Read now

Threat Actor Groups October 30, 2024

Jumpy Pisces Engages in Play Ransomware

North Korea

Jumpy Pisces

Fiddling Scorpius

Read now

High Profile Threats September 9, 2024

Threat Assessment: North Korean Threat Groups

North Korea

Remote Access Trojan

Finance

Read now

Threat Actor Groups August 2, 2024

Fighting Ursa Luring Targets With Car for Sale

Advanced Persistent Threat

APT28

Fancy Bear

Read now

Threat Research May 23, 2024

Operation Diplomatic Specter: An Active Chinese Cyberespionage Campaign Leverages Rare Tool Set to Target Governmental Entities in the Middle East, Africa and Asia

Advanced Persistent Threat

Backdoor

China

Read now

Get updates from Unit 42

Peace of mind comes from staying ahead of threats. Subscribe today.

Get the latest news, invites to events, and threat alerts

Products and Services

AI-Powered Network Security Platform

Secure AI by Design

Prisma AIRS

AI Access Security

Cloud Delivered Security Services

Advanced Threat Prevention

Advanced URL Filtering

Advanced WildFire

Advanced DNS Security

Enterprise Data Loss Prevention

Enterprise IoT Security

Medical IoT Security

Industrial OT Security

SaaS Security

Next-Generation Firewalls

Hardware Firewalls

Software Firewalls

Strata Cloud Manager

SD-WAN for NGFW

PAN-OS

Panorama

Secure Access Service Edge

Prisma SASE

Application Acceleration

Autonomous Digital Experience Management

Enterprise DLP

Prisma Access

Prisma Browser

Prisma SD-WAN

Remote Browser Isolation

SaaS Security

AI-Driven Security Operations Platform

Cloud Security

Cortex Cloud

Application Security

Cloud Posture Security

Cloud Runtime Security

Prisma Cloud

AI-Driven SOC

Cortex XSIAM

Cortex XDR

Cortex XSOAR

Cortex Xpanse

Unit 42 Managed Detection & Response

Managed XSIAM

Observability

Cortex XCOR

Next-Generation Identity Security

Privileged Access Management

Identity and Access Management

Endpoint Privilege Manager

Identity Governance

Workforce Password Management

Agentic Identities

Secrets Management

Unified Secrets Governance

Application Credentials Delivery

Vendor Privileged Access

Threat Intel and Incident Response Services

Prepare for Emerging Risks

Strengthen Your Defenses

Build Your Security Strategy

Understand the Adversary

Respond to a Cyber Attack

Company

About Us

Careers

Contact Us

Corporate Responsibility

Customers

Investor Relations

Location

Newsroom

Popular Links

Blog

Communities

Content Library

Cyberpedia

Event Center

Manage Email Preferences

Products A-Z

Product Certifications

Report a Vulnerability

Sitemap

Tech Docs

Unit 42

Do Not Sell or Share My Personal Information

Your browser does not support the video tag.

Default Heading

Read the article

Seekbar

Volume
