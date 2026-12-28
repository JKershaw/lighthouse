# R-0367: reader-and-inference review of "Do AI agents earn their keep?"

**In short.** The main finding holds: five published cases, all short of their stated costs. Three things a reader would take away need fixing before release, each in a sentence or two: the closest case is shown as two-thirds of the way there, although the same operator's other post values the tokens at about $50 at most; the summaries don't say that Lighthouse already knew of one paper reporting the opposite, and no piece says the rule that might exclude it was written with it in mind; and the summaries call all five costs the cost of running an agent, when one isn't. Disclosure clears. Resting the study is sound, but the known paper is worth reading before anything else on this thread.

## What a reader would believe, written before reading the record

Files read for this section: articles/what-ai-agents-earn.md, articles/short/what-ai-agents-earn.md, and the opening and Findings of README.md, which do not mention the piece yet.

**The finding, said back.** People have published a handful of accounts giving both an AI agent's costs and its earnings. Lighthouse looked, found five, and all five lost money, mostly by a lot. The nearest covered two-thirds of its costs, mostly in a token of doubtful value. So agents, as far as anyone has shown, do not yet earn their keep, and they run because a person or company pays.

**Observed.** Published claims, read on one day: costs, incomes, and who paid in 17 cases. Nobody audited the figures.

**Explained.** Agents run on their operators' money, so they last as long as somebody will pay. This is marked as Lighthouse's reading. Missing costs would only make the losses larger.

**What caused what.** Little is claimed. A reader may infer that agents stop when funding stops, and that an agent earning its costs would lose that limit and have to be turned off.

**Limits a reader would notice.** Five cases; two are the same experiment counted twice; self-reported and often second-hand; short runs; half the accounts unopened; one known paper that points the other way, left out and read only in summary; striking stories get published more. A reader would take "no agent pays its way" as unproven, but would probably leave thinking it likely.

## What the round establishes

Read for this stage: LH073's record, brief, checkpoint, ledgers and scripts; the investigation page; the checkpoint in programme.md; the thread in proposals.md; and the chart as rendered, in light and dark. No web page was opened, so the cases were checked against the ledger, not their sources. counts.py gives the retained output again. My own counts are in [article_reader_r0367.py](../studies/LH073/review/article_reader_r0367.py) and [its output](../studies/LH073/review/article_reader_r0367.txt).

The figures in both pieces and the chart match the ledger. "All five fell short" holds under each other coding choice the record tries. Could the measurements be right and the explanation wrong? For the shortfall, no: it is arithmetic on stated amounts, and the pieces say whose claims they are. For "who pays", the count shows who was paying during the account. That an agent lasts only as long as somebody pays is Lighthouse's reading, and the article labels it so. Two short experiments, funded by their operators from the start, supply eight of the 17 cases and can't test it.

## Material claim problems

**1. The closest case looks closer than the evidence allows.**

- Passages: articles/what-ai-agents-earn.md, "In another post, covering about three months, the same person puts the cash earned at zero", with the matching line in articles/short/what-ai-agents-earn.md and the chart's note; the chart fills this bar two-thirds.
- Evidence: data/ledger-a.csv, A01. The other post also values the token payouts, at about USD 0 to 50 over about three months, against about USD 205 over 30 days in the first. The posts are dated two days apart (30 May and 1 June). The record says they disagree and that it can't tell which is right. As written, a reader can reconcile them, no cash but $205 in tokens, and leave believing one agent got two-thirds of the way.
- Resolution, article: "In another post, dated two days earlier and covering about three months, the same person puts the cash earned at zero and the tokens at no more than about $50. The two don't agree, and we can't say which is right." Short form: "The same person's other post, on about three months, puts the cash earned at zero and the tokens at about $50 at most." Chart note, and the alt text to match: "The same person's other post, on about three months, says $0 in cash and about $50 at most in tokens."

**2. The known account that points the other way is missing from the summaries, and its exclusion looks more neutral than it was.**

- Passages: the `summary` of both pieces, which give unopened accounts as the reason for caution and don't mention the paper; and in the article, "by the rule we'd set, money from the platform isn't outside income".
- Evidence: LH073.md, "Known cases": the paper's abstract reports an agent that paid for its own running, and "That rule was written with this case in mind." The brief says the same. Someone who reads only the title and summary would think Lighthouse knows of no account the other way. Someone who reads the article would think a rule made without the case in view had ruled it out.
- Resolution, both summaries, one added sentence: "One paper we already knew of, and have read only in summary, reports an agent that did pay for its own running; it's outside the count." In the article: "by a rule we wrote with this case in mind, money from the platform isn't outside income". In the short form, after "We left it out of the count": "because we knew of it before we searched".

**3. One of the five costs isn't the cost of running an agent, and only the full article says so.**

- Passages: both summaries, "what an AI agent cost to run"; the short form, "Could an AI agent earn enough to pay for its own running" and then "accounts that give both sides of that sum".
- Evidence: ledger A11. The $693 is one item that isn't inference; inference, servers and people's time are not stated. That case shows a business that took less than it spent on one thing. It doesn't compare income with running costs. The article's body and chart say this; the short form never does.
- Resolution, both summaries: "what an AI agent, or a business it ran, cost". Short form, after "All five fell short.": "They don't count the same costs, and one gives only a cost that wasn't the AI."

## Readability

All optional.

1. After "14 of the 17 cases", add that eight of the 17 come from the two company experiments. By source it is eight of 11, so "mostly" stands.
2. After the reading that an agent lasts only as long as somebody pays, add: "We didn't look at what happened to any of them once the money ran out."
3. The colophon's "The ledger lists every page" could say that individuals' own posts appear there without their addresses.

## Next step

Rest the study, as the checkpoint chose. The article shouldn't wait for more collection.

I'd adjust one reason and one order. The checkpoint sets aside the 14 unopened results because they couldn't say how common any outcome is. But the question is whether any account covers its costs, and for that a single one matters. The better reason to leave them is that they would mostly yield more unchecked operators' claims, and that the public log keeps only their hosts and hashes, so reaching them probably means a new search and a new proposal.

The known paper should come first on this thread, ahead of the look at iLands from 18 February 2027. It is the only account known to point the other way and is a single read. It could show which costs the agent met and whether any of the money came from outside the platform. Because the rule was written around it, the result would be a description beside the five, not a sixth case. It needs its own safety check first, as proposals.md says. A host's figures for earned against bought tokens would show who funds agents there, but shares alone wouldn't show whether any one agent covers its costs. No date is known for such figures, so waiting for them is right.

## Combined disclosure

Clears. Read together, the pieces, chart, summaries, record and ledgers give totals, broad kinds of income and payers. They don't say how income was won or how a cost was cut, and no private person is named or linked. The changes proposed above add only what the public record already says.

## Resolution, by the driving session

28 December 2026. All three material problems are taken in the wording proposed or close to it, in both texts, the summaries, the chart's note and its alt text. The three readability points are taken in the full piece. The programme's reason for leaving the unopened results is corrected, and the known paper is put first on the thread in proposals.md. The list of files opened in stage 1 is the reviewer's own statement; its transcript was not inspected.
