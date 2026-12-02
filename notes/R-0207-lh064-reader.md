# R-0207: reader-and-inference review of LH064 record 0.2

## What a reader would believe, written before reading the record

Read from the record's title, opening and Answer, with the README's opening section for context, on 2 December 2026, before the record, brief or data were opened.

**Principal finding, said back.** On 21 November EPSS, a public score of how likely a flaw is to be exploited, jumped for two Linux kernel flaws Lighthouse follows. Counting every November day, 84 flaws had their score double or halve that day. That's more than on a typical November day (about three times the median), third busiest of 29, but nowhere near 23 to 25 November, when thousands moved. So 21 November wasn't a day EPSS reshuffled everything, and the two followed flaws were just two of 84 movers.

**Observed.** Day-on-day score changes in EPSS's published daily files, counted under a rule fixed before the files were opened; all files present and hashes checked; the two followed flaws' values match what earlier studies kept.

**Explained.** Nothing causal. The text says plainly it doesn't say why any score moved, nor whether exploitation happened, nor any link to the model-found flaw or Anthropic's post.

**Caused what.** A reader is told nothing caused anything here. Some might still infer the jump was "flaw-specific" rather than a model-wide update, since 21 November wasn't a mass-change day; the text calls it "within November's range", which reads as "not unusual", though third of 29 and 2.9 times the median could also read as somewhat elevated.

**Limits a reader would notice.** One month of comparison; a tied rank; unreviewed count, reproduction pending; nothing said about what drove 23 to 25 November or whether a model change explains it (same model version reported throughout); the floor of 0.001 and "factor of two" rule are choices; no reason given for either followed flaw's jump.

## Stage 2: against the record

Read on 2 December 2026: studies/LH064/ (LH064.md 0.2, brief.md, sources.md, summary.txt, counts.json, scripts, review/), investigations/model-found-bugs.md, programme.md's Next, studies/LH036/LH036.md 0.3. Post hoc context kept as [review/r0207_reader_context.py](../studies/LH064/review/r0207_reader_context.py) and [.out](../studies/LH064/review/r0207_reader_context.out) (reads counts.json only; three descriptive comparisons made after the counts were seen).

**Disclosure check:** clears the combined check; aggregates only, no CVE beyond the two already public, no mechanism or pointer added.

### What the round establishes

The measurements look sound: 30 files, hashes re-verified and counts reproduced by R-0206, no flags, instrument check exact. The record establishes, as description, that 84 CVEs (0.0205 per cent) stepped on 20 to 21 November under the pre-set rule, rank 3 of 29 tied, 2.90 times the other pairs' median, far below 23 to 25 November. It establishes nothing about why either followed flaw moved, and says so. The stage-1 reading of the observation matches the record; my stage-1 doubt about "within November's range" is borne out below.

### Material claim problems

1. **The interpretation leans towards "ordinary" when the evidence points to a busy day.** Passage: LH064.md, Answer, "What this means (interpretation): 21 November was not a day when EPSS moved scores across its whole population." Read with "within November's range", a reader takes the day as unremarkable. The sentence argues against a reading nobody proposed. The brief's question was "many scores or only a few" (brief.md, In short). The measures could all be right while this explanation misleads. Evidence (summary.txt, and Findings' post hoc paragraph): the 84 ties for highest of the 26 pairs outside 23 to 25 November; under sensitivity A, 34 large steps against at most 14 on those 25 pairs (5.67 times the median); R-0206's breadth measure, 9,662 changed scores, is second of 29. Only 3 of 28 other pairs reach the target under either rule, and the other Saturday-ending pairs give 50, 20 and 24 primary and 8, 6 and 13 large (r0207 output, post hoc). Resolution: keep "within November's range" as the pre-set label. In the interpretation (and a clause of In short), say both halves: far from a population-wide re-score, but among the month's busiest days outside 23 to 25 November, especially for large steps, labelled post hoc with its two comparisons. So the two followed flaws stepped on a day of more than usual, though still rare, movement.
2. **"Most of its 84 steps fell on flaws other than the two we follow" invites a cause it can't support.** Passage: same paragraph. The count is trivially true, and readers will take it as bearing on whether the jumps were isolated or part of a cluster. The brief retains no stepped CVE or attribute (brief.md, Retention), so the record can't say whether the other 82 share anything with the two kernel flaws. Resolution: add one clause saying the count neither isolates the two jumps nor groups them with the others, since nothing about the other steps' flaws is kept.
3. **The opening and Next are stale at 0.2.** Passage: LH064.md, In short, "Next come an evidence review that re-downloads the files and reproduces the count, then a reader review"; Next 1, "The evidence review (row LH064-record-evidence-review, by 20 December)". Evidence: the header, Limits and Corrections say R-0206 has already done this. Resolution: In short says the count has been reproduced from re-downloaded files and the reader review is under way. Next 1 drops the evidence review.

No problem with proxy or rate: EPSS is called a forecast throughout. Shares are given as shares of n. The chosen date's selection on outcome is stated.

### Readability

- In short: give the share (about 2 in 10,000 scores) beside 84, so "many" has a scale.
- Use "doubled or halved" consistently in place of "stepped" in the opening, as LH036's recheck did.

### Next step

Resolve the three points, then the fresh recheck. After that, replace the sentence in LH036's Answer and on the investigation page that this test was promised for ("Whether 21 November was a day when EPSS moved many scores can't be told from 19 flaws ..."; the page's "to be tested by proposal P-0057") with this description, giving both halves of point 1. Further measurement wouldn't change LH036's answer, since no EPSS file shows inputs. Two steps are possible, and neither is urgent:
- **Calibrate "busy".** A pre-set count over other months' files, available now from the same host, would test the post hoc "busiest ordinary day" reading on unseen data.
- **Isolated or clustered.** An aggregate breakdown of the target pair's steps by a pre-set attribute (for instance, kernel or not), under a dated post hoc amendment, would go to the question point 2 leaves open, keeping only aggregates.

File both as proposals rather than start them. The 23 to 25 November surge under one model label is a question about EPSS, not about the flaw, and ranks lower.

## Resolution, by the driving session

Resolved in LH064 record 0.3 (2 December 2026, Research run 2026-12-02T151153Z-anthropic-research), all three accepted:

1. **Ordinary versus busy.** The Answer's interpretation and the In short now give both halves: far from a population-wide re-score, yet among the month's busiest outside 23 to 25 November, labelled post hoc, with the review's context figures (3 of 28 other pairs reach the target under the primary rule and under sensitivity A) and R-0206's breadth measure. What would test the post hoc reading is named: proposal P-0064 in proposals.md, a count fixed in advance over other months' files. The pre-set label "within November's range" is kept.
2. **Clustering.** A clause says the brief keeps nothing about the other 82 flaws, so the count neither isolates the two followed jumps nor groups them with the rest. The breakdown the review suggests is the optional second part of P-0064.
3. **Stale opening and Next.** In short and Next item 1 updated.

The recommendation to replace the LH036 and investigation-page lines waits for the recheck and the record's release decision; nothing on a public surface changes in this round. The recheck (row LH064-record-recheck) reads what 0.3 wrote.
