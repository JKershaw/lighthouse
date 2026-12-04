# Scout 4, Internet infrastructure and measurement, run 2026-12-04T1211Z

**In short.** Neither Cloudflare feed has anything new since 1 December (Radar newest 20 November, post-mortem newest 1 May 2026). Rotation I25 to I32 shows only ordinary change: Packagist's totals have grown, CISA's catalogue page now reports 1,811 results with the newest entry added 3 December, and the npm, nodejs.org, GH Archive, deps.dev, cvelistV5 and OSV pages state nothing new. For LH058, no operator's own report or stated cause was found since 1 December; search results add secondary leads (Westpac, a Workday "backup test" account) not in earlier sweep files. All quotations came through WebFetch (a small model's extract), so are as relayed.

Start 12:12 UTC, end about 12:25 UTC (`date -u`, 4 Dec 2026). Tools: lh_feeds.py, robots_gate.py (LIGHTHOUSE_PROVIDER=anthropic, strict), WebFetch, WebSearch (standard). Nothing saved, no code run, no keys read.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Entries |
| --- | --- | --- | --- | --- |
| https://blog.cloudflare.com/tag/cloudflare-radar/rss | 12:12:38 | 1 to 4 Dec | No new entries (ok; oldest 2026-02-27, newest 2026-11-20) | none |
| https://blog.cloudflare.com/tag/post-mortem/rss | 12:12:38 | 1 to 4 Dec | No new entries (oldest 2023-10-20, newest 2026-05-01) | none |

## Pages opened (WebFetch, 12:12 to 12:20 UTC; all fetches returned content)

| URL | Gate | Page date | Reported by the page |
| --- | --- | --- | --- |
| https://raw.githubusercontent.com/npm/registry/main/docs/download-counts.md (I25) | allowed (robots 404) | none | Per-version counts "only available for the previous 7 days"; bulk limit 128 packages and 365 days; "Scoped* packages are not yet supported in bulk queries"; no changelog. No change. |
| https://nodejs.org/metrics/ (I26) | allowed | none | Logs "starting on the 14th of May 2014 to the current day"; current day's file "is not final"; "For 'current' metrics go here" links a storage.googleapis.com summaries index (not opened). No change. |
| https://packagist.org/statistics (I27) | allowed | none | 485,992 packages, 6,181,486 versions, 220,423,875,428 installs since 2012-04-13 (479,199 / 6,040,573 / 211,475,236,112 on 6 Nov). Growth only. |
| https://www.gharchive.org/ (I28) | allowed | none | Archives from 2/12/2011; BigQuery "automatically updated every hour"; daily email reports "moved to Changelog Nightly"; listed on the Snowflake Marketplace. The last two are not in the I28 row as extracted on 2 Nov (not checked whether they were there but unrecorded). |
| https://docs.deps.dev/faq/ (I29) | allowed | none | Seven ecosystems (Cargo, Go, Maven, npm, NuGet, PyPI, RubyGems); "up to date to within an hour or so". No change. |
| https://www.cisa.gov/known-exploited-vulnerabilities-catalog (I30) | allowed (robots 403: no rules) | newest entry 2026-12-03 | "Showing 1 to 20 of 1811 results" (1,766 on 2 Nov); newest Acronis Backup CVE-2026-87887 added 2026-12-03, then Rejetto HFS and TYPO3 CMS (CVE-2026-125160) 2026-11-30, Drupal Core CVE-2026-136716 and two GeoServer entries 2026-11-27. Ransomware use "Unknown" throughout. The 27 Nov Drupal and 30 Nov TYPO3 entries sit beside the PHP-based software the PHP watches (LH031) follow; not checked against the PHP advisory. |
| https://raw.githubusercontent.com/CVEProject/cvelistV5/main/README.md (I31) | allowed (robots 404) | newest note 2026-02-17 | Refresh "about every 7 minutes"; deltaLog 30 days; notes list 29 Oct 2025 PURL support (schema 5.2.0). No change. |
| https://google.github.io/osv.dev/faq (I32) | allowed (robots 404) | none | "no more than 15 minutes stale, 99.5% of the time"; orphaned-record handling tracked in issues 2101 and 2294. No change. |
| https://aws.amazon.com/premiumsupport/technology/pes/ | allowed | newest 19 Oct 2025 | No summary for 15 Nov 2026 or IAM Identity Center. Unchanged since 1 Dec. |

Refused under the strict rule (not opened): https://www.theregister.com/2026/11/16/microsoft-blames-monster-email-outage-on-software-defect-introduced-in-july-fix/5310026 (robots Disallow: / for ClaudeBot).

## Searches

1. "outage root cause post-incident report published December 2026": opened none. No December 2026 report found. Results (summariser text, not opened): windowscentral.com and geekwire.com pieces on Microsoft's Outlook defect and "thundering herds" (not in earlier sweep files), networkworld and computerworld Microsoft pieces, a tracking spreadsheet entry on Westpac (outage from 10 Nov, "Technical glitch and not a hack", full report pending per the summariser), ITPro GitHub piece (seen 1 Dec, date unknown), Piano RCA PDF dated Dec 2025 (not relevant).
2. "Workday OR JPMorgan OR AWS November 2026 outage cause explained": opened none. Results: techrepublic timeline and fourweekmba (seen before), guptadeepak outage atlas and outage-week page (seen in earlier sweeps), fourweekmba "Workday Outage: Backup Test Fault Hits a $27M-a-Day Service" (new; secondary), bgov JPMorgan item. Relayed: Workday data "in an inconsistent state", linked by one outlet to a disaster recovery or backup test; JPMorgan "technical issue"; AWS recovered without a definitive root cause in its update; no source ties the incidents to a shared cause.

## Five best leads

1. Westpac outage from 10 November 2026: a tracker lists "Technical glitch and not a hack", full post-incident report pending. Primary statement not located; a candidate operator for LH058 if it is in scope (it is not in the earlier sweep files). Search result only: no primary URL; look for Westpac's own notice.
2. Workday's stated cause: https://fourweekmba.com/ai-workday-outage-backup-test-fault-hits-a-27m-a-day-service/ (not opened, not in earlier sweeps) relays a backup or disaster-recovery test fault. Secondary; a primary Workday statement is still unread (its trust page is refused under the strict rule). Touches LH058 O2; worth a one-off targeted read.
3. Microsoft Outlook final report: windowscentral.com and geekwire.com (https://www.geekwire.com/2026/what-went-wrong-with-outlook-microsoft-blames-thundering-herds-and-a-bug-unnoticed-for-months/) say Microsoft blamed a July-introduced defect and "thundering herds". Not opened; may be the final report's press account. Touches LH058 O1 and the Microsoft comparison already closed (notes/microsoft-outage-report/comparison.md); check whether it changes anything.
4. CISA KEV is at 1,811 entries with Drupal Core (27 Nov), TYPO3 (30 Nov) and Acronis (3 Dec) added: https://www.cisa.gov/known-exploited-vulnerabilities-catalog . Listings of PHP-ecosystem software after LH031's window; descriptive only. Touches php-advisory-gate and the PHP watches; low urgency.
5. GH Archive now points daily reports to "Changelog Nightly" and is on Snowflake: https://www.gharchive.org/ . A small instrument change relevant to LH051 (closed) and any future GitHub-event pull; low urgency.

## Gaps

No operator primary page for any November outage was newly found; Workday, Westpac, JPMorgan own channels not read (Workday refused; others not tried this sweep). Radar outage centre, Kentik, ThousandEyes and RIPE Labs not read. I25 to I32 compared against the I-table text only, not row by row. Nothing withheld under the research safety assessment.
