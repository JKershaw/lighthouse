# R-0222: LH057 reader review, stage one

Reader: a Claude Code subagent on Claude Opus 5.5 (claude-opus-5-5), 3 December 2026. Read only lines 1 to 40 of studies/LH057/LH057.md (title, In short, header, Answer, start of Findings), as version 0.2 stood on 3 December 2026. No disclosure concern under the research safety assessment: the opening holds only GreyNoise's aggregate counts and dates.

## What a reader would believe, written before reading the record

**Principal finding, said back.** GreyNoise's public PHP2Shell page kept counting more attack traffic on its own decoy sensors every day from 21 November to 3 December, but its list of "confirmed successful exploitations" stood still at 1,305 with nothing dated after 20 November, until on 1 December the page was rebuilt and the success count dropped to 30, then 45. Because the dated lists vanished, the planned comparison wasn't made.

**Observed.** The page's own numbers at thirteen daily reads: sessions, attempts, reconnaissance and attacker addresses rising; the success headline and list fixed at 1,305 through 30 November; the drop on 1 December alongside other changes (first-success date, a "Relevant CVEs" count of 3). The success list matched the headline; the address table didn't match the address total.

**Explained.** Little. The record says it can't tell whether GreyNoise redefined "success", changed span or sensors, or hid the old list beyond what was read. I'd come away thinking the fall is a page revision, not fewer attacks.

**Caused.** Nothing is claimed to cause anything. Rising traffic with flat successes might tempt a reader to think attacks stopped succeeding after 20 November; the text calls those zeros "zero rows in GreyNoise's list", not proof nothing happened, but a casual reader could still drift there.

**Limits a reader would notice.** Only GreyNoise's own sensors, not victims or the internet; no rates; nothing about AI; the comparison was dropped; three window days unreadable; the tabulator was written after reads were seen; unreleased draft; a disclosed tie (GreyNoise scored the writing model highest in an index).

## Stage two: against the record

Read on 3 December 2026: the whole of studies/LH057/ (record 0.2, brief, closure checkpoint, fetchlog.csv, collect.py, scripts/, analysis/, the thirteen derived files, review/), investigations/software-updates.md (which carries only the brief's line, no finding) and programme.md's Next (no LH057 entry). No other note, releases.md or commit message was read; nothing was fetched. Calculation kept as [r0222_december_sections.py](../studies/LH057/review/r0222_december_sections.py) with its output [r0222_output.txt](../studies/LH057/review/r0222_output.txt).

**What the round establishes.** The opening's figures match the derived files: GreyNoise's running totals rose at every read; the success headline and its dated list held 1,305 rows, last dated 20 November, at all ten reads to 30 November; the headline then fell to 30 and rose to 45 as the dated tables went. The record keeps the counts as GreyNoise's, claims no cause, and makes no comparison, as its brief directs. Could the measurements be right and the explanation wrong? The record explains almost nothing, so there is little to be wrong; the risk lies in what the opening leaves a reader to infer.

**Material claim problems.**

1. *The opening invites "successes stopped after 20 November" and leaves out the record's own evidence against reading the old list as timely.* Passage: LH057.md, In short, "GreyNoise's own list ... held 1,305 entries and none dated after 20 November, while its count of sessions kept rising". The Answer's qualifier ("zero rows in GreyNoise's list, not a statement that nothing happened") isn't in the opening. Evidence: from the read of 2 December the page holds a second activity section of 2,250 events whose phase headings are all dated 30 November, including one GreyNoise heads "Execution" starting at 10:45 UTC (r0222_output.txt; the record's measure 5 reports the section but not its times). GreyNoise's own update of 30 November was stamped 13:49:11, and our read at 14:14 listed no success that day (measure 2). So by GreyNoise's later view its sensors saw activity it calls execution on 30 November hours before an update whose success list showed none. That is compatible with the old list lagging or counting differently, not only with an absence on GreyNoise's sensors. The phase headings don't say which events are "successes", and the 15 added successes aren't tied to that section in the files. Resolution: in the In short, add one clause that a day with no listed row is a zero in the list, not proof GreyNoise's sensors saw no success. In the Answer, under what changed, say that from 2 December the page shows a section of activity GreyNoise dates to 30 November, beginning before that day's update whose list showed nothing. Label this as the reviewer's post hoc reading (one comparison), which no brief can now test.

**Readability.** (a) "rebuilt" in the In short could read "changed shape", matching what the files can show. (b) The Answer's measure 4 bullet is dense; leading with "the success list's row count matched the headline, its addresses didn't" would help.

**Next step.** Rest after the fix. The question that remains is what GreyNoise's change means: whether it redefined success, narrowed its span, or lists late. Only GreyNoise's own account can tell those apart, and asking it is third-party contact, which waits for a person. Another read is outside the brief's window and needs a keeper line. It could show whether the new view later adds activity for 21 to 29 November, but it couldn't recover what the old list counted. The record's Next is right not to name a brief.

**Disclosure.** Version 0.2 clears the combined disclosure check: derived aggregate counts, dates and section headings only, with no address, payload, command or indicator in the record, the derived files or this note.

## Resolution, by the driving session (3 December 2026)

Record taken to 0.3. The material problem is accepted and resolved as proposed: the In short now says a day with no listed success is a zero in GreyNoise's list, not evidence that none happened; the Answer's "what changed" bullet adds the 30 November section listed from 2 December, with the reviewer's reading labelled post hoc (one comparison) and untestable now. Readability: "was rebuilt" became "changed shape" in the In short (other uses left where they describe the page's structure); the agreement bullet left as it is, since the evidence review passed its figures. Next step: rest the study after the recheck, as recommended; no proposal is filed.
