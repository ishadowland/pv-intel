<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://threatticker.com/news/researcher-drops-four-requests-to-root-zero-day-in-cacti-1-2-31-with-no-patch -->
<!-- fetched_at: 2026-11-30 07:13:12 -->
<!-- sha256: bd76fb48c88725167ef58578c04cf5e2d447fa96173fbcdfde383611aee57a37 -->

Researcher drops 'Four Requests to Root' zero-day in Cacti 1.2.31 with no patch available | ThreatTicker

Skip to content

At a glance

Public exploit targets Cacti Core 1.2.31 when the built-in guest account is enabled
Four-step chain abuses auth_profile.php, graph_view.php and graph_realtime.php to run commands as the poller user
No CVE, no CVSS score, no vendor patch; watchTowr lists the bug as 'Fixed: Not yet available'
Workaround: disable the guest account, restrict Cacti to trusted networks and watch poller logs for 'non-numeric value' warnings

A researcher known as ek0ms savi0r has published a zero-day exploit chain against Cacti, the open-source network monitoring platform, that abuses four HTTP requests to run commands on servers where a guest account is enabled, according to a write-up released on November 26, 2026 by the researcher and an advisory FAQ published the same day by watchTowr Labs.

The watchTowr FAQ states the chain, nicknamed 4HTTP2SHELL (also styled 4HTTP2ROOT ), affects Cacti Core 1.2.31 , the latest stable release, when the built-in guest account is active. The FAQ lists the vendor patch as "Pending" and the CVE as "Not assigned", giving a CVSS v3.1 score of 0.0 because no official rating has been issued.

How the chain works

According to watchTowr, an attacker first obtains a guest session, which does not require credentials when the guest account is on. The exploit then writes a non-numeric value to the preview_graphs_per_page setting through auth_profile.php . A follow-up request to graph_view.php uses that stored value in a LIMIT clause, which triggers a stacked UPDATE that rewrites the arg1 field in Cacti's poller_item table. A final request to graph_realtime.php tells the poller to run that item, at which point arg1 is passed to a popen() call and executed on the host as the Cacti web or poller user. The researcher demonstrated the chain reaching root in a lab, but watchTowr notes that the privilege level depends on how Cacti is deployed.

Who is affected

Cacti is widely used by ISPs, hosting providers and corporate network teams for SNMP-based graphing and alerting. The watchTowr advisory explicitly scopes the issue to Cacti Core 1.2.31 with the guest account enabled. Operators can check whether the guest account is on through the Cacti web console under User Management.

As of November 27, 2026, watchTowr says there are no public reports of active exploitation and the issue is not listed in the CISA Known Exploited Vulnerabilities catalog. However, the researcher has published the exploit transcript, a shell script and a demo video on GitHub, which means any Cacti operator exposing the web interface to the internet should assume the attack is scriptable.

What to do

Disable the Cacti guest account under Console > User Management ; this breaks step one of the chain.

Restrict access to the Cacti web interface and poller endpoints to trusted management networks, preferably behind a VPN or reverse proxy that enforces authentication.

Monitor Cacti logs for non-numeric value warnings coming from graph_view.php , which can indicate the second stage of the chain.

Review the poller_item table for unexpected values in the arg1 column, and audit scheduled poller jobs for commands you did not configure.

Track the Cacti GitHub releases page for an official fix; no patched version was available at the time of publication.

Technical details

The public proof of concept lives at github.com/ekomsSavior/Sad-Girls-0day-Club/tree/main/4http2shell and includes the HTTP transcript, a bash wrapper and a video walkthrough. watchTowr's FAQ, published on November 26 and updated the same day, is the most complete defender-side reference while the project works on a patch.

Sources

4HTTP2ROOT Cacti Zero-Day FAQ — watchTowr Labs
Four Requests to Root: A Cacti 0day — GitHub - ekomsSavior (Sad Girls 0day Club)
Unpatched Cacti Zero-Day Enables RCE in Four HTTP Requests — The Hacker News

#4HTTP2SHELL #Ağ İzleme #Cacti #RCE #Zero-day

Share

This story is based on the sources listed above. Always check the vendor’s official advisory before acting on critical systems.

Related news

Vulnerabilities Critical

CISA adds Cisco Expressway RCE CVE-2026-76466 to KEV as attackers root clustered devices

November 22, 2026

Vulnerabilities Critical

Apache confirms attackers are exploiting a critical Roller RCE flaw tracked as CVE-2026-129448

November 18, 2026

Vulnerabilities Critical

Google patches an actively exploited Chrome zero-day, the eighth of 2026

November 10, 2026

Vulnerabilities Critical

Arista patches VeloCloud Orchestrator zero-day exploited to gain operator control

October 22, 2026
