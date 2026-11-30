# R-0186: evidence review of LH032 version 1.0

**In short.** A fresh agent checked LH032's final record (version 1.0, 30 November 2026) against the study's retained files, recomputing every main figure with its own script. Every status count, interval figure, transition, identity, link count, advisory-check fact and the SOCRadar comparison reproduced exactly. Four small errors of description were corrected in the record; none changed a figure in the Answer. Verdict: cleared.

**Reviewer:** a Claude Code evidence-review subagent, Opus 5.5 (`claude-opus-5-5`), 30 November 2026, dispatched by the Research run of that day. No network request was made; only retained files in `studies/LH032/` and git history were read. A second agent's agreement is a review contribution, not independent confirmation: both agents read the same analyser outputs (entries.json.gz), so an error in the analyser's walk of the list's history would not be caught here; the 0.2 reviewer's separate source check and the 0.3 backward-compatibility check are the only checks on that walk.

**Code and output:** [check.py](R-0186-lh032-v10-evidence/check.py), [check.out](R-0186-lh032-v10-evidence/check.out); replay `python3 -I notes/R-0186-lh032-v10-evidence/check.py`. Written independently of `analysis/final_tables.py` (not imported); intervals recomputed from each entry's full `status_changes` history rather than the analyser's `first_recorded_per_cve` field, and then compared with it (0 mismatches).

## What was checked and reproduced

| Claim | Record | Reproduced |
| --- | --- | --- |
| Status counts at every read, per CVE and instrument | table in Findings | recounted from every read's entries file; all equal the summaries and the record's table, including the 0.1 original read and the 2 November pinned (0.2) and head-audit (0.3) views |
| Final statuses, CVE-2026-109618 | 218 / 211 / 92 / 240 / 214 / 0 / 1 | same |
| Final statuses, CVE-2026-109619 | 218 / 209 / 93 / 239 / 216 / 0 / 1 | same |
| Ever changing status | 365, 620, 624 | 365, 620, 624 |
| Ever Fix; PHP core lost Fix | 219; Fix 17:03 UTC, blank 20:40 UTC on 21 Oct | 219; 19:03 and 22:40 UTC+2, same |
| Fix interval, all | n 219, median 108.8 h, quartiles 19.9 to 210.6, 136 / 186 / 219 by day 7 / 14 / 30, none before release | same (min 2.0 h, Red Hat RHEL 9 php:8.2; median 4.53 days) |
| Last Fix | merge of 19 Nov, 29.3 days | `476e2ca`, 29.32 days, 5 entries |
| Fix by change / at first listing | 128 (44.1 h) / 91 (290.1 h) with quartiles and day counts | same |
| Not vuln rows, both CVEs | 214 / 51 / 163 and 216 / 52 / 164 with the table's figures | same |
| Combined Fix-or-Not-vuln | 433, median 193.2, 176 / 400 / 433; analyser field 435 | same |
| Single-commit batch | `0ae7abb` (29 Oct 14:42 UTC) carries 161 of 433; 40 distinct commits | 161; 14:42:02 UTC; 40. Of its 160 first Not vuln records: Xerox 114, Lexmark 43, XMPie 3 |
| First read's 389 / 390 Investigation entries at the stop | 240, 87, 34, 24, 4 / 239, 88, 35, 25, 3 | same |
| Identities absent at the last head | four, as named | same four, last seen as stated |
| Links | 974 URL; 481 advisory-typed (215 / 200 / 54 / 8 / 3 / 1); 202 of 751 at first read | same |
| Advisory checks | 11; PHP's GitHub advisory page 403 at six; 28 Oct to 23 Nov eight checks | 11 read logs; 403 at 30 Oct, 2, 5, 9, 12, 23 Nov; eight |
| CVE-2026-115560 | no table mentions it; root README (2 Nov copy) has the quoted lines | 0 of 476 retained table files; all three quoted strings present |
| SOCRadar vendors | PAN-OS, Panorama Fix 28 Oct 10:16 UTC; Expressway pair Fix 15.5.21, 30 Oct 07:50 UTC; Fortinet 6 / 3 / 1; no Splunk | same |

Also checked: the clock is 21 October 13:30 UTC, as the brief fixed from CERT-EU's report (the CERT-EU text itself was not reread here); intervals use committer times converted to UTC; quartiles by `statistics.quantiles(method='inclusive')` as stated (the exclusive method changes only Fix Q3 to 210.8 and the small Not vuln by-change quartiles); the merge example (`df7df7d` 18 Nov 14:41 UTC, merged 19 Nov 21:15 UTC) against the 23 November checkpoint; the grounding commit exists; post hoc choices are labelled with the date and number of comparisons ("three thresholds, on six series per flaw"); instruments 0.1, 0.2 and 0.3 are kept apart in the table and the text, and Runtime-dependent is never merged into another class, as the 2 November amendment requires; the brief's fixed measures (statuses per read, interval to the recording commit, advisory links, the five-page sample as a check) are all reported; the title and In short carry their windows (23 October to 30 November; "within 30 days" of the release; "last changed on 19 November"); British English; no em or en dashes.

## What was found and changed in studies/LH032/LH032.md

1. **Read count.** The record (and the closure checkpoint) said 18 reads; the reads are 23 October, 24 to 30 October (7) and nine in November, which is 17. The eighteenth directory, `read-2026-10-23-baseline-audit`, is a reprocessing of the first read's head, which the 23 October amendment says is "not an extra daily read". Changed to 17 in the header.
2. **2 November transitions.** The record said 14 entries "moved to a resolution (13 Not vuln, 1 Fix)" beside the 240 that left Investigation, implying all 14 came from Investigation. The retained transitions file shows 13 Investigation to Not vuln and 1 Vulnerable to Fix, plus 2 Vulnerable to Investigation and 1 Investigation to Vulnerable. Reworded.
3. **Retained copies for CVE-2026-115560.** "No retained copy ... at any of the 18 reads" overstated the copies: the 24 October read kept no list files (at an unchanged head). Reworded to "kept at 16 of the 17 reads".
4. **Commit holding 0.2's text** (at the coordinator's instruction, verified in git): `5c7ae97` replaced by `7f708557` (21 November 2026), the last commit before 1.0; `git show 7f708557:studies/LH032/LH032.md` is version 0.2.
5. Review status: the In short label, a Review line in the header, the Limits entry and Next now name this review; the 1.0 Corrections entry lists items 1 to 4.

## Not changed, for the caller

- `checkpoints/2026-11-30-closure.md` still says "Reads retained: 18"; its own enumeration (1 + 7 + 9) gives 17. Outside this review's edit scope.
- `checkpoints/2026-10-24.md` links `list/` under the 24 October read, which has no such directory. Minor.

## Verdict

**Cleared.** Nothing that must be fixed remains in the record.
