# R-0187: evidence review of LH036 version 0.3 (interim, to the read of 30 November 2026)

**In short.** A fresh agent checked LH036's interim record 0.3 against the ten retained raw reads, not the record's summaries. Every figure checked reproduced, including the 21 November EPSS step, but the record said SUSE's tracker page gives no dates, when it stamps each advisory it lists as published (earliest 29 October, two days after the post), and it left out the companion timeline study's finding on SUSE's dates. Both are corrected in the record, with five smaller fixes, and the review clears it; the reader-and-inference review and recheck follow.

- Reviewer: a Claude Code subagent on Claude Opus 5.5 (claude-opus-5-5), as reported by its harness. Model disclosure: the study follows Anthropic's exploit and post and this reviewer runs on an Anthropic model; the keeper chose disclosure over a reviewer from another provider (brief, 1 November 2026).
- Date: 30 November 2026. Record reviewed: studies/LH036/LH036.md as committed at 50c00e4e (version 0.3, unreviewed). Brief: studies/LH036/brief.md (protocol 0.1, amendments of 8 and 26 November). Prior reviews (R-0077, R-0078, R-0079, R-0081) read for context only.
- No network request was made. No commit or push; schedule/due.csv not touched.

## What was checked, and how

An independent script, [reproduce.py](R-0187-lh036-v03-evidence/reproduce.py), parses the retained raw bodies in studies/LH036/data/read-*/ directly (JSON for EPSS, KEV, the CVE record, NVD, OSV, Ubuntu and Red Hat; the HTML tables for Debian and SUSE). It does not import or read tabulate.py, tables.json or analysis/v03_figures.py; tables.json's EPSS steps are printed at the end for comparison only. Output: [reproduce.out](R-0187-lh036-v03-evidence/reproduce.out). Replay: `python3 -I notes/R-0187-lh036-v03-evidence/reproduce.py > notes/R-0187-lh036-v03-evidence/reproduce.out`. The pages' extracted-text hashes (measure 5) were taken from tables.json, not recomputed; the raw-byte hashes and the post's dateModified were recomputed.

## Reproduced figures beside the record's

| Item | Record 0.3 | R-0187 (raw bodies) |
| --- | --- | --- |
| EPSS dates held | 16 Oct to 29 Nov, 45, contiguous | same |
| Later reads revising earlier dates | none | 0 disagreements in score or percentile on any date returned again (each read returns about 30 days) |
| Step 1 | 25 Oct, 0.00165 to 0.00388, x2.352; E0 +10, E1 +1, E2 -2, E3 -4; first held 1 Nov | same (x2.3515) |
| Step 2 | 21 Nov, 0.00777 to 0.8213, x105.70; pct 0.56731 to 0.99664; E0 +37, E1 +28, E2 +25, E3 +23; first held 23 Nov 14:27Z; 19 Nov read held to 18 Nov | same (x105.7014); 19 Nov read's latest date 18 Nov; 23 Nov read holds 0.00777 for 19 and 20 Nov |
| Points | 81.35 | 81.35 |
| 25 Nov rise and flat run | x1.033 to 0.8484, pct 0.99802 to 0.99803, to 29 Nov | same; 21 to 24 Nov pct 0.99661 to 0.99664 |
| Whole series | about x514 | x514.18 |
| EPSS response fields | score, percentile, date only | data[0] keys: cve, date, epss, percentile, time-series; no model or note field |
| KEV | not listed in 9 versions, 2026.10.30 to 2026.11.27, release times as given | same, all nine versions and release times |
| CVE record | dateUpdated 2026-11-03T06:08:32Z from 5 Nov; CNA 2026-10-24T14:08:46Z, 9.8 vector; CVE Program ADP only; refs 11 then 12 | same; added ref oss-security 2026/11/03/1 at 5 Nov |
| NVD | Received, Awaiting (9 Nov), Undergoing (12 Nov, same lastModified), Analyzed lastModified 2026-11-12T18:23:34 from 16 Nov; CNA metric only, Secondary; CWE-416; 13 configurations | same, configurations as listed |
| OSV | modified 2026-11-18T19:57Z (19 Nov), 2026-11-20T17:27Z (23, 26, 30 Nov); refs 15; related 175, 177; +SUSE-SU-2026:24781-1 and 24791-1 between 19 and 23 Nov; ALSA-2026:97873 first 19 Nov | same |
| Debian | trixie point release vulnerable 6.12.107-1 to 19 Nov, fixed 6.12.117-1 at 23 Nov; bookworm point release vulnerable 6.1.176-1 throughout; later builds as listed; 5 of 6 `linux` suites fixed on 30 Nov | same, every build and date of first showing |
| Ubuntu | bionic, focal, xenial pending to 19 Nov, released 23 Nov; updated_at 2026-11-19T12:10:26Z and 2026-11-20T16:56:52Z; notices 15, 20, 23, 29, 31, 31; USN-9018/9027/9022 (10 Nov), 9170/9171 (19 Nov 13:42 to 13:43, in the 19 Nov read), 9172 (19 Nov 13:43, not in the 19 Nov read); no zone | same; the published strings carry no zone |
| Red Hat | 0/0/0/0/9 ... 28/32/61/48/1 (19 Nov), 29/34/63/50/1 (23 Nov), 29/34/63/50/0 (26 Nov), 29/34/70/50/0 (30 Nov); RHEL AI 3 Affected 5 to 23 Nov, gone 26 Nov, "RHEL AI" absent; 7 repeated rows 26 to 30 Nov | same at every read; repeats 93412 x2, 94438 x2, 93415, 94558, 94109 x1, no new key |
| SUSE | 112/19/81/6/4 ... 121/44/73/0/4 from 19 Nov; page rows 475 ... 604; 30 Nov 511/86/2/5; 10 products left out; 3 with Released plus other from 16 Nov | same at every read, including the 2 mixed products at the first two reads and the 10 left out by name |
| SUSE row changes | 19 Nov: Micro 6.0, 6.1, Extras 6.0 kernel-source-rt Released, Micro 6.0 kernel-rt; 23 Nov: Micro 6.1 kernel-rt | same (from In progress, In progress and Affected) |
| Post | bytes changed at every later read; text changed 5 and 9 Nov; dateModified 2026-10-30T15:24:16Z | **bytes identical at 1 and 2 Nov**; text hashes as stated; dateModified as stated |
| AlmaLinux | unchanged bytes on 30 Nov | same |
| SUSE advisory stamps | "its page gives no dates" | **10, 25, 109, 149, 189, 190, 193, 194, 198, 198 items; earliest at every read SUSE-SU-2026:24386-1, 29 Oct 2026 13:04:53 CET = 12:04:53 UTC; none before 29 Oct** |

Also checked: day 46 after E0 for 30 November; 11 January 2027 is a Monday and the last Monday or Thursday on or before 13 January; 7f708557 is the last commit before 0.3 and carries version 0.2; tables.json's SHA-256 is 8f00cd73…; commits 9dcb5f4f and 85dcae8 exist; analysis/v03_figures.out's EPSS figures agree with this script's.

## Findings

**Must fix (corrected here).**

1. **SUSE's page does give dates.** The record said, in the In short, the Answer, measure 4, the comparison and Limits, that SUSE's page gives no dates. The retained SUSE pages list every advisory they name with a "published" stamp, the earliest (SUSE-SU-2026:24386-1 and 24422-1) at 29 October 2026 12:04:53 UTC, two days after E2, at every read, and none earlier. The brief's measure 4 asks for the tracker's advisory id and date where it gives one. LH038 version 0.4, reviewed, already reads these stamps, and its Next says that LH036's "SUSE's page gives no dates" holds for product states only and that surface wording should keep both of SUSE's dates (the Release Date of 24 October on the advisory pages, three days before the post, and the 29 October announcement). Under the consistency rule, 0.3 should not leave the 24 October date out. The record now says SUSE dates no product's state but stamps its advisories' publication from 29 October, and names LH038's 24 October Release Date with its meaning not stated. The claim that no panel tracker dates a fix on or before E2 is unchanged; neither direction is made easier on Anthropic: 24 October stays beside 29 October.

**Smaller corrections (made here).**

2. In short: "nothing we read dates or explains the jump" contradicted its own date for the jump; it now reads "says why it jumped".
3. In short: "or sooner if CISA lists the flaw" overstated the stop rule (a listing after about 28 December would not bring the stop forward); now "until two weeks after a CISA listing if that comes sooner".
4. Measure 5: the post's bytes were the same at the first two reads, not changed at every later read.
5. Measure 1: the no-revision check now says each read returns about the last 30 days; the list of what changed around the 21 November step, drawn up after the step was seen, is labelled post hoc (it tests nothing).
6. A missing comma in the 21 November Corrections entry.

**Checked and found sound.**

- **No cause claimed.** Nowhere, In short included, is a cause given or implied for the 21 November step. The step is placed against E0 to E3 as the brief asks; the co-occurring tracker changes are listed with "Nothing in that list is put forward as the reason" and "a tracker's state is not an exploitation signal"; Limits says why the score moved is not observable and that a high EPSS score is a prediction, not a report of exploitation. FIRST's model notes not read is stated.
- **Post hoc labels.** The 0.2 window (one comparison), the two baseline summary rules and the distinct-row Red Hat column are labelled post hoc; the last is a count, not a comparison, so no comparison number is due. Now also the step-interval list.
- **Absolutes.** The In short's "every affected Ubuntu release" (by 30 November, 7 of 7), "no product as still affected" (Red Hat, with the RHEL AI 3 caveat), "still did not list" (catalogue of 27 November), and "no tracker page … dates a fix on or before the post" (now "to 30 November") each carry a window. The title has no absolute.
- **Unknown kept unknown.** The kernel announcement (never read), Ubuntu's zone, Red Hat's day-only dates and the rows that left without a fix are classed as unknown, never as fixes or negatives.
- **Corrections entry.** 0.2's statements are given as later evidence, not corrections, with 0.2 at 7f708557; accurate.
- **Self-interest.** I looked for wording easier on Anthropic or on the exploit's significance, either way. The step is reported at full size (81.35 points, above 99.6 per cent of scored flaws) and not played down; nothing reads it as vindication either. The SUSE omission cut both ways (it hid a date before the post and a date after it) and is fixed.
- **Language.** British English; no em or en dashes in prose ("Analyzed" is NVD's own word).

## Remaining issues (not must-fix)

- The In short is now long; the reader-and-inference review may want to shorten the SUSE clause.
- The record's SUSE stamps are derived in this review, not by the study's kept script (v03_figures.py); the next version could add them there.
- Measure 5's extracted-text comparison rests on tabulate.py's extraction (unchanged from 0.2's reviews) and was not reimplemented here.

## Verdict

**Cleared**, with the corrections above made in the record in this review. Because this review changed public-facing wording (the In short and Answer), the scheduled fresh recheck should read these changes as well as the reader review's.
