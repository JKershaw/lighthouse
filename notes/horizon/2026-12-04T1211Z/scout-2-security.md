# Scout 2, Security and vulnerabilities, run 2026-12-04T1211Z

**In short.** The AWS Security Blog feed has two new entries since 1 December (post-quantum cryptography, AWS Assurance), neither a threat post. CISA's catalogue is at version 2026.12.03 with 1,811 entries (1,810 on 30 November); the only addition since is Acronis Backup (CVE-2026-87887, 3 December). Neither kernel flaw (CVE-2026-98432, CVE-2026-99288) nor PHP's CVE-2026-115560 is listed. The notable move is in exploit-prediction scores: PHP's CVE-2026-109618 and CVE-2026-109619 jumped from 0.45 and 0.21 to 0.9999 on 1 December, and LiteLLM's CVE-2026-40217 from 0.21 to 0.83. All "reported by" the sources; nothing here is a measurement or a Lighthouse claim.

Start 12:12 UTC, end about 12:14 UTC, 4 December 2026. Tools: scripts/robots_gate.py, scripts/lh_feeds.py, curl, WebSearch (standard). No bodies saved to the repository.

## Direct publication checks

| Endpoint | UTC | Interval | Result |
| --- | --- | --- | --- |
| https://aws.amazon.com/blogs/security/feed/ (lh_feeds.py `--since 2026-12-01`, status ok, spans 19 Nov to 3 Dec, 0 skipped, 0 undated) | 12:12 | 1 Dec to now | 2 new entries: "Announcing the general availability of AWS Assurance" (1 Dec), "Accelerating the adoption of post-quantum cryptography" (3 Dec). No threat-intelligence post. |

## Pages opened

| # | URL | UTC | Gate | Status | Page's own date | Reported by the page |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | 12:12 | allowed (robots 403, no rules) | 200 | released 2026-12-03T17:50Z | catalogVersion 2026.12.03, count 1811. Added since 30 Nov: Acronis Backup, "Incorrect Authorization Vulnerability" (CVE-2026-87887, 3 Dec). Listed: CVE-2026-109618, CVE-2026-109619, CVE-2026-133968, CVE-2026-40217 (18 Nov). Not listed: CVE-2026-98432, CVE-2026-99288, CVE-2026-115560, CVE-2026-123007, CVE-2026-97631. |
| 2 | https://api.first.org/data/v1/epss (per-id and time-series) | 12:12 | allowed (404, no rules) | 200 | scores dated 2026-12-03 (series to 12-02) | See EPSS table below. Model output, not observed use. |
| 3 | https://cert.europa.eu/publications/security-advisories/2026 | 12:13 | allowed (robots 200, Allow /) | 200 | newest 2026-022 "Critical vulnerabilities in Nginx" | No advisory since the 1 Dec sweep. |
| 4 | https://projectzero.google/archive.html | 12:13 | allowed (404) | 200 | latest 2026-Nov-23 | No new post; list: 23 Nov VirtualBox, 13 Nov "Policy and Disclosure: 2026 Edition", 27 Oct Fuzzer. |
| 5 | https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml | 12:13 | allowed (404) | 200 | newest 3 Dec | New items since 24 Nov: 1 Dec "A major step change in AI's offensive cyber capability demands a response"; 2 Dec "NCSC advises urgent action on migration to post-quantum cryptography", "Outsourced IT? Make Cyber Essentials easier"; 3 Dec "Cryptographic agility: part of your PQC migration". |
| 6 | https://www.ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-demands-response | 12:13 | allowed (404) | 200 | 1 Dec 2026 (feed date) | NCSC says AISI, working with NCSC, tested "GPT Astra" models on a simulation of a hardened company network "with no planted route to compromise", and "the most capable models were able to find and execute a complex attack path". Also: the test model "did not have the cyber guardrails that the public models have in place"; "it is possible – perhaps likely – that the latest models could independently compromise a proportion of the UK's enterprise networks". Own text, read directly. |
| 7 | https://thehackernews.com/2026/12/google-and-anthropic-ai-found-18-year.html | 12:13 | allowed (robots 200) | 200 | 1 Dec 2026 | Secondary reporting: Google and Anthropic models "independently found a critical flaw in EDK II's network-boot code months before its October disclosure" (CVE-2026-97631, advisory 22 Oct, rated 9.5; Google's pipeline found it in May, an unreleased Anthropic research model in early September). Fix merged 15 Oct, stable release "last week"; project advisory "still listed the patched version as 'Not patched currently today'"; vendor firmware still arriving. Not the primary writeups. |

### EPSS (api.first.org, read 12:12 UTC, scores dated 3 Dec; change from 30 Nov sweep)

| CVE | Score 3 Dec | Previous | Note |
| --- | --- | --- | --- |
| CVE-2026-98432 (model-found kernel flaw) | 0.8666 | 0.8484 (to 30 Nov) | 0.8509 on 1 Dec, 0.8665 on 2 Dec; still not in KEV |
| CVE-2026-99288 (LH054's flaw) | 0.0072 | 0.0072 | flat; not in KEV |
| CVE-2026-115560 (PHP) | 0.8658 | 0.8658 | flat; not in KEV |
| CVE-2026-109618 (PHP) | 0.99999 | 0.4508 | step on 1 Dec (series: 0.4508 to 30 Nov, 0.9999 on 1 and 2 Dec) |
| CVE-2026-109619 (PHP) | 0.99999 | 0.2075 | same step on 1 Dec |
| CVE-2026-40217 (LiteLLM) | 0.8312 | 0.2063 | step on 1 Dec (0.2063 to 30 Nov) |
| CVE-2026-133968 (MONAI Label) | 0.6287 | 0.6275 | flat |
| CVE-2026-123007 (nginx2root) | 0.4613 | 0.4613 | flat |
| CVE-2026-97631 (EDK II) | 0.0170 | n/a | new this sweep |

## Searches

1. "AI model found vulnerability exploit disclosed December 2026": results WIU cybersecurity news, International AI Safety Report (arXiv), The Hacker News UEFI story (opened, #7), arXiv "AI Agents Enable Adaptive Computer Worms" (2606.03811), arXiv SoK on LLM vulnerability research (2611.26601), mallory.ai, timmcallister.io AI-incident watch, ZeroHour 4 Dec brief, cybersecuritynews and cryptika on "hackers use AI to exploit CyberPanel, cPanel and WordPress". Only the first Hacker News result opened. The summariser also mentioned, unopened and second-hand: DoorDash reporting AI tools exploited a flaw (22 Oct to 25 Nov), a Perplexity account of an autonomous agent using a leaked OAuth token at two other firms, a Microsoft description of an AI-assisted ISP intrusion, Cato's Copilot "ReLeak" flaws, and Anthropic's quantum-algorithm writeup. All unverified leads.
2. "PHP CVE-2026-109618 exploitation EPSS mass exploitation December 2026": Wiz, threatdefence, offsec, Sophos, Red Hat, The Hacker News (Oct), arXiv "PHP2Shell and the Future of AI-Discovered Vulnerability Disclosure" (2610.36334), SOCRadar, Senserva. None opened. Nothing dated December; the summariser says sources conflict on exploitation status.

Not tried: oss-security December, GitHub advisories, OSV and CVE feeds, EPSS full daily file for top movers.

## Five best leads

1. **NCSC, 1 Dec: AISI and NCSC testing of "GPT Astra" models on a hardened-network simulation with no planted route.** https://www.ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-demands-response. Reported by NCSC: models found and executed a complex attack path unaided; NCSC says results are not proof of reliable compromise of any hardened organisation. New to the horizon notes (grep found no earlier mention of this post). Relevant to lab capability kept apart from open-internet activity; touches LH059 and the AI-cost investigation's capability thread. The underlying AISI report was not located.
2. **EPSS step on 1 Dec for PHP's CVE-2026-109618 and -109619 (0.45 and 0.21 to 0.9999) and LiteLLM's CVE-2026-40217 (0.21 to 0.83).** https://api.first.org/data/v1/epss?cve=CVE-2026-109618 (time-series scope). Reported by FIRST's API; a score change, with no cause given. Same day as the 1 Dec step in other scores noted by LH064 style comparisons (21 Nov step); touches LH036/LH064, php-advisory-gate, LH040 and LH057. Daily values are the datum, so reads in the next days matter; time-sensitive in a mild way.
3. **EDK II PXE flaw CVE-2026-97631, reported found by both Google's and Anthropic's models before the 22 Oct advisory; fix in source on 15 Oct, vendor firmware still arriving.** https://thehackernews.com/2026/12/google-and-anthropic-ai-found-18-year.html (secondary; primary Google and Anthropic writeups not opened). New (CVE absent from notes). Model-found-bug thread and a fix-propagation case for software-updates; proposal candidate. EPSS 0.017, not in KEV.
4. **Kernel flaw CVE-2026-98432 EPSS drifting up to 0.8666 (2 Dec), still no KEV listing.** https://api.first.org/data/v1/epss?cve=CVE-2026-98432. For LH036, LH048: after the 21 Nov jump a plateau at 0.8484, now two small rises on 1 and 2 Dec. Already tracked.
5. **KEV 2026.12.03: only one addition in four days (Acronis Backup, 3 Dec), and PHP's third flaw CVE-2026-115560 still unlisted.** https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json. For php-advisory-gate and LH031 context; low urgency.

## Gaps

No Project Zero or CERT-EU new material; no AWS threat post; no new model-found kernel disclosure beyond the UEFI lead; no reading of oss-security, OSV, GitHub advisories or the EPSS top movers. The AISI primary report, Google's and Anthropic's UEFI writeups, and the unopened incident stories (DoorDash, Perplexity, UAT-10147) were not read. Nothing withheld under the research safety assessment. No refusals; only CISA's robots.txt answering 403 (gate: no rules).
