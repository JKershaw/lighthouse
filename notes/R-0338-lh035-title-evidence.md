# R-0338: evidence review of LH035 record 0.5 and the map piece's corrected title

**In short.** Not cleared yet: one wording fix is needed, in three places. The new claim holds on all ten layers, and the old one is fairly described as not shown.

**Reviewer.** A fresh subagent in Claude Code, Opus 5.6 (claude-opus-5-6, as its harness reports), 24 December 2026.

**Checked**
- **Ten layers.** I read all 48 rows' limits, blind spots and paper notes, and searched the retained pages by keyword for claims of completeness. No instrument claims, and no paper shows, a view of its whole layer. The nearest are Censys's superlatives ("most exhaustive collection") and EPSS scoring every published CVE, which isn't all exploitation. Cloudflare's sentence is about what issuers must do, not how complete the logs are.
- **17.** The script reproduces its output. My own count from the rows gives 17, and by layer 1, 3, 2, 0, 2, 2, 0, 6, 3, 3.
- **Quotations.** Both are verbatim and fairly used. The logs' page states no limit on coverage. L07 and L11 measured names and domains, as the piece says.
- **Elsewhere.** README, about.md, the investigations and the figure's text don't state the old claim. The knowledge map's stored snapshot does, but live builds withhold it once its source changes, by its maintenance note.
- **Agreement.** Versions, dates and wording agree across the five files.
- **Research safety.** The disclosure bundle clears.

**Must fix**
1. **What the logs miss is partly known.** The record's Answer says "on certificates nothing read says what the logs miss". Its own source L07 found the logs held 52 per cent of the names in 19 country-code zones. What's unknown is which certificates they lack.
   - LH035.md, Answer: "on certificates nothing read says which certificates the logs miss, or how many".
   - LH035.md, Certificates finding, for "So what the logs miss is unknown here, not shown to be something": "So how many certificates the logs miss, if any, is unknown here".
   - programme.md, for "what the certificate logs miss is unknown": "how many certificates the public logs miss, if any, is unknown".

**Before release**
- The colophon gives version 1.3 but not who wrote or reviewed it, and the record's header says 0.5 is unreviewed. Complete both.
- site/sections.md's line for the piece mentions only the 23 December correction.

**Optional**
- Notices: "17 of them, by our reading, don't say". The body gives 14 to 18 by other readings.
- glossary.md links the piece by its old title.

**Not checked**
- The papers themselves: only the quotations in literature.json are kept.
- Anything online, pages held only as extracts, or a site build.

## Resolution, by the driving session

All three wordings changed as asked, the colophon and record header completed, "by our reading" added to both notices, and site/sections.md and glossary.md brought into line.
