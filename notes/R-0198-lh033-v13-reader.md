# R-0198: reader review of LH033 version 1.3, stage one

Read: lines 1 to 24 of studies/LH033/LH033.md (header, "In short", Answer). README.md has no section headed "Current focus" on 1 December 2026; its nearest, "The watch", still describes the week-one reading (28 October, 24.4 million on unfixed branches) and says nothing of the day-30 or W3Techs figures, so it was not used as the reader's text.

## What a reader would believe, written before reading the record

Principal finding, said back: a month after PHP's emergency fix, Censys counted roughly three quarters to nine tenths of version-reporting PHP services in each fixed branch as patched, almost all of it within two weeks; and over half of version-reporting services, 22.5 million, ran branches PHP no longer fixes.

Observed: Censys's daily patched shares per branch (78, 75, 87, 92 per cent on day 30); fast rises to day 14; W3Techs's monthly share for the emergency release, 48 to 54 per cent on 1 December.

Explained: the late rise in shares in three branches comes mostly from fewer services being counted, not more patching; why the count shrank is unknown. The PHP versus Python crossing is put down to units (stock against flow), not speed.

Caused what: nothing is claimed as a cause. A reader might still come away thinking the emergency release spread faster among websites than ordinary releases, since "above every ordinary release" reads like that, despite the warning.

Limits a reader would notice: shares are floors (distributions backport without changing versions); 62 per cent of services report no version; the W3Techs comparison was chosen after some data was seen and cannot show speed; the two predictions are post hoc and Test A adds little; the newest parts have had an evidence review only, and nothing is released. A reader may be unsure what "branch", "minor" and "measure 6" mean, and "six missing" is unexplained.

## Stage two: against the record

Read: studies/LH033/ (record in full, brief with amendments, measure6.py and its output, the 1 December history files), investigations/software-updates.md, programme.md's Next. Calculation: studies/LH033/review/R-0198/at_or_above_age2.py, output at_or_above_age2.txt beside it (offline, reuses scripts/measure6.py's loaders).

### What the round establishes

The Censys reading a reader takes from the opening matches the record: the day-30 shares, the early rise, the late rise in three branches coming from shrinking counts, the floor, the unfixed tail. Measure 6's figures reproduce from the retained files. At its second monthly point the emergency release held more of its minor's surveyed sites than any listed ordinary release held at its own second point. That still holds when each release is read as "at or above" (the release plus later ones), which removes the effect of a successor taking sites: the emergency gives 76.8, 79.3, 82.4 and 89.2 per cent, and the highest ordinary releases give 35.2, 40.2, 54.5 and 62.2 (at_or_above_age2.txt, part 1). So the lead doesn't come from erosion by later releases.

### Material claim problems

1. **The record never tests its main alternative, and the data it already holds points to it.** Passages: the opening, "above every ordinary PHP release of the year before that the survey lists, at the same age, in every branch", and the Findings, "which fits wider or faster uptake but can't separate that from how the survey visits". A reader takes this to mean the emergency release was taken up unusually. But the regular releases of 19 November, a later scheduled release on the same survey, held 28.6, 29.0, 30.1 and 34.8 per cent at their first monthly point, 12 days after release (measure6.json, `m4_monthly_1_dec_2026`). That is above the emergency's 10.1 to 22.8 per cent at 11 days, and above every ordinary release at its first point at any gap (highest 8.0, 11.6, 15.9 and 22.8; at_or_above_age2.txt, part 2). The emergency's age-2 figure and that jump both sit in one column, 1 December, read on its own day. So the measurements can be correct while the reading that the emergency release itself spread unusually is wrong. The survey's 1 December column, or a change in hosting after October, could lift every recent release. Whether the 19 November releases are being pulled along by the emergency can't be separated here either. Resolution: say this in the measure 6 interpretation and in a clause of the opening and the Answer. A line along these lines would do: "the next regular release, on 19 November, was on 29 to 35 per cent of sites 12 days later, higher than the emergency release at the same age, so the lead may belong to the period or to the survey's 1 December column rather than to the emergency". And drop "fits wider or faster uptake" unless that clause sits beside it.

2. **The opening's "above every ... in every branch" leaves out two conditions that the record states.** Amendment 1 fixed two ages. At the first point the emergency release was inside the ordinary range in 8.3 and 8.4 (Answer, line 23), and the opening reports only the second. The 8.5 result also depends on leaving out 8.5.0, a choice made with the table in view (Findings, line 125; absent from the opening and the Answer). Resolution: in the opening, add "at the first point, 11 days on, it was within the ordinary range in two branches". In the Answer, add the 8.5.0 dependency.

3. **An assumption that drops out of the opening (smaller).** "Nearly all of that came in the first two weeks" reads as services updating then. But "patched" probably includes services first seen already fixed (Limits, line 150), and branch totals grew from day 7 to day 14 by 320k to 412k in three branches (Findings table). Resolution: a clause in the opening, such as "counted patched, which probably includes services first seen already fixed".

### Readability

- In the opening, say "the emergency release's own share of the sites W3Techs counts on its branch", and explain "monthly point" once.
- "Can't separate that from how the survey visits" is unclear, because every release meets the same visits. The confounds the record actually names are the gap in days, successors taking sites, and now the period. Name them.
- README.md has no "Current focus" section. Its PHP paragraph still gives the week-one figures (24.4 million on 28 October), not the day-30 ones.

### Next step

Don't release or summarise measure 6 as it stands. Resolve problem 1, then have the recheck already scheduled read it once. After that, give it at most one line on the investigation page, worded as a post hoc description of one survey column. The 19 November observation turns the post hoc day-gap reading into a sharper, testable question: does W3Techs's 1 December column lift every recent release? The 1 January 2027 point would show it, with 19 November at age 2 against the emergency's 1 December figures and their ordinary range, if a brief fixed before that read named the comparison. That is cheaper and more telling than a new outward question, and it bears directly on P-0045, which leans on the same survey for WordPress. Otherwise the investigation can rest on this record.

### Combined disclosure check

Clears. Aggregate version shares from public surveys; read together with the linked records and summaries, they name no host, person or method.
