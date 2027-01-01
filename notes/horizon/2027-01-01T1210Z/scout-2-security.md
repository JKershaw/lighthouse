# Scout 2, Security and vulnerabilities, run 2027-01-01T1210Z

**In short.** rsyslog published five advisories whose credits show the same flaws reached independently by several parties using different AI tools. Anthropic's shorter disclosure deadlines take effect today (announced 16 November; not seen in the earlier sweep logs by grep). CISA added 13 entries to its exploited catalogue on 29 to 31 December; none of their CVE records matched an AI term. Anthropic makes this scout's model and appears in several credits; it has an interest.

12:11 to 12:16 UTC, 1 January 2027 (`date -u`). Strict gate before each fetch; curl, lh_feeds.py, WebSearch; no WebFetch.

## Direct publication checks

| Endpoint | UTC | Interval | Result |
| --- | --- | --- | --- |
| https://aws.amazon.com/blogs/security/feed/ (spans 4 to 22 Dec, 0 skipped, 0 undated) | 12:12 | 29 Dec on | no new entries |
| https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml | 12:12 | 29 Dec on | new: one statement, 30 Dec |
| https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json (version 2026.12.31, 1,883) | 12:12 | added 29 Dec on | new: 13 |
| https://www.cisa.gov/news-events/cybersecurity-advisories | 12:12 | 29 Dec on | three catalogue alerts (29, 30, 31 Dec); first page only read |
| https://www.openwall.com/lists/oss-security/2026/12/ and /2027/01/ (49 messages from 29/1 to 1/2 fetched, term-searched; 29/3 read last sweep, not refetched) | 12:12 to 12:14 | 29 Dec to read | new |
| https://cert.europa.eu/publications/security-advisories/2026 | 12:12 | 29 Dec on | none (newest 21 Dec) |
| https://projectzero.google/ | 12:12 | 29 Dec on | none (newest 18 Dec) |

## Catalogue, added 29 to 31 December (observation: CISA's list)

31st: HaloPSA. 30th: Trellix HX Console (three), VMware vCenter, PaperCut NG/MF (four). 29th: Nu.Validator, GLPI GenericObject plugin, GLPI (a 2020 CVE), CAREL boss. All 13 CVE records read at https://cveawg.mitre.org/api/cve/<id> (ids: CVE-2026-160777, -107105, -149566, -13403, -107101, -94182, -160616, -160618, -160619, -161211, -52728, -149358, CVE-2020-15175). Term search for AI, LLM and model or lab names: no match in any. That is not evidence that no model was involved.

## Pages opened

Gate "allowed", status 200 unless stated. Oss-security URLs are https://www.openwall.com/lists/oss-security/ plus the path given.

| URL | UTC | Page date | Attributed claim |
| --- | --- | --- | --- |
| https://www.openwall.com/lists/oss-security/2026/12/29/6 | 12:13 | 29 Dec | rsyslog, 5 advisories. Credits "Found independently by" on three, and similar lists on two: "Anthropic (Claude OSS Scan)" on all five, first reports dated 23 Nov; others using Claude Code, Antigravity with Gemini, DeepSeek, and enclave.ai, dated to 28 Dec. The maintainer (analysis credit) used Claude Code on several. No CVE id matched in the mail |
| https://www.openwall.com/lists/oss-security/2026/12/29/10 | 12:13 | 29 Dec | OpenSSL: four Low fixes public, releases scheduled 26 January 2027; one item reported by a person on 8 Oct and "on 16 October 2026 by Anthropic's OSS Scanner"; another by an Anthropic researcher |
| https://www.openwall.com/lists/oss-security/2026/12/29/9 and https://cveawg.mitre.org/api/cve/CVE-2026-157840 | 12:13, 12:15 | 29 Dec | Linux kernel "ConfusedTCP". The CVE record's text says a contributor found two of the routes "during an LLM-based variant analysis"; no model named, no credits field; the list post matched no AI term |
| https://www.openwall.com/lists/oss-security/2026/12/31/3 | 12:13 | 30 Dec | lz4 1.12.0 release notes, quoted on the list: "a deluge of AI-generated requests and contributions of varying quality"; the six-week push "is a one-off reaction", "not sustainable". GitHub release page itself not opened |
| (pointer withheld) | 12:14 | 31 Dec | One person reports an unfixed flaw they say AI agents found; not recorded further |
| https://www.openwall.com/lists/oss-security/2026/12/31/8 and /31/9, /31/13, /31/14, /29/8 | 12:13 | 31, 29 Dec | finder or reporter credits to people and a vendor programme; no AI term in those credit lines |
| https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines | 12:15 | 16 Nov | Anthropic: window cut from 90 to "30 days for high- and critical-severity issues, and to 45 days for all other issues", for reports from 1 January 2027; older overdue high and critical reports get 30 more days, then go on its dashboard. Reason given: speed of AI progress |
| (NCSC UK news page; address left out) | 12:15 | 30 Dec | NCSC UK issued an official statement on cryptography migration, 30 December. Headline level only; not read further |
| (two list posts; addresses left out) | 12:13 | 31 Dec | list posts saying a US government statement on the same subject exists. Its date was not read |
| https://www.openwall.com/lists/oss-security/2027/01/01/1 | 12:14 | 1 Jan index | one line matched, on an "LLM-vibe-coded" browser; not followed |

CVE records for librelp (CVE-2026-151663, third sweep) and Xen XSA-553 (CVE-2026-161219) still answer 404 at 12:15.

## Refused or walled

- an nsa.gov press release (address left out) : the gate read robots.txt 403 as "no rules" and allowed it; the page answered 403 (access denied). Stopped.
- https://www.csoonline.com/article/4265401/12-times-attackers-exploited-critical-ai-discovered-bugs-in-2026.html : refused under the strict rule (ClaudeBot). Not opened.

## Searches (tool summaries; leads only, not opened unless listed above)

1. Policy changes for AI reports: GNOME, Kirby, CPAN, Node.js, the kernel (mostly mid-2026); Next.js scheduled releases, one due 15 Dec; Anthropic's timelines (opened).
2. AI-found flaws exploited, around 30 Dec: nothing dated then; a year-end CSO roundup (refused).
3. Systematic finder credit: no vendor or CISA rule surfaced. Not evidence there is none.

## Best leads

1. **Independent rediscovery by AI tools, counted in one project's credits.** rsyslog mail, /2026/12/29/6. Why: many agents reaching the same flaw within weeks bears on how fast one capability spreads across actors; it gives the OpenSSH observation dates and names of tools. Contrary: one project, credits as the maintainer wrote them; reporters may have been steered to the same code; rediscovery is not exploitation. Next: developing thread; possible measure for P-0033 and P-0037.
2. **Anthropic's shorter disclosure windows start today.** Why: a finder-side schedule change because of AI, with a backlog due on its dashboard after 30 days (around 31 January, my reading). Contrary: not new (16 Nov); interested party. Next: note the date; P-0075.
3. **lz4: a maintainer's account of AI-driven load, with a temporary change of pace.** /2026/12/31/3. Why: second maintainer statement after OpenSSH. Contrary: one release, called one-off; no counts of reports.
4. **Record and advisory differ in what they say about AI (ConfusedTCP).** Why: counting model credit from CVE credits fields would miss it, and the list post would too. Contrary: one case; a method mention, not a finder credit.
5. **OpenSSL credits Anthropic's OSS Scanner on a Low item also reported by a person eight days earlier.** /2026/12/29/10. Why: rediscovery again, and releases scheduled for 26 January give a dated fix gap.

## Unpursued and gaps

Vendor advisories for the 13 catalogue entries not read (their finders may be credited there). Mojolicious (69 CVEs) and other CPANSec batches: no AI term matched in those searched; the OSS Scanner bulk credit seen on 29 Dec did not recur in them, on term search only. GNOME, Kirby, Next.js pages not opened. OSV listing, GitHub advisories, EPSS, NVD not read. Term searches can miss credits; each message was not read whole. Holiday interval; English only.

## Lapses

- I tried https://cert.europa.eu/publications/security-advisories/2027, a URL I made by changing the year (gate allowed, 404). That breaks "do not make up URLs".
- nsa.gov: my brief says to stop at a host whose robots.txt answers 403. The gate's "allowed" hid that until after the page request. Driver may want scripts/robots_gate.py and the brief to agree.
- Extraction printed to the console some quoted government text naming algorithms. None is recorded or joined to anything here.
- Fetched bodies were in the scratchpad only and have been deleted.

Edited by the driving session before commit, under the research safety assessment: some details and pointers were generalised or removed.

Corrections by the driving session, which read both pages (followup-pass.md): most of rsyslog's finders named the same company's tools, so they aren't several different tools on every flaw; and Anthropic's new windows leave out scanner findings that no person has reviewed. Its overdue reports may be published from 1 January; "around 31 January" is the scout's guess.
