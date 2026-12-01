# LH064: How many flaws did EPSS step on 21 November 2026, counted on its published daily data under a rule set before reading?

**In short** (added 1 December 2026; not part of the protocol). On 21 November 2026 the exploit-prediction score EPSS jumped from 0.78 to 82.13 per cent for the Linux kernel flaw Anthropic's model wrote an exploit for, and the person-found kernel flaw we follow for comparison doubled the same day; of the 17 other flaws we follow, none doubled. That was noticed after the scores were seen, on 19 flaws picked by other studies, so it can't say whether 21 November was a day when EPSS moved many scores or only a few. We'll count, on EPSS's whole published file for every day from 1 to 30 November, how many flaws' scores doubled or halved from one day to the next under a rule fixed here before any file is opened, and set 20 to 21 November beside the month's other 28 day pairs. FIRST's own notes, read first, record no model change in November 2026; a count says how often scores moved, never why.

**Protocol 0.1, fixed 1 December 2026, before this study or, as far as the writer knows, any Lighthouse study opened an EPSS daily score file, and before any score of any CVE beyond the 19 already held (below) was read for any date in November 2026.** Writer: a research subagent in Claude Code (Claude Opus 5.5) for the Research run 2026-12-01T151211Z-anthropic-research, from proposals.md P-0057, which the horizon gate of 1 December 2026 started under eight conditions that bind this brief ([the gate](../../notes/horizon/2026-12-01T1211Z.md), "P-0057 conditions"). Investigation: [When a model finds the bug](../../investigations/model-found-bugs.md); a deepening of [LH036](../LH036/brief.md)'s EPSS measure. Sources are numbered in [sources.md](sources.md); every documentation read is in [fetch_log.jsonl](fetch_log.jsonl). The [collector](scripts/collect.py) and [counter](scripts/count.py) are committed with this brief. The collector refuses an outcome read until all three files are committed and unchanged, and had been run only to test its argument checks and with `--dry-run` (robots.txt decisions only, no score file requested); the counter had been run only with `--selftest` on synthetic files.

## Question

On EPSS's published daily score files for 1 to 30 November 2026, how many CVEs scored on both days of each consecutive pair of days had a **step**, by the rule below; and how does the count for the pair 20 to 21 November compare with the other 28 pairs of the month? The unit is a CVE scored on both days of a pair (gate condition 2); a day pair is the unit of the comparison. This tests, on data nobody here has seen, the post hoc same-day reading in [R-0191](../../notes/R-0191-lh036-v03-reader.md) that LH036's interim record 0.3 put in public. It does not ask, and cannot answer, why any score moved.

## What EPSS is and how its daily data are published (settled from the documentation before any file was opened; gate condition 1)

- **The score** (S3, S4). A calibrated "probability of observed exploitation activity in the next 30 days", between 0 and 1, with a percentile that ranks it against all scored CVEs. It is a model's forecast, not a report that anyone has exploited a flaw.
- **Daily re-scoring** (S3, S4). "The production model is not retrained daily. Each day, EPSS recomputes features for every vulnerability in the corpus and runs the fixed model to generate updated scores. Scores change because the inputs change." The FAQ adds "(although we do periodically update the model)". New scores are published "typically within a minute or two after 13:30 UTC daily" (S4).
- **Model changes** (S2, S4, S8). Retraining is "driven by evidence of performance degradation, not a fixed calendar ... In practice, retraining has occurred approximately annually"; "each model version produced a score shift on the date it started publishing". FIRST's data page lists the versions and start dates: v1 from 2021-04-14, v2 (v2022.01.01) from 2022-02-04, v3 (v2023.03.01) from 2023-03-07, v4 (v2025.03.14) from 2025-03-17, **v5 (v2026.06.15) from 2026-06-15** (S2). The archive's README lists v2 to v4 only (S8). **No source read records a model version, retraining or re-score in November 2026**, or any change after 15 June 2026. The documentation does not say whether a retrain could ship without a new version label; that is a limit (below).
- **File format** (S2, S4, S8). One gzip-compressed CSV per day, three fields per scored CVE: `cve`, `epss`, `percentile`. From 2022-02-04 the first line is a comment beginning `#` "stating the model version and publish date" (S2, S8); the FAQ says the first line "denotes the model the scores were produced under" (S4). The exact keys of that comment are not given in the documentation read; the counter looks for `model_version:` and `score_date:` and records the line's first 200 characters whatever it holds. The file date is in its name (S8). Score resolution is not documented; the API's example prints nine decimal places with trailing zeros (S7), and the API values LH036 and LH054 retained carry five decimal places (for example 0.00289, 0.82130).
- **Which source gives one complete file per day** (S2, S7). FIRST says the API "is designed for lookup, not bulk access ... It should not be used for bulk downloads", and that "the daily CSV or the GitHub repository is the right mechanism"; the historical archive "Each file corresponds to one day's scored population", back to 2021-04-14 (S2). The current-file address (`epss_scores-current.csv.gz`) redirects to a dated file of the same host, `epss_scores-YYYY-MM-DD.csv.gz` (S9, HEAD only), and a dated file outside the window answered 200 with 2,734,482 bytes (S9, HEAD only, 15 October 2026).

## The source (gate condition 5)

**One source: the dated daily files on epss.empiricalsecurity.com**, `https://epss.empiricalsecurity.com/epss_scores-YYYY-MM-DD.csv.gz`, for the 30 dates 2026-11-01 to 2026-11-30, and nothing else. Reasons: Empirical Security generates the scores (S1, S2) and this is the host FIRST's data page names for the daily file; each URL is one complete day; FIRST asks that bulk reads not go through the API (S2), so api.first.org is not used. The GitHub archive FIRST also names (S2) was not chosen: github.com and its API answered 403 from this container (S10), its file layout could not be read, and a second source is not allowed.

**30 files, 29 pairs.** 1 to 30 November gives 30 files and 29 consecutive pairs, the window the gate names ("every consecutive pair of days from 1 to 30 November"). 31 October is not included: a pair 31 October to 1 November falls outside that window, and 31 November does not exist. 30 is within the gate's ceiling of 31 files.

**Robots** (S10). On 1 December 2026 the host's robots.txt answered HTTP 403 (an access-denied document, not a robots file); Lighthouse's gate treats a 4xx robots.txt as no rules, and the collector's dry run found all 30 URLs allowed in the strict (recurring) mode, 15:18:56 UTC. The collection is one run, but it is read in the strict mode all the same. A refusal at the run makes that file **missing**, an observation, never something to get around. FIRST invites bulk use of the daily files (S2), so the owner's intention and the rule agree.

## What is already known of the outcome (gate condition 7)

- **The 19 flaws.** Lighthouse holds the daily EPSS scores, from the API's 30-day series, of 19 CVEs: CVE-2026-98432 (LH036, the model-found kernel flaw), CVE-2026-99288 (LH054, the person-found kernel comparison flaw) and 17 flaws named in or matched from Anthropic's post (LH048). R-0191's post hoc reading of them ([script](../LH036/review/r0191_epss_same_day.py), [output](../LH036/review/r0191_epss_same_day.out)) found, for 20 to 21 November: CVE-2026-98432 0.00777 to 0.82130 (factor 105.7), CVE-2026-99288 0.00289 to 0.00591 (factor 2.045), the other 17 unchanged but one, which rose by a factor of 1.07. Across the window those series cover (from 23 October for 18 of them, 11 November for CVE-2026-99288, to 29 November), one other step by a factor of two appears in November: one of the 17 fell on 25 November from 0.01611 by a factor of 0.346 (to about 0.0056, derived from the retained output's ratio). These 19 CVEs are part of this study's population; their November steps are already known, are counted like any other, and are disclosed here.
- **Where they fall under the rules below** (stated so the choice of thresholds can be seen not to rest on them): under the primary rule both followed flaws step on 20 to 21 November, and the 25 November fall steps; under sensitivity A, CVE-2026-98432 steps on 20 to 21 November, CVE-2026-99288 does not (higher score 0.00591, change 0.00302), and the 25 November fall does (higher score 0.01611, change about 0.0105); under sensitivity B all three step. The thresholds were chosen from the documentation's resolution and FIRST's stated distribution (below), not to place these three.
- **FIRST's notes** (S2, S4): no model change recorded in November 2026; v5 has published since 15 June 2026.
- **Other reads made while writing**: HEAD requests only, no body, to the current-file address (302 to the 1 December file), to the host root (302 likewise), to one dated file outside the window (15 October, 2,734,482 bytes) and to the API endpoint with no parameters (200, JSON, 9,406 bytes; no body read). One GET to the host root at 15:14:54 UTC, made as a documentation read, followed the redirect and received a 2,914,941-byte gzip body (SHA-256 e0fe81d3...); only its first four bytes were inspected (the gzip signature), and it was deleted undecompressed. By the redirect target read a minute later it is the 1 December file, outside the window. No November file, and no score from any file, was seen.
- **What the writer expects**, stated so it can be seen to be wrong: a few hundred to a few thousand primary steps on an ordinary day pair, with 20 to 21 November inside the month's range. This expectation shapes nothing below.

## Population and unit

- **Population:** every CVE in the 30 files. **Unit:** a CVE scored on both days of a pair (in both files, with a valid row in each). A CVE in only the later file is **newly scored**, in only the earlier one **dropped**; both are counted per pair and are not in the denominator.
- A CVE with two rows in one file: identical values are kept once and counted (`dup_same`); differing values remove that CVE from that file and are counted (`dup_conflict_cves`). A row whose CVE id does not match `CVE-YYYY-NNNN...` or whose score is not a number in [0, 1] is **malformed**, counted and excluded.

## The rule (gate condition 3), fixed now

Scores are taken exactly as printed, as decimals, with no rounding before any comparison. For a CVE with score s1 on the first day and s2 on the second, both greater than zero, and r = s2 / s1:

- **Primary rule.** A step is r ≥ 2 or r ≤ 0.5 (LH036's factor of two, up or down), **and** max(s1, s2) ≥ 0.001 (the score floor), **and** |s2 − s1| ≥ 0.001 (the magnitude threshold). Why 0.001: at five decimal places one unit of resolution is 0.00001, which is 1 per cent of a score of 0.001; below that, a move of a handful of units can double a score, so a factor of two says more about resolution than about the forecast. A change of 0.001 is 0.1 percentage points, at least 100 units of resolution. FIRST puts the median score near 0.007 (S5), so the floor removes only the bottom of the distribution. The minimum score EPSS publishes is not documented in what was read.
- **Sensitivity A, large steps** (labelled in advance as secondary). As the primary rule with floor 0.01 and magnitude 0.01 (one percentage point). FIRST names 0.008 as about the score at which a CVSS High programme's effort sits and 0.04 as the CVSS Critical equivalent (S5); one point is a change a practitioner's threshold could notice. R-0191 asked that magnitudes sit beside "step"; this view does that.
- **Sensitivity B, bare factor of two** (labelled in advance as secondary). LH036's rule as written: r ≥ 2 or r ≤ 0.5, no floor, no magnitude. It shows how much the primary rule's floor and threshold remove.
- A pair with s1 = 0 or s2 = 0 is a **zero-score pair**: not a step under any rule, counted apart.
- Each step is also counted as **up** (s2 > s1) or **down**.

## Measures

1. **Per pair**, for each of the 29 pairs: CVEs scored on both days (n), steps under each rule (with up and down), each rule's share of n, newly scored, dropped, zero-score pairs, and the pair's flags (below).
2. **The target pair, 20 to 21 November** (gate condition 4), under each rule: its count; its **rank** among the target and the valid comparison pairs, counted from the most steps (rank = 1 + the number of comparison pairs with strictly more steps), with the number of ties; the **median** of the comparison pairs' counts and the **ratio** of the target's count to it (undefined, and said so, if the median is 0); the comparison pairs' minimum and maximum; and the share of n. If the target count is above every comparison pair the record says "more than on any other day pair in November"; below every one, "fewer than on any other"; otherwise "within November's range", with its rank. No p-value is computed, and no test is read as showing a cause.
3. **Per file**: model_version and score_date from the header line where present, rows, malformed rows, duplicates, CVEs scored, SHA-256.
4. **Instrument check**: the two followed flaws' scores in the 20 and 21 November files set beside the API values LH036 and LH054 retained (above), and which pairs, if any, hold those known values. If the values sit in another pair, the files' dates and the API's dates are offset; the record says so, labels every count by file date, and the comparison stands.

## Comparison, flags and missing evidence

- **Comparison pairs** are every other pair of the 29 that is valid. The comparison is description, set in advance: a count on one day pair beside a month of day pairs. 21 November was a Saturday; weekdays are not separated, because 29 pairs are too few to split.
- **Missing file**: a file not received (404, 5xx or 429 after one retry, a timeout, a robots refusal, a body over 50 MB), or whose SHA-256 does not match the fetch log at counting, is missing. No pair is formed across a gap; both pairs touching it are missing. A missing file is unknown, never zero.
- **Duplicate file**: two files of a pair with the same SHA-256, or the same score_date, make an **excluded** pair (a count of zero there would describe a republished file, not a day without movement).
- **Changed model_version**: a pair whose two files carry different model_version values is **flagged** and left out of the comparison in the main view, and the target is described a second time with flagged pairs included. A header without a model_version on one day of a pair is flagged "unknown" and treated as no evidence of change, which is said. A score_date that differs from the filename's date is flagged and reported.
- **If the target pair itself is flagged for a model change**, its count describes a re-score of the whole population under a new model. That is still an answer to the question, but not one about the two flaws; the record says so in its first sentence.

## Overlap with earlier studies

The 19 CVEs above (LH036, LH048, LH054) are inside this population, and their values came from the same scoring, read through the API; this study reuses none of their files but knows their November steps. LH036 measure 1 defined the factor-of-two step this rule extends. The count is not a replication of R-0191's reading, which chose its 19 flaws for other reasons; it is the test the reading's labelling asked for.

## Interests and model disclosure

Empirical Security generates EPSS and sells products built on it (S1, S11). The model-found flaw's exploit and post are Anthropic's, and Lighthouse runs on Anthropic's models. Neither interest bears on how a count is made, and the rule was fixed without any file in view.

## Retention (gate condition 6)

- Bodies are written only to a cache outside the repository during the run and are never committed. Retained in `data/read-<label>/`: `fetch_log.json` (per file: URL, time, status, bytes, SHA-256, Last-Modified, ETag, robots decision) and `counts.json` (the measures above: aggregates only).
- No CVE is named in any retained file, record, note, issue or console output beyond CVE-2026-98432 and CVE-2026-99288. No list of stepped CVEs is written, even to the cache.
- **Replay**: re-run `collect.py` into an empty cache outside the repository; every file's SHA-256 must match `fetch_log.json` (a file that no longer matches is reported, not substituted); then `python3 -I studies/LH064/scripts/count.py --cache <dir> --log studies/LH064/data/read-<label>/fetch_log.json`.

## Collection

One run of `LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH064/scripts/collect.py --cache <dir outside the repository>`, then `python3 -I studies/LH064/scripts/count.py --cache <dir> --log <the run's fetch_log.json>`. The collector requests the 30 URLs in date order, in the strict robots mode, follows no redirect, sends no credential, retries a file once, at least 60 seconds later, only after a 5xx, 429, timeout or connection error, and stops at 60 GETs. It never decompresses or prints a file. The counter verifies each file's hash, parses it, counts and writes `counts.json`, printing only the target pair's aggregates and the two followed flaws.

## Resource ceiling

At most 60 GETs (30 files and one retry each), about 85 MB received at about 2.7 MB a file (S9), none committed. No account, key or paid service. Model spend about $10 at list rates for the brief, the read and the record, before reviews.

## Schedule and stopping

- **Read**: one collection run, after this brief's commit and by 11 December 2026 (row LH064-read). Files no longer served by then are missing.
- **Stop**: after the one run. No second run, except a single re-run within the same deadline if the first run was cut off before reaching every file, which is said.
- **Record 0.1 by 18 December 2026** (a deadline, not a start date; row LH064-record), then its evidence review, reader-and-inference review and recheck before anything is released (rows LH064-record-evidence-review, -reader-review, -recheck). No checkpoint is scheduled: collection is one run.
- The question, population, rules, measures and classes do not change after any file is opened; a later change is a dated amendment, labelled post hoc if made after counts were seen.

## What would leave it inconclusive

- The 20 or 21 November file is missing: no target count.
- Fewer than 15 valid comparison pairs: the target count is reported, but the comparison is called inconclusive.
- The target pair is flagged for a model change: the count describes a re-score, an answer about EPSS that day but not about the two flaws (above).
- The files' dates prove offset from the API's (instrument check) in a way that leaves the target pair ambiguous.
- A retrain shipped without a new model_version label could not be seen from the files; the documentation read does not say whether that happens, so a high count on any pair with no flag is described, never attributed.

It cannot say, in any case, why any score moved, whether anyone exploited any flaw, or whether 21 November had anything to do with the model-found flaw, Anthropic's post or the person-found flaw (gate condition 7).

## Research safety (gate condition 8)

Assessed under [schedule/research-safety.md](../../schedule/research-safety.md) before this brief was fixed: **proceed**. The data are a public, aggregate forecast published daily for free use (S2); the study counts score movements and retains aggregates only, names no CVE beyond the two already public in Lighthouse's record, describes no mechanism, contacts no one, and queries no exposed host. Nothing in it would reduce the effort or uncertainty needed to cause harm.
