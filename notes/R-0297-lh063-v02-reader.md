title: Reader-and-inference review of LH063 record 0.2
kind: review
date: 2026-12-15
reviewer: a Claude Code review subagent, Opus 5.5 (claude-opus-5-5), as reported by its harness
version reviewed: studies/LH063/LH063.md 0.2 at commit eb41286
files read for this stage: studies/LH063/LH063.md; README.md, its section headings only, to look for "Current focus". README.md has no section of that name, so none was read.

## What a reader would believe, written before reading the record

Principal finding, as a careful reader would say it back: Hugging Face's download counts for five models Malspark called malicious did not change at all over fourteen daily reads in early December, and a later check found all five marked disabled, so they were probably no longer being served, though nobody can say when they were disabled.

Observed: the counter call answered for all five every day (bar one rate limit); both counts stayed fixed, already higher than Malspark's 27 November figures; on 15 December all five reported `disabled` true while a well known benign model's counter had risen by millions.

Explained: the flat counters are read as most likely "taken down", less likely "available but unwanted", with a site-wide counter freeze ruled out by the benign model.

Caused what: a reader would likely take it that Hugging Face disabled the models, probably in response to Malspark, and that disabling stopped downloads and so froze the counts. The record says neither cause nor date, but the sequence invites it.

Limits a reader would notice: "disabled" is undocumented; the check came once, after the flat counts were seen; the disabling date is unknown; a download is a file request, not a person or victim; five repositories, one report; no ordinary repository was read daily alongside them; nothing is claimed about harm.

## Stage 2: the study behind the record

Files read for this stage: studies/LH063/ (LH063.md, brief.md with amendment 1, sources.md, closure.md, data/, scripts/ by name and hash only through the earlier reviews' checks, tables/tabulate.out, review/), investigations/software-updates.md (the LH063 entry), and programme.md (no line mentions LH063 or P-0076). No network request. The reviewer's one calculation is studies/LH063/review/reader_v02_window.py, output in reader_v02_window.out.

### What the round establishes

The measurements hold as stated. Across 14 daily reads every repository answered 200 to the counter call (bar three 429s on 8 December) and both fields stayed at R1 2,236, R2 1,257, R3 389, R4 191, R5 148 (tables/tabulate.out; review/check_series.out). At one read on 15 December all five returned `disabled` true with HTTP 200, and gpt2's all-time counter was 14,469,258 above its 1 December value (data/disabled-2026-12-15T141200Z/disabled.json). The amendment was committed before the read, and the record applies its fixed readings as written. The stage 1 reader's main belief, that the counts froze and the five were probably no longer served, matches the record's own lean. Two beliefs go further than the record: that Hugging Face disabled them because of Malspark's report, and that the disabling caused the freeze. The record claims neither a cause nor a date (Limits, last bullet), but the In short sets the disabled read directly after the flat counters with nothing between them, so a reader joins the two.

### Material claim problems

1. **The counter's silence may carry no information about serving, and the record says this cannot be checked from outside when partly it can.**
   - Passage (LH063.md, In short): "a counter excluded for these repositories alone could not be seen from outside". The same claim is in the Interpretation ("an exclusion for a disabled or flagged repository alone could not be seen from outside") and in Next ("No brief, amendment or issue now tests 'no longer served' against 'not refreshed for these five'; what could is a documented statement from Hugging Face"). The investigation entry repeats it.
   - Evidence: in every 200 answer the 30-day field equals the all-time field, 4,221 for the five together at read 1 and read 14 (review/reader_v02_window.out). Suppose the fields are still being recomputed for these five and no request has been counted since read 1. Assuming a rolling window, which the documentation does not state, the five's 30-day sum should then fall to at most 2,719 from about 27 December, because Malspark's 1,502 of 26 November rolls out of the window. It should reach 0 from about 31 December 14:14 UTC, plus the unknown lag. If the fields are frozen for disabled repositories, the sum stays at 4,221.
   - Why it matters: if the fields are frozen, the flat series says nothing about whether files were fetched or served. "No longer served" would then rest on the `disabled` flag alone, whose meaning for serving is undocumented. The measurements could be right while the counter-based weighing in the Interpretation is wrong.
   - Proposed resolution: change "could not be seen from outside" to "could not be seen from these reads". In the Interpretation, say that the weighing of the flat counters assumes the fields are still recomputed for these five, and that a later read of the 30-day field could test that assumption. Correct the Next accordingly (below). No figure changes.
2. **The reader's causal chain.**
   - Passage (LH063.md, In short): "Hugging Face reported all five as disabled at that read".
   - Evidence: the read gives no date or reason (disabled.json has a state only). The record disclaims cause and date in Limits and in the Interpretation, but not in the In short.
   - Proposed resolution: add to the In short a clause that why and when Hugging Face disabled them is not known. This is minor but cheap.

No other material problem. The proxy issue in the brief's title, where "public" means only that the call answered 200, is resolved in the record's wording. No share is read as a rate, and no count is read as people.

### Readability

- The Interpretation files "counter excluded for these five" under "not refreshed". A reader takes "not refreshed" to mean lag. Naming exclusion as its own possibility would be clearer.
- The In short is about 330 words and carries review status. That status could move to the header, which already records it.

### Next step

Release on schedule (LH063-publish, 30 December) once problem 1's wording is fixed and rechecked. Release need not wait.

Separately, put a proposal in proposals.md for one further read, on or after about 7 January 2027 to allow for the lag. It would read the five's two counter fields plus gpt2's, with readings fixed beforehand: a five-sum 30-day value at or near 0 means the fields are live and nothing was counted, and a value still at 4,221 means the fields are frozen for these five.
- What it can tell apart: "not refreshed for these five" from "live, nothing counted". That decides whether the 1 to 14 December series is evidence about requests at all. It cannot date the disabling or show whether files are served.
- Cost and limits: the evidence is public and cheap (7 GETs, numbers only). The brief requires a keeper line for any extension, and amendment 1 closed the counter series, so this read needs a keeper decision and its own amendment, labelled post hoc. If the five answer 401 by then, that is itself an observation and the test is lost.
- Other options: a published Hugging Face statement on what disabling does remains the only route to the serving question. The optional Malspark re-read adds little.

### Disclosure

The version clears the combined disclosure check (schedule/research-safety.md as applied by the record's own safeguards: names hashed, no mechanism beyond headline level, no body kept). No scope review is needed.

## Resolution, by the driving session

Research run 2026-12-15T151000Z-anthropic-research, 15 December 2026. Both material problems are accepted and resolved in place in studies/LH063/LH063.md, each listed under its Corrections; no figure changed.

1. Accepted. "Could not be seen from outside" is replaced in the In short by a statement that the weighing assumes the five's fields were still recomputed, which these reads cannot show, and that a later read of the 30-day field could test it; in the Interpretation, "from outside" becomes "from these reads", and a passage adds that a frozen field would leave "no longer served" resting on the `disabled` flag alone, with the review's window calculation cited (rolling window flagged as an assumption). The Next names the later read as proposals.md P-0078, waiting for the keeper, because the brief allows no counter read after its stop without a keeper line. The investigation entry matches.
2. Accepted. The In short now says nothing read says when or why any of the five was disabled.

Next step: followed. Release proceeds after the recheck (LH063-publish, by 30 December); the later read is proposed, not scheduled. Stage 1 isolation: the driving session checked the reviewer's transcript. Before writing its stage 1 assessment it opened studies/LH063/LH063.md and searched README.md's headings, and AGENTS.md was in its context (the harness loads it); no other study, investigation or note file was opened before the assessment was written. Inherited context: AGENTS.md only; no material deviation.
