# R-0304: recheck of what resolved the two reviews of the robots piece's later-evidence notice

**In short.** A fresh agent read once what the driving session wrote to resolve the evidence review (R-0302) and the reader-and-inference review (R-0303) of the notice of 15 December 2026 on "The web's rules for robots are mostly requests", with the record, investigation page and programme lines that changed with it. Every figure in the changed passages reproduces from the retained scripts and the re-audit's tables, and every must-fix and material problem was resolved as the resolutions say. One new sentence overstated: "only robots.txt breaches fell", when breaches of usage preferences also fell, from 5 to 0; it now says the fall is in robots.txt breaches, not in breaches overall. The new post hoc comparison did not say what would test it; the notice, record, page and programme now say no planned study does. Cleared, with those changes.

Rechecker: a fresh Claude Code subagent on Opus 5.5 (claude-opus-5-5, as the harness reports it), dispatched by the driving session of 15 December 2026 for this recheck alone. I had no part in writing the notice, the record, or either review or resolution. My agreement with figures that the two Opus 5.5 reviews also checked is a check, not independent confirmation. This is one reading, not a new review of the whole piece; my own changes below are listed here and not sent to another reader.

## What was read and re-run (15 December 2026)

- AGENTS.md, "Rules that matter" and "Evidence"; notes/writing.md, "Shared style and openings" and "Pieces and short forms".
- notes/R-0302-rules-for-robots-notice-evidence.md and notes/R-0303-rules-for-robots-notice-reader.md, whole, with their resolutions.
- `git diff 3141ad7~1 HEAD -- articles/rules-for-robots.md studies/LH047/LH047.md investigations/ai-cost-and-spread.md programme.md`, read in full and word by word.
- articles/rules-for-robots.md: the header, opening, the list of the 113 ("The rest of the 113"), "The faults, plainly", the paragraph that promises the later week, and the colophon, to read the notice as a newcomer would.
- studies/LH047/LH047.md: header, In short, W4, W5, Next and Corrections.
- studies/LH047/data/reaudit-2026-W47/summary.json (by_rule and overall counts) and requests-judged.csv (the 150 identification unknowns by practice and note). tables.md was not read separately; its figures are the ones summary.json and the CSV carry.
- proposals.md and schedule/due.csv, searched for any brief, row or proposal that would re-audit or test the comparison: none.
- Re-ran, offline, from the repository root:
  - `python3 -I notes/R-0302-rules-for-robots-notice-evidence/check.py`: exit 0, output identical to the committed check.out (`diff` empty).
  - `python3 -I studies/LH047/review/r0303/compare_audits.py`: exit 0, output identical to the committed compare_audits.out (`diff` empty).
- `node site/content-check.mjs` after my changes: "nothing to report".

Nothing was fetched from the internet. The clone is shallow, so, like R-0302, I could not run the re-audit's replay.sh or confirm from history when the amendments were committed.

## Figures in the changed passages, against the retained outputs

| Passage says | Retained output | Holds? |
| --- | --- | --- |
| 1,649 requests counted | summary.json audited 1,649; check.out 969 pages, 372 logged robots.txt reads, 308 counted from code | Yes |
| 2 broke robots.txt for our name, 3 adding Anthropic's | R1 2, R2 3 | Yes |
| 53 broke some rule: 40 Crawl-delay (27 if robots.txt reads don't count), 11 walls, the 2 | overall_A 53; combinations R5 40, R6 11, R1 2; R5_excl_robots 27 | Yes |
| 11 walls are later-day returns, labelled as a description made after seeing them | all 11 rows in check.out are "a later day" | Yes, and labelled |
| 150 can't tell who they were, mostly fetch tool and curl | R8 unknown 150: 117 Horizon scouts (WebFetch or curl), 27 Microsoft watch notes, 4 PHP sweep, 1 LH058, 1 LH056 | Yes; the Horizon scouts alone are 117 |
| 15 can't tell what robots.txt allowed | R1 unknown 15 | Yes |
| No request through the shared tool broke robots.txt | R1 by gated_in_code: yes/does not comply 0; both breaches n/a (Horizon scouts) | Yes |
| 97 of the 113 broke robots.txt; 85 from one collector absent from the later week | 8 November R1 97; collector's log 85; LH041 rows in week 47: 0 | Yes |
| 12 of 1,190 against 2 of 1,649 (R-0302 M1) | without the collector's log 12 of 1,190 (1.01 per cent); 2 of 1,649 (0.12 per cent) | Yes |
| 3.2 per cent by all rules in both audits | 113 of 3,497 (3.2) and 53 of 1,649 (3.2) | Yes |
| Without the collector, 28 of 1,190 (2.4 per cent) | 28 of 1,190, 2.4 per cent | Yes |
| Crawl-delay page to page 2 to 27; walls 0 to 11 | R5 not counting robots.txt reads 2 and 27; R6 0 and 11 | Yes |
| Record W5: "one of four views it computed" | compare_audits.out prints four views of 8 November | Yes |

## The resolutions, point by point

- **R-0302 M1 (1,170 should be 1,190).** Resolved in the notice, the record's In short and W5, with a dated 0.7 Corrections entry. The page and programme name version 0.7.
- **R-0302 M2 (the post hoc 159, one tool blamed).** The reviewer's sentence on the 150 and the 15 is in the notice word for word. Holds against the CSV.
- **R-0302 M3 (the later week saw only logged requests).** In the notice, as two sentences. It reads correctly: the dashboard requests the piece opens with are among the 51 it says were found only in transcripts.
- **R-0302 optional points.** Taken as the resolution lists; each reads correctly against the piece ("we'd check" matches "We plan to check"; the 97 is the 113's robots.txt part, as the piece's own list adds up).
- **R-0303 material problem ("the fall" read as an overall improvement).** Resolved in the `revised:` line, the notice, the record's In short and W5, the page and programme.md, each labelled as a comparison made after both audits' figures were seen. One overstatement remained (below).
- **R-0303 readability.** "Counted" replaced "logged" on the page and in programme.md, but the `revised:` line and the record's In short still said "logged"; I made them agree (below). The decision not to shorten the notice and not to change the short form's Corrections line is the writer's and I leave it.

## What I found and changed

1. **"Only robots.txt breaches fell" was not exact.** compare_audits.out shows usage-preference breaches (R4, the 5 pages kept whole) falling from 5 on 8 November to 0 in week 47 (summary.json: R4 complies 15, not applicable 1,634). The point R-0303 raised, that breaches overall did not fall, stands. Changed:
   - Notice: "Only robots.txt breaches fell:" became "The fall is in robots.txt breaches, not in breaches overall:".
   - Record, In short and W5: the same change. W5's list of rule-by-rule changes adds "and usage-preference breaches (pages kept whole) from 5 to 0".
   - Investigation page: "; and only robots.txt breaches fell, since by all rules together" became ". The fall is in robots.txt breaches, not in breaches overall: by all rules together". I also split the sentence there, which had two colons.
   - Record Corrections, 0.7 entry: now says "the fall is in robots.txt breaches, not in breaches overall", and lists this recheck's changes.
2. **The notice's "mostly Crawl-delays and walls" read as describing both audits.** It describes only the later week's 53 (51 of them); 8 November's 28 without the collector are 12 robots.txt, 11 Crawl-delay and 5 usage preference. It is now its own sentence: "Most of the later week's 53 were Crawl-delays and walls, which the shared tool doesn't check." I added "(2.4 per cent)" after 28 of 1,190, so a newcomer needn't work it out beside 3.2.
3. **The new post hoc comparison named no test.** AGENTS.md ("Evidence") asks the round that puts a post hoc reading on a public surface to name the brief, amendment or issue that will test it, or say none can. Neither review raised it. No schedule row, brief or proposal re-audits the self-audit (R-0303 recommends resting it), and the two audits can't be re-measured. Changed:
   - Notice: "it isn't a measured effect of the shared tool, or a trend" now ends ", and no study we have planned would test these comparisons."
   - Record W5: "No brief, amendment or issue tests these comparisons: the two audits can't be re-measured, and a later re-audit is not commissioned (Next)."
   - Investigation page and programme.md: the post hoc label now reads "(a comparison made after both were seen, which no planned study tests)".
   If the driving session files an issue for a later re-audit, these lines should name it instead.
4. **"Logged" against "counted".** The `revised:` line and the record's In short said "1,649 logged requests", though 308 of them are robots.txt reads counted from code with no log line, and the notice, page and programme say "counted". Both now say "1,649 requests counted".

No figure changed. No em or en dashes in any added line (checked by script). British spelling.

## Agreement across surfaces

After these changes, the notice, the `revised:` line, the record (0.7 In short and W5), the investigation page and programme.md say the same thing at the same certainty. Robots.txt breaches fell from 97 to 2, mostly because what was audited changed. By all rules together the share was 3.2 per cent in both audits, a comparison made after both were seen, which nothing planned tests. None of them claims an effect of the shared tool or a trend.

One thing remains for the release step, not for wording: the record's header still reads `reviewed: 0.6 (R-0124, R-0125, R-0126)` while the notice cites version 0.7. When 0.7 is released, the header should name 0.7 and these reviews (R-0302, R-0303, R-0304).

## Verdict

Cleared, with the changes listed above. Nothing in the changed passages must still change before release.

## After the recheck, by the driving session (15 December 2026)

One change after this recheck, recorded here rather than sent to another reader: the passages that said no planned study tests the post hoc comparisons now name [issue #70](https://github.com/jkershaw/lighthouse/issues/70), filed the same evening to test them on a later week judged under fixed rules (the notice's last sentence, W5 and Next in the record, the investigation page and programme.md). No figure or reading changed.
