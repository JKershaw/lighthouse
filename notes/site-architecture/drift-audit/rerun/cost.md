# Drift audit, second run: What AI activity costs the shared internet (15 December 2026)

9 findings: 0 misleads a reader about a finding or its standing, 5 confusing, 4 cosmetic.
Read from site/_site (footer: commit 2f6fc5c; its pages carry HEAD c7e2a6a's text, see D-cost-9) and the primary records at HEAD; audit-rerun.out had no mechanical flags.

### D-cost-1 Study pages call the latest read "unreviewed" when the reviewed record already covers it
- Surfaces: A: /studies/LH041/ "A study Reviewed" then "Provisional Latest read, 7 December 2026 (unreviewed)"; the same pairing on /studies/LH042/ (7 December), /studies/LH046/ (7 December), /studies/LH047/ (23 November), /studies/LH051/ (26 November), /studies/LH052/ (13 November), /studies/LH055/ (1 December), /studies/LH061/ (25 November), /studies/LH062/ (27 November). B: the same pages' In short, e.g. /studies/LH041/ "The second read, on 7 December 2026 ... This version has had an evidence review, a reader-and-inference review and a fresh agent's recheck"; investigations/ai-cost-and-spread.md:50 "Record 1.1, after both reads, reviewed 7 December".
- Authority: studies/LH041/LH041.md:3-5 (version 1.1 "after both reads (read 1, 8 November; read 2, 7 December)", reviewed: 1.1); likewise LH042.md:5 (0.4, read to 7 December), LH046.md:5 (0.4, re-check read 7 December), LH047.md:5 (0.6, re-audit of 23 November), LH055.md:7 (0.9, reads to 1 December), LH051, LH052, LH061, LH062 headers.
- Kind: wrong review label
- Severity: confusing
- Cause: derived. site/_includes/index-study.njk:10 prints "(unreviewed)" and a provisional/live badge for every latest read; it compares the read's date with the write-up's date (`r.iso > study.writeup.docIso`) only to decide whether to show the read's In short, not to choose the label. The read comes from the schedule (site/eleventy.config.js:152-159, `latestRead`), which knows nothing of review.
- Fix that would stop it recurring: in the template, when the read is on or before a reviewed write-up's date, label it as covered by that reviewed version instead of "unreviewed".

### D-cost-2 LH047's record says the short paper is still to come, a month after it was released
- Surfaces: A: studies/LH047/LH047.md:17 (In short, shown on /studies/LH047/) "next comes a short paper for readers who have never thought about robots.txt". B: the same record's header, studies/LH047/LH047.md:6 "version 0.3 carried by articles/rules-for-robots.md"; investigations/ai-cost-and-spread.md:71 "Released on 19 November 2026 as a short paper, version 1.0"; programme.md:33 "The short paper ... was released at version 1.0 on 19 November 2026".
- Authority: releases.md:47 (19 November 2026, rules-for-robots version 1.0); articles/rules-for-robots.md header `published: 2026-11-19`, `status: released`. The record's In short is dated by version 0.6 of 23 November, after the release.
- Kind: stale summary
- Severity: confusing
- Cause: the In short was written at 0.3 (9 November) and kept through versions 0.4 to 0.6 and the release; the publish step updated the investigation page and programme but nobody owns revisiting the record's own opening when a piece it promises is released.
- Fix that would stop it recurring: the release step (and each record version bump) checks the carried record's In short for forward-looking piece statements, or the study page derives "carried by" from piece headers instead of prose.

### D-cost-3 The robots piece still plans a re-audit that was done, reviewed and reported on 23 November
- Surfaces: A: articles/rules-for-robots.md:75 (/articles/rules-for-robots/) "We plan to check one later week of our own requests the same way, 16 to 22 November 2026, by 14 December". B: investigations/ai-cost-and-spread.md:73 "A later week, 16 to 22 November, re-audited under rules fixed before it was judged ... of 1,649 logged requests, 2 broke a robots.txt rule"; programme.md:33 (same result); /studies/LH047/ In short.
- Authority: studies/LH047/LH047.md:5-7 (version 0.4 to 0.6 of 23 November add the week-47 re-audit, reviewed 0.6: R-0124, R-0125, R-0126). The piece is version 1.0 from record 0.3 and carries no notice; its plan date (14 December) has passed.
- Kind: stale summary
- Severity: cosmetic (the sentence was true when written and the re-audit does not change the piece's main claim about one evening; but it reads as current, with no route to the result)
- Cause: no step ties a later version of a record back to the released pieces it carries; the essay on what the watch would see got a Later evidence notice on 15 December for the parallel case (LH046), this piece did not.
- Fix that would stop it recurring: when a record named in a released piece's Methods gains a reviewed version, open a schedule row to decide (and record) whether the piece needs a Later evidence notice.

### D-cost-4 LH055's reviewed record still labels its round 2 and round 3 text "unreviewed", its Answer included
- Surfaces: A: studies/LH055/LH055.md:25 (/studies/LH055/LH055/) "**Round 3 (unreviewed): the answer at the close of collection, 2 December 2026.**"; also :194 "### 8. Round 3 (unreviewed): later evidence", :288 "Round 3 (unreviewed): the final comparison", :318 "Round 3 (unreviewed): the choice at the close of collection", :265-267 "Round 2 (unreviewed)" post hoc readings; 18 "Round 3 (unreviewed)" markers in all. B: the same record's header :7 "reviewed: 0.9 (R-0209, R-0213, R-0214)"; /studies/LH055/ "A study Reviewed" and "This final round has had an evidence review, a reader review and a fresh recheck"; investigations/ai-cost-and-spread.md:40 "reviewed record, version 0.9"; programme.md:97 "Round 3, reviewed record (version 0.9, 2 December ...)".
- Authority: studies/LH055/LH055.md:6-9 (round 3 cleared by R-0209, R-0213 and the recheck R-0214 on 2 December; round 2 cleared at 0.6 by R-0095).
- Kind: certainty mismatch
- Severity: confusing
- Cause: a writing convention, stated in the record's own review history (:9 "Every round 3 addition is marked 'Round 3 (unreviewed)'"), with no step to remove or convert the markers when the reviews clear the version.
- Fix that would stop it recurring: review standing lives only in the header; the recheck step strips inline "(unreviewed)" markers from the version it clears, and a check flags "(unreviewed)" in records whose `reviewed:` names the current version.

### D-cost-5 The investigation page calls Check Point's read unreviewed in one paragraph and reviewed in the next
- Surfaces: A: investigations/ai-cost-and-spread.md:36 (round 1 paragraph) "the first dated re-read, on 18 November, got it (an unreviewed observation, for the final round)". B: investigations/ai-cost-and-spread.md:40 (round 3 paragraph, "reviewed record, version 0.9") "nothing in them, in Check Point's report (read from 18 November) ... adds evidence".
- Authority: studies/LH055/LH055.md:7 (reviewed 0.9) and its round 3 Findings, which include Check Point's report.
- Kind: certainty mismatch
- Severity: cosmetic
- Cause: hand-written round paragraphs are appended as rounds clear; the earlier paragraph's provisional label was never revisited when the final round it pointed to was reviewed.
- Fix that would stop it recurring: the publish step for a later round rereads the earlier rounds' lines for labels that point forward ("for the final round", "to come") and closes them.

### D-cost-6 programme.md's Answered leaves out four of the investigation's closed, reviewed records
- Surfaces: A: programme.md:29-37, Answered, lists LH052, LH047, LH046 and LH043 (the last unreviewed) for this investigation and nothing else; programme.md's only account of LH041 is the 9 November checkpoint at :115-117 ("Record 0.3") and the 8 November review at :121 ("record 0.1"); LH051, LH061 and LH062 are named nowhere in programme.md. B: investigations/ai-cost-and-spread.md:50 (LH041 "Record 1.1 ... reviewed 7 December"), :55 (LH051 "reviewed record, version 1.2"), :111 (LH061 "reviewed record, version 0.3" and LH062 "reviewed record, version 0.3").
- Authority: studies/LH041/LH041.md:3-5 (1.1, collection closed, reviewed), studies/LH051/LH051.md:3-5 (1.2, reviewed), studies/LH061/LH061.md:3-5 and studies/LH062/LH062.md:3-5 (0.3, reviewed); schedule rows LH061-publish and LH062-publish (done) say their results were put in "programme.md Next", text that the 15 December pointer change (programme.md:99-101) removed with the "Where the studies stand" section. LH055 is covered at programme.md:89-97.
- Kind: stale summary
- Severity: confusing
- Cause: Answered entries are added by hand with no rule for which closed records qualify; when the hand-kept status section was replaced by a pointer, the only programme lines for LH051, LH061 and LH062 went with it and nothing moved their answers into Answered.
- Fix that would stop it recurring: state in programme.md which records get an Answered entry (e.g. collection closed and reviewed) and add an "Answered line" step to every publish row, or check the Answered list against the records mechanically.

### D-cost-7 A released piece carries one of the investigation's findings but the investigation page does not show it
- Surfaces: A: investigations/ai-cost-and-spread.md:30 (In short) "What we have so far are working records, some of them reviewed, two essays, and two released articles"; the page's "Pieces, in reading order" lists four pieces, and the LH043 line (:59) links only the record. B: articles/looked-and-found-nothing.md:45 and :73 (released 27 November) tell LH043's finding and cite [a closed record](../studies/LH043/LH043.md).
- Authority: studies/LH043/LH043.md:6 "status: not released; one finding carried, as an unreviewed record, by articles/looked-and-found-nothing.md"; releases.md:39.
- Kind: other (membership omission)
- Severity: cosmetic
- Cause: an investigation's pieces come only from its hand-kept `pieces:` list and the pieces' single `investigation:` header; a cross-investigation piece (looked-and-found-nothing names none) has no route onto the page of an investigation whose study it draws on.
- Fix that would stop it recurring: derive a "Also draws on these studies" list on the investigation page from released pieces' links to the studies the investigation lists.

### D-cost-8 LH068's study page says it last changed two days before its latest read
- Surfaces: A: /studies/LH068/ "From studies/LH068/ in the repository, last changed 13 December 2026." B: the same page "Live Latest read, 15 December 2026 (unreviewed)."
- Authority: schedule/due.csv rows LH068-poll-2026-12-14 and LH068-poll-2026-12-15 (done, data/2026-12-14T1411Z/ and data/2026-12-15T1411Z/ committed); `git log -1` on studies/LH068 at the build commit is 15 December 14:12 UTC.
- Kind: derived field wrong (site code)
- Severity: cosmetic
- Cause: site/lib/repo.js:621-623 takes the study's last change from Markdown pages only (`below = pages.filter(...)`), though its comment says "so a read moves the date"; LH068's polls keep only JSON, CSV and gzip files, so they never move it.
- Fix that would stop it recurring: compute the study's last change from `gitDates` over every path under the directory, not only rendered pages.

### D-cost-9 The footer names a commit whose text differs from the page above it
- Surfaces: A: every page in this cluster, e.g. /essays/what-the-watch-would-see/ "Built from the repository on 15 December 2026, at commit 2f6fc5c." B: the same page's notice "The other kinds of event kept arriving, but at about half to two thirds of their September counts" (site/_site/essays/what-the-watch-would-see/index.html), which is HEAD c7e2a6a's wording; at 2f6fc5c the notice reads "the other kinds of event, which kept arriving, were themselves at about half to two thirds".
- Authority: `git diff 2f6fc5c c7e2a6a -- essays/what-the-watch-would-see.md` (notice and colophon changed); the built page matches c7e2a6a.
- Kind: derived field wrong (site code)
- Severity: cosmetic (site-wide; a reader following the commit link to check a page gets different text)
- Cause: site/lib/repo.js:168 stamps `git rev-parse --short HEAD`, and this build ran on a working tree with the next commit's edits uncommitted.
- Fix that would stop it recurring: the build marks the stamp "with uncommitted changes" (or refuses a publishing build) when the working tree is dirty.

## Patterns
- Hand-written statements in a record or piece about what comes next ("next comes a short paper", "we plan to check", "for the final round") are never revisited when that next thing happens: D-cost-2, D-cost-3, D-cost-5.
- Review standing is kept in two places, the header and inline labels or template wording, and only the header is updated when a review clears: D-cost-1 (template), D-cost-4 (record markers), D-cost-5 (investigation prose).
- No step links a record's later reviewed version back to the surfaces that summarise it (released pieces, programme Answered): D-cost-3, D-cost-6, D-cost-7.
- Derived fields are computed from a narrower source than their wording claims: D-cost-1 (schedule read with no review state), D-cost-8 (Markdown only), D-cost-9 (HEAD, not the tree built).
- Removing a hand copy (programme's "Where the studies stand") dropped answers that existed nowhere else in programme.md: D-cost-6.
