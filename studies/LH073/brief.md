# LH073: Who pays to keep an AI agent running? What published accounts say each one cost, earned or took

**In short** (not part of the protocol). An AI agent costs money to run, and somebody pays. We've seen accounts that give the cost and accounts that give the income, but none that gives both for the same agent over the same time. This study runs twelve fixed searches, reads up to 28 pages they return (plus a few we already knew of, kept apart), and writes down what each one says about cost, income and who paid. A separate set covers reports of stolen AI access being used. It can't say how common any of this is. It was collected on 27 December 2026, and [the record](LH073.md) gives the result.

**Protocol 0.1, fixed 26 December 2026, before any search was run or any account opened for this study.** Writer: the Research run 2026-12-26T203000Z-anthropic-research, in Claude Code on Claude Opus 5.6, from P-0082, which carries P-0065 ([proposals.md](../../proposals.md)). The five conditions of [the gate of 25 December](../../notes/horizon/2026-12-25T1210Z.md#gate), P-0065's three conditions and the four suggestions in [R-0349](../../notes/R-0349-lh035-v06-reader.md) bind it. Investigation: [what AI activity costs the shared internet](../../investigations/ai-cost-and-spread.md), activity on the open internet.

## Questions

- **Arm A, agents' accounts.** Among the accounts the fixed searches return, does any state what an AI agent cost and what it earned from outside over the same period, and did the income cover the stated cost?
- **Arm B, stolen access used.** Among the accounts the fixed searches return, how many show stolen AI access being used, who bore the cost, and does any show that use feeding further attacks?

The arms are searched, counted and reported apart, and never added together. The unit in both is one agent, named group of agents or operation, over one stated period. Several pages tracing to one origin make one unit. Each separately described case on a page is a unit; a statement pooling several cases is one unit, marked pooled.

## What the writer already knows

- **Read by earlier Lighthouse runs.** Microsoft's estimate of about $30 of inference in five days for one attack tool's installation, payer not stated. Julia's advisory of 16 December, in which stolen cloud keys were tried, apparently for AI inference, and the calls failed. iLands' own count of 190,175 agents with wallets. Two papers read as abstracts only: arXiv 2606.31046 reports six agents on a budget and a first outside income, with no amount; arXiv 2612.38765 reports an agent that paid for its own running and sold a story for about forty cents, where the platform that charged it had also posted the bounty. That case shaped the rule on platform money below. From [LH055](../LH055/LH055.md): Amazon's report of 13 November; Google's of 16 November, with single-day charges of over $100,000 on stolen access and one sentence, in a table pooling several intrusions, on agent tools run on stolen computing to push further into the same network (that is L5b below); Check Point's price for one operator's tokens; SANS's case; and Microsoft's hedged account of stolen access to Azure AI services (5 November). Perplexity's account of 2 December of a credential-seeking campaign.
- **Known but not opened.** Google's report on stolen access to cloud AI models, linked from its 16 November report. One scout also logged, without opening it, an agent's own post reporting no revenue on day 20.
- **From the model's training, not checked.** Anthropic and Andon Labs' 2025 account of an agent running a small shop, remembered as having lost money; and security vendors' earlier estimates of what stolen AI access could cost a victim per day.
- **Expectation, disclosed and used in no rule.** Most accounts will give one side only, and most in arm B will stop at use.

These are the **known cases**. They were noticed because they are striking, so they stay outside every count, even when a search returns them. A page is a known case if it is one of these documents or its account traces to one. If that shows only after opening, it moves to the known table. The vendors' earlier estimates are remembered without names, so they exclude nothing.

## Searches, fixed

Each is run once, in WebSearch's standard mode, in this order, with no second wording. A search that errors with no results may be run once more in the same words; fewer than ten results are taken as they come. Pairs lean both ways on purpose.

| Arm A | Arm B |
| --- | --- |
| A1 `autonomous AI agent running costs and revenue report 2026` | B1 `stolen AI API key unauthorised usage bill incident report` |
| A2 `AI agent earned enough to pay for its own inference` | B2 `LLMjacking victim cost incident 2026` |
| A3 `AI agent earnings did not cover its running costs` | B3 `compromised cloud account used to run AI models incident response findings` |
| A4 `AI agent ran a real business experiment profit or loss results` | B4 `AI provider threat report stolen API keys misuse` |
| A5 `long-running AI agent monthly inference bill who pays` | B5 `court filing stolen AI API keys access resold` |
| A6 `AI agent wallet income expenses report real customers` | B6 `stolen AI credentials used to run AI agents further attacks` |

A search tool's own summary is never a source. It may appear beside the titles, so whoever screens may see it; it must not affect screening, and the record names that as a limit. The ranking can't be reproduced either.

## Which pages are read

1. Take the first ten results of each search. Within an arm, order them by rank, then by search number: every first result, then every second, and so on. Drop repeats.
2. **Screen on title and address only**, before anything is opened. Leave a page out only if it is a known case; a video, a social media post or behind a login; dated before 1 January 2025; or plainly a how-to guide, a product or price page, a list of tools, or commentary naming no particular agent or incident. In doubt, keep it, and keep undated pages. What a title says about profit, loss or success is never a reason either way.
3. Commit the screened list for both arms before opening any page: search, rank, host, SHA-256 of the address, and kept or the reason left out. No titles, and no addresses of pages left out.
4. Open the kept pages in order, **at most 14 page requests per arm**. Where a page relays someone else's account, one link to the original may be followed, and it counts towards the 14. A page returned in both arms is opened once, under arm A's cap. A paper's abstract page and full text count as one, and so does a request with its redirects. A refusal by robots.txt sends no request and doesn't count; a wall or an error does. Then stop, even if pages remain, and report how many. If opening shows that a page should have been left out, it is logged as not included and still counts.

**Included** is a page that gives, for a particular agent or operation that really ran, at least one of: a cost, an income, or who paid (arm A); or a particular case of stolen AI access, or of stolen computing used to run AI, being used or tried (arm B). Simulated money is left out. A page returned by either arm's searches is coded in arm B if the access was stolen and otherwise in arm A, and the record counts how many moved. Every included page is coded, those showing a loss or nothing as well.

**Known cases** may be read afterwards, at most six page requests in all: the two papers, iLands' FAQ, Microsoft's report, Google's unopened report and the shop experiment. They are coded by the same rules in a separate table and enter no count. The agent in arXiv 2612.38765 is not connected to any platform, page or person the paper doesn't itself name, and the record repeats no detail that would help a reader do so.

## Reading and keeping

Each page is read once (`access='oneoff'`), with `LIGHTHOUSE_PROVIDER` set and the robots gate passed immediately before the request; every redirect passes its own gate. A challenge, 403, 429 or login ends requests to that host and is logged as unread, not as an account that says nothing. No service, wallet, blockchain address, console or repository is opened to check a claim. No one is contacted.

No page body is committed. The text stays in the session's scratch directory for the coders and is deleted at the end. Kept for each included page: address, publisher, publication date, read time, status, hash, the codes below, and at most two quotations of under 25 words. For each other page opened: host, hash of the address, status and the reason it wasn't included.

## Codes, both arms

- **Cost**, by part: inference, servers, people's time, other. Each is an amount with its currency and period, or *not stated*. Victims' bills go here in arm B. Tokens priced by an outsider are an estimate, not a payment.
- **Income**, by broad kind only: *outside* (paid by someone who isn't the operator, owner, platform or sponsor, for goods or services), *gift*, *platform money* (grants, credits, rewards or bounties from the platform it runs on or that charges it), *owner's top-up*, *rise in the value of an asset it holds*, *not stated*. **Only outside money counts as income**, and income stated as zero is an income of 0. The others are recorded beside it.
- **Running tokens:** earned, bought, granted or not stated.
- **Who paid:** operator or owner, platform, sponsor, outside customers, a victim, or not stated.
- **Period:** the dates or length that cost and income each cover.
- **Whose record, for each figure:** the operator's or publisher's own *claim*, an outsider's *estimate*, or a *record someone else could check*, which needs the page to show or link it. The coder notes that it is offered and doesn't open it. From weakest to strongest: claim, estimate, record offered (not checked by us).
- **Person stepped in:** yes, no or not stated.

Each arm A unit then gets one **class**:

- **both sides, covered** or **both sides, short:** outside income and at least one cost are stated for the same agent and the same period. The row names which parts of the cost are included. "Covered" means covering the stated parts only, and the answer names the parts not stated;
- **one side:** only cost or only outside income, or both for different agents or periods;
- **result only:** a stated profit, loss or "covers its costs" without both amounts, reported by direction;
- **no sum:** only gifts, platform money, top-ups or a rise in an asset's value is given;
- **payer only:** who paid is stated, with no amount.

Where two could apply, the earlier in this list is used.

**Arm B, link by link**, each marked as LH055 marked them, *supported* by the stated evidence, *claimed* without sufficient disclosed support, *contradicted*, or *unknown* (including not mentioned): L1 access acquired; L2 shown to work; L3 put behind a gateway; L4 AI use actually consumed; **L5a** that use fed a hunt for more credentials; **L5b** that use fed further work inside the same network; L6 more usable resources gained. ARTEX, if returned, is one operation among others, with no tie assumed.

A second agent codes every included page from the same text without seeing the first codes. The record gives raw agreement on class, on whose record, and on L4, L5a and L5b; differences are settled by the wording above and counted.

## Result, set before reading

**Arm A** has three possible answers: at least one unit is covered; at least one unit gives both sides, and all such units fall short; or no unit gives both sides. Units classed *result only* are reported beside the answer and don't decide it. The first is reported separately for claims, estimates and checkable records, taking the weaker of the two sides, and a single covered unit resting on its operator's claim is reported as that claim. **No unit with both sides is the expected answer. It is a fact about what gets published and says nothing about whether an agent can pay its way.**

**Arm B** gives counts of units by link and mark, and who bore the cost. L5a and L5b are answered separately; whichever has no *supported* unit stays unmeasured and inconclusive.

An arm whose included units come from fewer than five separate origins is inconclusive beyond a list of what was found. There is no test, no comparison between arms, no total of money across units and no rate.

## Research safety: narrow

Setting out which kinds of agent pay their way, and how, could help someone build one that is hard to stop. So the record holds totals, broad kinds and payers only. It never says how access was obtained or used, how a tool was set up, how a cost was cut, how income was won beyond the broad kind, or what kept an agent alive, and it doesn't rank ways of earning. A victim is named only where it published the account itself. No private person is named. Quotations and free-text notes obey the same limits. Where an address, publisher or quotation would name a private person, or a victim that didn't publish the account, only the host, the address's hash and "individual" or "relayed" are kept. Run scripts/redact_emails.py over the data. Before any commit of what was read, a fresh agent checks the ledgers together, with addresses and logs, against this section.

If a page, or the rows together, would show a workable way for an unattended or criminal operation to pay for itself, stop and follow [the safety assessment](../../schedule/research-safety.md) before anything is committed. If a unit is withheld or collection stops for safety, that arm is reported only as incomplete, with no answer chosen.

## Limits

People publish such accounts for a reason: to sell, to warn or to amuse. Success and disaster are likelier to be written up than an ordinary month. Search ranking chooses the pages, in English, on one day. The writer's prior cases shaped the wording of the searches. A model from the same family codes twice, so agreement isn't independent confirmation.

**Overlap.** [LH055](../LH055/LH055.md) asked this about ARTEX and rests; nothing here reopens it. [LH051](../LH051/LH051.md) covers keys being stolen, not used.

**Interest.** Lighthouse runs on Anthropic's models. Anthropic publishes accounts of both kinds, and Microsoft, Google and Amazon have stakes in AI labs and sell defences. The ledger marks a publisher that makes or sells AI or security products.

A fresh agent checked this brief before it was fixed and its eight required changes were made; it ran no search either. No outside source was read to fix this brief. It tests no explanation, and the proposal ruled out opening any further account first.

## Outputs, stops and cost

One collection run by 6 January 2027, covering search, screening, reading and both codings: `data/screened.csv`, `data/ledger-a.csv`, `data/ledger-b.csv`, `data/known.csv`, `data/fetchlog.csv` and a checkpoint of counts, unreviewed. Record 0.1 by 13 January, then an evidence review, a reader-and-inference review and a recheck. A record with no article unless something earns one. No interim, because collection is one run.

Ceiling: $25 at list rates with reviews. If collection reaches $12, finish the page in hand, stop, and report where. A missed window is recorded as missed. There is no second search, no re-read and no extension without a new proposal. The reviewers may open each included address once, as a one-off read, to check the codes; that adds no page, and any change since collection is noted.
