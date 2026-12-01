# R-0199: recheck of LH033 version 1.4

A fresh agent (Opus 5.5, a subagent of the Research run of 1 December 2026) read once what version 1.4 wrote to resolve the reader-and-inference review (notes/R-0198-lh033-v13-reader.md). Version 1.3 is at commit f6f2c2e; version 1.4 was uncommitted in the working tree when read. No network was used.

## What was checked

Read: R-0198 in full with its resolution section; `git diff` of studies/LH033/LH033.md against f6f2c2e; analysis/measure6.txt and measure6.json (`m4_monthly_1_dec_2026`, per-branch summaries, the 8.5.0 exclusion); review/R-0198/at_or_above_age2.txt (parts 1 and 2); the record's Findings paragraph on missing releases and 8.5.0 (line 125) and Limits.

Every changed sentence was set against the data:

- 19 November releases at their first point, 1 December, 12 days on: 28.6, 29.0, 30.1, 34.8 (`m4_monthly_1_dec_2026`). Exact.
- Emergency at its first point, 11 days on: 10.1, 11.5, 15.4, 22.8; at its second: 48.2, 50.3, 52.3, 54.4. Exact.
- Ordinary first-point maxima at any gap: 8.0, 11.6, 15.9, 22.8 (measure6.txt summaries). Exact; the 19 November figures exceed each, so "above every listed ordinary release at its first point" holds.
- "At or above" at age 2: emergency 76.8, 79.3, 82.4, 89.2 against ordinary maxima 35.2, 40.2, 54.5, 62.2 (at_or_above_age2.txt, part 1). Exact.
- First point: emergency above the ordinary range in 8.2, inside it in 8.3 (11.5 against a maximum of 11.6) and 8.4 (15.4 against 15.9), equal to the maximum in 8.5 (22.8). The Answer said this; the opening said only "within the ordinary range in two branches" (fixed, below).
- 8.5.0 at its second point, 1 January 2026: 93.3, above 54.4, so "counted, 8.5.0 would be above the emergency release" is right; Findings already records that the exclusion was applied with the table in view.
- Proposal: second-point ordinary ranges 8.9 to 30.1, 10.6 to 40.2, 17.4 to 38.9, 22.3 to 45.9 match measure6.txt; 19 November to 1 January is 43 days, 21 October to 1 December 41; the release names 8.2.36, 8.3.37, 8.4.28, 8.5.13 match the php.net lists in measure6.txt.

Fairness of the alternative: the record now says the 1 December column, a change in the survey or in hosting since October, or the 19 November releases riding the emergency's uptake could each explain the pattern, and that the comparison can't tell them apart. It neither claims the period explains the lead nor keeps "fits wider or faster uptake". That is stated fairly. Post hoc labels: measure 6 stays post hoc with its one comparison; the 19 November observation is labelled post hoc, made by the reader review after the table was seen, with its one comparison named; the day-gap reading stays an extra look, not a test. No sentence reads as cause; "assigns no cause" stays. Absolutes ("every", "any") each carry their set and window (listed releases, the year from October 2025, the first or second monthly point). British English; no em or en dashes in the record.

## Changes made (not sent to another reader)

1. Opening: "within the ordinary range in two branches" became "within the ordinary range in two branches and level with the highest in a third", matching the Answer and measure6.txt (8.5's 22.8 equals the ordinary maximum).
2. Opening: after "a choice made with the table in view", added "(a minor's first release starts with nearly all its sites)", so the exclusion's structural reason sits beside its post hoc label and "holds only because" isn't read as a convenient omission.
3. Measure 6 interpretation: "rules out one explanation" became "rules out, among the releases the pages list, one explanation"; at_or_above_age2.txt shows unlisted successors (8.4.18 after 8.4.17, 8.5.3 after 8.5.2), so the check can't cover releases the pages don't list.
4. Measure 6 interpretation: the source for the ordinary first-point maxima "at any gap" pointed to at_or_above_age2.txt part 2, which lists only releases whose first point fell 2 to 17 days on; it now points to analysis/measure6.txt, with part 2 cited for the releases by gap.
5. Next, the proposal: the "well above" branch said the emergency's lead would "more likely" belong to the period or the survey, while placing the riding-the-uptake caveat on the "inside" branch, where riding would not apply (it would lift the 19 November releases, not lower them). Reworded so that sitting well above makes the lead "less clearly its own", with the period, the survey and riding named and not separable, and sitting inside leaves the emergency's lead standing better.
6. Review-status lines: the opening, measure 6's heading, Limits (both the measure 6 entry, where a missing comma was also restored, and "Reviewed to version 1.2"), and Next now say the recheck is done and cite this note.
7. Corrections, version 1.4 entry: a sentence listing these recheck changes, with "No figure or conclusion changed."

Not changed: the opening is long for an "In short" paragraph; every clause in it was asked for by R-0198 and cutting it is a release-round choice, not a recheck fix. R-0198's resolution section still says the resolution waits for its recheck, which was true when written and is left as history. README.md's stale PHP paragraph was handed to the Editor role by the resolution and is outside this recheck. No other surface (investigation page, programme.md) was checked for review-status wording.

## Verdict

Cleared for version 1.4. No must-fix items outstanding. Measure 6 may be summarised as the resolution says: at most one line, as a post hoc description of one survey column, with the 19 November releases beside it.
