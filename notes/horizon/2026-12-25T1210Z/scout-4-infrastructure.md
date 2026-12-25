# Scout 4, Internet infrastructure and measurement, run 2026-12-25T1210Z

**In short.** Operators are taking services down or restricting them over the holidays as protection, in their own words; Basel-Stadt names AI agents, while the ASIC and PMDA pages do not mention AI. Azure's two 13 to 14 December reports are no longer marked preliminary, and the storage one still names an authorised internal security scan as the trigger. deps.dev says it stopped computing new dependency graphs and dependents from 14 December (row I29). The RETN prohibition carried from earlier sweeps as due on 1 January 2027 is reported vacated on 17 December. No newer Shadowserver framework post was listed; no field report of an AI system sustaining or spreading itself was met, which says nothing about absence.

Start 12:12:10 UTC, end of reading 12:15:12 UTC (`date -u`, 25 Dec); writing followed. Tools: lh_feeds.py, robots_gate.py (provider anthropic, strict), curl as `Lighthouse-research` with local text extraction, standard WebSearch. Quotations are page text (no WebFetch). Anthropic makes the model this scout runs on; OpenAI competes with it.

## Direct publication checks

| Endpoint | UTC read | Interval | Result |
| --- | --- | --- | --- |
| https://blog.cloudflare.com/tag/cloudflare-radar/rss | 12:12:20 | 22 to 25 Dec | none (newest 16 Dec) |
| https://blog.cloudflare.com/tag/post-mortem/rss | 12:12:20 | same | none (newest 1 May) |
| https://blog.cloudflare.com/rss | 12:12:20 | same | new: "Defending against AI-powered cyber attacks" (22 Dec, opened), Autonomous WAF and UDP flood protection (22 Dec), one on model serving (23 Dec) |
| https://www.githubstatus.com/history.rss | 12:12:21 | same | one (22 Dec, opened) |
| https://status.openai.com/feed.rss ; https://status.claude.com/history.rss | 12:12:21 | same | none |
| https://www.cloudflarestatus.com/history.rss | 12:12:22 | 22 to 25 Dec only | maintenance and several resolved incidents; four opened |
| https://labs.ripe.net/feed.xml ; https://letsencrypt.org/feed.xml | 12:12:22 | same | none |
| https://blog.apnic.net/feed/ | 12:12:23 | same | four; no incident |
| https://blog.packagist.com/rss/ | 12:13 | from 1 Nov | five (12 Nov to 17 Dec) |
| https://osv.dev/blog/index.xml | 12:13 | from 1 Nov | none (newest 11 Aug) |
| https://github.blog/changelog/feed/ | 12:13 | covers 18 to 24 Dec only | no title matched a rate, access or traffic filter; gap before 18 Dec |
| https://blog.deps.dev/index.xml | 12:13 | | gap: 404 (index page read instead) |
| https://lwn.net/headlines/rss | 12:14 | | refused under the strict rule (ClaudeBot) |

Not tried: Radar outage centre, ThousandEyes, Kentik, AWS and Google status pages.

## Pages opened (gate answered allowed for each, immediately before the fetch; all 200 unless noted)

| URL | UTC | Page date | What it says (attributed) |
| --- | --- | --- | --- |
| https://azure.status.microsoft/en-us/status/history/ | 12:12 | 13 and 14 Dec | Microsoft, PIR YG6T-SK8, now headed "Post Incident Review": impact 13 Dec 17:20 to 14 Dec 11:55 UTC (more than 99.9% of data access back by 04:30); "the defect was triggered by one of our internal, authorized security scans"; the scan was "not subject to the same ‘safe deployment practices’"; safeguards since extended to all scans; "no evidence of malicious activity". PIR JR7S-M18 (DNS): a software regression plus retry surge; no defensive action named. No AI in either. Older, on the same page: PIR 7Q30-010 (30 Sep), resumed "operating system and security updates" overwhelmed a control plane. |
| https://www.asic.gov.au/about-asic/news-centre/news-items/asic-statement-temporary-changes-to-asic-online-services | 12:14 | modified 24 Dec | ASIC: registers and portals suspended 23 Dec 17:00 to 4 Jan 09:00, "precautionary measures to reduce its attack surface, exposure to cyber threats", on Australian Signals Directorate and Government advice. No AI. |
| https://www.pmda.go.jp/about-pmda/news-release/0110.html | 12:14 | 21 Dec, added to 25 Dec | Japan's PMDA: business systems stopped 28 Dec to 4 Jan as a preventive measure (予防的な措置), because response capacity is limited over New Year and attacks may increase. No AI on the page. |
| https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein | 12:14 | 22 Dec | Basel-Stadt government: foreign access to public online services blocked 22 Dec to 4 Jan; heading "Präventive Massnahme gegen KI-gestützte Cyberangriffe"; expects attacks "durch KI-Agenten" to intensify. A forecast, not a report of one. |
| https://www.bs.ch/news/2026-intercapi-offline-vom-24-dezember-2026-bis-11-januar-2027 | 12:14 | | Basel land registry interface off the internet 24 Dec to 11 Jan, precautionary, "gehäufter Cyberangriffe". |
| https://retn.net/news-events/Federal-court-vacates-decision-on-RETN (body not kept: page refused to an archiving crawler) | 12:14 | 18 Dec by its "yesterday" | RETN (the party): on 17 December a District of Columbia federal court "ordered the Final Determination vacated effective immediately", by agreement with Commerce. |
| https://w.media/retn-granted-reprieve-after-court-vacates-bis-determination/ ; https://runtimewire.com/article/retn-says-government-agreed-to-work-toward-removing-its-services-from-fcc | 12:13 | 22 and 21 Dec | Both rest on RETN's statement (one source family); w.media: remanded to Commerce; RuntimeWire did not obtain the order. |
| https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/ | 12:12 | 22 Dec | Cloudflare (sells defences): attackers using "agentic offensive frameworks"; its incident response team saw "a 3,000% increase in incident response calls since December 1" (no base given in what was read). Headline only. |
| https://www.githubstatus.com/incidents/m2td10j57zfm | 12:12 | 22 Dec | Missing code-scanning runs; a change rolled back. Not protective as stated. |
| https://www.cloudflarestatus.com/incidents/h3h17rt2ph5g , /dhbos9v47xo3 , /hbkppuwxmyjw , /hv3mif375if3 | 12:12 | 23 to 24 Dec | Four incidents resolved; no cause seen. |
| https://www.shadowserver.org/news-insights/ and /news/nemesiis-cve-2026-142748-nearly-2-weeks-on-a-look-back-at-the-data/ | 12:12, 12:14 | 23 Dec | Newest framework post is still 25 Nov. The 23 Dec post is about one web flaw; a search of its text for "AI" and "agentic" found nothing. Dashboard not tried. |
| lists.nanog.org [list address withheld; the "latest" view of the NANOG list] (body deleted) | 12:14 | to 24 Dec | Thread titles only: a 24 Dec and a 22 Dec post on AT&T loss (SF Bay Area; Dallas toward Fastly/GitHub), a "RETN (AS9002)" thread (22 Dec). Bodies not opened; no cause known. |
| https://blog.deps.dev/ | 12:14 | 4 Dec | Google's deps.dev team: from 14 December it "will stop generating new dependency graphs and dependent information for newly published versions across npm, Cargo, Maven and PyPI"; existing ones served on the API until 20 May 2027 and kept in BigQuery; direct requirements continue. |
| https://blog.packagist.com/transparency-log-first-stage-of-organizations/ , /artifact-integrity-for-packagist-and-composer/ , /packagist-org-now-imports-security-advisories-directly-from-github-repositories/ | 12:13 | 24 Nov, 12 Nov, 10 Dec | Packagist: public transparency log; plans to store artifacts itself (today "hosts metadata only"); advisories imported from GitHub repositories. |

## Rotation I25 to I32

Extracted text of the npm, nodejs.org, Packagist statistics, GH Archive, deps.dev FAQ, cvelistV5 README and OSV FAQ pages showed **no difference** from the 6 November raw reads (the diff printed nothing). Exceptions and candidates:

- **I29 deps.dev, candidate (large).** "What it measures" and limits: no new graphs or dependents for versions published from 14 Dec (quote above); "what it measures" holds only for earlier versions. The FAQ and docs front page (modified 15 Dec) showed no matching sentence about this. Lighthouse studies have used deps.dev dependents as sampling frames (LH002, LH040 and others): a later version's frame cannot be drawn that way.
- **I30 KEV, candidate (access).** https://www.cisa.gov/known-exploited-vulnerabilities-catalog answered 200 to the research client today (403 twice on 6 Nov), so the row can rest on a raw read; it shows "CSV JSON Print View", "JSON Schema (updated 09-02-2026)". The row's other URL now 301s to .../known-exploited-vulnerabilities-catalog/reducing-significant-risk-known-exploited-vulnerabilities, which states the three criteria and says "Events that do not constitute as active exploitation" include scanning, research and proof of concept (matches the row). It also counts attempted exploitation (including on a honeypot), which the row does not state; not known to be new.
- **I27 Packagist, candidate (limits, minor).** Statistics page text unchanged; the 12 Nov post plans stored artifacts, which would later change what Composer fetches from where. A transparency log is a new public source.
- I25, I26, I28, I31, I32: no change seen. GH Archive's upstream (GitHub Events API) changes were not traced beyond a search that found none.

## Refused or walled
- https://bleepingcomputer.com/news/security/australian-agencies-pause-online-services-over-holidays-to-thwart-hackers : refused under the strict rule (ClaudeBot). Not fetched.
- https://lwn.net/headlines/rss : refused under the strict rule.

## Searches (standard; summaries are leads only)
GitHub rate limits and Events API; December sign-in walls; outages or BGP leaks 23 to 24 Dec; registry or CA limits on AI crawlers: nothing new dated in the interval, nothing opened. Services taken offline as precaution, then ASIC, PMDA and Basel on their own domains, and the RETN court case: opened the pages above. Not opened: press items on AARP, American Bar Association, Ivanti, US unemployment portals, Western Australia dental logins; law-firm notes on RETN; Eclipse's post on Open VSX rate limiting.

## Five best leads
1. **Holiday defensive shutdowns, operators' own words** (ASIC, PMDA, Basel-Stadt; URLs above). New to sweep logs as searched (no ASIC or PMDA hit; Basel appears in older logs for other items). Why: defence against expected attack is itself removing public services. Contrary: two of three name no AI; all are precautions, not observed attacks; holiday low staffing is a motive (PMDA). Next: defensive-cost thread (L-0335); a dated list of operator statements with reason as worded and planned end, re-read after 4 to 11 January for restoration.
2. **deps.dev stops new dependency graphs** (https://blog.deps.dev/). New. Why: an instrument for seeing how a poisoned package reaches dependents loses its forward view. Contrary: the operator says precomputed graphs did not reflect real installs; direct requirements continue; BigQuery keeps history. Next: LH035 row I29; check any open LH frame before 20 May 2027.
3. **Azure PIRs final** (history page). Changed from 22 Dec: scan trigger confirmed, safeguards extended to all scans. Why: protective work degrading shared infrastructure. Contrary: the root is a latent defect; no attack or AI involved. Next: update the thread; no further re-read needed.
4. **RETN determination reported vacated** (retn.net). Contrary to 8, 11, 15 and 22 Dec logs. Outside the AI question. Contrary: only the party's account read; remanded, so Commerce may act again. Next: drop the 1 January date; rest.
5. **Cloudflare's 22 Dec account of agentic attack campaigns.** New to these logs (no "3,000%" hit). Why: a vendor's claim of a December surge, with rate limits as a partial brake. Contrary: seller of the remedy; a count of calls with no base; nothing about self-spreading. Next: hand to scout 1 or 2's thread on how AI attribution enters the record.

## Unpursued, gaps, conduct
Unpursued: primary statements from AARP, the American Bar Association and Canada; NANOG thread bodies; Ivanti; Open VSX; npm, nodejs.org and OSV news beyond their documentation; cause of the AT&T loss.

Conduct: the gate ran once before each fetch (in loops, one gate then one fetch). Slips: (a) the RETN page body was written to the scratchpad although the gate said not to keep it; deleted about half a minute later. (b) Text filtering of the KEV catalogue page printed a few newest listing entries on screen; none is recorded here and no watched CVE was looked up. (c) A first NANOG body was also held in scratch and deleted. Nothing but this file written in the repository. No indicators, network addresses, attack steps, personal account names or email addresses recorded. Figures are their publishers' own, not Lighthouse's claims.
