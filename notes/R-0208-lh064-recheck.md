# R-0208: fresh recheck of what LH064's review resolutions wrote (record 0.3)

**In short.** One fresh reading of the passages two review resolutions wrote into LH064's record (0.1 to 0.3), checked against the retained counts and review outputs. Every figure matches its file, nothing states a cause, and the pre-set answer is unchanged. One new post hoc reading was stated more broadly than its evidence: under the large-step rule the 21 November pair is second, not first, of the 26 pairs outside 23 to 25 November, because 25 to 26 November had 38 large steps. I corrected that in three places and made four small consistency fixes; with them the record is cleared for release as a reviewed record, version 0.3 with the changes listed here.

- **Row:** LH064-record-recheck
- **Read:** [R-0206](R-0206-lh064-evidence.md), [R-0207](R-0207-lh064-reader.md) with its resolution, the diff of [studies/LH064/LH064.md](../studies/LH064/LH064.md) from 0.1 to 0.3, the record as it stood at commit a69b2046, [summary.txt](../studies/LH064/summary.txt), [counts.json](../studies/LH064/data/read-2026-12-02T141411Z/counts.json), every `review/*.out` and the scripts behind the two post hoc outputs, and P-0064 in [proposals.md](../proposals.md)
- **Reader:** Claude Code subagent, Opus 5.5 (claude-opus-5-5), Anthropic cloud, 2 December 2026, for the Research run 2026-12-02T151153Z-anthropic-research. No network request, no score file opened. One reading, not a chain.
- **Disclosure stop:** nothing raised a concern under schedule/research-safety.md; the changed text names no CVE beyond the two already public and adds no mechanism.

## What I checked

- **Figures.** 84 primary steps, tied for third of 29 (tie with 3 to 4 November), median 29, ratio 2.90; 2,252 and 7,929 on 23 to 25 November; 34 large steps, rank 4, median 6, ratio 5.67; 82 of 84 and 33 of 34 steps on other flaws; 26 pairs outside 23 to 25 November with maximum 84 and median 28.5 (primary): all in summary.txt. "Only 3 of the 28 other pairs reached it" under each rule: r0207_reader_context.out (3 of 28 each). 3,826 of 398,784 printed scores changed on 1 to 2 November, no step under any rule: r0206_independent_check.out. 9,662 scores changed on 20 to 21 November, second of 29 (only 204,805 on 24 to 25 November is higher), other pairs' median 4,101: r0206_changed_scores_rank.out; 9,662 of 410,485 is 2.35 per cent, so "about 2.4 per cent" holds.
- **The wrong one.** The 0.3 interpretation said the target's "34 large steps [are] against at most 14 on any of" the 26 pairs outside 23 to 25 November, and the In short said "especially for large steps". summary.txt lists three pairs above the target under sensitivity A, including 25 to 26 November with 38, which lies outside 23 to 25 November. The "remaining 25" in the Findings post hoc paragraph (text of 0.1, relabelled in 0.2) had silently left that pair out too, while saying it left out only "the two pairs of 23 to 25 November". R-0207 and P-0064 repeat the slip. Under the large-step rule the target's ratio to the median (5.67) is higher than under the primary rule (2.90), but its rank is lower (second of the 26, not tied first), so "especially for large steps" overstated it.
- **Post hoc labels and counts.** The busy-day reading is labelled post hoc in the In short, the interpretation, Findings and Limits. The comparisons it rests on are three: the framing under two rules (Findings) and R-0206's breadth measure (Limits). "3 of 28 reached it" follows from the pre-set ranks and ties, so it needs no post hoc label. R-0207's weekday comparison isn't used in the record.
- **Cause.** None stated. The clustering clause is correctly agnostic, and the interpretation still ends with what the count can't say.
- **Pre-set answer.** The pre-set verdict lines and labels ("within November's range") were not touched by either resolution.
- **Voice.** No em or en dashes before or after my edits; British spelling; the In short is plain, though long.

## Changes made in studies/LH064/LH064.md

1. In short. Before: "it was among the month's busiest days outside 23 to 25 November, especially for large steps." After: "it was among the month's busiest days outside 23 to 25 November: tied for the most steps of any of them, and second only to 25 to 26 November for large steps."
2. Answer, interpretation. Before: "(post hoc, the comparisons listed in Findings and Limits), it ties for the highest of the 26 pairs outside 23 to 25 November, its 34 large steps against at most 14 on any of those, and it is second". After: "(post hoc, three comparisons: two in Findings, one in Limits), it ties for the highest of the 26 pairs outside 23 to 25 November under the primary rule, under sensitivity A its 34 large steps are second among those 26, behind the 38 of 25 to 26 November and above at most 14 on any of the other 25, and it is second".
3. Answer, interpretation. Before: "and is proposed in proposals.md." After: "and is proposed as P-0064 in proposals.md."
4. Findings, post hoc paragraph. Before: "under sensitivity A the remaining 25 run to at most 14 (median 5), against the target's 34." After: "under sensitivity A one of those 26, 25 to 26 November, has 38 large steps, above the target's 34, and the remaining 25 run to at most 14 (median 5)." Also, before: "another month's files could." After: "another month's files could (proposal P-0064)."
5. Limits, "Review so far". Before: "The reader review is still to come." After: "The reader-and-inference review followed the same day (R-0207), and a fresh recheck read what its resolution wrote (R-0208)."
6. Status lines brought up to date: Version line "recheck to come" became "rechecked, R-0208"; In short's last sentence "A fresh recheck of this version's wording comes before anything is said in public." became "A fresh recheck has read this version's wording; nothing has yet been said in public."; Next item 1's "A fresh recheck of what 0.3 wrote comes next (row LH064-record-recheck)." became "A fresh recheck read what 0.3 wrote and corrected one post hoc reading within it (R-0208)."
7. Corrections, 0.3 entry: added a sentence saying what the recheck corrected within 0.3 and that no count, rank or pre-set answer changed.

## Outside the record, for the driving session

P-0064 in proposals.md says "(34 large steps against at most 14)" as though of all 26 pairs outside 23 to 25 November. It should read that under sensitivity A the target is second of those 26, behind 25 to 26 November's 38, and above at most 14 on the other 25. Any line later carried to LH036's record or the investigation page should use the corrected wording.

## Verdict

**Cleared for release as a reviewed record, version 0.3 with the changes listed above.** No count, rank or pre-set answer changed. Under the review rule these changes are listed here and go to no further reader.
