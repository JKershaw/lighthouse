# R-0326: evidence review of LH035 record 0.4 and its notices

**In short.** ClickPy belongs in the count, and every quotation and date behind the change checks out. But by the same standard two more rows belong, both on evidence Lighthouse already held, so the count is 14 of 48, not 12. "At least 12" is true but would need correcting again. "Correction" is the right label. Three things must be fixed before release.

**Reviewer.** A review subagent in Claude Code, Opus 5.6 (claude-opus-5-6, as its harness reports), 23 December 2026. It wrote none of the change.

**Read.** The diff; all 48 rows; the retained November pages, by keyword search with passages read; LH003's and LH011's sources; the clickpy clone's history; and, once each at about 15:14 UTC through lh_fetch.py, the seven logged pages, plus docs.deps.dev at 15:15. All answered 200.

**Checked and right**
- Every quotation in facts.md and the four rows. Two sit across links or markup in the source.
- Commit aa63ba5, 1 November 2023, is the only one that adds or removes the export sentence or the query; both stand at eefe227 (28 September 2026).
- ClickPy's front page was the only ClickPy page in the fetch logs. Its text names no source, though it links the repository.
- LH011's sources call ClickPy "a copy of PyPI's download table".
- recount.py reproduces its output; build.py leaves sources.md unchanged; the layer counts stand.
- No counted row is wrongly in.

**Must fix**
1. **Two rows are missing from the count** ([check](../studies/LH035/review/r0326_check.py), [output](../studies/LH035/review/r0326_check_output.txt)).
   - CVE List (I31) draws on CISA's catalogue (I30). Its README, held raw since 6 November, says CISA's container adds "Known Exploitable Vulnerabilities (KEV) catalog data" to CVE records.
   - Open Source Insights (I29) draws on OSV (I32). Its documentation page says it indexes "the security advisories from OSV"; LH003 recorded this on 26 September.
   - Add both and say "at least 14" in every place, or state a rule that leaves them out and still keeps GitHub's and NVD's rows in.
2. **The 0.4 note's account of the miss** covers ClickPy only. It should add these two, one of them missed on a page the survey had read. "Only these four rows were looked at again" then needs changing.
3. **Certainty differs between surfaces.** The record's In short, Answer and Limits, and the article's Corrections line, give a flat count; the notices, summaries and programme.md say "at least". Use "at least" throughout.

**Optional**
- "By their own pages" in the article doesn't fit ClickPy's README as the record's wording does.
- "Since November 2026" for Shadowserver's scans is inferred from "recently" in a post of 25 November; date it to the post.
- "Has since 2023" rests on commit dates, which don't show when the repository became public.
- observations.md still cites record version 0.3.
- The article's Sources line omits 23 December.

**Other surfaces.** README.md, investigations/, site/, observations.md and the figure don't give 11. The knowledge-lineage overview does, from a frozen, dated input, so it was left alone.

**Research safety:** clear.

**Not checked.** Pages the survey never read for the other rows, so 14 is also a floor. EPSS's inputs beyond its FAQ, the count of 17 rows stating no limit, and the site build were not checked either.

## Resolution, by the driving session

All three must-fix points taken: I29 and I31 are counted, "at least 14" stands on every surface, and the version 0.4 note explains all three misses. The optional points are taken too. The check script's kept output describes the draft as reviewed, before I29 and I31 were added to recount.py.
