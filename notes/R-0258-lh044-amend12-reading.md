# R-0258: fresh reading of LH044 amendment 12

A fresh agent on Opus 5.5 (Claude Code), dispatched by Research run 2026-12-06T203000Z-anthropic-research. One reading of what the amendment wrote, not a chain. Commit read: 7baa178. Date: 6 December 2026. No network request was made. Nothing from read 5 was read; no read-2026-12-1* directory exists.

## What I read

- `git show 7baa178` in full: brief.md (amendment 12), LH044.md, investigations/ai-cost-and-spread.md, review/amend12_replay.py and its output.
- studies/LH044/brief.md: The panel, Measures (3), The comparison that matters, Missing evidence, Limits, What would leave it inconclusive, amendments 3 and 9.
- notes/R-0254-lh044-w04-reader.md (Next step, Resolution); notes/R-0255-lh044-w04-recheck.md (item 5, After the recheck); schedule/due.csv row LH044-amend-counting.
- review/interim_w04-output.txt (measure-3 lines); scripts/compare_reads.py (WALLS, UNKNOWN, DECLARED); panel/named.csv and panel/drawn.csv (ids, URLs, surfaces).
- notes/writing.md, Briefs and study records.

## What I checked and found

1. **The three things the row asks are done, and the counts are replayed.** (1) The threshold counts the three classes it names. (2) A held-then-reopened closing counts once as a held closing, and its reopening is a separate opening. (3) A named-against-drawn comparison within route on reads 5 to 13 is fixed, with code. The replay reran unchanged: `python3 -I studies/LH044/review/amend12_replay.py` gives output byte-identical to review/amend12_replay-output.txt. Section 2's eleven events, their compared/not-compared status and their holds agree line for line with the measure-3 lines of review/interim_w04-output.txt (record 0.1). Section 1's figures (14 and 36 of 161 at the baseline; 18, 23, 23, 20 at reads 1 to 4) match the amendment and LH044.md. 14 + 22 redirects = 36, as amendment 3 says.

2. **Labelling and reasons.** (1) is labelled post hoc whatever it decides, and (2) post hoc for reads 1 to 4. The writer says what it had read. Reason for (1): the threshold exists to keep out reads the network, proxy or robots servers failed broadly; the other three classes are the instrument's own fixed choices. That is argued from the rule's purpose, and it stands against the brief's text: Missing evidence lists `robots_redirect` as unknown while the inconclusive rule lists only three classes, and amendments 3 and 9 already treated read 1's comparison with the baseline as part of measure 3. The "What it does" paragraph follows the reason, not the reverse. The sensitivity view (every pre-set reading with and without the first comparison) covers both post hoc choices, since dropping the first comparison also covers the baseline-in-or-out question in (2). Every reading is "held" both ways to date; I checked this in section 3 of the output. The amendment says a reading that differs is labelled as depending on the post hoc choice. It does not say which view leads if they differ. That is adequate under the rules; leading with what both views share would be safer, for the record at 1.0 to decide.

3. **Comparison (3) is pre-specified.** Unit: the service at a read. Cells: stratum, class group, and route from the probe URL. I checked that class group is constant per service across all five retained reads, and that R01, R03 and R17 are pypi.org, registry.npmjs.org and proxy.golang.org. No cell depends on an outcome: the route is fixed from the panel files, and the code prints how many known service-reads went by another route (0 at reads 1 to 4). Statistic, interval (95 per cent percentile, 10,000 service resamples within group), seed, minimum five services, decision rule and the number of comparisons (three, A primary) are all fixed. The code matches: hold rule (next read known, not over threshold, egress unchanged or unread; only "holds" counts), threshold set, cells, bootstrap (no resample can have a zero denominator, since every service in a group has a known service-read), and the TEST_FROM filter (labels compared as strings from 2026-12-07; read 5 is labelled 2026-12-13 or later). No adjustment is made for three comparisons; A is named primary, which is enough.

   **Power was overstated, now corrected.** The dry-run widths are right: 65.4, 47.7 and 61.4 points. But the sentence "only a difference of the order of 25 points or more is likely to register" does not follow. Treating each interval as ±1.96 standard errors, and assuming it doesn't narrow (the interval resamples services, and walls mostly stand), a 25-point difference registers about one time in three in (A), the primary. Calculation and output:

   ```
   from statistics import NormalDist
   N=NormalDist()
   for name,lo,hi in (('A',-19.3,46.1),('B',-28.2,19.5),('C',-27.9,33.5)):
       se=(hi-lo)/(2*1.96)
       print(name,'width %.1f'%(hi-lo),'SE~%.1f'%se,'50%%-power diff %.0f'%(1.96*se),
             '80%%-power diff %.0f'%(2.80*se),'power at 25 pts %.2f'%(1-N.cdf(1.96-25/se)))
   ```
   ```
   A width 65.4 SE~16.7 50%-power diff 33 80%-power diff 47 power at 25 pts 0.32
   B width 47.7 SE~12.2 50%-power diff 24 80%-power diff 34 power at 25 pts 0.54
   C width 61.4 SE~15.7 50%-power diff 31 80%-power diff 44 power at 25 pts 0.36
   ```
   This is approximate: more reads may narrow the intervals a little. I rewrote the sentence (Changes). "No difference found" is kept from reading as absence, and (B)'s two outcomes are stated correctly.

   Two smaller points, fixed in wording. One named mirror (M02, Ubuntu's archive) is plain HTTP, so "named mirrors go by the proxy" was not quite true. The named archive cell mixes 8 page probes with 14 API probes, while every drawn repository probe is an API, so surface and User-Agent are not held fixed; the limits sentence now says so.

   Advisory, not must-fix. (a) The script treats consecutive retained reads as consecutive and names them by index. If a weekly read is ever missed, a change across the gap would be counted as an event, names would shift, and the final-read rule would misfire. The brief says a missed read is missing, not filled. If that happens, a dated amendment before the next read is replayed should say how a gap counts, and the script would need a matching fix. (b) A closing whose next read is `robots_disallowed` is "unknown" in the code; the text says only "must be known". It counts on neither side either way, so no reading is affected.

4. **Consistency.** The edited sentences in LH044.md (Answer, Findings Measure 2 and the PubMed finding, Limits, Next, Corrections) and the investigation page's clause say what the amendment fixed, label the threshold rule as fixed after the counts were seen, and change no figure. LH044.md's "so only a large difference would register" agrees with the corrected power sentence. No absolute is outside its window: "no closing has yet held" is scoped to the counts to date under the alternative counting. programme.md (line 105) still says "with amendments on counting rules due before read 5"; that is now out of date. It is outside what I may edit, for the driving session.

5. **Wording in Next.** LH044.md's Next says the reopening counts as "a separate opening" without "if it holds". The PubMed finding just above says it, so I left it.

## Changes made

All in studies/LH044/brief.md, amendment 12 (3):
- The power sentence now reads: "So only a large difference is likely to register. On the dry run's widths, if they don't narrow, a difference of 25 points would register about one time in three in (A) and (C) and about half the time in (B); about four times in five needs some 35 points in (B) and 45 in (A) and (C) (a normal approximation, kept in notes/R-0258). "No difference found" is not an absence."
- "named mirrors go by the proxy" became "named mirrors go by the proxy, all but Ubuntu's archive (M02, plain HTTP, too few for a cell)".
- The limits sentence now lists "the probe's surface and User-Agent (8 of the 22 named archive probes are pages; every drawn repository probe is an API)" among what one route does not hold fixed.

No rule, cell, statistic, figure or code changed. LH044.md and the investigation page are unchanged.

## Disclosure

Under schedule/research-safety.md: nothing here creates a hazard. The amendment and replay are counting rules over already-retained classes, with no new request, no host list beyond the panel's own public services, and no mechanism described at working level.

## Verdict

Cleared, with the three small corrections above to amendment 12's text. Advisory for the driving session: update programme.md's "amendments on counting rules due before read 5", and note the missed-read edge case in the script.
