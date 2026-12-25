# R-0341: evidence review of LH072, version 0.1

**In short.** The main result holds. My own code gives 23 of 37 libraries on package files, the same three changing side, the same interval and the same PHP order. The brief's rule was applied as fixed. Four things must change: the opening leaves out that litellm's shares rose, the reason given for that is wrong, some claims reach libraries that weren't read, and the drafted correction leaves a false "none" standing in published pieces.

## What I checked and how

- **Recomputation**, without the study's scripts: [code](../studies/LH072/review/evidence_checks.py), [output](../studies/LH072/review/evidence_checks.txt). N is 23, with aiohttp, pydantic and rpds-py out and none in; interval 45.9 to 78.4. The fixes' shares, PHP statements, release counts, shifts, moved lines and flip points agree, but for one rounding. The PHP ranges match LH033's table.
- **Stages 1 and 2** pass the brief's rules. No name is empty. urllib3 matches PyPI's table exactly on 21, 22 and 25 August.
- **Order.** The brief reached origin/main at 15:14:54 UTC by this checkout's reflog; the first query was at 15:15:01. Amendment 1 was pushed at 15:18:57 and its first query was at 15:18:59. The log holds 58 queries and 10.94 billion rows, in the brief's order. analyse.py and plan.py haven't changed since. The SQL does what the record says.
- **Six ClickPy queries of my own**, 291 million rows, with my own file-name test: twelve release-days in six libraries equal the kept counts to the row.
- **Disclosure.** Proceed: counts for ordinary public libraries, with no person, address or method of harm.

## Must fix

1. **In short: "Nearly every new version's share falls, typically by about six points."** Not so for the releases read: 45 of the 184 with a day 1 before 24 August rose, all litellm's. Proposed: "In every library read but one, new versions' shares nearly always fall, typically by about six points. In litellm they mostly rise, by about 26."
2. **Which way the shares moved: litellm's went up "because 89 per cent of its rows weren't package files".** What matters is how that fraction differs between new and older versions, which the post hoc output gives. Proposed: "litellm's went the other way on 88 of 91, by up to 49.6 points: 89 per cent of its rows weren't package files, and requests for its older versions were for metadata more often (92 per cent) than those for the new one or later (53; post hoc)."
3. **Claims about unread libraries.** "On package files that is still so for ten of the eleven" includes six that weren't read. The flip points protect their majority outcome, not "none": one botocore release could reach half if 39.6 per cent of a day's rows weren't package files, and one of protobuf's at 35.7, ordinary fractions here. Proposed: "On package files that is still so for four of the five read again; litellm's did 15 times in 46, still not most. The other six weren't read, and a release of botocore or protobuf could have reached half." Likewise, "the count of 23 is exact for the rule fixed" should read "the count of 23 follows the rule fixed, with nine libraries' published outcomes carried over".
4. **Drafted change 1 omits litellm's 15 releases.** Two days for most, What a download shows and Where software updates go say that for eleven libraries no release reached half within two days. Proposed, after that clause: "and 15 of its 46 new versions reached half within two days, where we said none did. We haven't read six of the other ten libraries we said that of."

## Optional

1. The brief says releases are reported beside libraries. Give the pooled count: 119 of the 191 read reached half on either count, 15 lost and 15 gained.
2. urllib3's day-30 share of all rows is 66.35, so 66.4, not 66.3.
3. Say that the interval treats the nine carried-over outcomes as measured.
4. Item 3's text for LH033 should also give 23, since that record quotes 26 of 37.

## Not checked

The nine unread libraries' package-file shares; PyPI's post itself (I used LH070's retained figures); ClickPy against PyPI outside urllib3 in August; the drafted changes against every text that carries the notice of 22 December.

Reviewer: a fresh subagent in Claude Code, on Claude Opus 5.6 (claude-opus-5-6) as its harness reports it, 25 December 2026. Same model family as the writer.

## Resolution, by the driving session

25 December 2026. All four must-fix points are taken, in the wording proposed or close to it, with optional points 1, 3 and 4. Record 0.2 carries them.
