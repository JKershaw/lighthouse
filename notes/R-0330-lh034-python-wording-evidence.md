# R-0330: evidence review of the Python wording correction (LH034, its piece and the essay)

**In short.** The rewritten sentences are right about how the counts differ, and every order statement holds as the logs counted. Two passages must be fixed.

Reviewer: a fresh subagent, Claude Code, Opus 5.6 as its harness reports, 23 December 2026.

**Read and checked.** The diff; LH070; the LH034, LH033 and LH011 records or data; short form, chart text, README, programme.md. Recomputed, with [code](../studies/LH034/review/R-0330_checks.py) and [output](../studies/LH034/review/R-0330_checks.txt): the four fixes' days run from 7 May to 9 July 2026; 12 of the build-server comparison's 312 release-days fall on or after 24 August; Node.js's and PHP's places against the Python range on days 1, 14 and 30. Versions, dates and notices agree. No research-safety concern.

## Must fix

1. **Essay, "What attention looks like":** "Python's September figures, as its log then counted, fit both". "Then" reads as September, after the log had changed; the days counted are earlier. The 102 pins don't come from the log. Proposed: "The Python figures we read in September fit both, though they cannot show which mechanism was at work; their download shares come almost wholly from days when the log also counted metadata requests."
2. **Piece, chart caption and notice of 22 December.** The caption says the panels are "drawn apart because they count different things", implying Node.js and Python, drawn together, are counted alike. The notice says the Python shares come from before 24 August, from May to July; that is false for the chart's dashed median of 37 libraries, where 24 projects have day-30 readings after the change. Proposed, added to the caption: "The Python lines aren't counted the same way as Node.js's: they include requests for metadata files on days before 24 August 2026, which is all of the band and most of the dashed median." In the notice, limit both date statements to the four security fixes. No redraw needed.

## Optional

- Piece: say that Node.js's count also includes header files fetched when add-ons are built, as LH034's Limits do.

## Not checked

The chart as rendered (no label is false); how far metadata requests move the shares; live sources.

## Resolution, by the driving session

Both must-fix points and the option are taken, in the proposed words or close to them.
