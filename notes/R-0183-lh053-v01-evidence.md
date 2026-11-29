# R-0183: evidence review of LH053's record, version 0.1

**In short.** A fresh agent checked the WPPConnect record (version 0.1 of 29 November 2026) against the seven retained npm reads, the two event-record reads, the closure checkpoint and the brief, and reproduced every consequential figure with its own code. Every figure matches, and the brief's rules, the 429 of 21 November among them, are applied as written. Four sentences need fixing before the record can clear: the In short says both versions "kept being fetched" with no window although one had none in npm's counts in the last week, two absolutes in the Answer carry no window, and the header miscounts the registry documents. Not cleared at version 0.1; the fixes are wording and one count, and change no measure.

- Reviewer: a fresh review subagent, Claude Code, Opus 5.5 (claude-opus-5-5, as reported by its harness), 29 November 2026, for the Research run `2026-11-29T201000Z-anthropic-research`, schedule row LH053-record-evidence-review. A second agent's agreement is a review contribution, not independent confirmation.
- Reviewed: studies/LH053/LH053.md, version 0.1 (unreviewed), as on disk at 20:27 UTC on 29 November 2026, SHA-256 fb820cc7573ca53d799c83e797b77e39cd22da4426099b51f56c478b94d9c944; brief.md (protocol 0.1, no amendment; SHA-256 2323dc57...b47859f); checkpoints/2026-11-29-closure.md; scripts/tabulate.py (SHA-256 a7c298e5377a8bc3921ccf6c026fa02427bc35c44501c56f4bf67d13a342b821, matching the record's header); data/record_v01_output.txt; every body and read_log.json under data/read-*/ and data/pre-brief-*/. Worked example followed: notes/R-0129-lh049-v1-evidence.md.
- Not checked: the header's commit 108fc30, because this checkout is not a git repository; npm's definition of a download (LH049's E9), not re-read; the rest of StepSecurity's post beyond the 155 sentence and its surroundings.
- No network request was made. I did not edit the record, the tabulator or any schedule/ file, and committed nothing.

## Reproduction

studies/LH053/review/r0183_check.py is written from the brief's text, not from tabulate.py, and reads only the retained gzipped bodies and read logs. Output: studies/LH053/review/r0183_check_output.txt. Replay: `python3 -I studies/LH053/review/r0183_check.py`. Separately, rerunning tabulate.py (standard library only, no network import) gives output byte-identical to data/record_v01_output.txt.

Reproduced, each equal to the record (derived unless marked):

- **Reads and hashes (observation).** 56 outcome requests, 55 HTTP 200; the server's range request 3 on 21 November answered 429 with body "error code: 1015", not retried. Read times 14:46 on 17 November, 14:16, 14:17, 14:14, 14:11, 14:11 and 14:12 UTC on 18 to 22 and 29 November. 66 bodies: 46 match their logged SHA-256 and byte count, 0 mismatch, 20 with emails withheld (18 registry documents and the two OSV answers of 29 November).
- **Clock rule.** Both range answers agree on start, end, seven consecutive days and every value for 13 of 14 package windows; the server's window ending 20 November is unknown (request 3 unavailable), so its V values are unknown and an absent key there is no record.
- **P, Σ, D.** Library, windows ending 16, 17, 18, 19, 20, 21, 28 November: 8,265; 8,767; 9,309; 9,846; 9,897; 9,737; 9,982, with Σ equal and D = 0 each time. Server: 1,900; 2,231; 1,871; 2,171; unknown; 2,062; 18,479, D = 0 each held time. Outside the protocol, the unknown window answered 2.10.82 477, 2.10.81 359, no 2.10.83, Σ 2,130 against request 1's 2,130.
- **V.** 2.4.1: 398, 541, 634, 703, 754, 767, none in npm's counts (window ending 28 November). 2.4.0: 1,000, 1,278, 1,572, 1,665, 1,568, 1,374, 538. 2.10.82: 236, 348, 395, 445, unknown, 501, 14,166. 2.10.81: 289, 341, 387, 473, unknown, 390, 268. 2.4.3 and 2.10.83: no key in any answer; none in npm's counts in every held window.
- **Day counts.** 2.4.1: d(17..21) = 143, 93, 69, 51, 13; 398 + those = 767 = V(21). 2.10.82: 112, 47, 50, then d(20) and d(21) unknown, their sum 501 − 445 = 56.
- **Measure 1.** 398 of 1,046 + 1,484 = 2,530, share 0.1573; d(16) on StepSecurity's 155 = 243; 398 ≥ 155. 2.10.82: 236 of 608, 0.3882.
- **Measure 3.** Minutes from the timestamps 271.9674 and 4,203.4943 (the brief's 271.97 and 4,203.49). I(2.4.1) = 1.6658; I(2.4.0) = (1,000 / 5,013) / (4,203.49 / 5,760) = 0.2733; ratio 6.0942 (6.0943 with the unrounded minutes); exact, outside the factor-of-two band, so the pre-set reading is "more". The inconclusive-condition check: ratio 2 at V(16) = 130.6; 0.0153 per fetch of 2.4.1; 6.0881 with one more fetch of 2.4.0.
- **Measure 4.** 2.10.81: 289 of 1,052 (13 to 16 November), 0.2747.
- **Measure 5 (observation).** Both daily series 10 to 28 November as listed in the record; no day missing, no disagreement between answers. Library other 17 days: median 1,325, range 823 (10 November) to 1,916 (18 November). Server: median 287, range 37 (10 November) to 14,291 (24 November).
- **Measure 6 (observation).** Every `latest`, `time.modified`, listing count, added and removed version, `time` entry, deprecation message and `unpublished` state at all nine registry reads, as the record gives them; 2.4.1 leaves the listing between the reads of 20 and 21 November (the only listing change then), 2.10.82 between 22 and 29 November. OSV at both event-record reads as the record gives them (aliases, modified times, not withdrawn, one version each).
- **Outside the protocol.** Key counts against listings (120 of 168 on 17 November, the seven 1.7.x and 1.8.x versions on 18 November, 2.4.1's and 2.10.82's keys after delisting, no zero value at any read); the post hoc arithmetic (4,188 on the other six days, bound 9,978 to 14,166, 0.7666 of 18,479, others 4,313).
- **StepSecurity's 155.** The sentence quoted in the Answer is present verbatim in both retained copies of the post (17 and 29 November), once tags are stripped.

No difference between my figures and the record's.

## Other checks

- **The brief's rules.** The clock rule, sum check (no tolerance), day-count formulas, measure 3's constants and pre-set reading, and measure 2's sentence are applied as written. The 429 is treated as the missing-evidence rules require (window unknown, no retry, values as answered kept outside the protocol and unused). The absent-key rule is applied to 2.4.1 in the window ending 28 November and to 2.4.3 and 2.10.83, each with the brief's caveat. Measure 5's use of request 1 of 21 November for its days is a disclosed reading (Method 5) and changes nothing, since every day is held by other answers too.
- **Post hoc readings.** Both are labelled, counted (two), kept out of the Answer's protocol figures (the Answer's post hoc paragraph is separated and says no figure above uses it), and Findings says no brief can test the first on these data, as AGENTS.md requires when a reading reaches a reviewed surface.
- **Harm, compromise, route.** Maliciousness is attributed to StepSecurity (E1) and OSV (E4, E5); "download" is a fetch throughout; route is disclaimed wherever fetches after deprecation are reported. "Compromised" in the title is the brief's fixed title and follows LH049's cleared precedent; see should-consider 3 for the In short.
- **Labels.** Observation, derived and interpretation labels are present where a reader could confuse them; the registry's likeliest delisting moment is labelled an interpretation.
- **Writing.** British English throughout; no em or en dash in prose (the minus signs in formulas are U+2212, not dashes).

## Findings

### Must-fix

1. **In short: "both kept being fetched after they were marked unsafe".** No window, and stated in Lighthouse's voice as fetching rather than as npm's counts. For 2.4.1 the window 22 to 28 November is "none in npm's counts", so "kept being fetched" overstates it, and the brief says the study makes no claim in Lighthouse's voice that any system fetched these versions. Fix, for example: "npm's counts record fetches of both after they were marked deprecated: the library version's on each day from 17 to 21 November (none in its counts for 22 to 28 November), and the server version's through 28 November, 14,166 of them in the week of 22 to 28 November, about three quarters of the server's whole count for that week."
2. **Answer, measure 6: "2.4.3 and 2.10.83 never appear, in the registry or in any per-version answer."** An absolute in the Answer without its window. Fix: "2.4.3 and 2.10.83 appear at none of the nine registry reads and in none of the fourteen per-version answers, 17 to 29 November."
3. **Answer, server bullet: "(numbers only; 2.10.82 was never `latest`)".** An absolute without window and without attribution; the registry keeps no dist-tag history, so Lighthouse cannot observe "never". Fix: "(numbers only; by StepSecurity's account 2.10.82 was never `latest`, and it wasn't at any of the reads from 17 November)".
4. **Header, grounded_at: "the 20 registry documents and the two OSV answers of 29 November had email addresses withheld".** There are 18 registry documents (14 from the outcome reads, 4 from the event-record reads); with the two OSV answers that makes the 20 bodies Findings correctly counts. Fix: "the 18 registry documents and the two OSV answers of 29 November (20 bodies) had email addresses withheld".

### Should-consider

1. **In short: "about six times what the ordinary version before it drew for its time as npm's default".** The figure is a ratio of two indices (share of fetches against share of minutes as `latest`), over two days against four, resting on the assumption that fetches follow `latest` evenly. Consider: "about six times the ordinary version's rate, each measured against its time as npm's default, by the rule we set beforehand; that rule assumes fetches follow the default evenly, which they don't."
2. **Answer, measure 1: "The two agree (398 is not below 155)."** The brief's test can only find them inconsistent; "agree" suggests corroboration. Consider "The two aren't inconsistent (398 is not below 155)", as Findings says.
3. **In short: "the two compromised WPPConnect versions".** Unattributed in the first paragraph a reader meets. Consider "the two WPPConnect versions that StepSecurity and the OSV database report as malicious", or a short attribution after the first mention.
4. **Answer, measure 3: "and the server's version range pulled the library".** This is StepSecurity's account (E1), as Limits says; consider "(by StepSecurity's account)" here too.
5. **Findings, measure 2: 2.10.83 "unknown in the window ending 20 November".** The brief's word for an absent key in an unknown window is "no record"; consider using it (the tabulator prints "unknown"; same meaning, brief's label).

## Verdict

**Not cleared** at version 0.1. Must-fix: items 1 to 4 above. None changes a measure, a figure in the Answer or the pre-set reading; the record's resolution should be read once by a fresh agent before release, as AGENTS.md step 4 says.

## Files

- notes/R-0183-lh053-v01-evidence.md (this note)
- studies/LH053/review/r0183_check.py (SHA-256 fcf70950...530b091dd)
- studies/LH053/review/r0183_check_output.txt (SHA-256 83aaa330...2f90eed)
