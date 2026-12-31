title: Reader-and-inference review of the overtaken-wording patch to three released articles
kind: review
date: 2026-12-31
reviewer: a fresh Lighthouse review agent, Claude Code on Claude Opus 5.6
verdict: one must-fix (rules-for-robots.md, last section); three optional; nothing to fix in the other articles

# R-0379: does the changed wording in three articles lead a reader astray?

**In short.** The figures in the changed passages match the records I read. One passage needs fixing: the robots article's last section now puts the later week's low count straight after the arrival of the shared tool, and leaves the caution to a note near the top. The GH Archive sentence and the overlap sentences are fair.

**Reading order.** The repository's AGENTS.md was in my context from the start. Stage 1: the four article files named in the brief, and nothing else; then the section below was written, before any diff, study or other file was opened. Stage 2: the diff of the articles and investigations/software-updates.md, the ledger, and LH046, LH047 and schedule/research-safety.md. LH046 and LH047 were read by searching for the relevant lines, not in full; that search also returned some of their Corrections entries, which describe earlier reviews. A file listing showed me that the evidence review of this patch exists; I didn't open it or any other note.

## What a reader would believe, written before reading the record

**What we can see.** Published counts of AI activity each see a part, overlap by unknown amounts, and can't be added. GH Archive means to hold every public GitHub event, but many of its 2026 files don't. Body and notice agree. The notice still says "Below we say" of a sentence no longer below; its closing bracket explains that.

**Rules for robots.** Most web rules for robots are requests. On one evening 113 of Lighthouse's 3,497 requests broke a rule, mostly one collector's. Then a shared tool came in, and a later week had 2 robots.txt breaches and 53 of any kind in 1,649. From the last section alone I'd conclude the tool worked. The notice says the opposite: mostly a change in what was audited, and no lower share overall. The body only points up to it, without saying which way it cuts.

**What agents earn.** Five published cases, none covering its costs; really four separate ones, since the seven companies contain their biggest spender. That's clear in both forms. The full piece's body and title agree. It doesn't show that no agent pays its way.

## Material claim problems

**M1. rules-for-robots.md, "What changed, and what's still open".** Passage: "We've now done it, under rules fixed before any of that week's requests was judged: of the 1,649 we counted, 2 broke robots.txt as it reads for our own name, and 53 broke some rule. The note near the top says how far that can be set beside 8 November."

The numbers are right, but the paragraph opens with the shared tool, so 2 and 53 against the article's headline 113 read as the tool's effect. The last sentence says there is a limit without saying what it is. LH047 W5 says the two audits are "not a measured effect of the gate" and "not a trend": 85 of the 113 came from one collector with no requests in the later week, and by all rules together the share was 3.2 per cent both times (113 of 3,497; 53 of 1,649; I redid both divisions). The same section used to hold only a plan, so this patch creates the problem.

Proposed text for the last sentence: "That doesn't show the shared tool worked. 85 of the 113 on 8 November came from one collector that made no requests in the later week, and the share of requests that broke some rule was the same both times, 3.2 per cent (a comparison we made after seeing both counts). The note near the top says more."

**GH Archive (what-we-can-see.md): none.** "Many of the 2026 files we later read lacked whole kinds of event" fits LH046: pushes, new branches and deletions were absent from 90 of 272 sampled files to 7 November, and pushes from 169 of 388 with the later re-check. It speaks of files read, not of all files or of GitHub, and gives no cause.

**Overlap (what-ai-agents-earn.md and its short form): none.** The ledger has the biggest spender (A13) nested in the seven companies (A12), from one source. "Five cases, from four sources" and the title stay true, and the overlap is now stated at the count.

## Readability (optional)

1. what-ai-agents-earn.md, summary: "We found five cases, two of them overlapping, from four sources", for readers who see only the summary.
2. rules-for-robots.md, same paragraph: "didn't yet go through it" leaves open whether one-off reads do now. Say so if known.
3. what-we-can-see.md, near the end: the joint sample "can be answered now" among the code and package records. A short reminder that hours with missing events would have to be left out would fit the new sentence.

## Disclosure

Nothing in the patch raises a concern under schedule/research-safety.md. It adds aggregate counts of our own requests that are already public, a limit of a public archive, and an overlap already in the ledger. It adds no link to a private person's post, and no host or method.

## Not checked

The audits and ledger were not recomputed beyond the two shares above, and no web source was opened. The figures as rendered, the built site, the links and the unchanged passages were not checked against the records.

## Resolution, by the driving session

M1 is taken as proposed. Optional item 3, which the evidence review also raised, is taken as a clause in the sentence on the joint sample. Items 1 and 2 are not: the summary's "from four sources" already limits the count, and whether one-off reads go through the shared tool now wasn't checked, so the sentence stays dated to 19 November.
