9 findings in the cost cluster: 0 that mislead a reader about a finding or its standing, 6 confusing, 3 cosmetic.
They come from hand-kept retellings that are not updated when a record or read moves on (5), and from study-page fields derived in a different way from the investigation page (2). Two of the findings confirm and explain audit.out rows rather than add new instances.

### D-cost-1 The investigation's LH051 line still says "nothing is tabulated yet" beneath the tabulated result
- Surfaces: A: investigations/ai-cost-and-spread.md:57 (/investigations/ai-cost-and-spread/), "reviewed record, version 1.2, 26 November ... hold 595 and 606 events opening a probe pull request ... under 1 per cent of each firm's count"; B: the same line's second paragraph, investigations/ai-cost-and-spread.md:59, in the present tense and undated: "We count, by the hour ... for 14 days, as a lower bound ... the first read was taken on 13 November and nothing is tabulated yet."
- Authority: studies/LH051/LH051.md:3 (version 1.2, reviewed and rechecked 26 November) and its In short (line 15): collection closed at five reads to 26 November, and the counts are tabulated (595, 606, 655, 6 closing events, 21 deletions).
- Kind: stale summary (contradiction within one surface)
- Severity: confusing
- Cause: the first line was written on 13 November when the study started. The later round that added the reviewed result above it did not remove or date the earlier paragraph. Nobody owns updating an investigation line when the study it describes reaches a record.
- Fix that would stop it recurring: give each study one line on the investigation page that is replaced, not added to, when the record's version changes, with the record's version and date in that line so a reviewer can see what it is behind.

### D-cost-2 The investigation's LH047 line is labelled "record 0.3" while the record is 0.6
- Surfaces: A: investigations/ai-cost-and-spread.md:67, "**After an evidence review and a reader-and-inference review (record 0.3).** The rules of the road ..."; B: the same entry's last paragraph (line 75), "(record 0.6, 23 November, after an evidence review, a reader-and-inference review and a recheck)". C: programme.md:33 (Answered, undated), "The [record] is version 0.3, after an evidence review and a reader-and-inference review". This entry does not mention the week-47 re-audit that 0.4 to 0.6 added.
- Authority: studies/LH047/LH047.md:3 `version: 0.6`, and line 4. Its Corrections (lines 158 to 162) record that 0.4 changed one 8 November figure (F1: 12 and 2 no-answer, not 11 and 3) and that 0.6 was rechecked (R-0126).
- Kind: stale summary / wrong review label
- Severity: confusing
- Cause: the opening label of the hand-written line, and the Answered paragraph, record the version they were written from. The round that added 0.4 to 0.6 appended a paragraph instead of relabelling the line, and did not touch programme.md's Answered entry. This confirms audit.out row "older-version-named programme.md:33 LH047 0.3 current 0.6", which is drift because that entry is undated. The rows for programme.md:126 (LH046 0.1, LH047 0.3) are under "The keeper's review, 8 November 2026", which is dated history and not drift.
- Fix that would stop it recurring: name a record's version in one derived place only (the study's header, shown by the site next to the line). Have hand-written lines link to the record without restating its version, or have audit.py's version check also cover investigation pages.

### D-cost-3 The LH044 baseline is labelled "Unreviewed" although a reviewed record now covers its figures
- Surfaces: A: investigations/ai-cost-and-spread.md:44, "**Unreviewed. Load: the closing web, baseline.** ... 13 of 67 named and 1 of 26 drawn at random showed a wall ... 31 of 161"; B: programme.md:105, "[LH044] ... has an unreviewed baseline, a reviewed first weekly read ... and a reviewed week-4 interim, record 0.1". C: investigations/ai-cost-and-spread.md:50 (the reviewed week-4 line), which gives reads 1 to 4 only.
- Authority: studies/LH044/LH044.md:6 and line 18. Record 0.1 (evidence review R-0253, reader review R-0254, recheck R-0255) covers "the baseline and weekly reads 1 to 4", and its Answer (line 24) gives the same baseline counts (13 of 67, 1 of 26) as reviewed.
- Kind: certainty mismatch
- Severity: confusing (it understates the standing of figures that have been reviewed)
- Cause: the label describes the baseline checkpoint file, which stays unreviewed. When record 0.1 reviewed the same figures, the line was left as it was and the new line was added beside it. Both hand-written surfaces were copied from the same earlier state.
- Fix that would stop it recurring: label a strand's figures by the newest record that contains them, not by the checkpoint where they first appeared. A line that a record supersedes should be folded into that record's line.

### D-cost-4 Forward-looking clauses on the investigation page have been overtaken by the reads they promise
- Surfaces: A: investigations/ai-cost-and-spread.md:49 (read 1 line), "Read 2 on 22 to 24 November says whether any of it holds". Reads 2 to 5 have been taken, and line 50 gives their result. B: line 111 (question 7, LH059), "reads 25 November to 15 December; first read taken on 25 November, unreviewed". This mentions neither the reread of 8 December, which was taken before the page's last change on 10 December, nor the close of collection. C: line 30, In short, "several studies have second reads in December". Those second reads (LH041, LH046, LH042) were taken on 3 to 7 December and are reported further down the page.
- Authority: studies/LH044/checkpoints/2026-12-13.md (read 5); schedule/due.csv rows LH059-read-2026-12-08 and LH059-read-2026-12-15 (done); studies/LH059/checkpoints/2026-12-15-closure.md ("collection has stopped as the brief set it").
- Kind: stale summary
- Severity: cosmetic
- Cause: undated future-tense sentences in a hand-written page. The derived header on the same page ("latest read 15 December") is current, so the two parts of the page disagree about how far things have gone.
- Fix that would stop it recurring: write what comes next only in the derived "next read" and "Work waiting" blocks built from schedule/due.csv, and keep only dated past tense in the hand-written body.

### D-cost-5 programme.md's status line for this investigation omits two studies under way and carries a stale date
- Surfaces: A: programme.md:99, heading "### Where the studies stand, 14 November 2026", over a bullet (line 105) that reports facts from 6 to 8 December (LH041 1.1, LH042 0.4, LH044 0.1, LH068 brief of 8 December). B: the same bullet names LH041 to LH047, LH051, LH052, LH061, LH062 and LH068 but never LH058 or LH059. Neither study appears anywhere in programme.md. C: by contrast, /investigations/ai-cost-and-spread/ lists both as "Studies under way", with latest reads on 14 and 15 December.
- Authority: investigations/ai-cost-and-spread.md:13-15 (both are members). studies/LH058/brief.md (weekly reads to 1 January 2027; 4 of 7 done, schedule/due.csv). studies/LH059/checkpoints/2026-12-15-closure.md. programme.md:101 says "Each line gives a record's status as the record states it".
- Kind: stale summary
- Severity: confusing
- Cause: the bullet is a hand copy, edited one study at a time by the rounds that touch each study. Studies started by a horizon gate (LH058, LH059) never had a round that wrote them into programme.md. The heading's date was not changed when the content was.
- Fix that would stop it recurring: generate the "where the studies stand" list from the investigation headers and study records (version, review state, schedule state), and leave programme.md only the decisions and answers.

### D-cost-6 A study page's "Latest read" is its newest checkpoint file of any kind, while the investigation uses the newest completed read in the schedule
- Surfaces: A: /studies/LH055/, "Latest read, 2 December 2026 (unreviewed working note)", which is the round 3 comparison, written after collection closed; B: /investigations/ai-cost-and-spread/, "The reported stolen-key loop ... · latest read 1 December". C: /studies/LH068/, "Latest read, 8 December 2026, 20:32 UTC", which is a one-off read of npm's documentation (readings/2026-12-08T2032Z-npm-trusted-publishing.md); none of the seven polls of 9 to 15 December appears on the study page. The investigation shows "latest read 15 December". D: /studies/LH045/, "Latest read, 29 November" (checkpoint 2), against the investigation's "13 December". E: /studies/LH051/, "Latest read, 26 November", which is the collection-closure note.
- Authority: schedule/due.csv. The newest done `observe` rows are LH055 2026-12-01, LH068-poll-2026-12-15 (0 qualifying records at each poll) and LH045-epoch-2026-12-13. LH055's 2 December files are analysis.
- Kind: derived field wrong (site code); two derivations disagree
- Severity: confusing
- Cause: site/_includes/index-study.njk:9 takes `study.checkpoints[0]`. site/lib/repo.js:597-599 builds that list from every file in checkpoints/ and readings/: closures, analyses, one-off documentation reads. Collectors that write only data/ directories (LH045's Epoch reads, LH068's polls) produce no entry at all. site/lib/investigation-now.js:16-27 (`readsOf`) uses the schedule's done `observe` rows instead. This confirms audit.out rows for LH045 and LH068 (study-latest-read, inv-vs-study-latest) and explains them. It adds LH055 and LH051, which the audit's one-day tolerance does not flag, and the mislabelling of a documentation read as the study's latest read.
- Fix that would stop it recurring: have the study page use `readsOf` (the schedule's observe rows) for "Latest read" and list checkpoint files separately under their own name.

### D-cost-7 Five reviewed records show on their study pages as a bare "Write-up", with no version or date
- Surfaces: /studies/LH041/, /studies/LH043/, /studies/LH046/, /studies/LH061/, /studies/LH062/ each show "Write-up studies/LHnnn/LHnnn.md". /studies/LH042/, LH044, LH047, LH051, LH052 and LH055 show "Study, version 0.4, 7 December 2026" and so on. A reader can't see from the study page that LH041 is at 1.1, LH046 at 0.4 or LH061 and LH062 at 0.3, which the investigation page states.
- Authority: studies/LH041/LH041.md:5 ("Version 1.1, 7 December 2026"); studies/LH046/LH046.md:5 (`version: "0.4"`); studies/LH043/LH043.md:5; studies/LH061/LH061.md:8 and studies/LH062/LH062.md:8 (table rows "Version | 0.3").
- Kind: derived field wrong (site code)
- Severity: cosmetic
- Cause: site/lib/repo.js:416 and 435-436 read `version` and `date` only through site/lib/header.js `parseHeader`, which accepts Harbour-style `key: value` lines at the very top of the file. These records use YAML `---` front matter (LH043, LH046), a bullet list under the H1 (LH041) or a table under the In short (LH061, LH062). The template is site/_includes/entry-study.njk:1.
- Fix that would stop it recurring: fix one record header form (a lint step in the build that fails on a record with no parseable version), or have the parser accept the forms in use.

### D-cost-8 Several records' Next sections still list as pending the reviews and publication steps their own headers say are done
- Surfaces: studies/LH042/LH042.md:90, "Version 0.4's evidence review, reader-and-inference review and recheck, before any public use", against its header (line 11): "Version 0.4 had its evidence review ... (cleared), reader-and-inference review ... and a fresh recheck ... (cleared) on 7 December". studies/LH044/LH044.md:265-266, "Read 5 on 13 to 15 December ..." and "The recheck ... before any line from it goes on the investigation page", against header line 13 (recheck R-0255, cleared) and checkpoints/2026-12-13.md. studies/LH047/LH047.md:152, "a fresh recheck of what their resolutions wrote comes next", against its Corrections (R-0126 done). studies/LH041/LH041.md:180, LH051/LH051.md:141, LH055/LH055.md:318, LH061/LH061.md:156 and LH062/LH062.md:141 each say that the investigation-page line or the recheck is the next step, and each has been done (investigations/ai-cost-and-spread.md lines 40, 50, 52, 57, 113).
- Authority: each record's own header or version line and Corrections, as cited above.
- Kind: certainty mismatch (within the primary record, rendered at /studies/LHnnn/LHnnn/)
- Severity: confusing for LH042, whose Next reads as "unreviewed, not for public use" on a record the investigation and programme present as reviewed. Cosmetic for the rest.
- Cause: Next is written with the version. The review, recheck and publish steps that complete it update the header and Corrections but have no instruction to update Next.
- Fix that would stop it recurring: add "update the record's Next" to the done-criteria of the schedule's review, recheck and publish rows, or derive the pending steps from the schedule instead of writing them into the record.

### D-cost-9 The essay "What the watch would see" still awaits a re-check and a reader review that have both happened, and carries no notice
- Surfaces: A: essays/what-the-watch-would-see.md:86 (/essays/what-the-watch-would-see/), "Its reading, checked once against the archive and with its reader review still to come, is the one above; a re-check it plans after 7 December, on hours it did not read, would show whether the gaps continue." The essay has no dated notice. B: programme.md:35 (LH046), "'Later evidence' notices are on the two released pieces that lean on the archive", and investigations/ai-cost-and-spread.md:66, which names only the map and the survey as carrying notices. Yet this essay, a released piece of this investigation, leans on the same study.
- Authority: studies/LH046/LH046.md:12 (version 0.4, reviewed 7 December). The reader review (R-0062) was on 9 November. The December re-check found pushes, new branches and deletions missing from 79 of 116 files from 8 November to 6 December, which answers the essay's own question: the gaps continue. releases.md:11 gives the released piece on it (7 December).
- Kind: stale summary (a released piece behind the record it cites; notice missing)
- Severity: confusing
- Cause: notices were added to the pieces flagged at the time (9 November). The December re-check's round updated the record, released a new piece and changed programme.md, but no step lists every released piece that cites a record, so the essay was missed.
- Fix that would stop it recurring: build a reverse index (from the existing link graph) of released pieces that cite each study record, and make a new version of a record list those pieces for a notice decision in its release or close-out row.

## Patterns
1. Hand-written retellings (investigation lines, programme.md's status bullet, record Next sections, essay text) are updated by appending, not replacing. Older labels, versions and future-tense clauses survive beside newer ones (D-cost-1, 2, 3, 4, 8).
2. No step owns propagation. A round that advances a record updates that record's header and Corrections but not the other places that retell it: programme.md entries, pieces citing it, the record's own Next (D-cost-2, 5, 8, 9).
3. Studies started by a horizon gate rather than a commissioning round never enter programme.md's hand-kept status list (D-cost-5).
4. The site derives the same fact two ways: study pages use checkpoint files, investigation pages use schedule observe rows. Collectors that write only data/ are invisible on study pages (D-cost-6).
5. Record headers come in at least four formats, and the parser reads one, so derived version labels silently drop out (D-cost-7).
6. Nothing found that contradicts the keeper's 15 December decisions. LH065 is not in this investigation, and P-0028 appears on no surface in the cluster.
