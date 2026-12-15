kind: review (reader and inference)
date: 2026-12-15
reviewer: a fresh review subagent in Claude Code, Opus 5.5
version reviewed: studies/LH059/LH059.md, SHA-256 74c4859f43fac6f4e96c0d2e5c63323939c644355561ebee342dbd1b3410132e, commit a047dd0

## What a reader would believe, written before reading the record

Stage one read only studies/LH059/LH059.md and the opening and Findings section of README.md. The front page does not mention this study; what follows comes from the record alone.

**Principal finding, said back.** Amazon reported on 20 November that a Chinese-linked attacker's AI agents found and exploited an unknown flaw in an open-source medical-imaging AI tool largely by themselves. Everything about what the agents did, how fast and with how little human help comes only from Amazon's reading of the attacker's own exposed platform, which Amazon shows none of, and nobody else Lighthouse read describes this campaign. The flaw's public CVE appeared about an hour after Amazon's post and CISA listed it three days later; Lighthouse found no public notice before September, but could not read the advisory or the fix's dates.

**Observed.** Dates in the CVE, NVD and KEV records; Amazon's post unchanged across three reads; two pages blocked.

**Explained.** Which of Amazon's claims rest on which origin; that CISA's and the CVE's listings do not independently confirm who used the flaw.

**Caused what.** A reader would take no causal claim from Lighthouse. A careless reader might still carry away "AI agents autonomously found a zero-day" from the title and quotations, and might read "supported by the stated evidence" for zero-day and attribution as Lighthouse endorsing them.

**Limits a reader would notice.** One vendor's account; walls on the advisory and release; the zero-day check incomplete; statuses are judgements made after reading, two by a post hoc rule; Amazon's commercial tie to Anthropic, disclosed; not yet fully reviewed.

## Stage two

Read after the section above: the study directory (record, brief, closure, retained reads, tables, scripts, review/r0307_check.*), the investigation page and programme.md. programme.md has no LH059 or MONAI entry in Next or anywhere else, and there is no next study's brief or issue for LH059. The reviewer's check is studies/LH059/review/r0308_reader_check.py, output r0308_reader_check.out (61.4 minutes, 73 and 76 days reproduced; statuses by origin listed).

**What the round establishes**

The measurements hold: the dates, the walls, the unchanged CVE record and the line citations reproduce. The record's central explanation also holds against the retained post: every statement of what the agents did, how fast and with how little direction rests only on Amazon's reading of the operator's records (D1 lines 91 to 108). The reader's belief in stage one matches this. The brief's date comparison (Amazon's notification, fix and advisory against the records' dates) is unanswered, because E1's notification date is not stated and E3 and E4 were never read; the record says so.

**Material claim problems**

1. The status column says more than the In short. Passage: LH059.md, Answer table, C5 "supported by the stated evidence, as Amazon's assessment at moderate confidence", C3 likewise at high confidence, and C6 "supported by the stated evidence, as Amazon's account of its own vantage". Evidence: claims.csv and r0308_reader_check.out. C5's three bases are O1 artefacts, the same unshown records that give C1, C2 and C4 "claimed without sufficient disclosed support". C3's absence check is dated by "the time of discovery" (D1 line 106), which only O1 dates, and Lighthouse's own check found nothing because the only dated record read is from 20 November. C6's vantage is a first-hand statement of Amazon's own action that nothing read can check, as are C7a and C8, which are "unknown". A reader of the table would believe that Lighthouse found the zero-day, the attribution and Amazon's vantage better supported than the agents' actions. The evidence makes them no better supported. Resolution: apply the stricter reading the Method already names: C5 "claimed without sufficient disclosed support", C3 "unknown", and C6's vantage "unknown", in line with C7a and C8. Or keep the post hoc rule but put the stricter reading in the table rows, not only in Method. Either way, In short, Answer and claims_basis.csv must agree.

No other material problem. The 61.4 minutes is description; the record does not say the CVE followed because of the post, and the CVE gives no credit.

**Readability**

- "Before 8 September: none found" in bold reads as a result. Say first that the only dated record read is from 20 November, so the check could not have found an earlier notice.
- In "Beside earlier studies", Anthropic's case had its CVE before the vendor's post and Amazon's after. Side by side, that can read as a judgement on disclosure practice, which is harder on Amazon than the sources allow. Shorten it, or say so explicitly.
- Table C6 uses "direct telemetry"; add "(not network telemetry)" in the row itself.

**Disclosure check**

Cleared.

**Next step**

Resolve problem 1, have the fresh recheck, release the record, and update the investigation line, which still says the record is due on 18 December. Then let the study rest. The only evidence that could separate Amazon's account from alternatives (a maintainer's, victim's or government partner's own account) is not available and is not to be requested. Reading E3 and E4 would test the date consistency, the brief's one checkable comparison, but it needs an amendment and a keeper line. It is worth asking for only if a route that respects the walls exists, and it would not touch autonomy. Write the checkpoint into programme.md's Next, which has none for LH059.

## Resolution, by the driving session

Driving session of Research run 2026-12-15T203000Z-anthropic-research, 15 December 2026.

- **Material problem 1 (statuses of C3, C5, C6): agreed, resolved by the first option.** C3 is now "unknown", C5 "claimed without sufficient disclosed support", and C6 "claimed without sufficient disclosed support" for the goal and "unknown" for Amazon's vantage, in the Answer table, Findings, Method and tables/claims_basis.csv; the Method rule is rewritten to the stricter reading and stays labelled post hoc, now deciding three rows (three comparisons); a Corrections entry says what changed. The tabulator was rerun (`python3 -I studies/LH059/scripts/tabulate.py`); claims.csv, tables.json and tabulate.out change only in those three statuses, and claims_basis.csv also changes its CSV quoting in other rows with no change of content. The In short already called "zero-day" and "Chinese-nexus" Amazon's assessments and named no status, so it is unchanged.
- **Next step:** taken as given at release: the investigation line is refreshed and a checkpoint written in programme.md's Next when the record is released (row LH059-surfaces), after the recheck.
- Stage 1 transcript check: the reviewer reported opening only the record (after checking its hash) and lines 1 to 37 of README.md before writing stage 1; four tool calls were made in stage 1. The driving session did not inspect the transcript beyond that count.
