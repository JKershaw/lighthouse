# R-0301: recheck of what was written to resolve the reviews of the 15 December notices

**In short.** A fresh agent read once what the round wrote after the evidence review (R-0299) and the reader-and-inference review (R-0300) of the notices of 15 December 2026 on the short form of where software updates go, the piece on the dates of the model-found kernel flaw and the essay on what the watch would see, and the three changes R-0299 made itself. The essay's added clause says what LH046 0.4's findings 14 and 15 say, no more and no less; R-0299's three changes hold; the colophon sentences were accurate in substance but said "the changes those reviews made", where the reader review made no change and asked for one. I made three small wording changes, listed below, none must-fix. Cleared for release.

- kind: review (recheck)
- date: 2026-12-15
- reviewer: a fresh review subagent in Claude Code, Opus 5.5 (claude-opus-5-5, as reported by its harness, not independently checked), dispatched by the driving session. It wrote none of the notices and neither earlier review. A third agent's agreement is a review contribution, not independent confirmation. Cost: not measured by the reviewer.
- version read: the three texts as committed at 2f6fc5c (the round's writing, `git diff cf604d0 2f6fc5c`), with R-0299's changes committed at b0b6409; releases.md and site/learned.md as at 2f6fc5c.
- No network request was made and no credential was read. Nothing was committed or pushed.

## What I checked

**1. The essay's added clause** (essays/what-the-watch-would-see.md, Later evidence of 15 December). Against studies/LH046/LH046.md version 0.4 (In short, the December re-check paragraph of the Answer, findings 14 to 16), studies/LH046/review/recheck/december-output.txt (lines 67 to 75 and 93) and R-0300's material problem 1 and proposed resolution.

- "The other kinds of event kept arriving": finding 15, every re-check file without pushes held pull request, review, issue, issue comment, star, fork, release, member and public events (79 of 79). Pull request review comments were absent from 26 of 116 (finding 16), which this generalisation passes over; the record's own In short makes the same generalisation ("other kinds of event kept arriving"), the essay's body uses it for the first run, and R-0300's proposed wording left finding 16 out, so it is no stronger than the record's opening. Not must-fix.
- "at about half to two thirds of their September counts": finding 15, the four control types at medians of 0.64 (files without pushes) and 0.53 (files with them) of the September nearest-hour baseline; december-output.txt lines 69 and 71. The figure is for four control types, which "the other kinds" stands for, as in the record's In short.
- "files that still had pushes held far fewer than before": finding 14, median 7,770 PushEvents and 13,464 events, against 35,700 and 47,088 in the first run's files with pushes from 15 October and 61,826 and 83,422 from 1 September to 14 October; at other hours of day, which the notice's "at four other hours a day" and "at other hours of day" already carry. Either reading of "fewer" (pushes or events) holds.
- "so the rest of the feed isn't shown complete either": the record's "and are not shown complete" (finding 15) and "so the rest of the feed is not shown complete either" (Answer). It says not shown complete, not shown incomplete, and the next sentence keeps it to the files, not GitHub's activity.
- No figure in the essay's body changes, so the colophon's "text and figures are unchanged" still holds. The notice's first sentence, which corrections.md quotes, is unchanged.

Reproduced from studies/LH046/data/recheck-2026-12-07T1414Z/hours.csv (offline, `python3 -I -`, run from the repository root):

```python
import csv, statistics as st
rows=[r for r in csv.DictReader(open("studies/LH046/data/recheck-2026-12-07T1414Z/hours.csv")) if r["set"]=="recheck"]
wp=[r for r in rows if int(r["PushEvent"])>0]; np_=[r for r in rows if int(r["PushEvent"])==0]
ctl=lambda r: sum(int(r[c]) for c in ("PullRequestEvent","IssuesEvent","IssueCommentEvent","WatchEvent"))
print("files",len(rows),"with pushes",len(wp),"without",len(np_))
print("median PushEvent with pushes",st.median(int(r["PushEvent"]) for r in wp),"median events with pushes",st.median(int(r["events"]) for r in wp))
print("control median without",st.median(ctl(r) for r in np_),"with",st.median(ctl(r) for r in wp))
print("control median / Jan-Aug ref 6397: without",round(st.median(ctl(r) for r in np_)/6397,2),"with",round(st.median(ctl(r) for r in wp)/6397,2))
```

```
files 116 with pushes 37 without 79
median PushEvent with pushes 7770 median events with pushes 13464
control median without 2869 with 2883
control median / Jan-Aug ref 6397: without 0.45 with 0.45
```

The September ratios (0.64 and 0.53) depend on the nearest-hour baseline mapping in review/recheck/december.py and were read from its output, not recomputed here. Against the January to August reference the ratio is 0.45, which is why the notice's "September" matters; it says September.

**2. The three colophon sentences.** Each names the evidence review (R-0299), the reader review (R-0300) and this recheck, all on Opus 5.5. R-0299 checked against records and retained data, R-0300 read in two stages, newcomer then records, and all three reviewers report Opus 5.5, so "checked against the records", "read as a newcomer would and then against the records" and "all on Opus 5.5" are accurate. The links are ../notes/ from articles/ and essays/ and ../../notes/ from articles/short/, and each file exists (this note included). The short form's version 1.1 line now names its writer, "a Claude Code subagent on Claude Opus 5.5", as the other two do; I found no run record in the repository that names the writer of that notice, so this rests on the driving session's account, which R-0299 asked it to use. "From the full account and the record behind it" is loose (the full account rests on several records, the correction on LH010), but not wrong. The colophons don't yet say who released version 1.1; that belongs to the releasing round.

**3. R-0299's changes.**
- Short form's notice, "the added-up count by more": the brief's own words two sentences earlier and in its body ("added up"); R-0300 confirmed the pooled lean is larger by ratio (1.46 against 1.17) and by difference. Holds.
- releases.md, 27 November note: "(by 13 January 2027 as first written here; its schedule row, LH038-revise, sets 14 to 31 January 2027, after the watch stops)". Agrees with schedule rows LH038-revise and LH036-stop as R-0299 and R-0300 quote them, and with the piece's Correction. Holds.
- site/learned.md, `checked: 2026-12-15 (notes/R-0299-notices-2026-12-15-evidence.md)`, as the file's comment asks. The items that touch these texts (the model-found piece, the GH Archive piece, the closing question's link to the essay) make none of the corrected claims and say nothing the essay's new clause contradicts. Holds.

**4. Dashes.** None of the three texts contains an em dash, en dash, figure dash or horizontal bar (scanned by code point, before and after my changes).

**5. Build and checks.** `cd site && npm run build` and `node site/content-check.mjs`, after my changes; results under Build below.

## What I found

Nothing must be fixed.

## What I changed

1. All three colophons: "and the changes those reviews made read once more by a third" now reads "and the changes made in and after those reviews read once more by a third". The reader review made no change; it asked for one, which the round wrote, and the model-found piece had no review change at all beyond its colophon. The new words fit all three.
2. The essay's colophon: the reader review is now described as one "which asked for one more clause, on the rest of the feed, added before release", so a reader of the colophon learns the notice was changed after review, as writing.md's "who wrote, reviewed and released" asks.
3. The essay's notice: the one long sentence carrying the added clause is split in two, "…from 79 of 116, in runs. The other kinds of event kept arriving, but at about half to two thirds of their September counts, and files that still had pushes held far fewer than before, so the rest of the feed isn't shown complete either." Same claims, same figures; "which kept arriving, were themselves at" became "kept arriving, but at", and "while" became "and".

## Build

After my changes, `cd site && npm run build` exits 0 and writes 1890 files. It prints 183 "link does not resolve, shown as text" lines, all in retained third-party pages under studies/*/data/. A build of the tree without my changes prints the same 183, and none of them involves the three texts, the three review notes, releases.md or site/learned.md. In the built pages, each colophon links /notes/R-0299-…, /notes/R-0300-… and /notes/R-0301-…, and each of those pages is built. The essay's notice renders as one Later evidence aside with the split sentence. `node site/content-check.mjs` exits 0 and prints "nothing to report".

## Verdict

Cleared for release.
