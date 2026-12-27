kind: review
date: 2026-12-27
reviewer: Opus 5.6 (claude-opus-5-6), as reported by its harness, not independently checked

# R-0360: reader's review of version 1.7 of the two-days piece

**In short.** Version 1.7 of the two-days piece shortens its notices, and what a reader would come away believing is what the evidence supports. This review found no material problem in the full piece or the short form, and makes three optional suggestions. A check on the kept counts found that the early-share pattern isn't an effect of the log's change of 24 August 2026. The better next measurement is a fresh draw of releases since that date, not a recount of the summer's.

## What a reader would believe, written before reading the record

**Principal finding.** When a heavily downloaded Python library releases, the new version takes most of the share it will hold for the month by the next day, then gains a few points. Older versions stay in heavy use beside it. For most of these libraries (23 of 37 on package files, 26 on the first count) most releases pass half within two days; for a sizeable minority, including numpy and pandas, they don't.

**Observed.** Daily shares of logged requests for 424 releases, April to August 2026, and a partial recount on package files, which lowers most shares but raises litellm's (15 of 46 releases pass half, from none). Old versions' downloads carry the build-server flag more often. The early-share pattern was noticed afterwards, then largely held on 355 unread releases. Fewer lower-ranked libraries pass half, on the first count.

**Explained.** Little. Version limits, old Pythons and frozen version lists are offered as guesses; a later reading makes Pythons too old for a newer version a minority of older downloads in most libraries. Pinned builds are a favoured, unproven reading of the flag gap.

**Caused.** Nothing is firmly claimed. "The first day set" the month's share, and software that "takes whatever is newest", could be heard as mechanism.

**Limits noticed.** Downloads are fetches, not installations, people or machines. The recount is mixed: nine libraries keep their old result, and nearly all the month-on figures, and the build-server and lower-ranked ones, aren't recounted, so the early-share pattern itself rests on the first count. Many libraries sit near the line, and another set might not give a majority. Nothing concerns AI activity directly.

**Two readings.** I read both pieces twice, because they were still being edited when I began. The assessment above was first written from the earlier texts and updated after I read the texts as they would be released, both within the first stage's reading limits. The principal finding did not change. What changed is litellm's opposite move, now in the short notices; "nearly all" of the month-on shares not recounted, where the notices had said all; and old Pythons described as too old for a newer version. The short notice's "nearly all" sits beside a full text that says the month-on shares haven't been recounted, without exception, and a reader comparing them would not learn which were.

## What the round establishes

The measurements could be right and the explanation wrong in one main way: the early-share pattern might come from metadata requests, or from the log changing its count part way through some releases' month. I tested that on the kept tables, after the outcomes were known ([code](../studies/LH011/review/v17r_checks.py), [output](../studies/LH011/review/v17r_checks.txt)).

- Of the 418 releases with a day 30, 319 had both days before the change; their share rose by a median 4.8 points from day 1. For the 82 that crossed it the rise was 2.0, and for the 17 wholly after it, in eight libraries, 3.6, with all 17 rising. So the crossing, if anything, hides some of the rise. These are three different sets of releases, so the differences are descriptions.
- On package files, the four security fixes in LH072 had 75 to 92 per cent of their day-30 share on day 1. That agrees with the pattern, but four releases chosen as fixes, and 17 late ones, don't establish it for the 37.

I reproduced 26 libraries at half on day 1 on all requests, and 21 on package files with nine carried over. "Nearly all the shares a month on" is right: LH072 recounted only those four fixes past day 2.

The pieces keep a share apart from a speed and a fetch apart from a machine, and offer causes as guesses. The chart is legible in light and dark, and its caption says that it shows the first count.

## Material claim problems

None.

## Readability

All optional.

1. Both pieces, 29 September notice: "downloads from Pythons too old for a newer version". LH012 counted only Pythons that every newer release excludes. "Too old for any newer version" is closer, and no longer.
2. Both pieces, 25 December notice: "15 of its 46 new versions reached half, where we'd found none". In the full piece, a notice two below says six reached half on 1 May. Adding "within two days" after "reached half" removes the apparent clash.
3. Full piece, the full text of the 25 December correction says the shares a month on "haven't been recounted", while the short notice says "nearly all". A clause in the section's introduction could say that four security fixes were recounted in LH072.

## Next step

Adjust L-0351. Its recount would show whether the step down the rankings survives on package files, and litellm's day-30 shares would show whether it is an exception. Both are available now and nothing expires, but both only repair figures for last summer, on releases already read.

A fresh draw of releases since 24 August, across the top libraries and both lower bands (P-0003, parked, is the place for it), would do more. The log now counts package files alone, so there is nothing to split. Releases up to late November already have their 30 days. With the measures fixed first, it could test the day-1 pattern, which was noticed after the counts, on unread releases, and compare the bands on one count; litellm would be in it if it kept releasing. It should leave out the 17 late-August releases read here, or report them apart. It can't say why the summer's first count differed between bands, nor why older versions persist.

If only a small read is wanted, take litellm's day-30 shares and `mcp`'s one release, and leave the bands. None of this is urgent: the programme's choice of P-0082, an outward question, as next can stand.

## Resolution, by the driving session

27 December 2026. No material problem to resolve. All three readability suggestions were taken. The next step is recorded under L-0351 in proposals.md for the sweep's gate; no brief was opened here. The first dispatch reached the reviewer while the evidence review's fixes were still being written, so stage 1 was read again on the corrected text before stage 2 was opened. The reviewer saw the names of changed files, this round's evidence review among them, in a git listing during stage 1 and says it opened none.
