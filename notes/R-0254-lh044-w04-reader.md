# R-0254: reader-and-inference review of LH044 record 0.1 (week-4 interim)

Reviewer: a fresh agent on Opus 5.5 (claude-opus-5-5), for the Research run 2026-12-06T151000Z-anthropic-research. Stage one read only studies/LH044/LH044.md (In short, Answer, Findings), studies/LH044/review/proposed-line-w04.md, and README.md, read 6 December 2026. README.md has no section headed "Current focus" (its sections are The watch, Findings, Essays, The map, The longer investigation, What Lighthouse is, Where things are), and none mentions LH044, so nothing was read from it for this study.

## What a reader would believe, written before reading the record

**Principal finding, said back.** Lighthouse checks about 160 public services each week. About one in six of the well-known ones it can read block it, and fewer of the randomly drawn ones do. The blocks mostly stay the same from week to week. A few services changed, but only PubMed's block lasted to the next week, and PubMed has since reopened. Wikimedia's API goes back and forth. No mirror has ever blocked it.

**Observed.** Which services showed a challenge, a 403 or a 429 to one labelled request each week; what robots.txt files declare; and what five operators have written.

**Explained.** Nothing, explicitly. Still, the short form's last sentences put "walled at read 4" next to operators who "describe agent or AI traffic". A reader will take AI crawling to be the likely reason for those walls, even though the In short says nothing gives the reason. The short form's title, "the closing web", suggests the web is closing over time. The figures show a steady state.

**Caused.** A reader may conclude that well-known services wall more than random ones. The In short does not say that the two groups went out through different address owners. The short form only says that most requests come from Anthropic's addresses.

**Limits a reader would notice.** Four of thirteen reads. The study is unreviewed. A wall aimed at Anthropic can't be told from one aimed at everyone. No wall has a date. Searches found operator statements for only five of fifteen services. The sentence about counting robots.txt redirects and the "post hoc" reading is opaque to an ordinary reader. A reader comes away knowing only that the change counts are fragile.

## Stage two: against the evidence

The coordinator's stage-two message added these to my reading: the record in full; studies/LH044/brief.md (the protocol, Measures, The comparison that matters, and amendment 11); checkpoints/2026-12-06.md, in the passages on F05, D02, model disclosure and For Research; statements/coded.csv (S17, S18, S21 to S24); each read's classes.csv; review/interim_w04.py; the LH044 lines of investigations/ai-cost-and-spread.md; programme.md lines 105, 126 and 132; and schedule/research-safety.md. I read them on 6 December 2026. My one calculation is studies/LH044/review/r0254_reader_check.py, and its output is studies/LH044/review/r0254_reader_check-output.txt. It is offline and reads only the classes.csv files, and its tallies match the record's Measure 2 table. Programme.md's Next has no week-4 LH044 clause yet. Line 105 still describes LH044 as at the baseline and read 1.

### What the round establishes

These are observations, each from one request per service per read. Of the named services read, 11 to 12 were walled at each of reads 1 to 4 (13 of 67 at the baseline). Of the drawn services read, 3 to 6 were walled (1 of 26 at the baseline). Ten named walls and three drawn walls stood at every weekly read. There were six closings and four openings under the brief. Only PubMed's closing held, and it reopened at read 4. Read 1's changes depend on a post hoc reading of the baseline's unread share. Wikimedia's pageview API alternates between open and 429. No mirror showed a wall, and no wall is dated. The data cannot yet tell a stable panel from a slow closing. What a wall seen from Anthropic's address block, under a labelled bot User-Agent, means for other readers is unknown.

The measurements can be right while a reader's explanation is wrong in two places: the reason for the walls (problem 2) and the difference between named and drawn services (problem 3). The record makes neither claim. The short form invites both. The brief's question, "close their doors to an anonymous, identified reader", is answered for one identified reader on one route per service. The brief and every piece say so. I don't count it as a problem in the pieces, but it limits what the next step can learn (below).

### Material claim problems

1. **The short form's ranges include the baseline but are labelled as the weekly reads.** Passage (studies/LH044/review/proposed-line-w04.md): "Over four weekly reads, 11 to 13 of the 65 to 68 named services our labelled requests could read showed a wall each week, and 1 to 6 of the 26 to 31 drawn at random". Evidence (r0254_reader_check-output.txt, section 1): reads 1 to 4 give named 11 to 12 walled of 65 to 68, and drawn 3 to 6 of 28 to 31. The 13, the 1 and the 26 are baseline figures, and the line's own window is 15 November to 6 December. The drawn floor is the one that misleads: "1 of 26" was never seen at a weekly read. Resolution: write "11 or 12 of the 65 to 68 named services ... and 3 to 6 of the 28 to 31 drawn at random". Alternatively, name the baseline and widen the window to 8 November.

2. **The operator statements read as the reason for the walls, and the short form drops the record's caveat.** Passage (proposed-line-w04.md): "Of the fifteen services walled at read 4, we found the operator's own statement for five; GitLab, the Humanitarian Data Exchange and Stack Overflow describe agent or AI traffic in their own words." The In short of LH044.md says "nothing here says why any wall is there", and that sentence is missing from the short form. In stage one I read the juxtaposition as pointing to AI crawling as the likely cause. Evidence (statements/coded.csv; LH044.md, Measure 7):
   - GitLab's words are "automation and agent workloads", and S17 and S18 describe a per-IP rate limit (429), not the Cloudflare challenge read 4 met. S18 names no bots or crawlers.
   - KDE's statement (S23) dates from 2022 and concerns the raw-file API.
   - None of the five statements dates the wall this study saw.
   - HDX's description of a challenge rule (S21) is the closest match.

   Resolution: after the statement sentence, add a clause to the short form along these lines: "none dates the wall we saw, and GitLab's describes a rate limit, not the challenge we met, so nothing here says why any wall is there."

3. **Named and drawn appear side by side, and a reader will take the gap to mean that well-known services wall more.** Passage: the same sentence as problem 1, with the two strata's figures next to each other. The record's In short has the same pairing. Evidence:
   - LH044.md, Answer, egress bullet: the strata went out largely by different routes, through address owners Anthropic and Google or Amazon respectively.
   - My per-group tally (r0254_reader_check-output.txt, section 2): the drawn stratum's Debian mirrors are 10 of its 28 to 31 read and were never walled. Drawn repositories were walled at 3 of 21, 3 of 18, 3 of 19 and 3 of 20 at reads 1 to 4. Those on the proxied route were walled at 3/12, 2/10, 2/11 and 2/11, close to the named stratum's 17 to 18 per cent.

   This reading is post hoc: it is mine, made after the counts were seen, and it makes one comparison across a few cells of 10 to 12 services each. It shows only that the gap cannot yet be read as a difference between services. The brief's own test of that difference is the named-against-drawn comparison of held closings over thirteen reads, which "selection on reports alone would also produce" (brief, The comparison that matters). Resolution: add half a sentence to the short form and the In short, for example: "the two groups went out mostly from different address owners, and the drawn one is a third mirrors, none ever walled, so the gap isn't a difference between kinds of service." The record should note the post hoc observation and name the week-13 comparison as what tests it.

### Readability

- The short form's sentence on the baseline's unread share ("which stands only if robots.txt redirects at the baseline don't count ...") is opaque to an ordinary reader. A plainer version: "Read 1's changes count only under one of two readings of the brief's rule on unread services, chosen after the counts were seen; under the other, no closing has held."
- The label "the closing web" sits over a line whose evidence so far is a steady state. The short form already says only one closing held. Opening with "Walls mostly unchanged" would stop the label from implying a trend.
- The short form could carry a short form of the model disclosure (checkpoint of 6 December): an Anthropic model reports what Anthropic's address block is shown.

### Disclosure

Clears. The bundle is the record, the proposed line and the investigation page's LH044 lines. It describes walls and robots.txt declarations that any public reader would meet, at the level of vendor and class only. It names no way around a wall, and its only addresses are the study's own egress.

### Next step

Continue: read 5 on 13 December and the week-8 interim, under the brief as amended. Make three adjustments, each fixed before read 5's outcomes are read:

1. Fix by amendment the two open counting rules: whether the baseline's robots.txt redirects count toward the unread share, and how a closing that held and later reopened counts in the thirteen-read readings. Both decide the pre-set readings. Each later read decided under an unresolved rule adds one more post hoc choice.
2. Use the brief's provision to run measure 5 from a machine that reaches web.archive.org. Dating is the only evidence in the design that can separate walls that predate the study from closings, and the container has been refused four times. The brief says the run "may be run under a later task from any machine that reaches it", so this needs a task, not a widening.
3. Record in proposals.md the question this design cannot answer: whether a wall set for Anthropic's address block, or for a labelled bot, is set for everyone. Further reads on one route per service cannot tell these apart. A paired read of the same probes over a second route would be a separate study with its own brief and load, and the keeper may weigh it.

Further reads can show whether walls accumulate or flap. The pre-set readings can register only a net of three or more held closings, so "held" at week 13 will not show that nothing changed. Changing direction is not warranted: the reads are cheap (about 274 requests a week), already running, and end on a fixed date.

## Resolution, by the driving session

Research run 2026-12-06T151000Z-anthropic-research (Claude Code, Opus 5.5), 6 December 2026. All three material problems are accepted and resolved; no figure changed.

1. **Ranges.** The proposed line now gives the weekly-read ranges, 11 or 12 of 65 to 68 named and 3 to 6 of 28 to 31 drawn, matching its window. The record's In short keeps the window's ranges, since its window is 8 November to 6 December and includes the baseline, and adds the weekly-read drawn range beside them.
2. **Statements as cause.** The proposed line and the record's Answer (measure 7) now say that none of the statements dates the wall seen, that GitLab's describes a per-address rate limit and not the challenge met, and so nothing here says why any wall is there.
3. **Named against drawn.** The In short and the proposed line say the gap can't be read as walls being commoner at well-known services, because of the address owners and because a third of the drawn services read are mirrors. The Answer's egress bullet gives the per-route observation, labelled post hoc (the reviewer's, after the counts were seen, one comparison on cells of 10 to 12), and names the brief's thirteen-week named-against-drawn comparison as its test. The driving session did not adopt "isn't a difference between kinds of service", the wording suggested, because mirrors against repositories is itself a difference of kind.

**Next step.** Followed in part. The two counting rules become row LH044-amend-counting, a dated amendment due before read 5 (13 December); the baseline rule is post hoc whatever it decides. The Wayback run needs a machine that reaches web.archive.org, and the scheduled runs have none, so it stays a stated gap in Next. The second-route question goes to proposals.md as P-0071 for the sweep's gate. Readability: the label "the closing web" is the investigation's name for the question, kept; a model disclosure stays in the record and the line's Anthropic-address sentence. The programme.md clause is brought up to date when the line is placed after the recheck.
