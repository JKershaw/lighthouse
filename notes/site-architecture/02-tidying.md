# Site architecture, phase 2: tidying

Written 12 December 2026, at the end of the tidying phase that followed [the assessment](01-assessment.md) (accepted by the keeper with fourteen decisions on 12 December). The work was done on branch `claude/eager-gates-7bxgj2` and merged to main through pull request JKershaw/lighthouse#68 after the keeper accepted it; §7 records the closing adjustment and the merge.

Commits, in order:
- `4eaf030f` T0–T1
- `d38ee4a5` T2–T4
- `82c73fc6` T5–T7
- `9e6c9b03` T8
- `976cb675` CI and docs
- `13674845` record contracts
- `def19987` this note
- `0ce1615e` noindex for study and map record pages (§7)

The how-it-works description is now [site/README.md](../../site/README.md). This note records the change.

## 1. What changed, and why

Each item names the keeper decision it follows, numbered as in the decision list (D1–D14).

**Safety net and dead code (T0–T1).**
- Added `site/test/compare-builds.mjs`. It diffs two builds made at the same `LIGHTHOUSE_NOW`, reporting added, removed and changed files and ignoring commit hashes and asset fingerprints. Every later step was checked with it.
- Removed code that no page used: `front.latest`, `LATEST_COUNT`, the cards' `facts`, the `index-articles.njk` and `index-essays.njk` templates and their registrations, and the runs.csv `plain` path.
- The browser tests now run from any directory:
  - They write screenshots to the ignored `site/test/screenshots/latest/`.
  - The readiness test runs check.py at the build's clock, not the wall clock.
  - The front test asserts the 18 November page.
- `site/for-driver.md` stays. proposals.md links it three times, so deleting it would break live links.

**Publication fails closed (T2, D4).**
- A piece or essay is released only when its header says `status: released`. A missing or other status is a draft everywhere: lists, feeds, front page, map and badges.
- There is one predicate, `isReleased` in `lib/model.js`, over `released` from `pieceInfo`. The separate "not a draft" rule for feeds is gone.
- Every one of the 50 pieces and essays already had an explicit status, so no page changed.

**Reviewed needs evidence (T2, D5).**
- `statusOf` returns Reviewed only for a released page with review evidence: an R-note that the piece links, or that names it by path or by the draft path it was reviewed under.
- A released page without evidence shows no badge. Nothing is inferred backwards, and no review was invented or requested.
- All 49 released pieces have such evidence. The 5 short forms are found through the draft paths named in their R-notes. No badge changed.

**One rule each for notices, membership and reads (T3–T4, D3).**
- *Notices.* The two notice parsers disagreed when two notices shared a blockquote (P19). They now share one pattern (`lib/updates.js`). `markNotices` splits a shared quote into separate asides, each with its own anchor.
  - The 27 September notice on pins-move-over-weeks gained its anchor and feed entry.
  - Essays' notices now enter the notices feed.
- *Membership.*
  - A piece or essay belongs to an investigation by its own `investigation:` header (`membersOf` in `lib/repo.js`), and a short form follows its full form.
  - The investigation's `pieces:` list now only orders the members. Members it leaves out follow by date. A listed page whose header names another investigation is left out with a warning.
  - The investigation feed uses the same members, and the separate `citesInvestigation` rule is gone.
  - One legitimate relationship that had been lost is now shown: the essay "Seen from outside, seen from inside" names software-updates in its header and now appears there.
  - No historical exception needed special handling, and the build raises no membership warning.
- *Reads.* A read is a done schedule row of kind `observe` (`readsOf` in `lib/investigation-now.js`). The investigation cards, the "On watch" line and observations.md all count reads this way. The second, hand-filtered view in repo.js was removed.
- The front-page cards now link the latest piece they mention (P2).

**Derived reference pages (T5–T6, D7, D9).**
- corrections.md, releases.md and observations.md keep their authored text. The build inserts a generated part before each page's first section heading (`lib/indexes.js`, `_includes/generated-*.njk`).
- *corrections.md* lists every notice on a released piece, short form or essay, using each notice's first sentence and anchor, followed by the header revisions shown without a notice. It finds 37 notices (15 Corrections and 22 Later evidence, on 14 pieces and 2 essays), the same count as the hand lists it replaces. The hand-written incidents are kept. The removed hand sections are in git history, at `82c73fc6^:corrections.md`.
- *releases.md* opens with a publication record built from headers and notices. The authored release notes follow, under their own heading.
- *observations.md* opens with a study index: each study, its recorded reads and its newest checkpoint. The hand-kept table follows as history, dated as last updated on 24 November 2026.
- *AGENTS.md*:
  - Step 4 no longer asks a session to add each release to releases.md and corrections.md by hand. It says to add a release note "only for what a header cannot show, such as a record released without a piece".
  - The "Where things are" line for observations.md now describes the derived part.
- *This week (D8).* The site derives the week as the seven days ending on the build's day. The editor no longer sets `week` or `updated`. The header comment in site/this-week.md and notes/editor/plan.md say so.
- *Content checks.* `node site/content-check.mjs` (`npm run check:content`) reports:
  - format problems in this-week.md and learned.md: the window, `front` marks, internal codes, dashes, and paths in learned.md that are not released;
  - the repository model's own warnings;
  - any notice-shaped line in a piece or essay that does not parse.

  It exits 0 unless `--strict` is given.

**The PHP watch retired as a live story (D11).**
- The records confirm the watch has ended:
  - the last log row in due.csv is `log-2026-11-30`, marked done;
  - proposals L-0285 records the end.
- watch/php.md now says `ended: 2026-11-30`. The story page reads "Developing story, ended", with the end date.
- The article's header lost `developing: true` and its `next-revision:` line. This is metadata only; the article body is unchanged.
- Removed:
  - the hard-coded PHP cadence and the log parsing (`WATCH_LOG`, `watchLog`, `repo.watch`);
  - `home-watch.njk`;
  - the Now box's PHP line and the /watch/ strip.
- The /watch/ section lede is now in the past tense.
- The account, the log, the feed and every URL remain.

**Knowledge map from its records (T7, D10).**
- The question cards come from the investigation headers: state from attention, and summary from the first sentence of the investigation's own summary. They are ordered active first, then by title. The hard-coded intros and order in `knowledge-map.js` are gone.
- Record pages show each record's own summary. The pilot's curated explanations and the needs-review banner no longer appear in live mode. They remain in notes/knowledge-lineage/ with the retained snapshot, and in non-live mode.
- Lineage `check.py` writes to the ignored `site/.generated/`.

**Indexing, retained evidence and provenance (T8, D1, D2, D13).**
- *Indexing.* `indexable(rel, page)` in `lib/repo.js` allows indexing for:
  - released pieces, short forms and essays;
  - investigations and watch stories;
  - README and the 9 reference documents (`INDEXED_DOCUMENTS`).

  Every other Markdown page carries `<meta name="robots" content="noindex">`: notes, study files, retained data, drafts, programme, proposals, AGENTS, and the schedule documents. So do the notes, schedule, working-files, 404 and offline pages. Pages stay public.
- *Retained evidence.* Pages under `studies/*/data/` have a title prefixed "Retained evidence (LHnnn):" and a banner. The banner says the page is evidence a study retained, not a Lighthouse publication, and links the study. URLs are unchanged.
- *Provenance.* Each page's "From <path>" link points at the commit that last changed that file. Other repository links point at the build's commit (`repo.revision`). The public page URLs are unchanged.

**CI and tests (T8, D12).**
- site.yml now has these steps:
  - blocking: the collectors' offline self-tests (`robots_rules`, `content_signal`, `lh_fetch --selftest`);
  - reported only: the page budget, the content check, and the knowledge map's `overview.mjs --check` with lineage `check.py`.

  knowledge-lineage.yml still runs on pull requests with the browser tests.
- *Budget (D6).* `budgets.json` is advisory (`enforce: false`), and the figures were not raised.
- *Python 3.13.* The schedule test for an unresolvable root accepts 3.13's symlink diagnostic, and the schedule tests pass on 3.12 and 3.13.
- *Proposals.* A new test checks that check.py and the site list the same proposals waiting for the keeper (P16).

**Documentation.**
- site/README.md was rewritten from a history of changes into a description of how the site works now, with one place named for each rule. It keeps the keeper's front-page rules of 18 November and the font provenance.
- notes/editor/plan.md drops the week and updated duty.

## 2. Machinery and duplicated responsibilities removed

| Was | Now |
|---|---|
| Two release rules (`released`, "not draft"), defaulting open | `isReleased`, fail closed |
| Reviewed = released | Reviewed = released + review evidence |
| Two notice parsers | One pattern, one splitter |
| Membership from the investigation's list, from piece headers and from feed citations | Piece header; list orders only |
| Two "latest read" views (repo.js log scan, schedule) | Schedule `observe` rows |
| Hand lists of notices, revisions and releases in corrections.md and releases.md | Generated from headers and notices |
| Hand study table in observations.md | Generated study index; table kept as history |
| Editor sets `week` and `updated` daily | Derived from the build day |
| Reviewers check this-week and learned format by eye | `content-check` reports it |
| Hard-coded PHP cadence, log parser, home strip | Story `ended:` field |
| Knowledge-map intros, order and curated summaries in code | Investigation headers and records |
| Branch-relative source links | Commit-pinned |
| Dead templates, `latest`, `facts`, the runs `plain` path | Removed |

`site/lib` no longer contains any investigation id.

## 3. Resulting architecture and interfaces

Records are the single source. `lib/repo.js` scans them into one model, and `lib/` holds each rule once:

| Rule | Where it lives |
|---|---|
| Release | `isReleased` |
| Review | `statusOf` |
| Notices | `datedNotices`, `markNotices` |
| Membership | `membersOf` |
| Reads | `readsOf` |
| Indexing | `indexable` |
| Provenance | `sourceUrl` |
| Generated reference parts | `lib/indexes.js` |
| Mechanical checks | `lib/content-check.js` |

Templates only display. The interfaces a writer meets are header fields:

| File | Fields |
|---|---|
| Pieces and essays | `status`, `investigation`, `published`, `revised`, `summary`, optional `developing`, `next-revision` |
| Notices | `> **Correction, <date>.**` or `> **Later evidence, <date>.**` |
| Investigations | `pieces:`, which now only orders; `studies:` |
| Stories | `ended:` |
| site/this-week.md | items and `today` |
| site/learned.md | `status: reviewed` |

check.py's `--json` v1 contract is untouched.

## 4. Verification

All runs were at `LIGHTHOUSE_NOW=2026-12-11T20:31:38Z`, compared with the phase-1 baseline build at `900eb450`:
- **Tests.**
  - `npm test`: 95 pass, 0 fail (baseline 82 pass, 1 skipped).
  - Schedule tests: 60 run, OK on Python 3.12 and 3.13.
  - All six browser tests pass: front, knowledge, notes-revisions, offline, readiness and story.
  - Collector self-tests: 50, 11 and 57 checks, 0 failed.
  - Lineage `check.py`: 2,438 local links checked, 0 failures; `overview.mjs --check` OK.
  - `content-check`: nothing to report.
- **Build warnings.** The 176 warnings are identical line for line, all unresolved links in retained material.
- **Routes.** 1,920 files before and after: none added, none removed.
- **Feeds.**
  - No entry id was removed.
  - Four were added to `feeds/watch.xml`: the 27 September notice on pins-move-over-weeks, and three essay notices.
- **Changed pages.** 1,827 files differ.
  - After removing `noindex`, the retained-evidence label, commit pins and fingerprints, 122 remain. All 122 are intended:
    - 98 knowledge-map pages (derived cards, footer wording, live summaries);
    - the front page (latest-piece links on the cards);
    - investigations (status line wording, members, the essay's arrival);
    - the generated parts of corrections, releases and observations;
    - this-week ("On watch" from schedule reads: 14 studies where there were 8);
    - /watch/, the PHP story and the article's byline (ended, no longer Developing);
    - the "read next" link on a-week-after-two-fixes and its short form (the essay now follows it);
    - the publication state of the PHP article in feeds (`revised` where it was `developing`);
    - AGENTS and notes/editor/plan (edited text);
    - the notes index order.
  - The comparison scripts and lists are in the session's scratchpad. `compare-builds.mjs` reproduces the raw diff.
- **Indexing.**
  - At the end of the tidying, 1,587 of 1,826 HTML pages carried noindex (baseline 0). §7 narrows the indexable set further, to 75.
  - The 239 then left indexable were:
    - 47 articles pages (released pieces, short forms, their indexes);
    - 5 essays pages;
    - 5 investigations pages;
    - 2 watch pages;
    - 99 map pages;
    - 69 derived study pages (`/studies/` and `/studies/LHnnn/`);
    - the front page, this-week, follow, and the 9 reference documents.
  - The one draft under articles/drafts is noindexed.
- **Front-page budget (advisory).** Main words are 1,603, against a baseline of 1,528 and a budget of 1,250. Height at 390 px is 6,887, against a baseline of 6,745 and a budget of 6,200. The increase comes from the cards' latest-piece links.

## 5. Unresolved problems and decisions for the keeper

1. **Are derived study pages and map record pages published or working?** *Settled for now in §7: both are noindexed until records carry a release state.*
   - Study record files are noindexed as working material.
   - The derived `/studies/LHnnn/` pages, which show the record's "In short" and newest checkpoint, and the knowledge map's record pages are still indexable.
   - Records carry free-text statuses ("reviewed interim record", "released as a reviewed record, no article"), so the site cannot tell which are cleared.
   - Recommendation: give records the same `status:` vocabulary as pieces. Then index a study page only when its record is released, and noindex it otherwise. This was left open rather than guessed.
2. **A reviewed state for study records** (the same gap) is deferred. Studies remain Provisional, and Live for seven days after a checkpoint.
3. **Study membership** still comes from the investigation's `studies:` list, not from the study. It is consistent today. Making the study's own header authoritative would mirror the pieces' rule, but it touches research files.
4. **`taskKind`** in `lib/schedule.js` still infers kind from the row id rather than the `kind` column (P13). This was left alone because it changes /schedule/ wording, and the readiness model's owners should see it.
5. **The proposals pattern** is still held in both check.py and schedule.js. A test now proves the two agree. Removing the duplicate needs an additive field in check.py's v1 JSON.
6. **Wording on the cards.** With no released current account, a card reads "No reviewed current account yet. Latest piece: …". Whether a released piece should count as the account is an editorial question for the redesign.
7. **The front page is over its advisory budget.** The keeper asked that it not be raised. The redesign should bring it under.
8. **Corrections summaries.** Each notice in corrections.md is now summarised by its own opening sentence, where a hand-written summary used to be. Most opening sentences serve. A few long ones are cut at the first sentence.
9. **notes/knowledge-lineage/maintenance.md** still describes the pilot's annotation step. The step is no longer used in live mode, but the note is historical record and was not edited.
10. **The `developing` flag** remains a header field. Only stories use it now. The redesign may fold it into story state.
11. **`site/for-driver.md`** remains a public page because proposals.md links it.
12. **Index of operating documents.** AGENTS.md, runner.md and the schedule pages are noindexed as operating material. If the keeper wants the operating manual found by search, add it to `INDEXED_DOCUMENTS`.

## 6. Recommendations for the next phase

- **Content architecture first, then layout.** The model now has one predicate per question. Next, give study records a machine-readable status and review evidence like pieces. That settles items 1–3 above and lets a "developing understanding" view (D14) draw only on cleared material. Write that view's selection rule before its design.
- **Keep the editorial inputs few and named:** README's lead, learned.md, this-week.md, sections.md, investigation headers and story declarations. The redesign should not add another hand-kept list. When a surface needs a list, derive it in `lib/` with a test.
- **Design against the advisory budget and the 18 November rules.** The cards' new links show how quickly the front page grows. Choose what each card carries before styling it.
- **Use `compare-builds.mjs` and the fixed clock for every redesign step**, and keep the browser tests as acceptance checks in both themes at 390 and 1280 px.
- **Promote checks to blocking only when they have been quiet.** After a few weeks of clean runs, the content check and the lineage link check could block, at the keeper's decision.

## 7. Closing adjustment and merge (12 December 2026)

**The keeper's decisions.**
- Derived study pages and knowledge-map record pages are noindexed until their publication eligibility can be established. The keeper did this conservatively.
- Machine-readable study status, the membership, schedule and content-model questions in §5 (items 2–12), and any further general tidying are deferred to the content-architecture phase.

**The change, `0ce1615e`.**
- `noindex` is set on `/studies/`, every `/studies/LHnnn/` page, and every `/map/knowledge-lineage/records/*/` page.
- Their URLs and content are unchanged.
- The map's overview, trails and evidence pages and the `/map/` front stay indexable.
- 75 of 1,827 HTML pages are now indexable:
  - released pieces, short forms and essays, and their section fronts;
  - investigations and the watch story;
  - the front page, this-week and follow;
  - the 9 reference documents;
  - the map's overview pages.

**Verification before merge,** at the same fixed clock:
- Against the previous build, the only difference other than the robots meta is the notes index listing this note.
- Build warnings: 176, unchanged.
- `npm test`: 95 pass.
- All six browser tests pass.
- main had not moved since the assessment's base, `ab3514a`, so no reconciliation was needed.
- The pull request's own CI ran before merging.
