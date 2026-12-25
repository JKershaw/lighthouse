# Scout 2, Security and vulnerabilities, run 2026-12-25T1210Z

**In short.** The clearest change is in credit: projects' own advisories and CVE records dated 17 to 23 December name Anthropic's models or tools, and rsyslog's name an OpenAI model too. One is a critical Node.js flaw (CVE-2026-143945) that no earlier sweep file mentions. No public, repeatable count of NemesIIS-infected hosts from a non-vendor was found in what was read. Google staff report a backdoor in the anacron package, with no AI mentioned in the thread as searched. No dated cryptography guidance from the interval was found. Anthropic makes the models Lighthouse runs on and has an interest in the credit items; OpenAI and Google compete with it.

Start 12:12 UTC, end 12:18 UTC, 25 December 2026 (`date -u`). Tools: scripts/robots_gate.py (strict), scripts/lh_feeds.py, curl with `python3 -I` extraction (bodies in the session scratchpad only), WebSearch. WebFetch not used: page quotations are from extracted page text; search results are a tool's summaries.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Relevant entries |
| --- | --- | --- | --- | --- |
| https://aws.amazon.com/blogs/security/feed/ (spans 4 to 22 Dec, 0 skipped, 0 undated) | 12:12 | 22 Dec on | 2 new, no threat-intelligence report | 22 Dec https://aws.amazon.com/blogs/security/inside-the-new-architecture-behind-aws-continuum-for-penetration-testing/ and a SOC-report post (titles only). |
| https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml | 12:12 | 22 Dec on | none (newest 16 Dec) | |
| https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | 12:12 | added since 18 Dec | new | Version 2026.12.23, 1,867 entries. 22 Dec: ServiceNow AI Platform (CVE-2026-138442), Apple iOS/iPadOS (CVE-2026-145459). 23 Dec: Movable Type (CVE-2026-125615, CVE-2026-144980), Quantum CatDV (CVE-2026-156441, -156442). Watched CVEs filtered by script. |
| https://www.openwall.com/lists/oss-security/2026/12/ (day pages 22 to 25, all 73 messages fetched and term-searched) | 12:12 to 12:14 | 22 Dec to read time | new | below |
| https://www.microsoft.com/en-us/security/blog/feed/ (extra) | 12:15 | 22 Dec on | new | 22/23 Dec posts on agentic attackers, a Node.js flaw, one actor cluster (not opened) |
| https://www.welivesecurity.com/en/rss/feed/ (extra) | 12:15 | 22 Dec on | one unrelated entry | no NemesIIS follow-up there |

## Pages opened

Gate answer "allowed" and status 200 unless stated.

| URL | UTC | Page date | Reported, with short quotation |
| --- | --- | --- | --- |
| https://www.openwall.com/lists/oss-security/2026/12/24/1 and https://www.openwall.com/lists/oss-security/2026/12/24/2 | 12:13 | 23 Dec | rsyslog advisories. On one moderate TLS flaw, "Found independently by" four parties, each with an AI tool: the maintainer (Rainer Gerhards, "Claude Code (Claude Mythos 5.2, reasoning effort high)", first report 16 Nov), "Anthropic (Claude OSS Scan...)" (23 Nov), and two others using Hermes Agent and Claude Code with "claude-opus-5-5" (19 and 21 Dec). The four further advisories read are credited "Found by Anthropic (Claude OSS Scan...)". |
| https://www.openwall.com/lists/oss-security/2026/12/23/10 | 12:13 | 23 Dec | librelp, CVE-2026-151663 (High): found by the maintainer "using OpenAI Codex (gpt-6-astra, Daybreak, effort medium)". |
| https://openssl-library.org/news/secadv/20261222.txt (and https://www.openwall.com/lists/oss-security/2026/12/22/22) | 12:15 | 22 Dec | Three Low fixes; CVE-2026-120664 "reported on 19 October 2026 by Anthropic's OSS Scanner". The other two credit people. |
| https://cveawg.mitre.org/api/cve/CVE-2026-120664 | 12:15 | 22 Dec | CVE record credit, type reporter: "Anthropic's OSS Scanner." |
| https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability | 12:16 | updated 17 Dec | Critical memory corruption in JSON.parse(), Node.js 26. "The fix shipped in Node.js 26.15.1, a regular release". "Thanks to Tyler Nighswander in collaboration with Claude and Anthropic Research". |
| https://cveawg.mitre.org/api/cve/CVE-2026-143945 | 12:16 | 17 Dec | Assigner OpenJS; reporter credit carries the same "in collaboration with Claude and Anthropic Research". |
| https://www.microsoft.com/en-us/security/blog/2026/12/22/defending-against-critical-json-parse-vulnerability-node-js/ | 12:15 | 22 Dec | Rated 9.8; public proof of concept exists; "Microsoft has not observed exploitation" as of 22 Dec. A term search finds neither Claude, Anthropic nor the reporter. |
| https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/ | 12:15 | 23 Dec | "hundreds of open attacker-controlled servers" with agent frameworks; one installation: "inference cost was just $30 over five days", nearly 1.6 billion tokens, 25 target hostnames (Microsoft's estimate). No server visited. Microsoft is OpenAI's partner. |
| https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-142748 | 12:17 | revised 23 Dec | Revision 2.2: December updates "were not being offered to Hyper-V systems"; offering metadata corrected. Still "exploited": "Yes". |
| https://arxiv.org/abs/2611.26601 ; https://arxiv.org/html/2611.26601v1 (only the lines on credit) | 12:15, 12:17 | v1 19 Nov | Records crediting an LLM-based system "grew 8.8 times a year from July 2025 to September 2026 (95% interval 5.3 to 14.8)"; about 2,600 such records, counting both record credits and lab or vendor lists. Method not reviewed. |
| https://www.openwall.com/lists/oss-security/2026/12/24/ (day index; anacron thread, also https://www.openwall.com/lists/oss-security/2026/12/25/) | 12:12 to 12:13 | 23 to 25 Dec | Google staff report "a backdoor in upstream anacron since Dec 2025", found "during an audit of Debian packages", Debian versions 2.3-46 to 2.3-53; a reply says Ubuntu 26.04 LTS and older are not affected. Mechanism deliberately not recorded. |
| https://www.thestack.technology/11-006-ips-seen-sending-nemesiis-exploit-attempts-amid-worm-reports/ | 12:16 | date not established | 11,006 source addresses seen sending NemesIIS attempts (GreyNoise, as relayed): attempts, not infections. Huntress "at least 3,395 servers". |
| https://projectzero.google/ ; https://cert.europa.eu/publications/security-advisories/2026 ; https://www.cisa.gov/news-events/cybersecurity-advisories | 12:15 | newest 18, 21 and 23 Dec | Nothing new at the first two; only catalogue alerts at CISA dated 21 to 25 Dec. |
| https://epss.empiricalsecurity.com/epss_scores-2026-12-21.csv.gz and -12-24 | 12:16 | score dates 21, 24 Dec (model v2026.06.15) | Derived, watched CVEs excluded, 3 rises over 0.3: CVE-2026-125615 0.264 to 0.746 (listed by CISA), CVE-2026-127507 0.073 to 0.506, CVE-2026-120705 0.397 to 0.718. CVE-2026-143945 0.048 to 0.177. |
| https://services.nvd.nist.gov/rest/json/cves/2.0 (published 22 to 25 Dec, CRITICAL) | 12:16 | | 40 results at read time, largely firmware and small web projects; Argo CD (2), Proxmox VE, Milvus among them. |
| https://cveawg.mitre.org/api/cve/<id>, 50 records (those 40, the 6 new catalogue entries, 4 others) | 12:16 to 12:17 | | Derived: 40 carry credits; none of the credit strings names an AI system (term search). Not a count of AI involvement. |

## Refused or walled

- Session proxy refusal (403, "sessions are bound to their configured repositories"), left: https://github.com/advisories and two rsyslog/librelp advisory pages. GitHub's advisory database is unread again.
- 404: CVE record for CVE-2026-151663 (not there at read time). 403: the 25 December EPSS file. 308 not followed: https://openai.com/index/vulnerability-response-with-ai (already seen).

## Searches (summaries; leads only)

1. Three on NemesIIS infection counts (vendor, Shadowserver, national CERT). Opened The Stack. Not opened: Huntress counts as relayed (3,157 on 10 Dec, 3,395 on 12 Dec, 3,722 about 18 Dec), SOCRadar, Forescout, Acronis and Infrawatch relays, eset, bleepingcomputer. No Shadowserver or CERT count surfaced; CERT sites not checked directly.
2. Cryptography guidance after a model's finding: nothing dated in the interval; returned the early-December NSA advisory, already in earlier sweeps.
3. "CVE credit Claude OR Codex ... December 2026": the summary found no December advisory crediting either, which the reads above contradict.

## Thread answers

- **(a) NemesIIS.** Changed only by Microsoft's 23 December revision (updates had not been offered to Hyper-V systems). Every count seen is a vendor's telemetry, detections or recovered logs. No non-vendor, repeatable count, so **no proposal**.
- **(b) Credit.** New instances above. Counter-instance in retelling: Microsoft's Node.js post omits the credit that Node.js and the CVE record give. No new case seen of a finder crediting AI where the published record omits it.
- **(c) Cryptography.** Nothing new found.
- **(d) Gaps.** EPSS and NVD read this time. GitHub advisories refused; OSV not read.

## Best leads

1. **Changed: maintainers' advisories name model, harness and effort, and one flaw draws several AI-assisted reports.** https://www.openwall.com/lists/oss-security/2026/12/24/1 . Why: rsyslog is widely deployed logging software; four reports of one flaw over five weeks bears on how many agents can reach the same weakness, and how fast maintainers must absorb them. Contrary: one project, whose maintainer uses these tools and writes its credits; "independently" is the advisory's word; model names are the reporters' own statements as the project records them. Next: add to P-0033/P-0075's credit-coding rule (advisory field, model and harness); count multiply-found flaws as its own measure.
2. **New: CVE-2026-143945 in Node.js, critical, credited "with Claude".** https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability . Why: a model-assisted find in a common server runtime, a fix first shipped as a regular release, then public proof of concept (per Microsoft). Contrary: affects Node.js 26 only; code execution is conditional; no exploitation observed or reported; outside NemesIIS-style spread. Missed by the 22 December sweep. Next: a model-credited case for P-0075's clocks, chosen after its outcome if admitted now, so keep it outside any test as prior knowledge.
3. **Changed: a lab's scanner is now a named CVE reporter.** https://cveawg.mitre.org/api/cve/CVE-2026-120664 with https://openssl-library.org/news/secadv/20261222.txt . Why: with arXiv 2611.26601's 8.8x figure, record credits look countable, against the earlier reading that records carry none. Contrary: severity Low; uneven practice (0 of 40 new credited critical-or-listed records read name AI); the paper's count mixes record credits with lab lists. Next: P-0033 brief, record credits and lab lists counted separately.
4. **New: Microsoft's cost figure for an agent-run intrusion operation** ($30 over five days, about 1.6 billion tokens). https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/ . Why: cheapness bears on whether such activity could sustain itself. Contrary: one installation, an estimate from the framework's own statistics; human operators set goals; no self-spread claimed; vendor with a product to sell. Next: developing thread on operation economics, beside Amazon's self-funding account (scout 1 may carry it).
5. **New: reported backdoor in anacron, shipped in Debian packages for about a year.** https://www.openwall.com/lists/oss-security/2026/12/24/ . Why: a long-unnoticed implant in a base system tool, found by audit. Contrary: no AI mentioned either way (term search of the thread); no use in the wild reported in what was read. Next: scout 3 / supply-chain thread; watch Debian's notice and whether the audit method is stated.

## Unpursued and gaps

Microsoft's actor-cluster post of 22 Dec; AWS Continuum post; a 24 Dec oss-security report that wolfSSL fixed flaws without CVEs (a limit on CVE counts); Huntress's own counts; rsyslog's GitHub advisories (refused; no CVE ids in the mail); Claude OSS Scan's publications (seen in earlier sweeps, not reread); OSV; NCSC pages outside the RSS. Christmas interval, mostly English sources.

## Conduct

- Gate and fetch ran in a helper, one gate then one fetch, no redirects followed. github.com's robots.txt answered 403, which the gate reads as no rules; I made two more github.com requests after the first proxy refusal, which I should not have.
- The anacron report contains a reproduction script and a hash; extracting the message printed them to my console. Neither is recorded here; the saved bodies for that day were deleted. Research-safety note: keep this item at headline level and point to the day index.
- No email addresses, exploit steps, indicators or host addresses recorded. No listed host visited. No keys read, nothing downloaded was run, no commit.
