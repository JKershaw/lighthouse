# The Lighthouse site

Eleventy builds the website from this repository's Markdown. Every Markdown file outside harbour/, site/, .claude/ and .github/ becomes a page at a path mirroring its own, so a new file appears on the next build and an existing address never moves. notes/site-architecture/ holds the assessment of 11 December 2026 and the tidying that followed it; this file says how the site works now.

## Build, test and serve

Needs Node 18 or later and Python 3.10 or later on `PATH` as `python3` (the schedule is classified by the same standard-library model as `schedule/check.py`).

```
cd site
npm ci
npm test                    # unit and template tests, against test/fixtures/repo
npm run build               # writes site/_site; prebuild refreshes the knowledge map
npm run serve               # rebuilds on change, at http://localhost:8080
npm run check:content       # this-week.md, learned.md, notices and investigation headers: reported, never blocking
```

`LIGHTHOUSE_NOW=2026-11-19T00:07:00Z npm run build` builds the site as it would look at that instant; a build at a fixed clock is byte-for-byte repeatable. `node test/compare-builds.mjs <before> <after> [--show <file>]` lists the files two builds add, remove and change, ignoring commit hashes and fingerprints. The browser tests (`test/*-browser.mjs`, and `test/measure.mjs` for the front page's size) run after a build; set PLAYWRIGHT_MODULE to a Playwright module and CHROMIUM_PATH to a browser when using preinstalled ones. They write screenshots to the ignored test/screenshots/latest/; the other folders there are retained evidence from earlier acceptance rounds.

## Where things are decided

Templates display; the rules live in `lib/`, one place each.

- **Publication** (`lib/repo.js` pieceInfo, `lib/model.js` isReleased). A piece (articles/, articles/short/) or essay (essays/) is released only when its header says `status: released`; anything else, a missing status included, is a draft and appears in no list, feed or front page. Other header fields: `published` (else the byline's date, else the commit that added the file), `summary`, `investigation`, `revised` (items `YYYY-MM-DD: sentence`), and the optional `developing: true` and `next-revision:`.
- **Reviewed** (`lib/model.js` statusOf). The Reviewed badge needs evidence: a review note (notes/R-*.md) that the piece links, or that names it by its path or the draft path it was reviewed under. A released piece without one shows no badge. Studies are Provisional; a study's newest checkpoint is Live for seven days.
- **Notices** (`lib/updates.js` datedNotices, `lib/html.js` markNotices). A quoted paragraph opening `**Correction, <date>.**` or `**Later evidence, <date>.**` is a notice with its own anchor, even when two share a quote. Notices feed the piece's revision history, the notices feed and corrections.md.
- **Membership** (`lib/repo.js` membersOf). A piece's or essay's own `investigation:` header puts it in an investigation; a short form follows its full form. The investigation's `pieces:` list only orders its members; members it does not list follow by date, and a listed page that does not name the investigation is left out with a warning. Studies belong through the investigation's `studies:` list.
- **Reads** (`lib/investigation-now.js` readsOf). A read is completed observation work in the schedule (a done row of kind `observe`). Investigation cards, the "On watch" line and observations.md all count reads this way.
- **Indexing** (`lib/repo.js` indexable). Released pieces, short forms and essays, investigations, developing stories, the front page and the reference documents (about, charter, design, glossary, corrections, releases, observations, data-and-replay, sources) may be indexed, as may the section fronts and the knowledge map's overview. Every other page (notes, study files, retained data, drafts, programme, proposals, the operating manual, schedule documents, the study pages and the studies index, the knowledge map's record pages, and the notes, schedule and working-files pages) carries `noindex`: public, but not published. Pages under studies/*/data/ say above their title that they are retained evidence, not a Lighthouse publication.
- **Provenance** (`lib/repo.js` sourceUrl). A page's "From <path> in the repository" link points at the commit that last changed the file; links to other repository files point at the build's commit.

## The editorial inputs

- **README.md**: the front page's introduction (its first paragraph) and an optional pinned lead (`lead:`, `lead until: YYYY-MM-DD`, `deck:`).
- **site/learned.md**: "What we've learned so far", shown only when `status: reviewed` (its header comment says how it changes).
- **site/this-week.md**: dated items and the day's line. The week is the seven days ending on the build's day; items outside it are not shown, and with none inside it the block is hidden. The editor marks at most three items `front`.
- **site/sections.md**: section ledes, optional leads, short listing summaries and topic labels, and short labels for studies.
- **Investigation headers** (investigations/*.md): title, question, attention, current account, studies and the order of pieces. The front cards, investigation pages and the knowledge map's question cards all read them.
- **Story declarations** (watch/*.md): `kind: developing story`, `account:`, `log:`, optional `investigation:`, and `ended: YYYY-MM-DD` once the watch's reads stop. The PHP story ended on 30 November 2026 and stays as history.

## Generated reference pages

corrections.md, releases.md and observations.md keep their authored text; the build places a generated part before each one's first section heading (`lib/indexes.js`, `_includes/generated-*.njk`). corrections.md lists every notice on a released piece, short form or essay, and the header revisions, from the pieces; its incidents are written by hand. releases.md opens with a publication record from the pieces' headers and notices, above release notes written by hand only for what a header cannot show. observations.md lists every study with its recorded reads and newest checkpoint, above the hand-kept table it replaced.

## The front page

In order: the tagline and introduction; the charter's question from site/learned.md; the lead (the newest released finding or essay, by publication or correction, or README.md's pin until its date); "What we've learned so far"; This week's three; the investigations, each with where it stands (a released current account with its own status, else the newest piece or essay, linked); and Explore. Everything is chosen by rule at build time from released material and the editor's few marks. The full week and the watch's working material (the Now box) are at /this-week/; the working files at /working/.

**Front-page rules (the keeper, 18 November 2026).** A front page that reads as a publication, not a dashboard. Check any change against these; changing the layout or adding a section is a keeper decision.
- One picture, for the lead. No thumbnails, unless a piece has one drawn to work small.
- Headlines in ink serif with a quiet underline; links-blue is for links in running text.
- At most one label per item (Reported, Lighthouse, Live, a status), and one quiet line of topic and date.
- Thin rules and space, not boxes; no box inside a box.
- Plain words a newcomer can follow: no internal codes, and no name without a gloss.
- Everything on it is decided by rule at build time; a person's marks are few, named in files and lapse or are reviewed.

The page budget (site/budgets.json) is advisory (the keeper, 12 December 2026): `npm test` and `node test/measure.mjs --check` print the measurements and pass, and the figures are not raised to fit the present page.

## Pages, feeds and stories

Section fronts are at /watch/, /articles/, /essays/ and /map/; study pages at /studies/<id>/, led by the study's plain "In short" and its newest checkpoint; investigation pages open with where the investigation stands, its studies and its pieces in order. /schedule/ shows the readiness model's view of schedule/due.csv and schedule/runs.csv; an invalid queue shows its diagnostics and no executable work.

/follow/ lists the feeds: all content, findings, essays, reviewed notices, one per investigation (its members and their short forms) and one per developing story (reviewed notices and unreviewed daily logs, each labelled). Every entry carries a kind and RFC 3339 dates; a date with no time is encoded at midnight UTC without claiming an event time.

Side notes are written inline as `A public trace.^[The qualification, with a [source](sources.md).]`; they open in the margin at 1450 px and wider, by tap or keyboard on phones, and stay visible without JavaScript and in print. They are demonstrated in the draft articles/drafts/reading-one-trace.md and have not been used in released prose.

The revision history at a piece's end combines its notices with its `revised` items, newest first; same-day items keep their source order. Under the byline the piece shows Draft, Developing, Revised or Released.

The knowledge map (/map/knowledge-lineage/) is a catalogue refreshed at each build from the checked-out commit: investigations, studies, released findings and essays, and the references between them. Its question cards come from the investigation headers. The November pilot's curated summaries and trails are kept in notes/knowledge-lineage/ with the retained snapshot; the live record pages show each record's own summary.

## Publishing

.github/workflows/site.yml runs the schedule tests, the collectors' offline self-tests and the site's tests, then builds and deploys to GitHub Pages on every push to main; a failure keeps the last good site live. The page budget, the editorial file check and the knowledge map and link checks are reported, not blocking. .github/workflows/knowledge-lineage.yml runs on pull requests, at the root and under /lighthouse/, with the link check and the knowledge-map and readiness browser tests. Any static host can serve site/_site; below a domain's root, build with PATH_PREFIX set to that path.

Pages give absolute dates ("next read 19 November"), never "today", so a page stays true on a day nothing is pushed.

## Home screen and offline reading

The manifest lets a browser offer installation; there is no prompt or tracking. The build writes manifest.webmanifest and sw.js after the pages. The worker saves the front page, the section fronts, the offline fallback, CSS, scripts and local fonts, and pages as they are opened. HTML goes to the network first; a saved copy is used only when the network fails. Stylesheets and scripts are linked with a content fingerprint (`?v=`, the `versioned` filter), so a page always gets the styles it was built with; link any new asset through the filter.

Source Serif 4 and Source Sans 3 are served locally. The font files were retrieved on 27 October 2026 through [Google Fonts' CSS endpoint](https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap) and converted from TTF to WOFF2 with fontTools; their SIL Open Font Licenses are in assets/fonts/ ([Source Serif 4](assets/fonts/source-serif-4-LICENSE.md), [Source Sans 3](assets/fonts/source-sans-3-LICENSE.md)). Reading needs no third-party stylesheets, fonts or scripts.
