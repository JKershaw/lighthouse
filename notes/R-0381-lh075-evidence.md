title: Evidence review of LH075's record 0.1 and the notices drafted from it
kind: review
date: 2027-01-01
reviewer: a fresh Lighthouse review agent, Claude Code on Claude Opus 5.6 (claude-opus-5-6, as its harness reports)
verdict: the figures and the primary reading stand; seven must-fix points, all wording or a missing file; seven optional

# R-0381: does LH075's evidence carry its record and notices?

**In short.** I recomputed every test with my own code and got the record's figures. The primary reading, no step of 10 points or more, holds on the primary, on check 5 and under a worst case for late dates. I found no measurement fault that would explain why so few libraries pass. The record's own account of that needs correcting, and the drafted notices say too little about the failed date check and leave out a test that goes against LH014's reading.

**Time.** 2027-01-01, 15:20:30 to 15:24:43 UTC (`date -u`).

## What I read, checked and did not check

**Read in full:** LH075's brief with both amendments, the record, the notices, sources.md, every script except probe.py, the kept outputs, the files in review/, and schedule/research-safety.md. **Read in part:** LH014 (Answer, post hoc readings, Next), LH072 (Answer, Findings), LH070 (opening), LH011 (opening, and its kept data), the two forms of Rarer further down, both gates, and "Briefs and study records" in notes/writing.md. The repository's AGENTS.md was in my context from the start.

**Recomputed** ([code](../studies/LH075/review/evidence_checks.py), [output](../studies/LH075/review/evidence_checks.txt); offline, about three seconds, importing nothing from the study's scripts): the bands, the draw, the qualifying releases, the shares, the primary, checks 1 to 5, both second tests and the description. Every count and point estimate matches. My interval ends, from another random generator, are within 1.2 points of the record's and give the same reading every time. The same code gives the published 26 of 37, 25 of 52 and 9 of 35, and LH014's shares on the day before a release (61.8, 50.5 and 31.2 per cent). Running `analyse.py` again gave `data/output.txt` unchanged. The log has 159 queries, none failed, and 1.40 billion rows. The commits put the script changes before the counts, and the counts before the record.

**Not checked:** anything online; whether ClickPy's copy is complete; whether a version was first fetched later than it was uploaded, beyond the dates `pypi.projects` holds; the literature search; the gate's own reading. I ran one agent's review and am the same model as the writer.

**Against the brief's rules.** The primary's reading, the "not settled" at 45 per cent, the two second tests and the top 50's low power are each stated as the brief's tables require. All the checks are reported. Amendment 2's points 1 to 6 are met, except as M2 and M3 say. The limits run in the right direction: a late date does make passing easier.

## The low pass rates: what I could and couldn't rule out

All of this is post hoc, about 25 comparisons, and none of it changes the primary. L-0351's recount is what could test it.

**Ruled out, on the kept files:**
- **Missing rows or days.** Every library has rows on all 50 days, and no release lacks day 1 or 2. Daily requests were typically 1.2 to 1.3 times September's, and no day's total fell more than 11 per cent below the same day a week before.
- **Versions left out of the query, or folded into `~other`.** Every release has counts from its day 0, by the writer's script, which I read. A version missing from the query's list would have shown up here.
- **Version order and older branches.** My rule is written differently and finds the same 2,246 releases.
- **Pre-releases.** They count in the total but not the share, as in LH014. Leaving out every library with one since September gives 22 of 176 and 39 of 293.
- **Many releases by one library.** Libraries with one release pass in 12 of 89 and 19 of 146.
- **Late dates hiding a step.** If every release in ranks 501 to 5,000 were dated one day late, its true days 1 and 2 would be those read as 0 and 1. Then 33 of 344 pass, and the difference is 2.9 points (-2.5 to 8.5): still no step of 10.

**Different libraries don't explain it.** Of the 31 libraries in ranks 51 to 500 that released in both periods, 14 passed in the published data and 5 pass here. Their median day-1 share went from 47.3 to 32.2 per cent, and it fell in 25. At the top, 11 of 18 passed then and 6 now.

**What fell is mostly the new version's early take-up, not the share the old one held.** On the day before a release the typical library's newest version held 44.7 per cent in ranks 51 to 500 and 41.4 in ranks 501 to 5,000, against 50.5 and 31.2 in the published data. By day 2 the new version was 11.2 and 14.1 points short of that, against 5.2 and 3.0.

**The change in the log may be part of it.** In the published data, 23 releases in ranks 51 to 500 had both deciding days after 24 August, when metadata requests had gone. Two reached half. Of the 16 libraries among them with earlier releases, 5 passed on those and 1 on these. That is few, and chosen after the fact, but it is what a change in the log would look like and a fault in this study's reading wouldn't.

**Not ruled out:** a loss by version inside ClickPy's table. The totals check covers one library, and totals can't show a version counted as another. Nor can I separate the log's change from the season.

## Must fix

**M1. The record cites a file that doesn't exist.** "the totals agree to the row ([output](review/totals_check.txt))". Only `totals_check.py` is there. I ran it: four jsonpickle days, all equal. Save its output under that name.

**M2. Method doesn't say how the study went on after stage 4 failed.** Amendment 2 says the record's "Answer and Method say so": that it continued by decision, and that this was the second date test replaced. Method says only that stage 4 failed. The Answer's "under a changed check, before any share was read" also leaves out that the dates' own figures were known. Add to Method, after "stays recorded so", and to the Answer's first limit:
> "The study went on because a horizon gate decided it should, not because a check was passed. The gate's new test of the dates used figures it already knew, so it couldn't fail. It was the second date test replaced."

**M3. The main notice makes the failed check sound better than it was.** "The study went on after its first check on release dates failed by a hair, under a stricter rule set before any share was read." It wasn't the first: `pypi.projects` had already failed as a source of dates. The rule that replaced stage 4's was looser and was known to pass. What was added is check 5. Proposed:
> "Two of our tests of the release dates failed, and the study went on by decision, under a changed test we already knew the dates would meet. We also required the same answer from the libraries whose every date a second source confirms, and got it. All this was settled before any share was read."

**M4. The notices give only the second test that suits them.** For LH014 and the full piece they report the share on the day before (3.3 points, not supported) and leave out the other. LH014's reading has two halves: the bands differ mostly in how much follows the newest version, and less in how fast a new one arrives. The second test bears on the second half, and it came out above zero. Proposed:
> "Two tests on the new releases don't bear that reading out. The share held the day before a release differed by 3.3 points between the two lower bands, from 3.4 the other way to 8.9, so a difference there isn't shown, though a small one isn't excluded. And where that share was at least half, new versions had taken less of it by day 2 further down: 0.52 against 0.64, a difference of 0.12 (0.01 to 0.28), which supports slower arrival."

**M5. "No gap of 10 points" can be read as a statement about the shares themselves.** It is about how many libraries pass. The typical library's day-1 share does differ by more than 10 points: 27.8 against 17.2 per cent, 10.6 points (7.2 to 13.9, my interval, post hoc). Both the record's In short and the main notice say "no gap of 10 points or more between libraries", then that a typical new version holds a smaller share. The In short also leaves out that the answer depends on the line. Proposed for the In short:
> "we find no gap of 10 points or more in how many libraries pass: about one in eight does among those ranked 51 to 500, and about the same among those ranked 501 to 5,000. With the line at 45 per cent instead of half, that isn't settled. A typical new version does hold a smaller share further down, 17 per cent of downloads on its first full day against 28."

Use "no gap of 10 points or more in the share of libraries that pass" in the notice and in the replaced summary clause.

**M6. The account of the low pass rates is partly wrong, and its basis isn't kept.** "New versions mostly take their early share on day 1, as in the published data, and it is simply a smaller share" has no output behind it, and misses that new versions now fall much further short of the share held the day before. "the lower bands' libraries are mostly different" is true but reads as an explanation, and the same libraries fell too. The first bullet's check also compares two reads of one table, so it shows that no version was left out, not that the table is right. And the number of comparisons isn't given, which the brief requires. Proposed, in place of the third bullet and the sentence after the list:
> "- The same libraries fell too. Of 31 in ranks 51 to 500 that released in both periods, 14 passed then and 5 now. By day 2 a typical new version was 11 points short of the share held the day before its release, against 5 in the published data ([the evidence review's output](review/evidence_checks.txt)).
>
> We found no counting fault, and we don't know the reason. These readings were made after the result, about 25 comparisons with the reviewer's. The first check shows that no version was left out of our query, not that ClickPy's table is right."

**M7. "More libraries passing at the top" is false as a count.** It is in the replacement for both summaries. Nine passed at the top, 26 and 40 below. Say "and a larger share of libraries passing at the top". In the main notice, "9 of 23, more than in either group" needs "a larger share than in either group".

## Optional

- **O1.** Limits could say how much late dates could matter: with every release in ranks 501 to 5,000 taken as one day late, the reading stays the same (2.9 points, -2.5 to 8.5; post hoc).
- **O2.** Libraries without every date confirmed pass in 3 of 34 and 12 of 81, the other way round from the confirmed ones. That is the direction the late-date limit warns of, though few libraries (-6.0 points, -17.6 to 6.5; post hoc).
- **O3.** "about one in eight passes half within two days in each": 11.6 per cent is nearer one in nine. "About one in eight and one in nine" is exact.
- **O4.** "One library the brief sets apart fell in ranks 51 to 500": it is litellm, which the brief names. Naming it is clearer, and discloses nothing new.
- **O5.** The Answer's "no interval" beside 27.8 and 17.2 could take the one above, labelled post hoc.
- **O6.** The list of other places leaves out at least three texts that also say the lower bands haven't been recounted or aren't established: Two days for most, LH070 and LH072. That stays true of April to August, so a line saying they were looked at and left would do.
- **O7.** Stage 2 rests on four libraries, one in each lower band. The Method could say so.

## Labels and disclosure

The record labels its after-the-fact readings post hoc, apart from the missing count of comparisons (M6). The point about little room for a 10-point gap says it was made after the result.

**Combined disclosure: clears.** Public daily counts by library and version, of the kind LH011 and LH014 already published. I checked that what is left out of the files discloses nothing about the packages LH066 withheld. The record doesn't name any library as slow to take a fix.

## Verdict

**The evidence supports the record's answer.** Seven things must be fixed, M1, M2 and M6 in the record, M3, M4 and M7 in the notices, and M5 in both. None changes a figure or a reading, and none needs a new query.
