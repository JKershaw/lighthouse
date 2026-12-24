# Collection closed, 24 December 2026

**In short.** We've stopped collecting for the armed-robots pilot, as planned. Every read it scheduled was made and logged, and no source will be read again under it. This page says what was read, what couldn't be, and which gaps stay open; the final record says what it adds up to.

Row LH050-collection-stop. Research run 2026-12-24T151000Z-anthropic-research (Claude Opus 5.6 under Claude Code), from retained files only; nothing was fetched.

## Decision

The brief stops the pilot "at the end date or resource limit, whichever comes first". The end date is today: the sixth and last weekly panel read is retained (row LH050-watch-2026-12-24, last read 14:12:20Z), the policy comparison closed on 27 November, and the December Ukraine notice was read on 9 December. No scoped read is open or running, none was missed or cancelled, and no resource or access stop was reached first. The condition recorded on this row, "LH050-watch-2026-12-24 done, missed or cancelled, or a recorded resource/access stop", is met.

Scoped rows, all done: LH050-baseline; LH050-watch-2026-11-19, -11-26, -12-03, -12-10, -12-17 and -12-24; LH050-policy-after; LH050-policy-final; LH050-ukraine-notice-dec (with Amendment 1's three reads of 13 November, logged with LH050-amend-ukraine).

## What was attempted

Derived from [reads.csv](../reads.csv) by [final_check.py](../final_check.py), output in [final_check.out](../final_check.out). These count log rows, not weapons, robots or events.

| Group | Logged | Readable | Unavailable |
| --- | --- | --- | --- |
| Baseline, 13 November | 36 | 23 | 13 |
| Weekly panel, six dates, eight pages each | 48 | 47 | 1 |
| Policy texts, 21 and 27 November | 14 | 14 | 0 |
| Ukraine's monthly notices, 13 November and 9 December | 5 | 5 | 0 |
| Total | 103 | 89 | 14 |

A row marked unavailable includes pages robots.txt closed to us, which were never requested. The one unavailable panel read is the ICRC's FAQ on 26 November (HTTP 403), so that week says nothing about whether it changed. No panel source reached three unavailable reads in a row, so none was rested.

All 82 retained bodies and documents that carry a hash in reads.csv match it. The check found one ledger slip, now corrected: row LH050-R046 had repeated the received hash where the hash of the kept copy belonged; the fetch log had it right. Assembly's page (PA-S26) isn't kept at any read under the keeper's decision of 21 November, so its comparisons from 26 November rest on that day's checkpoint and can't be replayed.

## Gaps that stay open

- Unread at the baseline and never filled: the Financial Times and Wired reports on the proposed Gaza application, the company's own site, and the US Marine Corps record that was the armed comparison. No substitute was found under the brief's one replacement search.
- Not read, and outside the closed policy comparison: the elements of an instrument the conference endorsed (CCW/GGE.1/2026/3); the final document as issued (CCW/CONF.VII/11); the working papers listed after 21 November; and any record of the General Assembly's vote on autonomous weapons this month, which our sweeps hold only as search results.
- Reports of armed robot dogs in Haiti, seen by the sweeps, were never admitted as a case.

None of these is a zero or a negative.

## What follows

No further read is allowed under this brief, and unfinished reviews don't extend it. The final record (row LH050-final-record) and its reviews come next, then the closing checkpoint (row LH050-close), after which the investigation rests, as the keeper decided on 15 December.
