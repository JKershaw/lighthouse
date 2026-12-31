title: Recheck of LH076 record 0.1, what the two review rounds wrote about European authorities' monthly breach counts
kind: review note
date: 2026-12-31
reviewer: a fresh Claude Code subagent, Claude Opus 5.6 (claude-opus-5-6) as its harness reports it, not independently checked. Model disclosure: the coder, the writer and both reviewers run on Anthropic's models too
reviewed: studies/LH076/LH076.md version 0.1, at commit 893c2d5, with the uncommitted texts in investigations/ai-cost-and-spread.md, investigations/model-found-bugs.md and programme.md
verdict: cleared for release, with the small wording changes listed here

**In short.** The record is cleared for release. Every point accepted from the two reviews was acted on, and the figures agree with the data files. I found one statement the data didn't support, that Sweden's statistics came up "only" for 2019 to 2022, and a few sentences that were firmer or harder to follow than they should be. I changed those. No figure, class or data file changed.

## What was checked

- **The evidence review's six points** ([R-0374](R-0374-lh076-v01-evidence.md)). All six are in the record. Spain's 23 months are also in `census.csv` and in a dated correction to the checkpoint. The new wording on Sweden went further than the reviewer's (change 4).
- **The reader review's three points** ([R-0375](R-0375-lh076-v01-reader.md)). All three are resolved. The record says how the searches were asked and that the domain setting isn't recorded, keeps that as an inference, warns that the seven "other counts" could hide a series, names the early stopping, and gives the Norwegian lead as secondary and unread.
- **Figures, recounted from the data files with a few lines of my own.** 62 limited searches, 1,029 results, 193 on the listed domain (18.8 per cent), 27 searches with none, nine authorities with none; 39 requests, 28 answered 200; one request for six of the "other counts" and two for Latvia. The logged addresses show the Norwegian secondary reports and none on that authority's domain. `tally.py census` prints the same classes, and `reach.py` still matches `reach.txt`. The 205 results, 24 searches and seven authorities with other addresses counted, and the 0 found at each stop, were read from [recount.txt](../studies/LH076/review/recount.txt), not redone.
- **P-0086, the line under P-0061, item 12 and the programme checkpoint** against the record. Figures, certainty and who did what agree. The outage study's record is due on 8 January 2027, as the checkpoint says.
- **The sentence added to investigations/model-found-bugs.md** against [the LH036 checkpoint of 31 December](../studies/LH036/checkpoints/2026-12-31.md). The two dates, the three unchanged values and the catalogue's date all match, and it is marked as not yet reviewed. No change.
- **Disclosure.** The combined text raises no concern under [the research safety rule](../schedule/research-safety.md).

## Changes made

1. **Record, title.** Before: "A search that found one and reached too few of their sites to say". After: "A search that found one and was too thin to say". The reader review showed that how the search was asked, and how few pages were opened, matter as much as reach.
2. **Record, header.** The line on where figures come from now says that Spain's months were corrected from 22 to 23 in commit 429aac3. The census commit alone gives 22.
3. **Record, In short.** Before: "Nor is one the number there are: most of our search results came from sites other than the one we asked for, perhaps because of how we asked, we opened few pages, and the planned second check wasn't made." After: "There may well be more. Most of our search results came from sites other than the one we asked for, perhaps because of how we asked. We also opened few pages, and the planned second check wasn't made." We don't know that one is wrong, and the old sentence ran two reasons together.
4. **Record, Findings.** Before: "Sweden's own statistics came up only for 2019 to 2022, Austria's 2025 report came up". After: "The Swedish statistics we could date, by address or by reading, were for 2019 to 2022, though some Swedish results weren't opened. Austria's 2025 report came up". Several results on the Swedish authority's site have addresses that don't show what they are, and one is a report on attacks with no year in its address. They weren't opened.
5. **Record, Method.** "a possible third found in review" is now "two possible ones found in review", and the paragraph on early stopping is the fourth bullet, opening "The coder often stopped early. The brief says to do so only when a monthly series is met." It described a departure without counting it.
6. **Brief, In short.** Before: "nobody checked its results a second time, and it reached few of the authorities' own sites, so one is what we found and not how many there are. A short record of that comes next." After: "the planned second check wasn't made, and few pages were opened, so one is what we found, and there may well be more. [The record](LH076.md) says what was done." The searches brought up pages on the listed domain for 22 of the 31, so "few" sites was wrong, and the evidence review has since looked behind six codes.
7. **Investigation page, item 12.** Before: "before it reached Spain, and one isn't how many publish them: most search results came from other sites, perhaps because of how we asked, few pages were opened, six authorities couldn't be read, and the planned second check wasn't made." After: "before it reached Spain, which we already knew of. There may well be more: most search results came from other sites, perhaps because of how we asked. Few pages were opened, six authorities couldn't be read, and the planned second check wasn't made."
8. **P-0086, Limits.** Added: "For (a), Austria's statement is known only from a secondary account, and its robots.txt couldn't be fetched either." Part (a) plans to read these statements, and one of the four may not be readable.

## Still required before release

Nothing in the text. Two routine updates come with the release: the header's version, reviewed and status lines, and the "Next step: the record's reviews" line under P-0061, which will be out of date.

## Not checked

- Any authority's page, or the 287 for October 2025. There was no network, so what the pages say rests on the census and the evidence review.
- How the coder called the search tool. Its transcript isn't held here.
- The cost figures, taken from the checkpoint.
- The LH036 checkpoint against its raw data, and the rest of investigations/model-found-bugs.md.

**Verdict: cleared for release.**
