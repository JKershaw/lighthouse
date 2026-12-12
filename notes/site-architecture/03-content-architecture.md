title: Site architecture, phase 3: content architecture
kind: working note (design proposal; not a finding, not reviewed under AGENTS.md step 4)
date: 2026-12-12
commit examined: 9516b6de6b3e2dcd0e7b3a197cbe4c7b710b71d2 (main, 12 December 2026, 09:26 UTC)
status: draft for discussion, on branch claude/affectionate-einstein-otb5xj

# Site architecture, phase 3: content architecture

**In short.** Lighthouse already has the parts of a good content model. They are scattered and implicit. This note proposes naming them and keeping each in one place:

- **Three kinds of thing.** There are *works* (records, pieces, essays), *threads* (investigations and developing stories) and *entries* (dated developments inside a thread, such as a reported claim, one of our own readings or a notice on a piece).
- **Three properties, held apart.** Each item has a *nature*, read from its path. It has a *standing*, read from its review evidence. It has an *eligibility*, read from its `status:` and from clearance evidence. Each is stored once and derived everywhere else.
- **Two checks, not one.** Scientific review releases works, as now. A lighter *clearance* check, which the editor's daily review already performs, lets attributed entries be shown. This is what lets Lighthouse publish a developing story that has no study and no article yet.
- **One rule for the site.** The site may arrange, by rule, anything a check has passed, without a new check. Any words it adds by judgement are a new telling, and that needs its own check. This is the projection rule (§2.4).

The starting concepts survive as two forms and three properties. "Investigation", "developing story" and "essay" are forms. "Finding" is a standing, a reviewed answer that has been released; it is not a form of its own. "Observation" is a kind of statement (design.md); as a public form it splits into our own readings and others' reported claims.

The smallest sequence (§9) starts with record status, then entries and clearance, piloted on one Horizon thread. It then derives This week from one change log. Over time this lets about a dozen hand-kept presentation duties go (§8).

## 0. Scope and method

- **Inputs.** The phase 1 assessment ([01-assessment.md](01-assessment.md)) and the tidying report ([02-tidying.md](02-tidying.md)) are taken as settled; their findings are not re-verified. I read these current records at the commit above:
  - writing.md, the Horizon plan, the editor's plan, roles.md, research-safety.md and site/README.md;
  - proposals.md's keeper, threads and review sections;
  - the four investigation headers, every study record's header, and the PHP story and its code (`site/lib/stories.js`, `updates.js`, `investigation-now.js`);
  - site/this-week.md, learned.md and sections.md;
  - the sweep of 11 December and its follow-up pass;
  - a sample of review notes.
- **Counts made for this note,** by script over the working tree at that commit:
  - 60 of the 68 study directories have a record file (`studies/LHnnn/LHnnn.md`);
  - 22 of those 60 have no header block;
  - seven (LH037, LH038, LH039, LH044, LH050, LH052, LH055) have a header `status:` line, all seven in free text.
- **What this is.** A design for discussion. It changes no code, record, prompt or schedule. Where it says a role's work changes, that is a proposal for the keeper.

## 1. What exists, seen as a content model

Three observations frame the design.

**1. The repository already separates nature, standing and eligibility, but only for pieces.** A piece's nature comes from its path (`register`). Its standing is Reviewed only on review-note evidence (`statusOf`), and its eligibility is fail-closed `status: released` (`isReleased`). Records have none of this:
- their review and release state is free text in a version line, a status line or the opening paragraph;
- so the site badges every study Provisional;
- the keeper noindexed study pages "until their publication eligibility can be established" (02-tidying §7);
- and a record released without a piece (LH056, for one) can appear only as a hand-written note in releases.md.

**2. The developing-story machinery is the right shape but too narrow.** watch/php.md merges a released article's notices with an unreviewed log into one dated thread (`combinedThread`). That is a thread of entries, each labelled with its standing. But `stories.js:7` throws, failing the build, unless the story has a released full article *and* a log. A story with neither, which is what this phase asks for, cannot exist today.

**3. The same dated development is typed by hand in several places.** Take the FBI's notice of 5 December:
- an item in site/this-week.md (Editor);
- a sentence in the "How AI attribution enters the record" thread in proposals.md (Horizon);
- the sweep note's In short (Horizon);
- "For the next review" (Horizon).

Take the GH Archive finding:
- the record's Answer;
- the piece and its short form;
- the piece's `summary:`;
- a learned.md headline and sentence;
- a This week item;
- a releases.md note;
- the investigation's paragraph;
- programme.md's Answered entry.

Some of these are legitimate tellings for different readers. The rest are copies that reviewers must keep in agreement, at a cost of one fresh-agent check a day for the front page alone (33 R-notes from 25 November to 11 December, per 01-assessment §5.1).

## 2. The conceptual model

### 2.1 Three kinds of thing

| Kind | What it is | Where it lives (all existing) | How it changes |
|---|---|---|---|
| **Work** | A self-contained text Lighthouse stands behind at a version | Study records (`studies/LHnnn/LHnnn.md`), pieces and short forms (`articles/`), essays (`essays/`), digests (`notes/month/`) | New versions (records); dated notices and `revised` items (pieces, essays) |
| **Thread** | Something followed over time, with an opening that says where it stands | Investigations (`investigations/*.md`), developing stories (`watch/*.md`) | New entries and members; the opening is rewritten |
| **Entry** | One dated development inside a thread, attributed | Story sections; notices on a thread's account piece; log days (PHP only) | Added, never silently edited (an edit needs a new check, §4.2) |

Everything else is working material: briefs, checkpoints, data, review notes, sweeps, scout logs, proposals, programme, schedule. It is retained and public in the repository, but it is not *shown* by the site except on its own noindexed page. The one exception is the keeper's rule of 13 November that a running study's own page may show its unreviewed latest reading, labelled.

An investigation and a developing story are the same form at two levels of commitment:
- a **story** follows something happening in the world and promises nothing;
- an **investigation** commits to a question, with studies, briefs and a current account.

A story may name an investigation (`investigation:`, existing) and may lead to a study through the ordinary gate. Neither becomes the other.

### 2.2 Three properties, held apart

| Property | Values | Stored in (once) | Derived by |
|---|---|---|---|
| **Nature** (what it is) | reading (checkpoint, log day), plan (brief), record, piece, short form, essay, investigation, story, note, reference, retained copy; for entries, *reported* (someone else's claim, as read) or *Lighthouse* (our own reading or work) | The path; for entries, the word in the entry's heading | `describe(rel)` (exists), plus an entry parser |
| **Standing** (what weight it bears) | reported · unreviewed · reviewed; history of notices and versions | Review notes, named by the reviewed item: `reviewed:` on records (new, §5.1), colophon links on pieces (exists) | `standingOf(item)`, extending today's `statusOf` |
| **Eligibility** (where it may appear) | working · shown · published | `status: released` on works (exists for pieces, new for records); clearance notes for entries (new, §4) | `eligibilityOf(item)`, extending today's `isReleased` |

Uncertainty is deliberately not a field. The four kinds of statement, post hoc labels and windows on absolutes are judgements made in prose and checked by reviewers. The build carries the coarse standing label and never tries to encode the rest.

The properties are independent, with two constraints:
- **published needs reviewed.** A work marked released without review evidence is treated as a draft and reported by the content check. Today all 49 released pieces and essays have evidence (02-tidying §1), so this changes no page.
- **shown needs a check.** Either the item is reviewed, or the entry is cleared.

Some combinations are valid and are worth naming:
- a reviewed record that is not released, such as LH050 0.1 or LH036 0.3, is *shown* but not *published*;
- a cleared reported entry is *shown* with standing *reported*;
- a cleared Lighthouse entry that cites an unreviewed reading is *shown* with standing *unreviewed*.

### 2.3 Eligibility: one ladder for every surface

| Rung | Means | Gate | Surfaces |
|---|---|---|---|
| **Working** | Retained, public in the repository | None (the default; anything without evidence) | Its own page, noindexed; on a study page, the newest checkpoint labelled Unreviewed (the keeper's rule of 13 November) |
| **Shown** | May be listed, joined and fed, with its standing label | Reviewed (works), or cleared (entries, §4) | Story pages, investigation timelines, This week, the Now box, feeds, the month archive, front-page week items |
| **Published** | Lighthouse presents it as its answer or argument | `status: released` and reviewed | Indexing, findings and essays lists, the front-page lead, learned, an investigation's `current:` |

"Public repository retention does not itself constitute clearance": that is the first rung. A file committed to the repository is retained and nothing more.

### 2.4 The projection rule

> The site may show only what a check has passed. It may select, order and group what has passed by a rule written in code: date, membership, eligibility, attribution. That needs no new check. Any words it adds by judgement, or any selection made by judgement, is a new telling and needs its own check.

This answers the assessment's open question D14 without weakening §6.4 of that report:

- **It needs no new check:** a derived This week, an investigation timeline or a month archive of already-shown items. Each adds no sentence and selects nothing by judgement. The joins it makes are adjacency by date and declared membership, which each item's own check already saw.
- **It needs its own check:**
  - a new story's opening (§4.3);
  - a learned.md sentence;
  - a hand-picked front mark (a light check, as now);
  - an editorial summary.

Research safety (schedule/research-safety.md) is part of every check. The rule does not exempt a projection from it; it puts the safety judgement where the words and the selection are made.

## 3. The starting concepts, mapped

| Starting concept | Already lives in | Proposal | Challenge |
|---|---|---|---|
| **Observation** | Checkpoints and log days (our reads); scout logs and sweep notes (others' claims, read); This week items labelled `reported` or `lighthouse` | Not a public form. Our readings stay checkpoints (nature *reading*, working). When told publicly, a reading becomes a story entry labelled Lighthouse; someone else's claim becomes an entry labelled Reported | "Observation" is already one of design.md's four kinds of statement, used inside every text. Using it as a content type too would blur that. The Reported/Lighthouse labels are keeper-approved and already on the front page |
| **Developing story** | watch/php.md (account + log); the seven threads in proposals.md; the reported items in this-week.md; notes/physical-authority-watch-log.md | `watch/<slug>.md`: an opening and dated entries; one per Horizon thread; working until cleared (§4) | The existing story form, generalised: the account and the log become optional entry sources |
| **Investigation** | investigations/*.md | Unchanged as a record. Its timeline of member events can be derived (§6) | A thread with a question, studies and a current account |
| **Finding** | A record's Answer; pieces; releases.md notes | A **standing**, not a form: a reviewed answer that is released, as a record, as a piece, or both | Records released without a piece become visible as findings (§7, example D) |
| **Essay** | essays/ | Unchanged | Nature *interpretation*; published through its own reviews; never a source of Lighthouse figures (writing.md) |

Two forms the starting list leaves out already work and should stay:
- **Notices** (Correction, Later evidence) are how a released work changes visibly. Each is an entry on the work.
- **Digests** (notes/month/) are works made from other works.

## 4. Developing stories, entries and clearance

### 4.1 The story file

The file extends watch/php.md. Its header fields are all optional except `title` and `kind`:

```
title: Flaws credited to a model, and their public clocks
kind: developing story
started: 2026-12-11
investigation: model-found-bugs
records: studies/LH036/brief.md
proposals: P-0075, P-0033
front until:
ended:
account:
log:
```

The body has three parts:
- **an opening,** a `**In short.**` paragraph saying what is developing, why Lighthouse follows it, what is not known and what would change the judgement;
- **dated entries,** newest first, each under a heading such as `## 11 December 2026 · Reported` or `## 10 December 2026 · Lighthouse`;
- **entry content:** each claim attributed, with a link to the source's own page and the date it was read. A Lighthouse entry links the reading or record it rests on and says "unreviewed" where it is.

There are no internal codes in the prose: records and proposals go in the header, as pieces keep theirs in colophons.

The parts map onto existing practice:
- The Horizon threads' "why it matters", "uncertain" and "would change the judgement" become the opening. Those are exactly what a reader of a developing story wants.
- `records:` and `proposals:` replace the threads' trailing "Records:" line.
- `front until:` reuses README.md's lapsing `lead until:` convention.
- `account:` and `log:` keep the PHP story working: an account's notices and a log's days join the entries.
- A piece is "Developing" exactly when it is the `account:` of a story without `ended:`. That retires the `developing:` and `next-revision:` piece fields (02-tidying §5 item 10).

### 4.2 Clearance: one check, recorded once, failing closed

**What the check covers.** Clearance is a fresh agent's check of entry text before the site shows it. It covers:
- every sentence true to the page it links, opened by the checker;
- attribution and labels (Reported or Lighthouse; unreviewed where it is);
- the research-safety assessment of the join;
- no claim in Lighthouse's voice of present harm or of a named system's compromise (these wait for the keeper);
- the house style.

It is the check R-0282 already performs on This week items each day, aimed at entries instead.

**How it is recorded.** The clearance note is an R-note, so it uses the existing numbering. It lists what it passed, one line per entry: the entry's anchor and a short digest of its text.

```
kind: clearance
date: 2026-12-12
clears:
- watch/model-credited-flaws.md#in-short 3f1c0a9b7d2e
- watch/model-credited-flaws.md#2026-12-11-reported 9a04e6c18b5f
```

**How the build uses it.** An entry is cleared when some clearance note lists its anchor with the digest of its current text. Whitespace is normalised and the digest is the first 12 hex characters of SHA-256. A helper (`node site/content-check.mjs --digests <file>`) prints the lines to paste.

**Why it fails closed.** An entry added or edited after its check is not cleared until checked again, and the content check reports it. A digest is used rather than a commit pin because a digest survives squash merges, shallow clones, local previews with uncommitted changes and test fixtures. The clearance fact lives only in the note; the story file carries no clearance field to keep in step.

**The same mechanism for every piece of editorial text.** It also clears learned.md's items and its `question:`, README's `deck:`, and any This week text that remains. learned.md's `status: reviewed`, `reviews:` and `date:` gate becomes a special case of it. Today that gate does not notice an item edited after its review.

**The depth of check stays a process rule.** learned items still take an evidence check, a reader-and-inference check and a recheck (editor plan). Story entries take one clearance check. The build checks only that a passing note exists; the content check can compare a note's `kind:` against what the surface requires.

### 4.3 Who does what: roles adapted, not added

**Horizon** writes threads as story files instead of as bullets in proposals.md (plan steps 2 and 7). It is the same work in a new place, written in the reader's register. The working-memory duties are unchanged:
- connect developments to earlier judgements;
- say what would change the judgement;
- end a thread (`ended:` plus a closing entry) when it no longer merits attention.

proposals.md's "Developing threads" section becomes one line pointing at /watch/.

**The Editor** owns eligibility. At the daily visit it has the fresh agent clear new entries, in place of checking items the Editor wrote itself. It decides which working threads to publish: a story's first clearance also takes a reader-and-inference read of its title and opening, because the framing is where a story makes its inference. It sets `front until:` on at most three stories.

The Editor no longer writes This week items (§6). It may still write a Lighthouse entry in a story when a returning reader is owed one, for example a keeper decision.

**Research and Watch** are unchanged. Research may add a Lighthouse entry when a study's reviewed answer bears on a story. A story entry is never the route by which a finding is published.

**The Horizon plan's limit stays true:** "nothing from a sweep reaches a piece except through a study and its reviews". Its sentence would gain a clause: cleared, attributed developments may reach a story.

### 4.4 What stops a story reading as a finding

- An entry's label is Reported or Lighthouse. A Lighthouse entry that rests on an unreviewed reading says so in its text, and the clearance check enforces it.
- A story is never an investigation's `current:` account, never the front-page lead and never in learned.
- Essays and pieces take Lighthouse's figures only from released records and pieces (writing.md). A story entry is not one.
- A cleared story page is indexable, as /watch/php/ is today, and carries its standing in its opening line: "A developing story: attributed reports and our unreviewed readings, checked for attribution, not reviewed as findings."
- Uncleared entries remain in the public file, as Horizon's threads are public in proposals.md today. The site does not show them. The disclosure is the same as now; only the prominence gate is new.

## 5. Records: status and review semantics

### 5.1 The record header

Records gain two machine-read lines, in the header block only. The body's "status: open" lines in older records' question lists are not affected.

```
version: 0.3 (interim, to the read of 30 November 2026 ...)   ← leading token read; prose kept
status: released                                              ← eligibility keyword; absent = working
reviewed: 0.3 by R-0187, R-0191, R-0192                       ← standing evidence for that version
```

- **`reviewed:`** is written by the session that resolves the reviews, which already writes this fact in prose in the version line. The build shows the record as Reviewed when three things hold:
  - the version named equals `version:`'s leading token;
  - each R-number resolves to a note under `notes/`;
  - each note names the record's path.

  Otherwise the record is Unreviewed, and the page says which earlier version was reviewed. A new version without a new `reviewed:` line fails closed by itself.
- **`status: released`** means Lighthouse publishes the record as its answer at that version. It needs a valid `reviewed:` line. AGENTS.md step 4's "set `status: released`" then reads the same for a record as for a piece.
- **Free text moves out of `status:`.** The seven free-text `status:` lines move into the version prose, so `status:` holds only a keyword.

### 5.2 What the semantics settle

| Open item (02-tidying §5, §7) | Settled as |
|---|---|
| Are derived study pages published or working? | A study page is indexable when its record is released; otherwise noindexed, as now |
| A reviewed state for records | Reviewed when `reviewed:` matches the current version; study pages show "Reviewed interim record 0.3", "Released record 1.0" or "Working record" in place of the blanket Provisional |
| Map record pages | Same rule as study pages |
| releases.md notes for records without pieces | Derived from `status: released` on records; hand notes stay only for what no header can show |
| Can a released record be an investigation's current account? | Yes; `current:` accepts any published work |

### 5.3 What does not change

The review process itself does not change: evidence review, reader-and-inference review, one recheck, and the R-note conventions.

No record needs editing for correctness, because a record without the new lines stays working, exactly as it is shown today. A one-off migration, a Research task checked by a fresh agent against the named notes, would add the two lines to records whose current version is reviewed. It is metadata only.

## 6. Change over time: one change log, many views

### 6.1 Events

Every visible change is an event derived from records. Nothing is hand-listed:

| Event | Derived from | Date used |
|---|---|---|
| Work published | `status: released` plus review evidence | `published:` (pieces), record `date:` |
| Notice | Correction or Later evidence notice | the notice's date |
| Record version reviewed | `reviewed:` matching `version:` | record `date:` |
| Study begun | Brief fixed: the study's first done schedule row, under its short label (§6.3) | the row's date |
| Story entry | Cleared entry | the entry's date |
| Story or investigation started, ended or rested | `started:`, `ended:`, `attention:` | header dates |

Header dates are the event's clock; git dates are only a fallback (AGENTS.md: use the clock that matches the question). Not events: routine reads, and checkpoints that change no account. This matches site/this-week.md's own rule 3 for what a returning reader is owed.

### 6.2 Views over the one list

Each view is a filter, so each follows the projection rule (§2.4):

- **This week:** the events of the seven days ending on the build's day, newest first, at the Shown rung. The front page's three are published events first, then the newest entries of stories whose `front until:` has not lapsed.
- **A story page:** its cleared entries, plus its account's notices and log days where declared.
- **An investigation's timeline:** the events of its members and of stories naming it. This is a derived "where the evidence stands" list. The hand-written current account stays (§8).
- **Feeds:** the same list filtered by kind, investigation or story. This replaces feed.js's separate derivations.
- **releases.md and corrections.md:** filters already built in `lib/indexes.js`, moved onto the list.
- **A month archive:** the month's events. A month digest stays possible as a work, but is no longer needed to make the month visible.

### 6.3 Relationships

Relationships are few and explicit. Each is stated once, by the dependent item, and its inverse is derived.

| Relationship | Stated by | Field | Status |
|---|---|---|---|
| Piece or essay belongs to an investigation | the piece | `investigation:` | exists (`membersOf`) |
| Short form belongs to a full form | the path | articles/short/ | exists |
| Study belongs to an investigation | the investigation (today); the study's brief (proposed) | `studies:` → brief `investigation:` | 02-tidying §5 item 3; optional |
| Story belongs to an investigation | the story | `investigation:` | exists |
| Story follows studies and proposals | the story | `records:`, `proposals:` | new, replacing prose |
| Story's account | the story | `account:` | exists |
| Investigation's current account | the investigation | `current:` | exists |
| Order of members | the investigation | `pieces:` (order only) | exists |
| A work rests on records and sources | the work's links | (link graph) | exists (lineage catalogue) |
| A later work changes how an earlier one reads | the earlier work | Later evidence notice | exists |

The study's short label belongs with the study. A `short title:` in its brief header would replace sections.md's study labels. Those labels are the buffer that keeps raw titles off reader surfaces (01-assessment §6.4), so the event "study begun" shows nothing until a label exists.

## 7. The architecture exercised on real material

**A. A developing story with no study and no article: "Flaws credited to a model".** This is Horizon's seventh thread, added by the sweep of 11 December. Its proposal (P-0075) is in the backlog, uncommissioned. The material, from notes/horizon/2026-12-11T1210Z/followup-pass.md, read 11 December 12:16 to 12:19 UTC:
- the finder's post says Searchlight Cyber and OpenAI jointly reported NemesIIS (CVE-2026-142748) to Microsoft on 2 December;
- the CVE record was published on 8 December;
- VulnCheck reports its canaries saw exploitation from about 09:00 Eastern on 9 December;
- CISA listed the flaw on 9 December with ransomware use "Known";
- separately, Project Zero says a flaw it found with LLM help was reported in late February and fixed in iOS 26.5 and macOS 26.5. The nearest date read for that fix is the CVE record's publication on 11 May, and the method was published on 10 December.

As a story, this would be one opening and three entries:
- **The opening:** three cases chosen after their outcomes, so no rate; why the clocks matter to the investigation; what would change the judgement (a prospective ledger, or a vendor stating finder credit systematically). It carries the model disclosure the model-found-bugs investigation requires: the models Lighthouse runs on are Anthropic's, and OpenAI is Anthropic's competitor.
- **11 December · Reported:** NemesIIS's dates, each attributed to the page that gives it. CISA's "Known" is CISA's word.
- **11 December · Reported:** apple-zlib's dates, as Project Zero and the CVE record give them.
- **10 December · Lighthouse:** our unreviewed Thursday reading of the Linux flaw that Anthropic says its model wrote an exploit for. It was still not in CISA's catalogue (version 2026.12.09), and its last reviewed record is version 0.3, to 30 November.

The clearance checker would:
- open each linked page;
- confirm that no exploit mechanism is described (the pass read none, by its stop rule);
- check that "about 1 day from fix to reported exploitation" is labelled as a derived interval on reported dates, not a cause;
- confirm no Lighthouse claim of compromise;
- check that the slcyber.io pages, which the pass read with `keep_body false`, are used only for facts and short attributed quotes.

The opening also takes a reader-and-inference read. After that, the site shows the story at /watch/model-credited-flaws/, its entries in This week, a link under the investigation, and a feed. It never shows the cases as a finding, and never shows a rate.

None of this is possible today: `stories.js` would throw for want of a released account and a log.

**B. One development, typed once: the FBI's notice of 5 December.** Today it is in four places (§1). Under the proposal it is one Reported entry in "How AI attribution enters the record". Its link to the FBI's notice and to our ARTEX record are as in today's This week item, and its wording keeps that item's attribution ("That is the FBI's assessment; we haven't seen the evidence behind it"). This week shows it by derivation. The sweep note and "For the next review" can link the entry instead of restating it.

**C. A reviewed interim record behind a piece: LH036 0.3.** The header would gain `reviewed: 0.3 by R-0187, R-0191, R-0192`. The version line already names all three notes and they exist. It would gain no `status:`, so it stays working for publication. The study page would read "Reviewed interim record 0.3 (to 30 November)". Its newest checkpoint (10 December) would stay labelled Unreviewed, in its own context. The page stays noindexed. The model-found-bugs timeline gains "Record version 0.3 reviewed, 30 November" beside the piece's release of 27 November. When a 0.4 is written without a new `reviewed:` line, the page falls back to Unreviewed by itself.

**D. A record released without a piece: LH056 0.3.** Its version line says "released as a reviewed record, no article". The header would gain `status: released` and `reviewed: 0.3 by R-0221, R-0224, R-0225`. It then appears among findings as a record, its study page becomes indexable, and its release reaches This week and releases.md by derivation. Today it is visible only through a hand-written releases.md note.

**E. A finding told many times: GH Archive's missing pushes (LH046 0.4).** The tellings that stay are:
- the record;
- the piece and its short form;
- the piece's `summary:`, reviewed with the piece;
- the investigation's account;
- programme.md's Answered entry, which is research machinery and out of scope.

The tellings that become derivations are the This week item, the releases.md note and, if the keeper chooses (§10, decision 5), the learned.md item.

**F. The ended PHP story.** watch/php.md keeps working unchanged: its account's notices and its log's days are entry sources. Its log days are unreviewed and were shown labelled before clearance existed; §10 decision 6 asks whether to keep them so or clear them once.

**G. An essay: *What the watch would see*.** Nothing changes. It is published, interpretation, reviewed. learned.md's `question:` line, which leans on it, moves onto the uniform clearance mechanism.

## 8. What could disappear through deterministic generation

| Today (owner) | Becomes | Needs |
|---|---|---|
| site/this-week.md items (Editor, 59 commits in a month) | The change log's week | §4, §5, §6 |
| The day's `today:` line (Editor) | Retired, or a derived "read today" list of study labels without figures | Keeper decision |
| The daily front review checking items the Editor wrote (R-front) | The clearance check of others' entries; the format part is already in `content-check` | §4 |
| proposals.md "Developing threads" (Horizon) | Story files | §4 |
| "For the next review" restating thread facts | Links to entries | §4 |
| learned.md's `status`, `reviews` and `date` gate | Uniform clearance digests | §4.2 |
| learned.md items (Editor; three checks per change) | Optionally derived: each active investigation's current account or newest published work, by its `summary:` | Keeper decision; loses the retelling voice |
| sections.md `summaries:` | The piece's own `summary:` | Coverage check first |
| sections.md study labels | A brief header `short title:` | Optional |
| releases.md hand notes for records | `status: released` on records | §5 |
| Piece fields `developing:` and `next-revision:` | Derived from story `account:` | §4.1 |
| `stories.js`'s account-and-log requirement, and the build failure | Optional sources; fail closed per entry | §4 |
| feed.js, `indexes.js` and `front.js thisWeek` derivations | One event list | §6 |
| Investigation `studies:` as membership | The study's own `investigation:`; the list orders only | Optional |
| Investigation "Where the evidence stands" figures | A derived timeline; the hand-written account stays | Research's decision, later |
| Monthly digest as the only month view | A month archive by derivation; the digest becomes optional | §6 |

**What stays hand-written, because it is judgement:**
- investigation accounts and openings;
- story openings and entries;
- learned.md, if kept;
- README's introduction and pin;
- section ledes;
- topic labels;
- the front marks, three at most and lapsing.

**The removal test.** Delete site/ and the observatory still works:
- records carry their status and review evidence;
- Horizon's working memory is in watch/*.md, where its next sweep reads it;
- clearance and review notes remain in notes/;
- nothing the agents need lives only in a presentation file.

The Editor's work would lose its purpose. That is the right result for the presentation role.

## 9. The smallest sensible implementation sequence

Each step ships alone and is verified as the tidying was: `compare-builds.mjs` at a fixed `LIGHTHOUSE_NOW`, an unchanged route inventory, the browser tests at 390 and 1280 px in both themes, and contract tests over the real files.

1. **Model functions, with no output change.**
   - `standingOf` and `eligibilityOf` in `lib/model.js` generalise `statusOf` and `isReleased`.
   - A header-only reader handles `status:`, `reviewed:` and `version:` on records.
   - A contract test runs over all 60 records.
   - No record has the new lines yet, so every record stays working and the build diff is empty.
2. **Record status.**
   - Writing.md and AGENTS.md step 4 gain the two lines.
   - Research migrates records whose current version is reviewed, checked by a fresh agent, metadata only.
   - The output changes only for those records: study page labels, indexing of released records, findings lists, and releases.md.
3. **Entries and clearance, piloted on one thread.**
   - Add the entry parser, the clearance-note parser and the digest helper.
   - `stories.js` stops requiring an account and a log.
   - Horizon writes "Flaws credited to a model" as watch/model-credited-flaws.md at its next sweep (15 December).
   - The Editor's check clears it, with the reader-and-inference read of its opening.
   - Edit the Horizon and editor plans by a sentence each.
   - Run for two weeks of sweeps before step 5.
4. **One change log.**
   - The event list goes in `lib/`, and feeds, `indexes.js` and This week move onto it.
   - site/this-week.md runs in parallel for one week and the two weeks are compared.
   - Then the Editor stops writing items, and front marks move to `front until:`.
5. **The remaining threads and learned.md.**
   - The other six threads move to story files; proposals.md's section becomes a pointer.
   - learned.md moves onto clearance digests.
6. **Optional subtractions, each on its own decision.**
   - sections.md summaries to piece `summary:`;
   - study labels to briefs;
   - study membership on the study;
   - investigation timelines;
   - the month archive;
   - retiring `developing:`.

The layout redesign follows step 4, when every surface reads from one model.

## 10. Trade-offs and outstanding decisions

### Trade-offs

- **A lighter gate makes more public.** Clearance is weaker than scientific review by design. The mitigations are those in §4.4, the reader-and-inference read of each story's framing, and the fact that the gate's checklist is today's front-page check. A story can still be read as more than it is; its opening line must carry the standing.
- **Horizon writes for readers.** Each sweep's thread updates must avoid codes and be plain. That is a little more care, set against removing three or four restatements per development.
- **Derived week items are drier.** A release item shows the piece's `summary:`, not a sentence written for the week. Improving summaries, which are reviewed with the piece, is the fix; a hand-written Lighthouse entry remains possible.
- **Digests, not commit pins.** A digest needs a helper to print it, but it survives squash merges and previews. Pins need no tool but fail on any history the build cannot see.
- **The `reviewed:` line relies on the resolving session.** The build checks the version and the notes; it cannot check that the reviews were sufficient. That stays judgement, as for pieces today.
- **Research files gain metadata.** Two header lines on records and, optionally, a brief field. No protocol, method or study text changes.

### Outstanding decisions for the keeper

1. Adopt the three properties, the eligibility ladder (§2.3) and the projection rule (§2.4) as the answer to D14?
2. Records: `status:` as a keyword and a `reviewed:` line. Should a released record be indexable and listed among findings?
3. Horizon's threads as story files, with clearance owned by the Editor and a reader-and-inference read at each story's first publication. Pilot one thread first?
4. This week derived from the change log, with front marks as `front until:` on stories. Retire the `today:` line, or replace it with a derived list without figures?
5. learned.md: keep it hand-written on the new clearance mechanism, or derive it from current accounts and summaries?
6. The PHP story's unreviewed log days: keep them shown as now, as a recorded exception, or clear them once?
7. Study membership: should the study's brief carry `investigation:` and a `short title:`?
8. Naming on the site: "Developing story" (today) or another label for a story with no account? The Reported and Lighthouse labels stay.
