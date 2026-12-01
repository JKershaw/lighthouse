# Scout 4, Internet infrastructure and measurement, run 2026-12-01T1211Z

**In short.** Neither Cloudflare feed has anything new since 27 November (Radar newest 20 November, post-mortem newest 1 May 2026). Rotation I17 to I24 shows small changes: urlscan.io's about page now lists a March 2026 launch of Data Dumps and AI summaries and an October 2026 Labs programme, Shadowserver's page lists 151 report types and a VMware vCenter special report, and ClickPy's counter reads 1,114,598 packages. For LH058, no operator's own report or stated cause was found on any channel that could be read since 27 November. All quotations came through WebFetch (a small model's extract), so are as relayed.

Start 12:13 UTC, end about 12:20 UTC (`date -u`, 1 Dec 2026). Tools: lh_feeds.py, robots_gate.py (LIGHTHOUSE_PROVIDER=anthropic, strict), WebFetch, WebSearch (standard). Nothing saved, no code run, no keys read.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Entries |
| --- | --- | --- | --- | --- |
| https://blog.cloudflare.com/tag/cloudflare-radar/rss | 12:13:44 | 27 Nov to 1 Dec | No new entries (ok; oldest 2026-02-27, newest 2026-11-20, 0 skipped) | none |
| https://blog.cloudflare.com/tag/post-mortem/rss | 12:13:45 | 27 Nov to 1 Dec | No new entries (newest 2026-05-01) | none |

## Pages opened (all fetched by WebFetch, 12:14 to 12:19 UTC; status = fetch outcome)

| URL | Gate | Status | Page date | Reported by the page |
| --- | --- | --- | --- | --- |
| https://www.shadowserver.org/what-we-do/network-reporting/ (I17) | allowed, keep body | ok | footer 2026 | "more than 10000 vetted subscribers"; "Our 151 Report Types"; 135 governments; special reports listed incl. VMware vCenter CVE-2026-59310 victims, FortiBleed Additional Dataset, Tycoon 2FA Domains; page doesn't date additions. Subscriber figure unchanged from 2 Nov read. |
| https://urlscan.io/about/ (I18) | allowed | ok | latest entry October 2026 | "3M user-submitted scans per day" (unchanged); timeline now includes March 2026 "Data Dumps, AI summaries, and the Malicious Lookup API" and October 2026 urlscan Labs early access. Change versus 2 and 6 Nov reads not checked entry by entry. |
| https://httparchive.org/faq (I19) | allowed | ok | none | URL list fed to WebPageTest "on the 2nd Tuesday of each month"; refers to a changelog.json for test-environment changes. No change seen. |
| https://w3techs.com/technologies (I20) | allowed, keep NO body (training/archiving reserve) | ok | copyright 2009-2026 | "well over 20 million sites"; "updated daily"; 26 categories, none AI-related. No change. Read for facts only, nothing kept. |
| https://commoncrawl.org/faq (I21) | allowed | ok | CCBot ranges "as of 2026-08-11" | Latest crawl is on a separate page not read; no change. |
| https://docs.pypi.org/api/bigquery/ (I22) | allowed | ok | no date | Tables file_downloads and distribution_metadata; CC BY 4.0; download table fed by Linehaul. No change. |
| https://pypistats.org/about (I23) | allowed (robots 404) | ok | no date | "PyPI Stats retains data for 180 days"; PSF now hosts it. No change. |
| https://clickpy.clickhouse.com/ (I24) | allowed | ok | "updated daily" | 1,114,598 packages, "over 3.81 trillion downloads" (3.68 trillion and 1,092,462 on 6 Nov). Growth only. |
| https://aws.amazon.com/premiumsupport/technology/pes/ | allowed | ok | newest 19 Oct 2025 | No summary for 15 Nov 2026 or IAM Identity Center. |
| https://www.jpmorganchase.com/newsroom | allowed | ok | nothing dated Nov 2026 | No statement on an outage or software bug. |
| https://status.workday.com/ | allowed | 301 to community.workday.com/trust/status | | Redirect target refused under the strict rule ("Disallow: /" for `*`), not fetched. |
| https://www.nsa.gov/Press-Room/ | allowed (robots 403) | HTTP 403 on fetch | | A wall; observation only, not worked around. |
| https://www.faa.gov/newsroom | allowed (robots 403) | HTTP 403 on fetch | | A wall. |
| https://www.apple.com/support/systemstatus/ | allowed | ok | | Extract held only navigation; no incident history rendered, so no cause. |
| https://azure.status.microsoft/en-us/status/history/ | allowed (robots 404) | ok | newest 30 Sep 2026 | No November 2026 post incident review (this is Azure, not Microsoft 365). |
| https://status.ripe.net/incidents/3x6220wbs9cv | allowed | ok | 23 to 25 Nov **2025** | RIS collector rrc15 lost BGP data; a year old (a search snippet had implied 2026). Not a current event. |

United's newsroom (https://www.united.com/en/us/newsroom): gate refused (robots.txt unreachable), not fetched. TechPowerUp's 354904 page: gate refused, not fetched.

## Searches

1. "November 2026 outage post-incident report root cause AWS IAM Identity Center OR Workday OR JPMorgan OR Apple OR United December 2026": opened none. Results (secondary): TechRepublic timeline (seen in an earlier sweep), fourweekmba "9 Failures, 7 Causes" and "6 US Disruptions in 6 Days" (the first seen before; the second not in earlier files), The Register 16 Nov on Microsoft's July-fix defect, TechPowerUp "Microsoft explains last week's 365 outage" (gate refused), ABC stations, ThousandEyes pages, an ITPro piece on a GitHub outage blamed on a misconfigured policy (date unknown, not opened). Relayed summary: Workday spokesperson said not a cyber incident, two data centres, restored by 11 a.m. EST on 14 November; no final root cause for all six per one tracker.
2. "BGP routing incident OR DNS outage OR certificate incident late November 2026 Cloudflare Radar Kentik ThousandEyes": opened only the RIPE status page (above). Not opened: NANOG seclists 2026/Nov/42 (seen earlier), isdown.app Cloudflare 1.1.1.1 Canada incident (13 Nov 2026 per snippet), Link11 disruption 16 Nov, a NANOG thread on BGP changes in Ethiopia on 10 Nov 2026. No late-November routing or certificate event found.

## Five best leads

1. LH058 gap persists: AWS (O4), JPMorgan (O5) and Workday (O2) own channels show no final report or cause; Workday's trust page is refused under the strict rule and the FAA and NSA pages return 403, so those operators can only be read through press or by a one-off, targeted read. https://aws.amazon.com/premiumsupport/technology/pes/ . Touches LH058; the weekly read of 1 December is the next check, not time-critical.
2. Workday spokesperson's stated scope (two data centres, not cyber, restored 14 Nov) in a search summary only; primary statement not located. Candidate for a gated one-off read. LH058 O2.
3. The Register, 16 November: https://www.theregister.com/2026/11/16/microsoft-blames-monster-email-outage-on-software-defect-introduced-in-july-fix/5310026 (not opened, not in earlier sweep files): a press account of Microsoft's preliminary report, useful to cross-check LH058 O1 and the Microsoft watch. Not time-sensitive.
4. urlscan.io about page now lists "Data Dumps" (March 2026) and "AI summaries": if Data Dumps are bulk scan archives, a possible new public dataset for scan-side views of AI-linked phishing or agent infrastructure; not opened beyond the timeline. https://urlscan.io/about/ . Touches ai-cost-and-spread (instruments); low urgency.
5. Shadowserver's page lists a VMware vCenter CVE-2026-59310 exploitation special report and 151 report types: an exposure-and-victim view for new flaws, relevant beside LH057-style attacker-side counts; reports are for vetted subscribers, so public use is limited. https://www.shadowserver.org/what-we-do/network-reporting/ . Not time-sensitive.

## Gaps

Microsoft 365's own final report (due about 20 November) not located on a Microsoft channel; Apple's page showed no history; United refused by the gate; FAA and NSA walled (403); Workday refused. Radar outage centre, Kentik, ThousandEyes and RIPE Labs not read directly. I17 to I24 compared only by memory of earlier extracts and the I-table, not row by row. Nothing withheld under the research safety assessment.
