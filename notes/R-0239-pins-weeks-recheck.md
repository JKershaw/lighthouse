# R-0239: recheck of the resolution of R-0238 (Pins move over weeks, version 1.1)

**In short.** A reader review (R-0238) found three material problems in the piece on pinned software moving to security fixes and its short form; the driving session changed both pieces and the study record on 4 December 2026. This one fresh reading checked each changed passage against the evidence it rests on. All three problems are resolved; four passages were tightened here, mainly to keep the corrected earlier figure's denominator (the nine pinned projects whose first move was found) and to give the short form's summary the "naming a fix" qualifier its 68 needs. One follow-up sits outside the three files: the investigation page has no line for this piece's 4 December correction.

Recheck by a general-purpose subagent on Opus 5.5 (Claude Code), 4 December 2026, dispatched by the driving session. No network requests; no figure recomputed beyond the count noted below.

## What I read

- The resolution's diff (scratchpad r0238.diff) and the files on disk: articles/pins-move-over-weeks.md, articles/short/pins-move-over-weeks.md, studies/LH008/LH008.md.
- notes/R-0238-pins-weeks-reader.md, with its resolution section.
- studies/LH009/brief.md, amendment 1 and the review correction after it (the event table rows for urllib3 2.7.0 and pyjwt 2.13.0).
- articles/what-moves-a-pin.md, version 1.1, its Correction of 3 December, body and caption.
- studies/LH008/data/lags.csv and events.csv; studies/LH008/review/r0238_checks_output.txt; LH008.md's Answer and "The libraries and events".
- investigations/software-updates.md, the passages on what moves a pin and on this piece.
- schedule/research-safety.md was not needed beyond R-0238's combined-disclosure check: the changes add no project, mechanism or exposure detail.

## Checks and results

1. **Release notes (R-0238 problem 1).** LH009 amendment 1's table: urllib3 2.7.0, "CHANGES.rst at the tag: a 'Security' section naming both GHSA ids"; pyjwt 2.13.0, "CHANGELOG.rst: a 'Security' section naming the GHSA id"; both classed announced at the release; cryptography 48.0.1 and starlette 1.1.0 are in its silent class (as R-0238's resolution says). The new "Later evidence" notice, the sentence after "two moments" and the short form's notice and limits sentence say no more than that. True to the evidence. One clause overreached slightly: "their release spell is not uptake without a security reason" implies a per-library spell the record does not measure and states as fact what is a reading. From lags.csv, 3 of the 8 moves in the two days after release were urllib3's (1) or pyjwt's (2) (count made here, not put in the pieces). Reworded to "their moves in the release's two days can't be read as uptake without a security reason", which is R-0238's own framing; the same change in LH008.md's Corrections entry. The notice now sits near the opening, as AGENTS.md asks. Resolved.
2. **Superseded comparison (problem 2).** what-moves-a-pin.md version 1.1, Correction of 3 December: "of the nine projects built from a pin or lockfile whose first move we found, four moved in those 28 hours"; two of the six were range-built. The resolution's "four of nine" matches the count but dropped the denominator's qualifier in the notices, the short form's body and LH008.md, so "four of nine pinned projects" could be read as all pinned projects in the sample (two pinned projects, browser-use and hybrid-groups, had no move). Restored "whose first move we found" (or "was found" in records) everywhere it was missing. The piece's body already had it. "The contrast with four of 102 here is smaller but points the same way" is true (the 102 counts all pairs, the nine only movers, as the original comparison also did). LH008.md's Answer and version 0.3 Corrections entry carry the correction, with version 0.2 named at commit 6a2c8b2. Resolved.
3. **Short form's summary window (problem 3).** The new summary gave the projects and the months but said "All 68 high or critical advisories we found". The record counts 68 with a fixed version; R-0238's checks found 71 high or critical records in the window, 68 naming a fix. Added "naming a fix" and "published" so the summary carries both qualifiers and its window: "All 68 high or critical advisories naming a fix that we found against the 200 most downloaded Python projects, published late March to late August 2026, came after their fixes were out." That matches LH008.md (27 March to 27 August 2026, a fixed version, 68 records, each fix on PyPI at least a calendar day earlier). Resolved.
4. **Consistency within the piece.** The 27 September update stays in the colophon, so the notice's header "moved here" was changed to "brought forward here", matching the front matter's "brings forward". The body's earlier hedge ("we did not read the release notes, so a move 'before the advisory' is not a move before anyone knew") and "The next question" still read as of 27 September; with the notice above them that is consistent and not wrong. No em or en dashes in either piece. The full piece's summary and title are unchanged and carry no unwindowed absolute.
5. **Consistency with the investigation page.** investigations/software-updates.md already gives the corrected LH007 figure ("four of the nine pinned projects' first moves, not six of thirteen") and describes this piece as "pins moved over weeks, after both release and advisory, with no burst", which the revised piece still says. Consistent. The page has no dated line for this piece's correction of 4 December, which AGENTS.md asks for when a released piece gains a notice; I was told to edit no other file, so it is left to the driving session.
6. **Disclosure stop.** Nothing raised a concern.

## Changes made

- articles/pins-move-over-weeks.md, front matter: "(four of nine pinned projects, not six of thirteen)" to "(four of the nine pinned projects whose first move was found, not six of thirteen)".
- articles/pins-move-over-weeks.md, Correction notice: "so for pinned projects it was four of nine." to "so it was four of the nine pinned projects whose first move we found."
- articles/pins-move-over-weeks.md, notice header: "Later evidence, 27 September 2026, moved here on 4 December." to "Later evidence, 27 September 2026, brought forward here on 4 December."
- articles/pins-move-over-weeks.md, "What this does to what we said before": "so their release spell is not uptake without a security reason." to "so their moves in the release's two days can't be read as uptake without a security reason."
- articles/short/pins-move-over-weeks.md, summary: "All 68 high or critical advisories we found against the 200 most downloaded Python projects, late March to late August 2026, came after their fixes were out." to "All 68 high or critical advisories naming a fix that we found against the 200 most downloaded Python projects, published late March to late August 2026, came after their fixes were out."
- articles/short/pins-move-over-weeks.md, front matter: "to four of nine and adds" to "to four of the nine pinned projects whose first move was found and adds".
- articles/short/pins-move-over-weeks.md, Correction notice: "it is four of nine pinned projects." to "it is four of the nine pinned projects whose first move we found."
- articles/short/pins-move-over-weeks.md, body: "four of nine pinned projects had moved within 28 hours" to "four of the nine pinned projects whose first move we found had moved within 28 hours".
- studies/LH008/LH008.md, Answer: "to 4 of 9 pinned projects" to "to 4 of the 9 pinned projects whose first move was found".
- studies/LH008/LH008.md, Corrections 0.3: "(4 of 9 pinned projects within 28 hours, not 6 of 13;" to "(4 of the 9 pinned projects whose first move was found, within 28 hours, not 6 of 13;" and "the release spell is not uptake without a security reason." to "the moves in the release's two days can't be read as uptake without a security reason."

None changes a figure or a conclusion. Under AGENTS.md these are the recheck's own changes, listed here and not sent to another reader.

## Verdict

Cleared: version 1.1. Follow-up for the driving session, outside the three files: add a dated line on investigations/software-updates.md for this piece's correction and later-evidence notice of 4 December 2026.
