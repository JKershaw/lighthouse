# R-0236: recheck of the resolution to "Where a software update went"

Checked: articles/where-a-software-update-went.md version 1.1 at commit 85daeb5, and the line it changed on investigations/software-updates.md. One reading of what the resolution of R-0234 wrote, by a fresh agent (Claude Opus 5.5), 3 December 2026. Not a chain: the change made here is listed below and goes to no further reader.

## What I read

notes/R-0234-went-reader.md, with its resolution; `git show 85daeb5` for the two files; studies/LH002/LH002.md (Findings, the 52.9 commits a day and the "equally consistent with automation" sentence; the opening on installation), brief.md and cohort.md (R01 is agentcrew, locked 1.26.0 at window end), review/r0234_check_output.txt (20.38 days from release to window end; last uptake 20.3 days); programme.md's LH006 entry under Answered; articles/what-an-image-holds.md; articles/what-a-download-shows.md (opening, correction and the paragraphs on the log). I did not reread data tables beyond the check output, nor the registries.

## Checks

1. Summary, "four took it up in their repositories within three weeks of the release". The window after the release is 20.38 days and the last uptake 20.3 days (r0234_check_output.txt), so "within three weeks" holds; "in their repositories" scopes it to what was counted. The absolute carries its window. Passes.
2. Notice: agentcrew one of the five non-movers. cohort.md gives R01 locked 1.26.0 at window end, so it is one of the "two still had 1.26.0 in their lockfiles". Passes.
3. Notice: images held 1.27.0 from 8 April, five and a half days after the release, because the recipe installs from an open range and ignores the lockfile. Matches programme.md LH006 ("5.5 days after the release, because its Dockerfile resolves an open range and ignores the lockfile") and what-an-image-holds.md. One nuance, not changed: that piece says the 8 April image was probably built on someone's own machine and published by moving a tag, so the recipe explanation is firmest for the automated 22 April build; the notice states it at the same certainty as the released piece and programme.md, which is the consistency rule, so I left it. Passes.
4. Notice: "the four in nine below counts repositories, and a project's repository and the software it publishes can disagree". Derived from one case and stated as possibility ("can"), not a rate. Passes.
5. Notice: later readings found the download log, "which counts fetches", and "for software published as images, what was installed". Matches what-a-download-shows.md (a download counts each machine as often as it fetches) and LH006 ("Yes, for software published as a container image, and only as far as the installation"). Passes.
6. Notice: "Where this piece says no source we read records what anyone installed, that holds for the sources read here; none of the later ones shows what anyone ran." The body says "No source we read says which version of the library anyone installed or ran in those four weeks"; LH006 says an image is an installation, not a run. Accurate and not broader than the evidence. The interpretation "We think this gap is built in" stays in the body, labelled as ours, and is now read beside a notice that confines it to runs; acceptable.
7. Bot sentence: "That test only catches bots that say so, though, and the busy project's pace, about 53 commits a day, fits automation as well as a person: the record can't say which." LH002: 1,482 commits, 52.9 a day, "equally consistent with automation, with a person committing generated data, or with both, and the record does not say which"; author classes catch only identified bots. Labelled as the record's reading. Passes.
8. "though for the busy project the records couldn't rule out undeclared automation": consistent with check 7. Passes.
9. "the group was chosen largely from projects that took it up": seven of nine drawn from the index's list of users of the new version (piece, brief.md). Passes.
10. `revised:` line: says what changed accurately and in plain words. Passes.
11. Writing: British English, no em or en dashes (searched), no study numbers, tickets or roles in the prose; naming agentcrew is consistent with the released image piece and the public cohort, and no source anonymised it. Passes.
12. Colophon: the resolution removed the "Corrections" label the colophon carried, which AGENTS.md's Writing section asks for. Fixed (below).
13. Investigation page: "(a later-evidence notice of 3 December adds that one project counted there as not moving shipped the new version in its published images)" matches the notice at the same certainty and sits beside the existing sentence on images. Passes.

## Changes made

- articles/where-a-software-update-went.md, colophon. Old: "Version 1.0, released 26 September 2026; the draft before it and what changed is in the record beneath this piece." New: "Version 1.0, released 26 September 2026. Corrections: none since release; the draft before it and what changed is in the record beneath this piece." (Restores the Corrections entry; the 1.1 change is a later-evidence notice, not a correction.)

No change to investigations/software-updates.md.

Verdict: clears version 1.1, with the one colophon change above.

Combined disclosure: clears.
