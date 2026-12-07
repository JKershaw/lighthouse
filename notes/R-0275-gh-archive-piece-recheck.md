# R-0275: recheck of the resolution of R-0273 and R-0274, GH Archive piece

**In short.** The one fresh reading of what the driving session wrote to resolve the evidence review (R-0273) and the reader-and-inference review (R-0274) of the GH Archive missing-pushes piece. The new figures check, except one: the December median of the four control types is 2,882 over the 116 sampled files, not 2,896, which included the six first-run files read again. One new sentence said more than the record supports (whole days); I fixed both in the piece myself. One must-fix is left, and it is outside the piece: the post hoc ceiling reading the piece now carries is not in the study record. Verdict: not cleared until the record carries that one line; the piece itself needs no further change.

- **Reviewed:** articles/gh-archive-missing-pushes.md and articles/short/gh-archive-missing-pushes.md, version 0.1 draft as resolved on 7 December 2026 (evening), uncommitted working tree; and the record changes in studies/LH046/LH046.md (finding 15, Corrections) from the same resolution.
- **Reviewer:** a fresh Claude Code subagent on Claude Opus 5.5, dispatched by Research run 2026-12-07T203000Z-anthropic-research as the single recheck after both reviews. Not relayed. Cost not separately recorded here.
- **Date:** 7 December 2026, offline; nothing fetched.

## What I read

notes/R-0273-gh-archive-piece-evidence.md and notes/R-0274-gh-archive-piece-reader.md, with their resolutions; the resolution diff (driver's scratchpad, resolution.diff); both piece files as they stand; studies/LH046/LH046.md (opening, Answer, findings 1 to 18, Corrections and history); studies/LH046/review/piece/check_piece-output.txt; studies/LH046/review/reader/r0274_check.py and its output; data/results.txt (whole-day control comparison); review/recheck/december-output.txt (comparison 2); data/hours.csv, data/recheck-2026-12-07T1414Z/hours.csv and minutes.csv; data/sources/gharchive-org.txt (for 2011); the relevant lines of scripts/analyse.py and review/recheck/december.py; proposals.md's P-0072 addition; notes/writing.md "Pieces and short forms"; schedule/research-safety.md.

## What I recomputed

Code: [studies/LH046/review/recheck-piece/r0275_check.py](../studies/LH046/review/recheck-piece/r0275_check.py); output: [r0275_check-output.txt](../studies/LH046/review/recheck-piece/r0275_check-output.txt). Replay: `python3 -I studies/LH046/review/recheck-piece/r0275_check.py` from the repository root; it reads only the retained CSVs.

- **2,896: wrong for "the December sample".** The re-check hours.csv has 122 rows: the 116 sampled files and six first-run files read again (set `reread2`). R-0274's script took the median over all 122 (2,895.5). Over the 116 it is 2,881.5, so 2,882; by push status 2,869 (n = 79) and 2,883 (n = 37), as finding 15 gives. (A median of the whole can't sit above both halves' medians, which is how it showed.) "Far fuller" stands: 2,882 against 212 and 189. Computed the same way on all non-push kinds except new branches and deletions, the December median is 3,623 against 271 and 244 in August, so the summary's and short form's "other kinds of event ... far more numerous / fuller than in August" holds beyond the four control types.
- **212 and 189:** right (2026-08-01-12 and 2026-08-15-12, four control types).
- **153,453 to 170,586 in 15 of 16:** right; the one outside is 2026-05-15-12 (87,307). The push share rose from 0.748 to 0.979, with small dips (0.736 on 1 February, 0.787 on 1 May), so "while the share of pushes rose" is fair as a description of the period.
- **One of the 29 stopped and resumed:** right. Of 37 December files with pushes, 4 had pushes all hour, 29 had them from minute 0 and lost them, and 4 started mid-hour; only 2026-11-14-15 among the 29 had a gap of five or more minutes before its last push. With it, 28 fit and 5 don't, as the next paragraph says.
- **Whole days (new sentence):** "on the whole days we read, the hours without pushes held, if anything, more of these other kinds than the hours with them" was too broad. The record's finding 6 compares hours without pushes against hours with pushes all hour, which is possible on two days only (14 October 4,199 against 2,119; 26 October 2,724 against 1,698). On 5 November, a whole day with 7 hours without pushes, no hour had pushes all hour, and against hours with any pushes it goes the other way (2,951 without against 3,225 with; also R-0274's own section 2). Fixed in the piece, below.

## Other checks

- **Each changed sentence against its source.** Title (M1), "going back to 2011" (M4; GH Archive's page: "starting 2/12/2011"), the Last-Modified sentence (O1), "one of several we looked at" and the two ways to settle it (M3; record's post hoc paragraph after finding 10 says both), the August and September comparisons, and the M2 sentence ("vanish together, and from most of the files; other kinds were sometimes missing from a file too"; check_piece-output.txt section 7: review comments absent from 26 of 116, discussions from 22 of 79 push-free December files): supported at the stated certainty.
- **Post hoc labels and counts.** Budget reading: post hoc, "one of several" looked at, which is the record's own count ("one of several shapes looked at"); the record does not give a number, so the piece can't. Ceiling reading: labelled "noticed only after the counts were in, a single comparison we have not tested". Correct as labelled, but see the must-fix.
- **Agreement.** The title is the same in both files. The summary, short form and body agree on 90 of 272, 26 of 176, 64 of 96, 79 of 116, the other kinds thinner than September and fuller than August, and the cause unknown. The record's opening says the other kinds were "at about half to two thirds of their September counts" and doesn't mention August. That is an omission, not a disagreement: the piece's August comparison rests on finding 8's counts and r0274's output. The short-form summary doesn't mention the other kinds and doesn't contradict.
- **Record Corrections entry.** Accurate: finding 15's new wording matches finding 16 and section 7 of check_piece-output.txt (review comments absent from 26 of 116; discussions from 22 of 79), no figure changed, and the figure caption now reads "reviewed 7 December".
- **Style.** British spelling; no em or en dashes in either file (checked by code point); the title and summary absolutes carry their window ("in the hours we sampled", dated). Short form body, title to byline: 253 words after my trim (256 before), "about 250" as notes/writing.md asks.
- **Research safety, combined disclosure check** (schedule/research-safety.md, on the piece, short form, summary, figure and caption as they would ship, with the record): **clears**. Aggregate counts of a public archive's files. The budget and ceiling readings are untested, unattributed guesses at the level of "a budget" or "a cap", with no mechanism, host, account or route.

## Changes I made

1. articles/gh-archive-missing-pushes.md, "The rest of the feed" paragraph.
   - Before: "a median of 2,896 a file in the December sample against 212 and 189 in the two August noon files, though those are other hours of the day. And on the whole days we read, the hours without pushes held, if anything, more of these other kinds than the hours with them."
   - After: "a median of 2,882 a file in the December sample against 212 and 189 in the two August noon files, though those are other hours of the day. And on 14 and 26 October, two of the whole days we read, the hours without pushes held more of these other kinds than the hours with pushes all hour; on a third, 5 November, no hour had pushes all hour, and the hours with some pushes held slightly more than those without."
2. articles/short/gh-archive-missing-pushes.md, third paragraph (length only).
   - Before: "Every file was there and none was empty, and the other kinds of event were still there, thinner than in September but far fuller than in August."
   - After: "Every file was there and none was empty; the other kinds of event remained, thinner than in September but far fuller than in August."

The 5 November figures come from R-0274's grouping (any pushes) and mine, not from the record's analysis. They are given only as the exception to the record's two-day comparison, which does not reach 5 November. R-0274's own note also gives 2,896. That is the reviewer's note and I left it as written; this note is the correction.

## Must-fix left

- **M1. The ceiling reading is on the piece but not in the record.** The piece now says that 15 of the 16 January to August noon files held 153,453 to 170,586 events while the push share rose, that a cap would look the same, and that the earlier files are not shown whole. That reading is post hoc, one comparison, and is tested by the companion proposal beside P-0072 (proposals.md). Only R-0274's output and proposals.md carry it. The study record, the piece's "Full record", does not: finding 8 still reads the January to August files only as the thinning running the other way. A post hoc reading on a public surface must be held in the record with its count and the brief, amendment or issue that will test it (AGENTS.md, Evidence). Fix: one sentence in finding 8, labelled post hoc, one comparison, naming the proposals.md test, citing review/reader/r0274_check-output.txt section 1; and a line in the record's Corrections entry. No change to the piece is needed.

## Verdict

**Not cleared**, on M1 alone: one sentence to add to the study record. The piece and short form, with my two changes, need nothing further. Once the record carries the line, the driving session can release without another reading of the piece.

## Resolution, by the driving session

Research run 2026-12-07T203000Z-anthropic-research, 7 December 2026 (evening). M1 applied: finding 8 of studies/LH046/LH046.md now carries the post hoc ceiling reading with its one comparison, its source (r0274_check-output.txt section 1) and its test, GitHub issue #67 (filed this evening), with a Corrections line. The rechecker's own three changes to the piece and short form are kept as written. Per this note, no further reading is needed; the version released is draft 0.1 as changed by the rechecker, renumbered 1.0 at release with no change of wording beyond the header and colophon.
