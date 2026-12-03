# R-0237: recheck of the resolution of R-0235, "What moves a pin"

One reading, after the reader-and-inference review, of what the resolution wrote. Checked: the piece and its short form at version 1.1 (commit 85daeb5), the figure articles/what-moves-a-pin.svg at that commit, the investigation page's line, and the record studies/LH007/LH007.md at version 0.3. Read by a fresh Lighthouse review agent on Opus 5.5, 3 December 2026.

## What I read

notes/R-0235-moves-pin-reader.md in full, with its Resolution; `git show 85daeb5` for the five changed files; studies/LH007/brief.md (headings, Question, Scope, Analysis, amendments, and a search for any advisory, OSV, CVE or security comparison); LH007.md's Answer, In short, method note on install classes, table of first images, the advisory Finding and Corrections; data/pin_movers.csv, data/first_new.csv and data/image_timeline.csv in full for the 13 projects with a first move; review/r0235_counts.out; studies/LH008/LH008.md's In short and Answer. The figure rendered at 720 by 700 in light and dark.

## Recount

studies/LH007/review/r0237_recount.py, output in r0237_recount.out (run: `python3 -I studies/LH007/review/r0237_recount.py studies/LH007`). Release 2026-06-16T21:37:16Z, third advisory 2026-07-16T20:14:34Z. For each project with a first 1.28.x commit it lists the install class of the images built before and after that commit, and counts the pinned split two ways.

- **A, the record's classes (as the piece counts):** nine pinned projects with a first move; four in the 28 hours after the advisory (seclab-taskflow-agent, serena, mcp-atlassian, openroad-mcp), three in the four weeks after the release (better-telegram-mcp, langflow, mcp-mesh), two later (aurapro-webui, jesse). Dependabot's among the four: serena (its commit) and seclab-taskflow-agent (a person merging its branch). **Holds.**
- **B, classed by the images built before each move:** mcp-mesh's images were range-built until the move itself, which set the pin (`pin fastmcp/mcp`), and had held 1.28.1 from 29 June, 8.6 days before. That is the same shape as mcp-pinot (range-built images holding 1.28.1 from 8 July, lockfile images only from 27 July), which the resolution counts as range-built. Classed consistently, eight pinned: four, two (better-telegram-mcp, langflow), two.
- **8.8 and 27.8 days:** mcp-pinot -8.84 and mcp-proxy-for-aws -27.84 in first_new.csv. **Holds.**
- **"Six of nine first moves" in the figure headline and caption:** the figure shows nine diamonds (four range rows including mcp-mesh, five pinned rows), six of them in the 28 hours. **Holds.** The figure itself places mcp-mesh among the range rows, so rule B matches the figure.

So mcp-mesh's class changes the denominator and the middle group, not the four, and in both readings the 28 hours hold the largest group (four against three, or four against two). The title's "largest group" stays true either way, narrowly.

## Checks of each sentence the resolution wrote

1. **Post hoc label.** Accurate. The brief's question, scope and analysis set no advisory comparison; nothing in it mentions advisories, OSV, CVEs or security. The record's Corrections entry says so.
2. **Title, read without the body.** "In one library ... pinned software waited, and its largest group of pin moves came after a security advisory a month later" carries its scope (one library) and stays true under both counts. It doesn't carry the post hoc label; the summary does. Accepted.
3. **Summaries, notice, caption, SVG headline, short form, investigation line, record.** Consistent at the same certainty on four of nine, the two range-built movers and the post hoc label, except for the mcp-mesh point above, which only the record's method note made visible. The investigation page line ("four of the nine pinned projects' first moves, not six of thirteen") stays true under the record's classes; left unchanged.
4. **Introduced error: "A fifth".** In the advisory section, after the new sentence "Of the nine projects built from a pin or lockfile ..., four moved in these 28 hours", the next sentence began "A fifth was made under a project's own bot account", which now reads as a fifth pinned project moving in the 28 hours. It meant the fifth of the six commits (mcp-atlassian, which is one of the four). Fixed.
5. **"for weeks already"** in the Correction notice: mcp-pinot's lead was 8.8 days. Made exact.
6. **Figure.** The longer headline fits within the 720-pixel width in both themes; nothing else in the figure changed.
7. **Writing.** No em or en dashes in the changed text; British English; no internal codes in the pieces' prose.

## Changes I made

- articles/what-moves-a-pin.md, Correction notice. Old: "had held the new release for weeks already; of the nine ... three in the four weeks after the release and two later." New: "had held the new release for 8.8 and 27.8 days already; of the nine ... three in the four weeks after the release and two later. One of those three, mcp-mesh, set its pin after its images had already taken the release through a range; counted with the range-built projects, it is four of eight, against two."
- articles/what-moves-a-pin.md, advisory section. Old: "A fifth was made under a project's own bot account, with a person named as co-author," New: "Of the six commits, one more was made under a project's own bot account, with a person named as co-author,". Old: "The sixth was a person whose message says" New: "The last was a person whose message says".
- articles/what-moves-a-pin.md, closing. Old: "for four of the nine, though three moved in the four weeks after the release." New: "for four of the nine, though three moved in the four weeks after the release, one of them setting a pin its images already held through a range."
- articles/short/what-moves-a-pin.md. Old: "so for pinned projects it was four of nine, against three in the four weeks after the release." New: "so for pinned projects it was four of nine, against three in the four weeks after the release, one of which set a pin its images already held through a range."
- studies/LH007/LH007.md, Corrections entry for 0.3, after "the Answer's own four of the nine found (studies/LH007/review/r0235_counts.out).": added "The nine include mcp-mesh, whose first move set its pin 8.6 days after its range-built images already held 1.28.1, the same shape as mcp-pinot's; classed by the images built before each move, the count is four of eight, with two in the four weeks after the release and two later (studies/LH007/review/r0237_recount.out). Either way the 28 hours hold the largest group."
- Added studies/LH007/review/r0237_recount.py and r0237_recount.out.

These changes are this recheck's own and go to no further reader.

Verdict: clears version 1.1, with the changes above.

Combined disclosure: clears
