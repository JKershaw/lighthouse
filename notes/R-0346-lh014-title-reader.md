title: R-0346: the reader-and-inference review of the retitled LH014 piece and the changes beside it
kind: review
date: 2026-12-25
authors: a Lighthouse review subagent in Claude Code on Opus 5.6 (claude-opus-5-6), as reported by its harness; same model as the round's writer, so a contribution and not independent confirmation
reviewed: Rarer further down 1.3 and Two days for most 1.5, with their short forms, and the dated notice in LH070, as uncommitted on 25 December 2026
opened in stage 1: the two pieces, their two short forms, and README.md from its top through "Findings" (which took in "The watch", outside the brief). AGENTS.md was in context from the harness. The section below was written then and is unchanged

## What a reader would believe, written before reading the record

**The finding, said back.** When a very popular Python library puts out a new version, that version usually takes about half the traffic within two days, while older ones keep being fetched. Among less popular libraries this happens less often: roughly 70, 48 and 26 per cent of libraries, going down. The title says "logged requests", but I would probably retell it as downloads, as the body and the chart do. Counting real files only, the top group is 23 of 37; nobody has recounted the others, so the decline is firm for requests and open for files.

**Observed.** Daily shares by version, for top libraries and for random samples below. Shares are mostly set by the first full day or two, then creep up.

**Explained.** Little, and tentatively: further down, less of a library's traffic follows its newest version at all, even before a release. That was noticed afterwards. Mirrors are ruled out.

**What caused what.** Nothing is claimed. I might still leave thinking that popularity itself speeds uptake, or that smaller libraries' users update slowly, though the piece says rank is not a reason and a low share is not a slow spread.

**Limits noticed.** A download is a fetch, not a person, installation or run. Metadata requests inflated the counts until 24 August. Many top libraries sit near the 50 per cent line. The lower groups are samples with wide ranges, and the middle one could fall either side of half. It covers five months, and shows nothing about AI. The stacked corrections make it hard to tell which numbers stand.

## What the round establishes

The new titles, summaries, openings and captions say what was counted. The figures behind them agree with the records: 26 of 37, 25 of 52 and 9 of 35; Pillow at 53 and then 64 per cent, sentry-sdk at 31 and 31; requests at 55 and 49, pandas at 28 and 22. "By the next day" in Two days for most also holds on package files (post hoc: 21 of 37 libraries on day 1 alone, 26 on all requests). Both charts were looked at in light and dark; they are legible, and their captions now correct the word "downloads" drawn in them.

Could the measurements be right and the explanation wrong? Yes, in one place. The pieces explain the step by how much of a library's traffic follows its newest version. That rests on requests of both kinds, and LH072 found that the metadata part differs between new and older versions (in litellm, 53 against 92 per cent), so some of the step could be metadata. A check on kept counts ([code](../studies/LH014/review/r0346_gradient.py), [output](../studies/LH014/review/r0346_gradient.txt); post hoc, seven uniform shifts) suggests an ordinary shift would not remove it: with every share six points lower, 23 of 37, 21 of 52 and 6 of 35 pass. That assumes the lower bands behave like the top, which nobody has measured, and litellm shows a library need not. It isn't evidence for the pieces to quote.

## Material claim problems

**1. The conclusion says what the notice withholds.** The notice says that whether fewer pass further down isn't established for package files. The conclusions still state it, of downloads, without that limit. Evidence: LH072, Limits, "Not recounted: LH014's 160 libraries".

- articles/short/rarer-further-down.md: "So what counts as an ordinary spread depends on where a library sits, and a watch needs a baseline for each part of the rankings."
  Replace with: "So, counting every logged request, what is ordinary depends on where a library sits, and a watch can't take its baseline from the top alone. Whether that holds for package files alone isn't established."
- articles/rarer-further-down.md, "What this does to what we said before": "A new version taking half the downloads within two days is common among the libraries almost everything depends on, and less common below them, where most libraries are."
  Replace with: "A new version taking half the logged requests within two days is common among the libraries almost everything depends on, and less common below them, where most libraries are. Whether that holds for package files alone isn't established."

**2. The explanation leaves out the counting.** articles/rarer-further-down.md, "A smaller share, set early": "So what changes down the rankings seems to be how much of a library's downloads follow its newest version at all, before any release, more than how fast they move to it." Evidence: LH072, "Which way the shares moved": metadata's part differs by version, and in litellm it hid 26 points of the new versions' typical share.
  Replace with: "So what changes down the rankings seems to be how much of a library's logged requests follow its newest version at all, before any release, more than how fast they move to it. Some of that difference could come from the metadata requests, if installers read them more often for older versions of some libraries than of others; we haven't measured that here."

## Readability

Optional:

1. In both Rarer notices, "until this evening" will date; "until version 1.3" would not.
2. In Two days for most, the chart caption could add that litellm's typical first-day share is 36 per cent on package files, not 10, since its line moves most.

## Next step

L-0351 is worth doing, and is small. The days are held now, and by our kept totals the reads are about 113 million rows for ranks 501 to 5,000 and 3.7 billion for ranks 51 to 500, against the 10.9 billion LH072 read. It can tell a step in package files from one made by metadata. If its brief adds the day before each release, it can also test problem 2's explanation on package files. It can't say why older versions are fetched, and it isn't a replication: same libraries, same releases.

P-0003, parked, asks the wider question on new releases. Everything uploaded since 24 August is logged as package files only, so a fresh draw needs no split by file name, and its thirty-day windows have been closing since late September. It would test the step, the eve share and the present pace together. If only one is done, P-0003 would teach more; L-0351 is the one that settles these pieces' correction. LH014's own releases from 24 August on are too few to stand in for either (9, 18 and 3 libraries). Neither need displace P-0082, the choice already made.

## Disclosure

Checked with the public record under schedule/research-safety.md: counts of ordinary public libraries and wording about them. No concern.

Not checked: ClickPy itself (no network), the raw query files, and other reviewers' notes, including R-0345 and its title_check files, which were left unread as instructed.

## Resolution, by the driving session

Both material problems are taken, in the reviewer's words. "Until this evening" is now "until version 1.3". The caption suggestion about litellm is left: the notice above that chart already says how its share moves. The next step stays a lead (L-0351), for the horizon gate, with the reviewer's sizes and the day before each release added. The driving session has the reviewer's own list of the files it opened in stage 1 and did not inspect its transcript.
