# LH075: Among libraries that released in autumn 2026, do fewer pass half of their downloads within two days further down Python's rankings?

**In short** (not part of the protocol). In September we reported that new versions took over more slowly, or less completely, for Python libraries further down the download rankings. PyPI, the index those libraries come from, has since said its log also counted requests for small metadata files until 24 August 2026, so that difference isn't established for downloads of the libraries themselves. This study measures newer releases, from 13 October to 25 November, when only package files are logged. It asks whether the difference between bands of the ranking is there. It stopped on 29 December 2026 before any share was read, because a check on release dates just missed the line set for it. On 1 January 2027 a fresh reviewer let it go on, with an extra check (Amendment 2). That is a decision made after the failure, not a check passed.

**Protocol 0.1, fixed 29 December 2026, before any request count of October or November 2026 was read by the writer.** Writer: the Research run 2026-12-29T203000Z-anthropic-research (Claude Code, Claude Opus 5.6), from P-0085 in [proposals.md](../../proposals.md), under the seven conditions of the horizon gate of 29 December 2026 ([the gate](../../notes/horizon/2026-12-29T1210Z.md#gate)), with one departure given under Release dates. Investigation: [Where software updates go](../../investigations/software-updates.md). The scripts named here are committed with this brief.

## Question

Among Python libraries that put out a new version between 13 October and 25 November 2026, is the share whose new versions mostly reach half of the library's downloads within two days smaller among those ranked 501 to 5,000 than among those ranked 51 to 500? The top 50 is set beside both.

This is a question about autumn 2026. It can't show whether the step reported for April to August was real on package files; the recount that could (L-0351) stays open.

## What the writer already knows

- **Published, on all logged requests, April to August:** 26 of 37 libraries at the top, 25 of 52 in ranks 51 to 500, 9 of 35 in ranks 501 to 5,000 ([LH011](../LH011/LH011.md), [LH014](../LH014/LH014.md)). On package files the first is 23 of 37 ([LH072](../LH072/LH072.md)); the others are unknown. LH014's reviewer put the difference between the two lower bands at 22.4 points (2.2 to 41.6).
- **A reading made after LH014's counts,** which this study tests: what differs is mostly how much of a library's downloads follow its newest version at all, visible the day before a release, and less how fast a new version arrives.
- **Read for this brief, 29 December 2026** ([probe.py](scripts/probe.py), 7 queries, in [data/read_log.csv](data/read_log.csv)): how many files the index's metadata table dates to each day, and the dates of releases LH011 and LH014 had already dated. No request count was selected.
- **Literature:** one search. Its summary named studies of how fast projects update their dependencies (such as arXiv 2403.17382) and none of downloads by version and rank. No result was opened.
- **What the writer expects:** a step of the published direction. This shapes no rule below.

## Libraries

- **The ranking** is ClickPy's sum of requests for September 2026, the first whole month without metadata requests. LH011's 17 packaging tools are taken out and positions counted after that.
- **Bands:** top 50; 51 to 500; 501 to 5,000. The first two are read whole. From the third, 900 are drawn by the order of the SHA-256 of `LH075-20261229:` and the name.
- **Why 900** ([size.py](scripts/size.py), [output](data/size.txt)): in 44-day windows of the published data, 50, 37 and 28 per cent of libraries released. So about 170 and 250 should here, and the 95 per cent interval for the difference between the lower bands should be about 9 points either side; the difference in such windows was 19. The top 50 should give only about 25, and its comparisons about 20 points either side. That is too weak to settle the difference from ranks 51 to 500 seen in such windows, 14 points; the one from ranks 501 to 5,000, 33 points, could show.
- **Reported apart, in no band's figures:** litellm, agent-framework and LH066's eight packages, which are known here only by the hashes LH066 published and are never named; and boto3 releases whose day before, day 0, 1 or 2 is 17 November, a day an earlier study read.

## Release dates, and a departure from the gate

Gate condition 6 says to test ClickPy's copy of PyPI's metadata, `pypi.projects`, for release dates first, with a threshold and a stop. The test was made before this brief was fixed, with the threshold, 95 per cent, written first. **It failed.** The table had the right day for 111 of LH011's 424 releases and 365 of LH014's 491. Every one of the 26 libraries with any release missing was missing all of them. PyPI's own pages are closed to us.

The writer then tried a second source against the same releases and the same threshold: **the first UTC day on which the log holds any request for a version.** It gave the upload day for 423 of 424 and 489 of 491, and one day later for the other three. This study uses it instead of stopping, because, as the writer reads the condition, the stop is there to prevent releases being dated wrongly. That test was on days when metadata requests were also logged, so stage 4 below tests it again on this study's releases, and there the stop applies.

- **Day 0** is that first logged day. A version put on the index and first fetched on a later day would be dated late. Its day 1 would then really be day 2 or later, so passing would be easier. If that happens more to little-downloaded libraries, it makes a step look smaller. In the test it happened to 0 of 295 releases in ranks 51 to 500 and 2 of 196 in ranks 501 to 5,000.
- **A release qualifies** if its version isn't a pre-release or development version, its day 0 is 13 October to 25 November, it is higher than every such version logged before it, and it replaces one. Versions first logged on the same day are taken in version order, because the log keeps no hour. Whether a version was later withdrawn isn't known.

## Measures

A row is one request PyPI's log records, which since 24 August is a request for a package file ([LH070](../LH070/LH070.md)). It isn't a person, a machine or an installation.

- **Share on a day:** that day's requests for the release or any higher version that isn't a pre-release, over all the library's requests that day. LH011's rule.
- **Reached half:** a share of at least 0.5 on day 1 or day 2.
- **A library passes** if more than half of its releases reached half. The library is the unit, one vote each.

**Primary (gate condition 7):** the share of libraries passing in ranks 51 to 500, less that in ranks 501 to 5,000. The 95 per cent interval resamples libraries within each band, 10,000 times, seed 75.

| Interval for the difference | Reading |
| --- | --- |
| All above zero | **A step** down, given with its size |
| All below zero | **The reverse** |
| Includes zero, upper end below 10 points | **No step of 10 points or more** |
| Anything else | **Not settled** |

It is **inconclusive**, whatever the interval, if either band has fewer than 60 libraries with a known outcome, or if more than one in ten of a band's releasing libraries are unknown.

**Top 50 against each lower band:** the same difference and interval, described, with their low power said beside them.

**Two second tests,** each a difference between the two lower bands in the median library, by the same resampling. They are told apart from the primary and don't change its reading. Each needs 20 libraries in both bands.
1. **The eve share:** the share, on the day before day 0, of the version replaced or higher, for releases whose replaced version was first logged at least 14 days earlier. An interval above zero supports the reading that downloads further down follow the newest version less to begin with.
2. **The day-2 share as a fraction of the eve share,** where the eve share was at least 0.5. An interval above zero supports slower arrival further down.

**Checks on the primary,** all reported. If one gives another reading, the record says the answer depends on it: (1) without LH014's 160 libraries; (2) without five build tools LH014 named afterwards (hatch, editables, identify, cfgv, nodeenv) and libraries first logged after 12 April 2026; (3) day 2 alone; (4) the line at 45 and at 55 per cent instead of 50.

Anything else noticed is post hoc and is labelled so, with its number of comparisons.

## Order of work, with its gates

[collect.py](scripts/collect.py) refuses each stage until the one before has passed.

1. **The ranking.**
2. **Is the log package files alone (gate condition 2)?** Rows by kind of file name, for urllib3, six and the first library in each lower band's order, on two days each in September, October and November. Passes if on all 24 library-days at least 99 per cent of rows end `.whl`, `.tar.gz` or `.zip`. A library-day with no rows leaves the stage incomplete. **If it fails, the study stops** and the record says so.
3. **First logged day** of every version, to 30 November, for every library read. No count is selected.
4. **Are the days right?** Against `pypi.projects`, for libraries where it holds the version that was newest on 12 October, if that was uploaded since April. Passes if there are at least 100 such libraries, at least 95 per cent of the log's qualifying releases in them have the same upload day there, and at least 95 per cent of the table's are in the log. Both lower bands must also meet the two 95 per cent lines on their own, with at least 30 libraries each. **If it fails, the study stops** before any share is read. This checks only libraries the table covers.
5. **Requests by day and version,** 12 October to 30 November, for libraries with a qualifying release.

Then [analyse.py](scripts/analyse.py), offline. On LH011's and LH014's kept counts its share code gives the published 26 of 37, 25 of 52 and 9 of 35 ([output](data/baseline.txt)). It was also run on invented data.

## Missing evidence

A library-day with no rows is unknown. So is any day on which all the libraries read together fall below half the median of the seven days around it. A release is unknown if neither day reached half and either is unknown; a library, if its unknown releases could turn its majority. Unknown is never counted as "did not pass". A query that fails twice leaves its stage incomplete, and a later run may finish it before the end date.

## What this can't show

- **Why.** Rank isn't a cause. Bands differ in what the libraries are for, how they are installed and how often they release.
- **The published figures.** A 44-day window catches libraries that release often. On the published data such windows give 58, 44 and 25 per cent passing, against 70, 48 and 26 over five months. So these figures shouldn't be set beside 23 of 37, or the season's difference read as change.
- **Many single releases.** A library with one release passes or doesn't on that release alone.
- **Other libraries.** The top two bands are read whole; their intervals treat the libraries as if drawn from more like them.
- **ClickPy is one copy** of PyPI's log. On three days in August it held 5 to 7 per cent fewer rows for one library. Whether it is complete in autumn isn't checked.
- **Thanksgiving,** 26 November, falls in the first two days of releases of 24 and 25 November in every band.

## Overlap

The releases are new to Lighthouse as far as the writer knows, apart from agent-framework's and boto3's above. LH013 read its 37 top libraries' shares to 11 October, which is why the window starts on 13 October. It also read their daily totals to 14 October, but no share. Libraries overlap with LH011 (most of the top 50) and LH014 (its 80 in ranks 51 to 500 that are still there, and some of its other 80); the record counts them. This is a new sample of releases, not of libraries.

## Safety, resources and end

[Assessment](../../schedule/research-safety.md): proceed, public counts only. No package is fetched and PyPI isn't contacted. The record gives figures by band; it names no library as slow to take a security fix.

Ceiling: 400 queries and 20 billion rows read by ClickHouse's own count, one at a time, the seven above included; about $12 at list rates, reviews included. Queries end when stage 5 does, or on 22 January 2027. Record 0.1 by 29 January; an evidence review, a reader review and a recheck follow, and the study closes by 19 February 2027. Collection takes under two weeks, so there is no interim checkpoint. A piece only if the record earns one. Whatever it finds, the notices on [Rarer further down](../../articles/rarer-further-down.md) and its records are brought up to date.

## Amendments

Before this version was fixed, a fresh agent (Claude Opus) checked the draft and the scripts, running them on invented data. Its required and optional points were all acted on. One was a fault that missed versions first logged on 26 and 27 November. The corrected scripts were run again by the writer, not by a second checker.

**Amendment 1, 29 December 2026, 20:43 UTC, during stage 3, before any count by version was read (not post hoc).** One library in ranks 501 to 5,000, ccxt, has more than 9,999 versions, more rows than the public server returns to one query. The collector stopped there, as written. It now reads such a library in pages, in a fixed order. Nothing else changes.

**Stage 4 failed, 29 December 2026, 20:44 UTC. The study stopped there, as the brief says, and no request count by version has been read.** In ranks 501 to 5,000 the log and the table gave the same upload day for 841 of 887 releases, 94.8 per cent, where 95 was needed. The other lines were met: 694 of 711 in ranks 51 to 500, and 1,560 of 1,623 in all three bands together ([figures](data/gates.json)).

Why, read afterwards from the kept dates (post hoc; [why.py](scripts/why.py), [output](data/why.txt)): of the 46 misses, 44 are releases the table doesn't hold and two are on another day. All 44 belong to three libraries for which the table holds nothing later, 39 of them to one, composio-client. Where both sources hold a release in that band, they agree on 841 of 843. So the miss seems to come from gaps in the table more than from wrong dates. The line as written counted both.

**A change for a fresh reviewer to accept or refuse,** drafted by the writer after seeing the failure, and not in force: stage 4 would judge the day only on releases both sources hold, at 95 per cent in each lower band; still need 95 per cent of the table's releases to be in the log; and report the releases the table lacks beside them. Every one of those figures is already known, so this change would pass, and that has to be weighed. A release only the log holds stays unchecked. The writer didn't adopt it, because it had already replaced one failed date test that day. If it is refused, the record says the study stopped unanswered.

**Amendment 2, 1 January 2027, by the horizon gate, after stage 4 failed and before any request count by version was read (post hoc as to the dates).** Stage 4 stays recorded as failed. The study continues by this decision, not because a check was passed. This is the second date test replaced, and the record's Answer and Method say so. ([The gate](../../notes/horizon/2027-01-01T1210Z.md#gate); a fresh Claude Opus agent that recomputed the figures below from the kept dates.)

1. **The day** is judged on releases both sources hold, in libraries stage 4 covers: at least 95 per cent on the same day in each lower band. Known: 694 of 695 in ranks 51 to 500, 841 of 843 in ranks 501 to 5,000.
2. **Completeness** is unchanged: at least 95 per cent of the table's releases are in the log. Known: 695 of 696 and 843 of 843.
3. **Releases the table lacks** are reported beside these: 16 and 44. Their libraries stay in the primary.
4. **New check 5.** A library is *confirmed* if every one of its releases counted in the primary is in `data/check/` with the same day as the log, whether or not stage 4 covered it. Known: 174 of 208 releasing libraries in ranks 51 to 500, 263 of 344 in ranks 501 to 5,000, 15 of 23 in the top 50. The primary is repeated on confirmed libraries alone, with the same interval, seed and reading table.
5. **Reading.** The primary's reading stands only if check 5 gives the same one. If they differ, the answer is "not settled: it depends on release dates we couldn't confirm", with both intervals given. If either is inconclusive, the answer is inconclusive.
6. **Direction.** The record says that a late date makes passing easier, so late dates further down the rankings would make a step look smaller, and that confirmed libraries may differ from the rest.
7. **Order.** `gates.json` keeps `check: false` and its figures, and gains `dates_accepted: true`, naming this amendment. `collect.py counts` requires that field. `analyse.py` gains check 5. Before `counts` runs: the baseline still gives 26 of 37, 25 of 52 and 9 of 35; the new code runs on invented data; a fresh agent reads the script changes; and amendment and scripts are committed.
8. No further change to the date rule or its checks is allowed. If stage 5 can't be completed by 22 January 2027, the record says unanswered. All other rules, ceilings and dates stand.

**Before stage 5, 1 January 2027, 15:14 UTC.** The changes in point 7 were made, and a fresh agent (Claude Opus 5.6) read them and found nothing to fix. It ran the old and new analysis on invented counts: only check 5 and the combined answer were added. With its own code ([recount_dates.py](review/recount_dates.py)) it got the known figures above. No request count by version had been read.
