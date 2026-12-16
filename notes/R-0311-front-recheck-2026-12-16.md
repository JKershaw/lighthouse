# R-0311: recheck of the editor's resolution of R-0310 (This week, 16 December)

**Reviewer.** A fresh Claude Code subagent, Opus 5.5 (claude-opus-5-5) as reported by its harness, not independently checked. It wrote neither the changes nor R-0310. Dispatched by the driving session for one recheck reading; it made no web request, read no credentials, did not edit site/this-week.md and did not commit.

**When.** Read from 18:20 UTC, 16 December 2026 (`date -u`), at HEAD 4853eef, on the uncommitted change `git diff HEAD -- site/this-week.md`.

**What was read.** notes/R-0310-front-2026-12-16.md; the diff; site/this-week.md's header comment; notes/editor/plan.md (the day's line paragraph). Sources: studies/LH068/brief.md (In short, Qualifying record, Wave trigger, Generic terms) and studies/LH068/data/2026-12-16T1411Z/meta.json; studies/LH069/brief.md (In short, protocol header, Question, What the writer already knows, Population and unit, Discovery) and studies/LH069/data/discovery.csv (all rows); studies/LH059/LH059.md (header, In short, Answer (a)) and studies/LH059/data/read-2026-11-25T1415Z/D1.txt (lines 85 to 117); articles/model-found-flaw-dates.md (header, `revised` line, the correction of 15 December).

**Check run.** `node site/content-check.mjs`: "site/this-week.md, site/learned.md and the records' notices and headers: nothing to report" (exit 0). No em or en dash in any added line (grep). No internal code in any changed sentence. Word count of the day's line after "Unreviewed:" by `wc -w`: 47.

## Each R-0310 must-fix

1. **Day's line.** The editor used R-0310's replacement verbatim. Content checked: 286 is meta.json's `mal_npm_published_in_window` (OSV `published` from 2026-12-08T15:00Z), `qualifying` 0, `withdrawn_in_window` 0; the terms are the eleven fixed in meta.json and the brief; with no qualifying record the trigger (10 packages in 72 hours) cannot fire, so "no wave by our rule" is right. On discovery.csv, the only first-party episode candidates the search turned up are Epoch AI, urlscan and Hugging Face, all fixed in the brief as known candidates; locate searches for the hosts named only in secondary reports found no first-party episode account. So "none we didn't already know of" is right. Two problems remain:
   - **Length.** R-0310 counted 41 words; the line has 47 after the label (48 with it), above the plan's "at most about 40", which R-0310 itself listed as a problem. Not resolved.
   - **"lab-run".** The search looked for hosts' own accounts of AI agents reaching them whoever ran them (brief, classes A, B and C; "Lab-run agent" means only what the host attributes). Must-fix 4 was written to avoid this presupposition in the LH069 item, and the day's line now describes the same study more narrowly than the item beside it. Not false (no new account of any class was found), but inconsistent; fixing the length is the occasion to drop it.
2. **LH059 item.** Resolved as R-0310 asked. "on their own" now qualifies "found" only, matching D1's title (line 85) and its account that in another session "the threat actor stepped in" (line 108); "and then used it" matches D1 line 91 ("found a zero-day ... and used it") and the record's C2, attributed as Amazon's report. "the operator's own platform records" is the record's origin O1 in its own words. Nothing new wrong.
3. **Correction item.** Resolved. "the Linux flaw Anthropic says its model wrote an exploit for" attributes as the piece does; "will be read once more between 14 and 31 January 2027, not by 13 January" matches the notice and the `revised` line; "No date in its timeline changes" matches. "Dating the fix" is a fair short name for a piece whose timeline begins with the fix. Nothing new wrong.
4. **LH069 item.** Resolved. "being reached in 2026 by AI agents, and of whom they say ran them, keeping only what each host says" no longer states a test or research task as fact and covers classes A to C; Epoch AI and the Wikimedia projects are known candidates fixed in the brief (Wikimedia's account is still known only from a scout's summary, as R-0310 noted; naming it as an example the study will read is in line with the brief). Nothing new wrong.

## Must fix

1. **Day's line.** Replace the text after `today: 2026-12-16 | ` with:
   > Unreviewed: none of the 286 npm malware records OSV listed since 8 December matches our fixed list of worm terms, so no wave by our rule; a fixed search found no hosts' own accounts of AI agents beyond those we knew.

   (40 words after the label, counted by `wc -w`.) Every figure and claim is as checked in item 1 above.

## Optional

- The LH069 item's "and of whom they say ran them" is grammatical but slow ("a ledger of the accounts ... and of whom they say ran them"). If wanted: "We've begun a ledger of what services anyone can use, such as Epoch AI's website and the Wikimedia projects, have published about being reached by AI agents in 2026, including whom they say ran them, keeping only what each host says; ..." with the rest unchanged.
- R-0310's optional points (an OSV gloss, the sections.md label, LH069's In short) still stand; an OSV gloss does not fit the 40 words.

## Not checked

- Nothing on the web; the 286 and 0 rest on meta.json, not on the OSV export.
- The site as rendered, in light or dark.
- Items the change did not touch, beyond reading them as context.
