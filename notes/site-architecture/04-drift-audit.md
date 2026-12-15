title: Site architecture, phase 4: drift audit
kind: working note (audit)
date: 2026-12-15
authors: the driving session of 15 December 2026 (Claude Code), with five fresh Claude Code subagents as page-by-page readers
status: complete; all findings fixed or verified, with a fresh re-audit and a verification of it (see "What was done")

# Site architecture, phase 4: drift audit

**In short.** On 15 December 2026 we read every reader-facing surface of the built site against the records it summarises. That meant the front page, This week, the four investigations with their study pages and pieces, and the reference pages. We also ran mechanical checks over all 68 study pages. Five fresh readers found 61 disagreements, and the checks found 16 study pages whose "latest read" lags the schedule. Seven of the 61 could mislead a reader about a finding or its standing. The causes fall into a few classes:

- **Most of the drift (about 25 findings):** hand-written retellings of a record's state, mostly in programme.md and investigation pages. They grow by appending a sentence and are never rewritten when the record moves.
- **The next largest class (about 12):** the site computing the same fact two ways, or from a narrower source than the record.
- **About 8:** release and review state held as free prose in record headers, which no build or check can compare with releases.md.

Copying more carefully would not stop any of this. Fewer copies would, plus a build that can see when a remaining copy has fallen behind its source. Four of the 61 findings came from the keeper commit made two hours before the audit, which shows how quickly the hand-copy class recurs.

## How it was done

- **Mechanical checks.** [drift-audit/audit.py](drift-audit/audit.py) runs over the built site (site/_site, built from HEAD on 15 December 2026, 17:48 UTC), schedule/due.csv and the hand-written surfaces. Its output is [drift-audit/audit.out](drift-audit/audit.out). Replay it with `cd site && npm run build && cd .. && python3 -I notes/site-architecture/drift-audit/audit.py`. It compares:
  - each study page's "Latest read" with the newest completed observation in the schedule;
  - version numbers named beside a study on hand-written surfaces with the record's current version;
  - the learned block's headlines with the pieces' titles;
  - the study-page badge with releases.md.
- **Page-by-page reading.** Five fresh agents, each with the same [brief](drift-audit/brief.md), read one cluster as a reader sees it, using [pagetext.py](drift-audit/pagetext.py). Each traced every candidate to its primary record and judged it before reporting. The clusters:
  - [front surfaces](drift-audit/front.md) (6 findings);
  - [where software updates go](drift-audit/su.md) (15);
  - [what AI activity costs the shared internet](drift-audit/cost.md) (9);
  - [when a model finds the bug](drift-audit/mfb.md) (14);
  - [physical authority and the reference pages](drift-audit/ref.md) (17).
- **Rules the readers applied.** Fresh wording at the same certainty is not drift. Dated history that was true when written is not drift. The readers were read-only and had no network access.
- **Corrections to the mechanical checks.** Five of the six "older version named" flags are dated history in programme.md and not drift. The sixth (LH047 at 0.3, record at 0.6) is real. The six learned-block headlines are fresh wording at the same certainty, so the block's rule holds.
- **Limits.**
  - One reading per cluster, by one vendor's model. The readers' agreement with each other is not independent confirmation.
  - The 52 study pages outside a reader's cluster were checked only mechanically.
  - Notes, proposals and retained data were out of scope, being working records rather than reader surfaces.
  - The readers' severity ratings are judgements, not measurements.
- **Cost.** The five readers came to $18.45 at list rates by `harbour/usage.py` (Opus 5.5; 340 calls). The driving session's own share is in its run line.

## What misleads a reader (7 findings, 5 distinct problems)

1. **Investigations with reviewed accounts labelled "Provisional: no reviewed current account yet"** (D-front-1, D-mfb-1, D-ref-1). This affects "When a model finds the bug", whose In short opens "Our reviewed interim record", and "Physical authority".
   - *Cause:* `site/lib/investigation-now.js:53-58` counts as current only a released piece named in a `current:` header, so a record released without a piece never counts.
2. **Every study page badged "Provisional"**, which the glossary defines as not yet reviewed, including released records (D-ref-2; audit.out, study-badge).
   - *Cause:* the badge is hard-coded at `site/_includes/index-study.njk:7`.
3. **The synthesis's short form still sets the two thirty-library counts against each other** (D-su-1). The full form corrected this on 3 December.
   - *Cause:* the short form is a separate hand copy that nothing checks against the full form's notices.
4. **programme.md calls LH037 unreviewed and still reading**, then calls it reviewed and closed later in the same bullet (D-su-2).
   - *Cause:* the bullet is append-only.
5. **The model-found-bugs In short repeats the 21 November comparison without LH064's count of 84 flaws stepped that day** (D-mfb-2). The reader review R-0292 found that omission material in the record, and the record was fixed.
   - *Cause:* the investigation's In short was carried forward by hand from the earlier wording.

The others are confusing (about 40) or cosmetic (about 14). The full list, with surfaces, authority, cause and a fix for each, is in the five cluster files.

## Causes, most frequent first

| Cause | Findings | Where | What would stop it |
|---|---|---|---|
| **A. Append-only hand retellings of record state** | about 25: D-su-2, 3, 4, 6, 8, 9, 10, 13, 14; D-cost-1 to 5; D-mfb-2, 3, 10, 11; D-ref-4, 6 to 10 | programme.md "Where the studies stand", investigation bodies and In shorts, "Beside it" lines | Fewer copies (below, 1 and 4), plus a "written from" stamp on each remaining summary that the build compares with its source (below, 3) |
| **B. One fact, two derivations, or derived from too narrow a source** | about 12: D-front-1, 3, 4; D-su-5, 11, 12; D-cost-6; D-mfb-1, 7; D-ref-1, 2, 12; audit.out's 16 study pages | `repo.js:598` checkpoint files against `investigation-now.js:16` `readsOf`; the `current:` header; the hard-coded badge; the brief standing in as the study's In short; git dates for logs; current titles on past releases | One derivation per fact, used by every surface (below, 2) |
| **C. Release and review state as free prose** | about 8: D-front-5, 6; D-ref-3, 11; D-cost-7, 8; D-mfb-8, 13 | Record headers in four formats (YAML, `key: value`, bold Markdown, prose); releases.md notes added by hand; Next sections never closed | `status:` and `reviewed:` lines in one header form, read by the build and set by the publish row (PR 69, step 1) |
| **D. Released pieces' own copies not carried forward** | 5: D-su-1; D-mfb-4, 5, 6; D-cost-9 | Short forms, essays citing records, relative references ("the record below") | Short form stamped with its full form's version, and a check (below, 3) |
| **E. Membership kept by hand** | 4: D-su-7; D-mfb-9, 12; D-ref-17 | Investigation header lists against the studies the body cites | Check membership against the body's study links (below, 3) |
| **F. Operational descriptions not revisited** | 4: D-ref-13 to 16 | About, glossary, /working/, incidents list | Name these pages in the change checklist for AGENTS.md and runner.md, and derive the incidents list like the notices above it |
| **G. Daily editorial timing** | 2: D-front-2; D-su-15 | This week and the Live line move only at the Editor's evening visit, so a midday build is a day behind; the story's `ended:` | Accepted as designed for This week (the Now box beside it is derived and current); the story needs an `outcome:` line |
| **H. Unreviewed editorial labels** | 1: D-mfb-14 | site/sections.md labels ("a model exploited") | Label lines checked by the front-page review |

## Recommendations

In order of effect for effort. Each is sized for the implementation step that follows the PR 69 decisions.

1. **Subtract the largest hand copy.**
   - programme.md's "Where the studies stand" duplicates the investigation pages, is append-only, has no coverage rule and is dated a month before its contents (D-cost-5, D-ref-8, D-ref-10, D-mfb-11). Replace it with a link to the investigation pages, whose headers already derive what is running and what is latest.
   - Keep programme.md for what only it holds: answered questions as dated history, and the choice of what comes next.
   - This one change removes about a third of class A.
2. **One derivation per fact.** These are small code changes with tests:
   - "Latest read" from `readsOf` on study pages and the studies index (`index-study.njk:9`, `entry-study.njk:2`);
   - a study's standing from its record's `status:` and `reviewed:` lines, not a hard-coded badge;
   - an investigation's standing from its current record or piece, whichever is released;
   - a study without a record shows its brief's question, labelled as the plan, not as an In short;
   - a log's date from its last entry;
   - past releases named by their title at release.
3. **"Written from" stamps, checked by content-check.**
   - Each remaining hand summary names the version it was written from, so the build can say when its source has moved on. The summaries are: an investigation's In short, a programme answer, a learned item, a This week item, and a short form against its full form.
   - Possible forms are a header field such as `current: studies/LH036/LH036.md 0.4`, or a link with the version in its text.
   - content-check then lists each summary whose source has a newer version, or a notice dated after the stamp. Two other checks belong here: each investigation's cited studies against its membership list, and any surface naming a cancelled schedule row or a decided proposal as pending.
   - This changes the question for the Editor and Research from "find what is stale" to "update what the build lists", which is the automation the keeper asked about.
4. **Machine-readable record state** (PR 69, step 1).
   - One header form, with `status: released` and `reviewed: <version> by R-…`, migrated only from what records and releases.md already say.
   - The publish row sets them; the build and releases.md derive from them.
   - This settles class C and feeds recommendation 2.
5. **Close the Next section at release.** The release step marks a record's Next items done or moves them (D-cost-8, D-mfb-13, D-ref-5). This is one line in notes/writing.md and in the publish row's task text.
6. **Proposal status from proposals.md.** A surface that mentions a proposal renders its status from the `Status:` line, or content-check flags prose that calls an agreed proposal "waiting" (D-su-4, D-ref-6).

Recommendations 1, 2 and 4 are subtractions or single-source changes in the spirit of the content-architecture proposal. Recommendation 3 is the one new mechanism. It is deterministic, so it belongs to conventional software rather than to an agent's routine.

## What this means for the PR 69 decisions

The audit supports the proposal's projection rule and its step 1 (`status:` and `reviewed:` in records): classes B and C, about a third of all findings, need exactly that.

It does not support adding surfaces before subtracting. The proposed story files and derived change log are new hand-written or derived surfaces. They should follow recommendations 1 and 3, so that every new summary is born with a "written from" stamp the build can check.

The proposal's clearance check (`clears:` digests) and the stamp in recommendation 3 are the same idea at two grains, and could share one implementation.

## What was done

On the evening of 15 December 2026, after the keeper agreed the recommendations, the session fixed the 61 findings, ran a fresh re-audit, fixed what it found, and had a third agent verify each re-audit finding against the rebuilt site. Commits 256eeed to 72be9c4 on branch claude/affectionate-einstein-otb5xj.

**The fixes, by cause.**

- **Release and review state as free prose (class C).** Every record (61) now has the Harbour header with `reviewed: X.Y (notes)` and `status: released YYYY-MM-DD` or `status: not released`; 26 records were converted to that header form. notes/writing.md gives the release rule: a record is released on the day a done schedule row first puts a reviewed version of it on its investigation page as an answer. /releases/ lists such records from the header, so releases.md needs a hand note only for what a header can't show. Applying the rule set 20 records' release dates from their rows.
- **One fact computed two ways (class B).** One badge definition for study standing (model.js statusOf, "reviewed" only when the reviewed version is the current one); a latest read covered by a reviewed record says so rather than showing a live badge; the strongest label wins for a piece's latest change (Correction over Later evidence over Revised) on every surface, the home kickers included; short forms show their full form's notices; study dates count every committed file under the study; story and card dates come from the story's own end or newest entry; the footer marks an uncommitted build.
- **Hand retellings (class A).** programme.md's Answered entries were rewritten against their records, each naming its record's version, with later decisions as dated lines; investigation pages, the front page, This week, about, glossary, corrections and observations were corrected against their sources; dated checkpoints were left as history.
- **Released pieces.** Four pieces needed a dated notice: three released at version 1.1 after R-0301 to R-0303, and the robots piece after R-0304 to R-0306, whose reviews also corrected one denominator in LH047 (version 0.7) and added that only robots.txt breaches fell. Its post hoc comparisons are to be tested under [issue #70](https://github.com/jkershaw/lighthouse/issues/70).

**What now stops it recurring.** `node site/content-check.mjs` (which reports and never blocks) checks that every record header has `version`, `date`, `reviewed` and `status`; that a version named beside a record link in programme.md, README, about, This week, learned or an investigation page is not older than the record's (dated history skipped); that every programme Answered entry names a version; that an investigation links only studies in its `studies:` list; that corrections.md links every incident directory; that learned.md items are rechecked after a later notice (`checked:`); and that a released record's In short does not call it unreleased; and that no two review notes share an R-number (two sessions on 15 December both used R-0299 and R-0300, and this session's six were renumbered R-0301 to R-0306 before merging). The drift-audit script (drift-audit/audit.py) adds the built-site comparisons. notes/writing.md says hand summaries are rewritten, not appended, and that the step completing a review or release updates the header and closes the record's Next. The email redaction no longer rewrites code (reserved example domains, service no-reply addresses and escape letters are left alone), which twice corrupted five study scripts this round.

**The re-audit.** Five fresh readers on Opus 5.5 read the rebuilt site at c7e2a6a ([rerun/](drift-audit/rerun/)) and found 50 disagreements, 4 of them misleading, all from 2 problems that two readers each found: programme.md's hand-copied answers for LH007 and LH005 kept readings their records had withdrawn. Most of the rest were the same classes at lower rates, plus a few the first fixes introduced (a release list that missed short-form notices, a card date). The fixes followed the same pattern, with the programme-version check as the new guard.

**Verification.** A third fresh agent checked each of the 50 against the rebuilt site and its sources without reading any account of the fixes ([verification.md](drift-audit/rerun/verification.md)): 45 resolved, 5 partly, none unresolved, and 5 new disagreements; all 10 were then fixed, as its resolution section lists. After that, content-check and audit.py report nothing, the schedule check reports 0 problems, and the site tests pass apart from 3 that need full git history (they pass in CI, which clones it).

**What remains.** Content-check sees only versions written beside a record link, a header field, or an "In short"; a hand retelling that changes a figure without naming a version is still caught only by reading. That is the case for recommendation 3's "written from" stamp, which was not built: the version-beside-link convention covers the summaries that exist, and a stamp field would add a routine step for every writer. A later audit can say whether the gap shows.

**Spend.** Subagents since 18:15 UTC (the re-audit readers, the text and code fixers, four reviews and the recheck chain, the verification): 21 agents, $57.99 at list rates by harbour/usage.py; the driving session $21.48 over the same span (output estimated from characters, as usage.py labels it). The first audit's readers, $18.45, are in its own run line.
