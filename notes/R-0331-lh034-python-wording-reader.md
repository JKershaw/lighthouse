# R-0331: reader review of the Python wording in the two-fixes piece and essay

## What a reader would believe, written before reading the record

**Finding, said back.** A month after PHP and Node.js released fixes on the same day, the share of each at the fix had done most of its rising within two weeks. Later rises came mostly from fewer PHP services being counted and more Node.js downloads of newer versions, not from old copies disappearing. More than half of the PHP services showing a version run branches PHP no longer fixes.

**Observed:** daily download requests, and services seen by a scanner. **Explained:** what moved the late shares, by arithmetic. **Caused:** nothing; the piece says it doesn't know why releases or branches differ. The essay's "standing and rebuilt" is offered as a reading, weakened by the month.

**Limits noticed.** Requests aren't machines; patched shares are floors; the 65.5 to 96.3 per cent rests on a rule chosen afterwards and an unchecked assumption.

**Python.** I'd believe that Python's 57.3 to 72.3 per cent includes requests for metadata files as well as libraries; that Node.js's lines sat within or above it, and PHP's crossed from below to above, only as the logs counted them; and that nobody knows whether either order holds for downloads alone. I'd not conclude that anyone patches faster. The short form doesn't mention Python.

*Stage 1 opened only the piece, its short form, the essay, and README.md's opening and Findings. Saved before stage 2.*

## After reading the record

**What the round establishes.** The Python placements I checked match LH034's and LH033's tables, and the summaries and short form don't contradict them. The chart reads correctly in light and dark.

**Material claim problems.** One, in the piece and the essay.

- *Passages.* Both say a Node.js download is each time someone "asks" or "asked for a copy". "Beside Python" mentions "an extra of its own, the header files", with no size.
- *Evidence.* The kept daily files count header files separately: 23 to 35 per cent of requests on days 1 to 30, 30.9 on day 30 ([code](../studies/LH034/review/R-0331_headers.py), [output](../studies/LH034/review/R-0331_headers.txt); post hoc). That day's 8.68 million exceed line 22's whole count, 8.00 million, and can't be split by version. A reader would take 65.5 to 96.3 per cent as shares of copies, and only Python's count as having a large extra. They are right as shares of requests.
- *Resolution.* In both texts, and LH034's Limits, say about three in ten requests on day 30 were for header files, and that how far this moves a line's share isn't known. No published figure changes.

**Readability** (optional).

1. LH033's Limits still says Python "downloads"; use LH034's new label.
2. "Starts high, because a new release is fetched at once" is an untested mechanism; say "perhaps because".
3. LH034's opening says the piece's revision "comes next"; it's out.

**Next step.** P-0081 is worth doing, mainly for the 26-of-37 result. If the file-name column is filled, it could settle PHP's order against the four fixes for package files. It can't settle the Node.js comparison, whose header files stay in; its brief should say so.

**Disclosure.** Clears, alone and combined: aggregate counts and public release facts.

*Reviewer: a fresh subagent, Claude Code, Opus 5.6 as its harness reports, 23 December 2026. In LH033 I read only the Python passages and table; not every LH034 checkpoint. I saw an earlier review's file names in LH034 and didn't open them.*

## Resolution, by the driving session

The material problem is taken, after the count was reproduced from the raw file of 20 November. The share of header files is now in the piece (summary, notice, body), its short form, the essay, LH034 and the investigation page. All three readability points are taken, and P-0081 now says what it can't settle. What was opened in stage 1 is the reviewer's own statement; the transcript wasn't checked.
