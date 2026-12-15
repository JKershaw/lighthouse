# Scout 4, Internet infrastructure and measurement, run 2026-12-15T1210Z

**In short.** Neither Cloudflare feed has an entry since 11 Dec (Radar newest 2026-11-20; post-mortem newest 2026-05-01). Rotation I01 to I08: one row-change candidate (I03 Epoch now lists 101 AI data centres, updated 14 Dec; row says 96 and "Updated Nov. 5"), two instruments not readable under the strict gate (I05 RouteViews: robots.txt unreachable; I07 PCH: Disallow: /), the rest unchanged. New operator-side material: RIPE Labs 14 Dec essay (a network-planning game, not an incident); Internet Archive's 15 Sep note on Wayback 429 protections (closing-web). For LH058: no Workday, Westpac or AWS final report is readable; Microsoft's 20 Nov final report is described by many secondary sources (read as search summaries and one article, all after the Microsoft watch's close on 12 Dec); a Security Boulevard roundup (Nov 2026) lists operators' stated causes for six November outages, all preliminary. All page text came through WebFetch (a small model's extract); search items are the search tool's summaries.

Start 12:12 UTC, end 12:14 UTC by `date -u` (15 Dec 2026). Tools: lh_feeds.py, robots_gate.py (LIGHTHOUSE_PROVIDER=anthropic, strict), WebFetch, WebSearch. Nothing saved other than this file; no code run from downloads; no keys read.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Entries |
| --- | --- | --- | --- | --- |
| https://blog.cloudflare.com/tag/cloudflare-radar/rss | 12:12:26 | 11 to 15 Dec | ok; oldest 2026-02-27, newest 2026-11-20 | none new |
| https://blog.cloudflare.com/tag/post-mortem/rss | 12:12:27 | 11 to 15 Dec | ok; oldest 2023-10-20, newest 2026-05-01 | none new |
| https://blog.cloudflare.com/tag/cloudflare-radar/ (fallback page) | ~12:13 | to 15 Dec | newest post 20 Nov 2026 "nginx2root: Five new nginx vulnerabilities..." then 3 Nov "Zero Wire" hub, 27 Oct "What took the Internet offline in Q3 2026" | nothing after 20 Nov |

## Pages opened (all gates run first, strict; WebFetch extracts)

| URL | Gate | Page date | Reported (relayed) |
| --- | --- | --- | --- |
| https://docs.peeringdb.com/faq/ (I01) | allowed (404: no rules) | none | Matches row: MFA required "since mid-2025", API key needed. New to row: release 2.18.0 added a "Never via route servers" flag (`info_never_via_route_servers`), an IXP hint; a `?since=` update filter. Licence still not stated. No row change needed beyond optional note. |
| https://www2.telegeography.com/submarine-cable-faqs-frequently-asked-questions (I02) | allowed (*) | copyright 2026 | "more than 600 active and planned submarine cables"; "over 1.5 million kilometers" "as of early 2026"; fault dashboard covers publicly disclosed faults since 2017; cable faults about 200 per year (ICPC). Row consistent. |
| https://epoch.ai/data/data-centers (I03) | allowed (*) | "Updated December 14, 2026" | 101 AI data centres (row: 96); CC BY 4.0; page lists a "Data updates" section at /data/ai-data-centers/updates (not opened). ROW CHANGE: count and update date. |
| https://imp.cablelabs.com/ (I04) | allowed (*) | none | Still Jan 2018 to Dec 2024; four ISPs, >75% of US population (per an FCC document the page cites); peak utilisation 28 to 35 percent since mid-2021. No change. |
| https://ris.ripe.net/docs/route-collectors/ (I06) | allowed (404: no rules) | last updated 13 Oct 2026 | 23 active collectors and 3 historic; RRC17 in neither table. No change since row read. |
| https://www.caida.org/catalog/datasets/as-relationships/ (I08) | allowed (*) | published 6 Nov 2013; last modified 27 Apr 2020 | monthly files; serial-1 1998 to present; serial-2 from Oct 2015; request form and AUA. Row consistent (the row's "published 6 N..." matches); add last-modified 2020 if not there. |
| https://labs.ripe.net/ | allowed (*) | to 14 Dec | 14 Dec Sünnetci, "Internet Operator: Network Planning as Strategy Game" (a game built on planning decisions; not opened beyond the listing, gate allowed); nothing else after 9 Dec RPKI piece. |
| https://www.cloudflarestatus.com/ | allowed (Allow: /) | n/a | No unplanned incident since 1 Dec; the 10 Nov Workers/Queues event-subscription item still "Identified" (5 weeks); many scheduled maintenances 14 Dec to 27 Jan 2027 (Astana, Izmir, Brazil cities, Newark, Frankfurt, Amsterdam, Ashburn, etc.). |
| https://aws.amazon.com/premiumsupport/technology/pes/ | allowed (*) | newest 19 Oct 2025 | No November 2026 summary. |
| https://www.kentik.com/blog/ | allowed (*) | newest 2 Sep 2026 ("Latest BGP Hijack Targets Hosting Software Vendor") | Likely stale snapshot (same as 8 and 11 Dec); 23 Jul "China Rolls out the ROAs" listed. |
| https://blog.archive.org/2026/09/15/an-update-on-wayback-machine-access/ | allowed (*) | 15 Sep 2026 | Internet Archive "put protections in place against heavy automated traffic", citing "waves of high-volume automated traffic"; rewrote the 429 message; commenters report blocks on VPN/Tor; a 20 Sep comment says logging in avoids the 429 (not confirmed by the post). |
| https://securityboulevard.com/2026/11/six-outages-in-six-days-what-each-organization-said-broke/ | allowed (*) | Nov 2026 (day not shown) | See LH058 below. |

## Refused or walled
- https://www.routeviews.org/routeviews/ (I05): gate refused, "robots.txt unreachable; not fetched in this run". Refused under the strict rule; not opened.
- https://downloads.pch.net/BGP_Routing_Data (I07): "Disallow: /" for `*`. Refused under the strict rule; not opened. (Row I07 was read 2 Nov by a one-off route; recurring reads of PCH are not possible.)
- https://radar.cloudflare.com/outage-center: gate allowed; WebFetch got HTTP 403 Forbidden. A wall; observation only, not retried.
- Not opened (gate not run): ThousandEyes, JPMorgan, FAA.

## Searches (standard WebSearch; summaries)
1. "post-incident report November 2026 outage root cause final report Workday OR Westpac OR AWS": opened none of the results; opened separately the Security Boulevard roundup (gated). Summary: Microsoft's final report dated 20 Nov (latent defect from a July gateway fix; Teams failover; about 14% of gateway capacity out; one source says missing capacity was routine maintenance, single-source). No Workday, Westpac or AWS final report in results. Results NOT opened: windowscentral, buttondown (pvo), fourweekmba (three), wccftech, neoteo, expertinsights, geekwire, computerworld, abc7ny/abc7news/abc11, pagerly.
2. "internet outage routing incident December 2026": none opened. Nothing confirmed for December 2026. Not opened: thousandeyes (several), Cloudflare Q3/Q4 2025 summaries, nanog thread (AT&T/Lumen ATL interconnection disruption, undated), manageengine, internetsociety pulse, androidexperto.
3. "free public access removed login required AI crawlers December 2026 archive API": opened only the Internet Archive blog. Not opened: Nieman Lab (Jan 2026, publishers limiting Archive access), Engadget, EFF (Mar and Jun 2026), The Week, Techdirt, dev.to (claims 241 publishers block the Archive; secondary), nordicapis, others.

## LH058 (November outages): prior knowledge read
I read, as relayed by WebFetch from Security Boulevard (Nov 2026, citing others), and as search summaries; none is an operator's own final report except as reported: Microsoft 365 (12 to 13 Nov): final report due or dated 20 Nov per search summaries; preliminary cause a latent defect in a July gateway fix. FAA ground stop (13 Nov): contractor copper-to-fiber upgrade, a router flooded the network; HPE said the device worked as configured; FAA root-cause analysis running (as reported). Workday (13 to 14 Nov): notice said "tenanted services within the DR Site unexpectedly connected to Production databases" during a maintenance check; no explanation of why. JPMorgan (16 Nov): "a software bug in an on-premise hardware system", "not cyber-related" (AP via OPB). United (16 Nov): no cause stated. Apple (17 Nov): "an internal update" (Engadget). The article names no AI cause. Westpac and AWS: no operator report found. For LH058 treat all of this as prior knowledge read on 15 Dec, after its Microsoft watch closed (12 Dec). No operator's own final report newly readable.

## Five best leads
1. LH058 prior knowledge: Security Boulevard roundup, https://securityboulevard.com/2026/11/six-outages-in-six-days-what-each-organization-said-broke/ (Nov 2026). Gives each operator's stated cause class (update, maintenance, bug, DR/production connection); none names AI. Next: LH058 owner to note as read and look for primary notices (Workday trust notice, FAA, JPMorgan) under the gate.
2. Closing web: Internet Archive anti-automation protections, https://blog.archive.org/2026/09/15/an-update-on-wayback-machine-access/ (15 Sep 2026), plus publisher blocks (Nieman Lab Jan 2026, unopened). A shared archive adding walls for automated readers. Next: proposal or note in an existing closing-web thread; check whether a 429 wall affects Lighthouse's own Wayback reads.
3. Instrument rows: I03 Epoch now 101 centres, updated 14 Dec (https://epoch.ai/data/data-centers); I05 and I07 not readable under the strict gate on a recurring basis (RouteViews robots.txt unreachable; PCH Disallow). Next: row edit and a note in LH035 owner's queue; rest.
4. RPKI continuity (carry-over, 9 Dec; https://labs.ripe.net/author/job/engineering-for-continuity-in-rpki-certification/): clock skew early publication, validators without fallback rejected the RIPE NCC hierarchy. Rest unless a thread on infrastructure fragility from non-AI causes exists.
5. Cloudflare 10 Nov Workers/Queues event-subscription item still "Identified" after 5 weeks (https://www.cloudflarestatus.com/). Weak lead; rest.

## Significant leads left unpursued
Epoch's data-updates page; Nieman Lab and EFF items on archive blocking; the ThousandEyes outage pages and NANOG AT&T/Lumen ATL thread (undated, gate not run); RETN order effective 1 Jan 2027; Radar outage centre (403 again).

## Gaps
Radar outage centre walled; ThousandEyes, Kentik (looks stale), Azure history, JPMorgan, FAA, Workday trust pages not read this sweep. No December routing incident found; absence means nothing.

## Safety notes
Nothing hazardous encountered; nothing withheld. No email addresses kept (a Wayback contact address in the source was not recorded). No claim of present harm or compromise is made.
