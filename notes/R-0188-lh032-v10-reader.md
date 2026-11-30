# R-0188: LH032 version 1.0, reader-and-inference review, stage 1

Read: studies/LH032/LH032.md lines 1 to 30, 30 November 2026. README.md has no section headed "Current focus" (its headings are The watch, Findings, Essays, The map, The longer investigation, What Lighthouse is, Where things are), so no README text was read for this stage.

## What a reader would believe, written before reading the record

**Principal finding, said back.** The Dutch government's cyber security centre keeps a public list of products hit by October's two PHP flaws. Over five weeks it grew from 751 to 976 products and stopped changing on 19 November. At the end, about a fifth of products had a fix, about a fifth were still vulnerable, about a quarter carried no judgement of their own, and roughly 90 were still being checked. Where the list recorded a fix, it usually did so within a few days of PHP's release, and always within a month.

**Observed.** The list's entries and statuses, read 17 times, and the dates its history shows each "fix" being written down.

**Explained.** "Runtime-dependent" means the list says nothing about the product itself. Some fix dates are just when an entry was added already marked fixed.

**Caused what.** Nothing causal is claimed. A reader might still come away thinking vendors fixed embedded PHP fairly quickly, and that the list's recording tailed off because there was little left to learn; the text says only that nothing new arrived after 19 November, not why.

**Limits a reader would notice.** One list, on its own clock, not when vendors shipped or customers installed. A quarter of entries assert nothing. Many are unresolved. The median and day counts were chosen after the data were seen. The opening's "Evidence-reviewed (R-0186...)" is an unexplained code, and "if a piece is written" leaves unclear whether one will be.

## Stage 2, after reading the record

Read on 30 November 2026: studies/LH032/ (LH032.md in full, brief.md, amendments.md, the closure and the 26 and 30 November checkpoints, the last read's `entries.json.gz`), investigations/software-updates.md and programme.md's Next. Disclosure check (schedule/research-safety.md): proceed. The material is a public list's aggregate statuses and dates; this round adds no pointer to any exposed system. Calculation: [fix_composition.py](../studies/LH032/review/reader-r0188/fix_composition.py), output in [fix_composition.out](../studies/LH032/review/reader-r0188/fix_composition.out). It is a crude classification by product name, made after the outcomes were seen.

**What the round establishes.** The opening matches the record. The counts, the 108.8-hour median and the day thresholds are as the record states them. The opening's caveat that these dates are when the list recorded something, not when vendors shipped, is the reading the record supports, and the reader in stage 1 took it. The measurements could still be right while two framings are wrong, and both go a step past the evidence.

**Material claim problems.**

1. *"All within 30 days" and "most of what it would record" are an artefact of when the list stopped changing.*
   - **Passages:** LH032.md line 3: "the list recorded half within about four and a half days of PHP's release and all within 30 days". Line 29: "By this list's account, most of what it would record about products embedding PHP was recorded within two weeks of PHP's release, and nothing new arrived after 19 November".
   - **Evidence:** the last change was the merge of 19 November, at day 29.3 (Findings). The window ran about 40 days. At the stop, 211 entries were still Vulnerable and 92 in Investigation. The README was still pointing readers to "the next regular PHP bugfix release" after PHP's 19 November releases (checkpoints of 26 and 30 November). That fits a list that paused as well as one that had nothing left to add, and the record can't tell the two apart.
   - **What a reader takes away:** "all within 30 days" reads like a property of how fixes arrive. It is really the edge of the list's activity, and the summary measures only entries that had reached Fix by the stop.
   - **Resolution:** in the opening, write "all by 19 November, 29 days after the release, when the list last changed; 211 entries were then still vulnerable". In the Interpretation, replace "most of what it would record" with "most of what it had recorded by the stop", and add that why the list went quiet (a pause, or nothing to add) isn't known.

2. *Many of the "products that embed PHP" are repackagings of PHP itself, and they set the pace.*
   - **Passages:** the title ("products that embed PHP") and line 29 ("about products embedding PHP").
   - **Evidence (post hoc, crude):** of the 219 entries that ever recorded Fix, at least 59 are PHP's own runtime packages by name: distribution packages, container images and hosted PHP runtimes. Their median is 44.1 hours. The other 160 have a median of 140.6 hours, with 134 of them by day 14. The direction of the Interpretation holds for the other 160, but the 4.5-day headline blends two different kinds of entry. Separately, 76 Fix entries' notes mention a runtime or bundled PHP (BookStack's Fix is its hosting runtime's, per the Findings). The record's Limits say entries can be "a runtime, library, tool…", but that drops out of the opening.
   - **Resolution:** one sentence in the Answer and the opening saying that the list mixes PHP's own packages with products built on it, and that the packages recorded fixes earliest. Give the figures above, labelled post hoc and crude. No re-analysis is needed.

The rest is sound. "Runtime-dependent" is kept apart throughout. Entries dated by when they were added are disclosed. No cause is claimed.

**Readability (optional).**
- The opening's "Evidence-reviewed (R-0186, 30 November 2026)" is an internal code that the house writing rules keep out of openings. Write "An independent agent checked the figures against the retained files on 30 November" instead.
- "The reader-and-inference review, if a piece is written, is still to come" is unclear, since that review is happening now. Say plainly whether a piece is planned.
- In the opening's status list, add that the 240 Runtime-dependent entries are about a quarter of the list. The Interpretation makes that point; the opening doesn't.

**Next step.** Collection has stopped, and the record rightly presumes no piece. I would not start a new study from this list.
- **Due now:** the consistency rule needs the current account updated. programme.md's Next still describes LH032 at version 0.2, and the investigation page lists the study only as a path (line 40), with no line of its own. Add one line from the corrected Answer to each.
- **When LH037 closes on 3 December:** any comparison with vendors' own dates belongs in LH037's record, as the record says. Any such comparison should fix the redistributor and embedding-product split before looking, rather than adopting this round's crude rule.
- **Optional:** a single dated read of the list after PHP's next release, outside the brief's window and labelled so. It would show whether the quiet after 19 November was a pause. If anyone wants it, it belongs in proposals.md as a low-ranked proposal.

## Resolution, by the driving session

Research run of 30 November 2026 (`2026-11-30T151000Z-anthropic-research`). Both material problems accepted and resolved in studies/LH032/LH032.md version 1.0:

1. The month figure: the In short now says the rest were recorded "by 19 November (day 29), when it stopped changing with 211 entries still vulnerable; why it stopped isn't known"; the Answer's derived paragraph adds that "all by day 30" describes when the list went quiet; the Interpretation reads "had recorded by the stop" and says the quiet may be a pause, with the README's pointer to PHP's next regular release.
2. Repackaged PHP: one sentence in the In short, and in the Answer the reviewer's figures (at least 59 of 219; median 44.1 against 140.6 hours; 134 of 160 by day 14), labelled as a crude sort by product name made after the outcomes were seen, one comparison, linked to the kept script.

Readability: the internal review code in the opening is replaced with plain words, and the opening says no article is planned. The "about a quarter" gloss for the 240 is already in the Interpretation and was not added to the opening, which is long. Next step: programme.md and the investigation page get a line from the corrected Answer at release of this record (the recheck comes first); the low-ranked proposal for one read after PHP's next release goes to proposals.md for the sweep to gate. The fresh recheck of these changes follows.
