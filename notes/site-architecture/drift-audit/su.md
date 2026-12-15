# Drift audit, cluster "su": Where software updates go (15 December 2026)

15 findings: 2 mislead a reader about a finding or its standing, 9 are confusing, 4 are cosmetic.
The audit.out rows for this cluster (LH033 latest read on the study page against the investigation; no latest read shown for LH013, LH046, LH063, LH066) are confirmed as stated and not repeated below. D-su-12 adds the opposite case, where the study page shows a later "read" than the schedule.

### D-su-1 The synthesis's short form still sets the two thirty-library counts against each other, which the full form corrected on 3 December
- Surfaces: A: articles/short/where-software-updates-go.md:24 (`/articles/short/where-software-updates-go/`), "Whether a fix whose own notes say it mends a flaw draws pinned software sooner is not settled: added up it leans that way, but counted one library at a time we could not tell." It has no Correction notice and no `revised:` entry. B: articles/where-software-updates-go.md:20, "Correction, 3 December 2026. Version 1.1 said the two ways of counting thirty libraries, added up and library by library, gave different answers. They didn't: by our own rule both leaned towards the fixes that said so, the pooled count by more, and neither could tell its lean from chance." The investigation page links this short form from its pieces list ("Where does a software update go once it is released? (short form)").
- Authority: articles/the-lead-was-a-few-libraries.md:19 (Correction, 3 December) and the full synthesis, version 1.3. releases.md:23 lists the 3 December correction for the full synthesis and for the-lead's short form, but not for the synthesis's short form. releases.md:27 says "its short form unchanged" for 2 December.
- Kind: certainty mismatch
- Severity: misleads a reader about a finding or its standing
- Cause: the correction went into the full form and into the other piece's short form, but the synthesis's short form is a separate hand-written copy. Nothing ties a short form to the Correction notices of its full form. repo.js:564 follows the full form only for investigation membership.
- Fix that would stop it recurring: a build check that each Correction notice on a full form is either carried on its short form or explicitly waived in the short form's header.

### D-su-2 programme.md calls LH037 unreviewed and still reading, then in the same bullet reviewed and closed
- Surfaces: A: programme.md:103, "[LH037](studies/LH037/brief.md), vendors that ship PHP, reads twice a week to 3 December, unreviewed except one vendor's class, set at review (notes/R-0068)". B: the same line, further on, "[LH037](studies/LH037/LH037.md), vendor statements on October's PHP flaws, closed collection on 3 December and its record reached version 0.3 the same day after an evidence review, a reader review and a recheck (no article)". C: investigations/software-updates.md:99, "a reviewed record of 3 December 2026 (version 0.3)".
- Authority: studies/LH037/LH037.md header: "status: reviewed record 0.3 ... released as a reviewed record, no article", dated 2026-12-03.
- Kind: wrong review or release label
- Severity: misleads a reader about a finding or its standing
- Cause: the bullet grows by appending a sentence each time a study changes. The older sentence about the same study is never removed, so the bullet holds both states.
- Fix that would stop it recurring: keep one entry per study in "Where the studies stand", keyed by study id (or generate the status clause from the record header), so that an update replaces the entry and cannot sit beside it.

### D-su-3 Two surfaces still describe the PHP account's revision as pending after the keeper dropped it on 15 December, and the developing story never says what became of its flags
- Surfaces: A: investigations/software-updates.md:116 (LH030 line, undated), "A dated notice on the PHP piece is drafted for its revision." B: programme.md:103 (LH031 clause), "so the PHP account's revision must not read it as no fix before Dream's dated steps (a release-notes read is proposed as P-0058)". C: `/watch/php/` shows the account's summary unchanged ("which it is handling in its regular release cycle"). The thread ends on the log of 30 November, "The 26 November flag (Google and Splunk tie CVE-2026-115560 to PHP's 19 November releases) still waits on Research", and earlier entries say "Any wording waits for LH030's closure and record, and their reviews" (19 November) and defer to "the PHP account's next reviewed revision (row php-account-rev)". Nothing on the page records the outcome.
- Authority: proposals.md:28 (keeper, 15 December: "Dropped: ... php-advisory-gate with the PHP account's revision it held (eight re-tests, no change)"). schedule/due.csv:80 php-account-rev and :361 php-advisory-gate, both `cancelled` on 2026-12-15T17:45, "the PHP account stands as released". studies/LH030/LH030.md 1.2 (reviewed) records the 19 November releases and the trackers' fixes.
- Kind: stale summary
- Severity: confusing
- Cause: the keeper commit bcb4057 updated only the LH066 line of the investigation page and nothing about the PHP revision, although its message says "programme.md and the software updates page now say so". The decision lives in proposals.md and due.csv, and nothing lists the places that retell a pending revision. The story template (story.njk:4) has no field for how open flags were settled, and the flag parser is already broken (assessment P1).
- Fix that would stop it recurring: give a pending revision a single id (the row), have surfaces cite it, and have the build flag any surface that names a cancelled row as pending. Add an optional `outcome:` line to watch/php.md that story.njk shows under "ended".

### D-su-4 P-0078 was agreed on 15 December, but the investigation, the programme and the LH063 record still say it waits for the keeper
- Surfaces: A: investigations/software-updates.md:107, "(P-0078, waiting for the keeper, proposes the later read that could test it)". B: programme.md:103, "so it waits as P-0078". C: studies/LH063/LH063.md:140, "No brief, amendment or issue now tests ... so it is proposals.md P-0078, waiting for the keeper", which is also shown on `/studies/LH063/LH063/`.
- Authority: proposals.md:27 and :248 ("Status: agreed by the keeper (Keeper, 2026-12-15: agree ...; row P-0078-amendment fixes the amendment before any read)"). schedule/due.csv:933 P-0078-amendment, open. Because of that row the investigation header already lists LH063 under "Studies under way ... scheduled".
- Kind: stale summary
- Severity: confusing
- Cause: the record and both retellings were written at the 15:29 release (ea3f68c). The keeper agreed at 17:49 (bcb4057), and that commit edited only proposals.md, due.csv and other lines. The derived "scheduled" label picked up the change at once; the hand-written text did not.
- Fix that would stop it recurring: render a proposal's status on reader surfaces from its `Status:` line (link text such as "P-0078 (agreed)") instead of writing it into prose.

### D-su-5 LH066: the study page and the work list still describe the daily page reads the keeper stopped
- Surfaces: A: `/studies/LH066/` In short (from studies/LH066/brief.md, undated), "We'll check once a day, to 18 December, whether each package's page on PyPI is still served". B: investigations/software-updates.md:108 opens "A daily read to 18 December checks whether each package's PyPI page is still served" and only then says "On 15 December the keeper stopped the page reads after read 11". C: `/investigations/software-updates/` "Work waiting", from schedule/due.csv:785 LH066-record, "Write LH066 record 0.1 from retained status and counts: removal intervals, daily series ...", although the keeper line says when each package stopped being served stays unknown. D: programme.md:103 has no LH066 line at all, although commit bcb4057 says programme.md now records the stop.
- Authority: proposals.md:28; schedule/due.csv:780-782 (reads 12 to 14 `cancelled` 2026-12-15) and LH066-stop (`done`, "Keeper stop, 15 December 2026").
- Kind: stale summary
- Severity: confusing
- Cause: until a record exists, the study page is led by its brief (repo.js:593), so the brief's forward-looking protocol text reads as the study's current state. The keeper's narrowing cancelled the read rows but left the downstream task text as it was. The investigation line was edited by appending, not rewritten.
- Fix that would stop it recurring: when a study is led by its brief, label the In short "Protocol, fixed <date>" and show the latest schedule state (stopped, cancelled reads) beside it. Have the keeper step re-read the text of dependent rows when it cancels the rows they depend on.

### D-su-6 Three surfaces say LH013's installer read is pending, but the keeper declined it on 26 November
- Surfaces: A: studies/LH013/LH013.md:14 In short (also on `/studies/LH013/`), "the main installer read still waits for an account". B: programme.md:47, "which a brief fixed on 10 November 2026 reads once a task names an account (studies/LH013/installer-brief.md)". C: investigations/software-updates.md:130, "which the installer's own version ... could help test, and no study yet reads it".
- Authority: studies/LH013/LH013.md:116, "Dated note, 26 November 2026: the keeper declined to name a BigQuery account (proposals.md, P-0002), so Stage B will not run." schedule/due.csv:257-258 (LH013-installer-B and -record `cancelled`, 2026-11-26).
- Kind: stale summary
- Severity: confusing
- Cause: the decision was added to the record as a dated note under Next, but the record's own In short, which every other surface copies, was not revised to match. The copies inherit the old wording.
- Fix that would stop it recurring: a record check that fails when a dated note later than the record's version date changes a status the In short states (at minimum, warn when a note postdates the In short's version).

### D-su-7 LH013 belongs to this investigation by every account except the membership list, so its study page and the investigation's study list leave it out
- Surfaces: A: `/studies/LH013/` crumb "Lighthouse › Studies" (no investigation). B: `/investigations/software-updates/` header, "41 studies", with no LH013 entry in either study list. C: investigations/software-updates.md:130 cites "[the record](../studies/LH013/LH013.md)" as the reading of whether what stays behind holds. D: programme.md:103 files it under the investigation ("Where software updates go. LH013 is answered (above)"). E: the investigation's current account carries LH013's "Later evidence, 3 November 2026" notice (articles/where-software-updates-go.md:34).
- Authority: studies/LH013/LH013.md (version 0.3, a follow-on of LH012, which is a member); investigations/software-updates.md:8-49, whose `studies:` list names LH012 and LH014 but not LH013.
- Kind: other (membership omitted)
- Severity: confusing
- Cause: membership is a hand-kept header list (repo.js:517-555, `studyHome` from the first investigation that lists the study). No check compares it with the studies the body, the programme or member pieces cite.
- Fix that would stop it recurring: warn at build when an investigation's body or its pieces link a study record that no investigation's `studies:` list names.

### D-su-8 programme.md's software-updates bullet leaves LH033 at version 1.2 and calls closed studies still reading, under a heading dated 14 November
- Surfaces: A: programme.md:103, "LH033's record reached version 1.2 on 23 November ... a wording LH033's next version aligns (row LH033-m6)", with no mention of 1.3 or 1.4, measure 6 (the post hoc W3Techs comparison) or its follow-up LH067. The same bullet has "The PHP watch's three follow-ups keep reading: [LH032] ... closed at the brief's stop on 30 November". B: programme.md:99, heading "Where the studies stand, 14 November 2026", over text that runs to 15 December (LH063). C: investigations/software-updates.md:95, "a reviewed record, version 1.4 of 1 December 2026 ... Version 1.4 adds a comparison chosen after some of the data were seen, in W3Techs's survey", and :96, the LH067 line.
- Authority: studies/LH033/LH033.md header, "version: 1.4 (to day 30, with measure 6 from the 1 December point; after the reader-and-inference review of 1 December)", date 2026-12-01. schedule/due.csv LH033-m6 and its three reviews, `done`.
- Kind: stale summary
- Severity: confusing
- Cause: a dated heading kept as a living section; it is updated by appending per event, so an event nobody appends for (LH033 1.3 and 1.4) is never reflected. audit.py's older-version-named check did not catch this clause (it names "version 1.2" without "LH033 1.2").
- Fix that would stop it recurring: generate the per-study status clause (version, date, review state) from record headers; leave only the interpretive sentence hand-written, and drop the date from the heading or derive it from the newest entry.

### D-su-9 The investigation calls a 30 September piece "the latest reading" and says the last piece is the latest, but the rendered list ends with October pieces and an essay
- Surfaces: A: investigations/software-updates.md:71 and :130 link articles/tests-read-the-lockfile.md (published 2026-09-30) as "[the latest reading]". B: investigations/software-updates.md:73, "the last piece is the latest reading". C: on `/investigations/software-updates/` the pieces list ends with "A month after two fixes" (published 30 October, version 2.0 of 25 November) and then the essay "Seen from outside, seen from inside" (essay, published 30 October).
- Authority: piece headers (articles/a-week-after-two-fixes.md published 2026-10-30; articles/php-emergency-first-reading.md 2026-10-22; essays/seen-from-outside-seen-from-inside.md `investigation: software-updates`); releases.md:41, :39.
- Kind: stale summary
- Severity: confusing
- Cause: prose written when the Python strand ended (30 September) was never revised when the PHP and Node.js pieces joined. The essay joins the list through its own `investigation:` header (repo.js:507-513) and is placed after the header's `pieces:` order, which the prose does not know about.
- Fix that would stop it recurring: do not write "latest" in investigation prose; let the template name the newest piece by date (investigation-now.js already computes `newestPiece`).

### D-su-10 The investigation's opening and its PHP line still speak in the present and future of work that ended weeks ago
- Surfaces: A: investigations/software-updates.md:67 In short (also the page lede), "Studies now follow October's PHP, Node.js and WordPress fixes and several releases on npm and PyPI ... counting how far each travelled." B: investigations/software-updates.md:111, "Further source reads are intended every six hours through 24 October, alongside daily image and response panels; missed slots and later changes will be dated."
- Authority: LH031, LH032, LH033, LH034, LH037, LH039, LH040, LH049, LH053, LH056 and LH057 all closed collection between 21 November and 3 December (record headers; the investigation's own "finished or paused" list). The PHP log ended on 30 November (watch/php.md:5).
- Kind: stale summary
- Severity: confusing
- Cause: the hand-written In short is not revisited when studies close. Line 111 copies a plan sentence from the piece of 22 October without a date frame.
- Fix that would stop it recurring: derive the "what is running" sentence from the schedule (the header already does: "3 under way"), and keep tense-bound plan sentences out of retellings or prefix them with their date.

### D-su-11 Study pages put a closure note's superseded figures, and "the record comes next", beside the reviewed record
- Surfaces: A: `/studies/LH034/` Latest read (studies/LH034/checkpoints/2026-11-22.md), "96.4 per cent of line 26's", beside the In short's "96.3 per cent of line 26's". B: `/studies/LH039/` Latest read (checkpoints/2026-11-21.md), "W3Techs's survey put 40.2% of the sites it sees on the 7.1 branch on the fixed release", beside the In short's "38% at day 24 (43% counting a further security release of 18 November)". C: `/studies/LH040/` and `/studies/LH049/`, "The record, version 1.0, comes next", beside version 1.1, reviewed. `/studies/LH053/`, "The record, version 0.1, comes next", beside 1.0. `/studies/LH030/`, "The final record can now be written", beside 1.2.
- Authority: studies/LH034/LH034.md:180 (Corrections: "The checkpoint of 22 November's 96.4 per cent for line 26 on day 30 (amended) is 96.3"); studies/LH039/LH039.md:29 (40.2 is the post hoc reading with 7.1.5 held apart; the brief's count is 43.2); the record headers' versions.
- Kind: stale summary
- Severity: confusing
- Cause: index-study.njk:9 always shows the newest file in checkpoints/ (repo.js:598-603) with its In short. It does not compare that file with the record's date or version, so a closure note written before the record keeps speaking after it. The label "unreviewed working note" is dated but sits under the reviewed In short with no "superseded by record x.y" marker.
- Fix that would stop it recurring: when the record's date is later than the newest checkpoint, collapse the box to "Latest read <date>; see the record, version x.y" and drop the checkpoint's In short.

### D-su-12 "Latest read" on study pages counts closure decisions and unscheduled notes as reads, so it disagrees with the investigation page, which counts schedule reads
- Surfaces: A: `/studies/LH040/` "Latest read, 24 November 2026" (checkpoints/2026-11-24-closure.md, a closure decision) against `/investigations/software-updates/` "The poisoned LiteLLM release ... latest read 23 November". B: `/studies/LH030/` "Latest read, 26 November 2026" (checkpoints/2026-11-26-closure.md) against the investigation's "PHP's mitigation advice in public notices ... latest read 23 November". C: `/studies/LH019/`, `/studies/LH024/` and `/studies/LH025/` show "Latest read, 28 October 2026" and `/studies/LH028/` "23 October 2026, 16:00 UTC", while the investigation lists all four with no latest read.
- Authority: schedule/due.csv:182 LH040-read-2 (`done`, 2026-11-23) and :51 LH030-2026-11-23. The closure checkpoints themselves say the last read was 23 November. LH019, LH024, LH025 and LH028 have no observe rows in due.csv.
- Kind: two derivations disagreeing (derived field wrong, site code)
- Severity: cosmetic
- Cause: the study page dates any file in checkpoints/ by its file name (repo.js:598-603, index-study.njk:9), while the investigation uses done `observe` rows (investigation-now.js:61, `readsOf`). Neither knows that a `-closure` file is a decision, not a read, and studies that predate the schedule have reads only as files.
- Fix that would stop it recurring: compute "latest read" once, in one helper used by both pages (schedule observe rows, falling back to non-closure checkpoint files), and label closure notes "Collection closed <date>".

### D-su-13 The investigation's opening lists the synthesis's corrections of 2 and 3 December but not that of 4 December
- Surfaces: A: investigations/software-updates.md:67, "corrected on 2 December 2026 in three passages ... and again on 3 December, where it had set two ways of counting thirty libraries against each other". B: articles/where-software-updates-go.md:9 and :18, "Correction, 4 December 2026. Version 1.2 said agentcrew's images held the new version sixteen days before its lockfile because the image was built from a range ...". The investigation body (:71) reports the matching correction on what-an-image-holds, but not on the synthesis.
- Authority: articles/where-software-updates-go.md `revised:` 2026-12-04 (version 1.3); releases.md:17.
- Kind: stale summary
- Severity: cosmetic
- Cause: the In short enumerates the current account's corrections by hand. The 4 December release updated the body line for the image piece, not the enumeration.
- Fix that would stop it recurring: have the investigation header show the current account's version and latest notice date from its header (piece-dates data already exists) instead of listing corrections in prose.

### D-su-14 LH046 has its own released piece, but this investigation's LH046 line and the programme's answer mention only the two older notices
- Surfaces: A: investigations/software-updates.md:123 (LH046 line, version 0.4, reviewed 7 December) names only the 9 November notices on who-watches-the-internet and what-we-can-see. B: programme.md:35, "'Later evidence' notices are on the two released pieces that lean on the archive, and they stop at 7 November."
- Authority: articles/gh-archive-missing-pushes.md (published 2026-12-07, status released, from LH046; releases.md:11). Its `investigation:` header is ai-cost-and-spread, the investigation LH046's header names.
- Kind: stale summary
- Severity: cosmetic
- Cause: a study listed by two investigations is retold by hand in both, and the piece release updated only its own investigation.
- Fix that would stop it recurring: list a study's released pieces on each investigation that lists the study, from the pieces' `investigation:` headers and their source study links.

### D-su-15 The developing story says scheduled reads ended on 30 November, though the PHP studies it threads read until 3 December and one reads PHP data in January
- Surfaces: A: `/watch/php/`, "The watch's scheduled reads of this story ended on 30 November 2026." B: investigations/software-updates.md:99 and :106, LH037 and LH057 read "to 3 December". The LH067 line (:96) has W3Techs read for PHP's releases twice in January 2027, and php-advisory-gate re-tests ran to 15 December.
- Authority: schedule/due.csv:94 LH037-2026-12-03 and :623 LH057-2026-12-03 (done); watch/php.md:5 `ended: 2026-11-30`, which is the log's last day (notes/php-watch-log.md:9).
- Kind: other (template wording overstates a header field)
- Severity: cosmetic
- Cause: `ended:` is hand-set to the last log day, and story.njk:4 (stories.js:12) renders it as the end of all scheduled reads of the story.
- Fix that would stop it recurring: have story.njk say "The daily log ended on <date>" and, where the investigation has later reads of the same studies, link them rather than claim reads stopped.

## Patterns

1. Hand retellings updated by appending, never by replacing: programme.md:103 and the investigation's "Beside it" lines keep each superseded state beside the new one (D-su-2, -5, -8, -10).
2. Keeper decisions recorded only in proposals.md and due.csv. The keeper step edits some retellings and misses others, and nothing lists where a proposal or pending revision is retold (D-su-3, -4, -5).
3. Copies inherit a record's or brief's stale In short; dated notes and schedule changes never flow back into it (D-su-5, -6).
4. Derived "latest read" and lead boxes ignore record versions and closure semantics, and two helpers derive "latest read" differently (D-su-11, -12; audit.out).
5. Short forms and enumerations of corrections are separate hand copies with no check against the full form's notices (D-su-1, -13).
6. Membership and "latest" are hand-kept in prose or header lists, while the site derives the same facts elsewhere (D-su-7, -9, -14, -15).
