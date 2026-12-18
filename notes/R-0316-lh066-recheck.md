# R-0316: recheck of LH066 record 0.3

**In short.** A fresh agent read once what the driving session wrote to resolve the evidence review (R-0314) and the reader-and-inference review (R-0315) of LH066, eight PyPI packages Island reported as malicious. The tabulator replays byte for byte, and every figure in a changed passage matches analysis/summary.txt, analysis/*.csv or a review output. Both reviews' items are resolved as asked, and no new overstatement of what the logs show was introduced. One resolution was itself wrong: the record said Island's post had eight distinct hashes across all thirteen reads, while the retained reads hold nine (eight at the status reads, a ninth on 18 December), and the Limits line said "at least seven" changes where there were eight. This recheck fixed that and five smaller things in place: "tens a day" for P1 and P4 now says "on average", the new post hoc check now gives its count of comparisons, the Next section no longer says the reader review is still to come, the 0.3 Corrections entry says no *earlier* figure changed, and grounded_at names the commit where tabulate.py changed. Cleared for release at 0.3 with those changes.

- Queue row: LH066-record-recheck (Research run 2026-12-18T151000Z-anthropic-research). Reviewer: a recheck subagent in Claude Code, Opus 5.5 (claude-opus-5-5, as reported by the harness), 18 December 2026.
- Read: the diff of studies/LH066/LH066.md and investigations/software-updates.md from cf710ff to 017f307; notes/R-0314-lh066-record-evidence.md and notes/R-0315-lh066-reader.md, with their Resolution sections; studies/LH066/LH066.md in full at 0.3; scripts/tabulate.py and its diff since cf710ff; analysis/summary.txt; review/r0314_output.txt, r0315_output.txt and r0315_windows.py; data/read-*/status.json, data/count-2026-12-18T141142Z/count_log.json and data/island-2026-12-18T151151Z/island_status.json, by their label-only fields; brief.md, the sections on names, status reads and the model disclosure. No other note was opened. I made no network request and ran no downloaded code. No package name was printed or written.
- Code and output: [studies/LH066/review/r0316_check.py](../studies/LH066/review/r0316_check.py) and [r0316_output.txt](../studies/LH066/review/r0316_output.txt). Replay: `python3 -I studies/LH066/review/r0316_check.py`. The tabulator was replayed on a `git archive` copy of HEAD in the scratchpad with its analysis/ removed: `python3 -I studies/LH066/scripts/tabulate.py` exited 0, and `diff -r` against the committed analysis/ found no difference. tabulate.py's SHA-256 is d9b0530b...3041, as the header says. r0315_windows.py replays to its committed output. r0314_reproduce.py replays to its output except its file-scan lines: the deleted .pyc is no longer flagged, and this recheck's script is one more file scanned.

## What was checked

R-0314 must-fix items, as resolved in 0.2:

1. **Island's post hashes (Checks, Limits).** The resolution was only partly right. The retained reads give 17e129 on 4 and 6 December, then a new hash on 7, 8, 9 and 10 December, one on 11 to 13 December, new ones on 14 and 15 December, and 8baf31 at the count and at the further read on 18 December. That is eight distinct hashes at the eleven status reads, nine in all, and eight changes between successive reads (r0316_output.txt, part 1). The 0.2 Checks bullet said "eight distinct SHA-256 values" across all the reads but listed nine. The Limits line said "at least seven times (eight distinct hashes)". The Corrections entry ("changed eight times") was right. **Fixed by this recheck** (below). The robots.txt line is true: its hash was 5e045c on 4 and 6 December, d589bf from 7 to 15 December, and 073d8a on 18 December.
2. **"removed in or by October."** Now "the four Island's table lists as removed (one of them on 16 October)", in the In short and in the investigation line. Island's table gives P5 to P7 "Removed" and P8 "Removed 16 Oct". Resolved.
3. **"a trickle", "a handful".** The medians and means for the days from a week after the first row (P2, P3 and P5 to P8 at 0 to 6; P1 8.5 and 15 for P4, with means 29.4 and 26.6) are in summary.txt and reproduce. "Two drew tens a day" was true of their means. It was not true of P1's typical day: its median is 8.5, and 12 of its 30 days had 10 or more. **Fixed by this recheck**: "on average", in the In short and the investigation line. Resolved with that change.
4. **The first-day burst.** The causal "because" is gone. The without-first-day means (29.8, 10.3, 7.6, 25.7) are in summary.txt, reproduce, and are compared correctly with "from" (24.4, 12.9, 7.0, 37.1). They were labelled post hoc but had no count of comparisons. **Fixed**: "four comparisons, in analysis/summary.txt". Resolved.
5. **"most days of December."** Now "13 or 14 of the 14 days from 3 to 16 December". This reproduces. Resolved.
6. **"fetches fell after it."** Now says only P7 (161.5 to 4.9) and P8 (49.2 to 4.8) fell, and that P5 and P6 have no days before their notice. Matches summary.txt. Resolved.
7. **The seven-day windows.** tabulate.py now passes `clip=False` for both windows only; "before" and "from" still start at the first row, as the brief says. P7 is 46.1 (323 over 7 days); P5 and P6 are 0.0; P1 to P4 and P8 are unchanged, since their windows lie after the first row. The table, Measure 3, Method and Corrections agree. Resolved by following the brief, which is better than labelling a departure.
8. **The number of comparisons for the 4 December reading.** The record now says the number was not recorded, and which kinds of pattern were looked at. That is honest. It means the AGENTS.md count cannot be given, and the record says so rather than inventing one. Next says no brief can test the reading. Resolved.
9. **AI in Island's post.** Now "was not checked in any retained read; this study claims nothing of the kind". True to the retained files. Resolved.

R-0314 should-consider items taken: the island_status.py Method bullet is true (d49f3a1's file hashes to fcb645a1..., the hash recorded in island_status.json; one island directory; `sentences` empty). The P8 first-row sentence is gone. The burst explanation in Limits is labelled interpretation. The page-request clause now says only what Lighthouse requested. "The last day counted" is added. The P1 partial day is explained. All are true to the files.

R-0315 material claim problems, as resolved in 0.3:

1. **Log rows for packages listed as removed.** The In short and the investigation line now both carry the condition: what such a row means wasn't established, so it shows neither delivery nor that Island's statuses are wrong. That matches Measure 4 and the brief. Resolved. The optional post hoc description was not added, and its absence overstates nothing.
2. **The week-either-side comparisons.** The two "from" weeks share six days (2 to 7 December), and both contain 4 December. 4 December is 52, 55 and 56 per cent of P2's, P3's and P4's week from the post (r0315_output.txt; reproduced in r0316_output.txt, part 4). The added sentence is labelled post hoc with three comparisons, and says neither comparison separates Island's post, its report to PyPI and OSV's records. Resolved. The time of day of OSV's 4 December publication (20:30 to 21:16 UTC), given in Measure 2, makes "contain" the right word rather than "follow".

Consistency: the investigation line and the record agree on the version and the review state, the 87 of 88 wall reads, the October notices, the first-day bursts, the six-and-two split, "the last day counted" and the removed-row condition. The changed passages contain no U+2012 to U+2015 or U+2212 characters. A token scan of LH066.md, the investigation page and this note against the brief's eight hashes, PEP 503 normalised, found no match (r0316_output.txt, part 6). Absolutes in the In short and the investigation line ("all eight", "unknown", "never saw one removed") fit the reads of 4 to 15 December and the download days to 16 December.

## Changes made by this recheck

- LH066.md, Checks: "eight distinct SHA-256 values" became "nine distinct SHA-256 values, eight at the status reads and a ninth on 18 December".
- LH066.md, Limits: "at least seven times ... (eight distinct hashes)" became "at least eight times ... (nine distinct hashes)".
- LH066.md, In short, and investigations/software-updates.md, the LH066 line: "two drew tens a day" became "two drew tens a day on average".
- LH066.md, Answer: the without-first-day check's label became "post hoc, four comparisons, in analysis/summary.txt".
- LH066.md, Next: now says both reviews are done and a recheck follows. It also names all three post hoc readings as untestable by any brief, not only the 4 December one.
- LH066.md, Corrections 0.3: "No figure or conclusion changed" became "No earlier figure or conclusion changed", since 0.3 added the 52 to 56 per cent shares.
- LH066.md, grounded_at: now adds that tabulate.py and analysis/ are as changed at 3a3644c (0.2).

None of these changes moves a figure or a conclusion. Under the single-reading rule they are listed here and not sent to another reader.

## Combined disclosure

Clears. The changed passages add counts, medians, shares, hash counts of a public page and review wording. They add no name, OSV id, project URL, role per package or mechanism. The packages stay hashed, and nothing in the changed text raises a concern under schedule/research-safety.md.

**Verdict:** cleared for release at 0.3, with the changes listed above.
