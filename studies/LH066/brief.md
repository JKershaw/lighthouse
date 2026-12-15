# LH066: How often were eight PyPI packages reported as malicious by Island fetched before and after the first public notice naming each, and when did each stop being served at its project page?

**In short** (added 4 December 2026; not part of the protocol). On 2 December 2026 Island, a company that sells a browser product, reported eight packages on PyPI, the Python package index, as malicious: a campaign it says has run in four waves since 25 September, with code that stays quiet until it finds itself on a developer's machine. Island says it told PyPI on 1 December and that some packages were still live when it posted. We checked once a day from 4 December whether each package's page on PyPI was still served; the keeper stopped those daily page reads on 15 December 2026, after read 11 (row LH066-stop), because reads 2 to 11 all met PyPI's client challenge, a wall recorded as missing, so no removal is inferred from them. The ClickPy count and the record go ahead: after 16 December we'll count, once, how often PyPI's logs (as ClickPy copies them) recorded each package being fetched each day, before and after the first public notice that named it. A fetch is a download request from anything, scanners and mirrors included; it isn't an install or an infection, and we never download or open the packages.

**Protocol 0.1, fixed 4 December 2026, before this study or, as far as the writer knows, any Lighthouse study read any PyPI project page, ClickPy count or OSV record for the eight packages.** Writer: a research subagent in Claude Code (Claude Opus 5.5) for the driving session, from proposals.md P-0067, which the fresh gate of 4 December 2026 (12:19 to 12:23 UTC) started under twelve conditions that bind this brief. Investigation: [Where software updates go](../../investigations/software-updates.md), by its count-of-fetches method. Models of form: [LH063](../LH063/brief.md) for names kept as hashes, [LH040](../LH040/brief.md) for ClickPy. Sources are numbered in [sources.md](sources.md). The scripts ([collect.py](scripts/collect.py), [count.py](scripts/count.py), [names.py](scripts/names.py)) are committed with this brief; both outcome paths refuse to run until the brief and scripts are committed and unchanged, and they had been run only in their test modes (below).

**How to run.** A status read: `LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH066/scripts/collect.py` (writes `data/read-<UTC label>/status.json`). Tests: `... collect.py --selftest --out <scratch dir>` (two benign names only) and `... collect.py --dry-run --out <scratch dir>` (Island's page and the hash check; no request to pypi.org). The count, once, on or after 18 December 2026: `LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH066/scripts/count.py` (writes `data/count-<UTC label>/`; refuses before 17 December and if a count is already held). Its test: `... count.py --selftest --out <scratch dir>` (the package `requests` only).

## Question

For the eight packages Island reported as malicious on 2 December 2026 (S1), what daily fetches did ClickPy's copy of PyPI's download logs record for each, before and after the first public notice naming it; and when did each stop being served at its project page on pypi.org, bounded between two reads? The unit is the package, by day. Eight packages from one vendor's report are a case; nothing here generalises to other packages, registries or campaigns.

## What the writer already knows of the outcome

Island's claims, from S1, read as its claims and not tested (gate condition 11):

- Eight packages in four waves, each wave a "front package" and a "helper", in a campaign "active since September 25, 2026"; the first helper "went live on September 25, 2026". Island calls four of the eight "previously undisclosed", which implies that some of the eight were named in public before 2 December by someone else; the writer does not know which or where.
- A new version of one front package was published on 1 December 2026, "while we were preparing this report".
- Island gives per-wave download figures "from pypistats, mirrors excluded, as of November 16, 2026" (hundreds per package in the waves shown to the writer). pypistats excludes mirrors; ClickPy's daily table does not, so these figures are not ClickPy's and are not compared as if they were.
- Island's campaign table gives each package a status; at least one reads "Live, reported". Island's report to PyPI on 1 December is as the gate and the horizon scout's summary give it (notes/horizon/2026-12-04T1211Z/scout-3-supply-chain.md); the writer's masked read did not display that sentence, and the record confirms it from S1 at the close.
- At headline level only (gate condition 11): Island describes code that stays dormant until it finds itself in a developer's environment. Nothing more about the mechanism is repeated here or will be in the record.

What the writer saw besides: S1's text with most package names masked. The masking failed on the first read (sources.md, "Deviations"), so some names were displayed in the writer's session console; none was written to any file. The writer has not read any pypi.org project page, ClickPy count, pypistats figure or OSV record for any of the eight. Instrument tests on benign names (sources.md) showed that pypi.org answers 200 with a "Client Challenge" page, not the project page, to this collector for most project URLs, including a name no project has.

What the writer expects, stated so it can be seen to be wrong: most or all of the eight are removed within days of 1 December; reads will often meet the challenge wall; fetches are in the tens or low hundreds a day before the notice and rise on and after it. This shapes nothing below.

## Population, labels and names

- **Population:** the eight packages in S1's campaign table, and no other. Labels P1 to P8 follow the order of first appearance in that table (the table whose header row is "Created (UTC) | Package | Role | PyPI account | Status"; the package name is the first token of the Package cell). Waves and roles are not reported per package while names are hashed.
- **Names** (gate condition 6). Each package is identified only by the SHA-256 of its PEP 503 normalised name (lower case, runs of `-`, `_` and `.` as one `-`, UTF-8):

| Label | SHA-256 of the normalised name |
|---|---|
| P1 | 8b4a07e59c240560b784177aca518c66bf605f7c861ad86e1ad1a8ee276bfbcb |
| P2 | 8617cc49fefd7ea0c1458d17f1bd3567decc2ea891cdb541aca0244fa9ab3d1b |
| P3 | 3c354dbb83bd2e4bf2cfdd84b366f94f55cb7aa7ad378bb545120d5fe17ddae9 |
| P4 | 38a2da7cd093cd5c2f068b3c8191b04922d71c0a6ef1d2841d858dcc2f3ecce5 |
| P5 | c09c12fdcac099e5b2df553dca3b5598c64f9935fd20b1f8020e54feeff7d756 |
| P6 | 36e3adce4706827e46cd5b4f34c0581992de10fab9f09088d889fbe0b2c892a7 |
| P7 | c992b48be315dea6f635a89e37cc7e94820e68a22001d81bd44ed896bcc82c6b |
| P8 | 9ce1599c7988ca67f0de98ccc58aed40a557c2645fe3aa3d1e026ffb8f0a05e4 |

- Names are read from S1 at run time by [names.py](scripts/names.py), which takes them from the campaign table and cross-checks them against the wave table ("Wave | Front package | Helper"); a read uses them only if both give the same eight and each matches its hash. Otherwise the read stops with no request to pypi.org and is missing for all eight. No name, account, version-to-name link or project URL enters any file, commit, issue, note, log or console output. After the stop, and only if all eight were classed not served at two consecutive reads, the record may give the names exactly as Island gives them; otherwise they stay as hashes. An OSV record id is treated as a name (it leads to one) and kept only as its prefix.

## Sources, collection and events

**Status reads** (gate condition 5). Each read is one run of collect.py, which reads S1 once in the strict (recurring) robots mode, body in memory only; then makes one GET per package to `https://pypi.org/project/<name>/` (S2: allowed in the strict mode, group `*`), anonymously, following no redirect, with no retry; and keeps per label only the HTTP status, UTC time, byte count, SHA-256 of the bytes received, the robots decision and the class below. The class needs two yes/no facts taken from the bytes in memory and never kept: whether the page is PyPI's client challenge (its `<title>Client Challenge</title>` or its `/_fs-ch-` asset path), and whether its title is a PyPI project page's (`<title>… · PyPI</title>`). This goes one step beyond "status, time and hash" in the gate's wording, because the instrument tests showed that a 200 alone does not mean served here (sources.md); it is recorded as a decision of the brief. Never fetched: files.pythonhosted.org, `/simple/`, `/pypi/<name>/json` (refused by robots.txt in any case), any package file, any account page, any other project. Nothing is installed or run.

**Classes of a package at a read** (gate condition 7, with the wall rule):

- **served:** 200 and a PyPI project page by its title;
- **not served (cause unknown):** 404 or 410. Removed by PyPI, deleted by its owner or quarantined cannot be told apart from outside;
- **missing:** 429, any 5xx, a timeout or connection error, a robots refusal, a read stopped at the name check, or **a 200 that is PyPI's client challenge** (a wall, an observation, never got around: no retry, no other user agent, no browser);
- **other:** any 3xx (not followed; the collector keeps only whether its Location stays on a pypi.org project path), a 200 that is neither a project page nor the challenge, or any other status. Neither served nor removal.

**Removal.** For a package, removal is bounded after the last read classed served (or, if none, after Island's post on 2 December, taking Island's own table status for that package as Island's claim) and at or before the first read classed not served. A missing or other read between them widens the interval, and is said. A package not served at one read and served at a later one is reported as both, in order, with no removal claimed.

**The first public notice** (gate condition 3), per package, by a search bounded here: (a) Island's post, dated 2 December 2026 (S1's `datePublished` "Dec 02, 2026", no time of day), the default; (b) OSV's records for the package (one POST per package to OSV's query API, S4, ecosystem PyPI, made by count.py before its ClickPy queries), keeping only the number of records, the earliest `published` time (S5: "the time the entry should be considered to have been published") and that record's id prefix. The first public notice is the earlier of (a) and (b); day 0 is its UTC date. No other search is made; a notice elsewhere that predates both is unknown to this study, and the record says so (Island's "previously undisclosed" makes this likely for some packages). **Secondary clock:** Island's report to PyPI on 1 December 2026, Island's claim; day 0′ is 1 December.

**Counts** (gate conditions 5 and 8). count.py, run once on or after 18 December 2026, makes two queries of ClickPy's public SQL as user demo (S3; at most 20 allowed): Q1, the last day the daily table holds; Q2, `pypi.pypi_downloads_per_day` for the eight (each under its spelling, lower case and normalised form, mapped back to its label), 1 September to 16 December 2026, summed by package and day. That table has no version column, so versions are summed within each package. Daily counts only: the per-hour index is not used while P-0066 is open. It writes only labels, dates and counts.

## Measures

1. **Status per package per read:** class, and the removal interval by the rule above.
2. **Daily series** per package, 1 September to 16 December 2026 (or ClickPy's last day if earlier), with its first and last day holding a row.
3. **Before and after the first notice**, per package: total fetches from its first day with a row to day −1, and from day 0 to the series' end, each with its number of days and mean per day; and the means over days −7 to −1 and 0 to +6. The same around day 0′ (1 December). Description only; no test, no threshold and no cause.
4. **After removal**, for any package with a removal interval: fetches ClickPy records on days after its lower bound, as a description of what the logs hold, not of who got a file.
5. **Sum over the eight by day,** formed only on days where every package's day is known (not missing).

## The comparison that matters

Within each package, over time: daily fetches before the first public notice against daily fetches from it, per package by day. Packages are set side by side as a description; there is no control package, and the wave structure is not tested.

## Missing evidence

- A missing status read is unknown, never served and never removal. A day with no read widens every interval it falls in, by the stated amount.
- In ClickPy: for a package with at least one row in the window, a day up to Q1's last day with no row is "none recorded" and counts as 0 in sums, labelled; a package with no row at all is "no record", not zero, since whether ClickPy holds rows for removed projects is not established for it; days after Q1's last day are missing.
- An OSV answer that fails or holds no dated record leaves (b) unknown, and the clock falls to (a), said.
- If S1 changes so the names no longer verify, every later read is missing; the study does not look for the names elsewhere.

## Overlap with earlier studies

LH040 (LiteLLM, PyPI through ClickPy), LH049 (bee-js, npm), LH053 (WPPConnect, npm), LH056 (quarantined agent-framework releases, PyPI through ClickPy) and LH063 (Hugging Face counters) count fetches of releases reported as malicious. No data are reused and nothing is pooled (gate condition 10); the record may set cases side by side as a description, saying so. No earlier study has read these packages or pypi.org project pages.

## Interests

Island is a vendor that sells a browser product, and its post promotes its own work; its claims of maliciousness, waves, dates and figures are its own. OSV aggregates others' reports. Lighthouse runs on Anthropic's models in Claude Code, and its runners are AI coding agents with shell access on developers' infrastructure, the kind of environment Island says this code waits for. That is why nothing from these packages, their pages or OSV's record text is kept, printed or passed to any agent: only labels, statuses, booleans, hashes and counts.

## Resource ceiling

Per status read: Island's page once and at most 8 GETs to pypi.org (gate condition 9), enforced by the collector; robots.txt fetches not counted; at most 14 reads. The count: Island's page once, 8 OSV POSTs and 2 ClickPy queries, once. No account, key or paid service. Model spend about $10 at list rates for the brief, reads and record, before reviews.

## Reads, schedule and stopping

- **Read 1** by the Watch role as an expiring first observation, from this brief's commit and by 5 December 2026, 12:30 UTC (gate condition 1).
- **Reads 2 to 14,** one per UTC day from 6 to 18 December 2026, each at least 12 hours after the previous read (read 1 may fall on 4 or 5 December; with it, at most 14 reads).
- **Stop** (gate condition 9), checked by the run after each read from the retained `status.json` files: after the read at which all eight have been classed not served at two consecutive reads (nothing missing or other at either); or after the read of 18 December 2026; whichever comes first. Checkable condition and date: the stop row tests `data/read-*/status.json` after each read and by 19 December 2026. No extension without a keeper line.
- **Count** once, by count.py, on or after 18 December 2026 and by 21 December 2026, so that ClickPy (one day behind on 4 December, sources.md) holds 16 December.
- **Record 0.1 by 23 December 2026,** a deadline, not a start date, with a tabulator written then that implements the measures as written; then its evidence review, reader-and-inference review and recheck before anything is released. At the record, S1 may be read once more by a gated script that prints only each label's status as Island's table gives it and whether S1 states the 1 December report, to set removal lower bounds and confirm the secondary clock.
- **Safety** (gate condition 12): if any package body, file, code or record text turns up in any output, collection and analysis stop and the hold procedure in [schedule/research-safety.md](../../schedule/research-safety.md) applies. No one is contacted, PyPI and Island included.
- The question, population, classes, clocks, measures and missing-evidence rules do not change after any status or count is read; a later change is a dated amendment, labelled post hoc if made after outcomes were seen.

## What would leave it inconclusive

- The challenge wall answers most reads (likely, by the instrument tests): removal intervals then stay unbounded or wide, and the study says the wall, not the packages, is what it observed. The counts arm stands on its own.
- S1 changes so that names no longer verify, at read 1 or later.
- ClickPy holds no row for some packages, or stops before 16 December.
- An earlier public notice exists that the bounded search does not find, so "before the notice" includes days after someone named a package; the record says the clock is the earliest found, not the earliest that exists.

It cannot say, in any case, who fetched these packages, how many fetches were installs, scanners, mirrors or researchers, whether anyone ran them or was harmed, why any package stopped being served, or anything about their contents. No harm is claimed.
