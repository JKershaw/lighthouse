# Drift audit, second run: cluster su (Where does a software update go?)

Ten findings: 2 that mislead a reader about a finding or its standing, 5 confusing, 3 cosmetic.
Read on 15 December 2026 from site/_site (footer: commit 2f6fc5c; see D-su-10) and the repository at c7e2a6a; audit-rerun.out had no mechanical flags, and the figure-by-figure check of the investigation page against its records found none missing.

### D-su-1 programme.md's LH007 answer still leads with "six of 13" and drops the record's post hoc label
- Surfaces: A: programme.md:67 (/programme/, Answered), "Of 13 projects whose first 1.28.x pin was found, six made it 0.9 to 27.6 hours after three high-severity advisories ... four of those six were changes Dependabot wrote", with no post hoc label and no Later evidence line for the 3 December correction; B: investigations/software-updates.md:72, "corrected on 3 December, the burst was four of the nine pinned projects' first moves, not six of thirteen, since two of the six were range-built"; articles/what-moves-a-pin.md and its short form, version 1.1, say the same.
- Authority: studies/LH007/LH007.md:15 (In short) and :19 (Answer), version 0.3 (3 December), reviewed 0.3: "the largest group of pin moves, four of the nine found, came within 28 hours of a security advisory", and "a comparison made after the moves were seen, which a later study of four libraries did not bear out"; Corrections :124.
- Kind: stale summary
- Severity: misleads a reader about a finding or its standing
- Cause: the programme's Answered entry is a hand copy of the record's Answer. The 3 December correction round (R-0235, R-0237) changed the record, the pieces and the investigation page but not this entry. No row in that round's chain names programme.md, although programme.md:29 promises that each answer matches its record's current Answer.
- Fix that would stop it recurring: make "update or add a Later evidence line to the programme's Answered entry" a named step of every record-correction chain, or generate the Answered text from the record's Answer/In short.

### D-su-2 programme.md's LH005 answer keeps the explanation the record withdrew in version 0.3
- Surfaces: A: programme.md:73, "uv made 79 per cent of the window's downloads ... carried the build-server flag on 11 per cent of its downloads against 49 per cent of the previous version's, which fits installers resolving open ranges at install time rather than dependents' decisions"; B: investigations/software-updates.md:92 and articles/what-a-download-shows.md version 1.1 (3 December), which say the flag split fits the pinned-builds reading only in part and that the installer share is not evidence of open ranges.
- Authority: studies/LH005/LH005.md:19 (Answer, version 0.3, reviewed 0.3: uv's 81.3 per cent of 1.27.0's downloads is "close to its share of all downloads, so the installer share alone does not show the mechanism"; the nine dependents' packages were 1.01 per cent, "too few to have carried it either way"); :105 (Corrections, 0.3: "no longer say the release was carried 'not by the dependents' pins' ... the flag supports the pinned-builds reading only in part ... the flag's support for it is weaker than version 0.2 said").
- Kind: certainty mismatch
- Severity: misleads a reader about a finding or its standing
- Cause: the same as D-su-1. The R-0228 correction round revised the record, the piece and the investigation page; the programme's hand-copied answer was not in the round's scope.
- Fix that would stop it recurring: the same as D-su-1. In addition, a release-review check that diffs each Answered entry's date against its record's latest Corrections date would catch it.

### D-su-3 programme.md's LH002 answer has no Later evidence line for the 3 December notice on its piece
- Surfaces: A: programme.md:79, "Four of the nine dependents came to hold the new release within the window ... No source read ... says what anyone installed or ran", with no Later evidence line after it; B: articles/where-a-software-update-went.md:17, "Later evidence, 3 December 2026 ... one of the five projects we counted as not taking up the new version [agentcrew] shipp[ed] it all the same ... So the four in nine below counts repositories"; investigations/software-updates.md:72 repeats the notice.
- Authority: articles/where-a-software-update-went.md:17 (the piece's own dated notice, version 1.1). studies/LH006/LH006.md Answer (agentcrew's images held 1.27.0 from 8 April). programme.md:29: "Where later evidence changes how an answer reads, a dated 'Later evidence' line follows it".
- Kind: stale summary
- Severity: confusing
- Cause: an update step nobody owns. The notice was added to the piece in the R-0243/R-0245 round, but no step in that round carries a piece's Later evidence notice to the programme's Answered entry for the same study.
- Fix that would stop it recurring: when a Later evidence notice is added to a piece, the same chain adds the dated line under each Answered entry the piece's record carries (or the line is generated from the piece's notices).

### D-su-4 LH053 is called reviewed at version 1.0 on the investigation page and in its own text, but its reviewed line and the study page badge say 1.0 is unreviewed
- Surfaces: A: investigations/software-updates.md:105 (/investigations/software-updates/, Beside it), "the record, version 1.0, was reviewed the same day (evidence review, reader-and-inference review and a recheck; no piece yet)"; B: /studies/LH053/, badge "A study Provisional" directly above the version line "Study, version 1.0 (record; reviewed, not released ...)" and an In short that ends "This record is reviewed".
- Authority: studies/LH053/LH053.md:5, "reviewed: 0.3 (R-0183, R-0184, R-0185); version 1.0 changed the version line, the In short's last sentence and the Answer's status label after the recheck, unread by any reviewer". The record contradicts itself at :3 ("version: 1.0 (record; reviewed ...") and :20 ("version 1.0, reviewed").
- Kind: wrong review or release label
- Severity: confusing (the reviewed 0.3 text and 1.0 differ only in status lines, but a reader sees "Provisional" and "reviewed" for the same version on one page)
- Cause: the record's prose status lines were hand-edited to "reviewed" after the recheck. The investigation page copied that prose. The site derives the badge from the `reviewed:` field (site/lib/model.js:29 via repo.js:341 recordStanding), which correctly names 0.3. Two derivations disagree: one reads the prose and one reads the field.
- Fix that would stop it recurring: forbid "reviewed" in a record's version line or In short unless the `reviewed:` field names that version (a build check comparing the two), and have investigation pages take a record's review state from the field, not from prose.

### D-su-5 Study pages mark the latest read "Provisional ... (unreviewed)" when the record that reports it is Reviewed
- Surfaces: A: /studies/LH013/, /LH030/, /LH031/, /LH032/, /LH033/, /LH034/, /LH037/, /LH039/, /LH040/, /LH046/, /LH049/, /LH056/, /LH057/, /LH060/ show "A study Reviewed" and then "Provisional Latest read, <date> (unreviewed)", some with "What it read" linking to the record itself (LH013 → /studies/LH013/LH013/). /studies/LH063/ shows "Live Latest read, 15 December 2026 (unreviewed)". B: the same pages' In short, from the reviewed record, report those reads' results as reviewed. LH013's In short ends its 17 November Stage A result "(reviewed)"; LH063's In short says version 0.2, "which adds the 15 December read, has had an evidence review (R-0296), a reader-and-inference review (R-0297) and a recheck".
- Authority: each record's `reviewed:` field names its current version, and each latest read predates or equals that version's date. For example, studies/LH013/LH013.md (0.3, 19 November, reviewed 0.3; the read is due.csv LH013-installer-A, done 2026-11-19T14:29Z), studies/LH063/LH063.md (0.2, 15 December, reviewed 0.2; the read is due.csv LH063-disabled-read, done 2026-12-15T14:12Z) and studies/LH033/LH033.md (1.4 of 1 December, reviewed 1.4; read 1 December).
- Kind: certainty mismatch (derived field)
- Severity: confusing
- Cause: site/_includes/index-study.njk:10 labels every latest read "(unreviewed)" with a Provisional or Live badge, whatever the record says. The latestRead filter (site/eleventy.config.js:152-158, from investigation-now.js readsOf) never compares the read's date with the record's reviewed version and date (study.writeup.docIso is used only to decide whether to show the checkpoint's In short).
- Fix that would stop it recurring: in the template, when the record's reviewed version is dated on or after the read, show the read as "reported in the reviewed record, version X" (or drop the badge) instead of "unreviewed"; keep "unreviewed" only for reads newer than the reviewed version.

### D-su-6 programme.md's Answered has no entry for any of this investigation's records reviewed or released since late November
- Surfaces: A: programme.md:27-81 (/programme/, Answered). The newest software-update entry is LH046; there is nothing for LH030, LH031, LH032, LH033, LH034, LH037, LH039, LH040, LH049, LH053, LH056, LH057, LH060 or LH063. B: investigations/software-updates.md:96-110 (Beside it) gives each as a reviewed record with its answer. releases.md:9 and :21 list LH063 (15 December) and LH037, LH056 and LH057 (3 December) as released records.
- Authority: the records' headers, e.g. studies/LH063/LH063.md (status: released 2026-12-15, reviewed 0.2) and studies/LH037/LH037.md, LH056.md and LH057.md (status: released 2026-12-03). programme.md:29 says that each answer in this section says what its record's current Answer says, at the same certainty as the investigation page.
- Kind: stale summary
- Severity: confusing (a reader of /programme/ sees the question as answered only up to the Python readings, though the investigation page and the release log show fourteen more reviewed records)
- Cause: an update step nobody owns. The release chain for a record released without a piece (rows like LH063-publish, ref releases.md) writes the record, the investigation page and releases.md, but never programme.md. On 15 December the "Where the studies stand" copy was replaced with a pointer (programme.md:101), and Answered was left as a partial hand list.
- Fix that would stop it recurring: either generate Answered from records whose `reviewed:` version is current (with their In short), or state at its head that it lists only questions closed before a date and point to the investigation pages for the rest.

### D-su-7 "The programme weighs what comes next" points to a programme with no current entry for this investigation
- Surfaces: A: investigations/software-updates.md:131 (the end of "What is next"), "The programme weighs what comes next" linking /programme/; B: programme.md:83-250 (Next). The newest checkpoint for this investigation is "Checkpoint, 25 October 2026: the PHP fix beside the Python findings (LH033)". There is no Next entry for the studies commissioned since (LH063 brief of 1 December, LH066 and LH067 briefs of 4 December, P-0078 agreed on 15 December), and programme.md:101 sends the reader back to the investigation page.
- Authority: schedule/due.csv rows LH066-count (earliest 2026-12-18), LH067-read-early (2027-01-01) and P-0078-amendment (by 2027-01-06); studies/LH066/brief.md and studies/LH067/brief.md; proposals.md P-0078 (Keeper, 2026-12-15: agree).
- Kind: broken or misdirected link
- Severity: confusing
- Cause: these studies were commissioned through Horizon gates and proposals.md, not through a programme Next checkpoint (AGENTS.md step 5). The investigation page's closing sentence is hand-written and was not revised when programme.md stopped carrying current state on 15 December. The two surfaces now point at each other for "what comes next".
- Fix that would stop it recurring: point the sentence at where the next step is actually recorded (the investigation's own derived "Work waiting" and next read, or proposals.md), or make each gate that commissions a study append a dated Next line to programme.md.

### D-su-8 The investigation page says LH060 has "no article"; the record says one finding is carried by an article
- Surfaces: A: investigations/software-updates.md:110, "What published studies find about deployment of security fixes by operator size ... reviewed record, version 0.3 of 26 November, no article"; B: articles/looked-and-found-nothing.md:74, which carries "[The literature search on operator size](../studies/LH060/LH060.md), version 0.3 of 26 November 2026 (reviewed and rec[hecked])".
- Authority: studies/LH060/LH060.md header, "status: not released; one finding carried by articles/looked-and-found-nothing.md".
- Kind: stale summary
- Severity: cosmetic
- Cause: hand copy not updated when the 27 November piece took up one finding. The same page says "with no piece of its own" for LH030, which is carried the same way, so the wording convention is inconsistent.
- Fix that would stop it recurring: derive "carried by" on investigation pages from the record's `status:` field, or use one convention ("no piece of its own") wherever a record is cited by another investigation's piece.

### D-su-9 The /watch/ card calls the ended PHP story "Developing story · 30 October 2026"
- Surfaces: A: /watch/, the card "The PHP emergency: a developing story ... Developing story · 30 October 2026"; B: /watch/php/, kicker "Developing story, ended" and "The watch log's scheduled entries ended on 30 November 2026", with an outcome dated 15 December 2026.
- Authority: watch/php.md header, "ended: 2026-11-30" and its outcome line (the keeper's decision of 15 December 2026).
- Kind: derived field wrong (site code)
- Severity: cosmetic
- Cause: site/lib/repo.js:703 sets entryKind to "Developing story" for every story without reading `story.ended`, and dates the card from the account's last notice (story.account.revised || published), not from the story's end or outcome. site/_includes/story.njk:3 does read `ended`. Two derivations disagree.
- Fix that would stop it recurring: build the card's kind and date from the same story model the story page uses (ended → "Developing story, ended", dated by `ended`).

### D-su-10 The footer names commit 2f6fc5c, but the pages show text first committed in c7e2a6a
- Surfaces: A: every page in the cluster, "Built from the repository on 15 December 2026, at commit 2f6fc5c", linking https://github.com/JKershaw/lighthouse/commit/2f6fc5c; B: /articles/short/where-software-updates-go/, whose colophon ends "Version 1.1 released on 15 December 2026 by the driving session of the drift-fix round" and "the changes made in and after those reviews". That text is absent at 2f6fc5c and present at c7e2a6a (`git diff 2f6fc5c c7e2a6a -- articles/short/where-software-updates-go.md`), and /notes/R-0303-notices-2026-12-15-recheck/, added in c7e2a6a, is built.
- Authority: git (c7e2a6a's parent is 2f6fc5c, and the two differ in articles/short/where-software-updates-go.md, essays/what-the-watch-would-see.md, notes/R-0303-…, and audit-rerun.out).
- Kind: derived field wrong (site code)
- Severity: cosmetic (a reader following the commit link gets text that differs from the page; a site-wide build artefact, not specific to this cluster)
- Cause: the build ran on a tree with changes not yet committed, and the dirty-tree suffix in site/lib/repo.js:171 ("with uncommitted changes") did not appear. Either the status check found nothing at build time or the build's provenance was captured separately; which one is not established here.
- Fix that would stop it recurring: build audit snapshots only from a clean committed tree (CI-style), and have the build fail rather than label the page when the status check and the content disagree.

## Patterns

- Hand-copied answers in programme.md are outside correction chains: review rounds that change a record update its pieces and the investigation page but not the Answered entry (D-su-1, D-su-2, D-su-3), and release chains for records without pieces never touch it (D-su-6).
- Two derivations of one fact disagree: review state from prose versus the `reviewed:` field (D-su-4), the ended state on the story page versus the /watch/ card (D-su-9), and read status versus record status (D-su-5).
- Templates apply a fixed label without checking the record it sits beside ("unreviewed" latest reads, D-su-5; "Developing story", D-su-9).
- Hand-written pointers and "carried by" wording on the investigation page are not revised when the target changes its role (D-su-7, D-su-8).
- Build provenance does not match the content shown (D-su-10).
