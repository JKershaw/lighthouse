title: Recheck of what LH063's evidence review and reader-and-inference review changed in record 0.1
kind: review
date: 2026-12-14
reviewer: a fresh Claude Code review subagent, Opus 5.5 (claude-opus-5-5, as reported by its harness, not independently checked), for schedule row LH063-record-recheck. One reading, not a chain; a second agent's agreement is a review contribution, not independent confirmation. Cost: not measured by the reviewer.
version rechecked: studies/LH063/LH063.md 0.1 at a2d1e49 (the record after R-0288's corrections and the driving session's resolution of R-0290), with the LH063 entry of investigations/software-updates.md at the same commit

**In short.** Every changed passage of the record and the investigation entry was read against the brief, the closure, sources.md and tabulate.out. The figures are unchanged and supported, "public" is used only as "answered 200 to the counter call", no growth rate is worked out from Malspark's figures in the record, no download is called a person or victim, and neither harm nor disabling is claimed. Three things needed fixing: the reader round's weighing said the counters "stopped for all five at once", a timing nobody observed; two post hoc labels in the In short lacked their comparison count; and the investigation entry still said "stops being public" and "while any is up". All were fixed in place. Cleared.

## What I checked

No network request was made, and no Hugging Face or Malspark page was opened. I read the diff from 57245d0 to a2d1e49; R-0288 and R-0290 (with its Resolution); studies/LH063/brief.md, closure.md, sources.md and tables/tabulate.out; the current record in full; the LH063 entry of investigations/software-updates.md; proposals.md P-0076 and L-0250; and AGENTS.md's Rules and Evidence. I made no new calculation. Every figure in the changed passages (4,221; 2,428; 1,502; 748, 799, 118, 55, 73; 1,793; 2,719; 12 and 13 changes; 47.99 h; read 8's three 429s; 14:11:24 UTC) matches tabulate.out, which R-0288 reproduced independently.

- **Support.** The third reading (a counter not refreshed) follows from the brief's "no change recorded, never no fetches" and the undocumented refresh lag (brief, "What a download counts"). "Suggests ... does not say with what status" matches closure.md ("does not exclude ... suggests one is possible"). "None stopped answering the counter call" matches measure 2 and the closure's table. "Tables of downloads" fits R-0288's account of LH040; I did not reread LH040, LH049 or LH053. The reader round's weighing rests on measure 4 (every first-read count above Malspark's, tabulate.out) and measure 3 (no change from read 1 to read 14), and on S2 for what is counted. One clause went past that: "a counter that had been rising and then stopped for all five at once". Malspark's figures and the first read are two readings by different readers. When each counter last moved before 1 December, and whether the five stopped together, was never observed. Fixed (below).
- **Post hoc labels.** The documentation reading, the 30-day reading and the weighing are each labelled post hoc with one comparison in the Interpretation and Findings. The In short labelled two of them without a count (fixed). Under AGENTS.md, a post hoc reading on a public surface must name what will test it; the weighing named nothing, so it now names P-0076, as a proposal and not a brief.
- **"Public".** In the record, the term is only the brief's class label, defined as "answered 200 to the counter call". The investigation entry's description still said "when each stops being public" and "while any is up" (fixed). The entry's title, which R-0290 flagged, had already been fixed by the resolution.
- **No rate from Malspark's figures.** The record gives differences only and says no rate is worked out. The resolution declined the reviewer's per-day figure. That figure still appears in R-0290's own text (problem 1, evidence), with the resolution saying it is not used. That note is outside what I may edit. I record it here: it is a reviewer's description in a review note, not a figure of the study, and no surface of the study uses it.
- **No person, victim, harm or disabling.** Downloads are requests or fetches throughout the changed passages. The weighing says it "is not evidence that the repositories were disabled", and L-0250 is unread and unused. Limits keep "No claim of harm".
- **Investigation entry against the record.** After the fixes it gives the same figures and leaves the explanation unknown. It omits the post hoc weighing, which makes it less assertive than the record, not more, so it holds at the same certainty or below. The entry is in the investigation page's reading list at line 15, which still lists only the brief; that is outside the LH063 entry, so I left it.
- **Names.** I searched the record, closure, investigation entry, P-0076, L-0250, R-0288, R-0290 and every string value in the 28 data files for repository- or account-shaped strings. The only one found is the benign instrument repository named in sources.md and the review notes, which is not a reported repository. No reported repository or account name appears.
- **Combined disclosure.** The record, closure, investigation entry and P-0076, taken together, hold labels, hashes, counts, HTTP statuses, Malspark's attributed headline-level description and Hugging Face's documented `disabled` property. Nothing in them identifies the repositories or describes a mechanism beyond the brief's headline level. **It clears; no scope review is needed.** This agrees with R-0290.
- **Form.** No em or en dashes were added. Each correction is listed under Corrections.

## What I changed

In studies/LH063/LH063.md (listed in its Corrections, dated 14 December 2026):

1. Interpretation: "A counter that had been rising and then stopped for all five at once" is now "A counter that was above Malspark's figures at the first read and then moved for none of the five". It adds that when each counter last moved before 1 December, and whether together, is unknown. It also adds that no brief tests the weighing and that P-0076, with the benign-counter read R-0290 suggests, is the proposal that could.
2. In short: both post hoc labels now carry "one comparison". The status clause no longer says the reviews "corrected wording only", since the reader round added a weighing. It now says no review changed a figure and that release waits on the decision about P-0076.
3. Status lines (version, Answer, Limits, Next) now say the recheck is done and name this note.

In investigations/software-updates.md, LH063 entry only:

4. "when each stops being public, with the repositories named only by hashes while any is up" is now "whether each stops answering that call, with the repositories named only by hashes while any still answers it". The status "its recheck is pending" is now "reviewed and rechecked, not yet released; release waits on the decision about P-0076".

No figure, measure or conclusion changed. Nothing else was edited, and nothing was committed.

## Not checked

S1 to S7 themselves (no network); LH040, LH049 and LH053, which R-0288 checked; the investigation page's reading list (line 15) and README placement, which belong to the release round; rendered figures (the record has none).

## Verdict

**Cleared**, with the corrections above made in place. Release still waits on the gate's decision about P-0076, as the record's Next says. If that read is taken, its result enters the record as a new round with its own review.
