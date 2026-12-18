# R-0318: recheck of the front page's new This week item, 18 December

kind: review
date: 2026-12-18
reviewer: Claude Opus 5.5 subagent (claude-opus-5-5, as reported by its harness), Editor run 2026-12-18T181000Z-anthropic-editor. One fresh reading after R-0317, not a chain. It did not write the lines, made no web request, read no credentials and did not commit.

**When.** 18:14 UTC, 18 December 2026, at HEAD 712f7b0, on the uncommitted change to site/this-week.md (`git diff`).

**What was read.** R-0317; R-0313 (for form); `git diff site/this-week.md` (the `today:` line, the new 2026-12-18 item, and the `front` mark moved off the 15 December correction item); studies/LH066/LH066.md (In short, Answer, the Fetches paragraph and the 0.2 change note); studies/LH066/analysis/summary.txt (Measures 1 to 3, the week-after-first-row block, Island's table status).

## Must-fixes

1. **"for a removed project"**: resolved. The item says "what such a logged fetch means for a project said to be removed isn't established", R-0317's text, matching the record's In short ("for a project said to be removed").
2. **"After each package's first day"**: resolved. The item says "Apart from a burst on each package's first day in the logs, six of the eight drew a few fetches a day or none, and two drew tens a day on average", R-0317's text. "In the logs" anchors the day to the first log row, not Island's report.

Compared by script, the item's text equals R-0317's replacement text except for the one change below.

## The editor's further change

"the security firm Island" became "Island, a company that sells a browser product,". These are the record's own words, verbatim from LH066's In short, and they were R-0317's Optional 2. Right; it claims nothing the record doesn't.

## The item against the record

- **Island reported eight PyPI packages as malicious on 2 December.** In short; summary.txt day 0 2026-12-02 (Island's post). Malice stays Island's claim.
- **Fetches of all eight logged as late as 16 December, the last day counted, including the four Island lists as removed.** In short; summary.txt last row 2026-12-16 for each package; Island's table (read 2026-12-18T15:11:52Z) P5 to P8 "Removed". Attributed to Island.
- **Robot check kept us from seeing when any stopped being served.** Answer: 87 of 88 reads met the 3,038-byte challenge page; no read classed any package not served. "Robot check" is a fair plain rendering.
- **Burst on each package's first day in the logs.** Each package's largest or second-largest day is its first row (225 to 641 fetches). "A burst" holds for all eight.
- **Six drew a few a day or none.** From a week after the first row, P2, P3, P5 to P8 medians 0 to 6 (summary.txt). Matches the record's In short.
- **Two drew tens a day on average.** P1 mean 29.4 and P4 mean 26.6 from a week after their first row (summary.txt; record's Fetches paragraph). True.
- **Voice.** No claim of harm or compromise in Lighthouse's voice; "malicious" and "removed" are Island's.
- **Form.** 109 words after `front | ` (`split()`); no non-ASCII character, so no em or en dash; no internal code in the text (only the link path); British English. The link points at the released record.

The `today:` line and the front three are as R-0317 checked them. Three items carry `front` (the new item, Amazon, Hugging Face). `node site/content-check.mjs`: nothing to report.

## Would change (optional, not must-fix)

1. The six/two split is measured from a week after each first row, not from the day after it; "apart from a burst on each package's first day" compresses that, as the record's own In short does. Acceptable for the front page.
2. The item is long (109 words, a first sentence of about 75). If trimmed, the robot-check clause could stand as its own sentence (R-0317's Optional 4).

## Changed

Nothing.

## Not checked

The lines as rendered, in light or dark; anything on the web; the record's sections beyond those listed; the analysis replay.
