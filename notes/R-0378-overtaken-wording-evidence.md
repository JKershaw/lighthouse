title: Evidence review of the 31 December 2026 wording patch to three released articles
kind: review
date: 2026-12-31
reviewer: a fresh Claude Code review subagent, Opus 5.6 as its harness reports it, not independently checked; dispatched by the driving session of the Research run of 31 December 2026
reviewed: the uncommitted changes to articles/rules-for-robots.md (to version 1.2), articles/what-ai-agents-earn.md (to 1.1) and articles/what-we-can-see.md (to 1.3)
verdict: one small must-fix, in a colophon; no figure needs to change

# R-0378: three articles brought into line with their own later evidence

**In short.** Every figure and claim in the changed sentences matches the retained data. One colophon miscounts its own change: it says two sentences were changed where three were. Nothing else in the articles, their short forms or their figures contradicts the new text, though one older notice now describes a passage that has been rewritten.

## What was checked

The counts were rebuilt offline from the row-level tables by [a script](../studies/LH047/review/r0378-recount.py), with [its output](../studies/LH047/review/r0378-recount.out).

- **GH Archive.** Pushes, new branches and deletions are all absent from 90 of the 272 panel files: 26 of 176 to 14 October and 64 of 96 from 15 October. They are also absent from 82 of the 160 files of the chosen whole days and 79 of the 116 read in December. "Many of the 2026 files we later read lacked whole kinds of event" holds. "Sets out to record" fits the archive's kept page, which calls itself "a project to record the public GitHub timeline".
- **The week of 16 to 22 November.** 1,649 requests judged; 2 broke robots.txt for our own name; 53 broke some rule. The 53 was rebuilt from the separate rule columns as well as read from the overall one. "Under rules fixed before any of that week's requests was judged" matches the record: rules on 9 November, the week named on 17 November. How "unknown" was counted was settled later, which doesn't affect these three figures.
- **The overlapping cases.** The ledger has five units with both sides. A13, the largest spender ($6,714, no income), is nested in A12, the seven companies ($33,648, $96). No other pair among the five overlaps: A11 is nested too, but in a group that isn't one of the five.
- **The rest of the three articles, the short forms, alt text, captions and the figures' own text.** No remaining sentence says the archive holds every event, and the short form already says it "should log" a change. No short form mentions the planned week. The earnings chart already labels "the biggest spender of those seven".
- **Style and disclosure.** The new sentences are plain, at the right certainty, and have no internal codes or em or en dashes. Everything they say is already in released notices, the same articles or public records. No safety concern.

## Must be fixed

1. **articles/what-we-can-see.md, colophon.** Passage: "Version 1.3, 31 December 2026: two sentences on GH Archive brought into line". Evidence: the diff changes three: "sets out to record", "should land", and, under "Why the numbers will not add", "the event should be archived". Proposed: "three sentences on GH Archive brought into line".

## Optional

1. **articles/rules-for-robots.md, notice of 15 December.** It opens "Near the end we say we'd check one later week", but the end now gives the result. A bracket like the one added to the GH Archive notice would help: "(On 31 December 2026 we replaced that plan with its result.)"
2. **articles/rules-for-robots.md, "What changed".** The sentence before the patched one says one-off commands and reviewers' reads "don't yet go through" the shared tool. It was written for 19 November and now sits undated in a version of 31 December. If it isn't confirmed as still true, date it: "When we published this, one-off commands and reviewers' reads didn't yet go through it."
3. **articles/what-we-can-see.md, last section.** The proposed record-by-record check "can be answered now". With pushes missing from many files, a change absent from the archive may be the archive's loss. A clause could say so: "though a gap in one record's own files would look like a miss". This isn't a contradiction.
4. **articles/short/what-ai-agents-earn.md.** It counts five cases without saying that two overlap. It could add "(two of them overlap)" after "five cases, from four sources".
5. **investigations/software-updates.md** describes the survey article as version 1.2; its account of that version is still right, but 1.3 is now current.

## Not checked

- The week's full replay from the original logs: it needs a commit (e74c302) that this shallow clone doesn't hold, and history wasn't fetched. The recount starts from the judged table, so it tests the counting, not each verdict.
- GH Archive's files themselves, which weren't kept; the recount starts from the per-file counts.
- The news pages behind the ledger. No web page was opened.
- Whether one-off reads now go through the shared tool (optional item 2).
- The figures were read as text, not rendered: the patch doesn't change them.

Reviewer and writer run on the same family of models, so agreement is a check, not independent confirmation.

## Resolution, by the driving session

The must-fix is applied. Optional items 1, 2, 4 and 5 are taken; item 2 by dating the sentence to 19 November, since whether it still holds wasn't checked. Item 3 isn't taken: it would add a new caveat to a passage this patch doesn't touch. (It was then taken as a clause after the reader review raised it too: see [R-0379](R-0379-overtaken-wording-reader.md).)
