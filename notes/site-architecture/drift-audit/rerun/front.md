# Drift audit, second run: the front surfaces (15 December 2026)

8 findings: 0 that mislead a reader about a finding or its standing, 6 confusing, 2 cosmetic. No mechanical flags were supplied for this run (audit-rerun.out is empty).
The built site's footer reads commit 2f6fc5c, one commit before HEAD (c7e2a6a); that commit changes only the colophons of three pieces and adds a review note, none of which reaches a front surface, so the build was read as current for this cluster.

### D-front-1 The Releases publication record leaves out the 15 December correction of a short form
- Surfaces: A: /releases/, publication record, "15 December 2026. Correction: Anthropic's exploit post …; Later evidence: What the watch would see …; Revised: …; Revised: …" (no entry for the short form of Where does a software update go?); B: /corrections/, "Notices on short forms", "15 December 2026. Correction to Where does a software update go once it is released?, short form. This brief set two ways of counting thirty libraries against each other …"; C: /feeds/watch.xml and /feed.xml carry the same short form as corrected and revised on 15 December. /corrections/ "Revisions shown without a notice" also omits that short form's version 1.1 revision line.
- Authority: articles/short/where-software-updates-go.md:5-6 (`revised: 2026-12-15: Version 1.1 corrects …`) and :14 (`> **Correction, 15 December 2026.**`). releases.md has no release note for it; the AGENTS.md rule is that Releases lists such a revision from the piece's header and notices.
- Kind: derived field wrong (site code)
- Severity: confusing
- Cause: site/lib/indexes.js:52-63 `releaseIndex` builds the record from `noticeIndex(repo).main` (full forms only) and `revisionIndex` (indexes.js:42-49), which drops short forms (`filter((p) => !p.short)`) and shows a short form only as "with its short form" on a day when its full form was also revised. A short form corrected on its own disappears from Releases, and from the corrections page's revisions list.
- Fix that would stop it recurring: list short-form notices and revisions in their own right when the full form has none that day (for example "Correction: … (short form)"), and add a test with a short-only revision.

### D-front-2 The Follow page describes the notice feed as findings only; it carries essays' and short forms' notices too
- Surfaces: A: /follow/, "The watch-notice feed contains only dated notices from released findings." (the same paragraph sets findings apart: "Findings are reviewed against sources; essays are interpretation."); B: /feeds/watch.xml ("Lighthouse: reviewed watch notices"), 65 entries: the 39 notices on full pieces and essays plus 26 on short forms. Among them are four essay notices (for example "Later evidence: What the watch would see of a pattern that copies itself", 15 December). Short-form notices carry the full piece's bare title, so its 15 December entry reads "Correction: Where does a software update go once it is released?", as if the synthesis had been corrected that day.
- Authority: the pieces' own notices. essays/what-the-watch-would-see.md:14, essays/it-was-only-a-test.md:15 and :111, essays/seen-from-outside-seen-from-inside.md:14 are essay notices. articles/short/where-software-updates-go.md:14 is the short form's correction. articles/where-software-updates-go.md has no 15 December notice.
- Kind: contradiction between surfaces
- Severity: confusing
- Cause: the Follow text is hand-written in site/_includes/index-follow.njk:6. The feed's contents are derived in site/lib/feed.js:81-85 from every released piece, short form and essay (`[...repo.pieces, ...repo.releasedEssays]`), with titles `${n.label}: ${p.title}` and no short-form or essay marker. Nothing ties the description to the derivation.
- Fix that would stop it recurring: generate the Follow page's description of each feed from the same definition that selects its entries (feedCatalog), and mark short-form and essay entries in their titles.

### D-front-3 The This week item on Hugging Face drops the record's post hoc label and its untested assumption
- Surfaces: A: site/this-week.md:52, shown on / (This week) and /this-week/ (15 December): "Hugging Face now reports as disabled all five model repositories … Their download counters had not moved in two weeks of daily reads, and that makes "no longer served" the likelier reason, though Hugging Face doesn't say what disabled means for serving or counting, or when it happened." B (same fact, qualified): releases.md:9, "read as making 'no longer served' the likelier account on an untested assumption that the five's fields were still recomputed"; investigations/software-updates.md:108, "chosen after the counts were seen … as interpretation … on the assumption, untested, that the five's counter fields were still being recomputed".
- Authority: studies/LH063/LH063.md:16 (In short): "Our reading of that (interpretation, post hoc; two comparisons …): 'no longer served' is now the likelier account … but … the weighing of the flat counters assumes their fields were still being recomputed for these five, which these reads cannot show". The Interpretation section, which follows the Answer, says "not refreshed" for these five "remains possible".
- Kind: certainty mismatch
- Severity: confusing
- Cause: the This week sentence is a hand-written retelling made when the record was released. It kept two of the record's three caveats but dropped the post hoc label and the refresh assumption. Nothing checks a This week item against the In short it links ("Our answer"), as learned.md items are checked.
- Fix that would stop it recurring: give This week items that state a Lighthouse reading the same evidence check against the linked record's In short that learned.md items get, including its post hoc and assumption labels.

### D-front-4 "Fell for the first time" is stated without the record's window
- Surfaces: A: site/this-week.md:54, shown on / (This week), /this-week/ (14 December) and as the Latest line on the "When a model finds the bug" card: "its exploit-prediction score … fell for the first time on 11 December, to 81.64 per cent from 86.66"; B: releases.md:10, "EPSS at 81.64 per cent after its first fall on 11 December (not a step; post hoc)".
- Authority: studies/LH036/LH036.md:15 (In short): "then on 11 December fell for the first time in the 59 days we hold, to 81.64 per cent".
- Kind: certainty mismatch
- Severity: cosmetic. The 59 days probably cover the score's whole life since the flaw was published, and both surfaces keep the post hoc label. Still, an absolute in a summary has lost the observation window its record states.
- Cause: a hand-written summary shortened the record's sentence. The absolute-against-window check that AGENTS.md step 4 requires of reviewers applies to pieces, not to This week items or release notes.
- Fix that would stop it recurring: apply the absolutes-against-window check to This week items and release notes when they are written or reviewed.

### D-front-5 The Provisional badge on the cost-and-spread card does not mean what the footer's status key says
- Surfaces: A: / investigation card "What AI activity costs the shared internet": "Provisional No reviewed current account yet. Latest piece: In the hours we sampled …", whose badge tooltip reads "Its current version has not completed its reviews, and may change" (the same badge heads "Where it stands" on /investigations/ai-cost-and-spread/); B: the site-wide footer key, site/_includes/base.njk:47, "Provisional its current version has not completed its reviews, and may change".
- Authority: investigations/ai-cost-and-spread.md has no `current:`, so there is no current version to be under review. The latest piece the badge sits beside, articles/gh-archive-missing-pushes.md, is released and reviewed (releases.md, 7 December, R-0273, R-0274, R-0275). The investigation's records LH041 1.1, LH042 0.4, LH044 0.1, LH046 0.4 and LH047 0.6 have each completed their reviews (their `reviewed:` lines).
- Kind: wrong review or release label
- Severity: confusing. A reader can take the badge to cover the reviewed piece printed after it.
- Cause: site/lib/investigation-now.js:59 assigns `status: 'provisional'` whenever there is no released current account. That reuses a label the footer defines for an unfinished review of an existing version to mean "no answer yet".
- Fix that would stop it recurring: give "no current account" its own state and wording, or define Provisional in the status key to cover it, and derive the footer key and the badge tooltips from one table.

### D-front-6 The watch front dates the developing story by its account's last notice, not by the story
- Surfaces: A: /watch/, story entry "The PHP emergency: a developing story — Reviewed notices and unreviewed watch logs in one dated thread. Developing story · 30 October 2026"; B: the lede on the same page, "Its one story so far, the PHP emergency, was read until 30 November 2026"; the log entry below it, "Unreviewed log · 30 November 2026"; /watch/php/, "Developing story, ended … The watch log's scheduled entries ended on 30 November 2026", with an outcome dated 15 December 2026.
- Authority: watch/php.md header, `ended: 2026-11-30` and `outcome:` ("On 15 December 2026 the keeper dropped that revision …"). notes/php-watch-log.md:9: the newest day is 30 November 2026.
- Kind: derived field wrong (site code)
- Severity: confusing. The story's card shows a date a month before its last entry, and its summary does not say the story has ended.
- Cause: site/lib/repo.js:691 sets the story entry's `entryDate: story.account.revised || story.account.published`, the account's last notice. Its `compactSummary` is a fixed string in code, so neither `ended` nor `outcome` reaches the card.
- Fix that would stop it recurring: date the story entry by its newest thread entry, or by `ended` when set, and build its line from the story header's `ended`/`outcome`.

### D-front-7 Front-page kickers give a correction date as the piece's date, with nothing to say so
- Surfaces: A: / lead, "Latest · Model-found flaw · 15 Dec", and the learned card "What we can see · 5 Dec"; B: /releases/ publication record: the model-found-flaw piece is a "Finding" of 27 November 2026, corrected 15 December, and "We can see pieces …" a "Finding" of 26 September 2026, corrected 5 December. The newest finding released is the GH Archive piece of 7 December.
- Authority: articles/model-found-flaw-dates.md:1 (`published: 2026-11-27`) and :18 (`Correction, 15 December 2026`); articles/what-we-can-see.md (`published: 2026-09-26`, Correction of 5 December 2026).
- Kind: derived field wrong (site code)
- Severity: confusing. "Latest" with a bare date reads as a new piece. The lead rule that counts corrections is the keeper's (front.js:71-80) and was applied correctly; what is missing is the label.
- Cause: site/lib/front.js:262-266 `cardKicker` takes `p.revised || p.published` and computes `state` (the piece's display state). site/_includes/home.njk:30 `kickerLine` renders only the topic and date and drops `state`, so a reader cannot tell a correction date from a publication date.
- Fix that would stop it recurring: render the kicker's state with its date ("Corrected 15 Dec"), as /watch/ already shows "22 October 2026 · Later evidence 30 October 2026".

### D-front-8 The repository's README still promises a PHP revision the keeper dropped, and no built page shows that text
- Surfaces: A: README.md:26 (the repository's front page as seen on GitHub, which AGENTS.md calls "the front page"; past its first paragraph it is not rendered on the site): "[Our developing account] is dated 22 October, with later-evidence notices of 23, 27 and 30 October, and will be revised as fixed sources change. [The daily log] holds what those sources show each day"; B: /watch/php/ outcome, "On 15 December 2026 the keeper dropped that revision … so none of those flags reached the account, which stands as released"; This week, 15 December, "The PHP account stands as released"; /watch/ lede, the log "daily to 30 October, then Mondays and Thursdays" and read until 30 November.
- Authority: watch/php.md header (`ended: 2026-11-30`, `outcome:`); schedule/due.csv rows php-account-rev, php-advisory-gate and their review rows, all cancelled on 15 December 2026 ("the PHP account stands as released, and no further re-tests are scheduled"); notes/php-watch-log.md:7 ("daily to 30 October 2026, Mondays and Thursdays since").
- Kind: stale summary
- Severity: confusing
- Cause: the README's sections after its first paragraph are hand-kept copies. Their only site outlet, the home page's "Background and qualifications" disclosure (front.js `homeContent`), is no longer rendered by home.njk, yet site/sections.md:126 still says "The home page retains its full earlier text in its background disclosure". So no front-page review reads them, and they fell behind the story's end and the keeper's decision.
- Fix that would stop it recurring: either cut the README to what the site renders (its first paragraph plus links), or render the rest somewhere that the front-page reviews read; and correct the sections.md note.

## Patterns

1. Hand-written front-page sentences (This week items, release notes, README sections) retell a record but are never checked against that record's In short, so qualifiers drop out: the post hoc label, an untested assumption, an observation window (D-front-3, D-front-4, D-front-8).
2. Derived views select on one kind of content and silently skip the rest: short forms on their own (D-front-1), essays and short forms not marked in a feed (D-front-2).
3. Hand-written descriptions of derived content (the Follow text, the footer's status key, sections.md's note on the home page) are not generated from the code that defines what they describe, so they drift from it (D-front-2, D-front-5, D-front-8).
4. Dates and states are computed but not shown, or are taken from a neighbouring object (the account instead of the story; `state` dropped from the kicker) (D-front-6, D-front-7).
