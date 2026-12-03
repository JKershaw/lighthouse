# R-0230: recheck of the resolution of R-0228 ("What a download shows", version 1.1)

**In short.** A fresh agent read once what the resolution of the reader review R-0228 wrote into the two pieces and the LH005 record (commit 64fc729), against the retained files. Every new figure matches the data; the labels and the post hoc disclosure are right. Two things were stated a little more surely or loosely than the files allow, and both were fixed here: the nine projects' "1 per cent" is the downloads of their own packages, which can't count installs from their source code, and the 28 September notice's "every installer" now reads as pooled. Cleared for version 1.1 of both pieces with these changes.

Recheck by a fresh Lighthouse subagent (Claude Code, Opus 5.5), 3 December 2026. One reading, not a chain; the changes below are listed here and not sent to another reader.

## What was read

- notes/R-0228-download-reader.md, including "Resolution, by the driving session".
- `git show 64fc729 --stat` and `git diff 64fc729~1 64fc729` (the two pieces, the record; the note's own resolution section).
- articles/what-a-download-shows.md and articles/short/what-a-download-shows.md as they stand.
- studies/LH005/: LH005.md (0.3), data/cohort_window_totals.csv, data/clickpy_mcp_daily_by_installer_window.csv, review/r0228_checks.py and r0228_checks.txt.
- studies/LH002/cohort.md (membership and frames).
- studies/LH011/LH011.md version 0.4 (Answer, the CI paragraph, Findings "None did for eleven").
- schedule/research-safety.md (for the disclosure check).

## Reproduced

- `python3 -I studies/LH005/review/r0228_checks.py studies/LH005/data` gives output byte-identical to review/r0228_checks.txt (the script takes the data directory as its argument).
- uv's share, 3 to 22 April, from data/clickpy_mcp_daily_by_installer_window.csv (offline, inline Python): 79.2 per cent of all `mcp` downloads (of 164,058,819) and 81.3 per cent of 1.27.0's (of 94,095,825). Matches the resolution.
- cohort_window_totals.csv: nine packages 2,226,011 of 219,835,062, 1.01 per cent; mistral-vibe alone is 2,074,948 of that.
- LH002 cohort.md: R01 to R07 are frame A, "the 34 direct dependents of `mcp` 1.27.0 that Open Source Insights lists"; R08, R09 frame B. "Seven of them were picked because they were listed as using the new version" is fair.
- LH011 0.4: 26 and 11 of 37; median of project medians -6.6 points; LH005's gap of 38 points "measured over 3 to 22 April and over all installers". The notice's figures stand.

## Each changed passage and verdict

1. **Titles (both).** "A new release was half of a library's downloads within two days, but the log can't say where it was installed or whether anyone ran it." 48.1 per cent on 3 April, 51.0 on 4 April: "within two days" is right and is the window for the absolute. Speaks of downloads, not uptake. Sound.
2. **Summaries.** Full: "fills the downloads, which isn't the same as how many machines take it". Short: "carried in large part, we think ... Half of the downloads need not be half of the machines". Labelled as reading; no download read as a machine. Sound. The full piece says "much of it" and "most of these downloads" in places and the short "in large part"; all are labelled as our reading and sit at about the same certainty as the record's "on this reading, mostly". Left.
3. **"A download counts each machine as often as it fetches"** (both bodies, notices, revised lines). True to LH005 Limits and the house rule. Sound.
4. **The nine projects.** "The nine projects couldn't have. Their own packages were downloaded about 2.2 million times ... about 1 per cent." The figure is right, but "couldn't have" rests on each of their installs showing up as a download of their package. Installs straight from a project's source code fetch `mcp` without fetching the project's package, and LH005 neither counted nor estimated them. The figure bounds what the packages carried, not what the projects did. Narrowed to the packages in the body, opening, notice, closing section, revised lines and the record's Answer (changes 1 to 7). With that, sound.
5. **"The log doesn't say whose requests/ranges they were ... we didn't examine the library's many other users, or people installing it by name."** True to the record (no field ties a download to a dependent; no other dependent examined). Sound.
6. **uv "close to its share of all the library's downloads".** 81.3 against 79.2 per cent, reproduced. Sound, and the piece draws the right inference ("how this library is fetched rather than why").
7. **The build-server split.** 8.0 against 58.9 (uv), 22.4 against 15.8 (pip), uv 81 per cent of 1.27.0: reproduced. Labelled in the body as looked at in December, after the counts, at a reader's request, two comparisons, untested on other libraries; the record labels it post hoc with its two comparisons and names LH011's retained CI reads as what could test it, saying no brief or issue does yet. "So the overall figure mostly describes uv's traffic": fair, uv being about four fifths of both 1.27.0's and 1.26.0's downloads in those days. The notice's "which we did only now, after a reader asked" carries the post hoc label without the count, and the body gives it; acceptable. Sound.
8. **"Nor does it say directly that ranges were at work. One thing in it fits, and another fits only in part."** Matches the record's narrowed Answer. Sound.
9. **Later-evidence notice (unchanged by the round)**, "this library's gap was 38 points over three weeks and every installer". After the new split shows the gap reverses within pip, "every installer" could read as "in each installer". LH011 says "over all installers". Changed to "all installers together" in both pieces (changes 8, 9). "None were for eleven" checked against LH011 0.4: right.
10. **Correction notices and revised lines.** Say what changed and why, give no new figure, consistent with the body and with each other (the short form says two passages, since it carries no flag passage, and points to the full piece for the third). Sound after change 4.
11. **Colophons.** Version 1.1, 3 December 2026; name the reader review and this recheck by link; the full colophon names record version 0.3 and why. Consistent.
12. **LH005 record (0.3).** In short, Answer, CI paragraph and Corrections entry match the data and the pieces; the Corrections entry says what changed, why, whether conclusions changed, and where 0.2 is (496af31). Sound after change 7.

Writing: British English; no em or en dashes in either piece or the record (checked by code point); plain voice. The short form's "though their own packages were about 1 per cent ..., too few to have carried it either way" reads slightly oddly but is correct; left.

Not checked: the full piece's figure (unchanged by the round); releases.md, the investigation page and the front page (outside this recheck); the site rendering.

## Changes made in this recheck

articles/what-a-download-shows.md

1. revised line: "the nine projects we watched were about 1 per cent of the downloads, so they couldn't have carried the release either way" → "the nine projects' own packages were about 1 per cent of the downloads, so they couldn't have carried the release either way".
2. Opening: "and the nine projects far too small to have carried that;" → "and the nine projects' own packages far too small to have carried that;".
3. Correction notice: "But the nine projects we watched were about 1 per cent of the library's downloads, and seven of them were picked because they were listed as using the new version, so they couldn't have carried it either way," → "But the nine projects' own packages were about 1 per cent of the library's downloads, and seven of the projects were picked because they were listed as using the new version, so their packages couldn't have carried it either way,".
4. "What carried it": "The nine projects couldn't have. Their own packages were downloaded about 2.2 million times in the four weeks, about 1 per cent of the library's 220 million, and seven" → "The nine projects' packages couldn't have. They were downloaded about 2.2 million times in the four weeks, about 1 per cent of the library's 220 million (copies installed straight from a project's source code don't show up there), and seven".
5. "What the record sees": "The projects we watched were far too small to account for that." → "The projects we watched, going by their own packages' downloads, were far too small to account for that."
6. Later-evidence notice: "over three weeks and every installer." → "over three weeks and all installers together."

articles/short/what-a-download-shows.md

- revised line: "and the nine projects we watched were about 1 per cent of the downloads, so" → "and the nine projects' own packages were about 1 per cent of the downloads, so".
- Later-evidence notice: "over three weeks and every installer." → "over three weeks and all installers together."

studies/LH005/LH005.md

7. Answer: "1.01 per cent (data/cohort_window_totals.csv), too few to have carried it either way;" → "1.01 per cent (data/cohort_window_totals.csv), too few to have carried it either way (installs of a dependent from its source code, which fetch `mcp` without fetching the dependent's package, are not counted there and were not estimated);".

No figure changed; no conclusion changed.

## Disclosure

Combined disclosure check (schedule/research-safety.md): the round and these changes add aggregate public download counts of an ordinary library, an installer split and a caveat; no new source, host, mechanism, person or join. No concern.

## Verdict

Cleared for version 1.1 of both pieces, with the changes above.
