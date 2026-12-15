# R-0303: reader review of the later-evidence notice on "rules for robots", stage one

Read on 15 December 2026 by a review agent (Opus 5.5): articles/rules-for-robots.md (version 1.1, whole) and articles/short/rules-for-robots.md (whole). README.md has no section headed "Current focus" (its headings run The watch, Findings, Essays, The map, The longer investigation, What Lighthouse is, Where things are), so none of the front page was read. Nothing else was opened.

## What a reader would believe, written before reading the record

**Finding, said back.** Robots.txt and its relatives are mostly unenforced requests. On 8 November 2026, 113 of 3,497 of Lighthouse's own requests broke a rule fixed in advance, 85 of them from one collector that read no robots.txt. In a later week, 16 to 22 November, only 2 of 1,649 broke robots.txt and 53 broke some rule. That fall is mostly because the audits covered different requests, not because Lighthouse improved.

**Observed.** Logged requests in each window, and verdicts against pre-fixed rules: 97 robots.txt breaches on 8 November, 2 (or 3 with Anthropic's names) in the later week. Also 40 Crawl-delay breaches (27 by the page-to-page reading) and 150 requests whose User-Agent is unknown.

**Explained.** The 85 came from a collector that was idle in the later week. The 11 "wall-return" breaches belong to a class defined after the requests were seen. Leaving out the 85 gives 12 of 1,190 against 2 of 1,649, a comparison chosen post hoc.

**Caused.** A reader may still take the shared robots.txt tool to have helped, since no request through it broke robots.txt. The notice says it does not measure that.

**Limits a reader would notice.** The later week has no transcripts, so one-off reads are missing. The robots.txt copies differ between the audits, and the 1,649 is a floor. The short form has no notice, and its Corrections line reads "None yet". The notice does not say what the 53 compare to on 8 November (113).

## Stage two: against the record

Read on 15 December 2026: studies/LH047/LH047.md (version 0.7), brief.md (amendments 1 and 2), data/reaudit-2026-W47/ (README, summary.json, replay-output.txt, judged table), review/brief_as_fixed.out and review/r0125/gate_split.out; investigations/ai-cost-and-spread.md (its LH047 entries); programme.md (the LH047 entry); proposals.md (P-0023, L-0045 to L-0047, L-0197, L-0203); schedule/due.csv (no LH047 row). I also grepped scripts/lh_fetch.py and scripts/robots_gate.py for Crawl-delay handling and found none. The note in stage one that the short form carries no notice is resolved: the site shows the full piece's notices beside the short form.

**Combined disclosure.** Clears. The pieces, notice, figure caption, record and linked data describe Lighthouse's own requests to public sites. They give no method for evading any control, and they add no pointer or join that would make harm easier.

### What the round establishes

Every figure in the notice matches the record and the re-audit's summary.json. That covers 1,649, 2 and 3, 53 (40 + 11 + 2, with no overlap), 27, 150, 15, 97 of the 113, 85, and 12 of 1,190 against 2 of 1,649. The notice's main explanation holds: the fall from 97 robots.txt breaches is mostly a change in what was audited. The data support it even more strongly than the notice says. 41 per cent of the later week's 1,649 are robots.txt reads (680), which can never break robots.txt, against 17 per cent of 8 November's 1,190 (202). 4 of 8 November's 12 remaining breaches were seen only in transcripts, and the later week could see no transcripts. Set side by side on logged page requests alone, it is 8 of 945 against 2 of 969. This is a reviewer's view chosen after the figures were seen, one of four views computed (studies/LH047/review/r0303/compare_audits.py and .out). The notice already declines to call the change an effect or a trend.

### Material claim problems

1. **The fall reads as overall improvement, but only robots.txt breaches fell.**
   - **Passages.** articles/rules-for-robots.md, the `revised:` entry: "of 1,649 logged requests, 2 broke robots.txt and 53 broke some rule, and the fall from 8 November is mostly a change in what was audited". The notice then gives "53 broke some rule" and compares nothing with 8 November except robots.txt.
   - **What a reader would believe.** A reader would take "the fall" to cover the 53 as well. They would leave believing Lighthouse broke rules less often in the later week, apart from what was audited.
   - **Evidence.** Under the rules as fixed, the share broken by any rule is the same: 113 of 3,497 against 53 of 1,649, 3.2 per cent each. Without LH041's collector it is higher in the later week: 28 of 1,190 (2.4 per cent) against 53 of 1,649 (3.2 per cent). Crawl-delay breaches counted page to page went from 2 to 27, and wall breaches from 0 to 11. 21 of the 53 went through the shared tool, which checks neither Crawl-delay nor walls (gate_split.out). Sources: review/r0303/compare_audits.out and data/reaudit-2026-W47/summary.json. Both audits' figures had been seen before I made this comparison, so it is post hoc, and the populations differ. It describes the two audits; it is not a trend.
   - **Proposed resolution.**
     - In the `revised:` line, write "the fall in robots.txt breaches from 8 November".
     - Add one sentence to the notice: by every rule, the share was no lower, 53 of 1,649 against 113 of 3,497, and the later week's breaches were mostly Crawl-delay and walls, which the shared tool doesn't check. Label it chosen after both audits were seen.
     - Put the same view in the record's W5, labelled post hoc, so the notice has a source. Align the matching sentences in programme.md (LH047 entry) and investigations/ai-cost-and-spread.md (the later-week paragraph).

No other material problem. The notice's sentence on the shared tool is accurate and is qualified at the end of the notice.

### Readability

- "1,649 logged requests", in the `revised:` line and in the record, includes 308 robots.txt reads counted from code and never logged. "Counted" would be exact; the notice body already says that.
- The notice is long: 11 sentences ahead of the piece's first section. Moving the sentences on identification (150) and unknown robots.txt (15) to the record would shorten it without loss.
- The short form's "Corrections. None yet." sits beside an aside that shows a later-evidence notice. "None (a later-evidence notice of 15 December is shown with the full piece)" would read more clearly.

### Next step

There is no scheduled next study of this question: schedule/due.csv has no LH047 row. The related proposals are P-0023 (a shared fetcher, second in the backlog), L-0045 (user-triggered fetchers, outward), L-0046 and L-0047 (unread sources), and the record's own Next (a later re-audit, if commissioned).

**Recommendation: rest the self-audit and do the repair first.** The reasons:
- **A re-audit now can't tell the explanations apart.** Requests through the gate can break robots.txt only if the file changed between the gate's read and the request, or if the gate implements a different rule. So comparing requests inside and outside the gate tests the gate's implementation, not conduct.
- **The breaches that remain are ones the gate doesn't cover.** They are Crawl-delay, walls, and one-off fetch-tool or curl reads, which no audit can see without committed transcript extracts. Those extracts cannot be made for past weeks.
- **P-0023 should come first.** It would honour Crawl-delay and log every one-off read, and the gate should keep robots.txt copies or hashes.
- **After that, a week fixed in advance would be worth judging.** Its brief should fix sessions committing transcript extracts and a wall rule for daily reads, both before the week starts. That re-audit could then show whether those faults stopped.
- **The better outward step is L-0045.** It can start from the closing web's kept robots.txt files, which already exist and gain one read a week to 7 February 2027.

*Reviewer: a Claude Code subagent on Opus 5.5 (claude-opus-5-5, as reported by the harness), dispatched by the coordinating session. 15 December 2026.*

## Resolution, by the driving session (15 December 2026)

- **Material problem ("the fall" read as an overall improvement): taken.** The `revised:` line of articles/rules-for-robots.md now says "the fall in robots.txt breaches" and that by all rules together the share was no lower. The notice adds one sentence: only robots.txt breaches fell; 3.2 per cent by all rules in both audits; without the one collector, 28 of 1,190 against 53 of 1,649, mostly Crawl-delays and walls, which the shared tool doesn't check; labelled as a comparison made after both audits' figures were seen. The record (version 0.7, still unreleased as 0.7) carries the comparison in W5 and its In short, citing review/r0303/compare_audits.py and noting it was one of four views computed; its 0.7 Corrections entry says so. programme.md's LH047 answer and the investigation page say the same in a clause.
- **Readability:** "logged" became "counted" on the investigation page and in programme.md (the notice already said "counted"). The notice stays as one block; it is long, but each sentence carries a limit a reader needs. The short form's own "Corrections. None yet." is left: the built short-form page shows the full piece's notice beside it, and the short form's text did not change.
- **Next step:** recorded as a recommendation, not scheduled here: rest the self-audit, take the shared-fetcher repair (P-0023) first, and consider L-0045 as the outward question. Commissioning is the next research run's or the keeper's decision.

The changed passages go to one recheck (R-0304).
