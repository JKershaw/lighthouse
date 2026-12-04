# LH067: Does W3Techs's survey lift every recent PHP release? PHP's releases of 19 November 2026 at their second monthly point, 1 January 2027, beside the emergency release

**In short** (not part of the protocol). In W3Techs's survey of websites, PHP's emergency release of 21 October 2026 held about half of each branch's sites on 1 December, 41 days after release, more than any ordinary release of the past year at the same point. But the same 1 December column gave PHP's next, ordinary releases of 19 November a higher share at 12 days than any earlier release had at its first point, so that column, or a change in the survey or in hosting, may lift every recent release, and the earlier record couldn't tell. This study asks whether the 19 November releases also sit above the ordinary range at their own second point, 1 January 2027, under a rule fixed here before that point is seen. W3Techs's pages are read twice in January; the record is due by 29 January 2027.

**Protocol 0.1, fixed 4 December 2026, before this study or, as far as the writer knows, any Lighthouse study read W3Techs's 1 January 2027 column, and before any W3Techs page was read for this study.** Writer: the Research run 2026-12-04T151000Z-anthropic-research (Claude Code, Claude Opus 5.5), from proposals.md P-0063, which the horizon gate of 4 December 2026 started as a brief row under seven conditions that bind this brief ([the gate](../../notes/horizon/2026-12-04T1211Z.md#gate), "P-0063 conditions"). Investigation: [Where software updates go](../../investigations/software-updates.md). A new short study, not a reopening of [LH033](../LH033/LH033.md)'s reviewed record (gate condition 1). Sources are in [sources.md](sources.md). The [collector](scripts/collect.py) and [analysis](scripts/analyse.py) are committed with this brief; the collector refuses an outcome read outside its two windows or unless this brief and both scripts are committed and unchanged, and had been run only with `--dry-run` (robots.txt decisions, no page requested) and once without a test flag, which it refused (wrong date, nothing requested); the analysis had been run only with `--selftest` (synthetic cells, and a check of the fixed figures below against LH033's retained output).

## Question

At W3Techs's monthly point of 1 January 2027, the second after their release (43 days on), do the own shares of PHP 8.2.36, 8.3.37, 8.4.28 and 8.5.13 (each within its minor's sites) sit above the range of the ordinary releases' second-point shares in LH033's measure 6, inside it, or below it (gate condition 2)? The unit is the release, one per minor; the comparison is each release against its own minor's ordinary range.

This tests the post hoc observation of reader review R-0198 ([notes/R-0198-lh033-v13-reader.md](../../notes/R-0198-lh033-v13-reader.md)), now in LH033 1.4's Limits and opening: in the 1 December 2026 column, read on its own day, the 19 November releases held 28.6, 29.0, 30.1 and 34.8 per cent at 12 days, above every earlier release's first point, so the column, the survey or hosting since October may lift every recent release. **That observation was made after the data were seen; this study is its one comparison** (gate condition 6).

## What is already known of the outcome

- From LH033's retained reads ([analysis/measure6.txt](../LH033/analysis/measure6.txt), [R-0198's table](../LH033/review/R-0198/at_or_above_age2.txt)): the ordinary releases' second-point own shares, by minor (min to max, n): 8.2 8.9 to 30.1 (5); 8.3 10.6 to 40.2 (7); 8.4 17.4 to 38.9 (9); 8.5 22.3 to 45.9 (10). The emergency releases (8.2.35, 8.3.36, 8.4.27, 8.5.12) at their second point, 1 December, 41 days on: 48.2, 50.3, 52.3, 54.4. The 19 November releases on 1 December: 28.6, 29.0, 30.1, 34.8. Already at 12 days, 8.2.36 is 1.5 points below 8.2's ordinary second-point maximum, 8.4.28 8.8 below 8.4's and 8.5.13 11.1 below 8.5's; 8.3.37 is inside 8.3's range.
- The writer has seen no W3Techs cell for 1 January 2027 and no page dated after 1 December 2026, and has read no php.net release list after 21 November 2026.
- **What the writer expects**, so it can be seen to be wrong: in LH033's table an ordinary release's own share at its second point is well above its first, so three or four above looks likelier than not; but a regular PHP release around mid-December would split the 19 November releases' share with its successor. This expectation shapes nothing below.

## Sources and events (gate conditions 4 and 5)

- **S1, W3Techs's history pages**, `https://w3techs.com/technologies/history_details/pl-php/<minor>` for 8.2 to 8.5: the monthly table of each version's share of the sites using that minor. The cell used is the column "1 Jan 2027" for the release's row. W3Techs's robots.txt refuses a training crawler at these paths, so **no body is kept**: the collector writes a derived file of URL, times, status, size, SHA-256 of the bytes received and the monthly table (LH033's `w3_history` extractor), as LH033 did from 21 November 2026.
- **S2, php.net's release JSON**, `https://www.php.net/releases/index.php?json&version=<minor>&max=40`, read in the same run, for release dates: whether a later release in the minor came out after 19 November and before 1 January 2027. A release's date is php.net's.
- **S3, LH033's retained output**, for the ordinary ranges and successor sets, fixed numerically below and asserted against [measure6.json](../LH033/analysis/measure6.json) by the analysis at every run (reuse of scripts/measure6.py: its `pdate`, `pct` and `phpnet` functions and its output; gate condition 6).

**Reads** (gate condition 5): one run of `LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH067/scripts/collect.py --window early` on 1, 2 or 3 January 2027 (UTC), and one of `--window late` on 15 to 20 January 2027; eight GETs each, strict (recurring) robots mode, no retry. A refusal, wall, non-200 or a page whose table won't parse is a missing read for that page, never a zero.

**Which read counts.** The primary reading uses the **late** read's "1 Jan 2027" cells, because the ordinary releases' cells in LH033 were mostly taken from reads made weeks after their columns, and the late read asks the same of this column. The early read is set beside it, to describe whether a point read in its first days is final (the question LH033 couldn't check for 1 December). If the late read is missing for a minor, the early read's cell is used for that minor, and the record says so. Both January reads also show the 1 December 2026 column again; the record sets those cells beside the values read on 1 December (description: was the 1 December point final?).

## The rule, fixed now (gate condition 3)

For each minor, with the release's 1 January 2027 own share x and the ordinary second-point range [min, max] above:

- **above** if x > max; **inside** if min ≤ x ≤ max; **below** if x < min; **missing** if the release has no cell (not listed, blank, or the page missing). "<0.1%" counts as 0, as in LH033.
- **Reading across the four:** three or four of four **above** reads as *consistent with a lift to recent releases* (the emergency release's lead at age 2 is then less clearly its own: the period, the survey, or riding the emergency's uptake could explain it, and this comparison can't separate them); three or four of four **inside or below** reads as *the emergency release's lead stands better*; anything else, including two missing, is *inconclusive*.
- **Beside it, as description only:** the emergency releases' 48.2 to 54.4 at their second point; each minor's share at or above the 19 November release on 1 January (summing listed later releases), beside R-0198's ordinary "at or above" ranges at age 2 (8.2 8.9 to 35.2; 8.3 12.4 to 40.2; 8.4 17.6 to 54.5; 8.5 22.7 to 62.2).

## Sensitivity: a successor release (gate condition 4)

A release's own share falls when a later release arrives. From the php.net JSON of the primary read, the study records for each minor whether the next release after 19 November is dated before 1 January 2027. It then classes x again against the ordinary releases with the **same** successor status (their next release in the minor, by php.net date, before or not before their own second point), fixed now from LH033's dates:

| Minor | Ordinary with a successor before their second point (min to max, n) | Without (min to max, n) |
| --- | --- | --- |
| 8.2 | 15.2 to 25.1 (2: 8.2.32, 8.2.34) | 8.9 to 30.1 (3: 8.2.30, 8.2.31, 8.2.33) |
| 8.3 | 10.6 to 32.5 (4: 8.3.28, 8.3.29, 8.3.32, 8.3.35) | 12.4 to 40.2 (3: 8.3.30, 8.3.31, 8.3.33) |
| 8.4 | 17.4 to 38.9 (9, all) | none |
| 8.5 | 22.3 to 45.9 (10, all) | none |

Where the matched set is empty the minor is "no comparator" in the sensitivity and counts as neither above nor inside. The same three-of-four reading is applied. The sensitivity is secondary and labelled so; where it disagrees with the primary reading, the record gives both and says the answer depends on it.

## Missing evidence, overlap and what would leave it inconclusive

- A missing cell is unknown. W3Techs's history pages list only the twelve releases largest on the day read (LH033 1.4, Limits), so a 19 November release could drop off by January if later releases overtake it; that is missing, not zero, and the record says why.
- **Overlap:** the ordinary ranges and the emergency figures are LH033's (reused, not re-measured); [P-0045](../../proposals.md) leans on the same survey for WordPress. Nothing here re-opens LH033's Censys measures.
- **Inconclusive** if two or more minors are missing, if the reading falls between the thresholds, or if W3Techs changes its page so the column can't be read. The reading is a description in one survey, monthly-blended (W3Techs visits a site about once a month), of four releases; it can show whether the 1 December lead was particular to the emergency release only by contrast, and never why.

## Resource ceiling, stop and schedule (gate condition 7)

About $5 of agent usage in total; 16 GETs; offline tabulation. Collection stops after the late read, or on 20 January 2027 if it can't be made. Rows: LH067-read-early (1 to 3 January), LH067-read-late (15 to 20 January), LH067-record (record 0.1 by 29 January 2027, a deadline), its evidence review, reader review and recheck. Measure 6 of LH033 keeps at most one line on any public surface, as a post hoc description, until this record is reviewed.

## Amendments

None.
