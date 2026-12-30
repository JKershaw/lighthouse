title: Evidence review of LH074 record 0.1, how fast Project Zero's reports were fixed before the 60-day deadline
kind: review
date: 2026-12-30
reviewer: a fresh Claude Code review subagent, Claude Opus 5.6 (claude-opus-5-6) as its harness reports it, not independently checked. Model disclosure: Anthropic, whose model wrote the record and this review, competes with Google, whose Project Zero supplies the data and which is one of the vendors counted
reviewed: studies/LH074/LH074.md version 0.1, at commit 0c85c00
verdict: eight passages had to be fixed, no headline share changed; all resolved the same day (below)

**In short.** The main figures hold: a separate count from the kept pages gives the same 47 and 89 of 110, the same median day of 62 and the same table of vendors. Eight passages need mending. Two state something the pages contradict: one fix reached a first known device 21 days later, not the same day, and the youngest report was 110 days old, not 105. The others are wordings that go further than the evidence, or leave out something a reader needs, including how long Google's own late fixes took. This is a review contribution by another copy of the model that wrote the record, not independent confirmation.

## What was checked

- **Recount.** [evidence_v01.py](../studies/LH074/review/evidence_v01.py) reads the two kept pages with its own parser and imports neither study script; its output is [evidence_v01.txt](../studies/LH074/review/evidence_v01.txt). It agrees on the counts, shares, vendors, batches, late fixes, unfixed reports, and every figure under Limits and in the three post hoc readings. Resampling with two other seeds gives 29 to 58 per cent by day 60 and 69 or 70 to 90 by day 90, which fits the record's intervals. The exceptions are below.
- **Replay.** `analyse.py --read 1` and `describe_v01.py` reproduce the committed outputs exactly, and the self-test passes. Both pages match the hashes in the fetch log. The brief and `analyse.py` are unchanged since the brief was fixed (1472a21).
- **Group and exclusions.** The dates, the two rows left out, the misprinted report date and the 90 against 98 day interval are as described. The misprinted report appears on two identical rows, and counting it once is right. The one blank row on the 2025 page is a placeholder. No fix date comes before its report or after its page's update date.
- **Project Zero's 2019 to 2021 figures.** One one-off read of S6 through `lh_fetch.py`, 2026-12-30T15:14:35Z, HTTP 200, 56,930 bytes, SHA-256 1900469a22b9e1e719e9d21cde6930eeb5e31293f15a10d88d51051e028ecc12; no copy kept. The page (10 February 2022) counts fixed bugs only, and gives 294 of 346 by day 90, printed as 84 per cent, 34 in the 14-day grace period, 18 later and a mean of 61 days. The record has these right, and 294 of 346 is 85 per cent.
- **Policy pages.** The dates, the rule that the policy on the report date applies, and the statement that Project Zero asked some vendors before the change agree with the kept copies.
- **Safety.** The record, its summary file and this review's output name no product with a flaw still open.

## Must be fixed

1. **From fix to user: a date was missed.** Passage: "The pages give a "First Known User Device Protected" date for 26 of the 107 fixes, always the day of the fix. For the rest it is not given".
   - Evidence: a 27th fix has a date with a note after it, "2025-10-28 (Samsung S24 Ultra)". The fix is dated 7 October 2025, 21 days earlier. `analyse.py` can't read a date with a note and drops it without saying so. The other 80 say "Unknown".
   - Proposed: "The pages give a "First Known User Device Protected" date for 27 of the 107 fixes. For 26 it is the day of the fix. For one, from Samsung Mobile, it is 21 days later; the page adds a device name to that date, so analyse.py missed it and the evidence review found it by hand. The other 80 say "Unknown", so this says little about how long users waited."
   - The script needs a dated amendment before record 0.2, or the same rows will be dropped again. The measure is description only, so no share or rule is touched.
2. **The age of the youngest report.** Passages: "All were at least 105 days old on 22 December, the current page's date" and "The group's age rule was met: its youngest report was 105 days old, against the 104 required."
   - Evidence: the youngest was reported on 3 September 2026 and was 110 days old. The figure 105 is the age of the window's last day. The brief also counts age "to the page's own "Most recent update" date". The 2025 page's is 17 March 2026, and by that date four of its reports were 96 to 102 days old. All four are shown as fixed, so their place in every share is settled.
   - Proposed, Answer: "All were at least 110 days old on 22 December, the current page's date."
   - Proposed, Method: "On the current page's date the youngest report was 110 days old, against the 104 required. The 2025 page was last updated on 17 March 2026, when four of its reports were 96 to 102 days old. analyse.py counts every age to the current page's date, so it didn't flag them. All four were already fixed, so no share changes."
3. **Google's late fixes are missing beside Microsoft's.** Passage: "Microsoft's seven late fixes came on days 92 to 103."
   - Evidence: Google's seven came on days 95, 98, 140, 195, 199, 199 and 201. Google has five of the six fixes after day 104; Meta has the other, on day 148. Giving only Microsoft's range reads easier on Google than the pages do.
   - Proposed: "Microsoft's seven late fixes came on days 92 to 103. Google's seven came on days 95 to 201, five of them on day 140 or later."
4. **Whose software.** Passage, In short: "finds security flaws in other companies' software".
   - Evidence: 16 of the 110 reports went to Google, and the kept FAQ says Project Zero reports flaws in Chrome, Android and other Google software.
   - Proposed: "finds security flaws in software made by Google and by others".
5. **How the number of reports moved.** Passage: "Thirty of the 112 reports date from August 2026, and the numbers rose further in the autumn."
   - Evidence: the current page has 30 reports for August, 11 for September, 23 for October, 32 for November and 60 for December up to the 18th. They fell first, and passed August's number only in November.
   - Proposed: "Thirty of the 112 reports date from August 2026. The number fell to 11 in September, was 32 in November and reached 60 in December, by 18 December."
6. **What will test the first post hoc reading.** Passage: "The first two readings are carried by the brief as it stands: its rule compares within vendors, resamples batches and drops each vendor in turn."
   - Evidence: that rule limits how far one vendor or batch can move the answer. It doesn't try any day but 60, so it won't show whether the answer turns on where the line falls. A batch is one product and report date, and Apple's 20 fixes of 26 October come from four batches, so resampling batches doesn't treat one release as one event either.
   - Proposed: "The brief carries the second reading in part: its rule compares within vendors, resamples batches and drops each vendor in turn. It doesn't treat fixes that share a release date as one event, and it doesn't try any day but 60, so the first reading isn't tested as the brief stands." Then either name the amendment that will test it, fixed before any "Full 90" or "Full 60" outcome is read, or say that none will.
7. **The comparison with 2019 to 2021 leaves out the trend.** Passage: "Close to Project Zero's own figures for 2019 to 2021", with "a mean of 61 days".
   - Evidence: the same page gives yearly means of 67, 54 and 52 days, and presents the fall as its main finding. The brief records 52 for 2021. Ours is 64, close to the three years pooled and 12 days above the last of them.
   - Proposed: add after "a mean of 64 days": "Project Zero's mean fell over those years, from 67 days in 2019 to 52 in 2021, so ours is close to the three years together and slower than the last one." Extend the last sentence to "so this doesn't show that vendors' speed stayed the same, or that it slowed."
8. **How many post hoc views were tried.** Passage: "With each of the 14 vendors weighted equally the shares are 41 and 79 per cent."
   - Evidence: `summary-v01.txt` also has the seven vendors with five or more reports weighted equally, at 54 and 82 per cent, and the share by ten different days. AGENTS.md asks for the number of comparisons. The unreported weighting points the other way at day 60: the 41 per cent gives five vendors with one or two reports each as much weight as Apple.
   - Proposed: "With each of the 14 vendors weighted equally the shares are 41 and 79 per cent; with only the seven that have five or more reports, 54 and 82." And in the heading's paragraph: "They come from the views printed in summary-v01.txt, which include the share by eight days besides 60 and 90 and two ways of weighting vendors."

## Optional

- "Resampling whole batches gives 30 to 58 per cent" should say these are 95 per cent intervals, and that shared release dates make them somewhat too narrow.
- S6's publication date, 10 February 2022, belongs beside its figures. Its hash has differed on all three reads at the same length.
- In short could say "of 110 usable reports", since Project Zero made 112 in the window, and one more with a misprinted date.
- "The pages don't say which reports had one" is true of these rows. The 2025 page's open table does have a "Grace Period Requested?" column, now empty.
- The misprinted report's two identical rows could be mentioned in Limits.
- On the older page Google fixed 53 of 56 bugs by day 90, against 6 of 16 here. The record rightly doesn't make the comparison: the products differ and the count is small. If it is ever made, it is one more post hoc reading.

## Tone towards Google

Apart from points 3 and 4, both of which leave out something about Google, the record is even-handed. It says the vendor table isn't a ranking, gives Google's low counts openly, says both rows left out are Google's, and shows what they could change. Nothing in it is harsher than the pages allow.

## What could not be checked

- Whether Project Zero's fix dates are right, whether Apple's 26 October fixes were one release, and which reports had a grace period. No issue page or bug tracker was opened.
- The state now of the report the 2025 page shows as unfixed.
- The pages as they stood on 29 December, since those copies weren't kept, and sources S7 to S9, which the record doesn't use.

## Resolution, by the driving session

30 December 2026. All eight points were taken, mostly in the proposed words. Points 1 and 6 also led to amendment 1 in the brief: the parser now reads a date with a note after it, and record 1.0 will show the comparison at days 55 and 65 as description. The amendment was made after the baseline was seen and before any outcome of the two compared windows was read. Five of the six optional points were taken; the note on the empty "Grace Period Requested?" column was not. The recheck reads what this wrote.
