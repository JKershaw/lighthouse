# R-0261: evidence review of LH046 record 0.4 (the December re-check)

**In short.** A fresh evidence review of the LH046 record's version 0.4, which adds the December re-check of GH Archive's hourly files. Every count and derived figure in the re-check was reproduced independently from the raw retained files, and the figure reads correctly in light and dark. Two post hoc readings do not yet meet the rule that each names the number of comparisons and what will test it (or says none can), so the record is not cleared until that is fixed.

Reviewer: a fresh review subagent in Claude Code (Claude Opus 5.5), for Research run 2026-12-07T151000Z-anthropic-research, schedule row LH046-recheck-record-evidence-review, 7 December 2026. The reviewer did not write the record. Relayed by the driving session; cost not separately known.

**Version reviewed:** studies/LH046/LH046.md version 0.4, as committed on main at e216218670fd305d372a1dedb4c0e9b285357610 (`git log -1 --format=%H -- studies/LH046/LH046.md`). Raw re-check data as committed at 04ec1cb (hours.csv, minutes.csv, fetch-log.tsv unchanged at e216218; files.csv is derived and was added in e216218).

## What was read

AGENTS.md (step 4, Rules that matter, Evidence); notes/writing.md (openings, records, pieces); studies/LH046/brief.md in full, especially amendment 2 (18 November); the record in full, with attention to the 0.4 additions; studies/LH046/searchlog.md (re-check section); the primary data studies/LH046/data/recheck-2026-12-07T1414Z/{hours.csv, minutes.csv, fetch-log.tsv} and the first run's data/hours.csv and data/minutes.csv. review/recheck/december.py was not read before the independent reproduction was written; afterwards it was run (not read) to check that its committed output replays. Lines for LH046 in programme.md, investigations/ai-cost-and-spread.md, investigations/software-updates.md and the two released "Later evidence" notices (articles/who-watches-the-internet.md, articles/what-we-can-see.md). No network reads.

## Reproduction

Code: studies/LH046/review/recheck/r0261_reproduce.py; output: studies/LH046/review/recheck/r0261_reproduce.txt. Replay from the repository root: `python3 -I studies/LH046/review/recheck/r0261_reproduce.py > studies/LH046/review/recheck/r0261_reproduce.txt`. Written from the raw CSVs and the brief's definitions alone. The baseline control figure was computed both as the sum of per-type September medians and as the median of per-file sums; they agree to two decimals.

Everything below reproduced exactly (record value = reviewer value unless noted):

- 122 requests, 116 re-check files + 6 re-reads, all HTTP 200 at attempt 1 (fetch-log and hours.csv agree, sha256 and URL matching row by row); all decompressed, 0 JSON errors, lines = events, none outside its hour; 585,187,751 bytes (hours.csv and fetch-log sums agree). Every re-check file has events in all 60 minutes (column and recomputed from minutes.csv); first-run minimum 57. Last-Modified 5.05 to 5.12 minutes after hour end ("5.0 to 5.1"). Read 14:14:46 to 14:18:55 UTC; lag after hour end 16 h 19 min to 29 d 10 h ("about 16 hours and 29 days").
- 79 of 116 without PushEvent, CreateEvent and DeleteEvent, always together (also in the 6 re-reads); by hour 21, 22, 19, 17 of 29. Wilson 95 per cent 0.592 to 0.759 ("59 to 76"). First run recomputed: 26 of 176 (8, 5, 5, 8 of 44) and 64 of 96 (17, 15, 16, 16 of 24).
- 16 runs (lengths 18, 16, 10, 7, 6, 4, 3, 3, 3, 2, 2, 1 x5); longest 2026-12-01-3 to 2026-12-05-9, next 2026-11-26-9 to 2026-11-30-3. 9 of 29 days with no push in any sampled file. Seven-day blocks 19, 13, 19, 25 of 28 and 3 of 4. 8 November: 00, 03, 06, 09 without; 12, 15, 21 with.
- Files with pushes: 37; median PushEvent 7,770 (138 to 34,591), events 13,464 (3,325 to 44,514). Comparators 35,699.5 / 47,087.5 (from 15 Oct, n=32), 61,826.5 / 83,422.5 (1 Sep to 14 Oct, n=150), 124,358 / 158,693 (16 references); the record rounds the half-values up, as version 0.3 did. PushEvent shortfall 25 of 37. All events median 4,049 (2,369 to 44,514); short hours 115 of 116, the exception 2026-11-22-9 (44,514).
- Control types: 2,869 (1,890 to 4,486) without pushes, 2,883 (2,065 to 3,609) with; ratio to nearest-hour September baseline 0.639 and 0.530 ("0.64 and 0.53"); first run from 15 October 0.667 / 0.521, 1 September to 14 October 0.819 / 0.887 ("0.67 and 0.52", "0.82 and 0.89"); against the January to August sum of medians 6,397 (16 hour-12 references; 7,297 if LH002's hour were included, which the record correctly does not), 0.448 / 0.451 and 0.492 / 0.407. All 116 files held pull request, review, issue, issue comment, star, fork, release, member and public events.
- PullRequestReviewCommentEvent: nearest-hour baselines 378 to 632.5 (all at least 100, so in the type-gap definition); absent 26 of 116 (22 without pushes), shortfall 32, median 102; first run September panel 4 of 120 (median 453), from 15 October 4 of 96 (median 198). No other non-push type had a type gap in the re-check, so finding 16 is the only such type, not one picked from several.
- Within-hour: 33 of 37 partial push hours (longest zero-push run recomputed from minutes.csv matches the column in all 33); whole-hour: 15 Nov 09, 22 Nov 03 and 09, 23 Nov 03. 28 contiguous from minute 0 to a last minute (0 to 47); 14 Nov 15:00 pushes 0 to 29, none 30 to 47, then 48 to 57; four start mid-hour at minutes 16, 7, 27, 21 (11 Nov 21, 20 Nov 15, 30 Nov 09, 6 Dec 15), ending at 48, 37, 53, 53. 29 of 33 from minute 0.
- Stability: the six re-read files have the same bytes, sha256, events and Last-Modified as both of their 8 November reads (first reads 19:47:11 to 19:58:35; re-reads 20:00:54 to 20:01:03); second read 14:18:44 to 14:18:55 on 7 December, 28 days 18 to 19 hours later ("nearly 29 days"). Payload: 339,298 PushEvents, each with exactly before, head, push_id, ref, repository_id; 0 with commits; 44,765 CreateEvents, all ref_type branch; no unlisted event types.
- `python3 -I studies/LH046/review/recheck/december.py` reproduces the committed december-output.txt byte for byte (diffed in scratch); files.csv unchanged after running it.

## Rule checks

- **Not called a replication**: fine. Answer ("a second sample of different hours, not a replication") and Limits ("Not a replication").
- **No cause asserted**: fine. Opening, Answer and Limits leave cause unknown; the hourly-budget reading stays labelled post hoc and "does not confirm one".
- **Issue tracker 403**: fine in the record (a wall, not read, any account there unknown). The cause of the 403 is described in searchlog.md as the session's proxy ("GitHub access to that repository is not enabled for the session"); the record says "HTTP 403 through the session's proxy" without asserting more.
- **Absolutes against the window**: fine. The title is a question with "since September 2026". In short: "every one was there and none was empty" carries 452 files dated 1 January to 8 November; the re-check's "every file there and none empty" carries "four other hours a day from 8 November to 6 December". Answer's re-check paragraph: "Every one of the 116 re-check files (every day from 8 November to 6 December at ...)". Figure title "often held no pushes, September to December 2026" is not an absolute and is windowed.
- **Post hoc readings (findings 13, 16, 17)**: see must-fix M1 and M2 and should-fix S3.
- **Figure**: rendered with the Chromium command from notes/claude-code.md at 720 by 560, light and dark, and the PNGs read. Both themes legible: lines, dashes, the dotted 15 October and solid re-check markers, the tick strip and the 159k reference line are distinct; labels do not collide; subtitle counts (26 of 176, 64 of 96, 79 of 116; 169 of 388) match the data; the caption's 169 of 388 = 90 + 79 of 272 + 116. Fine.

## Findings

### Must-fix

- **M1. Finding 13's seven-day split lacks its number of comparisons and a named test.** It is labelled as chosen after the per-file table was seen and "a description only", but AGENTS.md (Evidence) asks that a post hoc reading carry the number of comparisons and that the round putting it on a public surface name the brief, amendment or issue that will test it, or say none can. The split (19, 13, 19, 25 of 28) invites a reading of a worsening trend. Fix: state how many splits or groupings were looked at, and either name what will test it (an issue or a later read, filed with `harbour/hb add`) or say none can. Not fixed here: the count of comparisons is the writer's knowledge.
- **M2. Finding 16 names no test.** It gives "(one comparison)" but says only "no brief yet tests it (Next)", and Next repeats "no brief tests it yet". The rule asks for the brief, amendment or issue that will test it, or a statement that none can. Fix: file an issue for measuring PullRequestReviewCommentEvent on unread hours and name it in finding 16 and Next, or say that none can.

### Should-fix (judgment; not edited)

- **S1. Finding 15's "So the loss stays specific to pushes, new branches and deletions".** Brief comparison 2 reads "specific" when control types sit near baseline in gap files, and "the whole feed thinned" when they fall too. Here they are at 0.64 of September's in gap files and 0.53 in files with pushes. Both readings partly apply: the total absence is specific to the three types, while the control types also ran at about half to two thirds of September's in both kinds of file. The sentence's second half says the latter, but the "So ... specific" lead-in reads as choosing one side. Suggest: "The complete absence is specific to pushes, new branches and deletions; the control types were also lower, about half to two thirds of September's, in both kinds of file, and are not shown complete."
- **S2. The issue-tracker robots decision.** searchlog.md says the robots gate allowed the tracker URL because github.com's robots.txt "answered 403 through this session's proxy (no rules)". That 403 came from the proxy, not from GitHub, so github.com's robots.txt was in effect not read; amendment 2 says a URL "whose robots.txt can't be read" is logged not-fetched. The gate follows RFC 9309 (4xx means no rules), the request was refused and nothing was kept, so nothing harmful followed. Still, searchlog.md (or the record's Method) should say plainly that the allow rested on a proxy refusal, not on GitHub's robots.txt. A later try should treat a proxy 403 on robots.txt as unread.
- **S3. Finding 17's classes: number of comparisons.** The comparison is prospective (amendment 2, comparison 3), but the fit / don't-fit classes were defined after the per-file aggregates were seen. The finding says so and names what could settle it (a statement by GH Archive or GitHub; Next). It does not say how many class schemes were considered. Adding "one classification" would complete the label.
- **S4. Opening length.** The In short is four sentences, but its first sentence carries the whole first run. The reader review may want it shorter. Not an evidence matter.

### Fine

Everything listed under Reproduction; the inconclusive test (0 unread, no re-read changed); the overlap disclosure (no re-check file read by the first run; six re-reads not counted in shares); hour of day not held fixed, stated in the Answer, finding 12 and Limits; the Wilson interval with its caveat that dependence makes the true uncertainty wider (finding 12, Limits); 580 of 696 hours unread; the window of each absolute; the version history and the earlier-edition pointers (04ec1cb and 62af5ab both hold 0.3, identical).

## Changed

One small factual fix in studies/LH046/LH046.md, "What this means", bullet "The re-check and the public lines". It said "The released notices and the investigation pages say ... that a re-check was due in December". Neither released notice nor either investigation page says that; only programme.md (LH046 under Answered) does. Now: "The released notices, the investigation pages and programme.md give the absences from September to 7 November, and programme.md says a re-check is due in December", and "the lines that say" became "the line that says". No figure changed. The version number was left at 0.4; the resolving session should note the edit in Corrections and history.

Created: this note; studies/LH046/review/recheck/r0261_reproduce.py and r0261_reproduce.txt.

## Consistency with public lines (for publication; not edited)

- **programme.md**, LH046 under Answered: says the record is version 0.3 and "a re-check on hours not read here is due in December". At publication it would give the re-check's result (pushes, new branches and deletions absent together from 79 of 116 sampled hours at 03, 09, 15 and 21 UTC, 8 November to 6 December; different hours of day, not a replication) and the new version.
- **investigations/ai-cost-and-spread.md**, "Reviewed (record 0.3). The public event record's gaps": windowed to 7 November and consistent now. At publication it would add the re-check line and the version.
- **investigations/software-updates.md**, the GH Archive bullet: cites "version 0.3, reviewed"; it would need the version, and optionally a clause that the absences continued to 6 December in the hours read.
- **The released notices** (who-watches-the-internet, what-we-can-see): windowed to 7 November, so still correct. A further "Later evidence" line is optional, not required.
- The front page (README.md) does not mention GH Archive.

Verdict: not cleared (must-fix items)

## Resolution (driving session, Research run 2026-12-07T151000Z-anthropic-research, 7 December 2026)

Resolved by the record's writer (resumed) in studies/LH046/LH046.md, still version 0.4, with the driving session filing the issues: M1, finding 13 now post hoc with two comparisons (two date groupings looked at) and names issue #66 as its test; M2, finding 16 names issue #65; S1, finding 15 now says both the type-specific absence and the thinning of the whole feed; S2, Limits and searchlog.md say GitHub's robots.txt was never read (proxy 403) and the URL should have been logged not-fetched; S3, finding 17 says one class scheme was considered. The 0.4 entry in Corrections and history lists these. No count or figure changed. The recheck row reads what this resolution wrote.
