title: Reader-and-inference review of LH036 version 0.4, stage 1 (reader's belief before the record)
kind: review
date: 2026-12-14
reviewer: a Claude Code review subagent, Opus 5.5 (claude-opus-5-5), as reported by its harness
version reviewed: studies/LH036/LH036.md 0.4 at commit 2de88d0
read in this stage: studies/LH036/LH036.md in full; README.md searched for "LH036", "CVE-2026-98432" and "Current focus", with no match, so the front page carries no passage on this study

## What a reader would believe, written before reading the record

**Principal finding, said back:** Anthropic said on 27 October that its model wrote an exploit for a serious Linux kernel flaw that had been fixed on 15 October. Since then, no official source has said the flaw is being exploited: CISA hasn't listed it, NVD hasn't scored it itself, and there is no CISA assessment. The EPSS forecast score jumped from under 1 per cent to about 82 per cent on 21 November, peaked near 87 per cent and dipped slightly on 11 December. Nobody says why. Fixes are out for every affected Ubuntu release, Debian's security channels and Red Hat's listed products, but SUSE has released a fix for only about a third of its products (44 of 121), with no change since 19 November.

**Observed:** the score values and their dates; CISA not listing the flaw; Siemens adding an entry to the CVE record that names one of its products as affected; the trackers' fix states at each read.

**Explained:** nothing. The piece says plainly that no source explains the jump or the fall, and that Siemens's entry is a supplier's statement, not evidence of exploitation.

**Caused what:** no cause is claimed. A reader might still connect the jump to the exploit story. The comparison helps against that: an unrelated kernel flaw also doubled that day and 17 others from the post didn't. The difference in size between the two jumps (0.3 points against 81 points) is stated only in the Answer, though, so the reader of the In short may see the two as alike.

**Limits a reader would notice:** this is interim; EPSS is a forecast, not a report of attacks; the comparisons were made after the scores were seen; Debian and SUSE don't date their fixes, so whether any fix came before the post is unknown; and the study is written about Anthropic on Anthropic's model.

## Stage 2: the record against the evidence

Read in stage 2: studies/LH036/ (brief.md and its amendments, panel.json, data/tables.json, scripts/, analysis/v04_figures.py and .out, checkpoints/ as needed), not studies/LH036/review/; investigations/model-found-bugs.md; programme.md's LH036 line in "Where the studies stand" and "Checkpoint, 1 November 2026: when a model finds the bug (LH036)"; studies/LH054/brief.md. I kept one calculation: studies/LH036/review/r0292_suse_only_affected.py, with its output in r0292_suse_only_affected.out (replay: `python3 -I studies/LH036/review/r0292_suse_only_affected.py`, which reads tables.json only). I also checked the EPSS tail and the steps directly against tables.json (59 dates; 0.86655 on 10 December, 0.81643 on 11 to 13 December; two steps, on 25 October and 21 November), and they match the record.

### What the round establishes

Measured, and supported by tables.json and v04_figures.out:
- EPSS's series, with its two factor-of-two steps and its first fall on 11 December.
- No KEV listing in any of thirteen catalogue versions, no CISA ADP container and no score of NVD's own.
- A Siemens supplier container appeared on 8 December.
- Fix states: Ubuntu's `linux` package released for 7 of 7 affected releases; Debian's security suites fixed; no Red Hat row Affected, with three gone unfixed under their names; SUSE 44 of 121 product entries with a released main kernel package.
- No tracker dates a fix on or before the post.

The record explains no movement and says so throughout. Nearly everything I believed after stage 1 is supported. Two of those beliefs are not supported, and both come from the opening.

The central question was whether these measurements could be correct while the explanation is wrong. The record offers no causal explanation, so in the strict sense it can't be wrong in that way. The risk sits in what the opening's selection of facts implies. The two problems below are both of that kind.

### Material claim problems

1. **The 21 November comparison is presented without the full-file count that bears on it.**
   - Passage: studies/LH036/LH036.md, In short: "jumped from 0.78 to 82.13 per cent on 21 November, the day a person-found kernel flaw we follow for comparison doubled, from 0.29 to 0.59 per cent, and none of the 17 other flaws we follow from Anthropic's post doubled (a check made after the scores were seen)."
   - What a reader takes from it: in stage 1 I came away believing that only one other followed flaw moved that day, and that the move looked kernel-specific.
   - Evidence: the record's own Answer gives LH064 0.3, a count under a rule fixed before any file was opened. It found 84 flaws whose score doubled or halved between the 20 and 21 November files, so the two kernel flaws are 2 of 84. The investigation page leads its EPSS paragraph with that count. The 19-flaw check is post hoc and drawn from flaws that other briefs chose. The In short is the only surface that gives the smaller check and leaves out the larger one.
   - Proposed resolution: add one clause to the In short. For example: "across EPSS's whole published file, 84 flaws doubled or halved that day, among November's busier days (LH064), so the two kernel flaws' moves are not shown to be linked." Keep "nothing we read says why."

2. **SUSE's 44 of 121 reads as SUSE's coverage, but it counts tracker entries, many of which are parallel listings of the same release.**
   - Passages: studies/LH036/LH036.md, In short: "SUSE lists a released kernel for 44 of the 121 products it names with a main kernel package, unchanged since 19 November". The same figure appears in the Answer, in the comparison ("SUSE 44 of 121 products with a main kernel package"), on the investigation page and in programme.md ("SUSE 44 of 121").
   - What a reader takes from it: in stage 1 I read it as "SUSE has released a fix for only about a third of its products."
   - Evidence: r0292_suse_only_affected.out, from tables.json at the 14 December read. Several releases appear more than once, with the LTSS or extended-support variant Released and the plain entry only Affected. This holds for SLES 12 SP5 (12 SP5-LTSS and LTSS Extended Security 12 SP5 Released), SLES 15 SP4, SP5 and SP6 (their -LTSS entries Released), and HPC 15 SP4 and SP5 (their -ESPOS and -LTSS entries Released). The 73 only-Affected entries are mostly 15 SP1 to SP6 base products and modules, SUSE Manager 4.0 to 4.3, Enterprise Storage 6 to 7.1, CaaS Platform 4.0 and SLE Micro 5.0 to 5.2.
   - Why it matters: the record never says which of these SUSE still maintains, because that wasn't read, so the share can't be read as the fraction of supported SUSE systems with a fix. I don't assert the support status of any entry. The point is that the denominator is entries, and the unit is never named in the summaries. Measure 4's note on what was counted is accurate, but it doesn't reach the opening.
   - Proposed resolution: in the In short and the comparison, call the unit "product entries", and add one sentence. For example: "most of the 73 listing only Affected are earlier service packs, SUSE Manager and storage products, and for several releases the long-term-support entry is released while the plain entry is not; which entries SUSE still maintains wasn't read, so this is not a share of SUSE systems." Carry the same wording to the investigation page and programme.md when they are next updated. The listing is post hoc: it was made by this reviewer after the counts were seen, with no comparison tested.

No other material problem. EPSS is consistently called a forecast. The Siemens container is kept apart from exploitation. The 11 December fall is labelled post hoc and given no cause. The fix-side "no tracker dates a fix on or before the post" carries its Debian and SUSE caveats. I found no wording easier or harder on Anthropic, or on the exploit's significance, than the sources allow.

On the brief: its factor-of-two step rule treats a rise of 0.3 points and a rise of 81 points as the same kind of event. The record discloses this in its Answer, but the In short sets a 0.3-point rise beside an 81-point one under the same word "doubled". Resolution 1 covers this; no change to the brief is needed.

### Readability

1. The In short's first paragraph packs four facts and three post hoc labels into one sentence about EPSS. Splitting the 21 November jump and the 11 December fall into separate sentences would help.
2. "fell for the first time in the 59 days we hold" could say "the only fall in the 59 daily values held".
3. "Ubuntu's main kernel package is fixed" could say "released" (Ubuntu's own word, which the record uses elsewhere) and add "the `linux` package"; three derivative kernels are still pending.

### Combined disclosure

Clears.

### Next step

Continue the watch to its stop as briefed (reads to 11 January 2027 at the latest), and write version 0.5 at 28 December only if the amendment's triggers occur. The open questions (a KEV listing, a CISA container, an NVD score, SUSE's 73 entries and Debian's bookworm point release) can only be answered by more reads, and the reads are cheap.

The record says no test of the 11 December fall can be designed from one flaw's series. That is true of the series, but the explanation in play is testable without it. The question is whether EPSS moved scores broadly on 11 December (a model or input change) or this flaw alone. The same instrument as LH064 can distinguish these, the data are available now in EPSS's daily files, and it needs no further collection. It would need its own rule fixed before the 10 and 11 December files are read, because a fall by a factor of 0.94 isn't a step under LH064's rule. For example, the share of scores above a set threshold that fell, and the distribution of day-on-day ratios, set against other day pairs in December. This would improve understanding more than another interim version would. I recommend adding it to proposals.md beside P-0064, or folding it into P-0064's design. LH054's flat comparison flaw over the same days is one case and should not stand in for that count.

For record 1.0, report SUSE's fix counts with their unit named as tracker entries, and add a note that parallel LTSS and plain entries exist for the same releases. Whether to read SUSE's lifecycle pages to classify entries by support status would be a new read under a dated amendment, and should be decided there, not assumed.


## Resolution, by the driving session

Research run 2026-12-14T151000Z-anthropic-research, 14 December 2026. Both material problems accepted and resolved in the In short of studies/LH036/LH036.md: (1) LH064's count fixed in advance, 84 flaws doubling or halving on 21 November with the two kernel flaws among them, is now given, with "nothing shows the two moves are linked"; (2) SUSE's 44 of 121 is now "product entries on its page", with a sentence saying it is not a share of SUSE systems and that which entries SUSE maintains was not read. The same unit change is for the investigation page and programme.md at publication (row LH036-interim-2026-12-14-publish). Readability suggestions left for record 1.0. Next step: the watch continues to its stop; the whole-file EPSS check of 10 to 11 December goes to proposals.md beside P-0064 for the next sweep's gate, not commissioned here. A fresh agent rechecks what both rounds wrote (row LH036-interim-2026-12-14-recheck).
