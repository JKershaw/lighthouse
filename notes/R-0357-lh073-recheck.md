# R-0357: recheck of LH073, who pays to keep an AI agent running, record 0.3

**In short.** Version 0.3 clears for release. All six must-fix items from the evidence review and both material problems from the reader review are resolved, and every changed figure matches the retained files. I made two small wording changes, both on the investigation page. The main one says that the USD 205 in its first example is mostly the operator's own valuation of tokens.

kind: review
date: 2026-12-27
reviewer: subagent, Claude Opus 5.6 as its harness reports. It wrote neither the record nor the reviews. This is one reading, and it opened no web page.

**Verdict: clears for release.**

## What was checked

The changes to [the record](../studies/LH073/LH073.md) since version 0.1 (commit 8e49d0f), and the uncommitted summaries in [the investigation page](../investigations/ai-cost-and-spread.md), [programme.md](../programme.md) and [proposals.md](../proposals.md). They were read against [R-0355](R-0355-lh073-evidence.md), [R-0356](R-0356-lh073-reader.md), [the brief](../studies/LH073/brief.md), the ledgers, the review outputs and LH055's L5 rows.

- **Must-fix items.** All eight are in the text: R-0355's six and R-0356's two.
- **Figures.** counts.py and the two review scripts reproduce their kept outputs exactly. By hand I also checked the five rows with both sides, the implied sums for A08 to A10, the six units on Anthropic's models, the 38 settled differences and two further changes, and what became of search B6's ten results.
- **Known reports.** LH055 codes Amazon's, SANS's and Google's on the L5 link, all three as *claimed*, as the record says. The brief confirms that the rule on platform money was shaped by the known paper.
- **Agreement.** The record, the investigation page's bullet and question 11, and programme.md's answer and checkpoint give the same counts at the same certainty. The line in proposals.md is shorter and agrees. The investigation page's statement that no report read describes AI activity sustaining itself apart from the people running it is unchanged. Its new bullet reports the known paper as an abstract only.
- **New claims.** I found none without support. One rests on a review alone: that A04's zero comes from the title of a linked post is in R-0355, not in the ledger.
- **Links and style.** Relative file links in the four files resolve. The changed passages hold no em or en dashes.
- **Site check.** `node site/content-check.mjs` exits 0 with "nothing to report", so it says nothing about LH073. It was run before my two edits and again after them.

## Changes made

Both are in investigations/ai-cost-and-spread.md.

1. **The new bullet.** The old wording presented two cases as the ends of a range, though two others had no income at all. It also gave the USD 205 without saying it was mostly tokens.
   - Old: "the income falls short: from about USD 205 against USD 303 over 30 days for one person's agents, to USD 96 against USD 33,648 for seven companies"
   - New: "the income falls short: for example, about USD 205 against USD 303 over 30 days for one person's agent set-up, where almost all the income is the operator's own valuation of payouts in a crypto token, and USD 96 against USD 33,648 for seven companies"
2. **Question 11.** "That's" had come to follow the sentence on the known reports, so it pointed at the wrong thing.
   - Old: "That's a fact about what gets published, not about whether an agent can pay its way."
   - New: "These counts say what gets published, not whether an agent can pay its way."

## Open, not blocking

- The record labels the implied costs for A08 to A10 as post hoc and says no later study is planned to test them. AGENTS.md asks for the test to be named, or for a statement that none can be made. The reading decides nothing and appears only in the record, so I left it.
- The record's `reviewed:` and `status:` fields, and the schedule, are for the driving session.
- The codes weren't checked against the pages again, and A01, A07 and A16 still rest on the ledger alone.

## Combined disclosure

Clears. Read together, the passages hold totals, broad kinds and payers, and stay within the brief's safety section.

## After the recheck, by the driving session

The header's fields were set for release, and the first open point was closed: the record now says that nothing in these pages can test the post hoc reading of A08 to A10, since they give no spending totals. No other text changed.
