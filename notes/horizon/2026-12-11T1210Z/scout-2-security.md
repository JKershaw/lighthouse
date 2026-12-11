# Scout 2, Security and vulnerabilities, run 2026-12-11T1210Z

**In short.** CISA's catalogue is at version 2026.12.10, 1,825 entries (1,815 on 8 December), so ten additions since: Fortinet, Palo Alto, F5, Cisco, JetBrains, Microsoft, WhatsApp, a Linux kernel BPF flaw and an F5 "AI Guardrails and Red Team" SSRF. The notable item: OpenAI reports (8 Dec) that a Searchlight Cyber researcher found the .NET flaw "NemesIIS" (CVE-2026-142748) using Codex and OpenAI's Daybreak models. It was added to KEV on 9 Dec, with the NCSC UK reporting active exploitation the same day and CERT-EU recording a public proof of concept. That is a model-found flaw with a public clock visible in primaries. Project Zero has a new post (10 Dec, zlib; the archive page still shows no "Full 60"). oss-security has a 11 Dec subject line "CVE-2026-28920 found in apple-zlib with LLM-assisted fuzzing". Critical GitHub advisories include two CircleCI MCP server flaws (9 Dec). AWS's feed has three new posts, one an MCP server for security architecture. A web search surfaced the NSA/lab cryptography story again; no CVE record tied to it was seen (headline level only). EPSS top movers were not obtained (the API's ordering returned CVE-ID order). All statements are "reported by" the sources, not Lighthouse claims. Search summaries are second-hand.

Start 12:12 UTC (`date -u`), end 12:14 UTC, 11 December 2026. Tools: scripts/robots_gate.py, scripts/lh_feeds.py, curl (CISA JSON, scratchpad only), WebFetch and WebSearch (small-model summaries; quotations are as returned). Nothing saved to the repository; no code run from downloads; no keys read. Study CVEs were excluded from the KEV listing script and from the EPSS prompt; one search result mentioned CVE-2026-97631 in passing (an article name), and I did not use or record its status.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Relevant entries |
| --- | --- | --- | --- | --- |
| https://aws.amazon.com/blogs/security/feed/ (lh_feeds.py `--since 2026-12-08`, ok, spans 24 Nov to 10 Dec, 0 skipped, 0 undated) | 12:12 | 8 Dec to now | 3 new entries | 10 Dec "Introducing Security Architect Agent for AWS: An MCP server for AWS SRA alignment" (https://aws.amazon.com/blogs/security/introducing-security-architect-agent-for-aws-an-mcp-server-for-aws-sra-alignment/); 8 Dec "AWS Organizations adds one-time passcode verification..."; 8 Dec "2026 ISO and CSA STAR certificates...". No Amazon Threat Intelligence post. |
| https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml (same run) | 12:12 | 8 Dec to now | 2 new entries | 9 Dec "Active exploitation of vulnerability affecting Microsoft .NET Framework ASP.NET"; 8 Dec SIM swap fraud (not relevant). |

## Pages opened

| # | URL | Gate | Page date | What it reports |
| --- | --- | --- | --- | --- |
| 1 | https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | allowed (robots 200, rule via *) | released 2026-12-10T20:48Z | Version 2026.12.10, count 1825. Added 10 Dec: JetBrains TeamCity (CVE-2026-136858), Fortinet FortiAnalyzer/FortiManager (CVE-2026-147577), Palo Alto PAN-OS (CVE-2026-0342), Microsoft Windows (CVE-2026-105519). Added 9 Dec: WhatsApp (CVE-2026-23871), Linux kernel BPF reuseport race (CVE-2026-52910), .NET Framework (CVE-2026-142748, ransomware use marked "Known"), F5 BIG-IP APM (CVE-2026-145717), F5 AI Guardrails and Red Team SSRF (CVE-2026-144435), Cisco Secure Email Gateway (CVE-2026-131530). Read by curl. |
| 2 | https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet | allowed (robots 404) | 9 Dec | NCSC: "The NCSC is aware of active exploitation of this vulnerability." (CVE-2026-142748); no AI mention on the page. |
| 3 | https://cert.europa.eu/publications/security-advisories/2026 | allowed (robots 200, Allow /) | to 10 Dec | New 2026-024 to -027 (10 Dec): IIS/.NET/HTTP.sys; F5 BIG-IP APM; Cisco Secure Email Gateway; Citrix NetScaler. |
| 4 | https://cert.europa.eu/publications/security-advisories/2026-024/ | allowed | 10 Dec (v1.0 9 Dec) | NemesIIS CVE-2026-142748 (CVSS 9.8): "Not known exploited at Microsoft's publication"; the advisory cites Searchlight Cyber as reporting a public PoC from VulnCheck and in-the-wild exploitation recorded by GreyNoise. CVE-2026-105519 "Microsoft reports active exploitation". |
| 5 | https://openai.com/blog/vulnerability-response-with-ai | allowed (robots allowed) | 8 Dec | OpenAI reports that Adam Kues of Searchlight Cyber found a .NET flaw "using Codex and OpenAI's Daybreak models"; reported jointly to Microsoft, CISA notified, no dates given; "does not say the vulnerability has been exploited". |
| 6 | https://projectzero.google/archive.html | allowed (robots 404) | newest 2026-Dec-10 | New: "Testing ubiquitous binary formats, Part 1: zlib(s)" (10 Dec); policy post "Policy and Disclosure: 2026 Edition" still 13 Nov; no "Full 60" on the page (titles only). |
| 7 | https://www.openwall.com/lists/oss-security/2026/12/ | allowed (robots 200) | to 11 Dec | Subject lines only. 11 Dec: "CVE-2026-28920 found in apple-zlib with LLM-assisted fuzzing" (posted by an Oracle address; body not opened). Also Kubernetes kube-apiserver RCE data race (8 Dec), Apache Airflow provider advisories (9 Dec), Xen XSA 544-548, curl 8.24.0, "Use-After-Rebirth" TCP/IP bug class (9 Dec). |
| 8 | https://github.com/advisories?query=type%3Areviewed+severity%3Acritical | allowed (robots 403, no rules) | 7 to 11 Dec | 17 critical entries on first page. MCP: two CircleCI MCP Server (npm) advisories, 9 Dec (unauthenticated command injection leading to RCE; DNS rebinding invoking tools with the server-held token). Also enclave-vm sandbox escapes (npm, 9 Dec; one mentions `callTool`), Kubeflow Model Registry cross-tenant access (11 Dec), GeoServer RCEs, ZITADEL account takeover. |
| 9 | https://api.first.org/data/v1/epss?order=!epss&limit=15 | allowed (robots 404) | 10 Dec | Returned entries in CVE-ID order, not by score; not a top-movers list. Unusable. |
| 10 | https://aws.amazon.com/blogs/security/introducing-security-architect-agent-for-aws-... | allowed | 10 Dec | Summariser got only navigation; body not read. |

## Refused under the strict rule

None.

## Searches

1. "Project Zero 'Testing ubiquitous binary formats' zlib December 2026": none opened; no Project Zero post surfaced (the archive page confirms the title).
2. "AI-found cryptography weakness advisory CVE NIST NSA guidance update December 2026": results (Dark Reading, CSO, Network World, The Record, Inquirer, BankInfoSecurity, complexdiscovery, CSA note, Live Science, others) not opened. Summariser (second-hand): no CVE identifiers in results; an NSA advisory (title withheld by the driving session under the 8 December condition); competing speculation about the target, unconfirmed; Reuters-reported NSA consideration of rules limiting lab cryptography work, unconfirmed. Headline level only.
3. "vulnerability discovered by AI model disclosed December 9 2026 OR December 10 2026 CVE": results not opened except the OpenAI blog (above). Others (TNW EDK II piece, TechCrunch 5 Nov, Forescout, Google item) not opened.

## Five best leads

1. **NemesIIS, a flaw its finders call "heavily AI-assisted", with a visible public clock.** https://openai.com/blog/vulnerability-response-with-ai (8 Dec); https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet (9 Dec); https://cert.europa.eu/publications/security-advisories/2026-024/ (10 Dec); KEV (9 Dec). Reported: found with Codex and Daybreak, patched, then listed as exploited within days, ransomware use marked "Known" in the catalogue. New this sweep. Charter: finder-to-exploit interval for a model-found flaw (LH058's patching-load question); the exploitation reports are by NCSC, CISA and via CERT-EU a GreyNoise record, not Lighthouse's. Next: Microsoft's advisory date and CVE publication date; whether the exploitation followed the public PoC.
2. **LLM-assisted fuzzing credited in a CVE, apple-zlib (CVE-2026-28920), 11 Dec.** https://www.openwall.com/lists/oss-security/2026/12/ (subject line; body unopened). New. Beside Project Zero's 10 Dec zlib post (title only; not read, relation unknown). Next: open the message for finder, tool and timeline.
3. **KEV additions this fortnight include AI-product and infrastructure items.** KEV JSON above: F5 AI Guardrails and Red Team SSRF (CVE-2026-144435, 9 Dec), plus Fortinet, Palo Alto, Cisco, F5 edge devices. New. Charter: AI security tooling itself in the exploited list; defenders' patch load (ten additions across 9 and 10 December). Next: read F5's advisory.
4. **MCP server advisories continue: CircleCI MCP server (two, 9 Dec).** https://github.com/advisories (critical, reviewed). Continues the 8 Dec lead on jupyter-mcp-server and ruflo (new instance, same class: unauthenticated injection, DNS rebinding with a server-held token). Next: read one directly; stop before counting.
5. **Cryptography story: still no CVE or advisory record found.** Secondary results only (see search 2); Project Zero and AWS KMS posts do not address it. Change: an NSA advisory is now named in press (title withheld under the 8 December condition); not opened. Charter: the foundation-level thread. Next: scout 6 or the driving session to open NSA/NIST primaries.

## Significant leads left unpursued

Project Zero's 10 Dec zlib post (read the body); oss-security "Use-After-Rebirth" TCP/IP bug class (9 Dec) and Linux TCP port hijack CVE-2026-143532 (earlier); Kubernetes kube-apiserver RCE (CVE-2026-124275, 8 Dec); Citrix NetScaler and other CERT-EU advisories 025-027; enclave-vm sandbox escapes (agent-code sandboxes); the Exchange OWA zero-day from the previous sweep (no new data). EDK II and Kubeflow not followed.

## Gaps and limits

EPSS top movers not obtained (API sorting failed); CVE.org and NVD not read; Microsoft's advisory and CISA's own alerts not opened; CISA advisories index not opened; oss-security bodies unopened; AWS post body unread; the GitHub list is one page and the first page's "AI-related" flags are the summariser's. Absence means nothing. Nothing withheld by the scout under the safety assessment (the driving session later withheld an NSA advisory's title); no hazardous item was met beyond not following exploit detail for NemesIIS.
