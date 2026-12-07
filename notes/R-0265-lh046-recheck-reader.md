# R-0265: LH046 December re-check, reader-and-inference review, stage 1

Reviewer: a review subagent in Claude Code (Claude Opus 5.5), dispatched by the driving session, 7 December 2026. Read only studies/LH046/LH046.md lines 1 to 35 (title, header, "In short", figure caption, and the Answer with its December re-check subsection). Nothing else in the record, its brief, data, notes, programme or history was read, and no links were followed. No disclosure concern under the research safety assessment.

## What a reader would believe, written before reading the record

**Principal finding, said back.** GH Archive's hourly files of GitHub public events are all there and none is empty, but since at least early September 2026 many of them are missing pushes, new branches and deletions entirely, while other event types keep arriving. It got much worse from mid-October (about two in three sampled files) and stayed that bad through early December (79 of 116 sampled files). Even files that still have pushes now have far fewer of them.

**Observed.** Counts of what the files contain: presence, emptiness, which event types appear, per-minute coverage, push counts, and that six re-read files were unchanged after about a month. Also that before September pushes made up a growing share of events (about 98 per cent in two August files).

**Explained.** Nothing. The text says plainly that the cause, and where the loss happens (GitHub's feed, GH Archive's collector, or elsewhere), is unknown, and that GitHub's own published sources say nothing.

**Caused what.** No causal claim. A reader might still lean towards "something in collection broke", because the three types vanish together, mid-hour, in runs; the text does not say so.

**Limits a reader would notice.** Only four hours a day sampled, and different hours in the re-check than before, so the periods are not strictly comparable; the files are not GitHub's activity; the re-check is unreviewed; the 15 October split came from an earlier lead; the August "98 per cent" rests on two files at one hour; GH Archive's issue tracker was not read.

## Stage 2

Read 7 December 2026: the whole of studies/LH046/LH046.md (version 0.4), brief.md with amendments 1 and 2, searchlog.md, review/recheck/december.py and december-output.txt, data/recheck-2026-12-07T1414Z/files.csv and minutes.csv, data/files.csv and data/minutes.csv, figure.svg rendered in light theme at 720 by 560, the LH046 lines of investigations/ai-cost-and-spread.md, investigations/software-updates.md and programme.md, and the texts of issues #65 and #66 as the coordinator relayed them. Files named r0261_* and other notes were not read. My calculation is studies/LH046/review/recheck/r0265_rates.py, and its output is r0265_rates.txt beside it. To replay it, run `python3 -I studies/LH046/review/recheck/r0265_rates.py` from the repository root. It is post hoc, made after the counts were seen, and makes two comparisons.

### What the round establishes

The measurements hold up, and the record keeps to them. All 116 re-check files were present and parsed, and pushes, new branches and deletions were absent together from 79 of them. The six re-read files were unchanged. Where the record compares the two samples, it says that hour of day is not held fixed. It offers no cause. The only mechanism it mentions is the hourly-budget reading, which is labelled post hoc and called weakly tested. So could the measurements be right while the explanation is wrong? There is little explanation to be wrong.

Several explanations fit the counts: GitHub's feed may have dropped the push family; GH Archive's collector may be hitting a limit; or GitHub may have filtered or re-routed ref-update events. All three types come from ref updates, which fits a single upstream path, but it does not tell the explanations apart. The record says correctly that it cannot choose between them.

The reader's lean towards "collection broke", noted in stage 1, comes from the reader and is not asserted by the text. One brief-level point stands: what the study calls a "gap" is measured against 2026 baselines that were themselves unstable. The other types fell to under 1 per cent of January's count by August, then rose again in September. So the study measures the files' changing make-up, which is not the same as completeness against GitHub. The record's Limits state this, and the opening's "counts of what the files hold" covers it.

### Material claim problems

1. **The thinning of the other types drops out of the summaries.**
   - Passages: in LH046.md, the opening says "while other kinds of event kept arriving, typically a few thousand to a file". The December Answer says "the files without pushes still held the other types, at about the level of the files with pushes".
   - What a reader takes from them: the loss is confined to pushes, and the rest of the feed is intact. Stage 1 read it that way.
   - Evidence: in finding 15 and december-output.txt (comparison 2), the four control types stood at a median 0.64 (no pushes) and 0.53 (with pushes) of their September level, and are "not shown complete". In december-output.txt, 115 of 116 re-check files were short hours. In r0265_rates.txt, files without pushes held a median 3,621 events, 0.023 of the January to August reference median. Even files with pushes held 0.085 of it. The figure shows the same: files from mid-October sit near the floor.
   - Finding 15 already says "both readings partly apply". The Answer does not.
   - Resolution: add one clause to the December Answer, and if possible a few words to the opening. For example: "the other types, present in every file, were themselves about half to two thirds of their September counts, in files with pushes and without, and are not shown complete." This changes no count.

No other material problem was found. "Fewer pushes in the files that had them" is accurate. My post hoc calculation shows it is not only shorter push spells: in minutes that held any push, the median rate was 2,130 PushEvents a minute in the January to August references, 1,025 from 1 September to 14 October, 599 from 15 October and 261 in the re-check. These are different hours of day, so this is a description and is not proposed for the public text. The 1 September onset is bounded by where the sample starts, and the opening's "we saw" is correct as written.

### Readability

- The opening's first paragraph is one sentence of about 150 words. Splitting it at "but" and at "and earlier in 2026" would help.
- "Fewer pushes in the files that had them" has no comparison. It could say "a median of about 7,800 against 35,700 from 15 October, at other hours".
- "The thinning ran the other way" is easy to read as pushes surging. "The other kinds fell to under 1 per cent of their January count while pushes held" says what happened.

### Next step

Issues #65 and #66 test the record's post hoc descriptions on unread GH Archive hours. That is proper discipline, and #65 is cheap. But neither can tell the explanations in play apart, because both read more of the same files. If #66 finds the weekly pattern repeats, it still describes and does not explain. Its blocks are 28 dependent files, so it has little power. I recommend running #65 and #66 together as one prospective amendment if they are run at all, and not giving them priority.

The step that would materially improve understanding is a comparison with a source that does not come from GH Archive. A one-off, brief-fixed reading of GitHub's public events endpoint during a set of hours fixed in advance would do it: it counts by type whether the feed itself carries any PushEvent or CreateEvent in minutes where GH Archive's file for the same hour has none.
- The absences were ongoing on 6 December, so the evidence is available now and cheap: unauthenticated, paced and well inside the limits.
- It would locate the loss upstream or downstream of the collector, though not why it happens.
- The endpoint is documented as not real-time and is not complete, so the brief should ask only whether the push family is present.
- It needs the research safety check, robots and terms compliance, and possibly a network allowance for the API host. It contacts no one.

Reading GH Archive's issue tracker remains the cheapest possible explanation. It has been refused twice by this harness, and a person could read it.

Combined disclosure: clears

## Resolution, by the driving session

Research run 2026-12-07T151000Z-anthropic-research, 7 December 2026. The material problem is accepted: the opening now says the other kinds of event were themselves at about half to two thirds of their September counts from mid-October on, and the December Answer says the control types stood at medians of about 0.64 and 0.53 of September's (finding 15), so the rest of the feed was not intact either; the 0.4 Corrections entry records this. No count changed. Readability suggestions not taken this round. Next step: the recommendation (a brief-fixed one-off reading of GitHub's public events feed as a non-GH-Archive source, before the issue tests) is carried to programme.md's Next as a proposal for the next gate; the issue tracker stays unread. The driving session did not inspect the reviewer's transcript for files opened in stage 1; the reviewer reports reading only the record's opening and Answer.
