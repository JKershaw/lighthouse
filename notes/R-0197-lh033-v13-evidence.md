# R-0197: evidence review of LH033 record version 1.3 (measure 6, measure 4's 1 December point, test A wording)

**In short.** A fresh agent checked the additions in LH033's record version 1.3 (commit 796f20c) against the retained W3Techs history pages and php.net's release lists, with its own script. Every measure 6 figure and every 1 December measure 4 share reproduced. Four disclosure problems were fixed in the record: why six releases are missing (the history pages list the twelve releases largest on the day read, which the pages themselves show) and so that the direction of any bias from leaving them out is unknown, not upward as the record said; fourteen releases, not two, with cells before their php.net dates; the 8.5.0 exclusion's effect on 8.5's result; and the 1 December cells being read on the day itself. Verdict: cleared, with no must-fix items outstanding; the reader-and-inference review and recheck follow.

Reviewer: a subagent of the Research run of 1 December 2026 (Claude Code, Opus 5.5, as reported by the harness). Read 1 December 2026. A second agent's agreement is a review contribution, not independent confirmation. No network reads; all inputs retained in the repository.

## What was read

- studies/LH033/brief.md in full, with amendment 1 (measure 6), amendment 2 (tests A and B) and the amendment of 21 November (derived files).
- `git diff 796f20c~1 796f20c -- studies/LH033/LH033.md`, and the record as it stands.
- The retained data: every `w3techs-history_details-8.{2,3,4,5}.derived.json` under studies/LH033/data/read-*/ (seven reads, 25 October to 1 December 2026), the details pages' derived files for the row check, and php.net's release JSON from the reads of 25 October and 21 November (`phpnet-releases-*.raw.gz`).
- studies/LH033/analysis/measure6.{json,txt}; scripts/measure6.py only replayed, not used to compute.
- For consistency: investigations/software-updates.md (LH033 and LH039 lines), programme.md (Next, LH033 passage), articles/a-week-after-two-fixes.md (version 2.0; W3Techs paragraph and the predictions paragraph).

## Reproduction

The script is notes/R-0197-lh033-v13-evidence.py, written from amendment 1's text; its output is notes/R-0197-lh033-v13-evidence.out.txt. Run `python3 -I notes/R-0197-lh033-v13-evidence.py` from the repository root.

- php.net: the two reads agree on every common version's date; the last adds only 8.2.36, 8.3.37, 8.4.28 and 8.5.13 (19 November 2026), each tagged `security`.
- Window 1 October 2025 to 30 September 2026: 5, 8, 13 and 12 releases in 8.2 to 8.5, 37 once 8.5.0 is left out; 31 listed, 6 never listed (8.3.27, 8.4.14, 8.4.15, 8.4.16, 8.4.18, 8.5.3). No monthly cell differs between reads.
- Medians and ranges match the record exactly: age 1, 0.6 (0.0 to 8.0), 3.9 (0.1 to 11.6), 9.7 (0.0 to 15.9), 15.8 (0.1 to 22.8); age 2, 15.2 (8.9 to 30.1), 28.6 (10.6 to 40.2), 26.5 (17.4 to 38.9), 29.8 (22.3 to 45.9). Emergency release 10.1/48.2, 11.5/50.3, 15.4/52.3, 22.8/54.4; ordinary releases above it at age 1: 0, 1, 3, 0 (one equal in 8.5); at age 2: none; age-2 margins over the highest 18.1, 10.1, 13.4, 8.5. Day gaps 2 to 30 and 33 to 61; emergency 11 and 41. The four releases at 11 to 14 days (8.3.28, 8.2.30, 8.3.29, 8.5.1) had 3.9, 0.4, 0.4 and 6.6.
- Measure 4, 1 December: 48.2 + 28.6 = 76.8; 50.3 + 29.0 = 79.3; 52.3 + 30.1 = 82.4; 54.4 + 34.8 = 89.2. Match.
- A first pass of my script counted each page's last column as a monthly point; it is the read's own date (25 Oct, 2 Nov and so on), not the 1st of a month, and the record's script rightly leaves it out. Restricting to 1st-of-month columns gave the figures above. On 1 December the read's own date and the monthly point are the same column.
- scripts/measure6.py replayed to output identical to the retained measure6.txt.

## Method against amendment 1

The measure follows the amendment: php.net dates, window, first and second monthly points after the release date, median with range and count by branch, the emergency releases at the same ages, missing counted as missing. Deviations and how the record handles them:

1. **The history pages don't list "patches above 1 per cent in a month".** The record disclosed 12 rows per page and inferred the twelve largest "of the moment". I checked it: on all 28 page reads the rows are in descending order of the read-day column, and on all 24 reads that also kept the details page they're the same set as that page's top twelve. So the rows are chosen by share on the day read. The six missing releases, all dated 23 October 2025 to 12 February 2026, were at 0.4 to 0.7 per cent on 25 October 2026. **Found:** the record's reading that "a release that left the table early is likely one that never gained much, [so] leaving them out may raise the ordinary medians" has no support. They're missing because of their share a year on, which says nothing about their share at ages 1 and 2. **Changed:** the paragraph now states the check and says the direction of bias is unknown, and Limits and Not checked follow it. The headline claim already says "listed", so it stands.
2. **8.5.0 excluded.** This is a fair reading of "patch release", but it was applied with the table in view, and 8.5's age-2 result depends on it (8.5.0 had 93.3 per cent at its second point). **Changed:** the record now says both.
3. **Releases before php.net dates.** The record named two, both outside the window. The data hold fourteen: eleven ordinary releases inside the window, all at "<0.1%" except 8.5.2's 0.1% (8.2.30 at three points, up to two and a half months early); 8.5.0 at 100 per cent on 1 October and 1 November 2025; and the two already named. None enters a figure, because ages come from php.net. **Changed:** the Limits bullet names all of them, and the measure 6 limit's "two" becomes "fourteen".
4. **Ages in days differ across releases** (2 to 30, 33 to 61). The record already discloses and discusses this, and labels the extra 11-to-14-day look post hoc and outside the amendment. No change.
5. **1 December read on the day itself.** Daily columns move (8.2.35 was 10.1 at the 1 November point and 10.7 on 2 November). The 1 November point didn't change across later reads, but no read was taken on a 1st. **Changed:** a clause added to the measure 6 limit.

## Labels, absolutes, cause

- Post hoc: the In short ("chosen after some of the data was seen"), the Answer, the Findings heading and Limits all label measure 6 post hoc, with its one comparison named. The day-gap look is labelled as an extra, untested look, and Next says no brief tests it. The comparison count is right.
- Absolutes: the In short's "above every ordinary PHP release of the year before that the survey lists, at the same age, in every branch" holds for listed releases, age 2, the window, with 8.5.0 not counted as ordinary. The Answer's "above every listed ordinary patch release's share at that age in the year from October 2025 (31 listed, 6 missing)" holds. "48 to 54 per cent" holds.
- Cause: nothing reads as cause. The interpretation paragraph says the result "fits wider or faster uptake but can't separate that from how the survey visits". I added a clause that the September releases' second point (1 November) came after the emergency releases began taking sites from them, an erosion the comparison carries.
- Test A wording: it matches LH034 1.1, R-0133 and the released piece ("passed ... but tells us little"; neither side plain uptake). Test B is unchanged in substance.

## Consistency

Version 1.3 adds no public claim. The investigation page and programme.md still describe version 1.2, and nothing in 1.3 contradicts them. programme.md already says test A "adds little" and that the next version aligns the wording. The released piece's W3Techs figures (43.9 to 65.8 per cent on 21 November, "still climbing") fit the 1 December 76.8 to 89.2. LH039's line on the investigation page sets WordPress beside PHP in the same survey branch by branch, and measure 6 doesn't touch it. When measure 6 reaches a public surface, the release round should carry "listed", the post hoc label and the lagged-view caveat, and drop any upward-bias reading of the missing releases.

## Changes made to studies/LH033/LH033.md

1. In short: the review-status sentence now includes the test A rewording among the new material, and says the new material has had an evidence review only.
2. Measure 6 heading: "unreviewed" became "evidence review only".
3. The 8.5.0 sentence: added that the exclusion was applied with the table in view and that 8.5's age-2 result depends on it.
4. Interpretation paragraph: added the clause on the September releases' second point falling after the emergency releases.
5. "How the table was built": replaced the row inference with the check (descending by the read day, the same as the details pages' top twelve), named the six missing releases and their dates and shares, and replaced the upward-bias reading with "direction unknown".
6. Limits, the releases-before-dates bullet: now names all fourteen.
7. Limits, the measure 6 bullet: the cause of the missing releases, "fourteen", the 1 December same-day read, and the review status.
8. Limits, the review-status bullet and Not checked: updated.
9. Next: the evidence review is done; the reader review and recheck remain.
10. Corrections: the version 1.3 entry lists these changes. No figure changed.

## Verdict

**Cleared.** Every figure reproduced, and the method matches amendment 1, with its deviations now disclosed and labelled. No must-fix items are outstanding. The reader-and-inference review should look at whether the In short's survey sentence is clear to a reader who doesn't know what "the same age" in monthly points means.
