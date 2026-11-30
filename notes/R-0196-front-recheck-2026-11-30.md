# R-0196: recheck of the front page's This week edits, the AGENTS.md line and two openings, 30 November 2026

**In short.** A fresh agent read once what the editor wrote in response to R-0195 (the `today:` line, the four new This week items dated 29 and 30 November, and the AGENTS.md sentence on the two closed PHP watches), plus two openings changed the same day (the LH050 record's and the model-found-bugs investigation page's), against the records and reading they rest on. Every figure, date and attribution matches its source, and no must-fix was found. Two optional wording points on the `today:` line are listed below. This is one reading, not a chain; nothing was edited in the checked files.

Checker: a Claude Code subagent on Opus 5.5 (`claude-opus-5-5`), 30 November 2026, reading the working-tree diff (`git diff`) and the files named below; no network request. R-0196 was the next free number (R-0195 the last in notes/).

## site/this-week.md

**`today:` line** (studies/LH058/readings/2026-11-30.md, unreviewed). Text: "Our weekly read of November's big outages found no new cause from any operator, though several of their pages couldn't be read. A White House release of 18 November says they were separate incidents caused by companies patching vulnerabilities, and gives no evidence. Unreviewed."

- "found no new cause from any operator": true. The reading found no operator document on the routes read; O1 (Microsoft) is carried unchanged from 23 November, so "new" keeps it honest. R-0195's must-fix is resolved; the editor's shortening, which drops the explicit Microsoft clause, still reads correctly because "new" implies earlier causes may stand. ok.
- "several of their pages couldn't be read": O2 a wall, O5 and O7 script-only, O6 not fetched by the gate; O3 and O8's operator routes not checked. ok.
- White House release of 18 November, "separate incidents caused by companies patching vulnerabilities": claims ledger C1, in the White House's own voice, evidence "none stated". Attributed; "gives no evidence" matches. ok.
- Optional 1: the release says "patching vulnerabilities and upgrading outdated systems". Dropping the second half narrows the claim towards the one the study tests. Suggested: "...caused by companies patching vulnerabilities and upgrading outdated systems, and gives no evidence."
- Optional 2: "they" takes the release's scope ("the recent tech outages") to be our list of eight; the release names Microsoft, the FAA and the banks. Acceptable for a front line; "says the recent outages were separate incidents..." would be exact.
- "Unreviewed." matches. ok.

**2026-11-30, Linux flaw's score** (studies/LH036/LH036.md 0.3, In short line 13, Measure 1 line 47). 0.00777 to 0.8213 on 21 November, 0.78 to 82.13 per cent; comparison flaw 0.00289 to 0.00591 the same day (factor 2.045, "doubled" fair); "a statistical model's forecast and not a report that anyone has exploited the flaw"; "nothing we read says why either score moved". Attribution to Anthropic ("says") matches the record's "Anthropic said on 27 October". "unrelated" is gone and "either" is in. ok.

**2026-11-30, CISA and Palo Alto** (studies/LH031/LH031.md 1.0, In short line 15, Answer, Findings 4, recheck R-0194 entry). CISA's own date of 26 October for the two emergency flaws; CVE-2026-115560 absent at all 31 reads, the last on 30 November; "isn't evidence that it hasn't been exploited". The vendor's revision history bounds fixed builds from above only and doesn't settle whether a fix or mitigation existed when Dream Research says one network's devices were rooted on 23 and 24 October. "Firewalls" fits: the R-0194 recheck gives Dream's own words as "firewalls and management servers". The break-in is attributed to "one research firm", not stated in our voice; the "its firewalls" ambiguity is fixed. ok.

**2026-11-30, NCSC-NL list** (studies/LH032/LH032.md 1.0, In short line 3, Answer lines 25 to 29). "touched by", median 108.8 hours (4.5 days) across the 219 entries that ever recorded a fix, last change 19 November, 211 Vulnerable for the first flaw (209 for the second; the item's 211 follows the record's In short). The added limit matches the record's sentence "not when vendors shipped or customers installed anything". ok.

**2026-11-29, WPPConnect** (studies/LH053/LH053.md 1.0, In short line 14, Answer lines 20 to 23, line 28). 398 fetches of 2.4.1 on 15 and 16 November; fetches of both versions after deprecation; malice attributed ("reported as malicious"; StepSecurity's and OSV's account in the record); "a fetch isn't an install" matches line 28. ok.

**Form.** No em or en dash in any added line; no LH, R or P code or file name in the item text; British English ("centre"); percentages written with % as in the block's other items. Newest first; the 29 November item sits above 28 November. ok.

## AGENTS.md, "Where software updates go"

"LH037 keeps reading ...; two PHP watches closed on 30 November with reviewed records 1.0, no piece: CISA's catalogue (LH031) listed the two emergency flaws on 26 October and never the third while read, and the vendor's own revision history dates Palo Alto's fixed builds only from above, so can't set them against reported break-ins; NCSC-NL's list (LH032) recorded half its fixes within about four and a half days of PHP's release and stopped changing on 19 November with 211 entries still vulnerable". Both of R-0195's optional points were taken; every clause matches the records as above. Internal codes are allowed in AGENTS.md. ok.

## studies/LH050/LH050.md, In short (line 18)

"In this reviewed interim record (version 0.1, 16 November)": matches the header (version 0.1, date 2026-11-16, status reviewed interim record cleared on 16 November by R-0073, R-0074, R-0075). "A reader account drawn from it was released on 28 November": releases.md line 5 (28 November 2026, articles/armed-robots-who-decides.md, version 1.0, "from studies/LH050 (record 0.1, reviewed 16 November)" and the unreviewed conference reads) and the article's front matter (published 2026-11-28, status released). Dropping "the reviews' corrections get a fresh recheck" is right: the recheck R-0075 is done. "a final record follows" is consistent with the weekly watch to 24 December. The rest of the opening is unchanged. ok.

## investigations/model-found-bugs.md, In short

Checked against the page's line 42 and studies/LH036/LH036.md. "reviewed interim record, to the read of 30 November": the record is 0.3 to that read, reviewed and rechecked (line 19). Score 0.78 to 82.13 per cent on 21 November, comparison flaw doubled the same day, nothing read says why either moved: matches. "CISA's catalogue of 27 November still didn't list the flaw": the record's line 21 (version 2026.11.27, released 27 November, read 30 November). "By 30 November every affected Ubuntu release and Debian's security channels carried a fix": matches line 42 and the record's line 23 (every affected Ubuntu release, 7 of 7; every Debian suite listed fixed except bookworm's point release, so "security channels" is the right scope). Claims are attributed to Anthropic ("says"); the forecast caveat is kept. Consistent with line 42 at the same certainty. ok.

## Must-fixes

None.
