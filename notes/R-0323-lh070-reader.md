# R-0323: reader-and-inference review of LH070 (record 0.2 and its drafted notices)

Reviewer: a subagent of a Claude Code session, on Opus 5.6 (`claude-opus-5-6`), as its harness reports it and not independently checked. 22 December 2026. No network request was made.

Opened in stage 1: `studies/LH070/LH070.md` (header, "In short", "Answer", "Drafted notices"; a list of its headings was also seen) and `README.md` (opening and "Findings"; headings also seen). Nothing else.

## What a reader would believe, written before reading the record

**Finding.** A line in PyPI's download log means a server sent file content, whole or part, so lines after a malicious package was pulled mean it was still being delivered. Separately, the log counted small metadata files until 24 August 2026, so Lighthouse's earlier download counts are too high.

**Observed, explained, caused.** The configuration and code appear to have been read, not tested. The metadata counting appears to be PyPI's own statement. Removal appears to leave files in place, which explains the later lines. No cause is offered for who fetched.

**Limits noticed.** Files might be deleted by other means; one client can make several lines; nobody measured how far shares move, or which way.

**Each notice, met cold.**
- LH040, LH056: content was probably served after the pull; conclusions stand.
- LH066: the lines fit the packages having been removed; no installs shown.
- Pace pieces, LH011, LH014: a correction. Counts are too high and the headline about libraries passing half might be wrong.
- What a download shows, LH005: the big daily number is inflated.
- Old versions: the main week is sound, the earlier test is not clean.
- Synthesis: two-day and `mcp` figures are in doubt.
- What moves a pin and the others: Python shares are mixed, by an unknown amount.
- Seven nothings: the zero was the log's rule, and PyPI had already said so.

---

*Everything below was written in stage 2, after reading the record, its brief, sources, scripts and earlier outputs, P-0081, the investigation page and the pieces and records the notices touch. Long pages were read in the parts that carry download figures, not end to end. The one calculation is [reader_bounds.py](../studies/LH070/review/reader_bounds.py) ([output](../studies/LH070/review/reader_bounds.txt)). It uses published or retained figures only; no share was compared across 24 August, because P-0081 leaves that to its brief.*

## What the round establishes

- **The explanation holds at the strength the record gives it.** A row meaning "content was served, whole or in part" follows from the logging condition, and the record keeps what is permitted apart from what production did. The older counts being too high is PyPI's own statement, and the step shows in kept totals. I found no other reading of these sources that would leave the measurements right and this explanation wrong.
- **The LH040, LH056 and LH066 notices are true of their records** and claim no installs, people or causes. The LH013 and Seven nothings notices are true and agree with that piece's title and summary.
- **What fails is reach.** Some notices leave a comparison, a title or a short form standing on the figures they qualify.
- **How much is at stake** (derived, post hoc). Suppose each library's metadata fraction were its own late-August fall, an untested assumption. Then of the 26 libraries where most releases passed half, 11 have a typical release that stays above half whatever the metadata requests were for, and 15 could fall either side. Of the eleven where none did, ten stay below and litellm could fall either side. "Could change" is fair.

## Material claim problems

**1. "A month after two fixes", the essay, LH033 and LH034: the notice clears figures but not the comparisons built on them.**
- *Passage:* "In A month after two fixes, the essay, LH033 and LH034, add: The PHP and Node.js figures aren't affected."
- *Evidence:* The piece says "on the day after release every PHP branch was below every Python fix, and on days 14 and 30 every branch was above", and that Node.js's lines were "counted the same way from a different server". LH034's table says "same unit, different index". All the Python days there fall between 8 May and 9 July, when PyPI counted metadata requests, and nothing read suggests nodejs.org's count includes any. On day 30 the lowest PHP branch is 75.0 per cent and the highest Python fix 72.3. Under the assumption above, that Python figure could be anywhere from 59 to 100. A reader told only that PHP and Node.js are unaffected would keep the crossing.
- *Proposed:* "The PHP and Node.js figures themselves aren't affected, but the comparisons with Python are: the Python shares count a second kind of request, so they weren't counted the same way as Node.js's, and where PHP's or Node.js's shares sit above or below Python's isn't established." In the piece and essay, also say that the Python figures "we followed in September" were read in September and count days from April to August. In LH033 and LH034, name the comparator tables.

**2. "What a download shows", LH005 and the synthesis: the text isn't written out, and the reader isn't told the title is in question.**
- *Passage:* "The same correction, ending: The days its shares count are all earlier ..."; and "The pace pieces' correction, naming the two-day figures and every figure for `mcp`'s downloads as the ones affected."
- *Evidence:* Taken literally, the shared text would put false sentences into a piece about one library: "Nearly all the days", "About one release in five or six was also followed across the change", "how many libraries pass half could change". The title says a release "was half of a library's downloads within two days", and the opening gives 48 per cent. The draft says the shares are mixed but never that this leaves the title unestablished.
- *Proposed, What a download shows and LH005:* "*Correction, 22 December 2026.* We called every line in PyPI's log a download of the library. Until 24 August 2026 it wasn't: PyPI says its log also counted requests for the small metadata files that installers read to weigh up a version ([its post of 31 August](https://blog.pypi.org/posts/2026-08-31-download-counts/)). Every day this piece's shares count is earlier. So the 3,201,463 downloads on 3 April almost certainly include such requests, and the shares by version, installer and build-server flag mix both kinds. We haven't measured by how much, or which way, so whether the new version was half of the actual downloads within two days, as the title says, isn't established ([what we checked](../studies/LH070/LH070.md))."
- *Proposed, the synthesis:* the same first three sentences, then: "That affects every figure here for `mcp`'s downloads, the figures for how many libraries' new versions pass half within two days, and the test on releases from November 2025 to March 2026. Their counts are too high, and we haven't measured how far the shares move, or which way, so the two-day pace isn't established for downloads alone. The weeks from 21 September to 11 October, the pins and the published images aren't affected."

**3. Two short forms are missing from the list.**
- *Passage:* the headings "**What a download shows** and record LH005" and "**Where software updates go** (the synthesis)".
- *Evidence:* Both short forms open on the affected figure: "48 of every hundred downloads of the library, more than three million of them". Neither is named, though other headings name theirs, so LH070-apply would leave them uncorrected. LH006 also quotes LH005's shares (48.1, 54.0 and 59.8 per cent) and is missing from the records list and from "What it touches".
- *Proposed:* add "and its short form" to both headings, with the texts in 2, and add LH006 to the group with LH007, LH033 and LH034. The short forms of What an image holds, A month after two fixes and Old versions, new Pythons give no affected share and need nothing.

**4. The pace correction says "every share" where it isn't every share.**
- *Passage:* "every share here, a new version's, an installer's or a build server's, is a share of both kinds of request together."
- *Evidence:* The sentence before says "nearly all the days". Of LH011's 424 releases, 22 have both deciding days after the change, as do 26 of LH014's 491 ([evidence_retained.txt](../studies/LH070/review/evidence_retained.txt)), and month-on shares run into September.
- *Proposed:* "and nearly every share here, a new version's, an installer's or a build server's, is a share of both kinds of request together."

**5. Summaries will go on stating the affected result plainly.**
- *Passage:* no notice changes a summary. "Two days for most": "For most of them, that first jump took the new version past half". "Rarer further down": "for 26 of them most of those versions were half of the library's downloads within two days". "What a download shows": "already about half of all the library's downloads". The synthesis: "reached half its downloads within two days".
- *Evidence:* A summary can be read where the notice isn't. The record says these counts are too high as counts of downloads and that the effect on shares isn't established.
- *Proposed:* add one sentence to each of these four summaries, and to their short forms' summaries where they give the figure: "PyPI's log then also counted requests for small metadata files, and how far that moves these shares isn't measured." The titles can stand with the notices.

## Readability

Optional.

1. The LH040 and LH056 notices say "metadata files" without explaining them. Add "the small files installers read to weigh up a version", as the pace notice does.
2. "Old versions, new Pythons" says of the small files "whether the log counts [them] we do not know". Its notice could say plainly that this is now answered: it did until 24 August 2026, and not in the week counted.
3. In the record's In short, "are too high as counts of downloads" could add "what that does to the shares we published isn't known". That is the point most readers of the pieces will need.

## Next step

**Take P-0081, but make the direct split the main measurement.**

- **The offline route can't settle it.** Comparing the same versions either side of 24 August measures a settled version's share in one late-August week. The published claim is about a version's first two days, when installers may read metadata in a different proportion. It could show that shares move, not whether the 26 of 37 stands. If run, fix earlier week-pairs as its baseline first.
- **The split by file name can settle it.** It separates package files from the rest on the same release days, so it gives the package-only share directly. Before a brief relies on it, one bounded query should check that ClickPy's `pypi.pypi` holds file names for the April to August days, with metadata names visible. LH013 found none on 17 November, which is after the change and so shows nothing about earlier rows. PyPI's published urllib3 split for 18 to 24 August is a ready check on the method; ClickPy ran 5 to 7 per cent low on 18 to 20 August.
- **Choose the sample by what can change.** The bounds above suggest reading all 15 undecided libraries and litellm, plus a few from the settled groups as a check on the assumption, rather than a thin sample of everything. Include the four Python security fixes, since problem 1 rests on them. Fix what would count as the finding standing before any share is read.
- **A cleaner companion:** the same two-day measure on releases since 25 August, where the log counts package files only. It would say whether the pace holds now, but not how wrong the old figures were, so it adds to the split and doesn't replace it.

## Combined disclosure

This version, with its drafted notices and linked studies, clears the check.

## Resolution, by the driving session

22 December 2026. All five problems are taken, in the wording proposed or close to it, and all three readability points. The notices were then written into the texts themselves, so that the recheck reads what would be published. P-0081 is rewritten around the split by file name. The review's cost: 1.44 USD at list rates.
