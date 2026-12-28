title: Recheck of what R-0362 and R-0363 wrote into LH036 version 0.5
kind: review
date: 2026-12-28
reviewer: a fresh Claude Code subagent, Opus 5.6 (claude-opus-5-6) as its harness reports it, not independently checked; dispatched by the driving session. Model disclosure: the exploit and the post LH036 follows are Anthropic's, and this rechecker runs on an Anthropic model.
reviewed: the changes from 7b05013 to 54eb749 in studies/LH036/LH036.md (version 0.5) and investigations/model-found-bugs.md
verdict: cleared, with two small wording corrections made in place; nothing that must be fixed remains

**In short.** The text the two reviews wrote is supported by the files it cites, and all three must-fix points in R-0363 are met. I changed two wordings: one could have been read as speaking of Anthropic's model, and one on the investigation page said more about Ubuntu than the record does. This was one bounded reading of the changed text, not a new review.

## What I checked

- **CISA's "none".** Against the two retained pages: CERT/CC's wording of "none" is the same in versions 1.0.0 and 1.1.0, "private evidence of exploitation is attested but not shared" is only in 1.0.0, and the sentences on adequate searches, on not predicting and on EPSS are there. CISA's page speaks of its own customised tree, lists exploitation status among five values and doesn't define "none".
- **Anthropic's post.** The brief says no exploit code or link to code was found on 1 November. In the retained body of that day the post uses "our proof of concept", and a search of its links and code tags found nothing against the brief's statement.
- **"First statement" in the panel.** A phrase search for statements about exploitation, over the retained bodies of 1 November and 28 December apart from CISA's catalogue, found only the post's two uses of "proof of concept". The bodies of the reads between were not searched.
- **The jump.** The sizes, factors, count of 84 and November's single model version match r0363_step_context.out, and its script and v05_figures.py both replay to their committed outputs. FIRST's words and the caveat about an unlabelled retrain match LH064's record and its sources (S3). The text keeps this to November and labels it interpretation in the Answer.
- **Other restored qualifications.** The make-up of the 17 other flaws matches LH048. For SLES 15 SP4, SP5 and SP6, SUSE's retained page shows the LTSS entry Released, as the note on the 73 says of several products. The 24 October release date and the day counts agree with the rest of the record.
- **R-0363's must-fixes.** The comparison flaw's size is in both openings; the version label is in both openings, the Answer, Measure 1 (which points to the Answer) and Limits; and both openings say what CISA's entry leaves unstated and that no public exploit was looked for.
- **Agreement and balance.** The record and the page agree after the corrections below. I found no wording in the changed text easier or harder on Anthropic, or on the exploit's significance, than the sources allow.
- **Disclosure.** Under schedule/research-safety.md, the changed text raised no concern.

## What I changed

1. "The model's" version label is now "the scoring model's" in the record's In short and in two places on the investigation page. It followed a mention of Anthropic's post, or stood on a page about an AI model, and could be read as Anthropic's model.
2. The investigation page's longer passage said every affected Ubuntu release carried a fix. It now says Ubuntu's main kernel package did in every affected release, as the record and the page's opening say; one derivative kernel was still pending on 28 December.
3. One dated bullet at the end of the record's Corrections.

The "not yet reviewed" labels are left for the driving session.

## Not checked

No network request was made. CISA's guide, December's EPSS daily files and the unopened vendor pages remain unread, as the record says. Figures the two reviews did not touch were not recomputed beyond the replay of v05_figures.py.

## Spend

Unknown here: this subagent was not given a token count.
