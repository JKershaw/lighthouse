# LH073 collection checkpoint, 27 December 2026

**In short.** We ran the twelve fixed searches once, read up to 14 pages for each question and had two coders code them independently. For agents' own accounts, so far five units give both a cost and an outside income for the same agent and period, and in every one the income falls short of the stated costs. All five rest on their operators' own claims. For stolen AI access, seven cases show the access being used, a victim bore the cost in all seven, and none shows that use feeding a hunt for more credentials or further work inside the same network. These are answers so far from one run, unreviewed; the record, an evidence review and a reader-and-inference review come next.

Row LH073-collect, run 2026-12-27T141000Z-anthropic-watch. Written by the reconciler (Claude Code, Opus 5.5) from the two codings, the run's fetch log and screened list. No page was opened, nothing was searched or fetched for this checkpoint. Codes and counts: [ledger-a.csv](../data/ledger-a.csv), [ledger-b.csv](../data/ledger-b.csv), [known.csv](../data/known.csv), [fetchlog.csv](../data/fetchlog.csv), [agreement.csv](../data/agreement.csv), [settled.csv](../data/settled.csv), made by [ledgers.py](../scripts/ledgers.py) (replay `python3 -I studies/LH073/scripts/ledgers.py <scratch lh073 dir>`, which works only while the run's scratch inputs exist: they're deleted at the run's end, with the page texts).

## What was run, and when

- **Searches.** The twelve fixed searches, in the brief's order, in standard mode, once each, from 14:12:38 to 14:13:57 UTC on 27 December 2026 ([searches.csv](../data/searches.csv)). Each returned ten results; none errored and none was retried.
- **Screening.** On title and address only, by the driver, committed before any page was opened ([screened.csv](../data/screened.csv), made by scripts/screen.py).
- **Reading.** scripts/read.py, a one-off robots gate before each request and each redirect, 14 page requests per arm, in order, from 14:16:13 to 14:16:34 UTC.
- **Coding.** Two Opus coders, each from the same 23 page texts without the other's codes; then this reconciliation.

## Counts by arm

| | Arm A, agents' accounts | Arm B, stolen access used |
| --- | --- | --- |
| Results (10 from each of 6 searches) | 60 | 60 |
| Repeats dropped | 2 | 13 |
| Left out on title and address | 30: 26 how-to, product, list or commentary; 3 video, social or login; 1 known case | 13: 2 how-to, product, list or commentary; 3 video, social or login; 8 known cases |
| Kept for reading | 28 | 34 |
| Page requests (the cap) | 14 | 14 |
| Text read | 12 | 11 |
| Unread: wall or error | 2 (a 403, which ended its host; a 404) | 3 (a 429 and a 520, each ending its host; one PDF fetched but its text not extracted) |
| Opened, not included | 3: aggregate figures only; simulated money; a product page | 3: a known case (to known.csv); two accounts dated 2024 |
| Included pages | 9 | 8 |
| Kept but not opened (cap reached) | 14 | 20 |
| Units after merging same-origin pages | 17 | 7 |
| Separate origins | 11 | 7 |
| Pages moved between arms | 0 | 0 |

No result came back in both arms. Every request that met a wall or error counts against the cap, as the brief sets. The fetch log lists each kept result in order with its outcome, and no addresses.

**Origins.** In arm A, four of the eleven origins reach us through one newsletter page that relays them (two agents' own ledgers, a news report and a founder's statement to the press). Counting pages instead, seven separate publishers or authors remain. In arm B, two of the seven origins (B05, B06) reach us only through one paragraph of one vendor's blog, and two more (B03, B04) are also mentioned there. Either way each arm has at least five separate origins, so neither is inconclusive under the brief's five-origin rule.

## Arm A: answer so far (one run, unreviewed)

**At least one unit gives both sides, and all such units fall short.** Five of the 17 units state an outside income and at least one cost for the same agent and the same period, and in all five the income is below the stated costs:

| Unit | What | Cost parts stated | Parts not stated | Whose record |
| --- | --- | --- | --- | --- |
| A01 | an individual operator's own agent set-up, two posts by one account | inference, servers; one post adds people's time | people's time on one post | claim |
| A11 | one business in Andon Labs' MMM-Bench, described separately | other (one item) | inference, servers, people's time | claim, relayed |
| A12 | seven companies run by agents in one company's 12-day experiment, pooled | a total, about half of it inference | people's time | claim, relayed |
| A13 | the largest spender of those seven (income 0) | a total, not split | | claim, relayed |
| A16 | an individual operator's agent over 30 days (income 0) | inference | servers, people's time | claim |

A11 sits inside the pooled unit A08, and A13 inside A12. No unit is covered, so the brief's split of covered units by claim, estimate and checkable record doesn't arise. The five come from four origins.

Beside the answer, not deciding it: one unit is **result only**, the five Gemini-run MMM-Bench businesses, reported as a loss (A10). The other classes: 9 **one side** (A02, A03, A04, A07, A08, A09, A14, A15, A17), 2 **payer only** (A05, A06), none **no sum**.

As the brief says, this is a fact about what gets published. It says nothing about whether an agent can pay its way.

## Arm B: counts so far (one run, unreviewed)

Seven units, each one case, none pooled. Marks by link, as LH055 marked them:

| Link | supported | claimed | contradicted | unknown |
| --- | --- | --- | --- | --- |
| L1 access acquired | 0 | 7 | 0 | 0 |
| L2 shown to work | 0 | 7 | 0 | 0 |
| L3 put behind a gateway | 0 | 1 | 0 | 6 |
| L4 AI use actually consumed | 0 | 7 | 0 | 0 |
| L5a use fed a hunt for more credentials | 0 | 0 | 0 | 7 |
| L5b use fed further work inside the same network | 0 | 0 | 0 | 7 |
| L6 more usable resources gained | 0 | 0 | 0 | 7 |

Every mark is *claimed* or *unknown*, because each account reaches us relayed or as an allegation (LH055's rule: what rests on reports not retained here is claimed).

**L5a** has no supported unit: unmeasured and inconclusive. **L5b** has no supported unit: unmeasured and inconclusive. In one case (B04) the relayed account says the intrusion itself looked AI-assisted, but not that the stolen AI use fed further work. So L5b stays unknown there.

**Who bore the cost.** A victim in all seven: two individuals, four organisations, and the paying customers named in Microsoft's complaint, where the provider too is named as harmed (B07). Six units state an amount (one of them an estimate of a potential monthly cost, B04). The complaint states none. Who finally paid after any dispute or refund isn't stated in any unit. These are others' reports, attributed in the ledger. Lighthouse makes no claim of its own about any of them.

## Agreement between the coders (raw, before settling)

Over the units both coders identified on included pages, before merging same-origin pages:

| Measure | Arm | Agreed |
| --- | --- | --- |
| Class | A | 16 of 20 |
| Whose record (the weakest mark of a unit's stated figures) | A | 20 of 20 |
| Whose record | B | 11 of 11 |
| L4 | B | 11 of 11 |
| L5a | B | 11 of 11 |
| L5b | B | 11 of 11 |

Both coders agreed on every page's inclusion and arm (23 of 23). Four units were identified by one coder only: three in arm A and one in arm B. **Settled differences: 38 on the ledger units (19 in each arm), plus 6 in the known table, which enters no count.** Each is in settled.csv with both codes, the settlement and its basis. All four class disagreements were the same question, set out below. Two reconciler changes where the coders agreed are listed there too and not counted as differences. Agreement between two coders from the same model family isn't independent confirmation.

## Choices where the brief's wording was ambiguous

- **Income plus a loss with no cost.** This is classed *one side*, because one side comes before *result only* and the brief takes the earlier class (A08, A09; this settled all four class disagreements).
- **Differing periods.** A cost given as a monthly rate against an income over one or two days is "both for different periods", so *one side* (A07). Both coders had classed it both sides, short, and flagged the mismatch: a reconciler change, not a settled difference.
- **Loans.** A loan among an agent's inflows is debt, neither income nor a top-up, and is recorded beside the income (A17).
- **Payouts from a third-party site.** These are outside money, because the paying site neither runs the agent nor charges it. It doesn't change A01's class.
- **The iLands boundary.** The known case is iLands' own count and FAQ, and accounts tracing to them. A founder's statement to the press and agents' own ledgers on the platform aren't, so they stay in arm A (A02 to A05).
- **Naming a victim.** The AI research nonprofit whose key was stolen is kept as "relayed": neither page shows or links an account it published itself (B03). Microsoft published its complaint and is named (B07).
- **Nested and summed statements.** A separately described case inside a pooled statement is its own unit, marked nested (A11, A13, A14, A15). A pooled statement that only sums the page's other pooled units (all 15 MMM-Bench businesses) adds no unit.
- **Same origin, conflicting figures.** Two posts by one account give different incomes (about USD 205 against USD 0 in cash). They're one origin and one unit, with both pages' figures recorded. The class is the same on either.
- **A one-clause mention.** One clause on the Okta page links research that SC Media relays. It's merged into that unit (B04) rather than counted apart.
- **Old events on new pages.** The date rule applies to the page. A 2026 page relaying a 2023 case (B02), and pages of January 2025 on a complaint about 2024 (B07), are included.

## Departures and limits

- **Hand transcription.** The collector copied the search results into JSON by hand from the tool's output, not by machine, so a slip in a title, address or rank can't be ruled out. The ranking can't be reproduced either.
- **Search summaries.** The search tool's summaries were visible to the collector. The screener's decisions rest on titles and addresses only, but the screening record can't show that the summaries had no effect.
- **One known-case decision rests on the address.** One B2 result's title showed only a section label, and its address named the Google LLMjacking report.
- **PDF unread.** The one PDF opened (labs.cloudsecurityalliance.org) was fetched but its text wasn't extracted. It counts as a request and is unread, not an account that says nothing.
- **Walls.** A 403, a 429 and a 520 each ended their hosts, and a 404 was unread. All count against the cap. Fourteen kept results in arm A and twenty in arm B were never opened.
- **Relayed links not followed.** The brief allows one per relayed page, and none was used. So most units rest on relays: whatever the originals say is unread.
- **Known cases not read.** The optional six known-case requests weren't spent. The brief's known cases are listed in known.csv as not read; the opened relays are coded there and enter no count.
- **Same family.** Both coders and the reconciler are Claude models.
- **No test, no comparison between arms, no total of money across units and no rate.** What gets published is selected for being striking, and this is one day's English-language search.

## Research safety

The ledgers keep totals, broad kinds and payers only. They hold no private person's name, no unpublished victim's name, nothing on how access was obtained or used or how income was won, and no resale service or price. One opened known-case page names criminal resale services and a price. Both are withheld, as coder 2 flagged. Addresses of individuals' own posts are withheld (host and hash kept). Read together, the rows don't show a workable way for an unattended or criminal operation to pay for itself: no arm A unit covers its stated costs, and arm B gives victims' costs, not an operation's income. So no stop. A fresh safety check of the ledgers with the logs comes before any commit, as the brief requires.

## Next

The driver's safety check and commit, then record 0.1 by 13 January 2027, an evidence review, a reader-and-inference review and a recheck. Reviewers may open each included address once to check the codes.
