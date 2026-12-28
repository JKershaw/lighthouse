title: Evidence review of the draft article "Do AI agents earn their keep?" and its short form
kind: review
date: 2026-12-28
reviewer: a fresh Claude Code review subagent, Opus 5.6 (claude-opus-5-6) as its harness reports it, not independently checked; dispatched by the driving session of the Research run of 28 December 2026. Model disclosure: the agents in three of the five cases ran on Anthropic's models, and so does this reviewer.
reviewed: articles/what-ai-agents-earn.md, articles/short/what-ai-agents-earn.md and articles/what-ai-agents-earn.svg, as uncommitted drafts, against LH073 version 0.3
verdict: not yet cleared; five wordings must be fixed, and no figure needs to change

**In short.** Every number in the article, the short form and the chart matches the study's ledger, and those that come from the three linked news pages match those pages too. Five sentences say something the evidence doesn't. The most visible is in the summary, which gives a range that leaves out the two cases that earned nothing. The others concern who keeps the agents going, why one paper was left out, what the stolen-access search looked for, and a caveat missing from the short form. The article adds no operational detail and names no private person.

## Must be fixed

1. **The range in the article's summary.** Passage: "in all five the income fell short of the stated costs, from about $205 against $303 to $96 against $33,648".
   - Evidence: "from ... to" presents $96 against $33,648 as the far end. Two of the five earned nothing (A13, 0 against USD 6,714; A16, EUR 0 against about USD 5).
   - Proposed: "in all five the income fell short of the stated costs. The closest earned about $205 against $303, mostly in a crypto token at the operator's own valuation, and two earned nothing."
2. **Who keeps the agents going, in both texts.** Article: "That's the plainest thing these accounts show: in them, an agent keeps going because somebody chooses to keep paying." Short form: "So in these accounts an agent keeps going because somebody chooses to keep paying for it, usually the person or company running it."
   - Evidence: the ledger records who paid, not why an agent went on running or whether anyone chose to continue. The operator pays in 14 of 17 cases. In A02 only a customer is named, and A03 and A04 don't say. In A01 and A16, two of the five, the operator's paying is "implied, not stated outright". The two company experiments ran for a set or short time and give no evidence of anyone keeping on paying.
   - Proposed for the article: replace "That's so in 14 of the 17 cases, sometimes with other money alongside." with "That's so in 14 of the 17 cases, though in a few it's only implied, or there's other money alongside." Then: "So in most of these accounts, the agent runs on its operator's money. We read that as the agent lasting only as long as somebody is willing to pay, though the accounts don't put it that way."
   - Proposed for the short form: "In most of the accounts we read, the person or company running the agent was paying for it."
3. **Why the known paper was left out.** Passage: "We kept it out of the count because we knew of it before we searched, and because the platform that charged the agent had also posted the paid work."
   - Evidence: the brief gives one reason. It is a known case, and those "stay outside every count". The platform's money is a separate rule about what counts as outside income, and it would bear on how the paper was classed, not on whether it was counted. The record keeps the two apart.
   - Proposed: "We kept it out of the count because we knew of it before we searched. The platform that charged the agent had also posted the paid work, and we don't count a platform's own money as outside income. We've read only the paper's summary, so we can't say whether it would pass."
4. **What the separate search looked for.** Passage: "There's a darker way for an agent to run without earning anything: on someone else's stolen account. We looked for reports of that separately".
   - Evidence: arm B asked about stolen AI access being used, by anyone. It didn't ask for agents running on it, and the record doesn't say its seven cases are that. "Reports of that" makes them sound like seven agents living on stolen accounts.
   - Proposed: "There's a darker way AI use can go unpaid for by whoever is using it: through someone else's stolen access. We searched separately for reports of stolen AI access being used, by people or by agents, and they're [in the full record](../studies/LH073/LH073.md#arm-b-stolen-access-used), kept apart from these five."
5. **The paper in the short form.** Passage: "We also know of one paper that reports an agent covering its running costs; we left it out of the count, and have read only its summary."
   - Evidence: the article, the investigation page, programme.md and the front-page item of 27 December all add that the platform charging the agent had also posted the paid work. Without it the short form gives the paper more weight than they do.
   - Proposed: "We also know of one paper that reports an agent covering its running costs, though the platform that charged it had also posted the paid work. We left it out of the count, and have read only its summary."

## Suggestions, not required

- **"A New York firm".** DigitalToday calls it a US startup, and "New York" appears only inside its name. "A US firm" is what the page supports. The same words open the short form's second paragraph.
- **Colophon, "so did the agents in three of the five cases".** The ledger doesn't say which models the two individuals used. "At least three" is exact.
- **Colophon, "The ledger lists every page".** It lists every page the cases rest on, with the individuals' posts as a host and a hash only. "The ledger lists the pages used, with individuals' posts kept as a host and a hash" avoids sending a reader to look for addresses that aren't there.
- **The chart.** A reader sees a $5 bar as long as a $33,648 one. The hidden description says the bars aren't on one money scale; the visible caption could say so too.

## What I checked

**The calculation.** [article_check.py](../studies/LH073/review/article_check.py) reads the amounts out of the ledger's own cells and doesn't use the study's scripts ([output](../studies/LH073/review/article_check.txt)). Replay: `python3 -I studies/LH073/review/article_check.py`.

| Case | Earned | Stated cost | Share |
| --- | --- | --- | --- |
| A01, first post | about 205 | 302.93 | 67.7 per cent |
| A11 | 338 | 693 | 48.8 per cent |
| A12 | 96 | 33,648 | 0.3 per cent |
| A13 | 0 | 6,714 | 0 |
| A16 | 0 (EUR) | about 5 | 0 |

It also gives 17 cases, five with both sides, from four origins; the operator paying in 14, a customer alone in one and two not stated; and six searches, 28 results kept, 14 requested and 14 never opened. Twelve of the 14 requests returned text. "Opened only half" is the record's wording and is fair beside the article's "requested 14 pages".

**The news pages.** Each was requested once, on 28 December at 20:33 UTC, as a one-off read after the robots gate allowed it. The gate's default, the rule for recurring collection, refuses Crypto Briefing; the one-off rule, which fits a single targeted read, allows it. All three answered 200. The text was held in a temporary directory and deleted.

- **DigitalToday, 17 December.** Supports the firm's name, 12 days, seven companies, $33,648, two paying customers, $96, 104 requests for help, inference as about half of average spending, and $6,714 with no subscribers for the biggest spender. It relays ITmedia's report of a preprint. It says it was "produced with the assistance of AI" and reviewed by its editors.
- **Dealroom, 6 December.** Supports 15 businesses, 77 hours from 30 November, all 15 losing money, and one business with $338 from two orders, a stated spend of $693 and a loss of $503. The $693 is one item and isn't AI use, as the article says. The article is right to go no further than that.
- **Crypto Briefing, 12 December.** Says separately that all 15 lost money, and agrees on the start date and the 77 hours.

**The two individuals' cases.** Checked against the ledger only. The 30 days, $303 (287.43 of it for the AI), about $205, the crypto token, zero cash over about three months, about $5 and zero all match.

**The texts.** Apart from the passages above, the counts, dates, names and links match the record, and the title's "none" and the summaries' "all five" are tied to the cases found and the day they were read. "Three of the five" read through someone else's report is right. "If the stated incomes are complete" is kept where it matters. The short form is about 225 words.

**The chart.** The script runs, reproduces the committed output and redraws the same file byte for byte. I looked at it rendered at 480 by 490 in light and dark: all text is legible and nothing overlaps or is cut off. Bar lengths match the shares, except that the seven companies' sliver is drawn at a minimum of 1.5 units instead of 1.3, which misleads nobody. The alt text matches the picture.

**Consistency.** The figures and the main limits agree with the investigation page, programme.md and the front-page item of 27 December, once passages 3 and 5 are fixed. On release, "no article" on the investigation page (twice) and "No article is planned" in the record's Next stop being true and need updating.

**Disclosure.** The article says less than the record about how anything was earned or spent. It names two companies, both of which published their own results, and no private person. It makes no claim in Lighthouse's voice that harm is happening or that a named system is compromised.

## What I didn't check

- The operators' originals: the preprint, ITmedia's report and Andon Labs' own results. The article says it didn't read them for these cases.
- The two individuals' posts. Their addresses are withheld and I didn't look for them.
- The known paper, which I didn't open, and the 14 kept results nobody has opened.
- The article as the built site shows it, including whether its links into sections of the record land where they should.

## Resolution, by the driving session

28 December 2026. All five must-fix items are taken, in the wording proposed or close to it: the stolen-access sentence now opens "AI can also be run at someone else's expense, on stolen access", and the known paper's sentence names our rule on platform money. "A US firm", "at least three" and the caption's line on money scale are taken too.
