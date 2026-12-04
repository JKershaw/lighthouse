# R-0244: recheck of the resolution of R-0240 (Fixes that said so 1.1)

**In short.** A fresh agent read once what the driving session wrote to resolve the reader-and-inference review R-0240 of "Fixes that said so". The new figures and dates all match the retained evidence; two readings were still unlabelled (the earliest-public-record clock, and the figure's own headline), and those were fixed here. The piece, short form and record clear; two lines outside them, in programme.md and the investigation page, are for the driving session before release.

- **Reviewer:** a fresh Lighthouse review agent in Claude Code, on Opus 5.5 (claude-opus-5-5, as reported by its harness), dispatched by the driving session. No network requests; nothing committed.
- **Date:** 4 December 2026.
- **Read:** commit 8de4016 ("Fixes that said so 1.1 draft"): articles/fixes-that-said-so.md and articles/short/fixes-that-said-so.md at version 1.1, studies/LH009/LH009.md at version 0.3, and the diff against HEAD~1; notes/R-0240-fixes-reader.md (problems and resolution).
- **Evidence read:** studies/LH009/data/hazard_by_class.csv, data/summary_by_event.csv, data/event_advisory_ranges.csv; LH009.md (Answer, hazard table, NVD paragraph, Limits, Corrections); brief.md (Measures; amendments 1 and 2; grep for NVD and windows); studies/LH009/review/r0240_event_permutation.out; studies/LH010/LH010.md (header overlaps, Answer); notes/R-0009.md (pyjwt's NVD time); articles/fixes-that-said-so.svg and scripts/draw_piece_figure.py, rendered light and dark; investigations/software-updates.md; programme.md (LH009 entry); articles/the-lead-was-a-few-libraries.md and its short form (sentences citing this piece).

## What was checked, and found

Figures in the new text against data/hazard_by_class.csv: brief's window release +2 days to the advisory, 1.92 on 18 against 0.86 on 9 (rendered 1.9 and 0.9): matches. Earliest public record, 3.12 on 24 against 1.37 on 17 (3.1 and 1.4): matches. pyjwt: 10 moves before GHSA, 5 before the first public record, so five of the ten after NVD: matches (moves_by_event). Days 7 to 30, announced, 5 moves all pyjwt's: matches; they all fall after NVD, since the five moves before the first public record are exactly pyjwt's 2 + 3 in days 0 to 7. "1.8 a day in every hundred" leaving out gitpython: 1.84 (Limits): matches.

Dates: pyjwt 2.13.0 on 21 May; NVD's CVE record 2026-05-28T16:16:29Z (R-0009's reread); GHSA 15 June. "A week after the fix" (7 days) and "preceded GitHub's advisory by 18 days" (28 May to 15 June) are right.

LH010 claims: "did not find the first-week difference: the typical library whose fix said so drew no move in those days, and the lead added up over every project was too uncertain to call" matches LH010's Answer (median 0.00 against 1.46; pooled 1.46, interval 0.43 to 6.17). "Which reused some of these" matches LH010's overlap line (ten of LH009's fourteen libraries' frames reused). The colophon update ("added up over every project and library by library the counts lean towards the fixes that said so, and ... neither can tell the lean from chance") matches LH010 (pooled 1.46, interval 0.52 to 3.96; medians 3.21 against 2.74, p = 0.89) and the investigation page's wording.

Labels: the finer windows (2 to 7, 7 to 30) and the authorship split are now labelled post hoc in the title's removal, the opening, the notice, the windows paragraph, the caption, "So in these fourteen libraries...", "What this does..." and the short form. Brief.md's Measures fix only release 0 to 2 days and release +2 days to the advisory, and no amendment adds the finer windows, as the resolution says.

Problems found, each fixed below:
1. **The earliest-public-record clock was unlabelled.** The notice (piece and short form) gives "Timed from whichever public record came first ... 3.1 a day in every hundred against 1.4" as if fixed. brief.md names no NVD or first-public-record window in Measures or any amendment, so this reading too was not pre-set; it sat in version 0.2's table unlabelled. Now labelled in the notice and the record. What tests it: LH010 version 0.3 measured the same clock on thirty libraries, itself post hoc and reusing ten of these frames (pooled 4.32 against 1.22, medians not separable, p = 0.47); no new brief tests it.
2. **The figure's headline still stated the post hoc split as a finding.** The SVG's head text read "Before the advisory, fixes that said so drew pins faster, in days 2 to 7", and its description said the same without a label. The caption below the figure was labelled but a reader sees the headline first.
3. **The record's Answer bullet still asserted "it is in days two to seven"** before labelling the windows, although the version 0.3 Corrections entry withdraws that as a finding; and the Corrections entry and Limits pointed to "Findings" for text that sits in the Answer.
4. **Short form:** "the lead fell in the rest of the first week" reads as "the lead decreased"; and "The same share of moves came before the advisory" kept the absolute the title had softened to "about the same share" (28 against 25 per cent).

Also noted, not changed: R-0240's own permutation over 14 events (r0240_event_permutation.out) gives a one-sided p of 0.011 for the brief's pre-set window from day two to the advisory and 0.118 from release to advisory; it is a reviewer's post hoc calculation, not adopted by the study, so the piece's "We ran no test of significance" remains true of the study. The sentence after it ("the noise in a rate is about as large as the difference") is about the 13 against 5 split and was not changed by the resolution.

## Changes made

1. articles/fixes-that-said-so.md and articles/short/fixes-that-said-so.md, Correction notice. Before: "Timed from whichever public record came first, the fixes that said so still drew moves faster before it, 3.1 ..." After: "Timed from whichever public record came first, another reading our plan didn't fix, the fixes that said so still drew moves faster before it, 3.1 ..." Why: problem 1.
2. articles/fixes-that-said-so.svg and studies/LH009/scripts/draw_piece_figure.py (so the script still reproduces the figure), headline. Before: "Before the advisory, fixes that said so drew pins faster, in days 2 to 7". After: "In windows chosen after the moves were seen, the lead was in days 2 to 7". Description: "... mostly made by people. " became "... mostly made by people; these windows were chosen after the moves were seen. " Why: problem 2. Rendered in light and dark with the preinstalled Chromium; the headline fits the 720-pixel width and reads in both themes.
3. articles/short/fixes-that-said-so.md. Before: "the lead fell in the rest of the first week". After: "the lead lay in the rest of the first week". Before: "The same share of moves came before the advisory for both kinds". After: "About the same share of moves came before the advisory for both kinds". Why: problem 4.
4. studies/LH009/LH009.md, Answer bullet "Rate before the advisory". Before: "...4 of the 8; it is in days two to seven,". After: "...4 of the 8; in windows chosen after the moves were seen (see below), it is in days two to seven,". Before: "Under the earliest public record (GHSA or NVD), 3.12 on 24". After: "Under the earliest public record (GHSA or NVD), a clock the brief did not fix either and so also post hoc, 3.12 on 24". Why: problems 3 and 1.
5. studies/LH009/LH009.md, Limits. "see Findings, version 0.3" became "see Answer, version 0.3"; "The days-two-to-seven difference is 13 moves" became "The days-two-to-seven difference (a post hoc window) is 13 moves". Why: problem 3.
6. studies/LH009/LH009.md, Corrections, version 0.3 entry. "The Findings now also say" became "The Answer now also says"; added at its end: "On recheck the same day (notes/R-0244-fixes-recheck.md), the earliest-public-record clock, also absent from the brief, was labelled post hoc here and in the piece's notice, and the piece's figure headline and description (scripts/draw_piece_figure.py) now say the finer windows were chosen after the moves were seen; no figure changed." Why: to record these changes.

No figure, date or count changed. Per AGENTS.md, these changes are listed here and not sent to another reader.

## Outside what this recheck may edit (for the driving session before release)

- **programme.md, LH009 entry:** still says "the difference was in days two to seven (3.22 on 13 against 1.45 on 5), when people made 9 of the 13 announced moves", unlabelled. Under the consistency rule it should carry the same label as the record (a post hoc window, not found by LH010), and could give the brief's window (1.92 on 18 against 0.86 on 9).
- **investigations/software-updates.md:** its sentence on this piece ("whether a fix that says so draws pins sooner, which fourteen libraries suggested") still agrees with version 1.1. But the page names the 4 December corrections of other pieces and not this one; AGENTS.md asks for a line there when a notice is added.

## Disclosure

Combined disclosure disposition for version 1.1, with these changes: clears. Nothing added names an exposed host, a working mechanism, or an anonymised party; the new text is counts, dates and labels from records already public.

## Verdict

Cleared for the piece, short form and record after the small changes above; the programme.md label and the investigation-page line are for the driving session before release.
