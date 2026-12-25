# LH071: How many universities on two fixed lists say they are withdrawing online services over the 2026 winter break as a precaution, what reason do they give, and how soon do such notices vanish?

**In short** (not part of the protocol). Some public bodies and universities said this December that they were taking services offline, or behind a VPN, over the holidays to avoid attacks. We found those by looking for them, so they can't say how common it is. This short study reads the holiday IT notices of 34 universities on two lists that others drew up, once by 4 January and again two weeks later. It counts what they say. It can't say whether any attack came, or whether AI was used in one.

**Protocol 0.1, fixed 25 December 2026, before any page of a university in the frame was opened by Lighthouse for this question.** Writer: the Horizon run 2026-12-25T121000Z-anthropic-horizon, in Claude Code on Claude Opus 5.6, from P-0083, which the horizon gate of 25 December 2026 started, narrowed ([the gate](../../notes/horizon/2026-12-25T1210Z.md#gate); [proposals.md](../../proposals.md)). Its eight conditions bind this brief. Investigation: [what AI activity costs the shared internet](../../investigations/ai-cost-and-spread.md), the defensive cost.

## Question

Of the universities in the frame, how many publish a notice for the 2026 to 2027 winter break saying that online services are closed or narrowed as a security precaution; what reasons do those notices give, and how many name AI; and how many of the notices found are still up, changed or gone at a second read? The unit is one university. The answer describes notices on two lists. It is no estimate for universities or public bodies at large, and it doesn't supply the base rate that P-0074 lacks.

## Frame

[frame.csv](frame.csv): the 24 members of the UK's Russell Group and the 15 of Germany's U15, less five, leaving **34** (23 and 11).

- **Sources, read 25 December 2026.** U15: its own home page, https://www.german-u15.de/, 12:26 UTC, HTTP 200, SHA-256 6bb0cf44190accec97b8170b934b928174539ddcf86edfadce8408069dfd8466. Russell Group: its own page, https://www.russellgroup.ac.uk/our-universities, answered 403 at 12:26 UTC and was left. The list comes instead from Wikipedia's article, https://en.wikipedia.org/wiki/Russell_Group, revision 1392451391, 12:26 UTC, HTTP 200, SHA-256 2fc28662a9255a4381ce669c9a223bae697b35c42db102b3269edbfa31f468c3. This departs from the gate's wish for the list at source; membership is a settled public fact and shows no outcome.
- **Left out:** York, Göttingen and Heidelberg, whose pages the sweep read. Hamburg and Münster, because their names appeared in a scout's tool output; what was said about them was not examined. Every other member's name was searched for in the output of the two scouts who read about holiday notices. Cambridge and Oxford each matched once, and were not examined and are kept, since the bare words are common.
- **Chosen after seeing cases.** The two countries were picked because holiday notices had been seen there. The lists were not chosen for what their members do.

## What the writer already knows

Eight issuers' own notices, all outside the frame, say services are cut or narrowed over the break; two name AI. York's say services stay up, in 2025 and 2026. Loughborough's 2025 address and York's 2024 one returned 404, while York's and Heidelberg's of 2025 were still up. The writer expects more VPN limits in Germany than in the UK, and expects most reasons not to name AI. Neither expectation shapes a rule below.

## First read: one run, 26 December 2026 to 4 January 2027

Preferably by 31 December. The date is the read's own; if the window is missed, record it as missed and substitute nothing.

1. **One search per university**, standard mode, with the name as frame.csv gives it. UK: `<name> IT services winter closure Christmas 2026`. Germany: `<name> IT-Dienste Weihnachten Jahreswechsel 2026`. No second wording.
2. **At most three page reads per university**, on its own domains only, taken in the order the search returns them, counting any link followed from one of them. Stop at the first page that states IT arrangements for this break. Each read passes scripts/robots_gate.py in its default strict mode immediately before the fetch, because pages are read twice. No redirect is followed without its own gate. A refusal, challenge, 403 or 429 ends reads on that host.
3. **No service is touched.** No portal, login page, VPN gateway or status probe is opened to check a claim. No one is contacted.

## Codes

One **outcome** per university, from the notice's own words:

- **closed:** at least one online service is off for all users as a precaution or security measure;
- **narrowed:** at least one is limited to a VPN, campus or country as a precaution, and none is closed;
- **kept up:** the notice says online services stay available, with no such limit;
- **no service detail:** a notice for this break that says nothing about whether online services stay available, or describes only staffing or ordinary maintenance;
- **none found**, **refused** (robots.txt) and **walled** (challenge, 403, 429, login), each counted apart. All three are unknown, never "no withdrawal".

A limit that applied before the break and is only restated is not a withdrawal. For closed and narrowed notices, every **reason** stated is counted: thin staffing, attacks on others, a named flaw, attacks expected at holidays, AI, other, none given. **AI named** needs the words AI, artificial intelligence, KI or künstliche Intelligenz in the notice, tied to the threat.

A second agent codes the same text in the same session without seeing the first codes. Report raw agreement on outcome and on AI named; settle differences by the wording above, and count how many were settled.

## Result

Counts per country and together. For the share that withdrew something, give two bounds over the whole frame: every unknown counted as no, then every unknown counted as yes. **If notices with service detail are found for fewer than half the frame (17), how common withdrawal is counts as inconclusive**, and only the counts of what was found are given. No test between countries.

## Second read: one run, 12 to 18 January 2027

Fetch each notice address from the first read once, under the same rules: **up, unchanged** (same extracted text by hash), **up, changed**, **gone** (404, 410 or redirected elsewhere) or **unreadable**. A changed page is not recoded. Then collection stops.

## What is kept, and research safety: narrow

A table showing which universities kept services open over a thinly staffed break would be a join nobody has published. So:

- **Until the second read is in:** commit only totals per country, and one list of addresses covering every notice found, whatever it says, with read time, status and the hashes of the body and the extracted text. The list carries no code and no hint of one. No page body is kept.
- **Never in a file, commit, log, report or printed table:** a code, reason or quotation tied to a university, or a list of those that stayed open. The agents code in memory and hand back totals.
- **Afterwards:** counts only, with no university named as an example.
- This costs auditability: a later reviewer can check the addresses, the rules and the arithmetic but not each code, and the record says so. The second coder is the only check on the codes.

If anything met in reading raises a concern beyond this, stop and follow [the safety assessment](../../schedule/research-safety.md).

## Limits

Two countries and research universities only. Search decides what is found. Notices for staff may sit behind logins. A notice is what an institution says, not what it did. Reasons are stated reasons. Two weeks is one point on how fast notices vanish.

## Outputs, stops and cost

Record 0.1 by 25 January 2027, with an evidence review, a reader-and-inference review and a recheck. A record with no article unless something earns one. No interim: the first read's totals are committed when made and wait for the second read before they are interpreted. No earlier years, no third read, no extension without a new proposal. Ceiling: $12 at list rates with reviews; if the first read alone passes $6, finish it and tell Research.

Interest: Lighthouse runs on Anthropic's models, and AI makers' reputations bear on how often AI is named as a threat.
