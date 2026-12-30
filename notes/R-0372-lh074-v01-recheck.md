title: Recheck of what R-0370 and R-0371 wrote into LH074 record 0.1
kind: review
date: 2026-12-30
reviewer: a fresh Claude Code subagent, Claude Opus 5.6 (claude-opus-5-6) as its harness reports it, not independently checked; dispatched by the driving session. Model disclosure: Anthropic, whose model wrote the record, both reviews and this recheck, competes with Google, whose Project Zero supplies the data and which is one of the vendors counted
reviewed: studies/LH074/LH074.md version 0.1, amendments 1 and 2 in studies/LH074/brief.md and their code in analyse.py, item 4 of investigations/model-found-bugs.md, programme.md's LH074 checkpoint of 30 December, and L-0365 in proposals.md, as uncommitted on top of f414baa
verdict: cleared for release, with three small wording corrections made in place; nothing that must be fixed remains

**In short.** All ten must-fix points in the two reviews are met, and the text they led to is supported by the kept pages. The code does what the two amendments say and leaves the primary rule alone. I corrected three wordings. The one that matters is in amendment 2: grouping reports by week may leave too few vendors to compare, and that must not be reported as a different answer. This was one reading by the same model as the writer, not independent confirmation.

## What was checked

- **Replays.** The self-test passes. `analyse.py --read 1`, `describe_v01.py` and both reviews' scripts reproduce their committed outputs exactly. Against the first draft, `analysis-read-01.json` differs only by the added 21-day value.
- **R-0370's eight points.** Each is in the record. I recounted from the kept pages the 27 device dates (26 on the day of the fix, one 21 days later), the youngest report at 110 days, the four at 96 to 102 days on the 2025 page, Google's seven late fixes and the monthly counts. The remaining figures match the replayed outputs.
- **R-0371's two points.** In short calls these reports background and names the date the compared reports start. In short and Limits both say the study can't show a cause.
- **The primary rule.** I ran the script as fixed with the brief (1472a21) and the present one on four sets of made-up reports. The primary result, the unusable counts and the three further calculations were identical in all four.
- **Amendment 1.** Dates with a bracketed note are read. Days 55 and 65 use the day plus 14.
- **Amendment 2.** Weeks run from Monday, and three are needed in each window. Apple's 20 fixes of 26 October fall into two weeks instead of four batches, so this reduces the problem but doesn't remove it.
- **Agreement.** The record, investigation page and programme give the same figures at the same certainty, and all say the group is background. L-0365 matches what R-0371 says, including that the source wasn't checked.
- **Disclosure.** The combined text, scripts' output and notes clear "Before any public handoff" in schedule/research-safety.md. Unfixed reports are given by vendor only, and no product with an open flaw is named.

## Changes made

1. **brief.md, amendment 2.** It now says that fewer than three vendors counting by week isn't another reading, only a grouping that couldn't be tried. It adds that by 18 December only Adobe and Microsoft had three such weeks in "Full 90", and Apple two (from report dates alone). With made-up reports packed into two weeks, the script gave "faster" as the primary reading and "inconclusive" by week, which the earlier wording would have called a dependence.
2. **brief.md, amendment 1.** It said no "Full 90" outcome had been read. That holds for shares, dates and vendors, but the evidence review had printed totals for the whole current page: 88 closed rows, 72 of them in the baseline, so 16 reports made after 8 September were closed. The amendment now says so. No regime, date or vendor was shown for them.
3. **LH074.md, Limits.** The number of reports, products, season and vendors' use of AI "can all change", not "all change": the study hasn't measured vendors' use of AI.

## Left open, not needed for this release

- **Day 65 at read 14.** If that read's page is dated 6 to 10 July 2027, `analyse.py` will print the day 65 comparison before the last "Full 60" reports are 79 days old, and will leave them out without saying so. Read 15, which record 1.0 uses, isn't affected. Before July, the script should hold day 65 back until then, or print how many reports are missing.
- The brief's In short still says "other companies' software". The brief is fixed and the record has it right, so I left it.

## Not checked

No network was used. S6's figures rest on R-0370's read of it. LH076, which the programme checkpoint mentions, wasn't opened, so that sentence wasn't checked. The header's review and status fields are left for the driving session.

## After the recheck, by the driving session

30 December 2026. The day 65 point was fixed the same day: `analyse.py` now says "group not yet of age" until the last "Full 60" report is 79 days old, with a self-test. No figure is affected.
