# R-0223: recheck of LH057 record 0.3 (GreyNoise's PHP2Shell tracker)

**In short.** A fresh reader read once what the driving session wrote into the LH057 record to resolve its evidence review (R-0219) and reader review (R-0222), and checked each changed passage against the retained files. Every changed sentence holds against the derived files and the review outputs, the post hoc readings are labelled with their comparisons, and the record says the same thing at the same certainty throughout. Six small wording changes were made, mostly to stale lines the resolutions missed; the record clears at 0.3 with them.

- **Rechecked:** studies/LH057/LH057.md, version 0.3, as committed in 55d17a1; the changes read are `git diff 2c08ee5 55d17a1 -- studies/LH057/LH057.md`.
- **Reader:** a Claude Code subagent on Claude Opus 5.5 (claude-opus-5-5), fresh to this study, 3 December 2026. One reading, not a chain; a second agent's agreement is a review contribution, not independent confirmation.
- **Read:** AGENTS.md; notes/R-0219-lh057-evidence.md and notes/R-0222-lh057-reader.md with their resolutions; the diff; the record 0.3 in full from the Answer to Corrections; studies/LH057/brief.md (scope rule and stop conditions); analysis/tables.md (sections and changes); review/r0219_output.txt (measure 1 by read, changes); review/r0222_output.txt (December section headings). The derived files were read through those two outputs and tables.md, which reproduce them, not opened afresh. Nothing was fetched; no calculation beyond checking ranges by eye in the record's own changes table.

## Changed passages and verdicts

1. **In short.** "a day with no entry is a zero in that list, not evidence that no attack succeeded" matches Limits and measure 2. "changed shape" and "were no longer found in the part of the page we read" are no broader than the files (every read cut at 4 MiB, fetchlog via r0219_output). Status sentence is true for 0.3. Holds.
2. **Version and figures-commit lines.** 2c08ee5 holds tabulate.py, tables.md and tabulation.json (`git show --stat 2c08ee5`); 670caca holds the derived files per R-0219. Holds.
3. **Answer, scope sentence.** "was not triggered" matches the brief's rule (brief line 11) and Limits. "whose third flaw the derived files do not hold" presumed two of the three were the tracker's two; the files hold only the count 3 (tables.md). Narrowed (change 1).
4. **Answer, 30 November section and post hoc reading.** Checked in r0222_output.txt: from the 2 December read a section of 2,250 events, six phase headings all dated 30 November, "Execution" from 10:45 UTC; the 30 November read at 14:14:39 UTC with "Last updated" 13:49:11 UTC (r0219_output) held 1,305 rows, last day 20 November. Headline 30 to 45 between 1 and 2 December reads. Labelled post hoc, reader review, one comparison, untestable now. One phrase was broader than the evidence: "as well as it fits nothing happening" sits awkwardly beside an observed section of activity on that day; the alternative the reading means is no success on GreyNoise's sensors that day (change 2). Note for any later piece: the "Execution" phase runs to 14:57 UTC, so part of it falls after the 30 November stamp and our read; "from 10:45 UTC" is accurate as written.
5. **Measure 1, post hoc reading.** Labelled post hoc with four comparisons; checked against the changes table: sessions +2,457 inside 1,601 to 4,680, attempts +2,441 inside 1,172 to 4,445, reconnaissance +16 below 33, addresses +1 below 2. "no brief or issue tests it" is true as far as read. Holds.
6. **Measure 5, scope.** "never found within the 4 MiB read at each read" carries its window. Holds.
7. **Corrections 0.2 and 0.3.** 0.2 said the scope sentence was narrowed "in Findings"; it is in the Answer (change 3). 0.3 named "the commit that added R-0219"; that is 61cf5fb (`git log 2c08ee5..55d17a1`) (change 4). Otherwise accurate; "the answer's reading of the days with no listed success is weaker" is fair.

**Consistency.** Two lines the resolutions did not touch contradicted the new version: Limits ended "This record is unreviewed", and Next said the queue held all three reviews (change 5). Limits also kept "whose third flaw is unknown to us", brought into line with change 1 (change 6). After these, In short, Answer, Limits, Next and Corrections agree: counts are GreyNoise's, no comparison made, the 1 December change unexplained, the no-row days zeros in a list only.

## Changes made to the record

1. Answer: "though a "Relevant CVEs" count of 3 appeared whose third flaw the derived files do not hold." to "though a "Relevant CVEs" count of 3 appeared, and the derived files do not hold which three flaws it counts."
2. Answer: "as well as it fits nothing happening;" to "as well as it fits no success on GreyNoise's sensors that day;"
3. Corrections 0.2: "the scope sentence in Findings," to "the scope sentence in the Answer,"
4. Corrections 0.3: "Version 0.2 is at the commit that added R-0219." to "Version 0.2 is at commit 61cf5fb. The recheck of these resolutions ([R-0223](...)) made small wording changes, listed in its note; no figure or conclusion changed."
5. Limits: "- This record is unreviewed." to "- This record has had its evidence review and its reader-and-inference review; the recheck of their resolutions comes next, and it is not released." Next: "The queue holds this record's evidence review, reader-and-inference review and recheck." to "The evidence and reader reviews are done and the recheck of their resolutions comes next; after it, the study rests, as the reader review recommended."
6. Limits: "a "Relevant CVEs" count of 3 appeared whose third flaw is unknown to us." to "a "Relevant CVEs" count of 3 appeared, and which flaws it counts is unknown to us."

The header, In short and Limits still say the recheck comes next; the driving session updates them when it records this note. No figure changed.

**Disclosure.** The combined disclosure check (schedule/research-safety.md) raises no concern: the changed passages add only GreyNoise's aggregate counts, phase headings and dates; no address, payload, command, indicator or reconstruction pointer is in the record or this note.

## Verdict

**Cleared** for version 0.3 with the six changes listed above.
