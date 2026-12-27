# R-0359: the shortened notices on Two days for most, checked against the records

**In short.** Every figure in the shortened notices matches the retained data, and the old notices are kept whole near the end of the full piece. Two passages need new wording before release: the notice about litellm doesn't say that it uses the first count, and the full-text section says it runs newest first, which it doesn't. The site change hides no revision that its page doesn't list.

kind: review
date: 2026-12-27
reviewer: Claude Opus 5.6 subagent (claude-opus-5-6, as its harness reports), evidence review. It did not write the text or use the network.

## What was checked

The uncommitted version 1.7 of [the full piece](../articles/two-days-for-most.md) and [its short form](../articles/short/two-days-for-most.md), the change to site/_includes/piece-top.njk, and the reordered header lines in the two forms of The lead was a few libraries. The calculations are kept as [code](../studies/LH011/review/v17_notices.py) and [output](../studies/LH011/review/v17_notices.txt).

- **Rebuilt from the retained daily counts.** On the first count, 26 of 37 libraries; on package files, 23 of 37, with 28 read and nine carried over. litellm's six releases at half in the month read, all on 1 May 2026 only, on the first count. A larger share a month on than on the day after for 378 of 418 releases, by a median of 4.1 points over releases and 3.7 over libraries, so "about four" holds.
- **Recounted from the records' release and library tables.** In [LH012](../studies/LH012/LH012.md): 28 of 32 libraries, 339 of 355 releases, and old Pythons as most of the older downloads in three of 37 and fewer than half in 32. In [LH014](../studies/LH014/LH014.md): 80 libraries drawn in each group, 25 of the 52 and 9 of the 35 that released.
- **Read against the record.** What the log counted until 24 August 2026 ([LH070](../studies/LH070/LH070.md)); how close many libraries sit to half, and an interval that includes half ([LH072](../studies/LH072/LH072.md)). The reading of boto3's and aiobotocore's downloads keeps its label as made after the counts.
- **The full text.** Compared by machine with commit ef2b14e: five entries for five notices, three identical and two differing only in the declared pointers. Both new pointers are right. Outside the notices, the new header line, the new section and the end matter, neither page's text changed.
- **The short form's old notices.** Nothing they said is lost from both pages.
- **Pointers and version lines.** "In the notices above" in the body still points at the notices, and the links to the full text reach its heading in the built site. Version 1.6 is at ef2b14e, and "no figure changed" is true. The colophon already names R-0360 and R-0361, which don't exist yet, so it is true only once they do.
- **The site change.** All 34 built pages that show a revision box were read; 21 have more than one header revision. Every one is in its page's own revision history, every page with more than one links to it, and no header has an older date above a newer one.

**Combined disclosure:** clears.

## Must fix

1. **Full piece, notice of 29 September, late evening.** "All six did so on one day, 1 May 2026, and none was at half on any later day we read." This is true of the first count only. On package files, 15 of litellm's 46 releases reached half within two days, on dates from 25 April to 1 August. The old notice left this out too, but the old notice of 25 December, just above it, gave the 15; the short one doesn't. Replace with: "On the first count, all six did so on one day, 1 May 2026, and none was at half on any later day we read."
2. **Full piece, opening of the full-text section.** "in full, newest first, with two pointers changed" is wrong about the order: the last two entries are both of 29 September, and the afternoon one comes after the earlier one. Replace "in full, newest first, with two pointers changed to fit their new place" with "in full and in the same order, with two pointers changed to fit their new place". Keep the order, because "in the last entry here" depends on it.

## Suggestions

1. **Both pages, notice of 25 December.** It now reads as if shares only fell. After "not 26.", add: "litellm moved the other way: 15 of its 46 new versions reached half, where we'd found none, though that's still not most." The body says so already.
2. **Both pages, first notice of later evidence.** "downloads from old Pythons" is vaguer than the measure, and than the short form's old wording. Use "downloads from Pythons too old for a newer version".
3. **Both pages, notice of 25 December.** "the shares a month on ... haven't been recounted" has an exception: LH072 recounted day 30 for one release each of cryptography, pyjwt, starlette and urllib3. Use "nearly all the shares a month on".

## What was not checked

The download log and PyPI's post were not read again. LH012's and LH014's figures were taken from their release and library tables, not rebuilt from daily counts. The site was not rebuilt or looked at as rendered; its built pages were read as files. The chart is unchanged and was not looked at. The new notices' plainness is for the reader's review.

## Resolution, by the driving session

27 December 2026. Both must-fix items and all three suggestions were taken, in the reviewer's words, on both pages where they apply.
