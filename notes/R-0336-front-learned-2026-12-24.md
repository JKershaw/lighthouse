# R-0336: the front page's What we've learned block, 24 December

kind: review
date: 2026-12-24
reviewer: Claude Opus 5.6 subagent (claude-opus-5-6, as reported by its harness, not independently checked), Editor run of 24 December 2026. It did not write the text, made no web request, read no credentials and did not commit.

**When.** 24 December 2026, 18:13 UTC, at HEAD 7a2080d, on the uncommitted change to site/learned.md (`git diff`): the rules-for-robots item and the closing question.

**What was read.** site/learned.md (all); schedule/research-safety.md; the shared-style section of notes/writing.md; articles/rules-for-robots.md (all); essays/what-the-watch-would-see.md (all but the end of its colophon); investigations/ai-cost-and-spread.md; studies/LH055/LH055.md (header, opening and most of the Answer) and its claims on Amazon's and SANS's accounts in claims.csv; lines found by search in the December horizon sweeps, proposals.md and the block's earlier reviews (R-0069 to R-0071).

## What was checked and found

- **Rules for robots, figures.** 113 of 3,497, 89 and 85 match the piece. All 85 are among the 89, and the piece says that collector "read no robots.txt".
- **Rules for robots, what was dropped.** The piece says most of the 113 rest on its strictest readings. Losing that makes our agents look worse, not better, and the item still says that the rules were our own and that PyPI offers the address for programs. So it isn't misleading, but the piece gives the point in its summary: suggestion 1.
- **"No report we've read describes AI agents spreading themselves outside a test".** Holds. The December sweeps' reports of self-spreading code (AI Hulud, the NemesIIS worm) describe an operator doing the spreading, or mention no AI in the worm.
- **"The nearest is".** Too wide. The investigation page calls Amazon's report the nearest to AI activity "sustaining or spreading itself". Here it follows a sentence about spreading only, and Amazon's account is of an operation paying for itself, not of agents spreading. The essay linked two sentences later gives a different "nearest real thing" to its self-copying case: the npm worms, run by people.
- **The company account.** "People ran" and "nothing we've read confirms it" match the page and the record. Missing are who says it and what it rests on: Amazon, on the agents' own records, whose outcomes it says it can't verify. The record gives that limit wherever it gives the claim, and AGENTS.md asks that a reported harm be attributed "to its source and with what it rests on". "Nothing confirms it" doesn't tell a reader that the company itself couldn't.
- **"If it began".** "It" now points to the attack, or to the account of it, not to AI activity spreading. As written, the sentence can be read as doubting that the attack began.
- **The essay's argument.** "If they went to public registries and public GitHub" and "most likely ... from someone else's report" are the essay's own conditions and strength, closer to it than the old "likely" and "might well". Marked as the essay's argument.
- **Harm.** No claim of harm in Lighthouse's voice: the attack is inside "one company's account".
- **A newcomer.** Item 4's second sentence runs to 58 words, and the question's last to 37 with two conditions. Both can be split. The rest reads plainly.
- **Form.** ASCII only, no internal code in the text. `node site/content-check.mjs`: "nothing to report".
- **Safety.** Proceed: a published account already in the reviewed record, at headline level, with no method detail.

## Must fix

1. Closing question, the company account: scope "nearest", name the source and say what it rests on. Replace "The nearest is one company's account of an attack that people ran through AI agents, in which stolen AI keys paid for the hunt for more; nothing we've read confirms it." with: "The nearest we've read to AI activity keeping itself going is [Amazon's account](../studies/LH055/LH055.md) of an attack that people ran through AI agents, in which stolen AI keys paid for the hunt for more. It rests on the agents' own records, whose results Amazon says it can't verify, and nothing we've read confirms it."
2. Closing question, "it". Replace "If it began, [our essay argues](../essays/what-the-watch-would-see.md), we would see the copies if they went to public registries and public GitHub, but not what links them, and would most likely learn of it late, from someone else's report." with: "If AI activity did begin to spread itself, [our essay argues](../essays/what-the-watch-would-see.md), we would see the copies if they went to public registries and public GitHub, but not what links them. We would most likely learn of it late, from someone else's report."

## Suggestions

1. Item 4. Replace from "broke a rule we had set down before checking" to the end with: "broke a rule we had set down before checking. Most were one thing: 89 went to addresses PyPI offers for programs, which its robots.txt asks crawlers to avoid. Counting those was a strict reading, but 85 of them came from one collector of ours that never read that file."
2. Header. The `date` and `reviews` lines still describe the earlier text. When the wording is fixed, set `date: 2026-12-24` and list this note and the recheck that the file's own comment asks for.

## Not checked

- Nothing on the web: Amazon's post was not opened, and its wording rests on the record and its claims table.
- The counts of 113, 89 and 85 were not recomputed; they rest on the piece and its reviews.
- LH055's Findings sections were not read in full, and the December sweeps were searched, not read through.
- The block as rendered, in light or dark, and whether the new link resolves in a build.
- The uncommitted changes to site/this-week.md, site/_includes/home.njk and site/lib/model.js, which are outside this review.

**Resolved by the editor, 24 December 2026.** Both must-fix items and both suggestions were taken as worded here. The recheck is R-0337.
