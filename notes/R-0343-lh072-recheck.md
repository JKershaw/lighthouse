# R-0343: recheck of LH072 record 0.3 and the notices of 25 December 2026

**In short.** Cleared for release, with the wording changes below already made.

## What I checked

- Every new figure in the notices, summaries, accounts and record against LH072's output, post hoc output, share tables and LH005's daily counts, offline. `analyse.py --baseline` still gives 26 of 37.
- All nine must-fix points of [R-0341](R-0341-lh072-evidence.md) and [R-0342](R-0342-lh072-reader.md). They are resolved, except that the investigation page still said `mcp` was at half of "all downloads"; fixed below.
- Agreement between the front page, investigation page, programme.md, pieces and record; version numbers, relative links and dashes.
- Disclosure: proceed. Counts for ordinary public libraries only.

## What I changed

1. Six pieces and short forms (Two days for most, Rarer further down, Where software updates go), LH011 and LH014: litellm's shares are higher "because most requests for its older versions were for metadata" became "because requests for its older versions were far more often for metadata than those for its new ones". Most requests for its new versions were for metadata too (53 per cent, against 92).
2. investigations/software-updates.md: `mcp` "at half of all downloads" became "of all logged requests". PHP's order "isn't established for downloads alone" became "an order that held when Python's package files were counted alone", with a link to LH072. A stray comma went.
3. README.md: the same comma went.
4. What a download shows and its short form, older notices: "as the title says" became "as the title then said", and "the title now says downloads" became "the title was changed to say downloads".
5. LH072.md: urllib3's day-30 share of all requests, 66.3, became 66.4 (0.663514), and the 0.3 correction line says so.

## What stays open

- LH072's header still says "status: not released" and "reviewed: 0.1 (R-0341)". The release step should update both, and P-0081's "started" in proposals.md.
- The bodies and charts keep the shares of all requests, under the notices. What an image holds still gives `mcp`'s half as downloads, under its 22 December notice.
- `mcp` and the lower bands wait in L-0351.
- I didn't open PyPI's post, query ClickPy or look at rendered pages.

Reviewer: a fresh subagent in Claude Code, on Claude Opus 5.6 (claude-opus-5-6, as its harness reports it), 25 December 2026. Same model as the writer and reviewers, so not independent confirmation.

## Resolution, by the driving session

25 December 2026. The wording changes stand. Change 7 is reversed: that column gives the published shares, and urllib3's was 0.663465 (LH011), so 66.3; today's read gives 0.663514. The two header fields and the entries for P-0081 are updated with the release.
