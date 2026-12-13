# R-0286: recheck of four uncommitted edits to public surfaces, 13 December 2026

**In short.** A fresh agent checked four uncommitted edits against their primary sources: the day's line in site/this-week.md (adopting R-0285 optional 1), a sentence on Ukraine's ministry notice of 8 December in the In short of investigations/physical-authority.md, a sentence on the second answer in investigations/model-found-bugs.md's In short, and the In short of the npm worm-wave study's brief. Every figure and claim matches its source at the same certainty, the two unreviewed items are labelled so, and none makes a claim in our voice of harm now. One thing must be fixed: the model-found-bugs sentence calls the attack-chains study "a second study" when the In short has already described two studies before it. Four optional points.

Checker: a fresh subagent (Claude Code, Claude Opus 5.5), 13 December 2026. Checked: `git diff HEAD` (HEAD 06bdea7) for site/this-week.md, investigations/physical-authority.md, investigations/model-found-bugs.md and studies/LH068/brief.md (the last added to the check by the coordinator during the run). Read: AGENTS.md (Rules that matter); the header comment rules of site/this-week.md; notes/R-0285-front-2026-12-13.md (in full) and notes/R-0284-front-2026-12-12.md (model of form); studies/LH044/checkpoints/2026-12-13.md (read 5), with R-0285's computation from classes.csv taken as its record of the four changes (not rerun here); studies/LH050/checkpoints/2026-12-09-ukraine-notice.md, studies/LH050/data/2026-12-09T1413Z/fetch_log.jsonl and both kept bodies (S45 English, S46 Ukrainian), searched as extracted text; the matching lines of studies/LH050/LH050.md (Context series; the 9 December log line); investigations/physical-authority.md and investigations/model-found-bugs.md in full; studies/LH048/LH048.md lines 1 to 80 (In short, header, Answer, Findings to measure 2); the This week item of 7 December on the attack-chains study; studies/LH068/brief.md (In short and the lines on qualification, wave trigger, packuments, polls); studies/LH068/data/*/meta.json, qualifying.csv and requests.csv (all five polls, 9 to 13 December); studies/LH068/readings/2026-12-08T2032Z-npm-trusted-publishing.md; schedule/due.csv rows P-0073-brief and LH068-poll-2026-12-09 to 2026-12-17. Not read: notes/writing.md (the shared style and openings section was not opened; the check applied AGENTS.md and the file's header rules, and R-0285's style ruling on the day's line); the LH044 response bodies and brief; LH048's checkpoints, digest, tables and the rest of its record after measure 2; LH036's record. The uncommitted edit to proposals.md and the untracked notes/editor/2026-12-13T1810Z.md are outside this check and were not reviewed. Nothing was fetched from the web. No file was edited except this note.

## What was checked

- **This week, the day's line** (site/this-week.md). The only change is "put one up" to "put one up to our requests", R-0285 optional 1's wording. Read 5's checkpoint: api.stackexchange.com answered our robots.txt request with a 429 "Too many requests" page (14:16:29 UTC, readlog row 107) and www.msjonline.org answered our probe with an Imunify360 403 (14:22:41 UTC, row 240); both are what one of our requests saw, so "to our requests" is accurate and narrows the claim to what was observed, as the checkpoint's Model disclosure asks (neither can be told from a wall for everyone). 44 words after the label, about 40 as R-0282 to R-0285 accepted; labelled Unreviewed; ASCII only, so no em or en dash; no internal code; British English; no claim in our voice of harm or compromise. `node site/content-check.mjs`: nothing to report. Holds.
- **Physical authority, In short** ("Ukraine's Ministry of Defence's notice of 8 December, read on 9 December and not yet reviewed, claims 31,769 ground-robot logistics and evacuation missions in November and, like its earlier notices, doesn't say whether any was armed or how the robots were controlled"). The kept English body (PA-S45, read 2026-12-09T14:13:45Z, HTTP 200, 161,261 bytes) is dated "8 December, 2026, 4:33 PM EET" and says "In November, unmanned ground vehicles completed a record 31,769 logistics and evacuation missions"; the Ukrainian body (PA-S46, 14:13:48Z) gives "31 769 логістичних та евакуаційних місій". Read date, figure and wording hold. The checkpoint records the notice as silent on armament, control, autonomy and civilian effect, "like the earlier notices"; LH050.md's Context series says the same of the three earlier notices (C068, C071, C078). The body's only armed reference is a closing "as previously reported" mention of a codified "reconnaissance-and-strike UGV", not tied to the counted missions, so "doesn't say whether any was armed" holds. Labelled "not yet reviewed": the checkpoint calls itself unreviewed working material and no review of it was found. "Claims" attributes the count to the ministry; nothing is said in our voice about harm, and the page's closing "No deployment or harm finding has been made" still holds. Consistent with the 8 December This week item and with LH050.md's log line of 9 December. Holds.
- **Model-found bugs, In short, new closing sentence.** Against LH048.md's In short, header and Answer: "the five attack chains in Anthropic's October post" (post of 27 October, five chains) holds; "reviewed and released on 7 December" holds (header: "released 7 December 2026 as an interim answer", after R-0260, R-0264 and R-0266); "its answer so far" keeps the interim certainty; "four of the flaws can be followed" matches the record's "four flaws can be followed" (three by name or rule plus the ambiguous Chrome candidate, which the record counts among the four) and the 7 December This week item's "four of the flaws in them can be followed"; "at five reads to 7 December" matches the five reads, baseline to 2026-12-07T1413Z; "none had its rating changed" matches "no rating changed in any source at any of five reads"; "none ... was in CISA's catalogue of exploited flaws" matches "none of the four was in any of the five editions of CISA's catalogue we read" (editions 2026.11.09 to 2026.12.04, all read within the five reads); "which says nothing either way about attacks" matches "a statement about the catalogue, not about exploitation" and the This week item's own clause. Consistent with Question 3's "Answer so far" in the page body. Internal codes appear only in link targets, not in prose. One wording fails: "A second study" (Must fix 1).
- **"Reads go on twice a week."** Still the sentence before the new one, after the core watch's figures and the comparison flaw, and the new sentence opens with its own subject, so it refers to the Linux-flaw study, not the attack-chains study (which reads weekly, on Mondays). Holds, and holds with the fix below.
- **LH068 brief, In short** ("The daily checks began on 9 December; to 13 December none found a record that qualifies, so no registry entry has been read"). The first retained poll is 2026-12-09T1412Z (started 14:12:28Z); due.csv's first poll row is LH068-poll-2026-12-09 and the brief's Polls line says "one a day from 9 December 2026". Each of the five polls (9 to 13 December) has `qualifying: 0`, `withdrawn_in_window: 0`, a qualifying.csv with its header only, `active_packages: 0`, `packuments.active_read_or_attempted: 0`, and a requests.csv with one GET, the OSV export, and no registry.npmjs.org request. The note of 8 December (readings/2026-12-08T2032Z) is one one-off read of npm's trusted-publishing documentation on docs.npmjs.com for the tabulator row: not a poll, not an OSV record, not a registry entry. So "began on 9 December" does not misstate it. Under the brief, packuments are read only for packages with a qualifying record and a wave needs qualifying records for at least 10 packages, so with none qualifying no packument could be read and no wave triggered. Holds. "Registry entry" is the In short's own word for a packument, used two sentences earlier. Not part of the protocol, as labelled, so the change touches no fixed measure. See optional 4.

### Calculations

Script kept at the scratchpad as r0286.py, run as `python3 -I r0286.py` (it prints the added text of each diff hunk with ASCII, dash, code and spelling checks, the day's line word count, and the Ukraine sums). Only the lines bearing on findings are given; its pairing of removed and added lines was thrown off by the out-of-scope proposals.md hunk, so the per-hunk checks were read from the correctly paired hunks only.

```python
m=[7511,7960,9072,11028,14059,16663,19935,25136,28491,31395,31769]
print('sum',sum(m),'Nov/Jan',round(31769/7511,2),'Oct revision',31398-31395)
t=[l for l in open(R+'/site/this-week.md') if l.startswith('today:')][0]
print('today words after label:',len(t.split('Unreviewed:',1)[1].split()))
```

```
today words after label: 44
sum 203019 Nov/Jan 4.23 Oct revision 3
```

Per-hunk checks, summarised from the script's output (not verbatim): every added line has no non-ASCII character and no em or en dash; the only codes in the model-found-bugs and physical-authority additions are LH048 and LH050 inside link targets; the day's line has no code and no -ize, -yze or -izing spelling.

The monthly figures are as read in the kept English body; the sum and ratio match the checkpoint's (not used by the new sentence, which cites only 31,769). LH068's poll fields were read directly from the five meta.json, qualifying.csv and requests.csv files as listed above. `node site/content-check.mjs`: "site/this-week.md, site/learned.md and the records' notices and headers: nothing to report", exit 0.

## Findings

### Must fix

1. **investigations/model-found-bugs.md, In short.** "A second study" is wrong in count: the In short has already described the core watch's interim record and "our reviewed timeline", a separate study with its own brief, and the page lists four studies. Replace

   "A second study follows the five attack chains in Anthropic's October post:"

   with

   "Another study follows the five attack chains in Anthropic's October post:"

   Nothing else in the sentence changes.

### Optional

1. Model-found bugs: the study follows how the flaws behind the chains are rated, not the chains themselves, and one chain has no identifiable flaw. If wanted: "Another study follows the flaws behind the five attack chains in Anthropic's October post". The current wording is not wrong at headline level.
2. Physical authority: "Ukraine's Ministry of Defence's notice" stacks two possessives. If wanted: "A notice of 8 December from Ukraine's Ministry of Defence, read on 9 December and not yet reviewed, claims ...". Also, the page body ("Where it stands") never mentions the ministry's monthly notices, so "like its earlier notices" has nothing on the page to point to; one unreviewed line there, or a link to LH050.md's Context series, would give it a home. Not required for the In short.
3. This week: the day's line is now 44 words. If a later line needs room, "to our requests" is the clause R-0285 judged optional for a line labelled Unreviewed.
4. LH068 brief: the In short's label still reads "(added 8 December 2026; not part of the protocol)" while it now states a fact of 13 December. "(added 8 December 2026, updated 13 December; not part of the protocol)" would date it. The sentence will also need updating at each later change, or a softer "so far" form that the poll rows carry.

## What was not checked

- No web page was read; every claim was checked against retained files and records only.
- notes/writing.md was not opened, so the In short guidance there was not applied beyond AGENTS.md, the This week header rules and earlier rulings.
- LH048's figures were taken from its released record's In short, header and Answer; the digest, tables and read logs were not reread, and nothing was recomputed for LH048.
- LH044's classes were taken from read 5's checkpoint and R-0285's computation; the response bodies were not opened.
- The edit to proposals.md and the untracked editor visit note were not reviewed. The rendered pages were not built or viewed.
