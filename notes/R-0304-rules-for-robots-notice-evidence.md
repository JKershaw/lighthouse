# R-0304: evidence review of the later-evidence notice in "The web's rules for robots are mostly requests"

**In short.** A fresh agent checked the notice of 15 December 2026 added under the byline of articles/rules-for-robots.md, with its new `revised:` line and Corrections bullet, against the LH047 record (version 0.6), the week-47 re-audit's judged table and the review outputs the record cites. Most of its figures reproduce exactly: 1,649, 2 and 3, 53 as 40 + 11 + 2, 159, no robots.txt breach through the shared tool, 97, 85, and the comparison's 12 and 2. Three things must be fixed. The "1,170" in the comparison is too small by 20 for what it is said to leave out (it should be 1,190, and the record carries the same slip). "159 can't be judged" rests on a way of counting unknowns that the record labels post hoc, and the sentence gives the cause as one tool when it is two tools plus notes that don't record the User-Agent. And the notice leaves out the limit the record itself gives as the reason the audits can't be compared as a trend: the later week saw only logged requests. Not cleared.

Reviewer: a fresh Claude Code subagent on Opus 5.5 (claude-opus-5-5, as the harness reports it), dispatched by the driving session of 15 December 2026 for this review alone. I had no part in writing the notice, the record or its reviews. My agreement with figures that earlier Opus 5.5 reviews also checked is a check, not independent confirmation.

## What was read (15 December 2026)

- `git diff HEAD -- articles/rules-for-robots.md`: only the notice, the `revised:` line and the Corrections bullet changed. I read the whole piece, since a newcomer reads the notice beside it.
- AGENTS.md, "Rules that matter" and "Evidence"; notes/writing.md, "Shared style and openings" and "Pieces and short forms". writing.md has no section on notices; I used AGENTS.md step 4 for them.
- studies/LH047/LH047.md, version 0.6: header, In short, Answer, Findings F1 to F12 (8 November), "Part C, a later week" W1 to W5, Method, Limits, Next and Corrections. Its working-tree diff against HEAD changes only the status line.
- studies/LH047/brief.md: section 3, Amendment 1 (9 November) and Amendment 2 (17 November).
- studies/LH047/data/reaudit-2026-W47/: README.md, tables.md and requests-judged.csv (all 1,837 rows). I read summary.json's figures through tables.md and the CSV, and did not compare them key by key.
- studies/LH047/data/audit/requests-judged.csv (8 November, 3,497 rows) and studies/LH047/review/brief_as_fixed.out.
- notes/R-0124-lh047-reaudit-evidence/recount.out; studies/LH047/review/r0125/gate_split.out; notes/R-0126-lh047-reaudit-recheck.md (where 1,170 comes from).
- studies/LH041/data/prebrief/web-log.psv (first lines) and the head of studies/LH041/data/2026-11-08T1910Z/requests.csv, to tell LH041's collector from its pre-brief reads.
- notes/microsoft-outage-report/readings/2026-11-16.md, to see what the watch's notes record about each read.

Nothing was fetched from the internet.

## What was reproduced

Script: [R-0304-rules-for-robots-notice-evidence/check.py](R-0304-rules-for-robots-notice-evidence/check.py). Output: [check.out](R-0304-rules-for-robots-notice-evidence/check.out). Replay, offline, from the repository root:

    python3 -I notes/R-0304-rules-for-robots-notice-evidence/check.py

It reads only the two committed judged tables. Results, each against the notice:

| Notice says | Reproduced | Holds? |
| --- | --- | --- |
| 1,649 requests that week | 1,649 audited: 969 page requests, 372 robots.txt reads logged as rows, 308 robots.txt reads counted from code (the gate's, with no log row) | Yes. "We logged" is loose for the 308 (O4) |
| 2 broke robots.txt for our own name, 3 adding Anthropic's names | R1 2 does not comply; R2 3 (and K8 3) | Yes |
| 53 broke some rule: 40 Crawl-delay counting robots.txt reads, 11 walls, the 2 | overall A 53; the rule combinations are R5 alone 40, R6 alone 11, R1 alone 2, with no overlap. 13 of the 40 exist only because robots.txt reads count; with them not counted, the overall figure is 40 | Yes |
| 11 walls are a daily read returning on a later day | All 11 are later-day returns to the same URL: LH055 5 (after a 429 on 17 November), Microsoft watch 4 (after a 403 challenge on 16 November), LH053 2 (after a 429 on 21 November), each at that read's usual daily time | Yes, as description. The record labels the split post hoc (O3) |
| Another 159 can't be judged, mostly because the tool doesn't record its User-Agent | overall A unknown 159, under the re-audit's code (unknown if any of R1, R4, R5 or R8 is unknown). Under the brief's section 5 as written: 15 unknown, 1,581 complied. Of the 159, 128 are R8-unknown: 68 by the session fetch tool, 36 by curl, 23 Microsoft watch reads whose notes don't record a User-Agent, 1 other. 15 are R1-unknown and 17 are R5-unknown | Figure yes; framing no (M2) |
| No request through the shared tool broke robots.txt; both that did were outside it | Pages with gated_in_code = yes: R1 719 complies, 12 unknown, 0 do not comply. The two R1 breaches (theregister.com, one by WebFetch, one by curl) and the third under reading B (next.ink, WebFetch) are all Horizon scouts, gated_in_code n/a | Yes |
| 8 November's 97 robots.txt breaches; 85 from one collector that read no robots.txt | 8 November R1 (reading A, the brief as fixed): 97 do not comply; 85 from studies/LH041/data/2026-11-08T1910Z/requests.csv. Week 47 has no LH041 row of any kind, refusals included | Yes |
| Leaving it out, 12 of 1,170 against 2 of 1,649 | Leaving out the collector's log (2,307 rows): **12 of 1,190** (1.01 per cent). 1,170 comes from leaving out every row whose sender is "LH041" (2,327), which also takes out the 20 pre-brief page reads in studies/LH041/data/prebrief/web-log.psv. F5 lists those reads apart from the collector, and none of them broke robots.txt | No (M1) |

The 36 LH039 rows that the re-audit reclassed as gate refusals after seeing them (W5, Limits) all carry the gate's own reason, "not fetched: disallowed by robots.txt", in `gate_reason`. So counting them apart, as Amendment 2 prescribes for refusals, does not inflate the "2". I checked the reason text only, not the bodies.

**Is "8 November's 97 robots.txt breaches" a fair label?** Yes. The piece's own list of the 113 under the brief as fixed gives 89 PyPI requests, 5 to unreachable robots.txt files, the 2 dashboard requests and 1 to GitHub's status page, which is 97; with 11 Crawl-delay and 5 kept pages, that makes 113. The 97 is reading A, the same reading as week 47's 2, and it does not depend on the post hoc identification class: the 2 reader-review requests that are also robots.txt breaches count under R1 either way. The piece never prints 97, though, so a newcomer has to add it up (O7).

**Post hoc labels.** The 12-against-2 comparison is labelled post hoc ("a comparison we chose after seeing both audits' figures"), as W5 labels it. The 159 is not labelled, though W2 says the counting behind it "is treated as made with the tabulation (post hoc)" (M2). The later-day description of the 11 walls is not labelled, though W3 and Limits list that split among the post hoc choices (O3). The notice claims no cause and no trend, and it says so in its last sentence.

**`revised:` line and Corrections bullet.** Both agree with the notice as it stands, and the bullet follows the house form of the other version 1.1 notices of 15 December (articles/model-found-flaw-dates.md): the colophon line stays at version 1.0 and the Corrections bullet names 1.1. If M3 is applied, the `revised:` line's "1,649 logged requests" still reads correctly. No em or en dashes in the added lines (checked by script). British spelling throughout.

**Not checked.** This clone is shallow (153 commits; commits f4eb46a and e74c302 aren't present). So I could not confirm from history that the amendments were committed before the week was judged, and I could not run the re-audit's replay.sh. For both I relied on the brief's and record's own statements. I did not re-evaluate any robots.txt file, re-derive the gate flags from collector code, or check the R5 timing arithmetic row by row. I took the R1 and R5 verdicts in the judged tables as given and checked how they add up.

## Findings

### Must fix

**M1. "12 of 1,170" leaves out more than the collector.** The notice says "Leaving it out [the collector] ... it is 12 of 1,170 requests". The collector made 2,307 of 8 November's requests (F5, and its log). 1,170 is 3,497 minus 2,327, which also removes LH041's 20 pre-brief page reads, a different route. The figure for the exclusion as worded is 12 of 1,190 (1.0 per cent either way, so the reading doesn't change). The record carries the same slip in W5 and its In short. R-0126 wrote "LH041's collector made 2,327 requests", taking the sender label for the collector, and that contradicts F5's 2,307. The notice and the record must agree, so the record needs the same fix as a dated correction.

- Replace in the notice: "it is 12 of 1,170 requests against 2 of 1,649." with "it is 12 of 1,190 requests against 2 of 1,649."
- In the record: W5 "12 of 1,170 (1.0 per cent)" becomes "12 of 1,190 (1.0 per cent)", and the In short's "12 among 1,170 requests" becomes "12 among 1,190 requests". Add a dated Corrections line saying why: 1,170 also left out LH041's 20 pre-brief page reads, which aren't the collector's; check.out reproduces it.

**M2. "Another 159 can't be judged" rests on a post hoc way of counting, and blames one tool.** The 159 counts a request as unknown when any of robots.txt, identification, usage preferences or Crawl-delay is unknown. The record (W2) says this departs from the brief, which makes a request unknown only where robots.txt is, and treats it as post hoc. Under the brief as written, 15 are unknown. The sentence sits right after "as we had fixed it", so a reader takes the 159 to be under the fixed rules. "The tool that made them" is also inaccurate. Of the 128 identification unknowns among the 159, 68 are the session's fetch tool, 36 are curl and 23 are watch notes that don't record the User-Agent. The rule-level counts avoid the post hoc coding altogether: R8 "unknown, the User-Agent sent is not visible" is a class Amendment 1 fixed (150), and R1's unknowns are 15.

- Replace "Another 159 can't be judged, mostly because the tool that made them doesn't record its User-Agent." with: "For 150, we can't tell whether they said who they were, mostly because the session's own fetch tool and curl leave no record of the User-Agent they send, and for 15 we can't tell what robots.txt allowed."
- The 122 of the 150 that come from the fetch tool or curl (117 Horizon, 4 PHP sweep, 1 LH058) support "mostly". The record's W4 says the same.
- If the writer prefers to keep 159, it needs the label: "Another 159 can't be judged on every rule, mostly because the User-Agent they sent can't be seen; that way of counting was chosen when the tables were made, and under our rules as written 15 are unknown."

**M3. The notice leaves out the limit the record gives as the reason the audits can't be compared as a trend.** The record's In short ends: "That week's count of requests no log recorded is a floor of zero, because no session kept an extract of its transcript, so the two audits can't be compared as a trend". W5 and Limits say the same. The notice's last sentence gives only "requests" and "robots.txt copies" as the differences. This one bears directly on the comparison it makes. On 8 November, 4 of the 12 robots.txt breaches outside the collector were found only in agents' transcripts (3 by LH042's research agent, the two dashboard requests among them, and 1 by the essay's drafting agent). Week 47 could not see requests of that kind at all. That count is my own, made while checking (check.out); it is not in the record and needn't be in the notice. The piece also tells the reader that one-off commands and reviewers' reads don't go through the shared tool. So "both that did came from routes outside it" invites a reader to take routes outside the tool as rare now, when the audit couldn't see most of them.

- Replace "The two audits differ in their requests and in the robots.txt copies they could judge by, so this describes two audits; it isn't a measured effect of the shared tool, or a trend." with: "The two audits differ in their requests and in the robots.txt copies they could judge by, and the later week holds only requests our logs record: no session that week kept its transcript to search, so one-off reads like the dashboard requests we started with weren't seen. So this describes two audits; it isn't a measured effect of the shared tool, or a trend."

### Optional

**O1. Denominators of different make-up.** This is a reviewer's computation made after seeing the figures, post hoc, one comparison. 680 of week 47's 1,649 requests are robots.txt reads, which can't break robots.txt; 202 of 8 November's 1,190 are. Over page requests only, it is 12 of 988 (1.2 per cent) against 2 of 969 (0.2 per cent): a gap of about six times, not ten. The notice prints no percentages and the record uses requests as its unit throughout, so this is not a must-fix. But a future version of W5 should say it, and the notice could avoid inviting the rate comparison by giving the two counts with their page-request denominators once the record carries them.

**O2.** Paralleling how the piece treats 8 November ("9 count only because we treated reading robots.txt as a request"), "40 a Crawl-delay, counting a collector's own read of robots.txt as a request" could become "40 a Crawl-delay, counting a collector's own read of robots.txt as a request (27 if it isn't)". The figure is R5_excl_robots, 27, in W2.

**O3.** The record labels the later-day reading of the wall breaches as made after seeing the rows. All 11 fall in it, so it describes rather than selects, but to match the record: "11 a daily read returning on a later day to a page that had answered it with a wall (a description we made after seeing them)".

**O4.** "Of the 1,649 requests we logged that week" includes 308 robots.txt reads counted from the shared tool's code, which have no log line. Possible wording: "Of the 1,649 requests our logs show for that week, counting the robots.txt reads the shared tool makes without a log line,". With M3 applied, "logged" still does the more important job of marking the population as logged requests only.

**O5.** The piece says "We plan to check", so "Near the end we say we planned to check" could be "Near the end we say we'd check".

**O6.** "The shared tool" first appears in the notice before the reader meets it near the end. Possible wording: "No request made through the shared tool our collectors now ask about robots.txt broke it".

**O7.** The piece never prints 97. Possible wording: "The fall from 8 November's 97 robots.txt breaches, of the 113,".

## Verdict

Not cleared. Apply M1 (in the notice and, with a dated correction, in the record's W5 and In short), M2 and M3; the optional points are the writer's choice. All the other figures in the notice reproduce from the judged tables. Its post hoc comparison is labelled, and it claims no cause or trend. Under AGENTS.md step 4, whatever is written to resolve this review is read once by a fresh agent before release.

## Resolution, by the driving session (15 December 2026)

- M1: the notice now says 12 of 1,190. The record is corrected to 1,190 in W5 and its In short as version 0.7, with a dated Corrections entry; the investigation page and programme.md name version 0.7.
- M2: the reviewer's sentence on the 150 and the 15 is taken word for word.
- M3: the reviewer's last sentence is taken, split into two sentences.
- Optional points taken: "(27 if it isn't)"; the wall description labelled as made after seeing the rows; "counted" for "logged"; "we'd check"; the shared tool described where it is named; the 97 introduced as part of the 113.
- Not taken: the page-requests-only comparison (12 of 988 against 2 of 969), because it is the reviewer's own post hoc computation and is in neither the record nor its reviews; a later re-audit can make it from data it has not read.

These changes go to the reader-and-inference review (R-0305) and one recheck (R-0306).
