# LH054 checkpoint, 30 November 2026: the first matched-clock comparison with the main kernel watch

**In short.** We set two Linux kernel flaws side by side, one found and reported by a named person and one whose exploit Anthropic says its model wrote, counting where each fix had landed about a week and about two weeks after each flaw's detailed public account. So far, on these two cases alone, Debian's security channels were fixed in both before our first look, the model-linked flaw had more Red Hat and SUSE fixes at both matched reads and four Ubuntu releases fixed by the two-week one, against none for the person-found flaw, and neither flaw is in CISA's list of exploited flaws; the differences describe two cases and say nothing about why. Unreviewed. Reads go on twice a week, and the next matched points, at 28 and 56 days, come in December and January.

**Status:** checkpoint, unreviewed; no piece. Written 30 November 2026 from schedule row LH054-checkpoint, after the read of 30 November (day 15 after D). Descriptive, two cases, no cause.

**Grounded at:** commit 880197b, with LH054's read of 30 November (tables.json last changed 2026-11-30T14:23Z). Every figure below is from [analysis/comparison_2026_11_30.py](../analysis/comparison_2026_11_30.py), run with `python3 -I`, output in [analysis/comparison_2026_11_30.out](../analysis/comparison_2026_11_30.out). It reads only LH054's [tables.json](../data/tables.json), LH036's [tables.json](../../LH036/data/tables.json) and the retained EPSS bodies of the four reads used. Before it ran, both studies' tabulate.py were rerun on a scratch copy of the retained reads, and both outputs were byte-identical to the committed tables.json files. The script's SUSE counts also reproduce, read for read, the SUSE table in LH036's interim record (version 0.2) for 1 to 16 November.

## Clocks and reads

- **The matched events** are the ones LH054's brief pairs: **D** for NoisyTCP (CVE-2026-99288), the oss-security post at embargo expiry, 2026-11-15T16:00:04Z (the post's Date header), and **E2** for CVE-2026-98432, Anthropic's post, 27 October 2026 (a day, no time; LH036's brief). LH036's brief defines no other event matched to D.
- **The cell rule.** For each event, the first retained read on or after day 7 and on or after day 14, counting calendar days from the event's date (as LH054's brief counts LH036's offsets). This gives LH054's reads of 23 November (day 8) and 30 November (day 15), and LH036's reads of 5 November (day 9) and 12 November (day 16). LH054's two reads sit 7 days 22 hours and 14 days 22 hours after D's clock time, so they also pass the rule counted in hours. Reads fall on Mondays and Thursdays, so every cell has its own offset, and LH036's sit one day later than LH054's at both points.
- **No cell is blank at days 7 and 14.** The brief's later points, days 28 and 56, have no read yet: for D they fall on 13 December and 10 January 2027.

## The matched-clock table

Observation, as each tracker gave it at the read; counts are derived. "Fixed by" means fixed at or before that read: Debian's and SUSE's pages give no dates, so a fix already shown at a study's first read is **left-censored**, with no lower bound here. Red Hat dates its fixed releases as days, so its dates are Red Hat's clock.

| | NoisyTCP, first read on or after day 7 after D | NoisyTCP, on or after day 14 after D | CVE-2026-98432, on or after day 7 after E2 | CVE-2026-98432, on or after day 14 after E2 |
| --- | --- | --- | --- | --- |
| **Read** (label, day after the event) | 23 Nov 14:29Z (2026-11-23T1429Z), day 8 | 30 Nov 14:16Z (2026-11-30T1416Z), day 15 | 5 Nov 14:14Z (2026-11-05T1414Z), day 9 | 12 Nov 14:17Z (2026-11-12T1417Z), day 16 |
| **Debian**, suite rows fixed by the read | 6 of 7; bookworm's point suite vulnerable. Four (bookworm and trixie security, forky, sid) left-censored, fixed by day 4 | 6 of 7, the same | 5 of 7; bookworm's and trixie's point suites vulnerable. All five left-censored, fixed by day 5 | 5 of 7, the same |
| **Ubuntu**, `linux` codenames released, of those affected | 0 of 7; all seven pending, no notice | 0 of 7; all seven pending, no notice | 0 of 7; four pending, three needed, no notice | 4 of 7 (stonking, jammy, noble, resolute); three pending; 15 notices listed |
| **Red Hat**, products with a fixed release; rows still Affected | 3 (Enterprise Linux 8, 9, 10); 5 Affected rows (RHEL 9 kernel-rt, four OpenShift) | 9; 4 Affected rows (OpenShift) | 15; 4 Affected rows (RHEL AI 3, three OpenShift) | 27; 1 Affected row (RHEL AI 3) |
| Red Hat's earliest fix date | 23 Nov, day 8 (the read's own day) | 23 Nov, day 8 | 1 Nov, day 5 | 1 Nov, day 5 |
| **SUSE**, products with a Released main kernel package, of those listing one | 0 of 114 | 4 of 117 | 36 of 115 (19 left-censored, fixed by day 5) | 38 of 119 (the same 19 left-censored) |
| **EPSS**, latest daily score the read returned (percentile; score date, day) | 0.00591 (0.492; 22 Nov, day 7) | 0.00716 (0.496; 29 Nov, day 14) | 0.0076 (0.554; 4 Nov, day 8) | 0.0076 (0.556; 10 Nov, day 14) |
| **KEV** (catalogue version read) | not listed (2026.11.23) | not listed (2026.11.27) | not listed (2026.11.04) | not listed (2026.11.10) |

Notes to the table:

- **Debian's seven rows** are the same named rows in both studies: bookworm, bookworm (security), trixie, trixie (security), forky, sid, and linux-6.12 in bookworm (security); a row Debian lists as "forky, sid" counts as two. For NoisyTCP, linux-6.12 in bookworm (security) was not listed at the first read and was listed fixed from 23 November, and trixie's point suite turned fixed after 19 November 14:20Z and by 23 November 14:29Z (days 4 to 8). The same trixie point suite turned fixed for CVE-2026-98432 in the same calendar interval, days 23 to 27 after E2, at version 6.12.117-1 in both (a coincidence of dates read after the outcomes were seen; that one point release carried both fixes is suggested by the version, not checked).
- **Ubuntu's seven codenames** are the same in both: bionic, focal, jammy, noble, resolute, stonking and xenial (trusty not affected in both, "upstream" left out). Ubuntu's per-codename states are not dated in the fields tabulated; the intervals come from the reads.
- **Red Hat's products** are distinct product names in its fixed releases, so the two counts have different denominators: CVE-2026-98432's 27 include OpenShift releases, NVIDIA for RHEL 10 and extended-support streams that NoisyTCP's page does not yet list as fixed. On NoisyTCP's page, RHEL 9 kernel-rt left the Affected list after 23 November and by 26 November with no fixed release under that name; CVE-2026-98432's page did the same between 2 and 5 November (LH036 record 0.2). Whether either is covered under another name is not stated and not assumed.
- **SUSE's products** are counted by their main kernel packages (kernel-default, kernel-source, kernel-rt, kernel-64kb), live patches left out: LH054's brief fixed this rule in advance, and LH036 set it after its baseline (post hoc there). The sets of products differ between the pages. NoisyTCP's first four Released products (SUSE Linux Micro 6.0 and 6.1 and their Extras) appeared after 23 November and by 26 November (days 8 to 11), so they are not left-censored; SUSE's released live patches for NoisyTCP (from 30 November) are outside the count.
- **EPSS** publishes a day behind, so each read's latest score is for the day before or two days before the read. For context, the score on the event day itself was 0.00156 for NoisyTCP (15 November) and 0.00388 for CVE-2026-98432 (27 October); no ratio between the cases is drawn here.

## First fixed state of each shared release

Derived from every read held, in days after D or E2 (output's last section). An interval is "after the last read that did not show it, by the first that did".

| Release | NoisyTCP (after D) | CVE-2026-98432 (after E2) |
| --- | --- | --- |
| Debian bookworm and trixie security suites, forky, sid | fixed by day 4, left-censored | fixed by day 5, left-censored |
| Debian linux-6.12 in bookworm (security) | not listed at day 4; listed fixed by day 8 | fixed by day 5, left-censored |
| Debian trixie point suite | after day 4, by day 8 | after day 23, by day 27 |
| Debian bookworm point suite | not fixed at any read (to day 15) | not fixed at any read (to day 34) |
| Ubuntu stonking | not released (pending to day 15) | after day 9, by day 13 |
| Ubuntu jammy, noble, resolute | not released (pending to day 15) | after day 13, by day 16 |
| Ubuntu bionic, focal, xenial | not released (pending to day 15) | after day 23, by day 27 |
| Red Hat Enterprise Linux 8, 9, 10 (kernel) | 23 Nov, day 8 (Red Hat's date; RHSA-2026:102218, 102167, 102168) | 1 Nov, day 5 (Red Hat's date; RHSA-2026:93414, 93412, 93413) |
| SUSE, first products with a Released main kernel | after day 8, by day 11 (4 products) | by day 5, left-censored (19 products) |

Both Debian comparisons for the security channels end left-censored on both sides, as LH054's brief foresaw: neither page dates the fix, so neither case can be placed before or after the other. On the CVE record's clock (E0) rather than the detailed account's, Red Hat's first dated fixes came 13 days after E0 for NoisyTCP (10 to 23 November) and 17 days after E0 for CVE-2026-98432 (15 October to 1 November) (derived). On the E0 clock, LH036's reads begin at day 17, so no E0-matched day 7 or day 14 cell exists for it.

## Signals beside the table

- **KEV:** neither CVE listed in any catalogue read, the latest 2026.11.27 (released 27 November 18:03Z, read at LH036's read of 30 November). Not listed says nothing about whether anyone has exploited either flaw.
- **EPSS first dates:** both first scored the day after their CVE record's publication: NoisyTCP on 11 November (4 days before D), CVE-2026-98432 on 16 October (11 days before E2).
- **EPSS steps** (a day-on-day change by a factor of two or more): NoisyTCP one, on 21 November (0.00289 to 0.00591), 6 days after D. CVE-2026-98432 two, on 25 October (2 days before E2) and on 21 November (0.00777 to 0.8213, 25 days after E2, outside the matched window). Steps in both CVEs on the same calendar date are a coincidence of dates; whether EPSS changed its model or inputs that day was not checked, and no cause is claimed.

## Limits

- **Two cases, descriptive.** One case on each side, the person-found one chosen after a scout read it. The two flaws differ in more than who found them: the disclosure route (an embargo through linux-distros for NoisyTCP, a CVE published with its fixes for the other), the reachable configuration, the stated impact, Red Hat's and Ubuntu's priority (Important and high for NoisyTCP; Critical and critical for the other at these reads) and the order of fix, CVE and detail. Every difference here is a description; none is read as a cause, and none says how model-found flaws are handled in general.
- **The embargo.** NoisyTCP's fixes prepared under embargo and released on or before D measure the embargo's arrangements, not a response to disclosure. Nothing NoisyTCP's trackers date falls on or before D in what was read; Debian's and SUSE's undated fixes could.
- **Left-censoring.** Debian's security suites, forky and sid in both cases, linux-6.12 for CVE-2026-98432, and 19 SUSE products for CVE-2026-98432 were fixed at their study's first read, with no lower bound. Their counts at the matched reads are "fixed by", never "fixed on".
- **Offsets.** The matched reads are days 8 and 15 for NoisyTCP and days 9 and 16 for CVE-2026-98432; a one-day difference is in every pair, against the second case. The first reads differ too: day 4 after D, day 5 after E2.
- **Denominators.** Debian and Ubuntu name the same rows in both cases. Red Hat's and SUSE's sets of products differ between the two pages and change from read to read (SUSE's 114 and 117 here, 115 and 119 there), so their counts are not shares of one population.
- **Overlap.** The same trackers, the same collector, the same read days and the same KEV catalogue body (LH054 takes LH036's same-day copy), so the two studies' KEV readings are one reading, not two. This checkpoint reads LH036's data and changes nothing in LH036.
- **Not established here:** which Ubuntu notice covers which codename, or when SUSE's and Debian's fixes were published; whether Red Hat's fixes dated a read's own day appeared before or after the read; why either EPSS score moved; whether any fixed package was installed or any machine rebooted into it; whether anyone exploited either flaw. Red Hat advisories, Ubuntu notices and SUSE advisory pages were not opened.

Written by a subagent of the Research run of 30 November 2026 (Opus 5.5), from retained files only, no network request; no piece.

**Line of 5 December 2026** (Research run 2026-12-05T203000Z-anthropic-research, from retained files only). The read of 3 December ([checkpoint](2026-12-03.md), Watch, unreviewed), day 18 after D, holds no matched point; the next falls on 13 December (day 28). It records no EPSS step and no KEV listing for either flaw, four more Red Hat Enterprise Linux streams and OpenShift 4.12 fixed for NoisyTCP, and no new SUSE product released under the brief's rule. The day-7 and day-14 cells above, and this checkpoint's reading of them, stand. This line changes no claim.

**Line of 10 December 2026** (Research run 2026-12-10T151000Z-anthropic-research, from retained files only). The reads of 7 and 10 December ([checkpoint](2026-12-07.md), [checkpoint](2026-12-10.md); Watch, unreviewed), days 22 and 25 after D, hold no matched point; the day-28 point falls on 13 December and its first read is the one of 14 December. They record no EPSS step and no KEV listing for NoisyTCP, more Red Hat streams fixed, and, by the brief's product rule, SUSE's main kernel released for 16 products by 10 December (5 at the 7 December read). At the 10 December read Ubuntu lists its first seven notices for NoisyTCP, naming fixed `linux` kernels for jammy, noble, resolute and stonking, while its status table still reads pending for every codename. This checkpoint, as brief measure 4 says and as LH036's Ubuntu rows were counted, takes the per-codename status as the fix state, so no Ubuntu release counts as fixed for NoisyTCP yet; the notices are a described difference on the same page, not a fix date. The day-7 and day-14 cells above, and this checkpoint's reading of them, stand. This line changes no claim.

**Line of 17 December 2026** (Research run 2026-12-17T151000Z-anthropic-research, from retained files only; answers the rules the Watch checkpoints of [14](2026-12-14.md) and [17 December](2026-12-17.md) flagged; no matched count is computed here). Three counting rules, fixed before the record computes the day-28 cells and applied to LH036's rows alike:

- *Ubuntu dates.* The per-codename status stays the fix state (line of 10 December). Ubuntu's tracker gives no date for a status change, so a release's days to first fixed state are its observation interval between reads (for the releases that turned between the reads of 10 and 14 December, after 10 December 14:14Z and at or before 14 December 14:12Z); the notices' own published dates (10 December, time zone not given) are reported beside the interval as advisory dates and are not used as fix dates. This rule was written after the 14 December read was retained and seen, and is labelled so in the record.
- *Red Hat live patches.* `kpatch-patch` entries are left out of Red Hat's product counts, as SUSE's live patches are under measure 4. Unlike SUSE's, this rule was fixed after the entries were seen (post hoc, one rule). Sensitivity, from [scripts/rh_kpatch_check.py](../scripts/rh_kpatch_check.py) with output in [data/rh_kpatch_check.txt](../data/rh_kpatch_check.txt) (derived measurement): at every retained read from 19 November to 17 December, Red Hat's count of products with a fixed entry is the same with or without them (19 at the 17 December read, which first lists five `kpatch-patch` entries; no product's only fixed entry is a live patch), so the rule changes no count so far.
- *The day-28 cells* come from the 14 December read (day 29) and LH036's read of the same day, each given with its own offset; the 17 December read's Red Hat changes (OpenShift 4.22 and 5.0) fall after that point. SUSE's advisory count at 14 December (155 in the 17 December checkpoint, 156 in the 14 December one) is recounted once by the record's tabulator, and the record states which rule it used.

This line changes no claim.

**Line of 21 December 2026** (Research run 2026-12-21T203000Z-anthropic-research, from retained files only). The day-28 cells are now computed, in the [day-28 checkpoint](2026-12-21-comparison-day28.md) (unreviewed). It corrects the line of 17 December on one point: leaving out Red Hat's `kpatch-patch` entries changes no NoisyTCP count, but that check did not cover LH036's rows, where it lowers CVE-2026-98432's count from 29 products to 27 at the day-28 read. The day-7 and day-14 cells above stand.
