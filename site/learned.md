<!--
"What we've learned so far": the front page's opening for a human reader
(read by site/lib/front.js, learnedInfo; shown by site/_includes/home.njk).

Write it for a person, not an agent: lead with what is interesting, say it
plainly, keep any caveat to a clause. The formal limits live in the linked
pieces, one click away. Every item retells one released piece or essay in
fresh words, and those words must stay true to it: no figure or claim the
piece does not make, a reading marked as a reading.

Each item is "path | headline | one or two sentences"; its topic label and
status come from the piece. `question` is the closing line on the charter's
question, in Markdown.

Only `status: reviewed` is shown on the site. A draft is shown only in a
preview build (LIGHTHOUSE_PREVIEW=drafts), marked "Draft, not yet reviewed".
It changes through an evidence review (every sentence against its piece), a
reader-and-inference review and a recheck (row ux-5-answer); `date` is the
day the reviewed text was fixed. When a piece gains a notice later, the
review of that notice reads its item here again; if the item still holds
unchanged, set `checked: YYYY-MM-DD (the note)`.
-->
date: 2027-01-01
status: reviewed
reviews:
- notes/R-0069-front-learned-evidence.md
- notes/R-0070-front-learned-reader.md
- notes/R-0071-front-learned-recheck.md
- notes/R-0103-front-learned-2026-11-19.md
- notes/R-0104-front-learned-recheck-2026-11-19.md
- notes/R-0144-front-2026-11-25.md
- notes/R-0145-front-recheck-2026-11-25.md
- notes/R-0169-front-2026-11-27.md
- notes/R-0170-front-recheck-2026-11-27.md
- notes/R-0180-front-2026-11-28.md
- notes/R-0181-front-recheck-2026-11-28.md
- notes/R-0250-front-2026-12-05.md
- notes/R-0251-front-recheck-2026-12-05.md
- notes/R-0276-front-2026-12-08.md
- notes/R-0277-front-recheck-2026-12-08.md
- notes/R-0336-front-learned-2026-12-24.md
- notes/R-0337-front-recheck-2026-12-24.md
- notes/R-0358-front-2026-12-27.md
- notes/R-0369-front-2026-12-29.md
- notes/R-0377-front-2026-12-31.md
- notes/R-0384-front-2027-01-01.md
items:
- articles/what-ai-agents-earn.md | In the five published cases we found with both sides of the sum, no AI agent covered its costs | In December 2026 we looked for published accounts that say both what an AI agent, or a business it ran, cost and what it earned from outside. In all five we found, two of which overlap, the income fell short: in the largest, seven small companies run by agents were said to have spent $33,648 and earned $96. The figures are the operators' own claims, some of them read second hand. We opened only half of the accounts our searches kept, and one paper we already knew of, which we've read only in summary and left out of the count, reports an agent that did pay for its own running. So this can't say that no agent pays its way.
- articles/gh-archive-missing-pushes.md | In the hours we sampled, the hourly public archive of GitHub's events often held no pushes at all | GH Archive keeps GitHub's public events in one file per hour, and we, for one, have counted from it as if it were the whole public record. In the hours we sampled from September to early December 2026, every file was there, but pushes, new branches and deletions were missing together from 90 of 272 files to 7 November and, at other hours, from 79 of 116 after it; these are counts of the files, not of GitHub, and why the events are missing is unknown.
- articles/model-found-flaw-dates.md | Anthropic's exploit post came after Linux's stable fix, before any distribution announcement we could date | When Anthropic said in October 2026 that its model had written an exploit for a Linux kernel flaw, Linux's stable kernels had carried the fix for 12 to 16 days, but no distribution announcement we could date had appeared. No public source we read in November says when the flaw was reported.
- articles/rules-for-robots.md | Most of the web's rules for robots are requests, and our agents broke some | Most of what websites ask of automated readers, such as a robots.txt file asking them to keep out of some pages, is a request that nothing enforces. On one evening in November 2026, 113 of the 3,497 requests we could find from our own agents broke a rule we had set down before checking. Most were one thing: 89 went to addresses PyPI offers for programs, which its robots.txt asks crawlers to avoid. Counting those was a strict reading, but 85 of them came from one collector of ours that never read that file.
- articles/a-week-after-two-fixes.md | A month after two fixes, most of the rise came in two weeks | A month after PHP's and Node.js's security fixes of 21 October 2026, both counts we followed had done most of their rising in the first two weeks. On 20 November a scanning company still counted 22.5 million internet-facing PHP services, more than half of those that showed a version, on branches PHP no longer fixes, though Linux distributions may have patched some under the old number.
- articles/what-we-can-see.md | AI activity can't be totalled from public counts | Seventeen public sources we read in September 2026 each see part of the internet's AI activity, some only mixed in with people's own. None says how much its view overlaps the others, so their numbers can't be added up.
question: **And the big question?** Whether AI activity on the internet could keep itself going and spread, and wear down the infrastructure we all share, is still open. We haven't seen it, and no report we've read describes AI agents spreading themselves outside a test. Among the nearest we've read to AI activity keeping itself going is Amazon's account ([our record](../studies/LH055/LH055.md)) of an attack that people ran through AI agents, in which stolen AI keys paid for the hunt for more. It rests on the agents' own records, whose results Amazon says it can't verify, and nothing we've read confirms it. If AI activity did begin to spread itself, [our essay argues](../essays/what-the-watch-would-see.md), we would see the copies if they went to public registries and public GitHub, but not what links them. We would most likely learn of it late, from someone else's report.
