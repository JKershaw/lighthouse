# Scout 2, Security and vulnerabilities, run 2026-12-29T1210Z

**In short.** The anacron backdoor now has Ubuntu's notice, a Debian tracker entry and a CVE record, and Debian's dates put the first affected upload on 18 December 2025. No statement on how it got in was read. AI credit keeps spreading in advisories, and OpenSSH says AI-found bugs are being found again by others, so it will release more often. No non-vendor NemesIIS infection count surfaced. Anthropic (maker of this scout's model) has an interest in most credit items; OpenAI competes.

Start 12:12 UTC, end 12:16 UTC, 29 December 2026 (`date -u`). Strict gate, curl with `python3 -I` extraction, lh_feeds.py, WebSearch; no WebFetch.

## Direct publication checks

| Endpoint | UTC read | Interval | Result |
| --- | --- | --- | --- |
| https://aws.amazon.com/blogs/security/feed/ (spans 4 to 22 Dec, 0 skipped, 0 undated) | 12:12 | 25 Dec on | no new entries |
| https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml | 12:12 | 25 Dec on | none (newest 16 Dec) |
| https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | 12:12 | added 24 Dec on | new: version 2026.12.28, 1,870 entries; 28 Dec: SonicWall SMA1000 (CVE-2026-152654), Movable Type (CVE-2026-139968), Rocket Terminal Emulator (CVE-2026-155261). Watched CVEs filtered by script |
| https://www.openwall.com/lists/oss-security/2026/12/ (days 25 to 29; all 54 messages fetched, term-searched) | 12:12 to 12:14 | 25 Dec to read | new |
| https://cert.europa.eu/publications/security-advisories/2026 | 12:12 | 25 Dec on | none (newest 21 Dec) |
| https://projectzero.google/ | 12:12 | 25 Dec on | none (newest 18 Dec) |
| https://www.cisa.gov/news-events/cybersecurity-advisories | 12:15 | 25 Dec on | one catalogue alert, 28 Dec |

OSV: https://api.osv.dev/ is permitted by the gate; the two ids tried (GHSA-8g48-c54p-7hm7, 12:15; CVE-2026-159651, 12:16) returned 404 "Vulnerability not found". No listing or bulk read. GitHub's advisory database: not tried (proxy refuses github.com). Still unread.

## Pages opened

Gate "allowed", status 200 unless stated.

| URL | UTC | Page date | Attributed claim |
| --- | --- | --- | --- |
| https://ubuntu.com/security/notices/USN-9926-1 | 12:14 | 25 Dec | Ubuntu: "Anacron contained a hidden backdoor"; 26.10 fixed in 2.3-50ubuntu1.1 |
| https://security-tracker.debian.org/tracker/CVE-2026-159651 | 12:14 | 29 Dec read | affected 2.3-46 through 2.3-53; bookworm, trixie "not-affected"; 2.3-53.1 fixed |
| https://tracker.debian.org/pkg/anacron | 12:14 | news dates | Derived: 2.3-46 to unstable 2025-12-18, testing 12-22; 2.3-53.1 to unstable 2026-12-24, testing 12-25 |
| https://cveawg.mitre.org/api/cve/CVE-2026-159651 | 12:14 | 24 Dec, updated 28 | affected 2.3-46, below 2.3-53.1; no credits |
| https://www.openwall.com/lists/oss-security/2026/12/26/ (one reply read in part, among the 54) | 12:13 | 25 Dec | a list member: Ubuntu security was told and patched within about a day; "only Ubuntu 26.10 is impacted" |
| https://www.openwall.com/lists/oss-security/2026/12/28/5 | 12:13 | 28 Dec | OpenSSH 10.7 announcement (Damien Miller): "a large number of security bug reports, many of which are findings from AI models or made with AI assistance"; "a number of cases where a security bug identified by AI tools is subsequently independently discovered by a different researcher"; releases to be more frequent "for now". No counts |
| https://www.openwall.com/lists/oss-security/2026/12/28/4 and https://cveawg.mitre.org/api/cve/CVE-2026-151663 | 12:13, 12:14 | 28 Dec | librelp advisory: several reporters "Found independently", with Claude Mythos 5.2, gpt-6-astra, claude-opus-5-6, and others. CVE record for CVE-2026-151663 still 404 (second sweep) |
| https://www.openwall.com/lists/oss-security/2026/12/28/20 and https://cveawg.mitre.org/api/cve/CVE-2026-149146 | 12:13, 12:15 | 28, 27 Dec | ActiveMQ, 17 CVEs in subject: one finder credit "with Claude Opus 5.5 (Anthropic), a coding agent"; CVE record carries the same words. Another credit in the mail reads "MiniMax Cyber (finder)" |
| https://www.openwall.com/lists/oss-security/2026/12/29/3 and https://cveawg.mitre.org/api/cve/CVE-2026-155543 | 12:14, 12:15 | 29, 28 Dec | Perl Template-Toolkit, 43 CVEs (CPANSec): "Anthropic's OSS Scanner, finder" appears 43 times (term count); the one record checked agrees |
| https://www.openwall.com/lists/oss-security/2026/12/28/22 (CVE-2026-161219 record: 404) | 12:13, 12:15 | 28 Dec | Xen XSA-553: "discovered by an automated scan run by AMD. It was subsequently reported by Anthropic's OSS-Scanner service" |
| https://cveawg.mitre.org/api/cve/CVE-2026-152654 (also -139968, -155261) | 12:15 | 17 Dec | SonicWall record credits a researcher at Anthropic; no model named. The other two name no AI |
| https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024 | 12:15 | | script shell, no text read |
| https://securityaffairs.com/206169/hacking/ai-agents-target-over-130-defense-and-aerospace-organizations-in-hacking-campaign.html | 12:15 | 22 Dec | relays Hunt.io: agents "ran most of the attack loop" on four exposed attacker workspaces (files, logs); humans set targets and overrode refusals; "operator-driven automation"; claims partly unproven. Before the interval; not in earlier sweeps |
| https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/ | 12:15 | 24 Dec | relays SOCRadar: agents on an open-source framework "attacked or probed 51 U.S. government organizations"; "no evidence of state direction". Vendor sells defences |
| https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-088/ | 12:16 | updated 28 Dec | exploitation "reportedly"; opened from a search result, no AI or credit text matched |
| https://www.eset.com/blog/en/rss/feed/ (redirect from welivesecurity, gated) | 12:15 | 28 Dec newest | no NemesIIS follow-up in the six newest titles |

## Refused or walled

- https://bleepingcomputer.com/news/security/sonicwall-warns-of-critical-sma1000-flaw-targeted-in-attacks refused under the strict rule.
- openssh.com release notes: 301 to openssh.org, not followed (the list mail sufficed).

## Searches (tool summaries; leads only)

1. NemesIIS counts: only vendor figures from earlier in December; no Shadowserver or CERT count surfaced.
2. AI-automated exploitation: surfaced Hunt.io's report (not opened; no URL for it) and Unit 42 pages (not opened).
3. Hunt.io campaign: trade relays of one report.
4. anacron, how introduced: press only; no Debian or upstream statement surfaced. Not opened.
5. SonicWall credit and exploitation: vendor says "suspected" exploitation, per the summary. Not verified.

## Best leads

1. **OpenSSH says AI-found bugs get rediscovered, and changes its release cadence.** https://www.openwall.com/lists/oss-security/2026/12/28/5 . Why: software under much of shared infrastructure; a maintainer's own response to many agents reaching the same flaws, and a measurable change (release intervals). Contrary: no numbers; rediscovery by others is not use by attackers; holiday release. Next: developing thread on model-credited flaws; context for P-0033, P-0037 and P-0075; record release dates later.
2. **anacron, changed (P-0084): distributors' notices exist.** https://security-tracker.debian.org/tracker/CVE-2026-159651 and https://ubuntu.com/security/notices/USN-9926-1 . Range 2.3-46 to 2.3-53; fixed 2.3-53.1; Ubuntu 26.10 affected; Debian stable and oldstable not. P-0084's "wait for Debian's or upstream's own notice" is partly met (tracker, not an announcement; nothing from upstream). Contrary: no use in the wild read; no AI mentioned; reached a released Ubuntu, so "slow channels protected" is only partly true..
3. **Bulk scanner credit: 43 Perl CVEs in one advisory name Anthropic's OSS Scanner.** https://www.openwall.com/lists/oss-security/2026/12/29/3 . Why: maintainer load, and record credits are countable where a numbering body writes them. Contrary: one package and one numbering body; CVE counts per finding depend on that body's splitting; one of 43 records checked. Next: P-0033/P-0075 counting rule: count advisories as well as CVEs.
4. **Model-credited flaws: finder credit, advisory and record agree where both exist (ActiveMQ, Template-Toolkit); records lag or are missing for librelp and Xen.** https://cveawg.mitre.org/api/cve/CVE-2026-149146 . Why: whether P-0033 can count from CVE records. Contrary: two agreements, chosen because credited; no finder's own post read. A missing record at read time is not an omission.
5. **SOCRadar and Hunt.io: agent-run campaigns read from attackers' exposed files.** the CyberScoop and Security Affairs URLs above. Why: attribution resting on operators' own logs, with humans still setting targets; cuts against self-sustaining spread. Contrary: relays of vendor reports, claimed wins partly unproven, no self-propagation claimed. Next: primaries (Hunt.io, SOCRadar) for the attribution thread; may overlap scout 1.

## Unpursued and gaps

Orlando Health outage and ARTEX (scout 1 carries it). Apache Answer, Karaf, MINA SSHD, Exim 4.100.4, rsync 3.5.3, Vim advisories (no AI credit matched in the list mail). Whether Anthropic's team found CVE-2026-152654 by seeing it exploited, or with a model: not established. Unit 42 and Hunt.io primaries, EPSS, NVD not read this time; GitHub advisories and OSV listing unread. Mostly English; holiday interval.

## Lapses

- None in fetching: the helper ran the gate before every curl, and no refused URL was fetched.
- Extracting one tracker page printed more detail to the console than is recorded here. The saved bodies were deleted.
