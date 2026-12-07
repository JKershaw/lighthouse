# R-0260: evidence review of LH048 interim, record 0.1

**In short.** A fresh evidence review of LH048's interim record (version 0.1, unreviewed) against the retained raw bodies. Every consequential figure reproduced from the raw EPSS, KEV, CVE record, NVD, Microsoft and page bodies, with one wrong percentile, now corrected. One must-fix remains: the post hoc reading of 1 December names nothing that will test it, and the proposal it pointed to is gated to months that leave 1 December out. Not cleared until that is resolved.

- **Schedule row:** LH048-interim-evidence-review, claimed by Research run 2026-12-07T151000Z-anthropic-research.
- **Version reviewed:** studies/LH048/LH048.md version 0.1 as committed on main, commit 2826864645fa8cdf218a317eef7434154557aa16 (`git log -1 --format=%H -- studies/LH048/LH048.md`, 7 December 2026). data/tables.json at the same commit, SHA-256 144de2977383f1a47f8b69f288ac212331e5d4d72c9af5878018f7778f0eb1e0, matching the record's "144de297…".
- **Reviewer:** a Claude Code subagent on Opus 5.5 (claude-opus-5-5, as reported by its harness), which did not write the record. Model disclosure: the exploits and post this study follows are Anthropic's and this reviewer runs on an Anthropic model; the keeper chose disclosure over a reviewer from another provider (1 November 2026). This agreement is a review contribution, not independent confirmation.
- **Date:** 7 December 2026. No network read; offline throughout. Retained bodies were read as data; no code from them was run.
- **Code and output:** [studies/LH048/review/r0260_reproduce.py](../studies/LH048/review/r0260_reproduce.py) with [output](../studies/LH048/review/r0260_reproduce.txt), and [r0260_checks.py](../studies/LH048/review/r0260_checks.py) with [output](../studies/LH048/review/r0260_checks.txt). Both read only studies/LH048/data/read-*/ and the discovery read (raw .raw.gz bodies and read_log.json); neither imports scripts/tabulate.py or review/interim_digest.py or reads tables.json. Replay: `python3 -I studies/LH048/review/r0260_reproduce.py > studies/LH048/review/r0260_reproduce.txt` and likewise for r0260_checks.

## What was read

AGENTS.md (step 4, Rules that matter, Evidence); notes/writing.md (openings, record fields, absolutes in titles and summaries); studies/LH048/brief.md in full (measures 1 to 4, missing evidence, overlap, model disclosure); the record in full; the raw bodies of all five panel reads and the discovery read; read logs; LH064's record (version 0.3) for the 7,929 figure and model version; proposals.md P-0064 and lead L-0255; the investigation page's LH048 line; programme.md's LH048 line. Not read: the checkpoints' text comparisons (taken as the record takes them), LH036's data, anything before the shallow clone.

## What was reproduced (from raw bodies)

- **EPSS merge.** 18 series; no later read returned a different value for a date already held (0 differences). Dates held: 58 from 10 October (Windows, Safari), 52 from 16 October (Linux), 47 from 21 October (Chrome candidate and linked set); no gaps. Newest-date scores at each read, highest values and their first dates, 6 December percentiles (0.77474, 0.76836, 0.99741, 0.43289) and the linked set's range 0.32905 to 0.47993 all match.
- **The four factor-of-two steps.** Linux 25 October 0.00165 to 0.00388 (2.35, E2 -2, V +10); Linux 21 November 0.00777 to 0.8213 (105.70, +25, +37); Safari 25 November 0.01611 to 0.00557 (2.89 down, +29, +149); Safari 1 December 0.00557 to 0.01611 (2.89 up, +35, +155). No step in the Windows flaw, the candidate or any of the 14 linked-set series. Matches.
- **Days the held series moved.** 25 November and 1 December 18 of 18; 25 October 13 of 18; 22 October 12 of 18; no other date above 4. 16 of 18 had the same score on 1 December as on 24 November; the two that did not are Windows (0.01296 to 0.01656) and Linux (0.8213 to 0.85091). Matches.
- **KEV.** Editions 2026.11.09 (1,773), 2026.11.13 (1,781), 2026.11.23 (1,790), 2026.11.27 (1,808), 2026.12.04 (1,814), with release times as stated; `count` equals the number of entries and of unique cveIDs in each. None of the 18 CVEs appears in any edition, by cveID or anywhere in the raw text. NVD bodies carry no `cisa*` fields for the four. Matches.
- **Measure 4 at each read** (High or Critical from any source; newest-date percentile at or below 0.5; not in KEV): Windows, Safari and Linux "no" at every read on the percentile alone, except Safari "yes" at 30 November (0.401); candidate "yes" at every read (0.419, 0.422, 0.425, 0.311, 0.433); linked set 13 of 14 at the baseline with CVE-2026-113309 unknown (only CISA's 6.5 Medium read, Chrome note 503), then 14 of 14. Matches the table.
- **Ratings (measure 1).** CNA, CISA ADP and NVD metrics, SSVC values, NVD statuses and lastModified, Microsoft's fields (Important, Denial of Service, 7.5, exploited No, publicly disclosed No, released and revised 2026-04-14T07:00-07:00), and no rating change at any read; the only differences are the candidate's Chrome word becoming readable after the baseline's 503 and the Linux flaw's NVD status (Undergoing Analysis, Analyzed 2026-11-12T18:23:34.890, Modified 2026-12-01T17:17:46.270). Linked set at the baseline: CISA ADP 9.6 ×3, 8.8 ×10, 6.5 ×1; NVD Primary only CVE-2026-113212, 8.3. Chrome note: 353 entries with a severity word, "includes 354 security fixes", 15 credited to Xinyang Ge; of the 14 linked, 4 Critical and 10 High; CVE-2026-113309 and CVE-2026-113192 "High". Matches.
- **Record and page facts.** CVE dateUpdated moves (Linux 2026-11-03T06:08:32.425Z to 2026-12-01T16:07:58.746Z; Windows 2026-10-15T15:52:58.325Z to 2026-11-30T17:31:52.558Z), both in the last interval. Field diff of the two last reads: Linux, one reference URL added, in the CVE Program's container (not the kernel CNA's), plus its dateUpdated; Windows, only dateUpdated fields. This reproduces the checkpoint's "one added reference URL", which the record says it did not reproduce. Read-log windows, the Chrome note's 503 (188 bytes) at the baseline, Apple's note 207,412 to 151,438 bytes with Last-Modified 26 October, 17 November, 4 December, the post's dateModified 2026-10-30T15:24:16.000Z and the heading change between 30 November and 7 December, and the EPSS item fields (cve, date, epss, percentile, time-series; no model-version field) all match.
- **Context.** LH064 0.3 gives 7,929 steps for 24 to 25 November, the most of 29 pairs, model v2026.06.15 in every file. Matches.

## Findings

### Must-fix

1. **The post hoc reading of 1 December names nothing that will test it.** AGENTS.md (Evidence) requires the round that puts a post hoc reading on a public surface to name the brief, amendment or issue that will test it, or say none can. Version 0.1 said P-0064 "would test it if its brief includes December", but P-0064's status (gate of 4 December) says its brief should fix September and October only, so as gated it would not. I corrected the sentence to state P-0064's gated scope (see changes), which leaves the reading with no named test. The resolving round should file an issue (or amend P-0064 to add December, with the 1 December steps disclosed as prior knowledge) and cite it in Answer/Next and Limits; "none can" would not be true, since EPSS's daily files persist. The label and the count of comparisons ("18 series, two dates") are otherwise present and correct.

### Should-fix (judgment; not edited)

1. **"Five attack chains its model built"** (In short). The post says, for each chain, that "after initial prompting, Claude wrote" the exploit or chain. "Built" is framed as the post's description and is not harder or easier on Anthropic in any way that matters, but "which the post says its model wrote after initial prompting" keeps the post's own qualifier and is closer to the source.
2. **The Linux record's added reference** is now reproduced (see above): the record could say it is in the CVE Program's container and drop "not reproduced here", citing r0260_checks.txt. The record correctly leaves the URL unopened.
3. **In short on the Safari moves.** "On days when all 18 scores we hold moved" is an observation and is fine; if the interpretation (a broad change that reverted) is ever carried into a summary, it must carry "post hoc" there too.

### Fine

- Absolutes in the title (a question), In short and Answer carry their window (five reads, five editions, dates held, "at the last read"); none is unwindowed.
- "Not listed at that read" is kept as a statement about the catalogue in measure 3, the Limits and the Answer; Microsoft's "exploited No" is attributed to Microsoft and its revision date.
- LH036 overlap is disclosed as not independent, in the header and the Limits; LH064 is context only.
- Unknown units (C3, C4, S2, S3, Android) stay unknown in every measure; the candidate and the linked set are reported apart and never pooled; the baseline's 503 is "unavailable", with the discovery copy shown beside it, not in its place.
- Model disclosure sits beside the model line, with the request to check wording in either direction. I found no wording easier on Anthropic, or on the chains' significance, than the sources allow; the record makes no claim about the post's "62 CVEs" beyond one page and says so.
- No claim of harm happening or of a compromised system. EPSS is described as a forecast, not a report of exploitation; no cause is given for any step.
- Unit, denominator and post hoc labels for the 18-series counts are stated ("a count over flaws chosen by this study, not over EPSS").

## Consistency with other surfaces (not edited)

No current surface contradicts the record, but these will need updating when the interim is published: the investigation page's question 3 line (investigations/model-found-bugs.md, line 27), which still gives only the 10 November checkpoint ("percentiles ran from 0.42 to 0.70", consistent with 0.419 to 0.698 at the baseline); and programme.md line 104 ("LH048 took its discovery and baseline on 10 November (unreviewed) and reads on Mondays for eight weeks"). The same programme line's LH036 figures (0.78 to 82.13 per cent on 21 November; no other followed flaw doubled that day) agree with LH048's EPSS series, and are the same sources read twice, not confirmation. The front page and releases.md do not mention LH048.

## What I changed

In studies/LH048/LH048.md (version 0.1, working tree, not committed):

1. Answer, measure 2: "percentile 0.766 to 0.401" became "percentile 0.7645 to 0.401". The 24 November percentile in the raw EPSS body (read of 30 November) is 0.7645; 0.766 was the 22 November value (newest date at the read of 23 November).
2. Next: the sentence on P-0064 now states its gated scope (September and October only, gate of 4 December), so as gated it would not test 1 December, and that it names L-0255's 1 December steps as prior knowledge. Previously it said P-0064 "would test it if its brief includes December" and "already names the 1 December steps", which read as a test in prospect.

New files: this note; studies/LH048/review/r0260_reproduce.py and .txt; studies/LH048/review/r0260_checks.py and .txt. Nothing committed.

Verdict: not cleared (must-fix items)

## Resolution (driving session, Research run 2026-12-07T151000Z-anthropic-research, 7 December 2026)

- Must-fix 1: issue #64 (https://github.com/JKershaw/lighthouse/issues/64) names the test of the 1 December reading (EPSS's daily files across 30 November to 2 December under LH064's unchanged rules, fixed in a brief before any file is opened, disclosing the reading), proposed as a December extension of P-0064; Limits and Next cite it, and P-0064 carries a dated note for the next gate. Whether the gate takes it is open; the record says "no brief yet".
- Should-fix 1: In short now says the attack chains were ones that, "after initial prompting", the model wrote, following the post.
- Should-fix 2: not taken; "not opened" remains true of the URL itself.
- Should-fix 3: carried to the reader review and publication.
