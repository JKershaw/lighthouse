# R-0263: LH042 interim reader review, stage one

Reviewer: a review subagent (Claude Code, Opus 5.5 as reported by its harness), 7 December 2026. Read: studies/LH042/LH042.md from its start to the line before "## Findings" (lines 1 to 33). README.md has no section headed "Current focus" at this reading (its headings are The watch, Findings, Essays, The map, The longer investigation, What Lighthouse is, Where things are), so none was read; nothing else was opened.

## What a reader would believe, written before reading the record

**Principal finding, said back.** Published counts of internet-exposed AI services are plentiful but disagree hugely because they count different things; only one series, OpenA2A's monthly Shodan-based index, has been made the same way repeatedly. Its OpenClaw category fell from about 267,000 (April) to 154,000 (June), then climbed to a record 360,360 on 1 December. Much of the month-to-month movement may be sweep noise: only three of nine steps clearly exceed the month's own variation, and December's jump cannot yet be judged.

**Observed.** Publishers' own stated counts (97 from 20 publishers), read from their pages; not Lighthouse's scanning. That counts after February 2026 do exist, contrary to an earlier internal claim.

**Explained.** Disagreement between counts is attributed partly to different methods (the Ollama example: 1,200 vs 25,500 vs 30,000 on one day). Nothing claims to explain why the index rose or fell.

**Caused what.** A reader would take no causal claim; the text says the steps are descriptions. A careless reader may still read "highest" and "+75 per cent" as a surge in exposure.

**Limits a reader would notice.** Unreviewed and interim; OpenClaw category may not be OpenClaw; within-month spread is known only for totals, not per category; December has one sweep; reachable is not compromised; index counts both over- and under-count; the December comparison is post hoc; no internet-wide count for ADB-type devices; final answer due by 15 January 2027.

## Stage two (7 December 2026)

Read: studies/LH042/ (record in full, brief with all amendments, sources.md, data/steps.txt, data/index_reads.csv, data/series_changes.txt, the retained index pages of 8 November and 3 December, the methodology page's passages on sweeps and the 18 June boundary; figure.svg's text, not rendered), the LH042 lines of investigations/ai-cost-and-spread.md and programme.md, schedule row LH042-index-2027-01. searchlog.md and the scripts other than their outputs were not read in full. Inherited context: a grep of schedule/due.csv for the row also printed the evidence-review row's note (R-0259's dispositions); the point below on when the rule was fixed was reached from the brief's own text. Calculation: studies/LH042/review/r0263_breakdown.py, output beside it (post hoc, one look at two breakdowns; organisation names left out).

### What the round establishes

The figures are right as transcriptions: steps.txt matches index_reads.csv, the December read restates the nine earlier sweeps identically, and the 3 / 2 / 4 split for the OpenClaw category and the +154,488 (+75.0%) December step reproduce. The record makes no causal claim and keeps reachable apart from compromised. What it establishes is a description of one index: a large December rise in a port-based category, set against one month of sweeps. The measurements could all be correct and a reader's natural explanation, more OpenClaw gateways exposed across the internet, still be wrong. The record leaves at least three alternatives open: a few networks answering on the port, a change in Shodan's indexing or in OpenA2A's queries, and a single high sweep.

### Material claim problems

1. **"Only three of nine" reads as "six were noise", and as a pre-fixed test.** Passage (LH042.md, In short): "by a rule we fixed before reading December, only three of that category's nine monthly steps are bigger than their month's stated spread, while December's, with one sweep so far, can't be judged against it." Evidence (data/steps.txt, S42): 3 larger, 2 not distinguishable, 4 not assessable. The rule was written on 17 November after eight of the nine steps had been seen, and with June's range known to match the April–June fall (brief, amendment of 17 November). The ninth step, December's, is not assessable. So the rule has not yet classed any step it was fixed before. The "spread" is that of the month's totals, not the category's. My stage-one reading took the six as noise. Resolution: "Of its nine monthly steps, three are larger than the spread of that month's totals, two are not, and four, December's among them, fall in months with one sweep and can't be judged; the rule was set after the first eight steps were seen."

2. **December's rise is presented as a level without saying where it sits.** Passage (LH042.md, In short): "360,360 on 1 December, its highest". Evidence (retained page data/index-2026-12-03T1414Z/001.body against round4-2026-11-08/001.body; review/r0263_breakdown_output.txt): in the publisher's own top-organisation list, two organisations account for +84,211, or 55%, of the index total's +152,472 rise. In the country list, two countries account for +67,745 (44%). Both organisations were already in November's top ten. These breakdowns are of the total, not of the category, and they are post hoc (one look, two breakdowns). They fit a rise concentrated in a few networks at least as well as a broad one. Given OpenA2A's own caution that a port hit "does not mean ... that it is OpenClaw specifically", a reader should not be left to assume breadth. Resolution: add one labelled post hoc sentence to the Answer's December paragraph. Do not name the organisations. Name the January read as its test, since the same page carries the breakdown.

3. **"Made one way" rests on the method as read on 8 November.** Passage (In short): "the only run made one way is a monthly index". Evidence: the methodology page (round3/005; 207 queries, nine in the OpenClaw category) was read only on 8 November. The December read was one request to the index page. A change in queries or in Shodan's indexing between 1 November and 1 December cannot be excluded from what was read. The record does not name this as an alternative for the largest step in the series. Resolution: in Limits and the December paragraph, say the method is OpenA2A's as described on 8 November, and that the December step could reflect a change in queries or indexing that was not checked.

### Readability

- Split the In short's OpenClaw sentence (about 90 words) in two at "but OpenA2A's sweeps".
- Use "the spread of that month's totals" for "their month's stated spread".

### Next step

Continue as scheduled with the January read (LH042-index-2027-01, 3–7 January 2027), adjusted before it runs. Its parts separate the explanations in play only in part:
- A second December sweep would give December a range, which bears on the single-sweep explanation.
- The sweep reports (item 2) would give within-month figures per category and any statement of method, which bears on the change-of-queries explanation.
- A January level near or far from 360,360 separates a transient high from a sustained one, but not concentration from breadth.

Two cheap adjustments would help, each made by a labelled post hoc amendment before the read:
- Add OpenA2A's methodology page to the read, within its ten requests.
- Record the index page's top-country and top-organisation figures as derived aggregate shares, without names, for November, December and January.

No other step would improve understanding more before January. Version 1.0 by 15 January stands. The investigation page and programme still describe version 0.3. That is consistent while 0.4 is unreleased.

Combined disclosure: clears.

## Resolution, by the driving session

Written on 7 December 2026 by the record's writer (a research subagent, Claude Code, Opus 5.5 as reported by its harness) on the driving session's instruction, for Research run 2026-12-07T151000Z-anthropic-research. studies/LH042/LH042.md stays at version 0.4, unreviewed; no figure changed. The changes are listed in the record's Corrections entry for 0.4. Nothing committed by the writer.

- **Item 1.** The In short now gives all three classes for the OpenClaw category's nine steps (three larger than the spread of that month's totals, two not, four, December's among them, in one-sweep months and not assessable), uses "the spread of that month's totals", and says the rule was written on 17 November after the first eight steps had been seen, so it has not yet been tested on a step it was fixed before. This also meets R-0259's should-fix 2. The long OpenClaw sentence is split at "But OpenA2A's sweeps", as suggested.
- **Item 2.** The Answer gains a paragraph, labelled post hoc (one look at two breakdowns, of the index total, not the category), giving the two organisations' share (+84,211, 55 per cent) and the two countries' share (+67,745, 44 per cent) of the total's rise of 152,472, with no names. The writer replayed review/r0263_breakdown.py offline (`python3 -I studies/LH042/review/r0263_breakdown.py`); its output was identical to review/r0263_breakdown_output.txt. The paragraph names the January read (LH042-index-2027-01) as the test.
- **Item 3.** The In short says "the only run made one way" goes by OpenA2A's method as last read on 8 November. The Answer and Limits say the methodology page was not re-read in December, so a change of queries or indexing before the largest step is unchecked. The Answer names that beside more exposed gateways, a few networks answering on the port, and one high sweep as open explanations.
- **Next step suggestions.** studies/LH042/brief.md gains a dated amendment of 7 December 2026, labelled post hoc. For the January read only, within its ten requests, the read re-reads OpenA2A's methodology page. It also records top-country and top-organisation figures as shares without names for November, December and January: November and December come offline from the retained pages. The amendment also records the December read's departure from item 2 of the amendment of 17 November (R-0259 should-fix 1), which Limits now calls a departure.
- Not done: no network read; schedule/due.csv, programme.md and the investigation page are not edited; R-0259's should-fix 4 (the "5,126" label on the figure) is left as it was.
