# LH076 part 1: the census, 31 December 2026

**In short.** We searched each of the 31 members of the European Data Protection Board by the brief's fixed steps and found one that publishes a monthly count of breach notices: Spain. Six more could not be read, so at most seven could have shown a series, and that is not a ceiling. Fewer than four were found, so under the brief part 2 does not go ahead; whether the study stops is the gate's decision (LH076-gate, Research). **The pass broke the brief's spending stop.** The brief stops the first pass at $3.50 and gives part 1 $5 including the check; the pass cost about $6.38, and it went past $3.50 somewhere between the 17th and the 20th authority in the frame's order. The check on the codes was not run, so 0 of 31 codes have been checked. Unreviewed working material, not a finding.

## What was done

Row LH076-census, Watch run 2026-12-31T141000Z-anthropic-watch, under protocol 0.1 of [the brief](../brief.md), with no amendments. One coder did the whole pass from 14:15 to 14:35 UTC on 31 December 2026 (first and last logged search or request): Claude Opus 5.5, as a subagent of that run, under Claude Code, provider anthropic. It ran 93 of the 93 allowed searches (WebSearch, standard mode; [searches.csv](../data/searches.csv)) and made 39 of the 124 allowed page requests through [scripts/read.py](../scripts/read.py) with `access='oneoff'`, 28 of which answered HTTP 200 ([fetchlog.jsonl](../data/fetchlog.jsonl)). No body is kept in the repository, and the coder deleted its scratch copies once coding was finished. The codes are in [census.csv](../data/census.csv). This checkpoint's writer, the run's driver (Claude Opus 5.5), read the coder's hand-back and the CSVs. It opened no page.

## The classes (observation, from census.csv)

`python3 -I studies/LH076/scripts/tally.py census` printed:

```
{'counts': {'monthly': 1, 'part': 0, 'other counts': 7, 'none found': 17, 'unreadable': 6, 'not searched': 0}, 'monthly_found': 1, 'monthly_if_every_unread_one_did': 7, 'monthly_found_prior_knowledge': 1, 'part_2': 'stop: fewer than four found, but unread ones could change that'}
```

- **monthly (1):** Spain (29, prior knowledge), with 22 months held. The authority's index lists a monthly report for every month from January 2025 to November 2026 except September 2025. Two of them were opened, so under the brief's index rule the listed months count as held:
  - November 2026, which prints 1,771 notices and a table of monthly totals from November 2025 on;
  - October 2025, which prints 289.

  The brief's prior knowledge gives 287 for October 2025; in the November 2026 table, 287 is February 2026's figure. That difference is for part 2 or the record to settle from the pages.
- **other counts (7):** Belgium, the Czech Republic, Estonia, Hungary, Latvia, Luxembourg and Malta, all with yearly totals only.
- **unreadable (6):**
  - Austria and Poland: robots.txt couldn't be reached.
  - Lithuania: the first request answered 403.
  - Denmark: the statistics page says its chart can show counts by month, but the chart is on a subdomain whose robots.txt couldn't be reached, and no figure is in the page received.
  - France: robots.txt refuses both links to CNIL's own dataset on data.gouv.fr, so whether the file has one row per notice is not known.
  - Iceland: the statistics page on the government portal answered 404.
- **none found (17):** Bulgaria, Croatia, Cyprus, Finland, Germany (federal commissioner only), Greece, Ireland, Italy, Liechtenstein, the Netherlands (prior knowledge), Norway, Portugal, Romania, Slovakia, Slovenia, Sweden (prior knowledge) and the EDPS. "None found" describes this search, not what an authority publishes.

## Departures and judgement calls (to settle at the gate)

1. **The spending stop was passed** (derived). `harbour/hb tokens` prices the coder's transcript at $6.38 at list rates, with output tokens estimated from characters. The driver also summed the transcript's usage in order, by searches, and got a total of $7.61 with a different output estimate (script kept in the run's scratch directory, not here). By the first figure scaled, $3.50 was reached while the 20th authority (Luxembourg) was being searched; by the second, while the 17th (Latvia) was. The brief says that at $3.50 the coder finishes the authority in hand and lists the rest "not searched". So roughly authorities 18–31, or 21–31, including Spain and Sweden, were coded after the stop. The driver gave the coder the stop but did not monitor its spend while it ran. The pass was not cut off, and that was the run's failure, not the brief's.
   - On the brief's strict reading (derived from census.csv), the stop at the 17th gives 0 found and 18 if every unread or unsearched one published; the stop at the 20th gives 0 and 16. Taking all 31 codes as made gives 1 and 7.
   - The gate closes on every reading. The readings differ in what the record can say. Under the strict one, Spain's series is not part of the census, though the brief already knew of it.
2. **The check on the codes was not run** (0 of 31 checked). Part 1's $5 includes the check, and that money was already spent. The brief foresees money running out during the check ("the record says how many codes were checked"). Here it ran out before the check began. The sample the check would have drawn is `random.Random(76).sample(ids, 6)` over the 24 authorities coded neither monthly nor unreadable: 16, 20, 17, 9, 13 and 3 (derived, not yet used).
3. **Codes resting on the coder's readings, for the checker or the gate:**
   - Counts that fall only before 2025 (Germany, Liechtenstein, Romania) were coded "none found", not "other counts", taking that class to need figures inside the window.
   - Ireland's, Slovakia's and the EDPS's own results with counts were dated outside the window, and were not opened.
   - Iceland's pages on island.is were taken as the authority's own site.
   - Sources off the authorities' own sites were not opened: Croatia's reports on the parliament's site, the Dutch statistics office's tables, Slovenia's reports in the national library, and an Estonian statistics address seen only in a search summary.
   - For Norway, secondary reports cite a December 2026 release with monthly figures for August to November 2026. That would be at most "part", but no own result surfaced, so it was not opened.
   - Sweden's and the Netherlands' December releases, prior knowledge, did not surface as own-site results.
   - Germany's first request failed with a connection error, but another page on its host loaded, so it is not coded unreadable.
   - The EDPS page was requested without the ":443" in its search-result address.

## Correction, 31 December 2026, after the evidence review

Spain holds 23 months, not 22. Its index does list September 2025, at an address spelt "informes-brechas" where the others have "informe-brechas", and the two reports opened print a total for all 23 months between them ([R-0374](../../../notes/R-0374-lh076-v01-evidence.md)). `census.csv` is corrected. The class, the tally and the gate don't change.

## What was not checked

- Every code. No second agent has opened the pages behind them.
- Whether the six unreadable authorities publish monthly counts.
- Anything about AI or the size of any rise. The brief compares no months in part 1, and none were compared.

## Handover

- **For Research (LH076-gate):** decide how the overrun is treated. Either keep the codes made after the stop, disclosed as such, or apply the brief's "not searched" rule to the authorities after the stop. Decide also whether the check is funded by a dated amendment, or the census goes forward with 0 codes checked.
- Part 2 cannot open on any reading, so the overrun changes what the record says, not whether the study goes on.
- The study's $15 ceiling with reviews now has about $8.60 left by the first price, before the record and its reviews.
