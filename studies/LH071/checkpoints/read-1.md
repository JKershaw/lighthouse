# LH071 first read, 26 December 2026: totals

**Observation, unreviewed and not interpreted.** The brief holds interpretation of these totals until the second read (12 to 18 January 2027). Nothing here is a finding. Run 2026-12-26T141000Z-anthropic-watch (Watch, Claude Code on Claude Opus 5.5), row LH071-read-1, under protocol 0.1 of [the brief](../brief.md). Reads ran on 26 December 2026, after the claim at 14:11 UTC and before 14:20 UTC; the ten notices were read between 14:13:37 and 14:16:36 UTC (from the list).

## How it was read

- Three collector subagents (Sonnet), one for UK rows 1 to 12, one for UK rows 13 to 23 and one for the eleven German universities. Each ran one standard-mode web search per university with the brief's fixed wording. Each read at most three pages per university, on its own domains, in the order the results came back, through [scripts/read.py](../scripts/read.py). That script asks scripts/robots_gate.py in its default strict mode before each fetch and before each redirect. It never writes a page body: extracted text went only to the session's scratch space outside the repository.
- 34 searches and 69 page-read attempts: 52 answered 200, 4 answered 404, 4 answered 403, 1 failed on the network, and 8 were not fetched by the gate. Of those 8, some hosts' robots.txt refused the page; others had a robots.txt that couldn't be read or was too large, which the gate also treats as not fetched. Robots.txt fetches aren't counted.
- Ten pages were judged to state IT arrangements for this break. Two coder subagents (Opus) coded the same ten texts in this session, each without seeing the other's codes. The texts were given opaque numbers, not university names, and each coder handed back codes only in its final message, so nothing was written to a file.
- **Not part of the record:** the extracted texts, the collectors' per-university working logs and the item-to-country map were held in the session's scratch space while coding ran. They were deleted before this commit. As the brief says, a later reviewer can check the addresses, the rules and the arithmetic, but not each code.

## Totals

Outcome, by university:

| | UK (23) | Germany (11) | Together (34) |
|---|---|---|---|
| closed | 0 | 1 | 1 |
| narrowed | 0 | 1 | 1 |
| kept up | 4 | 0 | 4 |
| no service detail | 3 | 1 | 4 |
| none found | 11 | 3 | 14 |
| refused (robots.txt) | 4 | 3 | 7 |
| walled (challenge, 403, 429, login) | 1 | 2 | 3 |

- **Reasons**, for the two closed or narrowed notices: none given, 2. **AI named:** 0 of 2.
- **Agreement between coders:** outcome 10 of 10, AI named 10 of 10, reasons 2 of 2. Nothing needed settling.
- **The brief's half-frame rule applies.** Six notices with service detail were found (closed, narrowed or kept up), fewer than 17. Under the brief, how common withdrawal is counts as inconclusive, and only these counts are given, with no bounds.
- **Addresses:** the ten notices are in [data/read-1/notices.csv](../data/read-1/notices.csv), sorted by address. Each has its read time, status, the SHA-256 of the bytes received and the SHA-256 of the extracted text that the second read compares against. The list carries no code.

## Rules applied, and departures

- **Unknowns.** All three unknown codes are unknown, never "no withdrawal". Where no notice was found and a read had been refused or walled, the university is counted refused or walled, after whichever came first, rather than none found. Collectors differed on this, so the rule was set here for all 34. It moved three universities out of none found. A robots.txt that couldn't be read or was too large is counted as refused. This changes no known count.
- **Status pages.** Collectors skipped on-domain search results that were service status or incident pages, under the brief's "no status probe". They weren't counted as reads. One of these skips left a university with no further on-domain result.
- **PDFs.** read.py extracts no text from PDFs. PDF results were counted as reads and could not be assessed, so a notice published only as a PDF would be missed. One PDF was cut at the script's 8 MiB limit.
- **One read beyond the rule.** On one host, a third read went out before the collector saw that the second had answered 403. The brief says a 403 ends reads on that host. That university is counted walled, and the extra read found no notice.
- **One read possibly made twice.** A wrapper-script collision between two collectors may have sent one PDF request twice. Its log line was reconciled.
- **Search summaries.** The search tool returns its own summary of what result pages say, including pages of other universities. The collectors saw these and recorded none of them. The coders didn't see them.
- **Borderline calls.** Collectors and coders flagged four borderline calls, on whether a page states IT arrangements for this break or on which outcome applies. Both coders coded each of them the same way. They aren't described here, because a description could tie a code to an address in the list.

## For Research

- Some addresses in the list describe their own content in the URL itself. With per-country totals this small, that could let a reader guess a code for the withdrawal side. It can't single out a university that kept services up. The brief requires the list, and the second read needs it to outlive this container. Research may want to weigh this when the record is written, which is to name no university.
- The half-frame rule decided the reading before coding began: only ten notices of any kind were found.
- Spend: about 3.90 USD at list rates (collectors 1.06, coders 0.88, driver about 1.95). That is under the brief's $6 alert for the first read.
