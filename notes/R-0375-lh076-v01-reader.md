title: Reader review of LH076 v0.1, how many European data-protection authorities publish monthly breach counts
kind: review note
date: 2026-12-31
reviewer: Claude Opus 5.6 (claude-opus-5-6) under Claude Code

## What a reader would believe, written before reading the record

**The finding, said back.** Lighthouse looked for monthly breach-notice counts from 31 European authorities, to check claims that reports are rising because of AI. It found one, Spain's, but its search worked too poorly to say how many exist. It needed four, so it stopped, and says nothing about whether reports rose.

**Observed.** Spain has a report for each of 23 months to November 2026. Seven authorities gave other counts, six couldn't be read, and 17 showed nothing. Only about a fifth of the site-limited search results came from the site asked for.

**Explained.** Only why the count is weak: stray search results, refused or unfetchable pages, and a second check not made. Whether missing pages don't exist or weren't returned is left open.

**What caused what.** No cause is claimed for breaches. The link to AI is the authorities' own, untested. The study stopped because it found fewer than four; a reader would gather that better access might have changed that.

**Limits a reader would notice.** One is neither the total nor a ceiling, and nor is seven. "None found" isn't "none published": for nine of those 17 no page was read. Spain was already known, and was reached only after the spending limit, which may puzzle a reader until the Method. The search took twenty minutes on one day. The 287 and 289 for October 2025 are left unreconciled.

**Front page.** Its opening and Findings don't mention this study, so a reader there would learn nothing of it.

## What the round establishes

Stage two read the study directory (not the earlier files in its review/ directory), item 12 of the investigation page, the programme checkpoint and P-0086, offline. No authority's page was opened. My count is [reader_depth.py](../studies/LH076/review/reader_depth.py) with [its output](../studies/LH076/review/reader_depth.txt), post hoc; it changes no class.

One authority's monthly series, Spain's, was found and holds up in the census. The study's stop follows from its rule on every reading. The record is candid that one isn't the number that publish, and claims nothing about breaches or AI. `tally.py` and `reach.txt` agree with its figures.

The central question: yes, the counts can be right while the explanation is wrong. The record puts the weak reach down to the search tool. The log suggests much of it may be how the tool was asked, and how few pages were opened.

## Material claim problems

**1. The searches called "limited" probably weren't.**

- *Passages:* LH076.md, Findings: "Each authority had two searches limited to its own domain", and "we don't know whether the pages don't exist or the search tool didn't return them". In short: "our site-limited searches". P-0086 repeats "site-limited searches" and moves away from search on that basis.
- *Evidence:* in data/searches.csv all 62 carry `site:<domain>` as text in the query. 836 of their 1,029 results are off the domain, and 27 searches returned nothing on it, so no limit was in force. WebSearch, as described in this session, has a separate `allowed_domains` setting, which the log doesn't show being used. I can't see the coder's calls, so this is an inference. The setting may have differed in the census session, or been shortened in the log.
- *Resolution:* say the searches asked for the domain with `site:` in the query, that the tool didn't enforce it, and that its domain filter isn't recorded as used. Check the coder's transcript if it is still held. If the filter wasn't used, add that to the Method as a possible departure from the brief ("limited to the authority's domain") and say a filtered search might have reached more. Change the wording in P-0086, reach.py's label if wished, and "The search reached too few" in programme.md and the investigation page so that they don't blame the tool or the sites.

**2. "Other counts only" reads as settled, and isn't.**

- *Passages:* LH076.md, table: "Other counts only | 7"; then "**The seven with other counts** gave yearly totals in what was read", with the warning kept for "None found"; and Answer: "The six unread authorities could have changed that outcome."
- *Evidence:* data/fetchlog.jsonl shows one page request for six of the seven and two for Latvia, of four allowed. The brief says to "Stop early only when 'monthly' is met". Results on the authorities' own sites were left unopened for all seven, though many were forms or old reports. For Estonia, census.csv notes a statistics page address seen in a search summary and not requested. An annual report giving yearly totals doesn't show that no monthly table exists elsewhere.
- *Resolution:* say in Findings that six of these codes rest on one page each and Latvia's on two, that the brief allowed four, and that these seven, like the 17, could hide a series. Add the early stopping to the Method, as a departure or as the coder's judgement that nothing else looked likely. Amend the Answer so that the six aren't the only ones that could have changed the outcome.

**3. A lead on Norway is left out.**

- *Passages:* LH076.md, table: "Some months only | 0" and Norway under "None found"; "**Three of the six we couldn't read may hold monthly figures**".
- *Evidence:* census.csv, row 23, and checkpoints/census.md: secondary reports cite a December 2026 release by the Norwegian authority with monthly figures for August to November 2026. It wasn't among the results or read. A reader is told only that nothing on Norway's site came up.
- *Resolution:* add a sentence giving the lead, saying it is secondary and unread, and that it would be at most "some months only" on its own. The code can stand.

None of the three changes the stop.

## Readability

Optional:

1. In the In short, "only because the search ran past its spending limit" could say that Spain was already known to publish, so that the find doesn't sound like luck.
2. The 287 and 289 could be one sentence. The checkpoint notes that 287 is February 2026's figure in the November report, which may explain the mismatch, and a reader would want that.
3. The paragraph on "None found" holds about a dozen figures; a short list would carry them better.

## Next step

**Adjust P-0086 before it is gated; don't start it as drafted.** Its home-page route could separate "doesn't publish" from "wasn't returned", and the pages are available now. But it replaces search without testing whether a properly filtered search works, which costs less.

- **Pilot both routes on the same five authorities:** a search with the domain filter set, and a walk from the home page. Include Spain as a known positive, since a method that misses it can't support a "none found", and Norway because of the lead. Use all the allowed pages, or log why not. Stop if neither route finds Spain's series.
- **Separate the two questions.** P-0086 says what authorities' links to AI rest on "can only be compared where monthly counts exist". That isn't so: the basis an authority gives can be read from its own statement, whether or not it publishes counts. The brief tied the two together, so a failed census silenced the question closest to Lighthouse's purpose. A small reading of the statements by the authorities already known to have made them, described as chosen for that reason, would teach more for less. It can say what basis is given, not whether AI caused a rise.
- **Timing.** Nothing expires. France's file leaves out its latest three months, so autumn 2026 would be complete there only from about March 2027, if its robots.txt then allows a read. Even a full set of counts can't tell more breaches from more reporting or one supplier's many clients, so the census needn't come first.

## Disclosure

This version clears the combined disclosure check.

## Resolution, by the driving session

All three problems are accepted. The recheck reads this resolution.

1. The record now says the searches asked for the domain with `site:`, that the tool didn't keep to it, and that its domain setting isn't recorded. Method lists this as a possible third breach. The coder's transcript belonged to another session and isn't held here, so the point stays an inference. WebSearch's description in the driving session also shows a separate `allowed_domains` setting.
2. The seven "other counts" now carry their page counts and the same warning, the Answer no longer names the six unread authorities alone, and Method says the coder often stopped before four pages.
3. The Norwegian lead is in Findings, as secondary and unread.

Readability: the opening says Spain was already known. The other two suggestions weren't taken. Next step: taken. P-0086 is redrawn as a small reading of the authorities' AI statements and a five-authority pilot of two search routes.

What was checked about the stages: the reviewer reports that stage 1 read only the files named, apart from README.md's heading lines. The driving session didn't audit the transcript. The evidence review was named in the record's header, though not opened.
