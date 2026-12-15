title: Reader-and-inference review of LH063 (Hugging Face download counters for five repositories Malspark reported as malicious), stage 1
kind: review
date: 2026-12-14
reviewer: a Claude Code review subagent, Opus 5.5 (claude-opus-5-5), as reported by its harness
version reviewed: studies/LH063/LH063.md 0.1 at commit 486cbbc

Read for this stage: studies/LH063/LH063.md in full. README.md has no section headed "Current focus" at this commit, and searching it for LH063, Malspark and Hugging Face found nothing, so the front page currently gives a reader nothing about this study.

## What a reader would believe, written before reading the record

**Principal finding, as a reader would say it back.** Lighthouse checked Hugging Face's public download counter once a day from 1 to 14 December for five model repositories a security firm, Malspark, called malicious on 27 November. The counter never moved for any of them: about 4,221 downloads in total, the same on every day. All five still answered the counter request normally (one rate-limited day for three of them), so no removal was seen. By 1 December the counts were already well above the figures Malspark gave a few days earlier.

**Observed.** Fourteen daily readings of two counter fields, both flat and equal to each other; HTTP 200 answers throughout bar one 429; Malspark's earlier, lower figures beside them.

**Explained.** Nothing firmly. The reader is told a flat counter could mean nobody downloaded the files, the files were no longer served (perhaps disabled, which was never asked), or the counter was not refreshing, and that the study cannot choose.

**Caused what.** No causal claim is made. A reader may nonetheless lean towards "the repositories were quietly disabled around late November", because the record mentions secondary reports saying so and the disabled-property idea, and may read the jump from Malspark's figures to 1 December as downloads after the report, though the record says not to.

**Limits a reader would notice.** A download is a file request, not a person or victim; five repositories, no control repository; the refresh lag is unknown; "public" means only answered 200; two readings were made after the counts were seen; Malspark's claims are untested; the piece is not fully reviewed.

## Stage 2: read against the study

Read: studies/LH063/LH063.md, brief.md, sources.md, closure.md, data/ (all 14 counts.json, one read_log.json), scripts/ listing, tables/tabulate.out; investigations/software-updates.md (its LH063 lines); proposals.md P-0076 and L-0250. programme.md has no line naming LH063, Hugging Face, Malspark, GGUF or P-0076, so there is no checkpoint there to read. I did not open studies/LH063/review/ files other than my own. Reviewer calculation (post hoc, for this review only): studies/LH063/review/reader_step_check.py, output in reader_step_check.out; replay `python3 -I studies/LH063/review/reader_step_check.py`. It reproduces every figure in Measures 1, 3, 4 and 5.

### What the round establishes

Observation, reproduced: 14 daily reads; all five answered 200 at every read except three 429s at read 8; both fields identical at every 200 answer, 30-day equal to all-time, read 1 to read 14 (4,221 together). Derived: no not-public read, so no removal interval; read-1 counts exceed Malspark's 27 November figures by 1,793. It does not establish whether the repositories were served, disabled or fetched after 1 December.

### Material claim problems

1. **The three explanations are presented as level when the record's own figures weigh against one of them.** LH063.md, In short: "An unchanged counter fits no counted requests reaching files that were still served, files no longer served at all, or a counter that was not being refreshed ... so which it was is unknown"; the Interpretation lists "no counted request reaching files that were still being served" first. Evidence: tabulate.out and reader_step_check.out give +1,793 between Malspark's 27 November reading and read 1 (3.6 to 4.6 days; roughly 390 to 500 a day as a mean, description only, fields and lag unknown), then exactly 0 for all five for 13 days, every 200 body byte-identical; S2 counts every GET or HEAD of every GGUF file, scanners included, after a widely repeated report. Measurements and wording can both be correct while a reader takes away "perhaps nobody fetched them again", which the evidence makes the least comfortable fit: it needs all five, in both groups, to go from hundreds of recorded requests to none at the same time. The record forbids a rate from Malspark's figures, rightly, but it may say plainly (as interpretation, post hoc) that the abrupt, simultaneous stop between two readings is easier to reconcile with serving or counting having stopped than with demand ending. Resolution: in In short and Interpretation, keep "unknown" but say the counts went from rising before 1 December (two readings by different readers) to no change from 1 December for all five at once, and that this pattern, read after the counts were seen, sits less easily with "still served, not fetched" than with the other two; label it post hoc with its comparison count, as the record does for the others. Do not adopt the disabled reading (L-0250 is unread).

2. **The investigation page still says the repositories stayed up.** investigations/software-updates.md, LH063 entry title: "How often five model files reported as malicious were fetched from Hugging Face while they stayed up", and "keeps ... when each stops being public". Evidence: closure.md ("it may not say the five stayed public or available"); LH063.md Limits, "A 200 is not 'served'". A reader of the investigation page would believe the files remained available and the study counts fetches. Resolution: retitle along the record's own question (what the counter recorded and whether any stopped answering the counter call), link the record not the brief, and add one line: counters unchanged at 14 reads, no repository stopped answering, whether any was disabled or served unknown.

3. **The answer's headline phrase can be read as "stayed online".** LH063.md Answer: "By the brief's rule, **no removal is observed in the window**". The next sentence qualifies it, but the bold phrase is what a skimming reader keeps, and the brief's "removal" meant stopping being public. Evidence: closure.md on `disabled`. Resolution: bold "none stopped answering the counter call" instead, keeping the brief's term in plain text.

None of the three changes a figure. The brief's question ("while ... stayed public") assumed a 200 meant public; the record has already repaired that in wording, and I do not think the brief needs an amendment beyond that, since its measures are reported as written.

### Readability

- "Beside earlier studies": "Here, Hugging Face's counter recorded no change" sits beside LH049's "none on each of 13 to 15 November", which invites reading both as zero fetches. Add "(not zero fetches; see Limits)".
- The In short's last sentence carries review status; the stage-1 reader found it the least useful line. A short clause would do.
- Front page: README.md at this commit has no "Current focus" section and nothing about LH063; fine for an unreleased record, but whoever releases it should check where it will appear.

### Combined disclosure

Clears. (Record, closure, investigation page and P-0076 taken together add nothing a reader could not already get from the public report the study follows; no scope review needed.)

### Next step

P-0076 (one read of `disabled`) is worth taking, adjusted, before release, because it is cheap, needs no new hazard (one boolean), and is the only available evidence that can split the explanations: `disabled: true` would make "files no longer served" the likely reading (though the documentation does not say a disabled repository's files are unserved and uncounted, so even that stays interpretation); `false` would leave "not fetched" and "counter not refreshed". Its limits, which P-0076 states, are that it gives the state at the read, not a date, and is post hoc. Two adjustments: (a) in the same run, re-read the benign instrument repository's counter (openai-community/gpt2, read 1 December in sources.md) to see whether Hugging Face's all-time field moves at all over two weeks, which tests a hub-wide refresh stall at no hazard; (b) fix in writing, before the read, how each outcome will change the record's In short. Waiting longer gains nothing, since nothing in the counter is changing; if the gate declines the read, the record should release with the explanation unknown and the resolutions above.


## Resolution, by the driving session

Research run 2026-12-14T151000Z-anthropic-research, 14 December 2026. Problem 1 accepted in part: a post hoc weighing is added to the In short and Interpretation (counts above Malspark's at the first read, then none moving for all five at once, sits less easily with "still served, not fetched"), labelled as a judgement with its comparison; the reviewer's per-day figure (about 390 to 500 a day) is not used, because the brief forbids working out a growth rate from Malspark's figures, whose field, time and means are unknown. Problem 2 accepted: the investigation page's entry is retitled, links the record and gives the closed collection's result as unreleased. Problem 3 accepted: the Answer's bold phrase now reads "None stopped answering the counter call". Readability: the In short's status clause is updated, not shortened; the LH049 "none" comparison and the README placement are left to the release round. Next step: P-0076 is left to the gate of the next sweep with the review's two additions written into it; LH063-publish waits for that decision. A fresh agent rechecks what this resolution and the evidence review wrote (row LH063-record-recheck).
