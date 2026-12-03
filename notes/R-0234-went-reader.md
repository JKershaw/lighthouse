# R-0234: reader reading of "Where a software update went", stage one

On 3 December 2026 I read three files only: the piece articles/where-a-software-update-went.md (version 1.0, released 26 September 2026), its figure articles/where-a-software-update-went-timeline.svg (as source, not rendered), and README.md at the repository root. The piece has no short form, so none was read. README.md has had no "Current focus" section since a rewrite, so I read its opening paragraphs instead; they do not mention this piece. I did not open the study record, its brief or data, programme.md, the investigation page, any note in notes/, releases.md or the git history, and I followed no links.

## What a reader would believe, written before reading the record

Said back: "They followed one new version of an AI-tooling Python library, mcp 1.27.0, for four weeks in spring 2026. Four of nine dependent projects took it up, and one passed it on a step further through an exact pin. Public records show where and when it went, but not why, and not whether anyone actually installed or ran it."

Observed: the release minute on the package index; dated commits changing pins and lockfiles in four projects; five projects staying on 1.26.0 or not using the library; one onward release still pinning 1.27.0; two commits declaring an AI coding tool.

Explained: each move is called ordinary maintenance (habitual pin-bumping, a bulk lockfile refresh, pinning another dependency's needs, a first adoption), after bots and shared authors were checked and ruled out as far as the tests reach.

Caused: nothing, explicitly. Only the order of events is established; the release is not shown to have prompted any move. A reader may still loosely take "took it up" as a response to the release. The claim that the installation gap is "built in" reads as the writers' opinion.

Limits a reader notices: one release, ten projects, four weeks; four in nine is not a rate, and the sample leans towards adopters; history read five months later, with deleted branches and one project's earlier history unread; the archive holds none of the four movers.

## Stage two: against the record

Read on 3 December 2026: studies/LH002/ (LH002.md version 0.2, brief.md, cohort.md, the data tables used below, the scripts listed, both figures), investigations/software-updates.md, programme.md's Next (with its LH002, LH005 and LH006 entries under Answered, which Next points to), studies/LH003/brief.md and studies/LH005/brief.md. Not read: other notes, releases.md, commit messages, and the later studies' records beyond what the investigation page and programme.md say of them. The figure was rendered in headless Chromium at 720 and 820 pixels, light and dark, and as an image scaled to the page width. My calculation is studies/LH002/review/r0234_check.py, output in r0234_check_output.txt.

**What the round establishes**

The measurements hold. From the retained tables I reproduced the five commits that took up 1.27.0 and their lags (2.1, 6.2, 11.0, 11.4 and 20.3 days after publication), the 22 minutes from R03's pin to its release (18:26:34 to 18:49:02 UTC), the 18 moves of R03's exact pin to the newest release since 1 August 2025 (median 3.2 days, 9 of 18 within 3 days; this window's 6.2 days ranks 13th of 18; the table's 19 exact-pin rows include one step back to an older release, which the 18 rightly leave out), and the 2,508 commits. The record's explanations, its caveats on causation and installation, and the selection on uptake are carried into the piece faithfully, and the piece's "not why" and "no source we read" sit within what the record supports for its window and sources. The stage-one reading matches the record except where noted below.

**Material claim problems**

1. *No later-evidence notice, and one of the "did not take it up" projects shipped the new version.* Passage: articles/where-a-software-update-went.md, "The other five projects did not take it up: two stayed pinned to 1.26.0, two still had 1.26.0 in their lockfiles at the end", the figure's "two pins and two lockfiles ended on 1.26.0", and "A lockfile, then, records a choice a project made for itself". Evidence: programme.md, Answered, LH006: "agentcrew's repository locked 1.26.0 until 24 April, and LH002 counted it as not moving, but its images held 1.27.0 from 8 April, 5.5 days after the release, because its Dockerfile resolves an open range and ignores the lockfile"; the investigation page, How the inquiry developed: images "showed a project's software holding a version its own lockfile did not name". The repository measurement is right, but the piece treats a repository's lockfile as the project's uptake, and later evidence shows the project's own published software moved within days while the lockfile did not. The same later work (LH005, programme.md) connected the release to downloads, including 35,024 downloads of the pinning project's releases, so the piece's "We think this gap is built in" now reads more strongly than the investigation's account, which places the boundary at the download and the image, not at the registry. The piece says "Corrections: none since release" and carries no notice. Resolution: add a dated "Later evidence" notice near the opening saying that a later reading of published images found one of the five non-movers shipping 1.27.0 from 8 April because its image ignores its lockfile, and that the download log and published images later carried the trail past the projects to downloads and installations, though not to anything run; link the two later pieces, and add the matching line on the investigation page.

2. *The summary's window.* Passage: summary, "four took it up within four weeks"; the figure title "four weeks". Evidence: the four weeks run from 26 March; only 20.4 days follow the release (r0234_check_output.txt, first line), and the last uptake is at 20.3 days. A reader would take it as four weeks after the release. The error runs in the conservative direction, but it is an absolute's window stated wrongly. Resolution: "within three weeks of the release" in the summary, or "in the four weeks around it".

3. *The bot test reads stronger than it is.* Passage: "None of the moves was made by an identified bot" and "We read all four as ordinary maintenance, and nothing in the records points past it." Evidence: LH002.md, Findings: the busy project's 1,482 commits, 52.9 a day on every day, 90 per cent under one account, 91 per cent of changed lines rewritten JSON, "equally consistent with automation, with a person committing generated data, or with both, and the record does not say which"; Limits: author classes are crude and catch only self-declaring bots. A reader would believe automation had been tested and excluded for all four moves; for the busy project's move it could not be. Resolution: one clause after the bot sentence, for example "That test only catches bots that say so, and the busy project's pace, about 53 commits a day, fits automation as well as a person; the record can't say which."

**Readability**

- Name what "ordinary" is set against. For the opening project the plain account, a habit of moving to each new release, is itself a response to the release, so "It does not show that the release prompted the move" followed by that habit can read as a contradiction. Saying the tests were for something beyond routine upkeep (a bot, a shared maintainer, a coordinated push) would remove it.
- "the group leans towards projects that took it up" understates the record's "selected on uptake": seven of nine were chosen because the index lists them as users of the new version.
- The figure is legible in both themes and scales cleanly, though its 11.5 to 13 pixel text becomes small at phone width; a note under it on what the hatching means would help readers who miss the alt text.

**Next step**

For this piece, the next step is editorial: the notice in problem 1, the summary fix and the clause in problem 3, then a fresh agent's one reading before republishing as version 1.1. For research, the explanations in play for the moves (routine upkeep, a release-prompted habit, undeclared automation) cannot be told apart by any source the investigation proposes: commit addresses and trailers cannot reveal automation that does not declare itself, and the pull-request and release pages that might record reasons were refused to anonymous reads. LH002's two remaining candidates would not change that. The exact-pin census (issue #4) would give an unselected lag distribution, a real improvement on "how fast" for pins, but needs a BigQuery account a person must decide on, and later studies already timed pins across libraries. Reading the whole April window of GH Archive (issue #5, about 24 GB) would test one hour no current claim rests on, and LH046 shows the archive's later files changed, which a completeness study would need to separate first. I recommend no further study from LH002; let the "why" question stay with the later pin studies, where it rests unsettled.

Combined disclosure: clears.

## Resolution, by the driving session

Research run 2026-12-03T203120Z-anthropic-research, 3 December 2026. Checked against the record before acting: agentcrew is LH002's R01 (studies/LH002/brief.md, cohort.md), and programme.md's LH006 entry and articles/what-an-image-holds.md give its images holding 1.27.0 from 8 April; the window's 20.4 days after the release is from r0234_check_output.txt.

1. Accepted. A dated "Later evidence, 3 December 2026" notice after the byline: agentcrew's images shipped 1.27.0 from 8 April because the image recipe ignores the lockfile; the four in nine counts repositories; later readings found public records of downloads (fetches) and, for software published as images, of installation; "no source we read" holds for the sources read here; none shows what anyone ran. Linked to the two later pieces. Investigation page, How the inquiry developed: one parenthesis naming the notice.
2. Accepted: the summary now reads "four took it up in their repositories within three weeks of the release". The figure's "four weeks" names the observation window, which is right, and is left.
3. Accepted: a sentence after the bot test ("That test only catches bots that say so, though, and the busy project's pace, about 53 commits a day, fits automation as well as a person: the record can't say which.") and a clause on "ordinary maintenance" ("though for the busy project the records couldn't rule out undeclared automation").

Readability: the second suggestion taken ("the group was chosen largely from projects that took it up"); the first and third not taken (the figure's single dark panel is how the early figures were drawn and reads in both themes, by the reviewer's own render).

Version 1.1, with a `revised:` line and colophon. Next step: no further study from LH002, as the reviewer recommends; the why question stays with the later pin studies.
