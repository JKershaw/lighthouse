# R-0274: reader review of the GH Archive missing-pushes piece, stage one

Read only articles/gh-archive-missing-pushes.md, articles/short/gh-archive-missing-pushes.md and README.md's opening, on 7 December 2026. No disclosure concern arose.

## What a reader would believe, written before reading the record

**Principal finding, said back.** GH Archive's hourly files of GitHub's public events, which Lighthouse had treated as complete, were all present and non-empty in the hours sampled, but from September to early December 2026 many held no pushes, new branches or deletions at all: about a third of sampled files to 7 November (two thirds after mid-October), and about two thirds of a different set of hours in November and December. So a file that arrives is not necessarily whole.

**Observed.** Counts of event kinds, by minute, in 568 sampled files; the three kinds vanishing together, in runs; pushes often stopping partway through an hour; other kinds thinner too; earlier in 2026 the reverse, with non-push kinds dwindling and pushes near 98 per cent.

**Explained.** Nothing. An hourly-budget shape is offered as a post hoc guess, weakly tested on later files and declared unsettled.

**Caused.** No cause is claimed. A reader would still come away believing, as the piece's stated interpretation, that GitHub had pushes these files lack, and that something in GitHub's feed or GH Archive's collection dropped them; the falling push medians may read as a trend although the hours differ.

**Limits a reader would notice.** Four hours of 24 a day; the second sample uses other hours, so time of day and season are mixed; no independent count of GitHub's activity; GH Archive's issue tracker unread; January to August rests on 16 noon files; nothing here concerns AI systems.

## Stage two: against the record

Read on 7 December 2026: studies/LH046/ (LH046.md 0.4, brief.md with amendments 1 and 2, searchlog.md, data/results.txt, data/hours.csv and the re-check's hours.csv, review/recheck/december-output.txt; review/piece/ not opened), the LH046 lines of investigations/ai-cost-and-spread.md and programme.md, P-0072, and issues #65 and #66 as the record describes them. Reviewer: a research subagent in Claude Code (Claude Opus 5.5). The figure was checked by its text and against the record's figure; it could not be rendered here (the local SVG converter failed), so light and dark were not seen. Calculations: studies/LH046/review/reader/r0274_check.py and r0274_check-output.txt (replay: `python3 -I studies/LH046/review/reader/r0274_check.py`); every comparison in them was chosen after reading the record's outputs, so they are post hoc, four comparisons.

### What the round establishes

Every count in both pieces checks against the record and its outputs (90 of 272; 26 of 176; 64 of 96; 79 of 116; runs of 16, 29 and 18; 9 of 29 days; 33, 29, 28 and 5 of 37; medians 124,358, 61,826, 35,700, 7,770; 0.64 and 0.53; the August 97.6 and 97.9 per cent). The observation stands: in the hours sampled, the files were present and non-empty, and pushes, new branches and deletions were absent together, in runs, from 90 of 272 and then 79 of 116. The pieces keep files distinct from GitHub, label the budget reading post hoc, and claim no cause. The reader's stage-one summary matches the record, except where noted below.

### Material claim problems

1. **"The rest thinned too" names one baseline and suggests a second, separate loss.** Passage: full piece, heading "The rest thinned too" and "But those kinds were thinner as well ... (0.64) ... (0.53)"; short form, "and the rest of the feed had thinned too". Evidence: the 0.64 and 0.53 are against September only (december-output.txt, comparison 2). Against the two August noon files the same four kinds stood about 14 times higher in December (median 2,896 per file against 212 and 189; r0274_check-output.txt, section 4). On the same day, hours without pushes held *more* of them than hours with pushes (14 October, 4,199 against 3,069; 26 October, 2,724 against 1,737; record finding 6). And the largest of these counts in files without pushes from 1 September to 14 October were 33,058 to 64,843, one at each hour of day (5 September 00:00: 30,009 pull request events, no pushes). A reader comes away believing a once-whole feed lost pushes and, as well, faded overall. The counts fit at least as well with the mix of kinds swinging inside what the files carry, in both directions through 2026. Neither reading is shown. Resolution: say "thinner than in September", add the August comparison and the same-day comparison, and replace "too" in the short form with a phrase such as "and the other kinds rose and fell as well". The record's finding 15 can stay as it is.

2. **The opening and "Earlier in 2026" imply that the files before September were a whole baseline.** Passage: full piece, "Pushing ... is what these files used to be mostly made of"; "It was everything else that fell away." Evidence (reviewer's post hoc reading, one comparison): 15 of the 16 January to August noon files held between 153,453 and 170,586 events. In the same period non-push events fell from 39,027 to 3,596, and pushes rose from 115,695 to 166,990 (r0274_check-output.txt, section 1). A near-constant total while the mix swings is what a ceiling on each file would also produce. The piece's "counts of what the files hold" covers this in letter, but the reader is invited to date the trouble from September. Resolution: add one sentence to "Earlier in 2026" saying that the total per noon file stayed within about 153,000 to 171,000 in 15 of 16 files while the mix swung. Label it post hoc, and say that no period read is shown whole. A test belongs on hours not read, for example the other hours of January to August (proposals.md).

None else. The budget passage gives its test and says it settles nothing.

### Readability

- Full piece, "29 of those had them from the first minute, and four started partway through": add that one of the 29 stopped and resumed. Otherwise 28 of 33 a paragraph later looks like an arithmetic slip.
- Short form: give the hours ("00, 06, 12 and 18 UTC") once, so that "four other hours" has a referent.

### Next step

Issues #65 and #66 retest post hoc descriptions on more GH Archive files. They cannot say where the events are lost. P-0072, a reading of GitHub's public events endpoint at preset hours beside the same hours' files, can place the loss in one direction only. Push events in the endpoint during minutes whose file has none would put the loss at or after collection. Their absence is weak, because the endpoint serves only its latest few hundred events with latency up to hours (searchlog.md). It can read only hours from now on, not September to December. It needs a network allowance and a terms check. To make it worth its cost, the brief should fix before reading: what each outcome means; the endpoint's mix of kinds per page (this tests problem 1's trade-off reading); and what happens if the absences have ended by the read. A cheap step from the archive alone would also help: a fixed sample of other hours of January to August, to test whether the file total was capped (problem 2). It can be fixed now and read on data not yet seen. The issue tracker remains the cheapest decisive source if a route opens.

Combined disclosure check (research-safety.md; pieces, record, figure and caption): **clears**. The pieces give aggregate counts of a public archive. The mechanism is named only as an unattributed guess. No host or system beyond the archive is pointed to.

## Resolution, by the driving session

Research run 2026-12-07T203000Z-anthropic-research, 7 December 2026 (evening). Both material problems accepted.
1. "The rest thinned too": the heading is now "The rest of the feed: thinner than in September, fuller than in August"; the paragraph says the 0.64 and 0.53 are against September, adds the August comparison (median 2,896 a file in December against 212 and 189, other hours of day; this review's r0274_check-output.txt, section 4) and the record's finding 6 that on the whole days read hours without pushes held, if anything, more of the other kinds; and it says the mix swung both ways, so the files don't show a once-whole feed fading. The same-day figures are given without numbers, since this review's subset (3,069 on 14 October) and the record's finding 6 (2,119) differ in how files with pushes are grouped. Summary and short form changed to match.
2. Baseline before September: one sentence added to "Earlier in 2026", labelled as noticed after the counts, a single untested comparison: 15 of 16 noon files held 153,453 to 170,586 events while the push share rose, also what a cap on each file would look like, so the earlier files are not shown whole either. The opening's 1 October example stays; it states a count. A test on unread January to August hours goes to proposals.md beside P-0072.
Readability: the stop-and-resume hour is now said. The short form's hours of day were left out to keep it near 250 words.
