---
title: Reader-and-inference review of LH036 version 0.5
kind: review
date: 2026-12-28
reviewer: Claude Opus 5.6 (claude-opus-5-6), subagent
reviewed: LH036 version 0.5
---

## What a reader would believe, written before reading the record

**Principal finding.** Two months after Anthropic said its model wrote a working exploit for a serious Linux flaw, there is no public sign of attacks. In late December CISA assessed it as not known to be exploited, though automatable and total in impact. A forecasting score nevertheless rates exploitation very likely, about 85 per cent. Most fixes seen arrived by late November; SUSE looks least complete.

**Observed.** CISA's three values and their dates; its catalogue without the flaw; the score's jump on 21 November and its plateau; fixes on distributors' pages.

**Explained.** Very little. "None" is explained through CERT/CC's definition, so I would take it that CISA found neither attacks nor a public exploit, and that Anthropic's exploit is therefore not public. The score's jump is expressly unexplained.

**Caused.** Nothing is claimed. The text denies a known tie between the jump and Anthropic's post, or between the two kernel flaws' moves. The title, "When a model finds the bug", would still lead me to believe the model found this flaw, where the opening says only that it wrote an exploit.

**Limits noticed.** The record is interim and unreviewed. CISA's own guide was unread, and what CISA looked at is unstated. "None" is neither a forecast nor proof of no exploitation. SUSE's 45 of 122 counts tracker entries, not systems. Fix dates are partly missing. One flaw, one comparison chosen after it was seen. Lighthouse runs on Anthropic's models: the investigation page says so, the record's opening doesn't. The front page's opening and Findings don't mention this work.

---

# Second stage, after reading the record

Read: LH036.md 0.5 except its Corrections; brief.md with its amendments; the checkpoints of 17 to 28 December, in large part; data/tables.json and the SSVC read of 28 December; analysis/v05_figures.out; and the investigation page. The replay of v05_figures.py matches the committed output. Beyond the list, I read parts of LH064's record and its sources, because the opening rests on its count. LH036's Limits mentions what its earlier reviews found; I read that line, not the notes. Reviewer and writer both run on Anthropic models, and the exploit and post are Anthropic's.

**Disclosure check.** The text, the linked material I read (not every linked record) and the new data files clear the combined check in schedule/research-safety.md: public tracker states, scores and definitions, with no working detail added. A pattern search found no email address in the new bodies.

## What the round establishes

By 28 December, CISA had put one assessment on the CVE record, its catalogue as read did not list the flaw, the EPSS forecast had stayed above 81 per cent since 21 November, and few tracked fix states had moved since late November. The measurements hold up. None says whether the flaw has been exploited or why the score jumped.

They could be right while a reader's explanation is wrong in three places. The first makes the jump look more ordinary than it was, which is easier on the exploit's significance; the third can make CISA's value sound more reassuring than it is. I found no wording that presses the other way.

## Material claim problems

**1. The jump is set among 84 "doubled or halved" flaws without its size.**
- Passage: studies/LH036/LH036.md, In short: "84 flaws across the whole system doubled or halved that day, a kernel flaw found by a person among them."
- Evidence: this flaw rose by a factor of 105.7 (81.35 points); the person-found one by about 2 (0.30 points). Under LH064's large-step rule this flaw is one of 34 that day and the other isn't one. The Answer says the rule counts the two alike; the opening doesn't, so a reader takes the jump as one of 84 similar moves. ([Calculation](../studies/LH036/review/r0363_step_context.py), [output](../studies/LH036/review/r0363_step_context.out).)
- Resolution: "84 flaws across the whole system doubled or halved that day. A kernel flaw found by a person was among them, but it only went from 0.29 to 0.59 per cent; the count says nothing about why either moved." In the investigation page's In short, give the same two figures where it says the comparison flaw "doubled the same day".

**2. The record leaves open a question Lighthouse has already partly answered.**
- Passages: LH036.md, Measure 1: "whether the model or its inputs changed on 21 November is not readable from it. Not read: FIRST's model change notes or any other EPSS page outside the panel"; Limits: "FIRST's notes on model changes were not read."
- Evidence: LH064 read FIRST's pages on 1 December (sources.md, S2 to S4). They list no model version after 15 June 2026 and say daily scores change "because the inputs change". All 30 November files, those of 20 and 21 November included, carry the same version, v2026.06.15. LH064 adds that an unlabelled retrain couldn't be seen. A new labelled model is therefore not the explanation, and changed inputs are the documented one; which input is unknown.
- Resolution: say this in both places, citing LH064, with its caveat. In both In shorts, after "why it jumped" or its equivalent, add: "the published model version didn't change that day, which points to the model's inputs, but not to which one". Label it interpretation in the Answer. Whether December's files carry the same version is not checked, so don't extend it to the December falls.

**3. "No public proof of concept" stands beside Anthropic's exploit with nothing to reconcile them.**
- Passages: LH036.md, In short, and investigations/model-found-bugs.md, In short: "defines 'none' as no evidence of active exploitation and no public proof of concept".
- Evidence: from the openings I concluded that CISA had looked and found Anthropic's exploit was not public. The Answer supports less: the entry doesn't say what CISA looked at, which definition it used is unstated, the post describes a proof of concept but held no code when read on 1 November, and Lighthouse has not looked for one elsewhere. Those limits are missing from both openings.
- Resolution: in both, after the sentence on CISA's own version, add: "CISA's entry doesn't say what it looked at. Anthropic's post describes its exploit but, when we read it on 1 November, gave no code; we haven't looked for a public one elsewhere, so we can't say whether one exists."

## Readability

Optional:
1. In the record's opening, say what the score forecasts: the chance of exploitation in the next 30 days.
2. In the investigation page's In short, "Every affected Ubuntu release" should be "Ubuntu's main kernel package in every affected release", as in the record; one derivative kernel was still pending on 28 December.
3. Add the Anthropic-model disclosure to the record's opening; it is now only in the header and Limits.

## Next step

Finish the scheduled reads to 11 January and write version 1.0. They are cheap, already fixed, and can show a listing, a changed CISA value or a late fix. They can't separate the explanations for the jump, or tell "no exploitation" from "none reported", because no panel source gives EPSS's inputs or CISA's evidence. More reads of the same panel after the stop would not help with either. A CISA listing dated in January would also get little or no follow-up before the stop, which 1.0 should say.

Two small reads would add more, both before 1.0:
- CISA's own SSVC guide, for what its "none" means. This is the better one: the new finding rests on a definition borrowed from CERT/CC.
- The model version in the headers of EPSS's December daily files, to see whether the three falls came with a labelled model change.

Neither would name the input that moved the score. If FIRST publishes no per-flaw inputs, 1.0 should call that unanswerable from public records rather than open. Any search for public exploit material would need its own safety assessment first, and I don't recommend one. P-0064 tests how unusual 21 November was, not why this score moved, so it need not hold up 1.0.

## Resolution, by the driving session

All three material problems were accepted and resolved as proposed, on 28 December 2026: the comparison flaw's size is in both openings; the model version label and FIRST's account, from LH064, are in the record's Answer, Measure 1 and Limits and on the investigation page, labelled as interpretation and kept to November; and both openings now say that CISA's entry gives no basis, that the post gave no code when read on 1 November and that no public exploit was looked for. The three readability suggestions were taken. The two reads proposed before version 1.0 are in the record's Next. The driving session gave stage 1 a copy of the record's opening alone, and stage 2 to the same agent only after stage 1's note was returned.
