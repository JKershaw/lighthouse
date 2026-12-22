# Scout 4, Internet infrastructure and measurement, run 2026-12-22T1210Z

**In short.** Neither Cloudflare tag feed has anything new (Radar newest 2026-12-16, post-mortem newest 2026-05-01). The notable items: Azure's preliminary report that an internal security scan triggered a defect behind a multi-region storage outage (13 to 14 December, not in the last two sweeps' scout-4 or sweep logs as searched); Shadowserver's 25 November post on exposed AI attack frameworks (new to these logs, older than the interval); GitHub's 18 December push errors from a change meant to curb abusive traffic. Rotation I17 to I24: candidates on I17, I21, I23, I24; none of the PyPI-download documentation read says whether a row is a delivered file or any request, or what happens for removed projects. No operator final report found for Workday, Westpac or the FAA. No field report of an AI system acting beyond a sandbox or sustaining itself was found by this scout; absence means nothing. All page text came through WebFetch (a small model's extract); search items are leads only.

Start 12:12 UTC, end 12:15 UTC by `date -u` (22 Dec 2026). Tools: lh_feeds.py, robots_gate.py (LIGHTHOUSE_PROVIDER=anthropic, strict), WebFetch, WebSearch. Nothing saved but this file; no code run from downloads; no keys read. Anthropic makes the model this scout runs on; it matters below only for the status entry and for attack tools that drive LLM agents (model vendor not stated in what was read).

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome |
| --- | --- | --- | --- |
| https://blog.cloudflare.com/tag/cloudflare-radar/rss | 12:12:07 | 18 to 22 Dec | none (ok; newest 2026-12-16) |
| https://blog.cloudflare.com/tag/post-mortem/rss | 12:12:07 | 18 to 22 Dec | none (ok; newest 2026-05-01) |
| https://blog.cloudflare.com/rss | 12:12:09 | 18 to 22 Dec | new: "Observing BGP during an RPKI outage" (18 Dec), "Introducing global rate limiting" (21 Dec) |
| https://labs.ripe.net/feed.xml | 12:12:08 | 18 to 22 Dec | new: RIPE Chair Team report (18 Dec) only |
| https://blog.apnic.net/feed/ | 12:12:57 | 18 to 22 Dec | four entries; none an incident |
| https://urlscan.io/blog/feed.xml | 12:12:53 | 4 to 22 Dec | one: 15 Dec phishing-kit spotlight (not opened) |
| https://www.githubstatus.com/history.rss | 12:12:55 | 18 to 22 Dec | one: 18 Dec incident |
| https://status.openai.com/feed.rss | 12:12:55 | 18 to 22 Dec | five, 18 and 20 Dec |
| https://status.claude.com/history.rss | 12:12:56 | 18 to 22 Dec | two, 18 and 21 Dec |
| https://www.cloudflarestatus.com/history.rss | 12:12:55 | 20 to 22 Dec only | mostly scheduled maintenance; errors in Amsterdam (21 Dec), Sao Paulo network performance (20 Dec), not opened |
| https://status.cloud.google.com/en/feed.atom | 12:12:55 | | one undated entry (updated 5 Nov) |
| https://azure.status.microsoft/en-us/status/feed/ | 12:12:57 | | empty |
| https://letsencrypt.org/feed.xml | 12:12:57 | 18 to 22 Dec | none (newest 10 Dec) |
| https://www.kentik.com/blog/rss.xml ; https://www.shadowserver.org/news/feed/ | 12:12 | | gap: HTTP 404 (guessed addresses; indexes read instead) |
| https://www.thousandeyes.com/blog/rss.xml | 12:12:54 | | gap: HTTP 403, a wall |
| https://blog.icann.org/feed | 12:12:58 | | gap: redirected to https://subscribe.icann.org/ , not a feed |

## Pages opened (strict gate run first; allowed unless noted)

| URL | Read (UTC, about) | Page date | Reported by the page (via WebFetch) |
| --- | --- | --- | --- |
| https://azure.status.microsoft/en-us/status/history/ (gate: robots 404) | 12:13 and 12:14 | 13 and 14 Dec | Microsoft, preliminary PIR YG6T-SK8: impact "Between 17:20 UTC on 13 December and 04:30 UTC on 14 December 2026", multiple regions; "the defect was triggered by one of our internal, authorized security scans"; "the platform is designed to take a server offline" as a safety measure; final PIR promised. JR7S-M18: Azure DNS, mainly West Europe, 10:55 to 16:00 UTC 14 Dec, resolver backends unhealthy; PIR to follow. No November PIR shown on the page. No AI mentioned in the extract. |
| https://www.shadowserver.org/news/agentic-ai-attack-frameworks-in-the-wild-what-our-scans-and-honeypots-show/ | 12:13 | 25 Nov | Shadowserver: daily scans for exposed instances of 15 "agentic AI attack frameworks", about 4,200 on 23 Nov (the page also gives a "over 4,300" week peak); about 70% ARTEX. Honeypots 9 to 23 Nov: more than 80 source addresses fingerprinted as these tools, over 10,000 events. Method: framework fingerprint per address; round-the-clock activity "consistent with automated tooling". Limits: geolocation reflects hosting; do not attribute "by source IP address or country alone"; some tools are for authorised testing. The extract finds no method for showing an agent drove a session, and no self-propagation. |
| https://www.githubstatus.com/incidents/clgx3d626whl | 12:13 | 18 Dec | "The errors followed a network infrastructure change we made to curb abusive traffic." Git and LFS pushes failing for some users, about 19:55 to 20:13 UTC. Source of the abuse not stated. |
| https://status.openai.com//incidents/01MA5BNV2RZZF6BR4WXDGV5ECD (gate: robots 404) | 12:13 | 18 Dec | Webhooks, Codex reviews, automations delayed; no cause stated. |
| https://status.claude.com/incidents/2bh29nlrjdcv | 12:13 | 18 Dec | About 19 minutes of elevated errors on two Claude models; no cause stated. |
| https://status.cloud.google.com/ | 12:14 | | "No broad severe incidents". |
| https://www.cloudflarestatus.com/ | 12:14 | | WARP geolocation item still investigating (18 Dec); the 10 Nov Workers/Queues item still listed "identified". May be a cached copy. |
| https://health.aws.amazon.com/health/status (gate: robots 404) | 12:13 | | Empty to the fetch tool: gap. |
| https://letsencrypt.status.io/ | 12:14 | | All operational; history not shown. |
| https://blog.cloudflare.com/bgp-during-rpki-outage/ | 12:13 | 18 Dec | Cloudflare and RIPE NCC authors' version of the 17 Dec RIPE Labs piece logged last sweep (18 Nov incident): at most 85 Valid prefixes lost, "thousands" of Invalids visible, single dominant validator lacked RFC 10097. No AI. One source family with last sweep's item. |
| https://blog.cloudflare.com/global-rate-limiting/ | 12:14 | 21 Dec | Product engineering; no abuse or agent figures. |
| https://labs.ripe.net/ | 12:13 | | Nothing since 18 Dec but the Chair report. |
| https://www.kentik.com/blog/ | 12:13 | newest 2 Sep | Same listing as the last four sweeps; likely stale. |
| https://lists.nanog.org/archives/list/[email withheld by Lighthouse]/latest (gate: robots 404; no body kept) | 12:14 | to 18 Dec | An 18 Dec post on AT&T (AS7018) to Tata (AS6453) unreachability at Dallas, no cause or resolution in the listing; a 17 Dec reply on separate AT&T loss in the SF Bay Area; an 18 Dec thread on the RETN order. The 15 Dec DFW capacity-loss thread did not appear in this extract and was not opened; no resolution found. No threads on AI bots or scrapers. |
| https://bugzilla.mozilla.org/show_bug.cgi?id=2095094 | 12:14 | updated 17 Dec | DVV (Finland's government CA): 1,616 TLS certificates with a wrong field not revoked within the 5-day rule (deadline 20 Nov), because some support essential public services; 220 replaced by 17 Dec; mass revocation not before 14 Jan 2027, target 31 Mar 2027; DVV reports no evidence of key compromise. |
| https://blog.apnic.net/2026/12/21/does-your-internet-speed-depend-on-who-you-are/ | 12:14 | 21 Dec | Speed-test demographics; not relevant. |

### Rotation I17 to I24 (against the 2 and 6 November readings)

| Row | URL(s) opened | Result |
| --- | --- | --- |
| I17 Shadowserver | https://www.shadowserver.org/what-we-do/network-reporting/ ; https://www.shadowserver.org/news-insights/ ; the 25 Nov post above | **Candidate**: it now scans for and reports exposed AI attack frameworks (device type "ai-attack-framework") and labels honeypot sources by framework; "what it measures" could say so. Reports mostly daily; "more than 10000 vetted subscribers". https://dashboard.shadowserver.org/ refused again. |
| I18 urlscan.io | https://urlscan.io/about/ | No row change: "3M user-submitted scans per day", late 2016; an October 2026 Labs early access for paying tiers. |
| I19 HTTP Archive | https://httparchive.org/faq ; http://httparchive.org/docs (reached by redirect from https://har.fyi/ , gated first) | No change in the extract: monthly, US test locations, one landing page. The FAQ links a changelog file, not read. |
| I20 W3Techs (documentation only) | https://w3techs.com/disclaimer | No change: "may be incomplete and inaccurate"; sample described only as "a significant sample of sites". /technologies not opened; no share seen. |
| I21 Common Crawl | https://commoncrawl.org/faq ; https://commoncrawl.org/blog ; https://commoncrawl.org/blog/december-2026-crawl-archive-now-available | **Small candidate**: December crawl posted 18 Dec (1 to 14 Dec) adds Croissant descriptor files; the post's errata note content truncation (limit 5 MiB since CC-MAIN-2025-13), which the row's limits do not state. FAQ: no JavaScript or cookies, unchanged; IP ranges still dated 2026-08-11. |
| I22 PyPI BigQuery | https://docs.pypi.org/api/bigquery/ ; https://docs.pypi.org/api/index-api/ ; https://github.com/pypi/linehaul-cloud-function | No change. The table page does not say what a row is, nor anything about removed projects for downloads (it says rows of the separate **metadata** table are not removed when a project is deleted). The linehaul README says only that it parses CDN logs into BigQuery; which requests or status codes count is not stated. |
| I23 PyPI Stats | https://pypistats.org/about ; https://pypistats.org/faqs | **Candidate** (limits): the FAQ says "Downloads from CI/CD tools are included in all metrics"; known mirrors excluded from breakdowns. No definition of a download (delivered file or any request); silent on removed projects. About: 180 days, unchanged. |
| I24 ClickPy | https://github.com/ClickHouse/clickpy (front page not opened, to avoid download counts) | **Candidate**: the README says "Every Python package download, e.g. `pip install`, anywhere, anytime, produces a row", via CDN logs, linehaul, BigQuery; gives the source the row left unnamed. No status-code or request-type definition; silent on removed or deleted projects. |

No download count of any package was seen.

## Refused or walled
- https://dashboard.shadowserver.org/ : refused under the strict rule (robots.txt unreachable). Not opened.
- https://www.internetsociety.org/news/statements/2026/restricting-retn-network-interconnections-abroad-threatens-the-open-globally-connected-internet/ : refused under the strict rule. Not opened.
- https://www.thousandeyes.com/blog/rss.xml : HTTP 403. Not retried; ThousandEyes pages not opened.

## Searches (standard WebSearch; summaries are leads, not sources; no result opened unless said)
1. "major internet outage December 19-22 2026 cause": opened none. Summary: a 13 to 14 Dec Meta outage, a 15 Dec WhatsApp/Instagram disruption, a ThousandEyes weekly count naming a 10 Dec AT&T outage. Not opened: slashgear, mappr, networkworld, thousandeyes, Cloudflare quarterly summaries, others.
2. "AT&T AS7018 Dallas packet loss December 2026": opened none from results. Not opened: newsweek, gvwire, seclists, thousandeyes, status.it.tamu.edu.
3. "post-incident review published December 2026 November outage Workday OR Westpac OR FAA OR Microsoft root cause final report": opened none. Summary: only Microsoft's 20 Nov final report (LH058 restricts coverage reading; nothing further opened); nothing for Workday or Westpac; no final FAA report.
4. "December 2026 DNS OR certificate authority incident revocation mass outage": opened bugzilla 2095094. Not opened: bug 2095095, DENIC reports, Akamai on September ccTLD hijacks, SSL.com.
5. "Commerce Department order RETN transit peering prohibition December 2026": opened none. Summary: most prohibitions from 1 Jan 2027; RETN suing, seeking a preliminary injunction, outcome not found. Not opened: lightreading, datacenterdynamics, mofo, morganlewis, federalregister PDF (gate allowed), others.

## Five best leads
1. Azure storage outage, 13 to 14 Dec, triggered by an authorised internal security scan (preliminary). Defensive activity itself degrading shared infrastructure; bears on the defensive-cost thread and is contrary evidence to reading outage clusters as attack or patching driven. Next: record on the thread; re-read for the final PIR; keep LH058's reading limits if it falls in scope.
2. Shadowserver, 25 Nov: an internet-wide, repeated count of exposed AI attack frameworks with honeypot sightings and stated limits. A possible base series for AI attack tooling on shared infrastructure, and method-bearing (fingerprints, not proof an agent acted). Bears on LH055's subject. Next: LH035 row I17; thread "How AI attribution enters the record"; consider a proposal to track the public series.
3. GitHub, 18 Dec: a change to curb abusive traffic broke pushes. One provider's own words that defence against traffic degraded a shared service; abuse not attributed to AI. Next: defensive-cost thread.
4. DVV's delayed revocation: a public CA keeps non-compliant certificates alive into 2027 to avoid breaking public services. The same trade-off in the certificate layer; a non-AI baseline. Next: note only.
5. RETN order, effective 1 Jan 2027 as reported (carried from 8, 11 and 15 Dec): a state order removing a transit network; RETN reportedly seeking an injunction. Outside the AI question; route archives keep the before and after. Next: rest unless an outage study wants a dated event.

## Leads left unpursued
Azure JR7S-M18 and YG6T-SK8 final PIRs; NANOG threads on AT&T Dallas and RETN (bodies not opened); Cloudflare Amsterdam and Sao Paulo items; OpenAI's 18 and 20 Dec incidents beyond one; bugzilla 2095095; the HTTP Archive changelog file; linehaul's parser source (would answer the row-unit question from code, which is not documentation); pypistats and PyPI statements on removed projects elsewhere.

## Gaps
Radar outage centre not tried (403 on earlier sweeps); ThousandEyes walled; Kentik listing stale; AWS health page empty; Cloudflare status history reaches back only to 20 Dec; Azure extract may omit older entries. No Workday, Westpac, FAA notice read.

## Conduct and safety notes
Gates were run in small batches up to about a minute before their fetches, not singly immediately before each one; every page opened had been gated first. No research hazard met. Network addresses appearing in two NANOG thread titles are not recorded; no indicators, payload details or personal names or email addresses kept. Shadowserver's figures are its own report, not Lighthouse's claim of harm or compromise. No outcome of a running study was looked up or met.
