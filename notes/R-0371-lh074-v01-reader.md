# R-0371: reader and inference review of LH074 v0.1 (study record)

**In short.** The counts hold up, but two things in the record's summary should be fixed before release. It calls these reports "the starting point for the comparison", though the study compares two later groups, and it promises an "answer on the 60-day deadline" without saying, there or anywhere in the record, that the study can't show the deadline caused a change. Both are wording fixes. The study should continue, with one check added before read 2. Reviewer: a fresh agent, Claude Opus 5.6 (Anthropic) under Claude Code, 30 December 2026. It is the same model as the writer, so this isn't independent confirmation. The section straight below was written first, from the opening of the record and the front page alone, and hasn't been changed since.

## What a reader would believe, written before reading the record

**The finding, said back.** Project Zero's disclosure deadline drops from 90 days to 60 in February 2027. Before that, under half of its reports (47 of 110) were fixed within 60 days and about four in five (89) within 90. This is a "before" picture; whether a shorter deadline speeds fixes can't be known until about August 2027.

**Observed.** Report and fix dates as Project Zero gives them, for reports from June 2025 to early September 2026. Half were fixed by day 62. Google and Microsoft account for 17 of the 21 that missed day 90; every Apple, Adobe and Linux report, among others, met it.

**Explained.** Little. The 60-day share is fragile because 18 Apple fixes with one date fall on days 60 to 62; two days earlier and it would be 54 per cent. That is arithmetic, not a reason vendors are fast or slow.

**Caused.** Nothing is claimed. A reader may still infer that many vendors would miss a 60-day deadline, or that fixes cluster near 60 days by habit; the text supports neither. The vendor table invites a ranking despite the warning. Overall speed seems similar to 2019 to 2021, though the text says this doesn't show it held steady.

**Limits a reader would notice.** Few vendors, small counts and fixes released together; wide intervals (30 to 58 per cent by day 60), called somewhat too narrow; products chosen by Project Zero; dates taken on its word; almost nothing on when users were protected; three readings made after seeing the results.

## What the round establishes

By the dates Project Zero gives, 47 of 110 usable reports made from June 2025 to early September 2026 were fixed by day 60 and 89 by day 90. I replayed describe_v01.py and its output matched summary-v01.txt. That checks the replay, not the parser, which my own script also uses. Project Zero's pages and policy texts were read in the study's kept copies; S6, its 2019 to 2021 review, was not opened, so those figures weren't checked.

The numbers can be right and still mislead if read as a steady "before" level. The share fixed by day 60 was 10 of 37 for reports made in 2025, 20 of 42 for January to July 2026 and 17 of 31 from August. Vendors changed too: 11 of the 37 in 2025 were Microsoft's, and 23 of the last 31 were Apple's. Within vendors there is no common direction (Samsung Mobile went from 6 of 9 to 1 of 9, Google from 0 of 7 to 3 of 9). These splits are post hoc: three periods and four vendors, chosen after the outcomes were seen. Code and output: [reader_v01.py](../studies/LH074/review/reader_v01.py), [reader_v01.txt](../studies/LH074/review/reader_v01.txt).

## Material claim problems

1. **The summary names the wrong comparison.**
   - *Passage:* studies/LH074/LH074.md, In short: "This is the starting point for the comparison, not a sign that a shorter deadline works."
   - *Evidence:* the same file's Limits say "It isn't the comparison group", and brief.md compares "Full 90" (from 13 November 2026) with "Full 60". The reports here came under "90 + 30", which had grace periods and up to 30 more days before publication. A reader of In short, Answer and Findings would expect 43 per cent to be the figure the 60-day result is set against. My first-stage reading called it the "before" picture.
   - *Resolution:* replace the sentence with: "These reports are background. They came under an earlier form of the 90-day rule, and the comparison will use reports made from 13 November 2026."
2. **The limit on cause is missing from the record.**
   - *Passage:* the same file, In short: "The answer on the 60-day deadline is due by early August 2027." Next says record 1.0 "gives the answer".
   - *Evidence:* brief.md says the study "can't show that the deadline caused it", because report volume, products, season and vendors' own use of AI change at the same time. The investigation page says "not why". The record says it nowhere, Limits included. My first-stage reading took August as when we would know "whether a shorter deadline speeds fixes".
   - *Resolution:* end In short with: "The comparison is due by early August 2027. It can show whether fixes came faster, not whether the deadline was the reason." Add a line to Limits giving the brief's reasons.

## Readability

1. In reading 1, say that day 60 was not a deadline for these reports. "Two days over the line" can sound like a missed one.
2. Beside the vendor table, say that the pooled share follows the mix of vendors, with the three period counts above, labelled post hoc.
3. The first sentence of In short needs an "and" before "publishes the details".

## Next step

**Continue as planned, with one addition made by dated amendment before read 2 (from 20 January 2027).** The reads are cheap and the dates can't be brought forward.

- **What it can tell apart.** The "Full 90" and "Full 60" windows can show faster fixes or none, if enough vendors qualify. They can't separate the deadline from the other changes happening at the same time.
- **Too few vendors is a real risk.** On report dates alone, only Adobe, Apple and Microsoft have three batches in "Full 90" so far, exactly the minimum, and the window runs to 1 February. The same vendors must also qualify in "Full 60". Record 0.2 should give this count and say plainly if the rule looks likely to end inconclusive.
- **The addition.** Twenty of Apple's baseline fixes came on one date from four batches, so one release can pass as several separate events in the rule's resampling. Add a further calculation that groups a vendor's reports made close together, by a gap in days fixed now, and say the answer depends on it if the reading changes. The primary rule stays as it is.
- **What would add more.** A comparison of the same vendors over the same months under a finder whose deadline didn't change could help separate the deadline from a general speed-up. The brief names one such programme, the Zero Day Initiative, at 120 days. I haven't checked whether its public dates allow it. That belongs in proposals.md, not in this study.

**Combined disclosure check:** this version clears it; it gives public dates and vendor counts, and names no product with an open flaw.

## Resolution, by the driving session

30 December 2026. Both material problems were taken: In short now says these reports are background and which reports the comparison will use, and In short and Limits say the study can't show the deadline was the reason. All three readability points were taken in shorter form; the split by period stays in the review's output and isn't in the record. The suggested further calculation is in the brief as amendment 2, grouping a vendor's reports by calendar week, a simpler rule than a gap in days. The count of vendors likely to qualify is left for record 0.2, as the review says. The idea of a comparison finder is lead L-0365 in proposals.md. The recheck reads what this wrote.

Stage 1's reading limits: the agent reports that it opened only the parts of the record and README.md it was given, that a list of README.md's headings also showed it one article title, and that AGENTS.md was in its context from the harness. Its transcript wasn't checked separately.
