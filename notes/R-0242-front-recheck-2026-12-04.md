# R-0242: recheck of the editor's changes in response to R-0241, 4 December 2026

**In short.** A fresh agent read once every sentence the editor wrote or changed after R-0241: three This week items, the day's line, the new line on the software-updates investigation page, and the corrections page's opening and two link texts. The Island item, the pins item, the day's line and the corrections page hold against their sources. Two must-fixes remain, both on the W3Techs reading: the new wording says the 19 November releases beat "any earlier release" at its first point, which is wrong for PHP 8.5.0 (100 per cent at its first point, left out of the comparison as a branch's first release), and the This week item still gives the emergency release's lead without saying that comparison too was chosen after some figures were seen, and says "still sit above" where the releases aren't above the range they'll be tested against. Replacement text is below.

Rechecker: a fresh subagent (Claude Code, Claude Opus 5.5), 4 December 2026, reading the uncommitted working tree (`git diff` against HEAD) and R-0241. Nothing was fetched from the web; no file but this note was edited.

## What was read

- site/this-week.md: the W3Techs item, the Island item, the pins item, and `today:`, against studies/LH067/brief.md (opening, Question, What is already known), studies/LH033/LH033.md (opening, Answer) and studies/LH033/analysis/measure6.txt (line 78, the 8.5.0 exclusion); studies/LH066/brief.md (opening, Names, Counts, Reads and stopping); the notices in articles/what-moves-a-pin.md and articles/pins-move-over-weeks.md; studies/LH066/data/read-2026-12-04T141140Z/status.json (P1 `served`; P2 to P8 200, 3,038 bytes, `missing (wall: client challenge)`) and the four reads in studies/LH063/data/ (counters 2236, 1257, 389, 191, 148, 30-day and all-time, identical on 1, 2, 3 and 4 December; all five `public`).
- investigations/software-updates.md: the new LH067 line, against the LH067 brief and LH033.
- corrections.md: the changed opening sentence against the 4 December pins Later evidence line and its notice ("27 September 2026, brought forward here on 4 December", at the piece's opening); the two link texts against the H1s of articles/what-a-download-shows.md and articles/what-moves-a-pin.md (each is the H1's first clause, exactly).
- All added lines: no em or en dashes (checked by code point); no study or proposal codes in This week prose; no package name, project link or Island URL; Island's claims attributed; no claim in Lighthouse's voice of harm or compromise.

## Findings

### 1. Must-fix: This week, the W3Techs item

Three problems, one replacement.

- "a higher share at 12 days than any earlier release had at its first monthly point": PHP 8.5.0, the 8.5 branch's first release (20 November 2025), held 100.0 per cent at its first point (measure6.txt line 78, excluded as "not a patch release"). LH033 says "above every listed ordinary release at its first point". "Any earlier release" is stronger than the source and literally wrong.
- The first sentence's lead is itself a post hoc comparison (LH033: measure 6 "chosen after the baseline's history rows were seen"; the 8.5 result holds only because 8.5.0 was left out, "a choice made with the table in view"). The new text labels only the 19 November observation, so a newcomer reads the first comparison as fixed in advance. The investigation page already says "a comparison chosen after some of the data were seen".
- "whether those releases still sit above the ordinary range then": at 12 days they sit above the ordinary first-point range, but the test is against the ordinary second-point range, which on 1 December three of them were below the top of and one inside (LH067, What is already known). "Still" implies they're above it now. The brief says "also sit above". And "the survey may lift every recent release" drops LH033's other explanation, a change in hosting since October, which would be real, not the survey's.

Replace the item's sentence text with:

> In W3Techs's survey of websites, October's emergency PHP release held more of its branch's sites six weeks on than any routine update of the past year at the same age, in a comparison we chose after seeing some of the figures. But PHP's next routine updates, of 19 November, already held more at 12 days than any earlier routine update had at its first monthly point, which we also noticed only after seeing the figures, so something in the survey or in hosting may be lifting every recent release. We've fixed a test, before the 1 January figures are out, of whether those updates also sit above the routine range at that point; the answer is due by 29 January. [Our study](studies/LH067/brief.md)

("Routine update" stands for LH033's "ordinary patch release", which is what excludes 8.5.0; the emergency release's first point, 10.1 to 22.8, is also below the 19 November releases', so nothing is lost.)

### 2. Must-fix: investigations/software-updates.md, the LH067 line

"a higher share at 12 days than any earlier release had at its first point" has the same 8.5.0 problem; the LH033 line just above it says "every ordinary release". Replace:

> than any earlier release had at its first point, was made after that column was seen.

with:

> than any earlier ordinary release had at its first point, was made after that column was seen.

### 3. Optional: the pins item, "fixes its library's version"

In a sentence about moving to a security fix, "fixes" in a second sense trips. Suggested:

> We corrected two early pieces on when software that locks the version of a library it uses (pins it) moves to a security fix.

The rest of the item matches the two notices ("weren't pinned" for projects whose images install from an open range follows the notice).

### 4. Optional, not in today's diff: the LH067 brief's opening

Its In short ("higher share at 12 days than any earlier release had at its first point") and Question ("above every earlier release's first point") carry the same imprecision as finding 1. The opening is marked not part of the protocol, so a later run could add "ordinary" there; the Question is protocol and would need a dated amendment, which seems unnecessary since the rule itself uses only the ordinary ranges.

## No must-fix

- **Island item**: matches the brief (a browser vendor; eight packages; 2 December; "some were still live", Island's claim; daily reads to 18 December; one count covering days to 16 December, run on or after 18 December; before and after the first public notice naming each; a fetch isn't an install; names withheld).
- **Day's line**: one served, seven behind PyPI's client challenge, which the line calls a robot check and treats as unknown, as the brief's wall rule does; the Hugging Face counters are identical across all four reads, and "since our first read on 1 December" claims nothing earlier. Labelled unreviewed.
- **corrections.md**: the added clause describes what the 4 December line does; both link texts are the pieces' current H1s, first clause.

## What could not be checked

Nothing was read from the web; the rendered front page was not looked at.
