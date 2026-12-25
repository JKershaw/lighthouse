title: Evidence review of the 25 December correction to the title of Rarer further down, and the changes that go with it
kind: review
date: 2026-12-25
authors: a Lighthouse review agent in Claude Code, on Opus 5.6 (claude-opus-5-6, as its harness reports it, not independently checked)

**In short.** The new title and summary are true of all logged requests, and every changed figure recomputes. One thing must be fixed: both forms of Two days for most give the counts further down the rankings without saying they haven't been recounted.

## What was checked

- **Figures**, from the retained counts with my own code ([code](../studies/LH014/review/title_check.py), [output](../studies/LH014/review/title_check.txt); replay with `python3 studies/LH014/review/title_check.py`).
  - All logged requests: 26 of 37, 25 of 52 and 9 of 35 (70.3, 48.1 and 25.7 per cent). The median library's first-day share falls too: 57.6, 48.1 and 22.7 per cent.
  - Pillow 12.3.0: 52.7 per cent of 20.0 million on 2 July, 63.6 on day 30. sentry-sdk 2.64.0: 30.8 on 1 July, 31.2 on day 30.
  - 12 May, all requests: requests 2.34.0 had 35.2 of 64.3 million, 54.8 per cent; pandas 3.0.3 had 27.7 per cent of 25.7 million. Package files alone: 49.0 and 21.5. A month on: 60.7 and 32.3, from LH011's counts of all requests, so "on the first count" is right. Two patch releases of requests followed.
  - "Half of all logged requests by the next day" holds for most: 26 of the 37 have a median first-day share above half.
  - Package files: 20 of the 28 libraries read again pass, and 3 of the 9 kept, so 23 of 37; aiohttp, pydantic and rpds-py drop out; the median change is -6.2 points without litellm; litellm reaches half 15 times in 46.
- **Words.** By LH070 a row is a GET answered with file content, all or part, of a package or, until 24 August, a metadata file. "Logged requests" and "fetches" both fit, and neither claims a whole package.
- **LH070's notice** agrees with LH072 and with the recomputation. "Nearly all the shares a month on" is right, since LH072 read four fixes on day 30.
- **Charts**, rendered light and dark: both say "downloads" and show 26 libraries at the top, as the new captions say, and both are legible.
- **Versions and links.** Headers, colophons and Corrections agree (1.3 and 1.5). Every relative link resolves except R-0346, the next review.
- **The rest of the four articles**, for sentences that contradict the new title, opening or caption. The body of Rarer further down still says "downloads", but its notice says the figures are of all logged requests, and that is enough.

## Must fix

1. **articles/two-days-for-most.md and articles/short/two-days-for-most.md**, the notice of 25 December. Each piece's notice of 29 September, afternoon, says new versions "reached half of the downloads within two days" for 25 of 52 and 9 of 35 libraries further down; the short form opens it "Further down the rankings, fewer libraries' new versions reached half of the downloads". That is the claim the retitled piece now says isn't established for package files. The notices of 25 December list what wasn't recounted and leave these libraries out, so a reader may set 23 of 37 beside 25 of 52. The notices in Rarer further down and Where software updates go do name them.
   - Quoted, the same in both: "The shares a month on, and those by build server, haven't been recounted ("
   - Replace with: "The shares a month on, those by build server, and the libraries further down the rankings (25 of 52 and 9 of 35, below) haven't been recounted, so whether fewer pass further down isn't established for package files alone ("

## Suggestions

- The version 1.3 lines say only the title and summary changed. The opening and, in the full piece, the caption changed too. "Changes the title, summary and opening" would be complete.

## Not checked

- No network request was made: PyPI's post and ClickPy were not read again, and LH072's counts were taken as retained.
- The resampling intervals and the counts at 49 and 51 per cent weren't recomputed; they match LH072 as quoted and were recomputed in [R-0341](R-0341-lh072-evidence.md).
- The other pages that quote these figures were looked at only for the point above.

## Disclosure

Nothing here adds to what is already public: public libraries, public counts, no exposed system, person or method of misuse. The reviewer is of the same model family as the writers, so its agreement is a review contribution, not independent confirmation.
