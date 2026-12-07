# R-0259: evidence review of LH042 record 0.4 (interim checkpoint after the December reads)

**In short.** I checked LH042's interim record 0.4 against the December index page and Rapid7's page as retained, and rebuilt every index step and the record's tallies with my own code, which reads the retained HTML rather than the study's extracted files or build script. Every figure in the In short, the Answer and the Findings reproduces: the 1 December step of +154,488 (75.0 per cent), the three, two and four steps on each side of the sweep-variation rule, 97 counts, 20 publishers, 59 series, and the post hoc comparison with June's range of 104,313. Nothing must be fixed. I changed one tense in Method; four should-fix items remain for the record's owner, one of them a deviation from the brief that the record gives as a limit but doesn't call a deviation.

Reviewer: an evidence-review subagent in Claude Code (Opus 5.5, claude-opus-5-5, as reported by its harness), 7 December 2026, for schedule row LH042-interim-2026-12-evidence-review, claimed by Research run 2026-12-07T151000Z-anthropic-research. I did not write LH042. A second agent's agreement is a review contribution, not independent confirmation.

**Version reviewed:** studies/LH042/LH042.md version 0.4 as committed on main in **65b5f7f487c610e926b678da64903cb9e064a1f1** (7 December 2026, 15:17:36 UTC). My one edit (below) is uncommitted in the working tree.

## What I read

Offline only; no network request of any kind. AGENTS.md (step 4, Rules that matter, Evidence); notes/writing.md (openings, pieces, reviewer lines); studies/LH042/brief.md in full, including Amendment 2, the amendments of 9 November, the amendment of 17 November (items 1 to 3) and the amendment of 26 November; LH042.md 0.4; the retained bodies data/index-2026-12-03T1414Z/001.body with its headers and readlog, data/round4-2026-11-08/001.body (the November index read, for the restatement), data/research-2026-12-07T1418Z/001 to 003 (bodies, headers, readlog), data/round3-2026-11-08/005.body (OpenA2A's methodology page, for the within-month caveat); searchlog.md's section of 7 December; data/counts.csv, index_reads.csv, steps.txt, series_changes.txt, relayed.csv (row count), SCREENING.md (December section); studies/LH042/sources.md and the S28 entry in the root sources.md; scripts/build.py's steps section and replay.sh; git history for the commits the record cites; the LH042 lines of programme.md, investigations/ai-cost-and-spread.md and schedule/due.csv. I didn't read earlier review notes beyond R-0058's opening, for format.

## What I checked, and code

- **Independent reproduction**: studies/LH042/review/r0259_reproduce.py, output review/r0259_reproduce_output.txt. Run from the repository root: `python3 -I studies/LH042/review/r0259_reproduce.py`. It parses the "Recent sweeps" table from both retained index bodies' HTML, applies the amendment of 17 November item 3 as written (a step against the range of totals the index states for the month the step ends in; one sweep, not assessable), and tallies counts.csv.
- **Replay**: `sh studies/LH042/replay.sh` ran offline, exit 0, `problems: 0` from check_quotes.py, chart palette check passed; output in review/r0259_replay_output.txt. The rebuild left figure.svg, steps.txt, table.md and the series files byte-identical to the commit (git status showed no change to tracked files).
- **Figure**: rendered figure.svg with the Chromium command in notes/claude-code.md, light and dark, at 900x700, and read both PNGs.

## Findings

### Reproduced (fine)

- **December read.** The retained body (read 3 December 2026, 14:14:27 UTC, HTTP 200, per its readlog) lists ten sweeps; 2026-12-01 is new and carries no "sweeps · latest plotted" note, so it's one sweep. The nine earlier rows are restated identically, 9 of 9, from my parse of both bodies, not from index_reads.csv. C92 to C95 match the body (OpenClaw 360,360; LLM 14,717; MCP 2,870; total 410,097). The headers' `Date: 2 Dec 2026 17:56:27` with `X-Vercel-Cache: STALE` is a CDN cache date, as on the November read (`Date: 8 Nov 00:41`, read 19:18); it doesn't contradict the readlog's time, and the page says "As of December 1, 2026".
- **Step rule.** My classification matches data/steps.txt row for row: OpenClaw category (S42) 3 larger, 2 not distinguishable, 4 not assessable; LLM endpoints (S43) 1, 4, 4; MCP (S44) 0, 5, 4. The stated ranges are April 8,029, May 12,562, June 104,313, July 23,029, October 6,928. Every step value and its end-month range in the Answer's step paragraph is right. Steps up and down: S42 7 and 2; S43 5 and 4; S44 8 and 1.
- **154,488 and 75.0 per cent.** 360,360 − 205,872 = 154,488, which is 75.04 per cent of 205,872. It is the largest absolute step in the series, and 360,360 is the series' highest point. Both are absolutes within the ten points read, and the record dates them. April to June fall: 113,534.
- **Post hoc comparison.** The widest within-month range of totals stated for any month is June's 104,313 (three sweeps). The December step exceeds it by 50,175 (ratio 1.48). It is labelled post hoc and one comparison, set apart from the amendment's rule, and it names schedule row LH042-index-2027-01 as a partial test, with what would and wouldn't make it testable. That row exists in schedule/due.csv (3 to 7 January 2027). It doesn't appear in the In short. Fine.
- **97 / 20 / 59.** counts.csv holds 97 rows, all admitted. Publishers: 20, counting the name before any parenthesis. The OpenA2A report, index and January-report rows count as one publisher, and the two arXiv author groups count as two, as build.py does. Series: 59. Six have two or more dates (S01, S42, S43, S44, S45, S57). The earliest date_start is 2025-02-14 and the latest date_end is 2026-12-01, which matches the observation window in the header, the In short and the Answer. The counts went from 95 at 62af5ab to 97 at 2ca13ff, which matches the Corrections entry.
- **Rapid7 (C96, C97).** These are in the retained body: "Nov 18, 2026"; a "Single snapshot taken on 10 November 2026 against 20,354 pre-selected IPv4 addresses on seven ports"; "Ollama 8,193 flagged 7,675 hold up"; 429 hosts removed by two heuristics; "58% of the 20,354 hosts produced a finding, which is far above any internet-wide base rate. So treat the totals as a sample of a much larger population, not a census"; and "Any third-party artifact 54.8% (4,209)". 4,209 / 7,675 = 54.84 per cent, so the unit and denominator are right. **Not compared as a census:** the Answer and Findings both say the Rapid7 counts can't be set against the index or any internet-wide count. Their only appearance beside other counts is in the list of "counts after February exist", which carries that caveat. They aren't drawn. Rapid7's third-party-use figure is attributed as its claim from name-based indicators.
- **Units and denominators.** Each percentage names its base (75.0 per cent of 1 November's 205,872; 54.8 per cent of 7,675 Ollama servers; 58 per cent of 20,354 targets). The record says, in the step paragraph and in Limits, that the rule sets a category's step against the range of all categories' totals.
- **Corrections** names the earlier edition: version 0.3 at 380ff87, unchanged since 62af5ab (`git diff 62af5ab 380ff87 -- studies/LH042/LH042.md` is empty), first written at 49bfdf4, which this clone doesn't hold. The cited commits 380ff87, 2ca13ff and 62af5ab exist with the times and subjects the record implies.
- **Absolutes in the title, In short and Answer.** The title is a question. "Its highest", "the largest step in the series", "the only run made one way since February" and "no internet-wide count was read" each hold within the stated window of counts dated 14 February 2025 to 1 December 2026, read 8 November to 7 December 2026. The In short has four sentences, opens with its unreviewed label and window, and says what happens next.
- **OpenA2A's own caveat.** The methodology page as retained says a month's range "can be wider than the change between months" and gives June's three sweeps (349,424, 320,506, 245,111). That matches the Answer's attribution.
- **Screening.** Rapid7's body holds no IPv4 address in dotted or defanged form after the hand fix SCREENING.md logs. The remaining `[.]` strings are tunnel-service and registry names in model names, not exposed hosts. The robots.txt files behind the three December re-search reads and the index read weren't retained, so I relied on the readlogs' gate decisions (allowed, body kept). None of the three bodies carries a page-level AI reservation (Rapid7 and Tailscale have `robots: index, follow`) or a Content-Signal header.
- **Figure**, as rendered in light and dark: four separate panels, each with its own axis from zero; series aren't joined across panels; the December point (360,360) and its labels are legible in both themes; the header says version 0.4 and both index read dates; the footer gives OpenA2A's within-month caveat and "Exposure is not compromise". Rapid7's single points aren't drawn, which is right.

### Changed (small, factual)

1. Method, first paragraph: "scripts/check_quotes.py finds all 91 quotations ... in its quotation." became "found all 91 ... (all 97 from version 0.4, below)". The present tense was no longer true, since the file now holds 97 and the version 0.4 paragraph says so. No figure changed.

### Should-fix (judgement; not edited)

1. **The sweep reports not fetched are a deviation from the brief, and the record doesn't call them one.** The amendment of 17 November, item 2, says that "at each read" the sweep reports the index links are fetched, within ten requests. The December read made one request (schedule row LH042-index-2026-12's own note: "Amendment 17 November item 2 (sweep reports) not fetched"). Limits states the fact and treats it as a missing reading, correctly. It should say it was a departure from the amendment, and the brief should carry a dated note of it. The January row (LH042-index-2027-01) reads "as LH042-index-2026-12". Its command, like the December one, fetches only scripts/index_urls.txt, which lists only the index page, so unless the January run is told otherwise, the deviation will repeat. The driver should fix that in the row or the URL file before 3 January. I didn't edit due.csv.
2. **The In short's "by a rule we fixed before reading December"** is accurate, but it leaves out that the rule was written after the eight earlier steps, and June's range, had been seen (brief, amendment of 17 November: "Written after outcomes were read"). The Answer says so. A reader of the In short alone could take the three "bigger" steps as a pre-set test. Suggest something like "a rule we fixed after the earlier months were seen but before reading December". This is for the reader-and-inference review to weigh.
3. **C97's gloss.** Findings calls 11,676 "hosts with a finding across Rapid7's six products". Rapid7's page says "Full filtered sample: 11,676 hosts in 115 countries", under a figure of where "exposed AI services" live, and doesn't define it further. The page's own figures don't reconcile with a simple subtraction: 14,064 findings on 11,891 addresses before filtering, less 429 hosts removed, is 11,462, not 11,676. Suggest using Rapid7's wording ("11,676 hosts in what Rapid7 calls its full filtered sample") and leaving the meaning as Rapid7's. counts.csv's unit ("hosts (full filtered sample)") already does this.
4. **Figure, cosmetic.** In the LLM-endpoints panel the "5,126" label sits on the x-axis baseline in both themes. It's legible but crowded; it could be nudged up or to the side in scripts/build.py.

### Must-fix

None.

## Lines that would need changing at publication (not edited)

The record and these surfaces agree today only because they describe different versions. Record 0.4's claims are at the same or lower certainty than 0.3's, labelled "answer so far". When the interim is published (row LH042-interim-2026-12-publish):

- **investigations/ai-cost-and-spread.md, line 49** (current account): "record 0.3" should become 0.4, with the interim label and window.
- **investigations/ai-cost-and-spread.md, line 101** (question 2): "now 0.3 ... 91 published counts from 19 publishers" should become 97 from 20. The OpenClaw category's latest point should become 360,360 on 1 December, not 205,872 on 1 November. "So those steps alone don't show the exposed population moving" should be squared with 0.4's finding that three of nine OpenClaw-category steps exceed their month's stated sweep variation. That is still a description of the index, not of the population, so the sense can stay, but the line should give the rule's result and say that December's step can't be assessed. Rapid7's sample could be mentioned with its not-a-census caveat.
- **programme.md, line 105**: "[LH042] is at version 0.3 ... with index reads in December and January" should become version 0.4, interim, with its review state, and say the January read remains.
- **programme.md, line 126** is the keeper review paragraph of 8 November, a historical account; no change needed.
- The front page (README.md) has no LH042 line.

## Not checked

- I made no live re-read of any page, by instruction.
- I didn't recheck the 90 counts from 8 November, which R-0058 sampled. I checked the new rows (C92 to C97) and the restated index rows only.
- I didn't check the robots.txt files behind the December reads, because they weren't retained.
- I didn't check the searchlog's 23 queries' result lists against anything, because there's nothing retained to check them against. The record's statement that the re-search found one new count-bearing primary rests on searchlog.md.

Verdict: cleared

## Resolution (driving session, Research run 2026-12-07T151000Z-anthropic-research, 7 December 2026)

- Should-fix 1: schedule row LH042-index-2027-01 now states item 2 of the amendment of 17 November (fetch the sweep reports not already retained, at most ten requests, through the gate). scripts/index_urls.txt is unchanged; the collector run for January must add the sweep-report fetch as the amendment says.
- Should-fix 3: Findings now gives C97 in Rapid7's words ("full filtered sample") and states that Rapid7's figures do not reconcile exactly (11,891 less 429 is 11,462).
- Should-fix 2 and 4 are left for the reader-and-inference review and the recheck.
