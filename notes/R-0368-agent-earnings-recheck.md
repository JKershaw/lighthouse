# R-0368: recheck of "Do AI agents earn their keep?"

**In short.** Version 1.0 clears for release. All five must-fix items from the evidence review and all three material problems from the reader review are resolved in the text, and the figures agree across the article, short form, chart, investigation page, programme and record. I made five small wording changes, listed below, and none alters a figure or the finding.

kind: review
date: 2026-12-28
reviewer: subagent, Claude Opus 5.6 as its harness reports. It wrote neither the article nor the reviews. This is one reading, and it opened no web page.

## What was checked

- **Resolutions.** Each item in [R-0366](R-0366-agent-earnings-evidence.md) and [R-0367](R-0367-agent-earnings-reader.md) was looked for in the current files, including the optional points their resolutions say were taken.
- **"14 of the 17".** The ledger names the operator or owner as payer in 14. Two of those are only implied and three have other money alongside, so "in a few" is fair. One names only a customer and two don't say.
- **"Eight of the 17 come from the two company experiments".** Right: A08 to A15. The operator pays in all eight.
- **"Dated two days earlier".** Right: the post on about three months is dated 30 May and the 30-day post 1 June. Neither prints a year; the ledger takes 2026 from the account's join date for both.
- **"$50 at most".** Right: the ledger gives about USD 0 to 50, the operator's own valuation. The article, short form, chart and alt text all keep "about".
- **Calculations.** counts.py, figure.py and both reviewers' scripts give their retained outputs again.
- **The chart.** Viewed at 480 pixels wide in light and dark after the last change. Nothing is clipped. The alt text and hidden description match it.
- **Wording.** Read through for a newcomer. There are no em or en dashes and no internal codes in the prose.
- **Disclosure.** Clears. The pieces and the changes give totals, payers and broad kinds of income, all already in the public record. They say nothing about how income was won, and name or link no private person.

## What I changed

1. **Article, "So who pays?"** The sentence on the two company experiments sat before "In one more case", which made that case sound like part of an experiment. It now comes last, and says that the operator paid in all eight.
2. **Article, colophon.** The ledger "lists every page the cases come from, with individuals' own posts shown without their addresses". It said "every page" and "shown only by site", but the ledger leaves out pages that gave no case, and also keeps hashes and short quotations.
3. **Chart note**, in figure.py and the redrawn svg. "At their own valuation. Their other post" had nobody for "their" to refer to. It now reads "valued by the operator. Their other post".
4. **Investigation page, opening.** "All of which fell short" now says short of their stated costs, on the operators' own claims.
5. **Investigation page, LH073 entry.** The $205 example now carries the same person's other post, as the article does.

## What wasn't checked

- The web pages behind the cases, the operators' originals and the known paper. The cases were checked against the ledger.
- The built site, including whether links into sections of the record land where they should.
- The front page, which doesn't mention the piece yet, and the "REVIEWLINE" text, which is filled in at release.
