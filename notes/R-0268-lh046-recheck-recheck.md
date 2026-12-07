# R-0268: fresh recheck of the resolution of R-0261 and R-0265 (LH046 record 0.4)

**In short.** One fresh reading of what the resolution of the evidence review (R-0261) and the reader-and-inference review (R-0265) wrote into the LH046 record and searchlog. Every figure in the changed passages matches the retained files, both must-fix items and the reader review's material problem are resolved, and the robots correction is accurate. Four small wording corrections were made here; none changes a count. Cleared.

Rechecker: a fresh subagent in Claude Code (Claude Opus 5.5), schedule row LH046-recheck-record-recheck, 7 December 2026. It did not write or review the record. Relayed by the driving session; cost not separately known.

**Version read:** studies/LH046/LH046.md version 0.4 at b1c96b7badadf25f4845d9069e6364f5ad12b285 (`git log -1 --format=%H -- studies/LH046/LH046.md`), with the resolution diff `git diff e216218 HEAD -- studies/LH046/LH046.md studies/LH046/searchlog.md` (commits 0204a10 and b1c96b7). The corrections below are uncommitted edits on top of that version.

## What was read

R-0261 and R-0265 with their Resolution sections; the resolution diff; the record's Answer, findings 13, 15, 16, 17, Limits, Next and Corrections; searchlog.md's re-check section; brief.md amendment 2 (comparisons, collector, ceiling); data/hours.csv and data/recheck-2026-12-07T1414Z/hours.csv; review/recheck/december.py and december-output.txt (searched for the block split); r0261_reproduce.txt and r0265_rates.txt only as named by the reviews. Issues #65 and #66 as their texts were relayed in the dispatch (not read from the tracker). No network reads.

## Calculation

Code: studies/LH046/review/recheck/r0268_check.py; output: r0268_check.txt beside it. Replay from the repository root: `python3 -I studies/LH046/review/recheck/r0268_check.py > studies/LH046/review/recheck/r0268_check.txt`.

- Control ratio (pull requests, issues, issue comments, stars) against the September nearest-hour baseline: re-check 0.639 without pushes (n=79) and 0.530 with (n=37) using sums of per-type medians; 0.641 / 0.532 using medians of per-file sums. Record: 0.64 and 0.53. First run from 15 October 0.667 / 0.521, 1 September to 14 October 0.819 / 0.887, as finding 15 says. The opening's "about half to two thirds of their September counts from mid-October on" spans 0.52 to 0.67 in both runs: right.
- Seven-day blocks from 8 November: 19, 13, 19, 25 of 28, and 3 of 4 on 6 December; total 79. Right.
- PullRequestReviewCommentEvent absent from 26 of 116 re-check files (22 without pushes) and 4 of 96 in the first run's panel from 15 October. Right, and matches issue #65's description.
- PushEvent, CreateEvent and DeleteEvent absent together in 79 of 116, never one without the others. Right.

## Checks

- **M1 (finding 13).** Now labelled post hoc, with two comparisons (these blocks and a dropped split at 24 November) and issue #66 as its test, described consistently with the issue (a fresh sample of unread hours from the same weeks, fixed before reading). Resolved. The count of two cannot be checked against retained files: december.py holds only the seven-day blocks, and no retained code or commit holds a 24 November split. The count rests on the writer's account; the record now says so (change 2).
- **M2 (finding 16).** Names issue #65 with its title and date, in finding 16 and Next; "one comparison" stands, and that no other non-push type had a type gap agrees with R-0261's reproduction. Resolved.
- **R-0265 material problem.** The opening and the December Answer now say the other types were themselves at about half to two thirds of September's counts (0.64 and 0.53, finding 15). Resolved. "So the rest of the feed was not intact either" claimed a loss where the files show only lower counts than September's, while the record says elsewhere it counts what the files hold, not GitHub's activity; changed to finding 15's own "not shown complete" (change 1).
- **S1, S3.** Finding 15 now gives both readings of comparison 2; finding 17 says one class scheme. Fine.
- **Robots and issue tracker (S2).** The Limits bullet and the searchlog correction say github.com's robots.txt answered 403 from the session's proxy, was therefore never read, and that under amendment 2's collector rule (a URL whose robots.txt can't be read is logged not-fetched) the request should not have been sent; refused, nothing kept but the logged size and hash. This matches searchlog's original entry and the brief's wording. The amendment's rule is written for the collector, and the tracker attempt went through the same gate, so applying it is a fair reading. The 403 was called refused and unread but not a wall; Limits now says so (change 3).
- **Post hoc labels.** Findings 13, 16 and 17 each give their count of comparisons and name their test or say what could settle it (finding 17: only a statement by GH Archive or GitHub). The Limits summary bullet now carries the same counts and issues (change 4).
- **Cause and replication.** No passage the resolution touched asserts a cause; "not a replication" stands in the Answer and Limits. Fine.
- **Over- or understatement.** Apart from change 1, none found. "Whole feed also thinned" (finding 15) describes counts in the files and is fine.
- **Research safety.** The changes raise no concern under schedule/research-safety.md.

## Changed (small corrections; to no further reader)

In studies/LH046/LH046.md:

1. December Answer: "so the rest of the feed was not intact either" became "so the rest of the feed is not shown complete either".
2. Finding 13: after the dropped 24 November split, added "this count is the writer's account, as the dropped split is not in the retained code".
3. Limits, issue tracker: "HTTP 403 from the session's proxy" became "HTTP 403 from the session's proxy, a wall, recorded as unread".
4. Limits, post hoc pieces: added each piece's count and test ("two comparisons; issue #66 tests it", "one class scheme", "one comparison; issue #65 tests it").
5. Corrections and history: a sub-bullet under version 0.4 listing 1 to 4.

Created: this note; studies/LH046/review/recheck/r0268_check.py and r0268_check.txt. Nothing committed.

Verdict: cleared. All figures in the changed passages match the retained data, both must-fix items and the reader review's material problem are resolved, and the four wording corrections above change no count or conclusion.
