# R-0361: a recheck of the two-days piece, version 1.7

**In short.** Version 1.7 clears for release. Every resolution of the two reviews is in the text of both pages, and nothing the resolutions wrote is more certain than its record. I changed neither article. I made one correction in proposals.md, to the new sentence in L-0351.

kind: review
date: 2026-12-27
reviewer: Claude Opus 5.6 subagent (claude-opus-5-6, as its harness reports), a fresh reader of the resolutions. It did not write the text or use the network. This is one reading; its own changes are listed below and go to no other reader.

## What was checked

The uncommitted changes to [the full piece](../articles/two-days-for-most.md), [its short form](../articles/short/two-days-for-most.md), proposals.md and site/_includes/piece-top.njk, against [the evidence review](R-0359-two-days-notices-evidence.md), [the reader's review](R-0360-two-days-notices-reader.md) and the records.

- **The evidence review's five points.** "On the first count" is in the late evening notice of the full piece. The full-text section says "in full and in the same order". litellm's opposite move, the Pythons and "nearly all the shares a month on" are on both pages.
- **The reader's three suggestions.** "Too old for any newer version" and "within two days" are on both pages, and the section's introduction names the four security fixes. The first two replace wording the evidence review had suggested, which is why its exact words are no longer there.
- **Against the records.** "Too old for any newer version" matches the measure in [LH012](../studies/LH012/LH012.md), a Python that every newer release excludes. [LH072](../studies/LH072/LH072.md) took day 30 for one release each of cryptography, pyjwt, starlette and urllib3 and for nothing else, so "nearly all" and the introduction are both right. The figures from LH012 and [LH014](../studies/LH014/LH014.md) match, and the lower-ranked ones are marked as the first count.
- **The reviews' calculations.** I ran both scripts again, [the evidence review's](../studies/LH011/review/v17_notices.py) and [the reader's](../studies/LH011/review/v17r_checks.py). Their output is the same as the kept output, to the byte. The first compares the full-text section with version 1.6 and finds only the two declared pointers changed.
- **Agreement.** The short notices, bodies, summaries, full-text section and colophons agree with one another. The short notice drops "not yet tested" from the reading of boto3 and aiobotocore, but still says that it was made after the counts, and the full text keeps the words.
- **proposals.md.** L-0354 is accurate: all 34 built pages with a revision box show one revision, and each link to earlier revisions finds its section.
- **The built site.** No local link or anchor on the four changed article pages fails. All links to the full text reach its heading. The pages hold the corrected wording.

**Disclosure check:** clears.

## What was changed

1. **proposals.md, L-0351.** "That piece's version 1.7" had no piece before it to point to; it now names Two days for most. The sentence also left out a condition the reader's review had set, so it now says that late-August releases already read should be left out or reported apart. The review counts 17 of these, which are the ones with a day 30. By their release tables, LH011 read 22 releases that came out on or after 24 August and LH014 read 26, so a new draw needs to set aside more than 17.

## What was not checked

The download log and PyPI's post weren't read. I didn't rebuild the figures with code of my own, or look at the pages or the chart as rendered. The site was built before this note existed, so the colophons' links to it are still plain text there and need the next build. External links weren't tried.
