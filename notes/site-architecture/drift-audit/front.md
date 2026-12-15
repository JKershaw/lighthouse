# Drift audit, cluster "front" (15 December 2026)

Six findings: 1 misleads a reader about a finding or its standing, 4 confusing, 1 cosmetic.
Pages read as built (site/_site, commit 866d645, footer time 2026-12-15T17:48:39Z): `/`, `/this-week/`, `/investigations/`, `/articles/`, `/essays/`, `/watch/`, `/studies/`, with the four investigation pages for cross-checks.

The clock: no date on these pages is behind because of a fixed clock. The build ran on wall time (footer `datetime` 2026-12-15T17:48:39.687Z; the week span "9 to 15 December 2026" and the cards' "latest read 15 December" agree with it; `site/lib/clock.js:5-6` falls back to `new Date()` when `LIGHTHOUSE_NOW` is unset). The dates that are behind are behind because hand-kept files were last edited before the day's work ended (D-front-2), or because the build ran in a shallow clone (D-front-3).

Checked and found consistent (not reported): the six learned-block cards and their dates against their pieces' headers, notices and records (LH033 1.4's 22.5 million, LH047 0.6's 113 of 3,497 and 89 PyPI requests, the lead's piece summary as deck); the 14 December This week item and the model-found card's Latest against LH036 record 0.4 (`studies/LH036/LH036.md:13`) and releases.md:10; the Live line against `studies/LH054/checkpoints/2026-12-14.md:3`; the Explore counts (68 studies, 23 released findings, 4 essays); every card's "studies under way" and "latest read" against schedule/due.csv; the section-front summaries in site/sections.md against current piece titles and notices; the software-updates page's LH063 line against record 0.2.

### D-front-1 An investigation with a released, reviewed record is labelled "Provisional: No reviewed current account yet"
- Surfaces: A: `/` investigation card "When a model finds the bug": "Provisional No reviewed current account yet. Latest piece: …", with "Latest, 14 Dec: … Our answer so far" (the reviewed record) in the same card; B: `/investigations/model-found-bugs/` "Where it stands Provisional No reviewed current account yet", while the same page's In short (investigations/model-found-bugs.md:15) says "Our reviewed interim record, to the read of 14 December, found …" and "Where the evidence stands" (:42) says "Interim, reviewed against the data and for how it reads, and rechecked (14 December 2026)". Same pattern, weaker: `/` and `/investigations/physical-authority/` card "Provisional No reviewed current account yet", while investigations/physical-authority.md:15 says the baseline record "was reviewed on 16 November" and calls the released piece "Our reader account".
- Authority: releases.md:10 lists LH036 record 0.4 as released on 14 December 2026, no piece, after R-0289, R-0292 and R-0293; schedule/due.csv:460 (LH036-interim-2026-12-14-publish, done) says to "Put the cleared interim version of LH036 on the investigation page, programme.md and the current account". The "Provisional" badge also sits directly before the line naming the latest piece, which is itself Reviewed on the investigation page.
- Kind: certainty mismatch
- Severity: misleads a reader about a finding or its standing
- Cause: a derived field computed from a narrower source than the record. `site/lib/investigation-now.js:54-58` counts as the current account only an investigation's `current:` header naming a released piece (`isReleased`), and `site/lib/model.js:24-28` can rate only an article or essay as Reviewed, so a record released without a piece can never be shown as where an investigation stands; only software-updates has a `current:` field. The publish row's step "put it on the current account" has no field to write.
- Fix that would stop it recurring: let `current:` (or a derived "latest released record" from releases.md's record lines) name a released record and show its own review state, and fail the content check when an In short says "reviewed" while the card says Provisional.

### D-front-2 This week and the Live line stop at 14 December on a build that shows 15 December's reads and release
- Surfaces: A: `/` and `/this-week/` "This week 9 to 15 December 2026" holding one item, of 14 December (site/this-week.md:52), and "Live Monday 14 December. Unreviewed: … PyPI's robot check again kept us out; no new npm worm wave" (site/this-week.md:50); B: on the same front page the cards say "latest read 15 December" (ai-cost-and-spread, software-updates), and `/this-week/`'s Now box says "On watch … New npm worm waves, as they come (15 Dec) · PyPI packages reported as malicious (15 Dec) · Download counts for model repositories reported as malicious (15 Dec) · Amazon's report of AI agents finding a flaw (15 Dec)". The software-updates card has no Latest line although that investigation had a release that day.
- Authority: releases.md:9, LH063 record 0.2 released 15 December 2026 (a study answered, which site/this-week.md:14-16 names as an item a returning reader would want); schedule/due.csv:670, 717, 779, 809 (reads done 15 December, 14:11 to 14:12 UTC); keeper decisions of 15 December that change what Lighthouse does: the PHP account revision dropped and the account "stands as released" (due.csv:80), LH066's project-page reads ended (LH066-read-12 to -14 cancelled), the robotics pilot to rest at closure (due.csv:288). The Editor's visit of 14 December (notes/editor/2026-12-14T1810Z.md:39) left LH063 out because it was then unreleased, correctly.
- Kind: stale summary
- Severity: confusing
- Cause: an update step owned only by the Editor's evening visit (about 18:10 UTC). The Research run released LH063 at 15:26 and the keeper recorded decisions at 17:45 to 17:49; the build at 17:48 came between, so the hand-kept file still described the day before. The publish row only "hands a This week line to the Editor" (due.csv:460, 722), and the Live date is typed by hand while the cards beside it compute theirs from the schedule.
- Fix that would stop it recurring: have the step that releases a record or records a keeper decision add its own dated This week item in the same commit (the Editor then edits rather than originates), or generate a release item from releases.md's dated lines; take the Live line's date from the newest done observe row rather than from the `today:` text.

### D-front-3 /watch/ dates the PHP log 8 December although the lede and the log say it was read until 30 November
- Surfaces: A: `/watch/` "PHP watch: the log … Unreviewed log · 8 December 2026"; B: the same page's lede (site/sections.md:3) "Its one story so far, the PHP emergency, was read until 30 November 2026", and the story's header `ended: 2026-11-30` (watch/php.md). The investigation entries on the same page carry an unlabelled date that is the file's last edit ("What AI activity costs the shared internet … Investigation · 10 December 2026"), beside front-page cards that say that investigation's latest read was 15 December.
- Authority: notes/php-watch-log.md:9, newest entry "## 30 November 2026".
- Kind: derived field wrong (site code)
- Severity: confusing
- Cause: `site/lib/front.js:55` sets `entryDate: p.published || p.changed`; a log and an investigation have no `published`, so the date is the newest git commit touching the file (`site/lib/repo.js:127-152`, gitDates). This build ran in a shallow clone (`git rev-parse --is-shallow-repository` is true) whose root commit 8624e7b is dated 8 December, so every file unchanged since reads 8 December; the CI build checks out with `fetch-depth: 0` (.github/workflows/site.yml:25), but even there the date would be the last edit, not the last entry.
- Fix that would stop it recurring: date a log by its newest `## D Month YYYY` heading (repo.js already parses these days for the watch log) and label an investigation's date as what it is; make gitDates warn or fail when the checkout is shallow.

### D-front-4 The studies index's "Latest checkpoint" lags the reads the schedule and the Now box report
- Surfaces: A: `/studies/` LH068 "Latest checkpoint, unreviewed: 8 December 2026, 20:32 UTC" (a one-off read of npm's documentation, studies/LH068/readings/2026-12-08T2032Z-npm-trusted-publishing.md), LH045 "29 November 2026", LH063 and LH066 none at all; B: `/this-week/` Now box "New npm worm waves, as they come (15 Dec) · PyPI packages reported as malicious (15 Dec) · Download counts for model repositories reported as malicious (15 Dec)"; `/investigations/ai-cost-and-spread/` "Records that roll over … latest read 13 December".
- Authority: schedule/due.csv:809 (LH068-poll-2026-12-15, done), LH045-epoch-2026-12-13 (done), LH063-disabled-read (:717), LH066-read-11 (:779).
- Kind: two derivations disagreeing
- Severity: confusing
- Cause: `site/_includes/entry-study.njk:2` shows `study.checkpoints[0]`, which `site/lib/repo.js:598-600` builds from files in `checkpoints/` and `readings/` only, while the Now box and investigation pages use the schedule's done observe rows (`site/lib/investigation-now.js:16-27`, readsOf). Studies whose reads leave only data directories get no or an old "latest". This is the cause audit.out reports as study-latest-read for the study pages; the index is a second surface with the same fault.
- Fix that would stop it recurring: show the index's (and study page's) newest read from readsOf, and keep "latest checkpoint" only as a link beside it.

### D-front-5 The studies index shows a version and date for some records and none for others, including released ones
- Surfaces: A: `/studies/` "Study, version 0.6, 23 November 2026" (LH047), "Study, version 0.4 …" (LH036, LH042); B: the same index "Write-up" with no version or date for LH038 (0.4), LH046 (0.4), LH048 (0.1, released 7 December), LH057 (0.3) and LH064 (0.3, reviewed).
- Authority: each record's own version line, e.g. studies/LH048/LH048.md:5 "**Version:** 0.1 … **Status: released 7 December 2026**", studies/LH046/LH046.md:5 `version: "0.4"`.
- Kind: derived field wrong (site code)
- Severity: cosmetic
- Cause: a convention the code parses. `site/_includes/entry-study.njk:1` prints `writeup.version` and `docDate` from `parseHeader` (`site/lib/repo.js:435-436`), which reads only a bare `key: value` block at the top of the file; 22 of the 61 records open with an H1 (any version they give sits in a bullet list or prose below it) and 4 with a YAML `---` fence, so their version and date are silently dropped.
- Fix that would stop it recurring: one record-header form, checked by site/content-check.mjs (warn when a record's version cannot be read), or a parser that accepts the fenced and bullet forms.

### D-front-6 Two records call themselves released, but releases.md has no line for either
- Surfaces: A: `/studies/` LH056 "Study, version 0.3 (record; after the evidence review R-0221 and the reader-and-inference review R-0224, rechecked by R-0225; released as a reviewed record, no article)"; studies/LH057/LH057.md version line "released as a reviewed record, no article"; B: `/investigations/software-updates/` (investigations/software-updates.md:105-106) "reviewed record, version 0.3 of 3 December, no article" for both, without "released"; releases.md, whose header says it keeps "records released without a piece", lists only LH036, LH048 and LH063 as records.
- Authority: releases.md (no LH056 or LH057 line); studies/LH056/LH056.md:3; studies/LH057/LH057.md version line. audit.out's study-badge row counts three released records from releases.md, so it misses these two if the headers are right.
- Kind: wrong review or release label
- Severity: confusing
- Cause: a record's release state is free prose in its version line, and the releases.md note is added by hand by whichever run releases it; nothing compares the two.
- Fix that would stop it recurring: a `released: YYYY-MM-DD` header field on records, read by the build and checked against releases.md's record lines.

## On audit.out's rows in this cluster

The six learned-headline rows (site/learned.md:40-45) are not drift: each front headline restates its piece's title at the same certainty, and the lead's deck, the piece's own summary, carries the window ("1 September to 6 December 2026") that the shortened headline drops. The nearest to a difference is :41, "don't say" for the piece's "didn't say", a present tense over November's reads; cosmetic at most. The study-latest-read rows hold, and D-front-4 adds the studies index as a second surface. The study-badge row holds, but D-front-6 suggests the released set is larger than releases.md shows.

## Patterns

1. Hand-kept front copy (This week, the Live line) updated only at the Editor's evening visit, so a build between a release or keeper decision and that visit is behind (D-front-2).
2. Two derivations of the same fact from different sources: checkpoint files against schedule rows for the latest read (D-front-4, and audit.out); a `current:` header against releases.md for what is reviewed (D-front-1).
3. Release and review state kept as free prose in record headers, with no field the build or a check can compare with releases.md (D-front-1, D-front-6).
4. Conventions the code parses silently, dropping or misdating a field rather than warning: header forms (D-front-5), git dates in a shallow clone and for a log whose date belongs to its content (D-front-3).
