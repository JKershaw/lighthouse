title: Recheck of what resolved LH075's two reviews
kind: review
date: 2027-01-01
reviewer: a fresh Claude agent in Claude Code on Claude Opus 5.6 (claude-opus-5-6, as its harness reports)
started: 2027-01-01 15:29 UTC
ended: 2027-01-01 15:31 UTC
verdict: clears for release; nothing left that must be fixed, after wording changes made in this recheck; no figure changed

# R-0383: do LH075's resolutions hold, on every page they touch?

**In short.** Yes. The record resolves every must-fix point of [R-0381](R-0381-lh075-evidence.md) and [R-0382](R-0382-lh075-reader.md), and its figures match the kept output. The pages around it needed wording changes: several gave the answer without its dependence on the line at half, and a few sentences were wrong or out of date. I made those changes, listed below.

## What I read and did not check

**Read:** both reviews; LH075's record 0.3 and its changes since 0.1; the notices file; the brief with its amendments; `data/output.txt`, `data/size.txt` and every text file in `review/`; the uncommitted changes to eight files, with the text around them; and the passages on other pages that mention the lower groups.

**Checked:** the new and changed figures against those outputs, by eye. Running `analyse.py` again gave `data/output.txt` unchanged. Every relative file link in the changed files resolves, and no added line has an en or em dash.

**Not checked:** anything online; the reviewers' code, which I didn't rerun or read; the raw counts; the pages as rendered; links to headings. I am the same model as the writer and both reviewers.

## Changes I made

1. **README.md, the summaries of Rarer further down and its short form, and the investigation page's In short:** added "With the line at 45 per cent of downloads instead of half, the comparison of the two lower groups isn't settled." The record's own In short says this (output.txt, check 4a: "3.7 points (-2.6 to 10.4)", "not settled"). The investigation page's list entry for LH075 and programme.md's notice under LH014 now say it too.
2. **Where software updates go, the notice:** added that a typical new version still held a smaller share, 17 per cent against 28 (output.txt, Description: "17.2%" and "27.8%"). R-0382's first point applied here too.
3. **programme.md, the notice under LH014:** added that two tests don't bear out, between the two bands, the reading that answer gives.
4. **programme.md, the checkpoint:** it said "the interval is already narrower than the line". It isn't: the interval runs from -4.7 to 6.5, which is 11.2 points wide. It now says that the upper end, 6.5 points, is below the 10-point line. It also says that the same libraries' fall is for ranks 51 to 500 and was read after the result.
5. **The investigation page:** the synthesis is version 1.6, not 1.5. The last section still offered LH014's reading with no word of the two tests; it now mentions them.
6. **Rarer further down and its short form, the conclusions:** "Whether that holds for package files alone isn't established" is now "Whether that held for package files alone in those months isn't established", since autumn has been measured.
7. **notices.md:** it said the short form of Where software updates go doesn't report the step. It does, in its notice of 29 September 2026. The file now says it was looked at and left, because it gives the step as first counted and says those libraries haven't been recounted. It also limits the two tests to the two lower groups.

I changed nothing in LH075.md.

## Judgements

- **The failed date tests** are stated honestly: in the record's In short, Answer and Method, in the notices on the articles and on LH014's record, and in programme.md and the investigation page. The front page and the article summaries leave them out and link to pages that have them. That is acceptable, because the answer is the same on the libraries whose dates are all confirmed.
- **Readings made after the result** are labelled in the record, with the number of comparisons, and in proposals.md. L-0351 is named as what could test them.
- **"About one in eight" in each group** is loose for 11.6 per cent, which is nearer one in nine. The exact figures are in the notices, so it can stand.

**Still must be fixed:** none. On release, the record's header and its Next section still need their planned change to version 1.0.

**Combined disclosure:** clears. These are public counts by group; no package is named as slow to take a fix, and nothing added here changes that.
