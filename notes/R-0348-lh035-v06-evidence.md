# R-0348: evidence review of LH035 record 0.6 and the map piece's notice of 26 December

**In short.** Not cleared yet: three wording fixes are needed. The quotations and sums hold against the primary pages. What needs fixing is what the 9.5 per cent is a share of, one "only measurement" that isn't, and an announcement written as though it had happened.

**Reviewer.** A fresh subagent in Claude Code, Opus 5.6 (claude-opus-5-6, as its harness reports), 26 December 2026.

**Checked**
- **Pages.** I read all seven addresses in the readlog once each, 15:14 to 15:15 UTC, through scripts/lh_fetch.py. All answered 200, and every hash matches the readlog. On CISA's catalogue page I searched only for the results line and the row's quoted phrases.
- **Quotations.** I matched 24 quoted phrases from the changed rows, facts.md, the record and the piece. All are on the pages. The catalogue shows 1,867 results. The FAQ and documentation page of Open Source Insights don't mention the change.
- **Arithmetic.** l04_coverage.py reproduces its output. My own script, from my own copy of the tables ([code](../studies/LH035/review/r0348_l04_check.py), [output](../studies/LH035/review/r0348_l04_check_output.txt)), gives 9.50, 3.04 and 15.89 per cent. Two loose ends in the paper don't change them: the zone scan has 5,179 more certificates in Table 1 than in Table 7 (at most 3.25 per cent), and the passive monitor is left out of the total (at most 16.3 per cent).
- **CISA's row.** The change from "no fix yet" to "no clear remedy yet" is right. The page accepts mitigations and removing the product.
- **Other pages.** README.md, about.md, glossary.md, investigations/ and essays/ don't contradict the change. The essay that cites Open Source Insights uses its freshness, which still stands on its FAQ.
- **Title and summary.** Both hold. The 2016 gap supports them for that year only, as the record says.
- **proposals.md.** L-0342 and L-0349 were updated while I was reviewing, and agree with the record.
- **Harm.** Nothing here claims harm or compromise in Lighthouse's voice.

**Must fix**
1. **The logs were one of the methods.** The 17 million includes everything in the logs, and 40 per cent of it was seen only there. The notices read as if the certificates were gathered separately and then looked up in the logs. Counted that way the gap is about 16 per cent, not 9.5.
   - articles/who-watches-the-internet.md, notice, "gathered about 17 million valid certificates by several methods, around the start of September 2016, and twelve logs held all but 9.5 per cent of them": "gathered about 17 million valid certificates around the start of September 2016, from twelve public logs and several other sources. The logs held all but 9.5 per cent of them."
   - Same file, Certificates, "9.5 per cent of those its authors found": "9.5 per cent of those its authors found, in the logs or elsewhere".
   - articles/short/who-watches-the-internet.md, "lacked 9.5 per cent of the valid certificates its authors had gathered": "lacked 9.5 per cent of the valid certificates its authors had gathered from the logs and elsewhere".
   - LH035.md, Certificates, "seen by the methods it compared": "seen by the methods it compared, the logs among them".
   - programme.md, "found they lacked 9.5 per cent then": "found they lacked 9.5 per cent of the certificates its authors saw then". It gives no denominator now.
2. **It isn't the only measurement of what the logs lacked.** LH035.md's Answer says "the one measurement of what the logs lacked is from 2016". The record's own paper L07 measured names in 2023 and found the logs held 52 per cent. R-0338 fixed the same slip.
   - Answer: "the one measurement read of which certificates the logs lacked is from 2016".
   - Corrections, version 0.6, "the one measurement found of what the logs lack": "the one measurement read of which certificates the logs lack".
3. **An announcement is written as an event.** The post of 4 December says what will stop, and nobody checked that it did.
   - LH035.md, Software supply, "One row on this layer has since narrowed, by its own account": "One row on this layer has since said it would narrow".
   - instruments.json, I29 blind spot, "Since 14 December 2026, by its own account, what versions": "From 14 December 2026, if it did as it announced on 4 December, also what versions". Then rebuild sources.md.

**Before release**
- The piece's colophon still holds "REVIEWS_PENDING", and the record's `reviewed:` line stops at 0.5.
- site/sections.md's line for the piece mentions the two corrections but not this notice.

**Optional**
- Article notice, second item: the post also says existing graphs stay on the site and API only until 20 May 2027. A reader who uses the map would want that: "Graphs it has already made stay on its site until 20 May 2027."
- LH035.md, Certificates, "are in neither count": three shares are given, so "are in none of these counts".
- LH035.md, Certificates: the paper says its figure for the logs and Censys together, over all certificates on the internet, "is overestimated". One clause would show that its authors saw this limit too.
- LH035.md, Method, "one failed with HTTP 503": add "(L04, read on 26 December 2026)".

**Not checked**
- Whether Open Source Insights stopped on 14 December, and whether Packagist has begun hosting files. No data were read.
- How many certificates the logs miss today. Nothing read says.
- The paper's figures beyond its own tables, which agree with one another except as noted.
- Papers L07 and L11, which I read only through the record.
- The figure, which is unchanged.

## Resolution, by the driving session

26 December 2026. All three must-fix items are taken, in the proposed wording or close to it, and sources.md was rebuilt. Of the optional ones, the date existing graphs stay up, the "none of these counts" wording, the paper's own overestimate and the note in Method are taken.
