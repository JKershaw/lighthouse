# R-0204: reader review of the November 2026 digest

- Date: 2026-12-01
- Reviewer: a fresh agent on Opus 5.5
- Version reviewed: notes/month/2026-11.md, version 0.2

## What a reader would believe, written before reading the records

Lighthouse's watches mostly reached answers in November. After October's PHP and Node.js security fixes, most patching or uptake that would happen by day 30 had happened in the first two weeks: Censys saw 75 to 92 per cent of visible PHP services patched (floors), and 65 to 96 per cent of Node.js downloads were fixed versions, though that higher range rests on an after-the-fact rule. Three poisoned packages were fetched a few hundred times (bee-js, WPPConnect) and 49,043 times (LiteLLM, an ordinary day by a pre-set rule); fetches are not installs or victims. A model-found Linux flaw's exploit-prediction score jumped on 21 November, alongside a comparison flaw, unexplained. Anthropic's exploit post followed Linux's fix by 12 to 16 days. The robot-weapons work found no readable source saying who decides force. Lighthouse's own crawler broke a few per cent of its own rules. Only Amazon describes stolen AI keys funding more attacks, unverified.

Observed: counts, dates, shares, a score jump. Explained: little; the digest mostly avoids causes (EPSS jump unexplained; Censys shares floors; W3Techs too lagged to show speed). Implied cause: the "two weeks" framing invites the reading that patching happens fast after a fix, which is a description of shares.

Limits a reader would notice: shares are floors or rely on assumptions; fetches are not installs; several records are interim or unreviewed; absences ("never the third", "none of the sources") are tied to what was read. Reported items (Amazon, Microsoft, StepSecurity) are others' claims. A reader might miss that "both counts" are different kinds of thing (services vs downloads).

## What the digest establishes

Read against the linked records (LH013, LH030 to LH034, LH036, LH038 to LH040, LH047, LH049, LH051, LH053, LH055, LH060 to LH062) and the released pieces checked (looked-and-found-nothing, armed-robots-who-decides), almost every one-line summary holds: figures match the records (75.0 to 92.2; 65.5/74.3/96.3 and 39.8/60.6/85.8 with the post hoc rule and its unchecked assumption stated; 38 and 43 per cent for WordPress 7.1; 49,043; 202; 398 and 236; 0.78 to 82.13; 53 of 1,649; 79,782,285), interim and unreviewed items are labelled, absences carry their windows, and the Reported section attributes others' accounts. The "two weeks" framing in the In short holds as a description of shares: Node.js day 14 is 62.6/69.6/95.0 per cent under both rules (LH034 table), and LH033 says nearly all of the rise came by day 14. My stage 1 reading was mostly what the records support; it over-read bee-js's first-day count, and could have taken the key-exposure halving as an effect of the emails.

## Material claim problems

1. **bee-js's first-day count read as settled.** Passage (In short): "we counted how often three poisoned or tampered packages were fetched, in the hundreds on their first days for two". Evidence: LH049 Answer: under the brief, 13.3.0's day-0 count "is bounded, at most 202", with no lower bound, and "the study is inconclusive on its central figure, the day-0 count"; the 202 covers 9 to 12 November together. (The all-on-9-November split is post hoc and outside the protocol.) Replacement: "we counted fetches of three releases that their maintainers or security firms report as poisoned or tampered: a few hundred over their first days for two (for one, the first day alone can only be bounded, at most 202), and 49,043 on its day for the third, ..."

2. **Compromise stated in Lighthouse's own voice.** Passage: In short "three poisoned or tampered packages"; Answers "The poisoned LiteLLM release", "Tampered bee-js". Evidence: LH040 "That the release was malicious is the account of LiteLLM's maintainers ... this study quotes it and doesn't test it"; LH049 and LH053 say the same of StepSecurity, Socket and OSV. The Reported section attributes bee-js and WPPConnect but nothing attributes LiteLLM. Replacement: the In short wording in item 1; in Answers, "The LiteLLM release its maintainers report as poisoned" and "bee-js's release reported as tampered".

3. **Exposure halving reads as caused by the emails.** Passage: "after one team emailed sites exposing keys, the number exposed each day halved within two weeks and had risen again nearly six months on. Partly inconclusive." Evidence: LH062 In short: "these are daily totals, not the same keys followed one by one, nobody untold was watched for comparison". Replacement: "... halved within two weeks and had risen again nearly six months on; these are daily totals with no untold sites watched for comparison, so they don't show the emails caused the fall. Partly inconclusive."

## Readability

- LH030 line: add "(one, on a hand reading made afterwards)" after "2 of 15 sources", since LH030 finds that only one of the two carries the advice to users.
- WPPConnect line: "some after deprecation" undersells the record. Consider "including 14,166 of the server version in the week of 22 to 28 November, after deprecation".
- The robot-weapons sentence in the In short could add "for the cases we chose", as the Released line does.

## Disclosure

Clears. The digest gives no mechanism, indicator, exposed host or method, and nothing beyond what the linked records and others' published reports already state.

## Verdict

Not cleared: three material problems, each fixable with the replacement text above.

## Resolution, by the driving session (1 December 2026)

All three material problems resolved in version 0.3 of notes/month/2026-11.md. 1 and 2: the In short now reads "We counted fetches of three releases that their maintainers or security firms report as poisoned or tampered: a few hundred over their first days for two (for one, the first day alone can only be bounded, at most 202), and 49,043 on its day for the third, which a rule we set beforehand calls ordinary for a new release. A fetch isn't an install." (the reviewer's text, split into sentences); the Answers lines read "The LiteLLM release its maintainers report as poisoned" and "bee-js's release reported as tampered: 202 npm fetches on 9 to 12 November together, so its first day alone can only be bounded." (the last clause added by the driver). 3: the reviewer's replacement applied verbatim. Readability suggestions not taken. Stage 1 isolation: the reviewer was told to write stage 1 before opening other files; its transcript was not inspected. The recheck reads both reviews' resolutions.
