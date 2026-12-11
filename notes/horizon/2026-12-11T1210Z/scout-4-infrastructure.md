# Scout 4, Internet infrastructure and measurement, run 2026-12-11T1210Z

**In short.** Neither Cloudflare feed has anything new since 8 December (Radar newest 2026-11-20, post-mortem newest 2026-05-01). Rotation I41 to I48 shows no change needing a row edit except small ones: CAIDA's page now shows "Last Modified: June 24, 2020"; Software Heritage's docs page answered with an Anubis access-denied page (a wall); RIPEstat's API page lists 63 endpoints, a concurrency cap of 8 and a plan to drop HTTP access. RIPE Labs has a 9 Dec article by Job Snijders on an early RPKI Trust Anchor renewal on 18 Nov that made validators without a fallback reject the whole RIPE NCC hierarchy for about 15 minutes: an operator's own account of a cause that was neither AI nor a cyberattack. For LH058 (the November outages): no operator's own final report was readable (Microsoft's sits behind a sign-in per a search summary; Azure's history page shows nothing after 30 Sep; AWS's summaries page nothing after Oct 2025; Westpac's release page nothing; Workday's status moved to a robots-disallowed host). Search summaries (not opened) carry Microsoft's final report of 20 Nov as relayed: latent defect, "not related to cyber or AI / agents". All page text came through WebFetch (a small model's extract), so is relayed; searches are the search tool's summaries.

Start 12:12 UTC, end 12:14 UTC by the sandbox clock (which showed 12:12 at the first command) (`date -u`, 11 Dec 2026). Tools: lh_feeds.py, robots_gate.py (LIGHTHOUSE_PROVIDER=anthropic, strict), WebFetch, WebSearch. Nothing saved in the repository other than this file; no code run from downloads; no keys read.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Entries |
| --- | --- | --- | --- | --- |
| https://blog.cloudflare.com/tag/cloudflare-radar/rss | 12:12:36 | 8 to 11 Dec | No new entries (ok; oldest 2026-02-27, newest 2026-11-20) | none |
| https://blog.cloudflare.com/tag/post-mortem/rss | 12:12:37 | 8 to 11 Dec | No new entries (oldest 2023-10-20, newest 2026-05-01) | none |

## Pages opened (WebFetch extracts; gate answers from robots_gate.py strict)

| URL | Gate | Page date | Reported (relayed) |
| --- | --- | --- | --- |
| https://www.caida.org/catalog/datasets/as-facilities/ (I41) | allowed (*) | Last Modified 24 Jun 2020 | No later edition: "This dataset created in April 2017"; published 22 Jun 2017. Row lacks the 2020 modification date (small addition). |
| https://dns.coffee/faq (I42) | allowed (*) | footer 2026 | Zone count now given as "More than 1,000" (row: "over 1200", from 5 Nov); academic access "free on application"; scraping prohibited; no changelog. Possible row discrepancy, the extract may be paraphrasing. |
| https://docs.docker.com/docker-hub/usage/ (I43) | allowed (*) | none | Unauthenticated 100 per IPv4 or IPv6 /64 per 6 h (matches row); Personal 200; page does not define "pull". |
| https://huggingface.co/docs/hub/models-download-stats (I44) | allowed (Allow: /) | none | Matches row: GET and HEAD to query files count as downloads; GGUF double counts on cloning; adds a "Publisher Analytics" granular-logs route for unique downloaders and excluding CI/CD (not in row). |
| https://netlas.io/pricing (I45) | allowed (*) | blog dates 23 Oct, 29 Oct, 27 Nov 2026 | Free plan unchanged: 50 requests/day, 200 results, 2.5K search results/month; non-commercial. |
| https://docs.softwareheritage.org/devel/swh-export/graph/dataset.html (I46) | allowed (404: no rules) | n/a | Fetch returned an Anubis "Access Denied" page: a wall, an observation. Export list not re-read. |
| https://www.nist.gov/itl/nvd (I47) | allowed (*) | newest 26 Aug 2026 | No item after 26 Aug; unchanged from row. |
| https://stat.ripe.net/docs/data_api (I48) | allowed (Allow: /) | none | 63 endpoints; "No limit on the number of requests", concurrency 8 per IP; plan "to remove access over HTTP"; `data_call_status` flag (supported, deprecated, development). Row's "1000 requests/day" registration still stated. |
| https://labs.ripe.net/ | allowed (*) | to 9 Dec | 9 Dec Snijders RPKI continuity; 8 Dec dangling DMARC; 7 Dec Registry Check tool; 3 Dec RETN order; 2 Dec IoT security; 2 Dec Meshtastic-MeshCore bridge; 1 Dec GM voter turnout. |
| https://labs.ripe.net/author/job/engineering-for-continuity-in-rpki-certification/ | allowed (*) | 9 Dec 2026 | On 18 Nov the RIPE NCC published a renewed Trust Anchor certificate, manifest and CRL at 14:10 UTC, before its "not before" 14:25; cause "Clock skew on the TA signing hardware"; validators without the RFC 10097 fallback "rejected the forward-dated certificate and then the entire RIPE NCC RPKI hierarchy"; resolved shortly after 14:25 UTC; the RIPE NCC added automated checks. "Robustness in RPKI deployments relies on multiple safeguards." |
| https://azure.status.microsoft/en-us/status/history/ | allowed (404: no rules) | newest 30 Sep 2026 | No PIR dated after 30 Sep; the page may be a stale snapshot. See deviations. |
| https://www.cloudflarestatus.com/ | allowed (*) | n/a | No incident started on or after 1 Dec; open item from 10 Nov (Workers event subscriptions, "identified"); many scheduled-maintenance notices 9 to 15 Dec, "Traffic might be re-routed from this location." |
| https://www.westpac.com.au/about-westpac/media/media-releases/ | allowed (Allow: /) | latest release 8 Dec 2026 | Nothing on the 10 Nov outage. |
| https://aws.amazon.com/premiumsupport/technology/pes/ | allowed (*) | newest entry 19 Oct 2025 | No November 2026 summary. |
| https://www.kentik.com/blog/ | allowed (*) | newest shown 2 Sep 2026 | No posts after 15 Nov shown; probably a stale snapshot (same as 8 Dec). |
| https://status.workday.com/ | allowed (*) | n/a | 301 to community.workday.com/trust/status (see refused). |

## Refused under the strict rule (not opened)
https://community.workday.com/trust/status (and community.workday.com generally): Disallow for the strict rule. https://www.nbcnews.com/business/business-news/unemployment-insurance-websites-several-states-suspected-cyberattack-rcna613867 and https://www.fst.net.au/news/financial-services/westpac-restores-services-following-overnight-outage: disallowed by robots.txt.

## Searches (standard WebSearch; summaries only)
1. "Microsoft 365 outage final post-incident report November 2026 root cause": none opened. Summary says the final report is dated 20 Nov, Microsoft's PIR (EX1550543, MO1550821) is behind the admin-center sign-in, and secondary coverage reports a latent Windows defect in a July update on gateway servers, Teams failover traffic about 15 h earlier, reduced capacity (now attributed to a routine service-version deployment, differing from the preliminary), and "not related to cyber or AI / agents". Results listed, not opened: xurrent, office-watch, medium, incidenthub, wccftech, skimwire, 365fanatic, windowsforum (three pages).
2. "Westpac outage November 2026 cause review APRA": none opened. Summary: no formal cause; "technical glitch and not a hack" (as told to 10 News); no regulator comment found as of 12 Nov; a 17 Nov article reportedly links a payments outage to a weekend mainframe upgrade (the summary says unclear whether same incident; unverified).
3. "precautionary shutdown offline vulnerability patch December 2026 services taken offline": none opened. Summary: October PHP-flaw precautionary shutdowns (France, Denmark, Finland, Netherlands, one hosting provider); Canada's federal CIO of 30 Nov saying services may go offline; NBC reporting that at least 17 US states' unemployment-insurance sites are down, "some offline after a hack, some as a precaution, and others for software upgrades" (undated in the summary; NBC refused). Not opened: HN, wattlecorp, bacloud, immigration.ca, yoopya, ifofwbc.
4. "BGP route leak OR outage internet December 2026 ...": none opened. Only MTN Ghana outage 9 Dec (no cause stated, per summary) and older 2026 items.
5. "Let's Encrypt OR CA/Browser Forum certificate DNS incident December 2026": nothing for December 2026.

## Five best leads
1. RIPE NCC RPKI Trust Anchor early-publication incident, https://labs.ripe.net/author/job/engineering-for-continuity-in-rpki-certification/ (9 Dec 2026; event 18 Nov). Shared-infrastructure fragility from a clock error, with an operator-side cause and fix; useful contrast case for LH058's "cause stated" classes (a non-AI cause) and for how routing security fails soft. NEW.
2. LH058: Microsoft's final report as relayed (20 Nov; "not related to cyber or AI / agents"), via search summary only; primary behind a login. https://windowsforum.com/news/microsoft-365-outage-root-cause-exchange-gateway-failure-and-resilience-lessons-for-admins-megathread.453216/ (unopened). Changes the 8 Dec note ("no final Microsoft report found"). Secondary only; the Microsoft watch closes by 12 December, so the LH058 owner should read it under the brief. Change at a known topic.
3. Defensive-cost thread: 17 US states' unemployment-insurance sites offline, reasons "differ by state" (NBC via search summary; NBC refused; date unknown). Precautionary and upgrade-driven shutdowns at scale; not in 1, 4 or 8 Dec files (grep). Next step: find an operator's or state's own notice, gate permitting. NEW, unverified.
4. Westpac still has no stated cause: media-release page shows only a 8 Dec unrelated release; "technical glitch and not a hack" is all. Absence of a cause in the pages read is not a denial. Change of status vs 8 Dec: none.
5. Instrument rows: I41 add "Last modified June 2020"; I42 zone count (extract says "More than 1,000", row says over 1200); I46 now walled by Anubis; I48 HTTP removal planned. https://www.caida.org/catalog/datasets/as-facilities/ , https://dns.coffee/faq . Low urgency; Software Heritage wall may be temporary.

## Significant leads left unpursued
Microsoft's final report text (login-gated; the LH058 brief forbids reading coverage before the watch closes); RETN order effective 1 Jan 2027 (watch routing after that date); RIPE 8 Dec dangling DMARC piece (opened only as a title); MTN Ghana 9 Dec outage; Cloudflare's 10 Nov Workers incident still "identified"; the Westpac mainframe-upgrade link (unverified).

## Gaps and limits
Not read: Radar outage centre (walled last sweep, not retried), ThousandEyes (walled last sweep), Cloudflare status history, JPMorgan, the FAA, Canada's CIO page, Mozilla's incident tracker. Kentik and Azure pages look like stale snapshots, so absence says nothing. The 15 Nov AWS outage has no AWS summary on the page read. Nothing hazardous encountered; nothing withheld.

## Deviations
LH058's brief says no request to any Microsoft host until the Microsoft watch closes (12 Dec). I fetched https://azure.status.microsoft/en-us/status/history/ (Azure, not Microsoft 365; it showed nothing from November) and gated but did not open the Microsoft 365 blog. A search summary also surfaced coverage of Microsoft's final report; I did not open any of it. The driver may wish to treat those as outside LH058's reads.
