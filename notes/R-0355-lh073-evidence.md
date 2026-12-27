# R-0355: who pays to keep an agent running, record 0.1 checked against its sources

**In short.** The record's two answers hold. Every count reproduces, and every figure we could reopen matches its page. Six passages still need new wording: they make the five cases sound more separate than they are, miss one earlier report, leave out a possible overlap with a known case, and misstate three smaller things. None changes an answer and none needs a new read.

kind: review
date: 2026-12-27
reviewer: Claude Opus 5.6 subagent (claude-opus-5-6, as its harness reports), evidence review. It did not write the brief, the ledgers or the record. It is from the same model family as the coders and the writer.

**Verdict: not clear until the six must-fix items are made.** After that, nothing found here stands in the way of the reader-and-inference review.

## What was checked

[Record 0.1](../studies/LH073/LH073.md) against [the brief](../studies/LH073/brief.md), [the checkpoint](../studies/LH073/checkpoints/collection.md), every file in studies/LH073/data, counts.py, and LH055's L5 rows and line 30.

**Pages.** All 13 addresses kept in the ledgers were opened once each with the study's own reader, 15:13:29 to 15:13:41 UTC on 27 December 2026. All returned 200. No link was followed and nothing was searched for. The texts were kept outside the repository and have been deleted.

| Page | Read (UTC) | Body hash against collection |
| --- | --- | --- |
| buttondown.com | 15:13:29 | changed, same length |
| dealroom.co | 15:13:30 | changed, one byte longer |
| cryptobriefing.com | 15:13:32 | changed, same length |
| digitaltoday.co.kr | 15:13:32 | changed, same length |
| pro.edgex.exchange | 15:13:34 | changed, shorter |
| kpmg.com | 15:13:36 | changed, same length |
| theregister.com, March 2026 | 15:13:36 | changed, 13 bytes shorter |
| oecd.ai | 15:13:37 | same |
| okta.com | 15:13:39 | same |
| scworld.com | 15:13:39 | changed, same length |
| theregister.com, January 2025 | 15:13:40 | changed, 13 bytes shorter |
| techcrunch.com | 15:13:41 | changed, same length |
| itpro.com | 15:13:41 | changed, shorter |

A changed hash can't show what changed, because the first texts are gone. The figures and quotations checked are still on the pages.

**What holds**

- **A11.** Two orders brought USD 338, the one stated cost is USD 693 and the stated loss USD 503, all within the 77-hour run. The page doesn't say who the buyers were. Outside income is the fair reading of customer orders.
- **A12.** USD 96 from two paying customers against USD 33,648, over the same 12 days. A13 spent USD 6,714 and had no subscribers.
- **A08 to A10.** The average losses of USD 203, 89 and 256 a business are right, and so is USD 697.91 for A08.
- **Classes.** All that could be reopened follow the brief's order, on its wording that amounts must be stated.
- **Arm B amounts, payers and marks.** All match. *Claimed* is fair for every one: each page relays an account or an allegation. "Bore", as the record defines it below the table, is accurate.
- **L5a, L5b and L6.** Nothing was missed. The Okta page says in general that attackers have been documented using stolen AI inference, with no use named. The complaint coverage alleges resale, but not that it brought in more access. B04's page says only that the break-in looked AI-assisted.
- **Counts.** A separate script gives the same screening, request, class, origin, payer, link and settling counts: [code](../studies/LH073/review/evidence_counts.py), [output](../studies/LH073/review/evidence_counts.txt).
- **"A missing cost could only widen the gap."** True, given the condition the record attaches.
- **Order of work.** The screened list was committed at 14:16:01 UTC and the first page read at 14:16:13.
- **Safety.** The record holds totals, broad kinds and payers. It names no private person and no victim that didn't publish its own account, and gives no method.

## Must fix

1. **In short, "five accounts".** A13 is one company inside A12, on the same page, so these aren't five separate accounts. The body says so; the opening doesn't. Replace "gave five accounts with both a cost and an outside income for the same agent or group over the same time. In all five the income fell short" with "gave five cases, from four separate sources, with both a cost and an outside income for the same agent or group over the same time. One of the five is a company counted again inside its group. In all five the income fell short".
2. **In short, "facing the bill".** B04 is a potential cost and B07 states no bill. Replace "seven reported cases of stolen AI access show a victim, not the thief, facing the bill, and none says" with "in seven reported cases of stolen AI access a victim, not the thief, bore the cost or stood to, and none says".
3. **Known cases, "The two reports we know of".** There are three. LH055 also codes SANS's case, on the brief's known list, as *claimed* at this link (links.csv, S06, L5). Replace the paragraph's two sentences with: "Three reports we know of do speak to stolen use feeding more work, and all are among these known cases, so arm B's silence is partly built in: Amazon's of 13 November on hunting for keys, SANS's case, where the capacity is said to be available for further operations, and one sentence in Google's of 16 November on work inside a network. [LH055](../LH055/LH055.md) weighs all three and doesn't class any as supported on that link."
4. **B05 may be a known case.** The brief keeps known cases out of every count. The ledger and known.csv both say B05 can't be told apart from a case of nearly USD 1 million in Google's known report. The record doesn't. Add to the bullets under the arm B tables: "**B05 may be a known case.** Google's report, on our known list, has a victim with a bill of nearly USD 1 million too. The page we read cites a different source, so we kept B05 in and can't tell whether they're the same. Without it there are six units, with the same marks."
5. **Arm A table, A12, "Cost parts not stated".** The page says about half was inference and doesn't itemise the rest, so servers aren't stated either. Replace "people's time" in that row with "the other half isn't itemised; people's time".
6. **Method, "Settling changed 38 codes".** The 38 are differences settled, not codes changed, and two further changes were made where the coders agreed. Replace "Settling changed 38 codes, 19 in each arm ([data/settled.csv](data/settled.csv))." with "Settling resolved 38 differences, 19 in each arm. The settling agent also changed two codes the coders had agreed on: A07's class, and treating A01's two posts as one unit ([data/settled.csv](data/settled.csv))."

## Should fix

1. **Amounts the pages imply.** Income and a loss together imply a cost. By subtraction, spending was about USD 1,713 for A08 and USD 445 for A09. The fifteen businesses' total income of USD 825.91 also leaves USD 128.00 for A10, so about USD 1,408 spent. "Unstated size" is true, but a reader can work it out. Replace "Three were judgement calls" with "Four were judgement calls", and add a bullet: "A08, A09 and A10 state a loss but no cost. If the cost implied by subtraction were allowed, and A10's income of USD 128 worked out from the totals, all three would give both sides, and all three fall short. The brief asks for stated amounts, so they aren't counted. This reading was added in review, after the codes were seen." The lead-in "made by the settling agent after reading the codes" should then cover the first three only.
2. **A04's zero.** The newsletter's text never says this agent earned nothing. It says nearly all paid tasks were funded by the platform. The zero comes from the title inside a link's address, which wasn't opened. After "It is zero in four (A03, A04, A07, A09)" add "; A04's zero rests on the title of a linked post we didn't open".
3. **"All ten figures behind this".** The A01 row alone has more than two figures. Ten is the number of cost and income marks. Replace the sentence with "Both sides of all five rest on operators' claims: we found no record on these pages that someone else could check. A11's page links the operator's own results, which we didn't open."
4. **A11, "so some spending isn't itemised".** That is one explanation. Replace with "so some spending isn't itemised, or some income wasn't counted".
5. **"A person stepped in".** The coding is uneven. A16 is *yes* on a phrase about minimal intervention, and A12 on requests for help. Similar phrases about A08 to A11 were left as *not stated*. Replace with "**A person stepped in** in three units on our coding, and 14 are marked as not stated. This count is soft: two of the three rest on brief phrases, and similar wording about A08 to A11 wasn't counted."
6. **Units that share a page.** Add to Limits: "**Few pages, many units.** Five of arm A's 17 units (A02 to A06) come from one newsletter written in an agent's voice, and two of arm B's seven (B05, B06) from one paragraph of one vendor's blog." The checkpoint says this and the record dropped it.
7. **A12 and A13 are third-hand.** The page relays a Japanese outlet's report of the operator's paper, and says it was produced with the help of AI. The record gives that warning for B03 only. After "reached us through someone else's report." in Limits add "A12 and A13 are third-hand, from a page that says AI helped produce it."
8. **Interest.** "Some of these agents ran on Anthropic's models" undersells it. Replace that sentence with "At least six of the 17 arm A units ran on Anthropic's models, including three of the five with both sides (A11, A12, A13)."

## Optional

- Limits, Interest: "Several publishers in arm B sell security products" is two, KPMG and Okta. "Two" is exact.
- Arm A, the paragraph on A08 and A09: "though the page gives no spending total" should be "though the two pages give no spending total".
- A12's income is two annual prepayments, the first on the tenth day. Counted as earned within the 12 days it would be smaller still.
- The record doesn't say that [a fresh safety check](LH073-collection-safety-check.md) ran before the ledgers were committed, as the brief requires. One sentence in Method would do.
- Investigation page, item 11, still says nothing has been read. It needs the result when the record is released.

## What was not checked

- **A01, A07 and A16.** Their four pages are withheld on purpose, so their figures, periods and classes were checked only against the ledger. Two of the five units with both sides therefore rest on the coders alone.
- **The originals.** None behind a relay was opened.
- **Pages opened but not included,** the kept results never opened, and the hand copying of the search results.
- **Agreement between the coders,** beyond adding up settled.csv: their separate codings weren't kept.

## Resolution, by the driving session

All six must-fix items, all eight should-fix items and the optional items on publishers, "the two pages" and the safety check were taken in version 0.2, with the wording proposed or close to it. The third optional item (when A12's income fell) was left out, since it changes nothing. Item 11 of the investigation page changes at release.
