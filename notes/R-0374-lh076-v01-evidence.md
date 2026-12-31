title: Evidence review of LH076 record 0.1, how many European data-protection authorities publish monthly breach counts
kind: review note
date: 2026-12-31
reviewer: a fresh Claude Code review subagent, Claude Opus 5.6 (claude-opus-5-6) as its harness reports it, not independently checked. Model disclosure: the coder, the writer and this reviewer all run on Anthropic's models
reviewed: studies/LH076/LH076.md version 0.1, at commit 605f4e9
verdict: six passages must be fixed; no class changes and the study still stops

**In short.** The counts in the record can be reproduced, and none of the six authorities whose pages I read needs a different class. Six passages need mending. The plainest error is about Spain: its index does list a report for September 2025, so 23 months are held, not 22, and the two reports already opened print a total for every one of them. The others overstate what the search tool failed to return, leave out Iceland's plan to publish monthly, or leave out of the opening that Spain was coded after the spending stop. I am another copy of the model that wrote the record, so my agreement isn't independent confirmation.

## What was checked, and how

- **Recount.** [recount.py](../studies/LH076/review/recount.py) reads the four data files and shares no code with the study's scripts; its output is [recount.txt](../studies/LH076/review/recount.txt). It agrees on: the classes (1, 0, 7, 6, 17) and every name in the table; 1 found and 7 if every unread one published; 0 found, and 16, 17, 17 or 18, for a stop after the 20th, 19th, 18th or 17th authority; 93 searches, 39 requests and 28 answered with HTTP 200; 62 limited searches, 1,029 results, 193 on the domain (18.8 per cent) and 27 with none; and both lists of nine. No authority had more than four requests, each had three searches, and the logged times run from 14:15:06 to 14:35:25 UTC.
- **Replay.** `tally.py census` and `reach.py` reproduce the printed figures; `reach.py` matches [reach.txt](../studies/LH076/data/reach.txt) exactly.
- **Primary pages.** Eight one-off requests through `read.py`, listed below. PDFs were read with `pdftotext`; I also looked at the pages of the Luxembourg, Estonian and Belgian reports that carry breach charts. The bodies were deleted afterwards.
- **Text.** Every sentence of the record against the brief, amendment 1, the checkpoint and the data, and P-0086 against the record.

| Page | Read (UTC, 31 December 2026) | Status | SHA-256 | Same bytes as the census read |
| --- | --- | --- | --- | --- |
| https://www.aepd.es/derechos-y-deberes/cumple-tus-deberes/medidas-de-cumplimiento/brechas-de-datos-personales-notificacion/notificaciones-de-brechas-de-datos-personales | 15:14:12 | 200 | d2d626f203421772902521b7193ba99067f132719f197fbde0cbae5dd5a701ed | yes |
| https://www.aepd.es/documento/informe-brechas-noviembre-2026.pdf | 15:14:15 | 200 | 0686c24f3e4fea2c84833817e3ddcf150dae10b3324e998896b8028c38e1057c | yes |
| https://www.aepd.es/documento/informe-brechas-octubre-2025.pdf | 15:14:19 | 200 | 9aa9bfb3cb2a9410dc353cc5470c3f400cecbed32f981cd89477bc18a645a697 | yes |
| https://www.datatilsynet.dk/sikkerhedsbrud/statistik-over-brud-paa-persondatasikkerheden/antal-anmeldte-brud | 15:14:22 | 200 | 0d69aa14566c10530599ee9fef31b262d3bf4df5f97aad75daac88c17f3719f4 | no, same length |
| https://www.data.gouv.fr/datasets/5cd42a86634f4147a23df1be | 15:14:27 | 200 | 2823303534fa1127d9cb3c7f0ddb5b896e00c629ee29caab967b8cefa79d3472 | no, one byte shorter |
| https://cnpd.public.lu/dam-assets/en/publications/rapports/cnpd/cnpd-rapport-annuel-annexes-2025.pdf | 15:14:58 | 200 | c7de78e81ed0d48206aef3c509bfc4ae7ca0d3dff57572dfd52fd9b5d5b6fc32 | yes |
| https://aastaraamat.aki.ee/sites/default/files/aastaraamat-2025/AKI_AR2025_VEEBI_korrektne.pdf | 15:15:03 | 200 | fa2f8ecaf93167865c86c9735fa8a6b410dbe17c1767fc7b49a8b059cf87b312 | yes |
| https://autoriteprotectiondonnees.be/publications/rapport-annuel-2025.pdf | 15:15:08 | 200 | 84a0c71ad3823b39b3c4d6f2d6d51661fb924de5631a76e643735cc28c21d2aa | yes |

**What the pages show about the classes:**

- **Spain, "monthly": holds, on firmer ground than the record gives.** The October 2025 report's table prints January to October 2025 and the November 2026 report's prints November 2025 to November 2026. A footnote in each says the figures are all notices received by any channel. The class therefore doesn't need the index rule.
- **287 or 289.** The October 2025 report prints 289 for October 2025, three times. In the November 2026 report 287 is February 2026, and October 2025 isn't in the table. The brief's 287 came from a scout's reading of the October 2026 report, which I didn't open. It may be a misreading or a later revision.
- **Denmark, "unreadable": holds.** The page says monthly data appear one month after the month ends. The chart is an embedded report on the other address, and no figure is in the page.
- **France, "unreadable": holds.** The page says each notification in the dataset corresponds to a specific case, but shows neither columns nor a preview.
- **Luxembourg, Estonia and Belgium, "other counts": hold.** I found yearly totals only; Luxembourg adds an average per month.

**The brief's order of classes.** "Unreadable" comes before "none found", and was applied that way. Austria, Poland and Lithuania had no page that could be read; Denmark, France and Iceland had a likely page that couldn't be. Germany's failed request was for a press-release index, and another of its pages was read, so "none found" is right. The seven "other counts" fit. Ireland and Slovakia fit no class exactly (item 4).

## Must fix

1. **Spain's index has September 2025.**
   - Passage: "Its index lists a report for every month from January 2025 to November 2026 but September 2025, 22 in all. Two were opened, and by the brief's rule the rest count as held. The report for November 2026 also prints a table of monthly totals from November 2025."
   - Evidence: the index links "Informe de notificaciones de brechas de seguridad durante septiembre de 2025" at `/documento/informes-brechas-septiembre-2025.pdf`. That address has "informes" where the others have "informe", which may be why it was missed. The page has the same hash as in the census, so it hasn't changed since. The two opened reports print all 23 months between them.
   - Proposed: "Its index lists a report for every month from January 2025 to November 2026, 23 in all. Two were opened, and between them their tables print a total for each of the 23 months. (The census first said 22, missing September 2025, whose address is spelt differently; the evidence review found it.)"
   - Also correct `months_held` and the note in `census.csv`, with a dated line in the checkpoint. The class and the gate don't change.
2. **The opening leaves out the late stop.**
   - Passage, In short: "We found one, Spain's." Passage, Answer: "(observation, by the brief's fixed search)".
   - Evidence: by the brief, the search should have ended before Spain, and the count by its own rule is 0. A reader of the opening or the answer alone wouldn't learn that, and "by the brief's fixed search" suggests the rules were kept.
   - Proposed, In short: "We found one, Spain's, and only because the search ran past its spending limit; stopped on time, it would have found none." Proposed, Answer: "(observation, by the brief's search steps, but after its spending stop; see Method)".
3. **Sweden's statistics did come up.**
   - Passage: "Of the four authorities we already knew had spoken of a rise, only Spain's statistics came up on its own site."
   - Evidence: `searches.csv` has Sweden's own statistics reports for 2019 to 2022, and the coder read the 2019 one. Austria's 2025 annual report came up too, and couldn't be read.
   - Proposed: "Of the four authorities we already knew had spoken of a rise, only Spain gave us figures for these months. Sweden's own reports came up only for 2019 to 2022, Austria's 2025 report came up but couldn't be read, and nothing came up on the Dutch authority's site."
4. **Ireland and Slovakia: pages came up and weren't opened.**
   - Passage: "We don't know whether the pages don't exist or the search tool didn't return them."
   - Evidence: this follows a list of nine with no page read. For seven of them nothing on the domain came up. For Ireland 2 pages did and for Slovakia 13, among them Slovakia's annual reports up to 2024. The coder judged them outside the window and opened none. The brief's "none found" needs either no page of the authority's own, or pages that were read and give no count, so these two fit neither part.
   - Proposed: "For seven of the nine, nothing on the authority's site came up, and we don't know whether the pages don't exist or the search tool didn't return them. For Ireland and Slovakia pages did come up, but the coder judged from titles and dates that they fell outside these months and opened none. The brief's classes don't quite cover that case; we left the code as it was."
5. **Iceland's plan to publish monthly is missing.**
   - Passage: "Two of the six we couldn't read look likely to hold monthly figures, though we saw none".
   - Evidence: `census.csv` quotes a 2021 page of Iceland's authority saying it planned to publish the statistics monthly from 1 March 2021. Its "statistical information" page then answered 404. That is direct evidence of an intention, and stronger on "monthly" than anything the French page says. I took the quotation from the census and didn't reopen the page.
   - Proposed: "Three of the six we couldn't read may hold monthly figures, though we saw none", with a third bullet: "*Iceland's* authority said in 2021 that it planned to publish its statistics monthly from March that year. Its statistics page wasn't found at the address the search gave, so we don't know whether it did." Then drop Iceland from the sentence after the bullets.
6. **The count of results on the domain understates the reach, and the record doesn't say so.**
   - Passages: "193 (19 per cent) were on that domain, and 27 of the searches returned none that were. For nine authorities no search returned any page on the domain we had listed." In short: "only about a fifth of the results of our site-limited searches came from the site we asked for".
   - Evidence: `reach.py` says in its own notes that other addresses of an authority aren't counted. Luxembourg's and Liechtenstein's own pages came up at cnpd.public.lu and dss.llv.li, and one of each was read. Both are among the nine. With those two and a second address each for Belgium and Sweden counted, it is 205 of 1,029 (20 per cent), 24 searches with none, and seven authorities (post hoc, in `recount.txt`).
   - Proposed, after "the domain we had listed": "Two of the nine, Liechtenstein and Luxembourg, did come up at another address of their own, which this count leaves out; counting such addresses makes it 205 results (20 per cent) and seven authorities." The opening can stay.

## Optional

- **287 and 289: worth a sentence, since the checkpoint left it to the record.** "The brief gives 287 notices for October 2025; that month's own report prints 289. The 287 came from a later report that this study didn't open."
- **What Spain counts.** Its totals include notices that add information to an earlier one (265 of the 1,692 sent by web form in November 2026). A line would help anyone who uses the series.
- **France.** The page says notices from the three months before production are left out, and the file is named for 30 June 2026. So even a readable file wouldn't have covered autumn 2026. This belongs in P-0086's limits too.
- **"28 of them answered".** Three more answered with an error (403 or 404). "28 of them returned a page" is exact.
- **"It crossed the line between the 17th and the 20th authority".** This is an estimate from two methods, and the second priced the pass at $7.61. "By our estimate" would do.
- **"Nobody checked the coding a second time".** Now that this review has read pages behind six codes (Spain, Denmark, France, Luxembourg, Estonia, Belgium), the next version could say so. The sentence that 0 of 31 had the brief's own check stays true: I knew the codes and repeated no search.
- **Limits, second gap.** "nor were figures an authority's data feeds on others' sites" is hard to follow, and the Dutch tables did come up in the searches. "Figures that others publish from an authority's data, such as the Dutch statistics office's tables, were left out" is clearer.
- **"The authorities' December statements were read before this study".** Austria's was known only from a secondary account, by the brief.
- **P-0086.** It describes LH076 accurately. "Nine authorities had no result on their listed domain" could take the addition in item 6. Its design should also fix the gap in item 4: what to code when pages come up and aren't opened.
- **Investigation page.** An uncommitted update to its LH076 entry, seen while this note was being written, already calls version 0.1 "reviewed". That should wait for the reviews and name the version that resolves them. I didn't review the rest of that text.

## The two breaches of protocol

- **They are told fairly under Method and in amendment 1.** The amount, the point where the line was crossed, the brief's own reading and the fact that the choice was made knowing both results are all there. The fault is only in what the opening and the answer omit (item 2).
- **Keeping the late codes is defensible.** The gate closes either way, both readings are given, and dropping the codes would hide a series that exists. It is still a choice made after the outcome, and the record says so.
- **Skipping the check is defensible as a matter of money, and its cost is stated.** The record says the check could have found more series, and even four. That is the right caution: the stop rests on what one search found.

## Not checked

- The other 25 authorities' pages, including the four other "other counts" and all 17 "none found". For those I checked the codes only against the notes and logged addresses.
- Spain's October 2026 report, so where 287 came from is open; and whether the other 21 reports on the index open.
- The cost figures and the point where $3.50 was reached, taken from the checkpoint.
- The search results themselves. No search was repeated.
- The December statements by authorities, which the record takes from earlier runs.
