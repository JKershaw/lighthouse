# Drift audit, cluster "ref": physical authority and the root reference pages (15 December 2026)

17 findings: 2 mislead a reader about a finding or its standing, 12 confusing, 3 cosmetic.
Read-only audit of the built site (site/_site) and the repository at bcb4057; no file but this one written.

Build caveat, not a finding: every built page's footer says "at commit 866d645", but the schedule page's counts (626 done, 60 cancelled, 3 blocked), its "Last run: 2026-12-15T1736Z, Keeper review" and the LH050-close note all match bcb4057 (the keeper review), so the audit build ran on the working tree after that commit's changes and stamped the parent commit. Production builds from main should not show this; findings below are judged against bcb4057.

### D-ref-1 The investigation says "Provisional, no reviewed current account yet" beside a reviewed record and a released account
- Surfaces: A: /investigations/physical-authority/ header, derived: "Where it stands Provisional No reviewed current account yet"; B: investigations/physical-authority.md:15 "The first study's record of its 13 November baseline was reviewed on 16 November ... Our reader account ... was released on 28 November" and :43 "was released on 28 November 2026 and says the same at the same certainty"; C: programme.md:106 "the reader account ... at the same certainty"; D: the page's own "Pieces" list badges that account Reviewed.
- Authority: studies/LH050/LH050.md:6 (record 0.1 cleared by R-0073, R-0074, R-0075); articles/armed-robots-who-decides.md:3 `status: released`, colophon (R-0174, R-0177, R-0178).
- Kind: certainty mismatch
- Severity: misleads a reader about a finding or its standing
- Cause: the header of investigations/physical-authority.md (lines 1-11) has no `current:` field, and site/lib/investigation-now.js:53-58 shows Reviewed only when `current:` names a released piece; otherwise it prints Provisional. The release row LH050-reader-publish made the account the investigation's public answer in prose but no step sets or checks `current:`.
- Fix that would stop it recurring: make a publish row that releases an investigation's account set `current:` (or record "no current account" with a reason), and have the build fail or warn when an investigation has a released finding but no `current:`.

### D-ref-2 The LH050 study page badges a reviewed record "Provisional", which the glossary defines as not yet reviewed
- Surfaces: A: /studies/LH050/ "A study Provisional" directly above its In short "In this reviewed interim record (version 0.1, 16 November)"; B: glossary.md:73 "Provisional, a working record not yet reviewed, which may change"; C: site footer legend (site/_includes/base.njk:47) "Provisional a working record that may change" (no "not yet reviewed").
- Authority: studies/LH050/LH050.md:6, reviewed by R-0073, R-0074, R-0075; not released.
- Kind: certainty mismatch
- Severity: misleads a reader about a finding or its standing
- Cause: site/_includes/index-study.njk:7 hard-codes `status = "provisional"` for every study, and the glossary's definition of the badge differs from the footer's. This extends audit.out's study-badge line, which lists only the three records released without an article; every reviewed record (LH050 here) carries the same contradiction under the glossary's definition.
- Fix that would stop it recurring: derive the study badge from the record header's review state (one parsed field), and keep one definition of each badge in one place that the glossary and footer both render.

### D-ref-3 The LH050 record page says "reviewed" in its header and In short and "Unreviewed" in its Answer, Findings and Limits
- Surfaces: A: studies/LH050/LH050.md:18 (In short) "In this reviewed interim record"; B: :22 "Unreviewed. From what Lighthouse could read ..."; :28 "All findings are unreviewed."; :98 "**Unreviewed.** No second agent has checked this record." All rendered at /studies/LH050/LH050/.
- Authority: studies/LH050/LH050.md:6 status: reviewed by R-0073, R-0074, R-0075; the same line says the body's "unreviewed" labels "record its state when written and were left as reviewed".
- Kind: certainty mismatch
- Severity: confusing
- Cause: convention that review resolution leaves state labels in the body as written and records the new state only in the header, which a reader of the page sees as metadata, not as a correction of "No second agent has checked this record".
- Fix that would stop it recurring: make clearing a record's reviews include replacing in-body state labels (or a dated "Reviewed since" line under Answer), with a check that flags "unreviewed" in the body of a record whose header says reviewed.

### D-ref-4 The keeper's decision of 15 December (rest at closure, not renewed, expected to return) is not on the investigation page or in the programme
- Surfaces: A: /investigations/physical-authority/ "Work waiting": "rest investigation unless John renews it" (task text only); investigations/physical-authority.md:51-53 "Checkpoint. After the last pilot read, compare continuing ..., Any renewal must state its scope"; B: programme.md:106 "rests at closure unless John renews it"; C: /schedule/ shows the LH050-close note "Keeper, 15 December 2026: rest at closure as planned, not renewed now ... the closing checkpoint names what a renewal would start from"; proposals.md (From the keeper, 15 December) "rests on 24 December as agreed, not renewed now".
- Authority: schedule/due.csv:288 (LH050-close note, updated 2026-12-15) and proposals.md's keeper section, commit bcb4057.
- Kind: stale summary
- Severity: confusing
- Cause: the keeper session recorded the decision in proposals.md and the row's note only; site/_includes/investigation-header.njk:31 renders a waiting row's task and readiness reasons but not its note, and the task text still carries the pre-decision conditional. The investigation page and programme line are hand copies nobody was assigned to update.
- Fix that would stop it recurring: have a keeper decision that names an investigation list the surfaces it changes (investigation page, programme line) in the same commit, and render a row's dated keeper note on the investigation's waiting list.

### D-ref-5 LH050's record still schedules an armed-comparison amendment "before 26 November"; elsewhere it was deferred to the 24 December checkpoint
- Surfaces: A: studies/LH050/LH050.md:111 "Whether to give the armed comparison one rule-bound route ... is a design change for a dated amendment before 26 November" (and :109 reviews "by 25 November"); B: programme.md:106 "Left for the pilot's checkpoint of 24 December, from both reader reviews: reading the conference's endorsed elements document ... and one rule-bound route to a readable record of a tested or fielded armed ground robot"; notes/closeout-2026-11-28-physical-authority.md:8 the same; the investigation page mentions neither.
- Authority: no amendment row exists in schedule/due.csv; the deferral is recorded only in the close-out of 28 November.
- Kind: stale summary
- Severity: confusing
- Cause: the record's "Reads since this version" lines (LH050.md:118, :120) append new reads but nothing updates Next when a dated decision lapses or is deferred; the deferral lives in a close-out note and a programme line.
- Fix that would stop it recurring: when a record's Next names a dated decision, schedule it as a row; the row's done/cancelled note then becomes the one place the outcome is stated and the record links to it.

### D-ref-6 The programme says P-0078 waits for the keeper; the keeper agreed it and its row is ready
- Surfaces: A: programme.md:105 "which needs a keeper line, so it waits as P-0078"; also investigations/software-updates.md:107 "P-0078, waiting for the keeper" and studies/LH063/LH063.md:140 "No brief, amendment or issue now tests ... it is proposals.md P-0078, waiting for the keeper"; B: proposals.md:248 "Status: agreed by the keeper (Keeper, 2026-12-15 ...)"; /schedule/ "Ready P-0078-amendment" (schedule/due.csv:933). releases.md:9's "(P-0078 waits for the keeper)" is dated 15 December and true when written.
- Authority: proposals.md:248 and due.csv:933 (bcb4057).
- Kind: stale summary
- Severity: confusing
- Cause: proposal status is copied by hand into prose on three surfaces; the keeper commit (bcb4057) updated proposals.md and due.csv but none of the copies, and the record's "no brief, amendment or issue now tests" is now false because a row does.
- Fix that would stop it recurring: refer to proposals by id and render their status at build from proposals.md (as /schedule/ already does), instead of writing "waiting for the keeper" in prose.

### D-ref-7 Present-tense programme lines about LH037, LH053 and LH013 that their records have overtaken
- Surfaces: A: programme.md:103 "[LH037](studies/LH037/brief.md), vendors that ship PHP, reads twice a week to 3 December, unreviewed except one vendor's class", contradicted later in the same bullet: "LH037 ... closed collection on 3 December and its record reached version 0.3 ... after an evidence review, a reader review and a recheck"; B: programme.md:103 "any piece on compromised releases waits for WPPConnect (LH053)", while studies/LH053/LH053.md:3 is record 1.0, reviewed, dated 29 November, collection closed; C: programme.md:282 "selected ... as LH013, whose brief waits for its weeks to be held", while LH013 is answered at programme.md:47 (record 0.3).
- Authority: studies/LH037/LH037.md:3-4; studies/LH053/LH053.md:3; studies/LH013/LH013.md:3.
- Kind: stale summary
- Severity: confusing
- Cause: programme status lines are appended to, never rewritten; the earlier clause of the same sentence stays when a later one is added, and no role owns reconciling programme.md with the records.
- Fix that would stop it recurring: give each study one status line in programme.md keyed by its id and replace it, not append, at each publish row (or derive the status clause from the record header).

### D-ref-8 "Where the studies stand" omits running and recently changed studies, including the stop the keeper commit says programme records
- Surfaces: A: programme.md:99-106 lists no line for LH058 (reads to 1 January 2027), LH059 (collection closed 15 December, record from 16 December), LH066 (reads stopped after read 11 by the keeper on 15 December), LH067 (rows open) or LH064; B: commit bcb4057's message "LH066's pypi.org page reads stop after read 11 ... programme.md and the software updates page now say so", while its programme.md diff changes only the LH065 paragraph (line 87); C: /observations/ and the investigation pages list those studies as members with recent reads.
- Authority: schedule/due.csv rows LH058-*, LH059-*, LH066-read-12 to 14 (cancelled 2026-12-15T17:45Z), LH067-*; investigations/*.md `studies:`.
- Kind: stale summary
- Severity: confusing
- Cause: the section is a hand-kept narrative with no rule for which studies it must cover; membership is held in investigation headers and the schedule, not checked against it.
- Fix that would stop it recurring: derive the list of studies under each investigation in this section from investigation membership and the schedule (one generated stub per study), keeping only the hand-written status clause.

### D-ref-9 The programme's answer for LH047 is behind its record: version 0.3, without the week-47 re-audit
- Surfaces: A: programme.md:33 "The [record](studies/LH047/LH047.md) is version 0.3, after an evidence review and a reader-and-inference review" and an answer that stops at 8 November; B: studies/LH047/LH047.md:15 (In short, version 0.6) adds "A later week, 16 to 22 November, was re-audited ...: of 1,649 logged requests, 2 broke a robots.txt rule under our own name (3 adding Anthropic's names) ... and 53 broke some rule".
- Authority: studies/LH047/LH047.md:3 version 0.6, :15.
- Kind: stale summary
- Severity: confusing
- Cause: hand copy not updated when the record moved from 0.3 to 0.6. Confirms audit.out's older-version-named at programme.md:33 and adds that the missing content is a result, not only a version number. Correction to audit.out: its other older-version lines (programme.md:23, 126, 148, 228) sit under dated checkpoint or "Later evidence, 27 October" headings and are dated history, not drift.
- Fix that would stop it recurring: an Answered entry names its record without a version (the record page carries it), or the build checks every "version x" beside a record link against the record header outside dated headings.

### D-ref-10 The programme dates itself and its present-state section 14 November while both carry text to 15 December
- Surfaces: A: programme.md:3 "revised 14 November 2026 (last: where the studies stand, under Next, and LH035, LH043, LH046, LH047 and LH052 under Answered)"; programme.md:99 heading "Where the studies stand, 14 November 2026"; B: the same section's text reports LH036 0.4 of 14 December and LH063 released on 15 December (programme.md:103-104); git log shows programme.md changed on 15, 14 and 8 December.
- Authority: programme.md content and history (bcb4057, ea3f68c, c4ba3ae).
- Kind: stale summary
- Severity: cosmetic
- Cause: a dated heading on a section that is edited in place; the revision line is hand-kept and nobody updates it.
- Fix that would stop it recurring: undated heading for living sections, with the page's "last changed" date derived from git (as the site footer already does).

### D-ref-11 LH037's record calls itself released; Releases has no note for it and no publish row exists
- Surfaces: A: studies/LH037/LH037.md:4 "status: reviewed record 0.3 ...; released as a reviewed record, no article"; B: releases.md, which keeps release notes for records released without a piece (LH063 :9, LH036 :10, LH048 :13) and has none for LH037; programme.md:103 says only "(no article)"; audit.out's study-badge line derives "released without an article" as LH036, LH048, LH063 only.
- Authority: schedule/due.csv has no LH037 publish row; the LH063 and LH036 publish rows each name a release note.
- Kind: wrong review or release label
- Severity: confusing
- Cause: "released" is free text in a record's status line, while the release list is hand-added at a publish row; the two are never reconciled.
- Fix that would stop it recurring: one release field set only by a publish row, and the release-notes list for records derived from it.

### D-ref-12 The generated publication record names past releases by their current titles
- Surfaces: A: /releases/ "30 October 2026 . Finding: A month after two fixes, both counts had done most of their rising within two weeks ..."; B: releases.md:62 (30 October) records the release as "A week after two fixes, every fixed line and branch had passed half in the two counts we followed daily" (the month-on title came with version 2.0 on 25 November). The same applies to other retitled pieces (for example what-an-image-holds, retitled 4 December).
- Authority: releases.md:62 and :41.
- Kind: derived field wrong (site code)
- Severity: cosmetic
- Cause: site/lib/indexes.js:56-59 uses the piece's current `title` for every dated event.
- Fix that would stop it recurring: label past events with the title at that version (from the revision history or release note), or add "now titled" when they differ.

### D-ref-13 Corrections and incidents omits the 20 November incident, a rule breach the records keep
- Surfaces: A: corrections.md:7-12 "Times our own process went wrong, as the records describe them", listing three 8 November incidents and one of 26 to 29 September; written 8 December (git blame); B: notes/incidents/2026-11-20-ungated-pdf/README.md "Two search results fetched without asking robots.txt ... so the fetch broke the keeper's rule of 8 November"; also notes/horizon/2026-11-20T1214Z.md:50.
- Authority: notes/incidents/2026-11-20-ungated-pdf/README.md (date 2026-11-20).
- Kind: stale summary
- Severity: confusing
- Cause: the incidents list is hand-kept while the notices above it are generated; nothing ties a new notes/incidents/ entry to the list.
- Fix that would stop it recurring: generate the incidents list from notes/incidents/*/README.md headers (title, date, In short), as the notice lists are generated from the pieces.

### D-ref-14 About says the work runs from GitHub issues taken by a session; the operating rules say the schedule decides
- Surfaces: A: about.md:15 "Lighthouse's work queue runs through Harbour ... Our tasks are this repository's GitHub issues ... a session takes the next issue itself"; about.md:35 "Issues are the queue the work runs from, so a correction filed there joins that queue"; harbour/README.md:7 "the issues are the queue"; B: AGENTS.md "The schedule is the authority for work: schedule/due.csv ... Repository issues track work (`harbour/hb status`); schedule/due.csv determines scheduled readiness"; schedule/runner.md: role runs (Watch, Research, Horizon, Editor) take ready rows chosen by check.py.
- Authority: AGENTS.md "Where things stand" and step 1; schedule/runner.md.
- Kind: stale summary
- Severity: confusing
- Cause: hand-written description of operations kept from before the schedule and roles replaced issue-picking; no review of reference pages when the operating model changes.
- Fix that would stop it recurring: when AGENTS.md or runner.md changes how work is chosen, list about.md and harbour/README.md as pages that must be checked in the same commit (a short "pages that describe this" note beside the rule).

### D-ref-15 The glossary's robots.txt rule is the strict rule only; AGENTS.md now has a one-off rule the pieces use
- Surfaces: A: glossary.md:47 "We obey the rules addressed to our own name, to the agents of whoever runs us, or else to every reader, and where several apply the strictest wins"; B: AGENTS.md:31 "a one-off, targeted read obeys the group naming Lighthouse's token, the running provider's user-triggered fetcher (Claude-User, ChatGPT-User) or the harness running it (Claude-Code), else `*`, while recurring collection keeps the strict rule", plus the keep-no-copy rule; articles/armed-robots-who-decides.md:38 "under a narrower rule we now use for one-off reads".
- Authority: AGENTS.md:30-31; scripts/lh_fetch.py `access='oneoff'`.
- Kind: stale summary
- Severity: confusing
- Cause: the glossary paraphrases an operating rule by hand and was not updated when the rule gained its one-off branch.
- Fix that would stop it recurring: the glossary links to the rule's one statement (AGENTS.md) and paraphrases only its purpose, or the rule change lists the glossary among pages to update.

### D-ref-16 Working files describes the observations page as "every reading so far" and the watch as having "the daily log"
- Surfaces: A: /working/ "What Lighthouse has observed Every reading so far, and through whose instruments" and "The watch Developing stories and the daily log." (site/_includes/index-working.njk:9, :12; the same phrase in site/sections.md:38 and site/lib/repo.js:734); B: /observations/ itself: "a study with none recorded may still have read things before the schedule kept them, so a blank is unknown" and "the hand-kept table below it was last updated on 24 November 2026"; /watch/ "Its one story so far, the PHP emergency, was read until 30 November 2026", last log entry notes/php-watch-log.md:9 "30 November 2026" (the PHP watch retired in 82c73fc, 12 December).
- Authority: observations.md:3; notes/php-watch-log.md.
- Kind: stale summary
- Severity: cosmetic
- Cause: page descriptions hard-coded in three places (template, sections.md, repo.js) and not revisited when observations.md was rebuilt and the watch retired.
- Fix that would stop it recurring: one description per root page, kept in the page's own header and read by the working page, section list and Explore note.

### D-ref-17 The observations index shows no investigation for LH013 and LH064, which the programme and investigation pages treat as members
- Surfaces: A: /observations/ "Whether what stays behind holds week to week" and "How often exploit-prediction scores jumped in November", Investigation column blank; the investigation headers' study counts omit them; B: programme.md:103 "[Where software updates go] LH013 is answered (above)" and investigations/software-updates.md:130 cites LH013's record; investigations/model-found-bugs.md:44 reports LH064's reviewed record as part of that investigation.
- Authority: investigations/software-updates.md and investigations/model-found-bugs.md `studies:` headers (software-updates.md:8-49, model-found-bugs.md:7-11), which list neither.
- Kind: stale summary
- Severity: confusing
- Cause: membership is a hand-kept header list (read by site/lib/repo.js) separate from the body that cites the study; the brief of LH064 names no investigation and nothing checks body citations against the list.
- Fix that would stop it recurring: give each brief an `investigation:` field and derive membership from it, or have the build warn when an investigation body links a study record missing from its `studies:`.

## Patterns

1. Hand copies of a state held elsewhere (proposal status, keeper decisions, a study's stage, membership) are written into prose and not updated when the source changes in a later commit, often the same day (D-ref-4, 6, 7, 8, 9, 13, 17).
2. Append-only living text: records, programme bullets and headings gain new dated clauses while earlier present-tense clauses, deadlines and self-dates stay (D-ref-3, 5, 7, 10).
3. Status badges derived from the wrong source or hard-coded: the study badge is always Provisional, the investigation badge depends on an unset `current:` field, and the glossary and footer define the badge differently (D-ref-1, 2).
4. "Released" and "reviewed" are free text in headers, with no single field that publish rows set and lists derive from (D-ref-2, 11).
5. Descriptions of how the work operates (queue, robots rule, page contents) are hand-written in several places and not on any checklist when AGENTS.md, runner.md or the site changes (D-ref-14, 15, 16).
6. Generated lists use current values for past events (D-ref-12).
