Drift audit rerun, cluster mfb ("When a model finds the bug"), site built 15 December 2026 (footer 2f6fc5c, content of HEAD c7e2a6a); fresh reader, first run's files not read.
9 findings: 0 misleads a reader about a finding or its standing, 6 confusing, 3 cosmetic. Every figure on the investigation page, study pages, piece, short form and release notes that I checked against LH036 0.4, LH038 0.4, LH048 0.1 and LH064 0.3 agrees at the same certainty, with the post hoc labels in place. These findings are about labels, completeness and derivation.

### D-mfb-1 A latest read that a reviewed record already covers is badged Provisional or "(unreviewed)"
- Surfaces: A: /studies/LH038/ shows "A study Reviewed", then "Provisional Latest read, 21 November 2026 (unreviewed)"; /studies/LH064/ shows "A study Reviewed", then "Provisional Latest read, 2 December 2026 (unreviewed)."; /studies/LH036/ shows "A study Reviewed", then "Live Latest read, 14 December 2026 (unreviewed)". B: the page's own legend: "Provisional its current version has not completed its reviews, and may change".
- Authority: studies/LH038/LH038.md:3-5 (version 0.4, reviewed R-0105, R-0106, R-0107) includes the SUSE read of 21 November (line 13). studies/LH064/LH064.md:3-9 (0.3, reviewed, released 2 December) is wholly the collection of 2 December. studies/LH036/LH036.md:3-6 (0.4, reviewed, released 14 December) is "to the read of 14 December".
- Kind: wrong review or release label
- Severity: confusing
- Cause: derived field. site/_includes/index-study.njk:10 sets the read's badge to "live" if the read is under 7 days old and otherwise "provisional" (recency from eleventy.config.js:152-158), and always appends "(unreviewed)". The same line already compares r.iso with study.writeup.docIso to hide the read's summary when the record covers it, but it does not use that comparison for the label.
- Fix that would stop it recurring: derive the latest-read label from the record's reviewed version and window. When the reviewed record covers the read's date, say so (for example "in reviewed version 0.4") instead of showing Provisional or "unreviewed".

### D-mfb-2 The LH036 study page shows only the signals half of the record's two-paragraph In short
- Surfaces: A: /studies/LH036/ "In short. Anthropic said on 27 October ... CISA's catalogue of 11 December still did not list the flaw." (ends there). B: the record's opening continues at studies/LH036/LH036.md:17, "By 14 December Ubuntu's main kernel package is fixed in all seven affected releases ... No tracker page we read dates a fix on or before the post ... Reads go on twice a week until 11 January 2027".
- Authority: studies/LH036/LH036.md:15-17. The two paragraphs together are the opening (split on purpose after R-0191, Corrections entry at line 244: "The opening is split into a paragraph on signals and one on fixes").
- Kind: derived field wrong (site code)
- Severity: confusing. A reader of the study page gets no fix-side answer and no stop date.
- Cause: a convention the code parses. site/lib/repo.js:328-333 `inShortOf` returns only the first paragraph that starts "In short". The writers' convention allows a split opening and the parser does not.
- Fix that would stop it recurring: have `inShortOf` take the In short paragraph and any following paragraphs up to the first heading (or an explicit end marker), with a test on a two-paragraph opening.

### D-mfb-3 LH038's release state is given three ways
- Surfaces: A: studies/LH038/LH038.md:6 "status: not released; carried by articles/model-found-flaw-dates.md". B: the same record, line 8, "Version 0.3 was a reviewed record, published on the investigation page on 18 November 2026 (no article)". C: schedule/due.csv:471 (LH038-record-recheck) "published as a reviewed record on the investigation page, programme.md and AGENTS.md, no article", and due.csv:610 (LH038-v04-surfaces) put 0.4 on those surfaces. D: the sibling records published the same way say "status: released … (as a reviewed record, no piece)" (LH036.md:6, LH048.md:6, LH064.md:6), and investigations/model-found-bugs.md:17 and :46 call those "reviewed and released".
- Authority: schedule/due.csv:471 and :610 (the publication happened); LH038.md:8.
- Kind: wrong review or release label
- Severity: confusing. The study page badge says Reviewed, the header says "not released" and the investigation page avoids the word. A reader cannot tell whether 0.4 has the same standing as LH036 0.4 or LH064 0.3.
- Cause: the status line is written by hand. There is no rule for when a reviewed record published on an investigation page counts as "released", and the convention changed between 18 November and 2 December. site/lib/repo.js:341-346 `recordStanding` reads the status word literally (released false).
- Fix that would stop it recurring: define a record's release as the completion of its publish or surfaces row, and have a build check compare the record's `status:` with that row.

### D-mfb-4 releases.md has no note for LH036 0.3, published as a reviewed record on 30 November
- Surfaces: A: releases.md:5 says the notes keep "records released without a piece". releases.md:29 backfilled the 2 December record releases on 15 December ("the release was recorded in the records and schedule rows, not here"). There is no note for LH036 between the 27 November piece (line 41) and the 14 December 0.4 note (line 10). B: investigations/model-found-bugs.md:42 "(that record, below, has since reached 0.4)".
- Authority: schedule/due.csv:455 (LH036-interim-2026-11-30-publish, done 30 November) "cleared version 0.3 put on the investigation page, programme.md and AGENTS.md's current account ... no article". LH038 0.3 (18 November) and 0.4 (21 November) were published the same way (due.csv:471, :610), but they depend on D-mfb-3.
- Kind: stale summary
- Severity: confusing. /releases/ makes LH036's first reviewed public answer with the 21 November EPSS step look like it appeared only on 14 December.
- Cause: hand-kept index. The publish rows do not write the release note, and the 15 December backfill covered only some dates.
- Fix that would stop it recurring: generate record-release lines from the publish rows, or from the records' `reviewed:`/`status:` history, the way the piece list is already generated.

### D-mfb-5 The investigation page does not mention the piece's correction of 15 December
- Surfaces: A: investigations/model-found-bugs.md:42 "A piece, released 27 November 2026: [title] ... after an evidence review, a reader-and-inference review and a recheck." The derived "Pieces, in reading order" list on /investigations/model-found-bugs/ shows only "Reviewed" and the title. B: articles/model-found-flaw-dates.md:5-6 (revised 2026-12-15, version 1.1) and :18 "Correction, 15 December 2026. Two passages below could mislead ..."
- Authority: the piece, articles/model-found-flaw-dates.md:18. AGENTS.md step 4 says a dated notice on a released piece comes with "a line in the investigation page".
- Kind: stale summary
- Severity: confusing. The investigation page's facts already agree with the corrected text (14 to 31 January; SUSE count as tracker entries), but a reader following the investigation is not told that the piece was corrected.
- Cause: the notice and the investigation-page line are two separate hand steps. The notice parser feeds the piece page and /releases/ but not the investigation template.
- Fix that would stop it recurring: show each listed piece's latest notice (kind and date) in the investigation page's pieces list from the existing notice parser, so that no hand line is needed.

### D-mfb-6 programme.md's Answered has no entry for LH064, the investigation's one finished, released answer
- Surfaces: A: programme.md:27-81 (Answered) lists no study of this investigation. Its rule at :29 is that "Each answer says what its record's current Answer says, at the same certainty as the investigation page". B: investigations/model-found-bugs.md:46 gives LH064's answer as "record 0.3, reviewed and released on 2 December 2026", and /investigations/model-found-bugs/ files it under "Earlier studies (finished or paused)".
- Authority: studies/LH064/LH064.md:3-6 and Answer at :19 (released 2 December). schedule/due.csv LH064-record-recheck note: "investigation page, LH036 later-evidence line, programme and AGENTS.md updated".
- Kind: stale summary
- Severity: confusing. The programme's list of answered questions falls behind the record and the investigation page. Its checkpoint choice (P-0064) now appears only on the investigation page and in LH048's Next.
- Cause: an update step nobody owns. The 2 December release updated the hand-kept "Where the studies stand" text, which on 15 December became a pointer (programme.md:99-101). No rule says when a finished record enters Answered.
- Fix that would stop it recurring: derive Answered membership from records that are released with no open rows (or make the publish row name its Answered entry), and check it at build.

### D-mfb-7 "The disclosure timeline took its one read on 17 November", though it took two
- Surfaces: A: investigations/model-found-bugs.md:44 "The disclosure timeline took its one read on 17 November". B: the same page, line 28, "It took one read on 17 November, and an amendment of 20 November added one read ... made on 21 November"; the derived studies list on the page says "latest read 21 November".
- Authority: studies/LH038/LH038.md:13 (observation period: the read of 17 November and "the amendment's one read on 21 November"). schedule/due.csv:605 (LH038-suse-read, done).
- Kind: contradiction between surfaces
- Severity: cosmetic. The same paragraph goes on to cite the 21 November list read.
- Cause: hand summary written before the 20 November amendment and only partly updated when 0.4 came onto the page (row LH038-v04-surfaces).
- Fix that would stop it recurring: keep read counts and dates out of the prose and rely on the derived studies list (latest read, from the schedule), which already gives them.

### D-mfb-8 LH064's record lacks the model disclosure that the investigation says is on every record
- Surfaces: A: investigations/model-found-bugs.md:34 "The keeper chose to disclose this on every record and piece of the investigation". B: studies/LH064/LH064.md:1-15 has no disclosure that the post is Anthropic's and the writers run on Anthropic models. It has only "written by: Claude Code subagent, Opus 5.5 ..., Anthropic cloud" (line 7). LH036.md:8, LH038.md:10, LH048.md:10 and the piece and short form each carry it.
- Authority: studies/LH064/brief.md:69-71 ("Interests and model disclosure") carries it, but the record that readers reach from the investigation does not.
- Kind: other (a property the investigation page claims that one record lacks)
- Severity: cosmetic
- Cause: the disclosure rule lives in the investigation page and the briefs. No header field carries it and nothing checks records for it.
- Fix that would stop it recurring: a required `model disclosure:` header for records and pieces whose investigation sets the rule, checked by a site test.

### D-mfb-9 Footer names commit 2f6fc5c, but the pages carry HEAD c7e2a6a's text
- Surfaces: A: every page in the cluster, "Built from the repository on 15 December 2026, at commit 2f6fc5c." B: /articles/model-found-flaw-dates/ shows the colophon of c7e2a6a ("changes made in and after those reviews ... Version 1.1 released on 15 December 2026 by the driving session of the drift-fix round"), which differs from 2f6fc5c's articles/model-found-flaw-dates.md (`git diff 2f6fc5c c7e2a6a`), and site/_site holds notes/R-0301-…, which 2f6fc5c does not.
- Authority: git: site/_site files dated 19:17:16 UTC, c7e2a6a committed 19:17:17 UTC, 2f6fc5c 19:13:35 UTC.
- Kind: derived field wrong (site code)
- Severity: cosmetic (site-wide, not only this cluster)
- Cause: site/lib/repo.js:165-172 `gitCommit` reads `git rev-parse --short HEAD`, and the build ran on a working tree with uncommitted changes.
- Fix that would stop it recurring: have the footer mark a dirty tree (`git status --porcelain` not empty), or make the published build refuse uncommitted content.

## Patterns
1. Labels derived from one signal while the record holds another (D-mfb-1 recency in place of review coverage; D-mfb-3 a hand-written status word read literally; D-mfb-9 HEAD in place of the tree built).
2. Hand-kept indexes with no owner for the update step: releases.md record notes (D-mfb-4), programme.md Answered (D-mfb-6), the investigation line for a piece's notice (D-mfb-5).
3. A writer convention the parser does not follow (D-mfb-2, the split In short).
4. Hand prose carrying counts that the schedule already derives (D-mfb-7), and rules held in prose, not checked headers (D-mfb-8).
5. No mismatch of figures or post hoc labels was found between the investigation page, the records, the piece and the release notes. The drift is in standing, completeness and derivation.
