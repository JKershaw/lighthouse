# Scout 2, Security and vulnerabilities, run 2026-12-01T1211Z

**In short.** The AWS Security Blog feed has no new entries since the last check (newest 26 November). CISA's catalogue is at version 2026.11.30 with 1,810 entries (1,805 on 25 November); it lists PHP's CVE-2026-109618 and CVE-2026-109619 (added 26 October) and none of the model-found kernel flaw, LH054's flaw, PHP's CVE-2026-115560 or nginx2root's CVE-2026-123007. Exploit-prediction scores moved up for MONAI Label's CVE-2026-133968 (0.27 to 0.63) and PHP's CVE-2026-109618 (0.45); nothing here is a measurement or a Lighthouse claim.

Start 12:13 UTC, end about 12:16 UTC, 1 December 2026. Tools: scripts/robots_gate.py, scripts/lh_feeds.py, curl, WebSearch (standard). No bodies saved.

## Direct publication checks

| Endpoint | UTC | Interval | Result |
| --- | --- | --- | --- |
| https://aws.amazon.com/blogs/security/feed/ (lh_feeds.py `--since 2026-11-27`, status ok, spans 19 to 26 Nov, 0 skipped, 0 undated) | 12:13 | 27 Nov to now | No new entries, no gap; no threat-intelligence post |

## Pages opened

| # | URL | UTC | Gate | Status | Page's own date | Reported by the page |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | 12:13 | allowed (robots 403, no rules) | 200 | released 2026-11-30T19:44Z | catalogVersion 2026.11.30, count 1810. Added 30 Nov: TYPO3 CMS information disclosure (CVE-2026-125160) and Rejetto HFS weak pseudo-random generation (CVE-2026-61500); 27 Nov: GeoServer (CVE-2026-120705, CVE-2026-129243) and Drupal Core (CVE-2026-136716). Listed: CVE-2026-109618 and CVE-2026-109619 (added 2026-10-26). Not listed: CVE-2026-98432, CVE-2026-99288, CVE-2026-115560, CVE-2026-123007 (nginx2root). LiteLLM CVE-2026-40217 added 18 Nov. |
| 2 | https://api.first.org/data/v1/epss (per-id) | 12:14 | allowed (404, no rules) | 200 | scores dated 2026-11-30 | CVE-2026-98432 0.8484 (0.848 on 26 Nov); CVE-2026-115560 0.8658; CVE-2026-109618 0.4508; CVE-2026-109619 0.2075; CVE-2026-123007 0.4613 (0.456); CVE-2026-133968 0.6275 (was 0.2716); CVE-2026-40217 0.2063; CVE-2026-99288 0.0072. Model output, not observed use. Full daily file not fetched; no top-movers ranking. |
| 3 | https://cert.europa.eu/publications/security-advisories/2026 | 12:14 | allowed | 200 | newest 2026-022 (nginx) | No advisory since 18 Nov. |
| 4 | https://projectzero.google/archive.html | 12:14 | allowed (404) | 200 | latest 23 Nov | No new post since "VirtualBox Process Hardening on Windows 2026 Edition". |
| 5 | https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml | 12:14 | allowed (404) | 200 | newest 24 Nov | No item since 24 Nov ("Familiar weaknesses, exploited faster", "Introducing CORNERSTONE"). |
| 6 | https://www.openwall.com/lists/oss-security/2026/11/ and /2026/12/ | 12:14 | allowed | 200 | 486 messages in November (450 on 26 Nov); December page empty of messages | Titles only, no addresses kept: Apache Struts (several CVEs incl. "Incomplete fix for CVE-2026-104712"), Apache JSPWiki "22 CVEs", Apache Camel role-check flaws, OpenOffice, BCEL. Not opened further. |

Earlier-sweep check: the TYPO3, Rejetto and GeoServer CVE ids appear only in the 24 November scout-2 log or nowhere (Rejetto and GeoServer new; Drupal CVE-2026-136716 new); the PZ, NCSC, CERT-EU pages were already seen. Proposals: none of CVE-2026-125160, 61500, 120705, 129243, 136716 appear in proposals.md.

## Searches

1. "AI model discovered vulnerability exploit disclosed zero-day December 2026": results androidheadlines, itpro (Big Sleep), techrepublic, twit.tv, JFrog and OpenAI Artifactory post, forescout, scworld (Mythos Preview), notebookcheck. None opened; all 2025 to mid-2026 background, nothing dated December. The summariser noted a May 2026 Google report of a crime group using a model to weaponise a flaw in an open-source admin tool (second-hand, unopened).
2. "CISA known exploited vulnerabilities added November 30 2026 TYPO3 Rejetto": govdelivery bulletins, esecurityplanet, tech-insider, cve.circl.lu. None opened; nothing confirmed for 30 November, so the KEV JSON is the only source for those additions.

## Five best leads

1. **MONAI Label CVE-2026-133968: exploit-prediction score 0.2716 (26 Nov) to 0.6275 (30 Nov), listed in KEV on 23 Nov.** https://api.first.org/data/v1/epss?cve=CVE-2026-133968. Reported by FIRST's API. Relates to the Amazon claim of agents finding and using an unknown flaw (LH059) and the score-moves reading in LH036; the score history is only retrievable going forward as daily values, so a few days of reading lose little but each day is a datum. Mildly time-sensitive (daily).
2. **PHP's CVE-2026-109618 at 0.4508 and CVE-2026-109619 at 0.2075 despite KEV listing since 26 Oct; CVE-2026-115560 at 0.866 still unlisted.** https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json. For LH031 (closed), LH057 and php-advisory-gate: the third flaw stays unlisted five weeks on. Not new; a data point. Not urgent.
3. **KEV 2026.11.30: TYPO3 CMS, Rejetto HFS (30 Nov), GeoServer x2, Drupal Core (27 Nov).** Same JSON. New. Weak individually; web-CMS ecosystem context for software-updates. Not urgent.
4. **Kernel flaw CVE-2026-98432 holds at 0.848 with no CISA listing (30 Nov).** Same EPSS API. Already tracked by LH036 and LH048; confirms the plateau after the 21 November jump. Not new.
5. **oss-security November volume: Apache Struts incomplete-fix thread, JSPWiki 22 CVEs, Camel role-check flaws.** https://www.openwall.com/lists/oss-security/2026/11/ (titles only). Possible link to the volume of mass-disclosed advisories that may reflect automated bug-finding; unproven, and no source says so. Low urgency.

## Gaps

No NCSC or CERT-EU new material, no Project Zero post, no AWS threat post. EPSS top movers were not ranked. GitHub advisories, OSV and CVE feeds not tried. No search surfaced a new model-found or model-exploited disclosure; the Amazon, Gambit and Anthropic primary pages were not re-read. Nothing was withheld under the research safety assessment. No refusals or walls beyond CISA's robots.txt answering 403 (treated as no rules by the gate).
