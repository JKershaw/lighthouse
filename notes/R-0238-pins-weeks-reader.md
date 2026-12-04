# R-0238: reader reading of "Pins move over weeks"

On 4 December 2026 I read, and only read, articles/pins-move-over-weeks.md (version 1.0, released 27 September 2026, with its update notice of the same day in the colophon), its short form articles/short/pins-move-over-weeks.md (version 1.0) and README.md. README.md has had no "Current focus" section since a rewrite, so I read its opening paragraphs instead; it does not mention this piece. I did not open the figure's SVG; I read its alt text and caption in the piece. I followed no links.

## What a reader would believe, written before reading the record

**Principal finding, said back.** Across 102 pinned uses of four popular Python libraries, projects moved to security fixes slowly, typically about nineteen days after the fix came out. There was a small quicker spell just after the release and another just after the advisory, at about the same pace, and no surge after the advisory, so the earlier one-library burst was not the rule. A fix with an advisory got about twice as many pins moved in a month as an ordinary release, and about half the moves were bots' work.

**Observed.** Dates of first commits moving each pin; release and advisory times; who authored the commits; per-day move rates among projects still waiting; 49 against 23 per cent moved within 30 days.

**Explained.** That the earlier burst belonged to that library or evening. The reader is told "we cannot say what did it" for the twice-as-many gap, but the summary sentences ("a fix, with its advisory, moved about twice as many pins") read as the fix-plus-advisory causing it.

**Caused what.** A careful reader would take the release and the advisory as each prompting a brief spell of moves, and the security nature of a fix as roughly doubling first-month uptake, partly confounded by quiet projects and later advisories.

**Limits a reader would notice.** Small counts (eight moves in each two-day spell); three advisories on one evening; non-independent pairs; release notes not read in the body, though the colophon update says two of the four announced the flaw at release; a move is a request, not an installation; no exposure claim.

## Stage 2: set against the record

Read after the text above was saved: studies/LH008/ (LH008.md version 0.2, brief.md with its amendments, sources.md, data/ and scripts/), investigations/software-updates.md, programme.md's Next, studies/LH009/brief.md and schedule/research-safety.md. My checks are kept as code and output in studies/LH008/review/r0238_checks.py and r0238_checks_output.txt (run with `python3 -I studies/LH008/review/r0238_checks.py studies/LH008/data`).

### What the round establishes

The measurements hold up as descriptions. I reproduced the 30-day shares (50 of 102 fix pairs, 21 of 91 comparison pairs) and checked that the "fix first in every one of the 68" claim isn't produced by the selection rule: 71 high or critical GitHub records fell in the window, 68 named a fix, and all 68 had the fix on PyPI at least one calendar day earlier (median 10 days). The comparison gap points the same way in each library separately (urllib3 41 against 23 per cent, cryptography 53 against 29, pyjwt 52 against 26, starlette 57 against 11). It survives restricting to repositories still active (59 against 33 per cent), dropping comparison moves made after a later advisory (19 of 91), and dropping starlette, whose comparison release is the major 1.0.0 (48 against 26 per cent). The spells, the median of 18.7 days and the authorship counts all match data/hazard.csv, summary_by_frame.csv and by_authorship.csv. The piece's "we cannot say what did it" is the record's position, and that's right.

### Material claim problems

1. **The release and the advisory aren't two different kinds of moment for half the libraries, and only the colophon says so.** Passage: articles/pins-move-over-weeks.md, "So a project that pins a library has two moments at which it might move to a fix: when the fix is released, and when the advisory says why it matters", and the section "What this does to what we said before" ("a release would reach pinned software mostly when there was a security reason to take it. Across these four libraries it did not hold in that form"). Evidence: studies/LH009/brief.md amendment 1. urllib3 2.7.0's and pyjwt 2.13.0's changelogs at the tag had a "Security" section naming the GitHub advisory ids. So for 2 of the 4 events, 18 and 25 of the 32 urllib3 and 29 pyjwt pairs, the release already gave the security reason. The release's spell (4.1) can't be read as uptake without a security reason, and "did not hold in that form" weakens. The colophon's update of 27 September says this, but a reader of the body, the summary or the short form doesn't meet it. What I'd change: move that update to a dated "Later evidence" notice near the opening, as AGENTS.md asks. Qualify the "two moments" sentence, or the last section, to say that two of the four releases named the flaw themselves. Add the same line to the short form, which mentions only that the notes weren't read.

2. **The earlier comparison figure has since been corrected.** Passages: articles/pins-move-over-weeks.md, "followed within 28 hours by moves in six of the thirteen pinned projects whose move we found"; articles/short/pins-move-over-weeks.md, "six of thirteen had moved within 28 hours". Evidence: investigations/software-updates.md, How the inquiry developed: "corrected on 3 December, the burst was four of the nine pinned projects' first moves, not six of thirteen, since two of the six were range-built". I didn't read the corrected piece or LH007's record, so I can't confirm the window. What I'd change: a dated Correction notice on both pieces, giving the corrected count as LH007's current record has it, plus the matching line in LH008.md's Answer. The contrast with 4 of 102 still stands in shape, and the count is smaller.

3. **The short form's summary carries an absolute without its window.** Passage: articles/short/pins-move-over-weeks.md summary, "Every high or critical advisory we checked came after its fix was already out." The summary is read without the body, and "we checked" doesn't say which advisories (the 200 most downloaded PyPI projects, published late March to late August 2026, 68 records). The investigation page shows the synthesis was corrected on 2 December from "all" to "most" for a wider set. What I'd change: "Every one of 68 high or critical advisories against the 200 most downloaded Python projects, March to August 2026, came after its fix was out." The full piece's body gives the window, so it's fine.

None of these needs new measurement. The figures stand.

### Combined disclosure

Clears. The piece, figure, caption, short form and record describe dependency updates in public repositories and name no project as exposed. Nothing in the combination makes harm easier.

### Readability

- "There was no burst" opens its paragraph. "Nothing like the earlier burst" would carry its comparison, and the previous paragraph's 5.1 a day reads less like a contradiction of it.
- The urllib3 Dependabot paragraph in "Who moved them" is dense for a reader. It could be cut to two sentences, with the detail left to the record.

### Next step

LH009, the next study, asks the right question (announced against silent fixes). But its unit is one release per library, eight events a class, so class can't be separated from library. Its announced events also had shorter gaps to their advisories, which the brief itself notes. The investigation page records that the widening to thirty libraries left the lean unsettled. Without Dependabot's pull-request labels (security update or version update), which GitHub refuses here, no next step from this environment is likely to tell an announcement's pull from a bot's schedule. So I'd recommend no new study from this piece. Make the three text changes above, and keep the pull-request reading as the measurement that would decide it, for when a task names an authenticated or archived source for those labels.

## Driving session's transcript check

Research run 2026-12-04T151000Z-anthropic-research, 4 December 2026: the reviewer's transcript shows only articles/pins-move-over-weeks.md, articles/short/pins-move-over-weeks.md and README.md opened before the stage 1 text was written to this note; the study directory was opened only afterwards. Reviewer: a general-purpose subagent on Opus 5.5 (Claude Code), dispatched with both stages in one prompt. Version reviewed: articles/pins-move-over-weeks.md 1.0 as on main at commit 99ab9d8. Resolution and recheck are row P-0011-pins-weeks-recheck.

## Resolution, by the driving session

Research run 2026-12-04T151000Z-anthropic-research, 4 December 2026. All three problems accepted; no figure changed.

1. Release notes: confirmed from studies/LH009/brief.md amendment 1 (urllib3 2.7.0 and pyjwt 2.13.0 announced, a "Security" section naming the GHSA ids; cryptography 48.0.1 and starlette 1.1.0 silent). The piece gains a "Later evidence" notice near the opening (the colophon's 27 September update moved forward), a sentence after "two moments" and a clause in "What this does to what we said before"; the short form's notice and limits sentence say the same.
2. Superseded comparison: confirmed from articles/what-moves-a-pin.md version 1.1's correction of 3 December (four of the nine pinned projects whose first move was found, within 28 hours). "Six of the thirteen" becomes "four of the nine" in the piece and short form with a dated Correction notice; LH008.md's Answer carries LH007's correction, and LH008 goes to version 0.3.
3. Short form's summary now carries its window: "All 68 high or critical advisories we found against the 200 most downloaded Python projects, late March to late August 2026, came after their fixes were out."

Readability suggestions not taken (optional). Next step: agreed, no new study from this piece; the pull-request labels remain the deciding measurement. Versions: piece and short form 1.1, sent to one fresh recheck.
