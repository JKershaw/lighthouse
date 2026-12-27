# R-0356: reader-and-inference review of LH073, who pays to keep an AI agent running

kind: review
date: 2026-12-27
reviewer: a subagent in Claude Code, on Opus 5.6 as reported by its harness, dispatched by the driving session

## What a reader would believe, written before reading the record

**Principal finding.** A few people have published what their AI agents cost and what they earned. In every such account found, five of 17, the agents earned less than they cost, sometimes far less (USD 96 against USD 33,648). Separately, when stolen AI access was used, the victim was left with the bill. This doesn't show that agents can't pay their way.

**Observed.** What web pages said, found by twelve searches on one day. The costs and incomes are operators' claims, and the thefts are reported claims.

**Explained.** Nothing. No reason is given for the shortfalls. A reader may still leave thinking agents generally lose money, because "all five" is easier to remember than the caution after it.

**Caused.** The one causal idea is that theft moves the cost to a victim. Whether stolen use fed more theft is left open: no account says.

**Limits a reader would notice.**

- Five cases are few, come from four sources, and count one company twice.
- Only half of the agents' accounts kept by the searches were opened, so one that covers its costs may have been missed. The investigation page says this; the record's opening and answer do not.
- Some claims were read second or third hand, and two experiments lasted 12 days or less. The same applies.
- Victims "bore the cost, or stood to" in the record becomes simply "leave a victim with the cost" in the summaries.
- "A11", "L5a", "L5b" and "None is covered" are unclear without the rest of the record.

## What the round establishes

Second stage, written on 27 December 2026 after reading the record, brief, checkpoint, ledgers, scripts, evidence review's calculation, investigation page and the programme checkpoint. No web page was opened, so the codes were not checked against their sources.

The counts hold. In the pages read, five units from four origins state a cost and an outside income for the same agent or group and period, and none covers its cost. That survives every alternative coding the record tries. Arm B has seven reported cases of stolen AI access being used, each naming a victim. The text claims no rate, comparison or cause, and the caution about what gets published is repeated wherever the result is.

The measurements could be right while a reader takes two wrong things from them: that nothing Lighthouse knew of pointed the other way, and that reports of stolen use were looked at for further attacks and found silent. In both, what the study kept out is doing some of the work.

## Material claim problems

**1. The excluded cases that bear on each answer are missing where the answers are given.**

*Arm B.*

- Passages: LH073.md, In short, "none says whether the stolen use fed further attacks"; programme.md, LH073 entry, "none says whether the use fed further attacks"; investigation page, question 11, "none says whether the use fed more attacks".
- Evidence: one search, B6, asked about further attacks. Of its ten results, four were left out as relays of Amazon's report, which does speak to this; one was opened and hit a 429; three were never opened; two were repeats, one of them of a page that was read ([output](../studies/LH073/review/reader_exclusions.txt), from data/screened.csv and data/fetchlog.csv). So the only page read from B6 was one that B4 also returned. The record says the silence is "partly built in", but only under Known cases, and doesn't say what happened to B6. The bullet on the investigation page does mention the three known reports.
- Resolution: in all three summaries, replace the clause with "none says whether the stolen use fed further attacks, though three reports we already knew of, kept outside the count, do speak to that". In the record's Known cases, after "partly built in", add: "The one search that asked about further attacks, B6, gave us only one page we could read, which another search had also found: four of its ten results were left out as relays of Amazon's report, one hit a wall, three were never opened and one was a repeat of the walled page."

*Arm A.*

- Passages: LH073.md, Answer, "None is covered"; Known cases, which names the known reports that bear on arm B and none that bears on arm A; investigation page, bullet, "one that covers its costs may be among the rest".
- Evidence: brief.md, What the writer already knows, lists a paper, read only as an abstract, that "reports an agent that paid for its own running", where the platform that charged it had also posted the bounty. It is row K05 of data/known.csv, "not read". It may well fail the outside income rule, but a reader told that all five fall short should know that the nearest contrary report was set aside beforehand and not read.
- Resolution: in the record's Known cases add: "One known paper bears on arm A. Its abstract, all we've read, reports an agent that paid for its own running. The platform that charged it had also posted the bounty, and under the brief's rule platform money isn't outside income. We haven't read the paper, so we can't say whether it would count as covered." In the investigation bullet, after "may be among the rest", add: "One paper we already knew of, read only as an abstract and kept outside the count, reports an agent that paid for its own running, though the platform that charged it had also posted the bounty."

**2. The summaries say victims ended up with the cost; the record says nobody knows who finally paid.**

- Passages: programme.md, "leave a victim with the cost"; investigation page, question 11, "leave a victim with the cost", and the bullet, "put the cost on a victim".
- Evidence: LH073.md, arm B, "'Bore' is who was first billed or named as harmed. No page says who finally paid." In data/ledger-b.csv, B04 is an estimate of a potential cost, B07 states no amount, and B03 doesn't say whether a provider absorbed any.
- Resolution: in each, "name a victim as billed, exposed to the cost or harmed, and none says who finally paid". In the record's In short, replace "a victim, not the thief, bore the cost or stood to" with "a victim was billed, or named as exposed to the cost or harmed; none says who finally paid".

## Readability

Optional.

1. The 17 cases and the five came from arm A's six searches and 14 page requests, not from all twelve and 28, as the investigation bullet ("Twelve fixed searches and 28 page requests on one day found 17 cases") and the programme entry ("found by twelve fixed searches") say. "Six searches and 14 page requests found 17 cases, from 11 sources" is exact, and also shows that the 17 aren't separate.
2. The bullet's one example, USD 96 against USD 33,648, is the widest gap in money. Adding the one that came closest by share, about USD 205 against USD 303, would show the range.
3. In the record's Answer, "None is covered" could be "In none does the income cover the stated costs", and "A11" could be "one of the five (A11)".

## Next step

Rest the study, as the checkpoint proposes. Opening more of the same search results couldn't say how common any outcome is, and the next ranked question has a date.

Two changes to the checkpoint's reasoning. It says reading the originals would firm up figures "without changing the answer". That can't be known: the originals behind arm B's relays might speak to further attacks, and A11's page links results that might be a checkable record. "Might not change the answer" is accurate. And the cheapest informative step isn't listed. The brief allowed six requests for known cases and none was used; the paper in problem 1 is the nearest thing to a contrary case. Leave reading it in full as a small proposal, with its own safety check first, to be taken up when the thread is next looked at on 18 February 2027. It needn't delay release. A reopening condition for arm B is also missing: a provider's or victim's own evidence of what stolen use was spent on.

## Combined disclosure

This version clears the check, with the wording proposed above included. No scope review is needed.

## Resolution, by the driving session

Both material problems were resolved in version 0.3 and the summaries, with the wording proposed or close to it. The record adds that the rule on platform money was written with the known paper in mind. The three readability points and the changes to the checkpoint were taken; the paper is a lead in proposals.md, not a new row. The driving session checked the commands in the reviewer's transcript: stage 1 opened only the passages named. The reviewer inherited the repository's standing instructions, not the working conversation.
