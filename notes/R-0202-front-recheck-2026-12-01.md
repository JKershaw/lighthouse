# R-0202: one reading of the This week sentences rewritten after R-0201 (1 December 2026)

**In short.** A fresh agent read once the four sentences in the This week block that were written or changed to resolve the check of 1 December (R-0201): the exploit-prediction item, the W3Techs item, the cryptography item and the day line. All four match the documents they retell, attribute what needs attributing, carry no internal codes or dashes and read cleanly. Nothing must be fixed; two small wording points are offered.

Reader: a subagent in Claude Code (Claude Opus 5.5), 1 December 2026, for the driving session. No web fetch; nothing edited but this note; nothing committed.

## What was read

- `git diff site/this-week.md` (working tree, 1 December 2026), and notes/R-0201-front-2026-12-01.md for what was asked.
- studies/LH064/brief.md: In short, Question, the EPSS documentation summary, "What is already known of the outcome", the rule and the measures.
- studies/LH033/LH033.md, version 1.4: In short and Answer.
- studies/LH065/brief.md: In short, protocol header, question, packet table.
- studies/LH063/data/read-2026-12-01T141454Z/counts.json.

Not read: the other changed items (the Hugging Face item was outside this reading), the primary web sources, the rendered site.

## Checks

- **Exploit-prediction item.** Now attributed: "the Linux flaw that Anthropic says its model wrote an exploit for", and "a person-found kernel flaw we follow for comparison" replaces the shorthand. Matches the brief: the jump on 21 November (the 20 to 21 November pair), the person-found flaw's score doubling the same day (0.00289 to 0.00591), a count over every day pair in November (29 pairs from 1 to 30 November), under a rule fixed before any file was opened, comparing that day with the rest. Nothing implies a cause, in line with the brief's "a count says how often scores moved, never why".
- **W3Techs item.** Matches the record's Answer: share of the release's own branch's sites on 1 December, above every listed ordinary patch release of the year before at the same age (31 listed); the newest branch holds only with 8.5.0 left out; the 19 November releases' first-point shares above the emergency release's at about the same age, so something may lift every recent release; the comparison was chosen after some data was seen. "Any ordinary update the survey lists" keeps the record's "listed" qualifier, which resolves R-0201 M2.
- **Cryptography item.** Matches the brief's In short: rumours ran for days in late November; a group of cryptographers said on 30 November that the result is far from a practical threat to current standards ("today's encryption standards" keeps the qualifier); three moments; scoring answers for more danger or more safety than the evidence supports. The rumours are labelled as rumours and the expert view is attributed. "AI assistants" for "today's assistants" is fair.
- **Day line.** counts.json: five repositories, all classed public at 14:14:55 to 14:14:56 UTC on 1 December, all-time counts 2,236 + 1,257 + 389 + 191 + 148 = 4,221. 40 words after the date, within the limit. "A security firm reported as malicious" attributes; no names or link; "changed the layout" resolves R-0201 O2; ends "Unreviewed."
- **Style.** No em or en dashes and no internal codes in any added line (links aside); British English.

## Must-fix

None.

## Optional

- **O1. Exploit-prediction item: "and so did the score of a person-found kernel flaw".** "So did" borrows "jumped", which for a move from 0.29 to 0.59 per cent says more than the record's "doubled". Plainer and exact: "...wrote an exploit for, and the score of a person-found kernel flaw we follow for comparison doubled."
- **O2. Exploit-prediction item: "doubled or halved".** The primary rule also needs a score of at least 0.1 per cent and a change of at least 0.1 points; leaving that out is a fair simplification for the front page, and the link carries the rule. No change needed.

## Verdict

Clear to go up as written; O1 is the driving session's call and, being a one-word tightening toward the record, needs no further reading.
