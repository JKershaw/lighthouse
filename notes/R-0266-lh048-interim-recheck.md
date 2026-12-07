# R-0266: LH048 interim, fresh recheck of the resolution

- **Schedule row:** LH048-interim-recheck.
- **Version read:** studies/LH048/LH048.md at commit 293124c031f7271352f5cacc3d7fc94bac7df926 (`git log -1 --format=%H -- studies/LH048/LH048.md`, 7 December 2026), the resolution of [R-0260](R-0260-lh048-interim-evidence.md) and [R-0264](R-0264-lh048-interim-reader.md); compared with 2826864, the version the evidence review read.
- **Rechecker:** a Claude Code subagent on Opus 5.5 (claude-opus-5-5, as reported by its harness), which did not write the record or either review. Same model disclosure as R-0260: the post and exploits are Anthropic's and this agent runs on an Anthropic model. A review contribution, not independent confirmation.
- **Date:** 7 December 2026. Offline; no network read. Issue #64's text and comment were taken as relayed in the dispatch, not read on GitHub.
- **Code and output:** [studies/LH048/review/r0266_recheck.py](../studies/LH048/review/r0266_recheck.py), [output](../studies/LH048/review/r0266_recheck.txt). It reads the raw EPSS bodies of all five reads (not tables.json) and then cross-checks tables.json. Replay: `python3 -I studies/LH048/review/r0266_recheck.py > studies/LH048/review/r0266_recheck.txt`.

## What was read

Both review notes with their Resolution sections; `git diff 2826864 HEAD -- studies/LH048/LH048.md`; review/r0264_epss_days.py and .txt; data/tables.json; the raw EPSS bodies of all five reads; the post's retained body (7 December), searched for the "after initial prompting" wording; proposals.md P-0064 (its 7 December note) and L-0255. Not read: issue #64 on GitHub, the checkpoints, the other review scripts' output beyond what the notes quote.

## What was checked and found

- **Figures (recomputed from the raw bodies).** 24 to 25 November: all 18 changed; the other 17's ratios 0.8098 to 1.1162 (0.81 to 1.12); Safari 0.3457 (0.346), percentile 0.7645 to 0.40096 (0.401). 30 November to 1 December: all 18 changed; the other 17's ratios 0.8959 to 1.3574 (0.90 to 1.36); Safari 2.8923 (2.89). 16 of 18 had the same score on 1 December as on 24 November; the two that did not are Windows and Linux. The 24 November percentile is 0.7645; 0.766 (rounded from 0.76571) is 22 November's, as R-0260 said. The raw merge has no conflicts between reads, and tables.json agrees with it on every score. Every figure in the changed passages matches.
- **R-0260 must-fix (no named test).** Resolved. Limits and Next now name issue #64 and say "no brief yet". Next states P-0064's gated scope correctly, and P-0064 carries a dated note of 7 December pointing to #64 for the next gate. The Limits describe #64 consistently with the relayed issue text.
- **R-0260 should-fix 1.** Resolved. The post's body says "After initial prompting, Claude wrote ..." for each of the five, and the In short now follows that wording.
- **R-0264 material problem.** Resolved. The In short no longer gives an explanation. It reports, as observation, that every held score moved, that the others moved by much less (with the ranges) and that 16 of 18 returned, and it says whether anything specific to the Safari flaw moved is not known. The Answer and Findings keep "Interpretation, post hoc" and the count of comparisons ("18 series", "one reading over 18 series, two dates"), and they say "coincided with", not "not specific". This neither overstates nor understates. "Much less" holds on a log scale on both days: the largest other move is about a fifth to a third of the Safari flaw's.
- **Post hoc and test.** Labels stand where the interpretation appears. The In short makes no interpretive claim needing the label (R-0260 should-fix 3). The Findings correctly say that #64's count alone could confirm the catalogue-wide change, and that telling the readings apart needs the return share and the Safari flaw's place in the ratio spread, fixed before reading. According to the relayed comment, the issue adds both.
- **Wording on Anthropic, harm.** The changes add nothing easier or harder on Anthropic than the post supports, and they make no claim of harm, exploitation or compromise. EPSS is still described as a forecast.
- **Research safety.** The changes concern published scores and ratios only. There is no information hazard under schedule/research-safety.md.

## What I changed (in studies/LH048/LH048.md, not committed)

1. In short: "(ratios 0.81 to 1.12, then 0.90 to 1.36)" became "(day-on-day score ratios 0.81 to 1.12, then 0.90 to 1.36)". The bare word "ratios" did not say which ratios these are.
2. Corrections: "now say that coincided with a catalogue-wide change" became "now say the steps coincided with a catalogue-wide change", which fixes an unclear "that".

Both are wording only; no figure or claim changed. New files: this note, r0266_recheck.py and r0266_recheck.txt.

Verdict: cleared. Every changed figure reproduces from the raw bodies. Both reviews' problems are resolved without overstatement. The post hoc labels and the named test (issue #64) stand. No safety, harm or Anthropic-wording concern.
