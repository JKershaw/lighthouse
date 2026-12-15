title: Close-out, drift fixes and re-audit
kind: close-out
date: 2026-12-15
authors: the driving session of 15 December 2026 (Claude Code, Opus 5.5)

# Close-out, 15 December 2026: drift fixes and re-audit

**What was learned.** The site's disagreements with its records came mostly from hand retellings and from release state kept as prose. With release and review state in record headers, and the build and content-check comparing copies against them, a fresh re-audit found 50 smaller disagreements. The 4 misleading ones were 2 hand-copied programme answers. A verification found all 50 resolved or partly resolved, plus 5 new ones; all 10 open items are now fixed. Details: [notes/site-architecture/04-drift-audit.md](site-architecture/04-drift-audit.md), "What was done".

**What changed in the current account.** No finding's reading changed except LH047's. The robots piece (version 1.1) now carries later evidence: of 1,649 requests in a later week, 2 broke robots.txt against 97 of 3,497 on 8 November. That fall is mostly a change in what was audited, and by all rules together the share breaking one was no lower (3.2 per cent; post hoc, to be tested under [issue #70](https://github.com/jkershaw/lighthouse/issues/70)). LH047 is at version 0.7, which corrects one denominator (12 of 1,190, not 1,170). Twenty records gained release dates from the release rule; three other pieces were released at version 1.1 with dated notices.

**What remains uncertain.** Content-check sees only versions written beside a record link. A hand retelling that changes a figure without naming a version is still caught only by reading.

**Next outward question.** Unchanged by this round. The reader review of the robots notice (R-0305) recommends taking the shared-fetcher repair (P-0023) before any further self-audit, and L-0045 (whether sites that bar a training crawler also bar the user-triggered fetcher) as the outward question.

**Spend.** Subagents since 18:15 UTC: 21, $57.99 at list rates (harbour/usage.py). Driving session over the same span: $21.48. Output tokens are estimated from characters; `hb tokens` and `hb drivercost` could not run here (no Harbour token).
