title: Site architecture, phase 1: assessment of the research, publication and presentation boundary
kind: working note (engineering assessment; not a finding, not reviewed under AGENTS.md step 4)
date: 2026-12-12
commit examined: ab3514a0e22a76dc71db05330f5080c8ea96501a (main, 11 December 2026 20:31 UTC)
status: draft for the keeper's review on branch claude/eager-gates-7bxgj2

# Site architecture, phase 1: assessment

**In short.** Lighthouse's lower layers are in good shape: the readiness model, the gated fetch path, the study conventions and the review discipline are small, stable and well tested. The website is a mostly deterministic Eleventy build over the repository, and its core is sound: build output is byte-for-byte reproducible for a fixed clock and commit. Complexity has accumulated at three seams:

- **Everything is a page.** Every Markdown file in the repository becomes a public, indexable page, so 1,833 build outputs mix 23 findings with 561 retained data files (511 of them snapshots of one third-party list) and 283 review notes.
- **Presentation copies are kept by hand.** About a dozen hand-kept presentation copies restate facts that canonical records already hold, and a daily pair of agent reviews checks them, including rules a script could check.
- **The site parses prose conventions.** The site reads about two dozen conventions in files with high churn, and one of them is already broken in the data.

The smallest sensible preparation for a redesign is:

1. A golden-build safety net.
2. One publication predicate.
3. One membership rule.
4. Contract tests for the parsed conventions.
5. Removal of dead view-model code.
6. Mechanical checks that take routine work off the editor and reviewers.

Decisions about indexing, third-party copies and what "Reviewed" means wait for the keeper.

This note is an engineering assessment. It changes nothing in production code, prompts, schedules, method or studies. Where a statement rests on an agent's reading rather than a command whose output is kept here, it says so.

## 0. Scope, method and how to reproduce

- **Commit.** `ab3514a` on main (11 December 2026, 20:31 UTC). The clone was unshallowed (`git fetch --unshallow`) so that git-derived dates match production, which builds with `fetch-depth: 0`.
- **Environment.**
  - Node 22.23.5 (the container's; `site/package.json` requires 18 or later) and Eleventy 3.1.6 (pinned in `site/package.json`).
  - Python 3.13.18 locally; CI pins 3.12.
  - The container's preinstalled Chromium was used for the browser tests.
- **Build used for the inventory.** `cd site && LIGHTHOUSE_NOW=2026-12-11T20:31:38Z npm run build`, which fixes the build clock at the commit time.
- **Delegated work.** Three read-only subagents (Opus 5.5) traced information flows, mapped publication and safety boundaries, and mapped the lower layers. I checked their consequential claims against the code or the build before using them, as noted at each point. Their working reports are not committed; the facts used are restated here with file and line references.
- **Fact-check.** A fourth, fresh subagent (Opus 5.5) checked about 70 claims in the first draft against the code and the build, read-only. It found 18 errors or imprecisions and 6 overreaches. Among them were the released-predicate count, line references, the LH032 page count, where the latest-read and PHP-cadence texts render, the notice counts, and three plan steps wrongly marked "no output change". It also found a new defect (P19). All were corrected in the second commit on this branch; the first commit holds the draft as checked. This is an engineering review contribution, not the review AGENTS.md step 4 requires of a piece.
- **Supporting files beside this note.**
  - [routes.csv](routes.csv): every build output, with its route, source, whether it is virtual, and its family.
  - [route-families.md](route-families.md): counts per family.
  - [route_inventory.py](route_inventory.py): the script that generated both from the build log.
  - [build-warnings.txt](build-warnings.txt): the build's 176 warnings.
- **Reproduce:**

```bash
git fetch --unshallow origin
```

```bash
cd site && npm ci && (LIGHTHOUSE_NOW=2026-12-11T20:31:38Z npm run build) > ../build.log 2>&1; cd ..
```

```bash
python3 -I notes/site-architecture/route_inventory.py build.log site/_site routes.csv route-families.md
```

**A note on this note.** It lives under notes/, so once merged to main it will itself become a public page, at /notes/site-architecture/01-assessment/. That illustrates §2.3.

## 1. Executive summary

**What exists.** Lighthouse is a repository-as-database.

- **Operations.** Agents in four roles (Watch, Research, Horizon, Editor; schedule/roles.md) work from one queue, `schedule/due.csv` (925 rows), classified by an offline Python readiness model.
- **Research output.** They write studies (`studies/LHnnn/`: brief, record, checkpoints, data, scripts), review notes (`notes/R-*`), investigations, proposals, the programme, pieces (`articles/`) and essays.
- **The site.** `site/` is an Eleventy 3 build of about 2,200 lines of library code and 770 lines of templates. It scans the whole repository once (`site/lib/repo.js` `scanRepo`) and renders every Markdown file at a URL mirroring its path. On top of that it adds about 25 derived views:
  - front page, section fronts, This week, Working files;
  - study pages, investigations, schedule;
  - knowledge map;
  - nine Atom feeds;
  - offline shell.

**What works well and should be kept.**

- **Reproducible build.** For a fixed clock and commit the build is deterministic (two builds: `diff -rq` empty).
- **Explicit schedule contract.** The schedule page consumes a versioned JSON contract from the same model the agents use (`schema_version: 1`, `site/lib/schedule.js:44-60`), with fixtures and tests. This is the healthiest interface in the system.
- **Fail-closed editorial blocks.** The editorial blocks fail safe: This week hides after 8 days, the day's line after 2, the lead pin lapses, and learned.md shows only when `status: reviewed`.
- **Collection is gated in one place.** `scripts/lh_fetch.py` `save_body`/`keep_decision` (95 of 95 network-capable study scripts go through it, per the layers agent's count) and its self-tests pass: 57, 50 and 11 checks.
- **Revision histories and notices are derived.** They are parsed from the pieces themselves, not kept by hand. One exception, where two notices share a blockquote, is in §8.1 (P19).
- **Raw HTML is off in Markdown** (`site/eleventy.config.js:105`).

**Where complexity has accumulated (confirmed).**

1. **No publication boundary at the page level.**
   - All 1,644 Markdown files outside `harbour/`, `site/`, `.claude/` and `.github/` become public pages. That includes:
     - 561 retained data files, of which 511 are verbatim snapshots of an external product list under `studies/LH032/data/` and about 61% of the site's HTML by bytes;
     - the one draft piece;
     - a note that describes itself as "not yet on any public page";
     - Horizon scouts' raw discovery notes.
   - No page carries `noindex`, and there is no robots.txt or sitemap.
2. **Hand-kept presentation copies of canonical facts.** These are site/this-week.md (59 commits in the last month), site/learned.md, site/sections.md (54 study short-titles and 26 piece summaries), releases.md, corrections.md, observations.md, the investigation headers' `pieces:` and `studies:`, programme.md status lines, and README.md.
   - Only one has a mechanical guard (`site/test/model.test.js`, topic labels).
   - observations.md is stale against its own claim: "every reading so far" names no study after LH052.
   - Since 25 November a daily agent review and recheck of the editor's front-page changes has produced 33 notes (R-0144 … R-0283). Much of what they check is mechanical: week roll, mark count, word count, ASCII.
3. **Prose conventions parsed as interfaces.** About 24 couplings exist, in which the site reads headings, bold labels, file names and free-text fields from the files with the highest churn (proposals.md 88 commits since 15 November, investigations/ 86, due.csv 783).
   - **One is broken.** The watch-log flag is now written as `**Flagged for review:** text`, but `repo.js:397-399` only parses `**Flagged for review: text**`. The 26 November flag therefore rendered as nothing.
4. **Duplicated decisions in code.**
   - The "is this released?" predicate is written in at least six places with two effective behaviours: `status === 'released'` for listings, badges and the knowledge map, and `!draft` for feeds. A missing `status:` becomes `released` in `pieceInfo` (`repo.js:261`), so such a piece would be listed, badged Reviewed and fed everywhere. No current piece is affected.
   - Investigation membership is decided two ways. One essay is in an investigation's feed while its page homes it under Essays.
   - "Latest read" is computed from checkpoint files in one place and schedule rows in another. On the built site, a card on `/` says 11 December while the Now box on `/this-week/` lists 8 December for the same investigation's newest study.
5. **Two notice parsers** disagree when two notices share a blockquote, so one released notice has no anchor or feed entry (§8.1, P19).
6. **A second content model.** `scripts/lineage/overview.mjs` re-scans the repository for the knowledge map, imports `site/lib` (an inverted dependency), hard-codes investigation intros in `site/lib/knowledge-map.js`, and carries 41 stale annotations with no owner.
7. **Test baseline.**
   - `npm test` passes (82 pass, 1 skipped).
   - The front-page budget test fails: 1,528 words against 1,250; height 6,745 px against 6,200 at 390 px. It is reported, not blocking, in CI.
   - One browser test fails on a stale assertion and is not run by CI.
   - One Python test fails on 3.13 only.
   - The lineage checks and the only CI browser tests run on pull requests, which the runs almost never use.

**The smallest sensible sequence** (detail in §9):

1. A golden-build and route-inventory safety net.
2. Remove dead code and stale tests.
3. One shared publication predicate.
4. Contract tests for every parsed convention; fix the flag parser.
5. One membership rule and one "latest read" rule.
6. Mechanical lints for the editor's files, so reviews check claims, not formatting.
7. Move editorial text out of code.
8. Decouple the lineage catalogue from `site/lib`.

None of these changes a URL. The publication-boundary changes (indexing, third-party copies, Reviewed semantics) are listed separately as keeper decisions.

## 2. Architectural map

### 2.1 Layers

```
 ┌──────────────────────────────────────────────────────────────────────────────┐
 │ PRESENTATION   site/_includes/*.njk, site/assets, eleventy.config.js         │
 │                (templates, transforms, offline worker)                       │
 ├──────────────────────────────────────────────────────────────────────────────┤
 │ PUBLICATION    site/lib: repo.js scanRepo (content model), front.js,         │
 │  (view models) model.js, investigation-now.js, feed.js, stories.js,          │
 │                updates.js, revisions.js, schedule.js, knowledge-map.js,      │
 │                lineage.js                                                    │
 │                + editorial inputs kept for presentation: site/this-week.md,  │
 │                  site/learned.md, site/sections.md, README.md header,        │
 │                  site/budgets.json, site/site.json                           │
 ├──────────────────────────────────────────────────────────────────────────────┤
 │ UNDERSTANDING  articles/, essays/ (released pieces), investigations/*.md,    │
 │                programme.md, proposals.md, observations.md, releases.md,     │
 │                corrections.md, notes/R-* reviews, notes/knowledge-lineage    │
 │                (+ scripts/lineage)                                           │
 ├──────────────────────────────────────────────────────────────────────────────┤
 │ INVESTIGATION  studies/LHnnn/{brief.md, LHnnn.md record, checkpoints/,       │
 │                readings/, review/, scripts/, data/}; notes/horizon (sweeps)  │
 ├──────────────────────────────────────────────────────────────────────────────┤
 │ OBSERVATION    scripts/lh_fetch.py, robots_*.py, content_signal.py,          │
 │                redact_emails.py, lh_feeds.py; per-study collectors;          │
 │                notes/php-watch-log.md; watch/php.md                          │
 ├──────────────────────────────────────────────────────────────────────────────┤
 │ OPERATIONS     schedule/{due,runs,costs}.csv, model.py, check.py, claim.py,  │
 │                roles.py, runner.md, roles.md, research-safety.md; harbour/;  │
 │                .github/workflows/{site,knowledge-lineage}.yml; .claude/skills│
 └──────────────────────────────────────────────────────────────────────────────┘
```

The interface between the layers is almost entirely the files: header blocks (a custom `key: value` format, `site/lib/header.js`), prose conventions and CSV columns. There are two exceptions. One is the readiness model's JSON contract (`python3 schedule/check.py --json`, spawned at build time by `site/lib/schedule.js:44-60`). The other is the lineage JSON files.

### 2.2 Components, responsibilities and interfaces

| Component | Responsibility | Writes | Read by the site through | Stability |
|---|---|---|---|---|
| `schedule/model.py`, `check.py` | Readiness, validation, roles | stdout / JSON v1 | `schedule.js:readinessReport` | Stable (4 and 7 commits ever); tested; **keep** |
| `schedule/due.csv`, `runs.csv` | The queue and run ledger | Every role via `claim.py` | via check.py; `runs.csv` directly (`schedule.js:297`) | Hot data (783 commits since 15 Nov) |
| `scripts/lh_fetch.py`, `robots_*`, `redact_emails.py`, `content_signal.py` | The one gated fetch and save path; retention rules | Bodies, fetch logs | none (upstream only) | Stable; self-tests pass; **keep** |
| `studies/LHnnn/` | Briefs, records, checkpoints, data | Watch, Research | `repo.js:559-590` (study list, lead, checkpoints by file name); `inShortOf` | Conventions stable; content hot |
| `investigations/*.md` | Question, current account, membership | Research | `repo.js:496-534`; `investigation-now.js`; `overview.mjs`; `knowledge-map.js` (hard-coded intros) | Header stable; body hot |
| `proposals.md` (324 KB) | Backlog, gates, keeper queue | Horizon, any run | `schedule.js:147, 230-248` (headings and Status wording); `check.py:55-61` (same regex, twice) | Hot (88 commits) |
| `notes/php-watch-log.md`, `watch/php.md` | Unreviewed log; developing-story declaration | Watch | `repo.js:watchLog`, `updates.js`, `stories.js` | Log ended 30 Nov |
| `articles/`, `essays/` | Released pieces | Research | `repo.js:pieceInfo`, `revisions.js`, `updates.js` | Stable conventions; **keep** |
| `notes/R-*` | Reviews | Reviewers | `repo.js:reviewNotes` (Reviewed badge link) | Stable |
| `site/this-week.md`, `learned.md`, `sections.md`, README.md header | Editorial inputs for the front page | Editor (and Research) | `front.js` | Hot (this-week: 59 commits in the last month) |
| `scripts/lineage/*`, `notes/knowledge-lineage/*` | Knowledge map catalogue and curated graph | Scripts; curation by hand, last on 11 Nov | `lineage.js`, `knowledge-map.js`; prebuild `overview.mjs --live` writes the git-ignored `site/.generated/knowledge-map.json` | Frozen yet run on every build; unowned |
| `site/lib/*` | Content model and view models | — | — | Medium churn (19 commits/month) |

Stability counts are commits touching each path since 15 November, from the layers agent's `git log` counts. My own counts from 12 November (`site/lib` 19, `site/this-week.md` 59, `proposals.md` 98, `schedule/due.csv` 819) use a different window, so they corroborate the ordering, not the numbers.

### 2.3 Established components to leave undisturbed

- The readiness model and its JSON contract. The site should keep consuming it, not reimplement it.
- The fetch and keep path in `scripts/` and its self-tests.
- Study directory conventions: `brief.md`, `LHnnn.md`, `checkpoints/<date>[T<hhmm>Z]…md`, "In short" openings. All 68 study leads conform.
- Piece header fields (`published`, `summary`, `status`, `investigation`, `revised`, `developing`, `next-revision`) and the notice syntax `> **Correction, D Month YYYY.**`. The notice lines themselves follow the syntax. One placement, two notices in one blockquote, defeats one of the two parsers (P19).
- The review-note naming (`notes/R-NNNN-…`) and the link-based Reviewed badge.
- The offline service worker and versioned-asset filter (`lib/offline.js`), with its passing browser test.
- URLs. Every page's URL is its repository path (`repo.js:pageUrl`). This is the citation contract (§8.0).

### 2.4 Where the upper layers depend on lower-layer implementation details

The site parses lower-layer conventions directly. The layers agent listed 24 couplings with parser locations. I verified C8, C17 and the C4 duplication against the code. The ones that matter for a redesign:

| Convention (writer) | Parser | Risk |
|---|---|---|
| Watch-log day `## D Month YYYY`, read times `**label, HH:MM UTC:**`, flag `**Flagged for review: …**` (Watch) | `repo.js:386-406`, `updates.js` | **Broken now** for the flag (§6.1) |
| Proposal headings `### P-NNNN Title`, sections "Started without review" and "Agreed by the keeper", and the literal `Status: waiting for the keeper` (Horizon) | `schedule.js:147, 230-248` **and** `check.py:55-61` | Renaming a section or bolding "Status" silently empties the keeper list; anchors come from the title, so retitling breaks inbound links |
| "In short" paragraph in the first six, else `## Answer` / `## Question` (all writers) | `repo.js:334-345`; `front.js:288` (on HTML) | Empty summaries; 67 of 180 checkpoints have none |
| Checkpoint file name date and directory name (Watch, Research) | `repo.js:351, 582`; `overview.mjs` | Order, and "On watch" membership |
| Schedule row id words (`brief`, `checkpoint`, `record`, `read`…) (every row writer) | `schedule.js:154-165` `taskKind` | Infers from the id although every row now has a `kind` column |
| Free-text `ref` column: the first `.md` path is "what it made" | `schedule.js:77-95` | Links point to the study instead of the output |
| `site/sections.md` `studies/LHnnn \| label` lines (Editor) | `schedule.js:136-140`, `repo.js:655`, **`overview.mjs:101,111`** | Codes leak onto reader surfaces; the knowledge-map catalogue depends on an editorial file |
| Developing-story header (`account` must be a released full piece) | `stories.js:7` | **Throws and fails the build** when content changes state |
| Investigation ids | **hard-coded** in `knowledge-map.js:4-9, 22` and in `knowledge-lineage.njk:61`, `knowledge-overview.njk:24` | A new investigation gets a generic intro, last in order |

There are also two inverted dependencies:
- `scripts/lineage/overview.mjs:8-9` imports `site/lib/header.js` and `site/lib/repo.js`, so the understanding-layer catalogue depends on presentation code.
- `scripts/reader_view.py` reads `site/_site`.

## 3. Website inventory

### 3.1 Mechanically generated route inventory

From the fixed-clock build at `ab3514a`: **1,833 template outputs** (1,824 HTML pages and 9 Atom feeds), plus passthrough files: 48 SVG, 21 PNG, 5 WOFF2, 3 JS (two site scripts and `sw.js`), 3 CSS, 2 licence `.md`, 2 JSON and the manifest. Total output is 73 MB, of which 57.5 MB is HTML. The full list is [routes.csv](routes.csv); counts by family are in [route-families.md](route-families.md).

| Family | Routes | Example |
|---|---:|---|
| Study: retained data or document (`studies/*/data/**/*.md`) | 561 | `/studies/LH032/data/read-2026-11-30T1417Z/list/README/` |
| Note: review (`notes/R-*`) | 283 | `/notes/R-0282-front-2026-12-11/` |
| Study: top-level file (brief, record, README, sources) | 214 | `/studies/LH046/LH046/` |
| Study: checkpoint (`checkpoints/`, `readings/`) | 184 | `/studies/LH036/checkpoints/2026-12-10/` |
| Note: Horizon sweep, scout file or plan | 100 | `/notes/horizon/2026-12-11T1210Z/` |
| Note: other subdirectory (artex, readiness, php-media-sweep…) | 97 | `/notes/artex/commissioning/` |
| Knowledge map: record page (derived) | 95 | `/map/knowledge-lineage/records/LH000/` |
| Study page (derived) | 68 | `/studies/LH046/` |
| Note: editor visit | 38 | `/notes/editor/2026-11-07T0956Z/` |
| Note: other top level | 33 | `/notes/LH052-evidence-review/` |
| Note: close-out | 30 | `/notes/closeout-…/` |
| Piece: full finding | 23 | `/articles/gh-archive-missing-pushes/` |
| Piece: short form | 22 | `/articles/short/gh-archive-missing-pushes/` |
| Note: knowledge-lineage | 18 | `/notes/knowledge-lineage/README/` |
| Study: other subdirectory (review/, analysis/) | 14 | `/studies/LH016/review/…/` |
| Root document (AGENTS, about, charter, design, programme, proposals, observations, releases, sources, glossary, corrections, data-and-replay) | 12 | `/programme/` |
| Feeds: findings, essays, watch notices, 4 investigations, 1 story | 8 | `/feeds/investigations/software-updates.xml` |
| Essay | 4 | `/essays/what-the-watch-would-see/` |
| Investigation page | 4 | `/investigations/model-found-bugs/` |
| Schedule fixtures (`schedule/fixtures/**/*.md`) | 4 | `/schedule/fixtures/readiness-v1/evidence/` |
| Draft piece (`articles/drafts/`) | 1 | `/articles/drafts/reading-one-trace/` |
| Developing story (`watch/php.md`) | 1 | `/watch/php/` |
| Front page, 404, offline, follow, this-week, working, schedule, studies index, notes index, investigations index, short-forms index, section fronts (/watch/, /articles/, /essays/, /map/), knowledge map overview, trails and evidence, `/feed.xml` | 1 each (19) | — |

Observations from the inventory:

- **Readers' material is a small minority.** Findings, essays, short forms and investigations are 53 of 1,824 pages (2.9%). The derived reader views add about 20.
- **One study's data dominates.** `studies/LH032/data/` produces 512 pages and 34.8 MB of HTML; all of LH032 produces 535. The largest pages are snapshots of the list's changelog, one per read (17 renderings: 16 read dates plus `head-list-unanalysed`), of 0.85 to 1.34 MB each.
- **Every study record has two URLs.** The record is at `/studies/LHnnn/LHnnn/` (the raw file page) and the derived study page is at `/studies/LHnnn/`. This Week links are rewritten to the latter (`front.js:linkWeekItems`).
- **"Map" means two things.** `/map/` is the instrument map (the section front led by *Who watches the internet*). `/map/knowledge-lineage/` is the knowledge map. They share a prefix and nothing else.
- **Two section indexes are dead code.** `index-articles.njk` and `index-essays.njk` are registered with `permalink: false` (`eleventy.config.js:181-195`) and never written; the section fronts replaced them.
- **Repository files that are not Markdown** are passed through only if they are images (`repo.js:IMAGE_EXT`). CSV, JSON and scripts are not served; pages link them to GitHub (`sourceUrl`, `blob/main/…`).

### 3.2 Page families: purpose, sources, transformations, status

Key: **A** = authored (the page is the canonical record rendered), **D** = derived at build, **Dup** = contains hand-kept copies of facts held elsewhere.

| Family | Purpose and readership | Source records (authoritative) | Templates and transformations | Content | Publication and review requirement |
|---|---|---|---|---|---|
| Front page `/` | Newcomers and returning readers: what Lighthouse is, the lead story, what has been learned, this week, investigations, Explore | README.md first paragraph and header (`lead`, `lead until`, `deck`); site/learned.md; site/this-week.md; released pieces; investigations; schedule | `home.njk`, `home-this-week.njk`; `front.js` `frontInfo`, `thisWeek`, `linkWeekItems`, `todayLine`, `learnedInfo`, `cardKicker`; `investigation-now.js`; `repo.js` `explore` | D, with Dup (learned headlines and sentences, This week items, deck) | Keeper's front-page rules (site/README.md); budgets.json; learned.md shows only when `status: reviewed`; the editor's changes are checked by a fresh agent each time (notes/editor/plan.md; R-0282 pattern) |
| Section fronts `/watch/`, `/articles/`, `/essays/`, `/map/` | Lists by kind | site/sections.md (leads, ledes, summaries); released pieces; investigations; the PHP log | `index-section.njk`, `compact-entry.njk`, `home-watch.njk`; `front.js` sections | D + Dup (summaries) | Drafts excluded by `eligible` (`front.js:61`) |
| Piece `/articles/<name>/`, short form `/articles/short/<name>/`, essay `/essays/<name>/` | The findings and interpretation, for any reader | The piece file | `page.njk` + `crumbs`, `piece-top`, `piece-status`, `piece-dates`, `piece-end`, `revision-history`; transform `arrangePiece` (`lib/html.js`); `model.js` (label, home, next); `revisions.js` | A | Released only after the evidence review and the reader-and-inference review (AGENTS.md step 4; notes/reader-review.md); `status: released`; colophon; releases.md line; label in sections.md (**test**) |
| Draft piece `/articles/drafts/<name>/` | Demonstration of side notes | The draft file | As a piece, marked Draft, class `is-finding` | A | Excluded from listings and feeds, but has a page |
| Investigation `/investigations/<id>/`, index | Following one question | `investigations/<id>.md` header and body; studies; schedule; pieces | `investigation-header.njk`, `takeInShort`; `investigation-now.js` | A (body, Dup of record figures) + D (where it stands, studies, latest read, next) | `current:` is shown as Reviewed (not checked to be released); body figures checked only by release reviews |
| Study page `/studies/<id>/`, index `/studies/` | One page per study: its In short, latest checkpoint, files | `studies/<id>/` lead (record, else brief), checkpoints | `index-study.njk`, `index-studies.njk`, `entry-study.njk`; `repo.js` studies | D | Always badged Provisional (`index-study.njk:7`), even for reviewed records |
| Study files `/studies/<id>/<path>/` (briefs, records, checkpoints, review/, data/) | Working records; evidence | The files | `page.njk` (header shown as metadata; register "record") | A, including third-party copies | None at page level; individual checkpoint pages carry no build-applied status |
| Notes `/notes/…`, index `/notes/` | Reviews, editor visits, Horizon sweeps, close-outs, keeper notes, plans | The files | `page.njk`, `index-notes.njk` (sorted by `date:` header) | A | None at page level |
| Root documents (`/programme/`, `/proposals/`, `/observations/`, `/releases/`, `/corrections/`, `/charter/`, `/design/`, `/sources/`, `/glossary/`, `/data-and-replay/`, `/about/`, `/AGENTS/`) | Programme and method in the open | The files | `page.njk`, labelled by `repo.js:ROOT_LABELS` | A; releases, corrections and observations are Dup indexes | observations.md is stale (§6.1) |
| This week `/this-week/` | Everything this week, a day at a time, plus the Now box | site/this-week.md; checkpoints; proposals.md; schedule | `index-this-week.njk`, `home-now.njk` | Dup (items) + D (Now box) | Items labelled Reported or Lighthouse (unknown labels dropped); 8-day lapse; Now box labelled Live/unreviewed |
| Working files `/working/` | Signposts to the working record | Hard-coded list in the template | `index-working.njk` | A (copy in template) | — |
| Schedule `/schedule/` | Queue, runs, keeper waits | due.csv, runs.csv, proposals.md via check.py | `index-schedule.njk`; `schedule.js` | D | Invalid queue shows diagnostics and no executable work |
| Developing story `/watch/php/` (+ `feed.xml`) | One thread of reviewed notices and unreviewed log days | `watch/php.md` → `articles/php-emergency-first-reading.md` + `notes/php-watch-log.md` | `story.njk`; `stories.js`, `updates.js` `combinedThread` | D | Account must be released (the build throws otherwise); log entries labelled unreviewed in page and feed |
| Knowledge map `/map/knowledge-lineage/` (overview, trails, evidence, 95 record pages, `data.json`, `overview.json`) | How findings rest on studies and sources | `notes/knowledge-lineage/graph.json` (frozen pilot); `site/.generated/knowledge-map.json` (live catalogue from HEAD); curated backfills | `knowledge-*.njk`; `lineage.js`, `knowledge-map.js` (with hard-coded intros); prebuild `scripts/lineage/overview.mjs --live` | D, with curated annotations (41 stale, withheld) | Stale annotations withheld by hash (`overview.mjs:92-109`); checks only in the PR workflow |
| Feeds `/feed.xml`, `/feeds/{findings,essays,watch}.xml`, `/feeds/investigations/<id>.xml`, `/watch/php/feed.xml` | Feed readers | Pieces, essays, notices, story | `feed.js` `feedEntries`, `feedCatalog` | D | Non-draft only (`!p.draft`, a looser test than the front page's); "watch.xml" is in fact all reviewed notices (58 entries) |
| Follow `/follow/` | Lists the feeds | `repo.feeds` | `index-follow.njk` | D | — |
| Offline, 404, manifest, `sw.js` | Installability, offline reading | Build output | `offline.js`, `service-worker.js` | D | Browser test passes |

### 3.3 Data sources the build reads

- Every `*.md` outside the ignored paths, with its header, H1, "In short", byline date, notices and links.
- Git: newest and oldest commit per path (`repo.js:gitDates`, one `git log` over all history), and HEAD's short hash (footer).
- `schedule/due.csv`, `runs.csv` and study headers through `check.py --json`. runs.csv and proposals.md are read directly by `schedule.js`. `check.py` parses proposals.md only in its text mode, so the JSON contract carries no proposals.
- `site/sections.md`, `site/this-week.md`, `site/learned.md`, `site/site.json`, `site/budgets.json` (tests only), and README.md's header.
- `notes/knowledge-lineage/graph.json`, `history-*.svg`; `site/.generated/knowledge-map.json` (prebuild from `git show HEAD:…`, so a local preview's map ignores uncommitted edits); `notes/knowledge-lineage/overview.json` as the fallback.
- Images anywhere in the repository (passthrough).
- The build clock (`LIGHTHOUSE_NOW`, else wall time; `lib/clock.js`).

## 4. Information-flow traces

Condensed from the traces subagent's report. I re-checked the inconsistencies marked ✔ in the built output.

**1. A developing Horizon thread (model-credited flaws, proposal P-0075).**
- Scout files (`notes/horizon/2026-12-11T1210Z/…`) hold URLs, read times and quotes.
- The sweep note's In short, the developing-thread entry (`proposals.md:64`), the P-0075 entry (`proposals.md:448-455`) and "For the next review" (`proposals.md:73`) restate the same dated facts four times across two files. The restatements agreed; nothing checks them.
- The thread is visible only on working pages: the sweep note, /proposals/, the /schedule/ run narrative and an R-front note. It reaches readers only if a proposal is started or agreed (the derived "Being looked into" list), if the Editor writes a Reported item, or if it becomes a study.
- That separation is by design (`notes/horizon/plan.md`: "nothing from a sweep reaches a piece except through a study").

**2. A Watch observation (LH036's read of 10 December; the LH063, LH066 and LH068 daily reads).**
- The collector writes data, and an agent retypes figures into a checkpoint's In short. The `due.csv` row is marked done.
- The study page shows the newest checkpoint's In short, labelled unreviewed (D).
- The Now box's "On watch" lists studies whose newest checkpoint file is at most 7 days old, under a hand-kept short label (D, plus a Dup label).
- Investigation cards take their "latest read" from the newest done `kind=observe` row (D, from a different unit).
- The Editor hand-writes the `today:` line and the This week items (Dup, agent-checked).
- ✔ The two derived views disagree. The AI-cost card on `/` says "latest read 11 December", while "On watch" in the Now box on `/this-week/` lists the npm worm-wave study at 8 December. LH063 and LH066 have no `checkpoints/` directory (their reads are data files), so they are absent from "On watch" although they were read daily and named in the day's line.

**3. An active investigation (*When a model finds the bug*).**
- The header (`id`, `question`, `attention`, `started`, `studies:`, `pieces:`; no `current:`) is authored.
- Membership is two-sided: `pieces:` in the investigation, and `investigation:` in each piece.
- The body's In short and "Where the evidence stands", and `programme.md:104`, restate record figures. Four `due.csv` rows for this investigation (`:250, :455, :460, :465`) instruct agents to retype an interim answer into the investigation page, programme.md and This week. Rows of the same shape exist for other investigations (`:491` for LH042, `:717` for LH063).
- Cards and the page header are derived (`investigation-now.js`).
- ✔ Three of four front-page cards read "No reviewed current account yet; see the latest piece" with no link. `home.njk:62` never renders `now.reading`; the investigation page does.

**4. A reviewed finding (*GH Archive's missing pushes*, released 7 December).**
- Authored in the record (`studies/LH046/LH046.md`), then retold in the article (its job).
- It is linked to three review notes (D: the Reviewed badge) and has a short form.
- Hand-kept copies follow: a releases.md line, the investigation `pieces:` entry and its In short, a label in sections.md (test-guarded), a learned.md headline and sentence (reviewed by two fresh agents), and a This week item with figures (agent-checked).
- The front-page lead is chosen by rule (newest released). Its headline is learned.md's, its deck is the piece's `summary:` because there is no sections.md summary, and its kicker is derived. The reader sees three separately typed wordings of the observation window on one screen: headline, deck and This week item. They do not contradict each other.

**5. An essay (*What the watch would see*).**
- Authored with `published`, `summary`, `status` and `investigation`.
- The releases.md line and the investigation's `pieces:` entry decide its home and "Read next". Its own `investigation:` field is unused for homing.
- The `essays lead` setting, summary and label live in sections.md. learned.md's `question:` restates its thesis, and README.md's body (not rendered on the site) restates it again.
- ✔ The other essay that declares an investigation (`essays/seen-from-outside-seen-from-inside.md`, `investigation: software-updates`) is not in that investigation's `pieces:`. So it is in `/feeds/investigations/software-updates.xml` (`feed.js:102` also matches `investigationId`), absent from the investigation page, and homed under Essays on its own page.

**6. A correction (*We can see pieces…*, Correction of 5 December).**
- Authored as a notice in the full piece and separately in its short form. The build derives the anchors, revision history, card kicker date, Latest order and the `/feeds/watch.xml` entry.
- Hand-kept copies: `corrections.md` (counts plus one sentence per notice), `releases.md:9`, a This week item, a re-reviewed learned.md sentence, and the README figure caption.
- corrections.md's count, 37 notices, matches a text search of the released pieces and essays. The build itself derives fewer: it reads notices only for `articles/` (`repo.js:466`), so essays' 3 notices are not fed, and it misses one more notice (P19). No process document names who keeps corrections.md.

**What the traces show together.**
- The build already derives selection, ordering, dates, status badges, counts, feeds and histories.
- What remains hand-kept falls into two kinds:
  - prose that genuinely needs judgement: learned.md sentences, This week sentences, investigation accounts;
  - lists, counts and dates that the build could derive: the week roll, the corrections and releases lists, observations.md, membership, and programme status lines.
- The second kind accounts for much of the editorial maintenance and of what the daily reviews check.

## 5. Duplication, determinism and seams

### 5.1 Hand-maintained presentation copies

| Copy | Canonical source | Guard today | Derivable? |
|---|---|---|---|
| this-week.md `week`, `updated`, dropping old items | Build date | Code hides stale items and blocks | **Fully**: a daily chore that only keeps the block alive (editor/plan.md "still set `updated` and `week`") |
| this-week.md items | Pieces, records, sources | Fresh-agent check per update | Skeleton derivable (releases, notices, briefs fixed, keeper decisions); sentences stay editorial |
| this-week.md `today:` | That day's done observe rows and checkpoint In shorts | Agent check; 2-day lapse | The list of the day's reads is derivable; the sentence is editorial |
| learned.md items, and the lead headline | Released pieces | Two-agent review per change; no link to the piece version | Prose no; **staleness checkable** (item older than the piece's latest notice, as lineage does with hashes) |
| sections.md `labels:` | Editorial | **Test** (`model.test.js`) | Already guarded |
| sections.md `summaries:` (26 pieces, 54 study short titles; 14 studies have none) | Piece `summary:`; study H1 | None; missing falls back | Coverage checkable; the short title belongs in the study's own header |
| releases.md | Piece header and colophon; review notes | None; currently complete (27 of 27) | Largely derivable |
| corrections.md | Notices in pieces | None; its count matches a text search, not the build's parse (P19) | Derivable except one-line summaries |
| observations.md | Study records | None; **stale** | Largely derivable from records, or retitled |
| Investigation `pieces:`/`studies:` vs piece `investigation:` | One of the two | Warnings only for unresolved paths | **Yes**: choose one direction; already inconsistent once |
| Investigation In short and evidence sections, programme.md status lines | Records | Release review (agent) | Status and version lines derivable; accounts not |
| README.md beyond paragraph 1 | Front page, investigations | None; not rendered by the site; omits the newer pieces and investigations | Reduce to intro plus links (GitHub readers) |
| Hard-coded copy: "(Mondays and Thursdays)" (`home-now.njk:9`), sections.md watch lede, knowledge-map intros (`knowledge-map.js:4-9`), Working files descriptions (`index-working.njk`) | The log, the schedule, investigation headers | None | Derive the cadence or apply a lapse rule; move intros into investigation headers |

**The cost signal.** Since 25 November, 33 R-notes are front-page reviews and rechecks, almost one pair a day (29 November has a review without a recheck). In R-0282, the checked items include the week roll ("rules 1, 2, 5"), the front-mark count, the word count, ASCII-only text and no internal codes, alongside the claims. A lint run by `npm test` would take the first group off the reviewers. The judgement part ("Was an item owed?", whether a sentence is true to its source, keeper-reserved claims) stays with agents.

### 5.2 Semantic work versus deterministic transformation

| Should stay agent judgement | Can be deterministic code |
|---|---|
| Whether a sentence is true to its source; four kinds of statement; Reported vs Lighthouse voice | Week window, dropping old items, staleness, mark counts, word and character lints |
| Whether something is owed to a returning reader | Listing what changed since the last update (releases, notices, new briefs, status changes, keeper rows) |
| learned.md headlines and sentences; investigation accounts | Whether a learned item is older than its piece's latest notice or version |
| Research-safety assessment of any aggregation | Counts (studies, findings, notices), membership, latest read, releases and corrections lists |
| Choosing the lead pin and front marks | Coverage checks (labels, summaries, short titles) |

### 5.3 Content model, loaders and view models

- **One loader, good.** `scanRepo` reads the repository once and is frozen and shared (`eleventy.config.js:30-41`, a fix for a 4 GB heap overflow on 30 November). Keep this.
- **A wide, implicit model.** The `repo` object has 40 properties: pages, byPath, sourceBodies, pieces, pieceGroups, shorts, essays, releasedEssays, investigations, studies, notes, front, stories, feeds, thisWeek, today, learned, explore and more. View-model assembly is spread across `repo.js` (lines 640-735 are front-page assembly inside the loader), `front.js`, `model.js`, `investigation-now.js` (called per card from a template filter) and `feed.js`.
- **Dead fields.**
  - `front.latest`, `latestOrder` and `LATEST_COUNT` are computed but no template reads them; "Recently published" was removed on 18 November.
  - `investigationCards[].facts` is computed but never rendered.
  - The `plain` path in `schedule.js` reads a runs.csv column that does not exist. The header is `started,by,did,commit,run_id`, with 131 rows.
- **Duplicated predicates.**
  - The publication predicate appears at `repo.js:261` (default `released`), `repo.js:607, 725`, `front.js:61`, `model.js:20, 29`, `feed.js:32, 90, 102`, `investigation-now.js:19` and `stories.js:4, 7`. `overview.mjs:33` tests `status === 'released'` on `pieceInfo`'s output, so it inherits the same default. Because `pieceInfo` never returns an empty status, the `!p.status ||` branches are dead.
  - They differ for a missing status and for statuses other than draft or released (§6.1).
- **Duplicated membership.** `model.js:35-42` uses `inv.pieces`; `feed.js:102` uses `inv.pieces`, or `investigationId`, or context, or essays citing the page.
- **Two "latest read" units.** `repo.js:onWatch` uses checkpoint files; `investigation-now.js:33-43` uses schedule rows.
- **A second scanner.** `scripts/lineage/overview.mjs` re-derives studies, pieces and investigations from `git show HEAD`, with its own released predicate and notice regex, and imports `site/lib`.
- **Templates hold logic and copy.** Examples: `page.njk` scans all 95 knowledge records for every page to decide on a link, the hard-coded Working files list, and the PHP cadence text. Only one template test exists (`templates.test.js`); the rest is covered by browser scripts, mostly outside CI.
- **Code style.** Most of `lib/` is carefully commented. `stories.js`, the second half of `feed.js`, `knowledge-map.js` and `lineage.js` are dense one-liners from a different period and are harder to change safely.

### 5.4 Publication eligibility and feeds

- The front page and section fronts admit `!draft && (!status || status === 'released')`.
- Feeds admit `!draft`, so a piece marked, say, `status: in review` would be fed but not listed.
- The Reviewed badge is `statusOf`: released, so Reviewed.
- `/feeds/watch.xml` is titled "reviewed watch notices" but holds the parsed Correction and Later evidence notices of every released article, full and short forms separately (58 entries: 33 full and 25 short). Essays' notices are excluded by design (site/README.md). The name reflects the PHP watch's origins.

### 5.5 Seams worth keeping and seams worth closing

- **Keep.**
  - The `check.py --json` contract.
  - The fail-closed editorial lapses.
  - The single frozen scan.
  - Notices parsed from pieces.
  - Labels as data in `sections.md` with a test.
- **Close.**
  - The publication predicate (one function).
  - Membership (one rule).
  - "Latest read" (one unit, or two clearly named).
  - The prose-convention parsers, given contract tests and ideally one parser shared by `check.py`, the site and `overview.mjs`.
  - Editorial text hard-coded in JS and templates.
  - `overview.mjs` → `site/lib`: move the shared parsing (`header.js`, `pageUrl`, `pieceInfo`, `inShortOf`) to a neutral module that both import.

## 6. Publication and safety boundaries

### 6.1 How the distinctions are drawn

The method has four kinds of statement: observation, derived measurement, interpretation and scenario (`design.md:79`). The charter treats a claim whose kind a reader cannot tell as a breach (`charter.md:83`). AGENTS.md adds Lighthouse's own claims versus attributed reports, and the three decisions reserved to a person. **No code encodes the four kinds; they are writing and review rules.** The site encodes three coarser axes:

| Axis | Values | Decided by | Notes |
|---|---|---|---|
| Release state | `status: draft` / `released` (plus `developing`, `next-revision`) | Author header (`repo.js:261`) | **Missing status = released** |
| Review badge | Reviewed / Provisional / Live (`model.js:10-22`, `status.njk`) | Build rule | Reviewed is derived from status alone; 5 released short forms link no review note yet show it. Provisional is used both for unreviewed checkpoints and for reviewed study records |
| Register | finding / essay / record | **Path** (`repo.js:361-366`) | `articles/drafts/` counts as "finding" |
| Display state | Draft, Developing, Revised, Released | Build (`revisions.js`) | Also an Atom category |
| This week label | Reported / Lighthouse; the day's line is Live | Author, required by code | Fails closed |
| learned.md | `reviewed` / `draft` | Author | Fails closed |
| Story entries | Reviewed notice / Unreviewed daily log | Build, by source file | — |
| Checkpoint | Live (≤ 7 days) / Provisional, "unreviewed" | Path plus build | Only on the study index, not on the checkpoint's own page |
| `kind:` header | About 40 free-text variants | Author | Shown as metadata; not parsed except `developing story` |
| Proposal lane | Started without review / Agreed by the keeper / waiting for the keeper | Heading position and Status wording | Parsed twice (`schedule.js`, `check.py`) |
| Knowledge map | `status === 'released'` (same default as elsewhere); `needs_review` on hash drift | Build | The only version-aware gate |

### 6.2 Controls

| Control | Defined | Enforced by | On the site? |
|---|---|---|---|
| Draft vs released | site/README.md; AGENTS.md step 4 | `repo.js`, `front.js`, `feed.js`, `model.test.js` | Partly: drafts are kept out of listings and feeds but still get a page; a missing status fails open |
| Evidence review plus reader-and-inference review before release | AGENTS.md step 4; notes/reader-review.md | Process; queue review rows | Not checked by the build; the badge is inferred from status |
| Reported vs Lighthouse voice | AGENTS.md; this-week.md header | `front.js:146` | Enforced for This week only |
| Keeper-reserved claims | AGENTS.md; runner.md | Process; `keeper` rows | No. Proposal titles and short labels reach the Now box unreviewed; curated short labels are the only buffer |
| Research-safety holds | schedule/research-safety.md | Claim helper; process | No, by design: a push is disclosure, so held material must never be committed, and the site cannot withhold what the public repository already shows |
| robots.txt keep rule; Content-Signal | AGENTS.md; `lh_fetch.py:101-155` | Collector code; self-tests (not in CI) | Upstream only. The site re-serves whatever was kept. Withdrawals are deletions plus REMOVED.md (14) |
| Email redaction | AGENTS.md; `redact_emails.py` | Collectors; manual run | Upstream only; no CI audit. The boundaries agent found six benign residual matches (archive URLs, a no-reply address) |
| Raw HTML disabled | `eleventy.config.js:105` | Code | Enforced |
| Lapses (week, day, lead pin), learned gate | `front.js` | Code | Enforced |
| Lineage staleness | `overview.mjs:92-109` | Code; PR-only CI | Enforced |
| Crawler directives | — | — | **None**: no robots.txt, sitemap, `noindex` or canonical link |

### 6.3 Confirmed boundary problems

1. **Every committed Markdown file is a public, indexed page**, labelled only by its register and its author's prose.
   - The draft piece has a page; `/notes/artex/r1-public-draft/` declares itself "not yet on any public page" (✔ checked); Horizon scout discovery files have pages.
   - **Third-party copies are framed as Lighthouse pages.** 511 snapshots of the Dutch NCSC's product list, plus OpenSSF, ClickPy and GH Archive README and CONTRIBUTING files, are titled "… · Lighthouse". They sit under the investigation breadcrumb, with no "retained copy of someone else's document" label (✔ checked on `/studies/LH032/data/read-2026-11-30T1417Z/list/README/`). They carry third-party statuses for named products, and the attribution survives only in the breadcrumb and the path.
2. **The Reviewed badge is not evidence-backed.** It follows from `status: released` alone (✔ five short forms link no R-note).
3. **The release default fails open.** It is latent: all 50 pieces and essays have an explicit status today (✔ checked).
4. **Records cannot show a reviewed state.** Study pages always say Provisional, which contradicts records whose own text says they were reviewed.
5. **Status labels appear only in aggregate.** A reader who arrives by search or a direct link on a checkpoint, scout or keeper note sees no build-applied status.
6. **`current:` is shown as Reviewed without checking** that its target is released. The one target today is released.

### 6.4 Making developing understanding visible without weakening the controls

- **Presence is not permission to aggregate.** research-safety.md asks what Lighthouse adds by "selecting, joining, interpreting or pointing to" public sources, and about combined disclosure, including what file names, adjacent records and omissions reveal. A view that aggregates Horizon threads, proposals or checkpoints selects and joins in exactly that sense. It is a new summary and needs the same research-safety assessment and reader-and-inference review as a piece.
- **Material at specific risk:**
  - Horizon scout files: pre-brief discovery, deliberately kept one lead at a time.
  - Proposal titles, which sometimes state reported compromises declaratively.
  - Holds, whose timing and gaps can disclose.
  - Checkpoint In shorts: unreviewed figures that would read as findings if lifted into summaries.
  - Anything near the keeper-reserved claims.
- **Labels and gates any redesign must keep:**
  - the draft/released gate (made fail-closed and shared);
  - the three badges, with consistent meanings;
  - the three registers;
  - Reported/Lighthouse attribution;
  - learned.md's reviewed gate;
  - the lapse rules;
  - "unreviewed" on checkpoints, logs and story entries in pages and feeds;
  - lineage hash-staleness withholding;
  - curated short labels in place of raw proposal titles;
  - raw HTML disabled;
  - the editor's limits: no internal codes, and no claim in Lighthouse's voice of harm or compromise.
- **The safe path.** Developing understanding becomes visible through derived, explicitly labelled views of material that has already passed a gate. Examples: reviewed interim record versions, started or agreed proposals under their curated labels, and the schedule's own facts. It does not become visible through new aggregations of raw working files.

## 7. Build and test baseline

All runs were at `ab3514a`, in this container, on 12 December 2026.

| Check | Command | Result |
|---|---|---|
| Install | `cd site && npm ci` | OK (1.9 s) |
| Unit and template tests | `npm test` (83 tests in 17 files) | **82 pass, 0 fail, 1 skipped** (the budget test skips itself before a build) |
| Build | `npm run build` (prebuild `overview.mjs --live`, then Eleventy) | OK. 1,833 files written in 7.3 s (about 12 s wall). **176 warnings**, all "link does not resolve, shown as text"; 76 from LH032 data snapshots, 14 from other studies' retained data, 59 from review notes, 19 from other study files and 8 from other notes ([list](build-warnings.txt)). No other warnings |
| Determinism | Two builds with `LIGHTHOUSE_NOW=2026-12-11T20:31:38Z`, `diff -rq` | **Identical** |
| Front-page budget | `node --test test/budgets.test.js` (after build) | **Fails**: mainWords 1,528 > 1,250 (links 47 ≤ 60, nav 4 ≤ 5, footer 8 ≤ 8). Same at the commit's own clock. CI marks it `continue-on-error` |
| Front-page height | `node test/measure.mjs --check` | **Over**: 6,745 px > 6,200 at 390 px |
| Browser: offline | `test/offline-browser.mjs` | Pass |
| Browser: stories and feeds | `test/story-browser.mjs` | Pass; **rewrites 8 tracked screenshots** |
| Browser: notes and revisions | `test/notes-revisions-browser.mjs` | Pass; **rewrites 8 tracked screenshots** |
| Browser: readiness | `node site/test/readiness-browser.mjs` (from the repo root) | Pass (fails if run from `site/`: path assumption) |
| Browser: knowledge map | `node site/test/knowledge-browser.mjs` (from the root) | Pass, 68 studies at 390, 768 and 1,280 px, light and dark |
| Browser: front | `test/front-browser.mjs` | **Fails**: expects a "Recently published" heading removed on 18 November. Not in CI |
| Schedule unit tests | `python3 -m unittest discover -s schedule -p 'test_*.py'` | **60 run, 1 failure, 2 skipped.** The failure is `test_unresolvable_root_is_structured`: on Python 3.13 a symlink loop now gives a different error. CI pins 3.12. The skips are one-time migration audits |
| Readiness | `python3 schedule/check.py` (wall clock, 12 December morning UTC) | Exit 0: 925 rows, 0 problems, 3 ready, 90 waiting, 4 proposals waiting for the keeper. At the commit's clock it reports 0 ready (fact-check) |
| Lineage frozen check | `node scripts/lineage/overview.mjs --check` | OK |
| Lineage link check | `python3 scripts/lineage/check.py` | OK on a scratch copy (layers agent): 2,438 links, 0 failures. It **writes tracked `notes/knowledge-lineage/check-results*.json`**, and the committed copies are stale (73 nodes vs 99) |
| Collector self-tests | `lh_fetch.py`, `robots_rules.py`, `content_signal.py` `--selftest`, without network | 57, 50 and 11 checks, all pass (layers agent); **not in any CI** |

**CI coverage.**
- `site.yml` (on push to main) runs the schedule unit tests, `check.py`, `npm test` and the build, plus a non-blocking budget test, then deploys.
- `knowledge-lineage.yml` (the lineage checks and the only CI browser tests) runs **on pull requests only**. The scheduled runs push straight to main, so it has run on about 6 of 1,116 commits since 15 November (layers agent's count).

## 8. Technical debt: confirmed problems, improvements, and what to keep

### 8.0 Requirements for all later work

- **Keep URLs.** Every existing URL in [routes.csv](routes.csv) keeps resolving: `pageUrl` mirrors paths, and there is no redirect mechanism. That includes `/studies/<id>/<id>/`, notice anchors (`#correction-…`), proposal anchors (`slugify(id + title)`), feed URLs and feed entry ids (entry id = URL).
- **Keep citations working.** Released pieces are cited by URL. "Source" links point at `github.com/…/blob/main/<path>`, which moves with main; whether to pin them to the build commit is a keeper question (§10).
- **Change no released text, study, schedule row, prompt or method file.**

### 8.1 Confirmed problems (evidence above)

| # | Problem | Evidence | Severity |
|---|---|---|---|
| P1 | Watch-log flag parser misses the current form; a flagged day shows nothing | `repo.js:397-399`; log lines 28, 39, 78, 91, 117; 26 November parses to `flag: ""` (✔) | Reader-facing, silent |
| P2 | Front-page card "see the latest piece" has no link | `home.njk:62`; built `/` (✔) | Reader-facing |
| P3 | Investigation membership decided two ways; essay feed, page and home disagree | `model.js:35-42` vs `feed.js:102`; built feed and page (✔) | Reader-facing |
| P4 | "Latest read" from two units disagrees between the card and the Now box | `repo.js:onWatch` vs `investigation-now.js:33-43` (traces agent; dates checked in the built `/` and `/this-week/`) | Reader-facing |
| P5 | observations.md claims "every reading so far" but names no study after LH052; last changed 24 November; 16 later study directories | `grep` (✔); also claimed in the Explore note `repo.js:727` | Stale claim on a linked page |
| P6 | Hard-coded "(Mondays and Thursdays)" for a log that ended 30 November; no lapse rule for the watch strip | `home-now.njk:9`; due.csv `log-*` rows end 30 November (✔) | Stale |
| P7 | Publication predicate duplicated, with two effective behaviours (`released` for listings and badges, `!draft` for feeds); missing status fails open everywhere | §5.3, §5.4 | Latent |
| P8 | Reviewed badge inferred from status; 5 short forms with no review link | §6.3 (✔) | Semantics |
| P9 | Every Markdown file is a public, indexable page, including the draft, "not yet public" notes and third-party copies; no crawler directives | §6.3 (✔) | Boundary; keeper decision |
| P10 | Front-page budget exceeded (words and height) | §7 | Policy drift |
| P11 | Stale browser test (`front-browser.mjs`); tests rewrite tracked screenshots; readiness test path assumption | §7 (✔) | Test debt |
| P12 | Dead view-model code: `front.latest`/`LATEST_COUNT`/`latestOrder`, `investigationCards.facts`, `index-articles.njk`, `index-essays.njk` | `grep` over templates (✔) | Debt |
| P13 | `taskKind` infers from the row id although `kind` exists | `schedule.js:154-165` (✔) | Fragile |
| P14 | Knowledge map: second scanner; imports `site/lib`; hard-coded intros; 41 stale annotations; curation unowned; checks PR-only; committed check results stale | §5.3; layers agent | Debt and ownership |
| P15 | site/README.md is a stack of dated layers ("Where this differs from the paragraphs below, this holds") describing superseded front pages | site/README.md | Documentation debt |
| P16 | The proposal "waiting for the keeper" regex is duplicated in `schedule.js:245` and `check.py:59` | layers agent; read | Fragile |
| P17 | Python 3.13 test failure; lineage `check.py` dirties the tree; collector self-tests not in CI | §7 | Test debt |
| P18 | `site/for-driver.md`, a working note of 8 November, sits in `site/` (not rendered) | file | Tidy |
| P19 | Two notice parsers disagree. `repo.js:236` `noticeDates` (dates and the "Corrected" label) reads each `> **…**` line; `updates.js:13-18` `datedNotices` (anchors, revision history, the notices feed, story threads) treats continuation `>` lines as part of the previous notice. In `articles/pins-move-over-weeks.md:16-18` the 27 September Later evidence notice shares a blockquote with the 4 December correction, so it gets no anchor, no revision-history entry and no feed entry, although its text still renders | `node` on both functions (✔); `/feeds/watch.xml` lists only the correction for that piece (✔) | Reader-facing, silent |

### 8.2 Potential improvements (not defects)

- A single shared parser for proposals, watch-log days and investigation headers, emitting JSON like `check.py --json`, used by the site, `check.py` and the lineage catalogue.
- Derive releases.md and corrections.md lists, and a coverage report for observations.md, keeping only one-line editorial summaries by hand.
- Move study short titles from sections.md into each study's header (for example `short title:`), keeping sections.md for piece labels and section ledes.
- Pin "Source" links to the build commit.
- Reduce the per-page cost of `page.njk`'s knowledge-record lookup with a byPath map.

### 8.3 What works well and should be retained

- The deterministic, single-scan build with a fixed-clock override.
- The readiness JSON contract and its fixtures.
- Fail-closed editorial lapses and the learned.md reviewed gate.
- Notices and revision histories parsed from the pieces, which makes the reviewed notices feed and corrections reconciliation possible.
- The gated fetch and keep path.
- Labels as data plus a test.
- Lineage's hash-based staleness withholding.
- The offline worker and versioned assets.
- The keeper's front-page rules.
- The habit of dated decisions in code comments.

## 9. A prioritised, behaviour-preserving tidying plan

**Principle: tidy first, redesign second.** Each step is small, reviewable and verified by the golden-build diff below. Steps marked **(output change)** fix a confirmed defect and change rendered output. They are listed so the keeper can approve them as corrections, or defer them to the redesign. Nothing here adds a layer of abstraction; most steps remove code or move a rule to one place.

**T0. Safety net (no output change).**
- Add a script, under `site/test/`, that builds at a fixed `LIGHTHOUSE_NOW` and normalises the commit hash and build time in the footer. It diffs the output tree against a stored or baseline build and diffs the route inventory (no route may disappear).
- Commit the route inventory generator in `site/test/` rather than `notes/`.
- Make the screenshot-writing browser tests write to an ignored directory. Fix the readiness test's working-directory assumption.

**T1. Remove dead code and stale tests (no output change).**
- Remove `front.latest`, `LATEST_COUNT`, `latestOrder`, `investigationCards.facts`, `index-articles.njk` and `index-essays.njk` and their registrations.
- Update `front-browser.mjs` to the 18 November front page.
- Delete `site/for-driver.md`; git keeps its history. Moving it to notes/ would create a new public page, an output change.
- Collapse site/README.md into one current description, with the history pointing to the dated notes.

**T2. One publication predicate (no output change today).**
- Add `isReleased(page)` in one module, used by `repo.js`, `front.js`, `model.js`, `feed.js`, `investigation-now.js`, `stories.js` and `overview.mjs`.
- Keep today's two rules as two named predicates (`isReleased` for listings, badges and the map; `isNotDraft` for feeds) until the keeper decides whether they should be one and what the default is (Q4). The golden diff must be empty.

**T3. Contract tests for parsed conventions (no output change), then the P1 and P19 fixes (output change).**
- Add tests that run the site's parsers over the **real** repository files, not only fixtures. Every `### P-NNNN` heading parses; every "Flagged for review" line in the log yields a flag or "nothing"; every checkpoint name yields a date; every notice line parses to the same set in `noticeDates` and `datedNotices` (P19); every investigation header path resolves.
- These fail today on the flag (P1), which proves the method. Then fix `watchLog` to accept both forms.
- For the duplicated proposals regex (P16), either extend the readiness JSON additively with the proposals list, which changes the v1 contract and needs the model's owners to agree, or keep both and add a test that they return the same list.
- Make `taskKind` use the `kind` column (P13). This may change wording on /schedule/, so review the diff.

**T4. One membership rule and one "latest read" (output change).**
- Pick one direction for investigation membership (Q3); implement one function used by `model.js` and `feed.js`; add a build warning when the two sources disagree.
- Name the two "latest read" views distinctly, or base both on the schedule's done `observe` rows (P4).
- Render the card's latest-piece link (P2).

**T5. Mechanical lints for the editor's files (no output change).** Run as a separate, non-blocking CI step like the budget test, not inside `npm test`, whose failure stops the deploy. Make them blocking only if the keeper decides so (Q12). They report on the real files:
- this-week.md: week window, items in the week, at most three `front` marks, no item older than the window, `today` length and ASCII, no `LHnnn` or `P-nnnn` codes in sentences;
- learned.md: every path exists and is released, and no item predates its piece's latest notice or revision;
- sections.md: summaries and short-title coverage;
- corrections.md and releases.md: a reconciliation report against the parsed notices and `status: released` pieces;
- observations.md: a coverage report.

The daily R-front review can then cite the lint result and confine itself to claims. That process change waits for the keeper (Q8).

**T6. Move editorial text out of code (output change only where stale).**
- Move the knowledge-map intros and order into investigation headers, or derive them.
- Replace the hard-coded PHP cadence with the log's own dates and a lapse rule like This week's (P6).
- Rename or retitle `/feeds/watch.xml` only by changing its title, never its URL.

**T7. Decouple the lineage catalogue (no output change).**
- Move `header.js`, `pageUrl`, `pieceInfo` and `inShortOf` to a neutral module imported by both `site/lib` and `scripts/lineage`.
- Document `site/sections.md` as an input of `overview.mjs`. Ceasing to read it would change the knowledge map's labels and summaries, an output change.
- Make lineage `check.py` write its results to an ignored path.

**T8. CI hygiene (no output change; affects operations, so it needs the keeper's go-ahead).**
- Run the lineage checks and collector self-tests on push to main, reporting and non-blocking at first.
- Fix the Python 3.13 test.
- Decide the budget policy (Q6).

**Out of scope for tidying, and waiting for the keeper:** indexing and robots directives, third-party copies' rendering, the Reviewed badge's meaning, a reviewed state for records, and any new "developing understanding" view (§6.4).

## 10. Acceptance criteria for the tidying phase

1. **URLs.** The route inventory after each step is a superset of [routes.csv](routes.csv) at `ab3514a`, with every route present. Feed URLs and entry ids are unchanged.
2. **Behaviour.**
   - For every step marked "no output change", the fixed-clock build at `LIGHTHOUSE_NOW=2026-12-11T20:31:38Z` is byte-identical to the baseline after normalising the footer's commit hash and build date.
   - For every step marked "output change", the diff is listed in the commit message and limited to the pages named in that step.
3. **Tests.**
   - `npm test` passes, with the new contract tests and lints running against the real repository.
   - `front-browser.mjs` passes. No test rewrites a tracked file.
   - The schedule tests pass on Python 3.12 (CI) and 3.13.
4. **Single sources.**
   - `grep` finds one module defining the publication predicates (at most the two named in T2) and one investigation-membership function.
   - `schedule.js` and `check.py` no longer each hold the proposal-status regex.
   - No investigation id appears in `site/lib`.
5. **No content change.** No file under articles/, essays/, studies/, investigations/, schedule/ (CSV and prompts), notes/ (other than this folder), AGENTS.md, runner.md or roles.md changes, except moving `site/for-driver.md` to notes/ if accepted.
6. **Warnings.** The build produces no new warning class. The 176 unresolved-link warnings are unchanged in count, or reduced only by the keeper's decision on third-party copies.
7. **Operations undisturbed.** The scheduled roles, `check.py` output and the deploy workflow behave as before. Any CI change is reporting-only unless the keeper decides otherwise.

## 11. Open questions for the keeper

1. **Indexing.** Should working material (notes/, study checkpoints, data, the draft) carry `noindex`, and should the site publish a robots.txt that keeps crawlers to findings, essays, investigations and study pages? This changes no URL.
2. **Third-party copies.** `studies/*/data/**/*.md` includes 511 snapshots of an external list and several other projects' README and CONTRIBUTING files. Should they be:
   - (a) left as pages but labelled "retained copy of <source>'s document, as read on <date>" with `noindex`;
   - (b) served as raw files, not pages (this removes 561 HTML URLs, against the URL requirement); or
   - (c) left as they are?
3. **Membership direction.** Should an investigation's `pieces:` list, or each piece's `investigation:` field, decide where a piece belongs? Today one essay sits in both senses at once.
4. **Release default.** Should a piece with no `status:` be treated as a draft (fail-closed)? Today it is treated as released and badged Reviewed.
5. **What "Reviewed" means.** Should the badge require a linked review note or a colophon, and say something else for short forms that link none? Should study records get a reviewed state?
6. **Front-page budget.** The page is at 1,528 words and 6,745 px against 1,250 and 6,200. Raise the budget, trim the page, or treat the budget as advisory?
7. **observations.md.** Derive it, maintain it, or retitle it so it no longer claims "every reading so far"?
8. **Editor and reviewer scope.** Once lints cover the mechanical rules, may the daily front-page review drop those checks and focus on claims, sources and keeper-reserved boundaries?
9. **corrections.md and releases.md.** Should their lists be generated from the pieces, with hand-written one-line summaries only?
10. **Knowledge map.** Give lineage curation an owner and a schedule row, or retire the curated annotation layer and keep only the derived catalogue?
11. **PHP watch.** Has the PHP log ended? If so, should the watch strip and lede on `/watch/` and the "(Mondays and Thursdays)" line in the Now box on `/this-week/` be retired, given the developing-story page keeps the thread?
12. **CI.** Which checks should block deploy, and should the lineage and collector checks run on every push to main?
13. **Source links.** Should "From <path> in the repository" links pin the build's commit, so that a cited page's provenance does not drift?
14. **Developing understanding.** Which material, if any, should a future "what we are working on" view aggregate? Should such a view be treated as a new summary that needs a research-safety assessment and a reader-and-inference review before it ships (§6.4)?
