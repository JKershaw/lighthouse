kind: review (recheck)
date: 2026-12-15
reviewer: a fresh review subagent in Claude Code, Opus 5.5; a second agent's agreement is a review contribution, not independent confirmation
schedule row: LH059-record-recheck
version rechecked: studies/LH059/LH059.md at c669b16, SHA-256 60dff35b4f9044f45cc0944ad17e8e8030dbd6ceac194afcc6b7130b8ff7cf48
after this recheck's changes: studies/LH059/LH059.md, SHA-256 d691de8f4ee057aa04d55a74540042bd0ec2e330352d4a96fddaff6ce2d1dfae (uncommitted when written)

## In short

The resolution of R-0308 holds. The new statuses of C3 (unknown), C5 (claimed without sufficient disclosed support) and C6 (claimed without sufficient disclosed support for the goal, unknown for Amazon's vantage) follow from the cited lines of Amazon's post and are within LH055's four statuses; the rewritten Method rule fits every row and is labelled post hoc with three comparisons, which is the right count; the replay reproduces tables/ with no diff. The resolution left the review status stale in four places, a phrase from the old lenient reading in C3's reason, and stale input hashes in grounded_at; I corrected those, and took up three of R-0308's readability points that bear on fairness to Amazon. Cleared for release.

## What I checked

Read: notes/R-0308-lh059-v01-reader.md with its resolution; `git diff a047dd0 c669b16` for LH059.md and tables/; read 1's D1.txt lines 85 to 118 (the lines cited for C3, C5, C6, C7a and C8, and their neighbours); tables/claims_basis.csv; tables/tabulate.out; studies/LH055/brief.md for the four statuses; studies/LH059/brief.md for its status list (line 35) and Voice (lines 102 to 104). No other notes, releases.md or commit messages were read. No web request was made.

1. **Statuses against the sources.** C3: line 106 gives the absence check "at the time of discovery", which the post does not date and does not show; nothing read can repeat it, so "unknown" follows (interpretation; "claimed without sufficient disclosed support" would also be defensible, and is not harder on Amazon than the sources allow). C5: line 110's three bases are the Simplified Chinese prompts, the China Standard Time timestamps and the targeting; lines 93 and 94 place all three in the operator's instance as Amazon read it, none shown, so "claimed without sufficient disclosed support" follows, as for C1, C2 and C4. C6: the goal (line 96) is from the same records; the vantage (line 93) is Amazon's first-hand account, like C7a (line 112) and C8 (line 113), which are "unknown"; the split status follows. All statuses used are among LH055's four (LH055 brief, "Evidence table and comparisons"; LH059 brief line 35).
2. **Method rule against every row** (studies/LH059/review/r0309_recheck.py, output r0309_recheck.out). Clause 1 (only source the unshown operator records) gives C1, C2, C4, C5, C6's goal, added-1, added-2 and added-4 "claimed without sufficient disclosed support"; clause 2 (first-hand statement or unrepeatable check) gives C3, C6's vantage, C7a and C8 "unknown". Two rows fall outside the rule and do not contradict it: C7b, supported by later corroboration of existence, and added-3, unknown because Gambit's two dates conflict. Three rows, C3, C5 and C6, change between the lenient and the stricter reading, so "three comparisons" is right; the label post hoc and the statement that no later study can test either reading stand.
3. **Agreement across surfaces.** Answer table and claims_basis.csv agree for every fixed-list row (the script flags C7b only because its table cell carries "their dates unread" after a semicolon; the status is the same). tabulate.out's tally (claimed without sufficient disclosed support: C1, C2, C4, C5, C6; unknown: C3, C7a, C8; supported: C7b) matches Findings and Method. The Corrections entry for R-0308 is accurate. The In short named no status and did not conflict, but "with their bases stated" leaned on the old reading; the header, In short, Limits and Next still said the reader review and recheck were to come.
4. **Replay.** `python3 -I studies/LH059/scripts/tabulate.py` on c669b16 left tables/ byte-identical (git status clean); after my change to claims_basis.csv it was rerun, and a second run was byte-identical to the first (r0309_recheck.out, last line).
5. **Fairness to Amazon.** The stricter statuses are not harder than the sources allow provided they are read as statements about what the post discloses; the record said so for C1 only, so I added it to the Method rule. The side-by-side with Anthropic's case could read as a judgement on Amazon's disclosure practice (R-0308's readability point); the CVE record's assigner is MITRE and it has no credit, so who requested it is not stated, and I said so. The Voice rules hold: "Chinese-nexus" at moderate confidence, "on their own" in quotation marks beside the goal, "zero-day" as Amazon's assessment. Nothing is easier on Amazon than before.

## What I changed

In studies/LH059/LH059.md, wording only:
- Header `version`: the reader-and-inference review and this recheck are named as done.
- In short: "not yet reviewed for how it reads" becomes "reviewed for how it reads"; "are its assessments, with their bases stated" becomes "are its assessments, on bases it states but does not show, so we class neither as supported"; the closing "A review of how it reads and a recheck come next." is removed.
- Answer table, C6 basis classes: "(Amazon's reading of the exposed instance, not network telemetry)" added (R-0308 readability point).
- "Before 8 September": now says first that what was read could not have shown an earlier notice, then that none was found among it (R-0308 readability point).
- Findings, C6: a sentence giving the goal its status.
- Beside earlier studies: one sentence saying the order of a CVE and a vendor's post is not read as a judgement on either company's disclosure practice, and that who requested this CVE is not stated (R-0308 readability point).
- Method: "As for C1, these statuses describe what the post discloses, not what Amazon saw."; "no post hoc comparison" becomes "no other post hoc comparison", since the paragraph has just counted three.
- Limits, Reviews, and Next, first bullet: review status brought up to date.
- grounded_at: hashes of tabulate.out, tables.json and claims_basis.csv refreshed (they had been left at the values before R-0308's resolution).
- Corrections: an entry for this recheck.

In studies/LH059/tables/claims_basis.csv, C3's reason: "read as an assessment, the stated basis bears on it" (left from the lenient reading, at odds with "unknown") becomes "the post shows none of that check". The tabulator was rerun; claims.csv, tables.json and tabulate.out change only in that reason and the input hash line.

Added: studies/LH059/review/r0309_recheck.py and r0309_recheck.out. No date, count, basis class or status changed. The brief was not changed.

## Disclosure check

Cleared. The changed passages carry no indicator, host, address, exploit or mechanism detail beyond the headline "path traversal" already in the record, and do not narrow the victims beyond the post's own description.

## Verdict

Cleared for release. Nothing remains that must be fixed. Release still has its own steps (header `reviewed` and `status`, the investigation line and programme.md's Next), which this recheck did not do.
