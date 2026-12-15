# R-0298: recheck of LH063 record 0.2, after its evidence review and its reader-and-inference resolution

**In short.** A fresh agent read once what the evidence review R-0296 and the driving session's resolution of the reader-and-inference review R-0297 wrote into LH063 record 0.2, against the brief's Stop and amendment 1, the 15 December read (disabled.json), sources.md's instrument tests, and both reviews' code and output, and reproduced the 30-day window reasoning with its own code. Every changed passage is supported at its stated certainty and the record's surfaces agree; three wording problems were fixed in place, none blocking: the window test was not labelled as a scenario, its 27 December point rested on an unstated assumption that Malspark's figure counts the same requests, and a Findings sentence still said nothing could test the 30-day reading. Cleared with corrections; the record may be released.

- kind: review (recheck)
- date: 2026-12-15
- reviewer: a fresh review subagent in Claude Code, Opus 5.5 (claude-opus-5-5, as reported by its harness, not independently checked), for schedule row LH063-record-v02-recheck. One reading, not a chain; a second agent's agreement is a review contribution, not independent confirmation. Cost: not measured by the reviewer.
- version rechecked: studies/LH063/LH063.md 0.2 as committed at 9ceeef6, SHA-256 4e21944d97e3f10b8864867c98a0054358e47320f02e069c02c1ebbd4586cc08 (equal to the file on disk before this recheck). After this recheck's corrections: SHA-256 b8d758dedcb9acad30bc446eb1cfa5e519b4161bfebc1a89ca319596cab4b037 (uncommitted). investigations/software-updates.md (LH063 entry, status sentence) also changed, uncommitted.
- No network request was made; no credential was read; nothing was committed or pushed.

## What I checked

- **Scope.** `git diff 5d9b41b 9ceeef6 -- studies/LH063/LH063.md investigations/software-updates.md proposals.md`: every changed line, then the record's current text in full for agreement with it.
- **Sources read.** notes/R-0296-lh063-v02-evidence.md; notes/R-0297-lh063-v02-reader.md with its resolution; studies/LH063/brief.md ("Two fields", Stop, Names, Amendment 1 with its fixed outcome rules); studies/LH063/data/disabled-2026-12-15T141200Z/disabled.json; studies/LH063/sources.md, "Instrument tests"; studies/LH063/review/check_disabled.out; studies/LH063/review/reader_v02_window.py and .out; the 14 retained counts.json files; AGENTS.md "Rules that matter" and "Evidence".
- **Reproduction.** studies/LH063/review/recheck_v02_window.py (SHA-256 c29ad7ff50a1bf6f6737c26294d53947de9f2b2ee56867ed54526bd249ef7374), written without reusing reader_v02_window.py; output in recheck_v02_window.out (SHA-256 533612160c9554020fae0b604c8193f55b469304f0491ac4603c5b23502fdd46). Replay from the repository root: `python3 -I studies/LH063/review/recheck_v02_window.py`. It confirms: 14 reads, 67 answers of 200, the 30-day field equal to the all-time field at every one; the five-sum 4,221 for both fields at the 13 reads where all five answered (read 8 had R1, R2 and R5 at 429); 4,221 minus 1,502 is 2,719; under a rolling 720-hour window, a request counted by the end of 26 November leaves it by 27 December 00:00 UTC, and every request counted by the first read (earliest answer 1 December 14:14:55 UTC) leaves it by 31 December 14:14:55 UTC, each plus the unknown lag; P-0078's "on or after about 7 January 2027" leaves 6 days for the lag. The reviewer's arithmetic in reader_v02_window.out is right.
- **Amendment rules as written.** disabled.json gives all five 200 with `disabled` true and ids matching their hashes, and gpt2 all-time 1,007,337,786 against 992,868,528 (sources.md), +14,469,258; check_disabled.out reports 0 failed checks. The In short and Interpretation apply "All five disabled true" and "gpt2 all-time moved" no more strongly than the brief. The resolution's change of "cannot be seen from outside" (the amendment's own wording) to "from these reads" narrows a caveat into a testable assumption rather than weakening it: the record still says these reads cannot show the five's fields were recomputed.
- **Stop and P-0078.** The brief's Stop says "No extension without a keeper line", and amendment 1 says the disabled read is not that extension; a later counter read is one, so P-0078 rightly waits for the keeper, and the record says so in Next.
- **Labels and post hoc.** The amendment reading keeps its two comparisons; the window test was unlabelled (fixed: scenario, post hoc, derived). The Measure 1 post hoc reading keeps its one comparison; its "no brief, amendment or issue tests this" stays true, but it now also names P-0078 as the proposal that could.
- **Rolling window and lag.** The Interpretation states that the documentation does not say the window rolls, and adds the unknown lag; both kept. The brief's "Two fields" says the window could be calendar days or a rolling 720 hours; either way "about" carries it.
- **Voice.** Nothing in Lighthouse's voice says harm is happening now, what Hugging Face did in response or why, or when any repository was disabled; the In short now says nothing read says when or why; Limits and the investigation entry say the same.
- **Agreement across surfaces.** In short, Answer, Interpretation, Limits, Next, Corrections, header version line and the investigation entry agree: disabled at one read, undated, meaning for serving undocumented, "no longer served" likelier as interpretation, on the untested assumption that the five's fields were still recomputed; none stopped answering the counter call in the window. proposals.md P-0078 agrees, with one omission noted below.
- **Names.** Grepped the record and the investigation entry for owner/name strings and huggingface.co paths: only `openai-community/gpt2`, the benign instrument; the five appear as R1 to R5 and hashes.
- **Form.** No em or en dashes in the record or this note.

## What I changed (studies/LH063/LH063.md, listed under its Corrections; and the investigation entry)

1. Interpretation, window test: labelled "scenario, post hoc, derived from the retained reads"; "That assumption" now reads "Whether the fields are still recomputed"; "at every read" becomes "at every 200 answer (4,221 for the five at every read where all five answered)"; the 31 December point, which rests only on the rolling-window assumption, now comes first, and the 27 December point is said to rest also on Malspark's unnamed figure counting the same requests, which Malspark does not say; the recheck's output is cited beside the reviewer's.
2. Findings, Measure 1: the post hoc 30-day reading now names proposals.md P-0078 as the proposal that could test it.
3. Status lines (version, In short's last sentence, Limits "Reviewed, not released", Next) and the investigation entry's status sentence: the recheck is done and the record is cleared for release, not yet released.

No figure, class or reading changed.

## Not changed, for the driving session

- proposals.md P-0078, "Why", gives the 27 December point without saying it assumes Malspark's figure counts the same requests as Hugging Face's field. Not blocking (a proposal, not a published surface of the record); worth a clause when P-0078 is next touched.

## Not checked

Hugging Face's documentation and Malspark's page themselves (no network); the collector's code beyond what R-0296 checked; whether Hugging Face's window is rolling (undocumented); rendered figures (the record has none).

## Disclosure check

Nothing in the changed passages or this note raises a concern under schedule/research-safety.md: names stay hashed, no mechanism is described beyond headline level, no body is kept, and the added text is counts, dates and labels only.

## Verdict

**Cleared with corrections**, made in place. The record may be released (LH063-publish, by 30 December); these corrections go to no further reader.
