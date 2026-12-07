# R-0273: evidence review of the GH Archive piece, version 0.1

**In short.** An evidence review of the draft piece on GH Archive's hourly files, its short form and its figure, against study LH046's retained counts and sources. Every count, date and quotation reproduced from the data, and the figure renders correctly in light and dark; but four statements must change before release: the title calls the archive GitHub's, one sentence says only pushes, new branches and deletions were ever wholly absent when other kinds were too, the post hoc hourly-budget reading lacks its number of comparisons, and "going back to 2015" misdates the archive. Verdict: must-fix findings.

- **Reviewed:** articles/gh-archive-missing-pushes.md, articles/short/gh-archive-missing-pushes.md and articles/gh-archive-missing-pushes.svg, version 0.1, draft, as of commit da3321f.
- **Reviewer:** a fresh Claude Code subagent on Claude Opus 5.5, dispatched by the Research run of 7 December 2026 as the step 4 evidence review. Not relayed. Cost not separately recorded here.
- **Date:** 7 December 2026, offline; nothing fetched.

## What I read

AGENTS.md; notes/writing.md ("Shared style and openings", "Pieces and short forms"); schedule/research-safety.md. Primary sources: studies/LH046/LH046.md (record 0.4), brief.md (protocol 0.1 and amendments 1 and 2), searchlog.md, data/hours.csv, data/minutes.csv, data/results.txt, data/recheck-2026-12-07T1414Z/hours.csv and minutes.csv, review/recheck/december-output.txt, data/sources/gharchive-org.txt and githubstatus-incidents.json (for the quotations). Also, for consistency only: the LH046 lines of investigations/ai-cost-and-spread.md and programme.md, the notices in articles/who-watches-the-internet.md and articles/what-we-can-see.md, the control-type definition in scripts/analyse.py and review/recheck/december.py, and the diff between studies/LH046/figure.svg and the piece's figure. No other note in notes/ and no git history beyond `git log -3`.

## What I reproduced

Code: [studies/LH046/review/piece/check_piece.py](../studies/LH046/review/piece/check_piece.py); output: [check_piece-output.txt](../studies/LH046/review/piece/check_piece-output.txt). Replay: `python3 -I studies/LH046/review/piece/check_piece.py` from the repository root. It reads only the retained CSVs.

All of these match the piece, short form, figure, alt text and caption:

- 452 distinct first-run files, dated 1 January 12:00 to 8 November 12:00 2026, all HTTP 200, none empty; Last-Modified 5.03 to 5.38 minutes after each hour's end (re-check 5.05 to 5.12). Read times 8 November 19:39:21 to 20:01:03 UTC and 7 December 14:14:46 to 14:18:55 UTC (the colophon's "14:19" rounds the end up; acceptable).
- 2026-12-02-15: 5,805 events, 2,277 pull request, 1,033 issues, 822 issue comment, 354 star (WatchEvent), 0 push, create and delete; events in all 60 minutes. 2026-10-01-12: 70,908 of 92,323 pushes.
- Panel: 272 files, 90 without pushes; 26 of 176 to 14 October; 64 of 96 from 15 October; per hour from 15 October 17, 15, 16, 16 of 24 ("between 15 and 17"). Push, create and delete all present or all absent in every row of both runs (458 + 122 rows).
- Runs: first 2026-09-01-12 to 09-05-6, 16 files; longest 2026-10-26-12 to 11-02-12, 29 files.
- Re-check: 116 files, all 200, none empty; 79 without pushes (68.1 per cent); 16 runs, longest 18, 2026-12-01-3 to 12-05-9; 9 of 29 days with no push in all four files.
- Medians of PushEvents in files with pushes: 124,358 (16 references, all with pushes), 61,826.5, 35,699.5, 7,770 (n = 37). Push-free panel files from 15 October: median 3,955.5 events ("3,956").
- Control ratios, December, against September nearest-hour baseline: 0.641 (n = 79) and 0.532 (n = 37). My baseline is the median of the four types' sum; the record's scripts use the sum of the four medians (6,945.5 against my 6,939.5 at hour 0); the ratios round the same either way.
- References: pull request events 11,989 (1 January), 4,659 (1 May), 442 (1 June), 95 (15 August); four control types 21,503 and 189; push shares 74.78, 97.58, 97.89 per cent. 2026-09-05-0: no pushes, 30,009 pull request events, 2.503 times 1 January's.
- 14 October: last push at minute 59 (12:00), 57 (13:00), 45, 42, 39, 42, 28 (14:00 to 18:00), 7 (19:00), none from 20:00 to 23:00.
- December within-hour: 37 files with pushes, 33 partial push hours, 29 from minute 0 and 4 starting mid-hour; 28 fit the shape, 5 do not (2026-11-11-21, 11-14-15, 11-20-15, 11-30-9, 12-06-15).
- Figure text: 388 files plotted, 169 without pushes; 1 September to 14 October totals 1,328 to 137,844, 82 per cent between 40,000 and 140,000; recoveries between 18 and 26 October peak at 65,575 and 85,759 ("about 86,000"); from November the maximum is 44,514 (22 November 09:00); reference median 158,693 ("159,000").
- Quotations: "the public GitHub timeline" and "aggregated into hourly archives" are on GH Archive's page (data/sources/gharchive-org.txt); "repository push events (12m)" on 22 October is in githubstatus-incidents.json.
- Six re-reads: identical size, sha256 and event count on 8 November and 7 December (december-output.txt, comparison 4).
- Short form: 246 words between title and byline, within the 150 to 250 asked; no em or en dashes in either text.

## Other checks

- **Absolutes in title and summary.** Each carries "in the hours we sampled" and a window (1 September to 6 December 2026, and the sub-windows). Pass, apart from M1 on attribution.
- **Observation and interpretation.** The piece says plainly that the counts are of the files, not GitHub, and labels the "GitHub had the pushes" inference as an untested interpretation. Pass.
- **Cause.** Stated as unknown in summary, body and short form; incidents said not to be linked. Pass.
- **Post hoc.** The hourly-budget reading is called a guess made after the fact, and the December test is called weak; the number of comparisons is missing (M3). The record's other post hoc readings (the seven-day split, pull request review comments) are not in the piece. The piece's caveat that the December test came from data "we had not seen" is true of the files; the record adds that the fit classes were defined after the per-file aggregates were seen (optional O3).
- **Re-check not a replication.** Said in the body ("a second sample of different hours ... not a repeat") and the short form ("a second sample rather than a repeat"). Pass.
- **Harm or compromise.** None claimed; the piece says it is about an instrument and shows no AI system doing anything. Pass.

## Findings

### Must fix

**M1. The title calls GH Archive "GitHub's".** Passage (piece and short form title): "GitHub's hourly public archive often held no pushes at all". GH Archive is an independent project that records GitHub's public timeline (data/sources/gharchive-org.txt); the piece's own body calls it "a free public archive" that collects GitHub's timeline. A title is read without the body, and "GitHub's archive" most naturally reads as GitHub's own, which also leans towards one of the two candidate causes the piece says are unknown (GitHub's feed against GH Archive's collection). Proposed fix: "GH Archive, the hourly public record of GitHub's events, often held no pushes at all", or "the hourly public archive of GitHub's events", in both titles.

**M2. "The whole-type absence is specific to pushes, new branches and deletions" is not true of the files.** Passage (piece, "The rest thinned too"): "So the whole-type absence is specific to pushes, new branches and deletions, but nothing shows the rest of the feed is complete either." Also "still held pull requests, reviews, issues, comments, stars, forks, releases and the rest". Evidence (check_piece-output.txt, section 7; december-output.txt, last section): pull request review comments were wholly absent from 26 of 116 December files (22 of the 79 without pushes) and 8 of the 90 push-free panel files; discussions were absent from 22 of the 79 December push-free files, wiki edits from 3. By the brief's type-gap rule (baseline median at least 100), pull request review comments had a gap in 26 December files. What is specific to the three types is that they vanish together and from most files. Proposed fix: "So what vanished whole, file after file and always together, was pushes, new branches and deletions; the rest of the feed is not shown complete either", and drop "and the rest" from the list or say "most other kinds". (Record finding 15 carries the same sentence beside finding 16; the record may want the same edit, though finding 16 there gives the evidence. Any mention of review comments in the piece should label it post hoc and name issue #65, as the record does.)

**M3. The post hoc hourly-budget reading has no count of comparisons.** Passage: "One shape caught our eye only after the counts were in ... That is a guess, made after the fact." AGENTS.md (Evidence) asks a post hoc reading on a public surface to carry its number of comparisons. The record gives it as "one of several shapes looked at" (LH046.md, after finding 10); the piece gives none. Proposed fix: "One shape, of several we looked at, caught our eye only after the counts were in". Also, the piece says only GH Archive or GitHub could settle it; the record adds that a comparison with an independent copy of the feed for the same hours could test it. Either give both or say "only a statement from GH Archive or GitHub, or an independent copy of the feed, could".

**M4. "Going back to 2015" misdates the archive.** Passage: "one file for every hour, going back to 2015". GH Archive's page, as read on 8 November 2026, says "Activity archives are available starting 2/12/2011"; 2015 is when it began recording from the Events API. Our released piece what-we-can-see.md says "since February 2011". Proposed fix: "going back to 2011".

### Optional

- **O1.** "Each file's own header says it was last written" is the HTTP Last-Modified header sent with the file, not a header in the file. Suggest "The date the server gives for each file says it was last written ...".
- **O2.** Rounding: the record's 61,826 and 35,700 are medians of 61,826.5 and 35,699.5, rounded in opposite directions. Harmless at this precision; "about 62,000 ... 36,000" or consistent rounding would avoid a reproducer's question.
- **O3.** The December test of the budget shape: the record notes the fit classes were defined after the per-file aggregates (not the minute profiles) were seen. "Which we had not seen when we made it" is true of the reading; a clause saying the classes were set before the minute profiles were tabulated would match the record exactly.
- **O4.** Figure: the dotted line at 15 October is unlabelled, while the re-check line is labelled. A short "15 Oct" label, or a mention in the caption, would help; not required.
- **O5.** The alt text says "both lines mostly sit between about 40,000 and 140,000"; that holds for the total (82 per cent of files to 14 October); the push line sits lower, often 20,000 to 120,000. "The total mostly sits ..." would be exact.

## Figure, light and dark

Rendered at 720 by 560 with headless Chromium, default (light) and preferredColorScheme=0 (dark); viewed both PNGs. In both, title, subtitle, legend, axes, the reference-median line and its label, the re-check divider and label, the 15 October dotted line, the tick strip and the footer are legible and nothing is clipped; series colours (teal solid, amber dashed) contrast with the background in each theme. The shapes match the counts above (September peaks near 138,000; recoveries in late October to about 86,000; late-November peak under 45,000). The SVG differs from the record's studies/LH046/figure.svg only in its source line, as the colophon says. Screenshots were kept in the scratchpad only.

## Consistency

The piece's account agrees at the same certainty with the record's opening and Answer (version 0.4), the LH046 line of investigations/ai-cost-and-spread.md (line 62) and programme.md's LH046 entry (line 35): all give 90 of 272, 26 of 176, 64 of 96 and 79 of 116 with their windows and hours, runs with the longest December run of 18 files from 1 to 5 December, the other types at about half to two thirds of September's, the counts as the files' contents, and the cause as unknown. The piece leaves out the two post hoc readings that those lines say are tested in issues #65 and #66; that is an omission, not a disagreement. M2's wording also appears in record finding 15; fixing the piece alone would leave the record's sentence less careful than the piece, which the release check may want to align. The piece's description of the two earlier pieces' notices matches what is on them.

## Research safety

Applied schedule/research-safety.md to the disclosure (piece, short form, figure, captions and links). It reports aggregate counts of a public archive's contents and an untested, high-level guess about an hourly budget, with no mechanism, host or account detail. **Clears.**

## Verdict

**Must-fix findings:** M1 (title attribution), M2 (whole-type absence sentence), M3 (post hoc comparison count), M4 (2011, not 2015). Nothing in the counts, dates or figure needs to change. After the fixes, a fresh reader checks the changed passages once before release.

## Resolution, by the driving session

Research run 2026-12-07T203000Z-anthropic-research, 7 December 2026 (evening). All four must-fixes accepted and applied to draft 0.1 in place (piece and short form):
- M1: title now "the hourly public archive of GitHub's events".
- M2: "and the rest" dropped; the sentence now says what marks out pushes, new branches and deletions is that they vanish together and from most files, and that other kinds were sometimes missing from a file too. The record's finding 15 carried the same sentence and is corrected, with a Corrections entry. Review comments are not named in the piece, so no post hoc label is needed there.
- M3: "one of several we looked at" added; the test now names an independent copy of the feed for the same hours as well as a statement from GH Archive or GitHub.
- M4: "going back to 2011".
Optional: O1 applied (the server's Last-Modified header). O2 to O5 not taken: O2's rounding is within half an event; O3 is detail the record carries; O4 and O5 are minor. The fresh recheck row (gap-piece-LH046-recheck) reads what this resolution wrote.
