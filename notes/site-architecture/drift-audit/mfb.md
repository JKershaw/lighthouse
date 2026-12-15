14 findings in cluster mfb ("When a model finds the bug"): 2 mislead a reader about a finding or its standing, 7 confusing, 5 cosmetic.
Read 15 December 2026 from HEAD 866d645 and site/_site; audit.out's study-badge line (LH036 and LH048, released records badged Provisional) is confirmed for this cluster and not re-reported.

### D-mfb-1 Investigation header says "No reviewed current account yet" under an In short that leads with "Our reviewed interim record"
- Surfaces: A: /investigations/model-found-bugs/ header, "Where it stands Provisional No reviewed current account yet"; B: investigations/model-found-bugs.md:15, "Our reviewed interim record, to the read of 14 December", and :42, "Interim, reviewed against the data and for how it reads, and rechecked (14 December 2026)"; :15 also gives LH048 "reviewed and released on 7 December"
- Authority: releases.md:10 (LH036 record 0.4, released 14 December, no piece) and releases.md:13 (LH048 record 0.1, released 7 December, no piece); studies/LH036/LH036.md:3 version field (R-0289, R-0292, R-0293); studies/LH048/LH048.md:5 "Status: released 7 December 2026 as an interim answer"
- Kind: wrong review or release label
- Severity: misleads a reader about a finding or its standing
- Cause: derived field computed from the wrong source. site/lib/investigation-now.js:54-58 treats only a released piece named in a `current:` header as the current account; this investigation has no `current:` line (only software-updates.md:6 has one), and a record released without a piece can never qualify, so the badge says Provisional whatever the records' standing.
- Fix that would stop it recurring: derive "where it stands" from the released records as well as pieces (record status or releases.md), or let `current:` name a record and fail the build when an investigation's body cites a released record and the header shows none.

### D-mfb-2 Investigation In short repeats the 21 November comparison that R-0292 found materially misleading, without LH064's count
- Surfaces: A: investigations/model-found-bugs.md:15, "jumped from 0.78 to 82.13 per cent on 21 November, the same day the person-found kernel flaw we follow for comparison doubled, with nothing read saying why either moved"; B: the same page's body, :42, which does give "a count under a rule fixed in advance (LH064) found 84 that doubled or halved that day ... nothing shows the two moves are linked"
- Authority: studies/LH036/LH036.md:13, In short of 0.4: "across all of EPSS's flaws, a count under a rule fixed in advance (LH064) found 84 whose score doubled or halved that day ... and nothing shows the two moves are linked"; notes/R-0292-lh036-v04-reader.md:39-43, material problem 1 (giving the two-flaw coincidence without the 84 led the reviewer to read the move as kernel-specific), resolved in the record only (:77)
- Kind: certainty mismatch
- Severity: misleads a reader about a finding or its standing
- Cause: hand copy not updated when the record changed. The Editor carried the 30 November In short forward to 14 December (commit 2708604) and added the 11 December fall, but not the clause the reader review made the record add. The publish row LH036-interim-2026-12-14-publish (ref: the investigation page) had no recheck of the surfaces, unlike LH038's (R-0108).
- Fix that would stop it recurring: when a reader review's material finding rewrites a record's In short, the publish row lists every surface that restates that claim (the investigation In short included), and a fresh reading of those surfaces is part of the row.

### D-mfb-3 programme.md drops the Red Hat caveat the record keeps
- Surfaces: A: programme.md:104, "no Red Hat product listed as affected"; B: investigations/model-found-bugs.md:42, "Red Hat's page listed no product as still affected (three affected entries left it with no fix listed under their names)"
- Authority: studies/LH036/LH036.md:15, "Red Hat's page lists no product as still affected (three affected entries left it with no fix listed under their names)"; :27, those three "are not counted as fixed"
- Kind: certainty mismatch
- Severity: confusing
- Cause: a hand compression in programme.md's "Where the studies stand" line, which restates the record's figures rather than linking them (AGENTS.md: a summary links to its current account rather than duplicating figures)
- Fix that would stop it recurring: keep programme.md's study lines to status and a link to the record's In short, with no figures restated, so that a dropped qualifier has nowhere to happen.

### D-mfb-4 The released piece still counts SUSE "products", the unit that LH036's later review found misleading; no notice
- Surfaces: A: articles/model-found-flaw-dates.md:56, "SUSE listed a released kernel for 42 of the 121 products it names with a main kernel package"; B: investigations/model-found-bugs.md:42 and programme.md:104, now "entries on its tracker ... a count of tracker entries, not a share of SUSE systems"
- Authority: studies/LH036/LH036.md:15, "product entries on its page ... so the count is not a share of SUSE systems"; notes/R-0292-lh036-v04-reader.md:45-50, material problem 2 (the wording "products it names" was read as SUSE having fixed a third of its products); its carry-over list (:50) names the investigation page and programme.md, not the piece
- Kind: stale summary
- Severity: confusing
- Cause: an update step nobody owns. A reader review of a later record version changes a unit, and the resolution carries it to the surfaces it names. Nothing checks released pieces that rest on an earlier version of the same record (the piece cites LH036 0.2, colophon :66) for a "Later evidence" decision.
- Fix that would stop it recurring: when a record's review changes the wording or unit of a figure, list every released piece that cites that record (from the colophons or the lineage catalogue) and record a notice-or-not decision for each.

### D-mfb-5 "From ... the interim record below" now points at version 0.4; the piece rests on 0.2
- Surfaces: A: investigations/model-found-bugs.md:40, "A piece, released 27 November 2026 ... from the disclosure timeline (0.4) and the interim record below"; the paragraph below (:42) describes "version 0.4, to the read of 14 December"
- Authority: articles/model-found-flaw-dates.md:66 colophon, "the core watch's interim record at version 0.2"; releases.md:37, "studies/LH036 (interim record 0.2)"
- Kind: broken or misdirected link
- Severity: confusing
- Cause: a relative, hand-written reference that was true when written (the paragraph below was then 0.2). The paragraph it points to was later rewritten in place for 0.3 and 0.4.
- Fix that would stop it recurring: name a piece's sources by record and version taken from its colophon (or have the page show them under the piece link), never "the record below".

### D-mfb-6 LH038's revision is promised "by 13 January 2027"; the schedule cannot start it before 14 January
- Surfaces: A: studies/LH038/LH038.md:21 (In short, also on /studies/LH038/), "one revision follows after the core watch stops, by 13 January 2027"; B: articles/model-found-flaw-dates.md:62, "The dates will be read once more after the twice-weekly watch stops, by 13 January 2027"
- Authority: schedule/due.csv row LH038-revise: earliest 2027-01-14, latest 2027-01-31, depends on LH036-stop; studies/LH038/brief.md:59, "revised once after LH036's stop (on or before 13 January 2027)": the date bounds the stop, not the revision
- Kind: contradiction between surfaces
- Severity: confusing
- Cause: the brief's parenthetical date for LH036's stop was rewritten in the record and the piece as a deadline for the revision itself
- Fix that would stop it recurring: give the next revision's date from the schedule row. The piece header already supports `next-revision`, so the build can check it against due.csv and keep the date out of hand-written prose.

### D-mfb-7 LH054's study page opens with "Nothing ... has been read under this brief yet" above its eighth read
- Surfaces: A: /studies/LH054/, "In short. ... Nothing about its fix states has been read under this brief yet, though a scout saw Debian's tracker list fixed builds two days after disclosure"; B: the same page, "Latest read, 14 December 2026 ... The eighth read ... Ubuntu's status table now reads 'released' ... in all seven affected releases"
- Authority: studies/LH054/brief.md:3, "In short (not part of the protocol)", written before the first read; schedule/due.csv LH054-2026-11-19 to LH054-2026-12-14 done (eight reads); checkpoints/2026-11-30-comparison.md
- Kind: derived field wrong (site code)
- Severity: confusing
- Cause: site/lib/repo.js:593 makes the brief the study's lead when there is no record, and site/_includes/index-study.njk:8 shows its opening as the study's "In short." without saying that it is the brief's opening from before any read
- Fix that would stop it recurring: when the lead is a brief, label its opening "The brief (fixed <date>)", or show the newest checkpoint's In short first.

### D-mfb-8 The cluster's study pages show version and standing three different ways
- Surfaces: A: /studies/LH036/, "Study, version 0.4 (interim ... R-0293 ... cleared what both rounds wrote ...), 14 December 2026"; B: /studies/LH038/, "Write-up" with no version or date; C: /studies/LH048/, "Write-up" with no version and no "released"; and all three badged Provisional (audit.out study-badge)
- Authority: studies/LH038/LH038.md:1-17 (`version: 0.4`, `date: 2026-11-21`, inside `---` YAML delimiters); studies/LH048/LH048.md:5 (a bullet "Version: 0.1 ... released 7 December 2026")
- Kind: derived field wrong (site code)
- Severity: cosmetic
- Cause: a convention the code parses. site/lib/header.js:20 returns null when the first line is `---`, so LH038's header (and with it kind, version and date) is lost. The record page /studies/LH038/LH038/ also hides the header, so its status and reviews are not shown. LH048 keeps its header as a bullet list, which the parser never reads. site/_includes/entry-study.njk:1 then falls back to "Write-up".
- Fix that would stop it recurring: one record-header format, with a build warning when a studies/LHnnn/LHnnn.md header yields no version.

### D-mfb-9 LH064 is reported as this investigation's reviewed evidence but is not one of its studies
- Surfaces: A: investigations/model-found-bugs.md:42 and :44, "How busy was 21 November for EPSS? (reviewed record, 2 December 2026, no article)" citing LH064 0.3; B: the same file's `studies:` list (:7-11, LH036, LH038, LH048, LH054), from which the page derives "4 studies"; /studies/LH064/ has the crumb "Lighthouse › Studies", with no investigation
- Authority: studies/LH064/LH064.md:3 (In short about the two kernel flaws this investigation follows) and :5 (version 0.3, reviewed); no investigation lists LH064
- Kind: other (membership)
- Severity: confusing
- Cause: membership is hand-kept in the header, and the body is edited separately. Nothing compares the studies an investigation's account cites with the studies it lists.
- Fix that would stop it recurring: a build check that every study record linked from an investigation's In short or account is in some investigation's `studies:` list, with this one the default.

### D-mfb-10 Question 2 still describes LH038's amendment read and version 0.4 as to come
- Surfaces: A: investigations/model-found-bugs.md:26, "an amendment of 20 November adds one read, by 4 December, of SUSE's announcement-list archive ... with a reviewed record 0.4 before anything here changes"; B: the same page, :42, "reviewed and rechecked on 18 November and again at version 0.4 on 21 November"
- Authority: studies/LH038/LH038.md:96 (version 0.4, 21 November, cleared by R-0105, R-0106, R-0107); due.csv LH038-suse-read and LH038-v04 done
- Kind: stale summary
- Severity: cosmetic
- Cause: the Questions section mixes design with plan and status, and nobody updates its plan sentences once the plan has run. The LH038-v04-surfaces row (R-0108) updated the account paragraph only.
- Fix that would stop it recurring: keep Questions to the design, and take status from the derived study list and the account paragraph.

### D-mfb-11 programme.md's study-status heading is dated a month before its contents
- Surfaces: A: programme.md:99, "### Where the studies stand, 14 November 2026", and :3, "revised 14 November 2026 (last: where the studies stand ...)"; B: programme.md:104, the bullet under that heading, with "reached version 0.4 on 14 December"
- Authority: studies/LH036/LH036.md:4 (date 2026-12-14); git log of programme.md
- Kind: stale summary
- Severity: cosmetic
- Cause: bullets are edited in place by each publish row, and the heading's and the file's revision dates belong to no row
- Fix that would stop it recurring: drop the hand-written dates from the heading and the opening line, or generate them from the file's last commit.

### D-mfb-12 programme.md links the records' answers to the studies' briefs
- Surfaces: A: programme.md:104, "[LH036](studies/LH036/brief.md) ... its interim record reached version 0.4" and "[LH048](studies/LH048/brief.md) ... its interim record 0.1, reviewed 7 December"; B: investigations/model-found-bugs.md:15 and :27, which link studies/LH048/LH048.md and studies/LH036/LH036.md
- Authority: the records studies/LH036/LH036.md (0.4) and studies/LH048/LH048.md (0.1) hold the answers quoted
- Kind: broken or misdirected link
- Severity: cosmetic
- Cause: the links were written when the studies had only briefs (the LH038 link in the same bullet was later moved to its record), and nothing ever updated them
- Fix that would stop it recurring: link a study's derived page (/studies/LHnnn/), which always leads with the current record, instead of a file inside it.

### D-mfb-13 LH048's released record still says it "goes first to its evidence review"
- Surfaces: A: studies/LH048/LH048.md:155 (Next), "This interim version goes first to its evidence review, then the reader-and-inference review and a fresh recheck"; B: studies/LH048/LH048.md:5, "Status: released 7 December 2026 as an interim answer, after an evidence review (R-0260), a reader-and-inference review (R-0264) ... and a fresh recheck (R-0266, cleared)"
- Authority: releases.md:13; due.csv LH048-interim-evidence-review, -reader-review, -recheck and -publish all done 7 December
- Kind: stale summary
- Severity: cosmetic
- Cause: the release step (row LH048-interim-publish) updated the status line and Corrections but not the Next section, which was written before review
- Fix that would stop it recurring: a release lint that flags future-tense review sentences ("goes to its evidence review", "unreviewed") in a record whose status says released.

### D-mfb-14 The editorial label for LH036 says "a model exploited" the flaw
- Surfaces: A: site/sections.md:62, "studies/LH036 | The kernel flaw a model exploited", shown in the investigation's study list and the crumbs of LH036's files; B: investigations/model-found-bugs.md:15, "one Linux kernel flaw that Anthropic says its model wrote an exploit for", and :36, "It does not ... claim in Lighthouse's voice that the flaw is being exploited"
- Authority: studies/LH036/LH036.md:13, "Anthropic said on 27 October that its model wrote a working exploit"; :212, "What the study cannot say: whether anyone has exploited the bug"
- Kind: certainty mismatch
- Severity: confusing
- Cause: study labels are editorial inputs in site/sections.md, outside any review, and are read by site/lib/repo.js:664 for every reader surface
- Fix that would stop it recurring: put study labels through the same reading as the In short they sit beside (or derive them from the record's title), and attribute any claim in them.

## Patterns

- Hand-kept summaries were not carried forward when a record's review changed its wording (D-2, D-3, D-4, D-5, D-10, D-12). A publish row names some surfaces, and no one rechecks the rest, released pieces included.
- Site code read the wrong source or missed a convention (D-1, D-7, D-8). Standing was derived only from pieces and a `current:` header, a brief's opening was shown as the study's In short, and record headers came in three formats, of which the parser reads one.
- Dates and plans were written into prose instead of taken from schedule/due.csv (D-6, D-10, D-11, D-13).
- Editorial inputs that no review covers (D-14, and the In short the Editor carried forward in D-2).
- Membership and links were kept by hand in headers and never compared with the body (D-9, D-12).
