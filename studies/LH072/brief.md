# LH072: When only package files are counted, do 26 of 37 leading Python libraries still see most new versions reach half their downloads within two days?

**In short** (not part of the protocol). In September we found that for 26 of 37 of the most downloaded Python libraries, most new versions made up half of the library's downloads within two days. PyPI has since said that until 24 August 2026 its log also counted requests for small metadata files, so that figure mixes two kinds of request. A public copy of the log has a column for file names. This study checks that the column is filled, then counts package files alone, for the libraries where it could change the answer. No share has been read yet.

**Protocol 0.1, fixed 25 December 2026, before any query under it.** Writer: the Research run 2026-12-25T151000Z-anthropic-research, in Claude Code on Claude Opus 5.6 (row P-0081-brief), under the six conditions of the horizon gate of 25 December 2026 ([proposals.md, P-0081](../../proposals.md); [the gate](../../notes/horizon/2026-12-25T1210Z.md#gate)). Kind: a bounded repair of a measurement. Investigation: [Where software updates go](../../investigations/software-updates.md).

## Questions

1. **Q1, the main one.** Counting package files only, for how many of [LH011](../LH011/LH011.md)'s 37 libraries did most releases reach half of the library's downloads on day 1 or day 2? Published, on all rows: 26.
2. **Q2.** Counting package files only, do the statements that [LH033](../LH033/LH033.md) makes about PHP's branches beside four Python security fixes hold?

This is a re-measurement of the same releases on the same days, not a replication on new ones.

## What the writer already knows

- **The step.** PyPI's post of 31 August 2026, as [LH070](../LH070/LH070.md) read it, says metadata requests were logged as downloads until 24 August. Every one of 50 libraries' totals fell from 18-20 to 25-27 August, to a median 0.66 of the earlier count.
- **The published shares**, all of them, and review [R-0323](../../notes/R-0323-lh070-reader.md)'s bounds, which name the sixteen libraries below.
- **Two libraries seen on both sides of the change.** boto3's and botocore's downloads have been split by version age before and after 24 August ([replay points, 22 December](../LH016/review/replay-points-2026-12-22/replay-points.md), point 2). Neither is among the sixteen. That split isn't a two-day share.
- **The file-name column** exists in ClickPy's table. LH013 found no metadata names on 17 November 2026, which is after the change and says nothing of earlier rows.
- No two-day share of package files alone has been computed for any library. The writer has no firm expectation of the direction: a metadata request is for a particular version, so leaving them out could raise or lower a new version's share.

## Source and definitions

- **Source:** ClickPy's public SQL, user `demo`, table `pypi.pypi`, which holds one row per logged request with date, project, version and file name. Its rows are counts of requests; no person or address is in it. LH011's retained files give the releases, versions, days and all-rows counts.
- **Kind of row,** from the file name's ending in lower case: **package** (`.whl`, `.tar.gz` or `.zip`, the three endings PyPI has logged since 24 August); **metadata** (`.metadata`); **other** (any other name, such as a signature or an older package format); **empty**.
- **Package-file share:** LH011's at-or-newer share, with package rows alone above and below the line: rows that day for this release or any higher version that isn't a pre-release, over all the library's rows that day.
- **Day 0, days 1 and 2, "reached half" and "most releases"** are LH011's. Day 0 is the UTC day of first upload; a release reached half if its share was at least 0.5 on day 1 or day 2; a library passes if more than half of its releases did.
- **Unit:** the library, one vote each. Releases are reported beside it.

## Which libraries are read

[plan.py](scripts/plan.py) works this out from retained files alone ([output](plan.txt)). A library's **flip point** is the fraction of a day's rows that would have to be metadata requests before its outcome could change, whatever those requests were for.

- **The sixteen that could change,** if each library's metadata fraction were its own fall in late August, an untested assumption: aiohttp, click, cryptography, filelock, litellm, platformdirs, pydantic, pydantic-core, pyjwt, python-dotenv, requests, rpds-py, starlette, typing-inspection, urllib3 and uvicorn.
- **Four settled ones, to test that assumption:** anyio, cffi, numpy and s3transfer, the two on each side of half whose flip points sit closest to their assumed fractions. They are the likeliest settled ones to be wrong, so they aren't typical.
- **The rule for reading more.** Take the largest amount by which any library-day's fraction of rows that aren't package files, before 24 August, exceeds its library's assumed fraction. Any unread library whose flip point is no higher than its assumed fraction plus that amount is read too, once. boto3 is the exception: its days hold about 13 billion rows, over the ceiling. If the rule names it, the record says its outcome is carried over unchecked.
- **The rest** keep their published outcome, and the record says how many.
- **The four security fixes:** cryptography 48.0.1, pyjwt 2.13.0, starlette 1.1.0 and urllib3 2.7.0, on days 1, 2, 7, 14 and 30, all before 24 August.

## Order of work, with its gates

[collect.py](scripts/collect.py) refuses each stage until the one before has passed.

1. **Are names filled?** Rows by kind for urllib3 and six on the 15th of April, May, June, July and August. No version is selected, none of those days decides a figure here, and six has no release in the study. Passes if on all ten library-days at most 1 per cent of rows have no name, and urllib3 has metadata rows on each of its five. **If it fails, the study stops and records "unanswered".** Comparing shares before and after 24 August is no substitute.
2. **Does the split match PyPI's own?** Rows by kind for urllib3 on 18 to 25 August, against the table in PyPI's post. No version is selected. Passes if, on 21 to 25 August, the day's rows are within 0.1 per cent of PyPI's and the fraction that isn't package files within 0.5 of a percentage point; and on 18 to 20 August, when ClickPy is already known to hold 4.8 to 7.1 per cent fewer rows, within 8 per cent and 2 points. **If it fails, the study stops** and the record says the method didn't reproduce PyPI's figures.
3. **The shares** of the twenty, by version and kind.
4. **The rule for reading more,** applied once.

Checks on the shares: the all-rows share from today's read should put each library read on its published side; and any library-day whose rows differ by more than 1 per cent from those LH011 kept is listed.

## What counts as the finding standing

Fixed now. N is the number of the 37 that pass on package files, unread libraries keeping their published outcome.

| Result | Reading |
| --- | --- |
| N is 24 to 27, and at most 3 libraries changed side | **The finding stands** |
| N is 19 to 27 otherwise | **It stands in kind, not in number:** still most of the 37, and still LH011's "for some projects" |
| N is 18 or fewer, or 28 or more | **It does not stand:** no longer most of the 37, or by LH011's convention now "as a rule" |

Whichever it is, N replaces 26 as the count for downloads of packages, given with LH011's interval (libraries resampled, 10,000 times, seed 20260927). A library left unknown is given as a range of N; if the range crosses a line in the table, both readings are reported and the answer is "not settled". The size and direction of the change in shares is described, not tested, and no cause is offered.

**Q2** has three statements, each holding or not on package files: on day 1 every PHP branch's share was below every Python fix's; on day 14 every branch's was above every fix's; and on day 30 the same. Day 7 is described. If a fix's day is unknown, a statement that needs it is not settled. PHP's figures count services and Python's count requests, so even a statement that holds is a description of two unlike measures and ranks nothing.

## Missing evidence

A library-day is **unknown** if it has no rows, if more than 1 per cent of its rows have no name, or if its rows differ by more than 10 per cent from those LH011 kept. A release is unknown if neither day reached half and either is unknown. A library is unknown if its unknown releases could turn its majority. A query that fails twice leaves its stage incomplete; a later run may finish it before the end date. Unknown is never counted as "did not pass".

## What this can't settle

- **The comparison with Node.js.** nodejs.org's count includes header files, about three in ten requests on day 30, that can't be split by version ([R-0331](../../notes/R-0331-lh034-python-wording-reader.md)). Whether Node.js's shares sit above or below Python's stays unestablished whatever is found here.
- **The other figures the change touches:** the libraries further down the rankings ([LH014](../LH014/LH014.md)), the one release in [LH005](../LH005/LH005.md), shares by installer or build-server flag, and LH012's earlier test. They aren't read, and nothing found here is carried over to them.
- **Which 50 libraries were in the frame.** LH011 chose them by August's downloads, metadata requests included. The frame isn't redrawn.
- **What a request is.** A package row can still be part of a file, and is not an installation or a use (LH070).

## Overlap

Same releases, days and table as LH011; LH033 and LH034 take their Python figures from it. LH070 holds the reading of PyPI's post and the urllib3 table used in stage 2. The code for the share was written anew and, run on LH011's kept counts, gives 26 of 37 (`analyse.py --baseline`), which touches no new outcome.

## Safety, resources and end

Assessment: proceed, counts only, as the gate said. The libraries are ordinary public ones, and nothing here describes how to do harm.

Ceiling: 200 queries and 20 billion rows read, by ClickHouse's own count, one query at a time; the twenty hold about 7.7 billion. About $12 at list rates, reviews included. Every query is kept in data/read_log.csv. No package, index or project page is opened, and PyPI is not contacted.

Queries end when stage 4 does, or on 15 January 2027. The record is due by 22 January and the study closes by 5 February, with its corrections made. No interim checkpoint: collection takes under two weeks. It is inconclusive if stage 1 or 2 fails, or if unknown libraries leave the reading unsettled.

The record drafts what changes in each text that carries the notice of 22 December about the two-day figures or the PHP comparison; those changes are made after its reviews and recheck, as those texts' own dated notices. Later changes to this protocol are dated amendments.

## Amendment 1, 25 December 2026, 15:18 UTC (post hoc: written after stages 1 to 4 were read)

The rule for reading more was fixed to be applied once, and named six libraries. Applied again to those six, it names two more, charset-normalizer and annotated-types, because one of the six had a larger fraction of metadata requests than any before it. This amendment reads those two (about 0.6 billion rows) and applies the rule until it names none but boto3. By then N was 23 and the reading "stands in kind, not in number" ([output before this amendment](data/output_before_amendment1.txt)); both the earlier and the later N are reported. Reading more can only replace a carried-over outcome with a measured one. Nothing else in the protocol changes.
