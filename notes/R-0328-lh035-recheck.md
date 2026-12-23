# R-0328: recheck of LH035 record 0.4 and its notices

**In short.** Not cleared as it stands, for one phrase in the record's table. The CVE List row (I31) now says CISA's exploited-flaws data is added to CVE records, yet its blind-spot column still says the list can't see "anything about exploitation". Change that phrase in instruments.json, rebuild sources.md, and it is cleared without another reading. The pieces, the notices and the count are sound.

**Reviewer.** A fresh subagent in Claude Code, Opus 5.6 (claude-opus-5-6, as its harness reports), 23 December 2026.

**Checked and right**
- Every must-fix point in R-0326 and R-0327 is resolved.
- "At least 14 of the 48" agrees across both pieces' summaries, notices and bodies, the record, programme.md and proposals.md. recount.py's table has 14 rows and its output matches the kept file.
- Evidence was already held for all three: the CVE README of 6 November names CISA's catalogue data; LH003's table names OSV advisories, read 26 September; LH011's sources call ClickPy "a copy of PyPI's download table".
- Versions and dates agree: full piece 1.2, short form 1.1, record 0.4, all 23 December. Version 0.3 is at commit c0b718f, as stated.
- corrections.md's notice list is generated from the pieces, by its own account, so it needs no hand edit.
- build.py left sources.md unchanged before my edits.

**Research safety:** clear. The change adds public documentation facts, with no hosts or methods; no scope review is needed.

**Changed**
- LH035.md header: "0.4 not yet reviewed" became "0.4 (R-0326, R-0327, R-0328)".
- instruments.json, row I29: added https://docs.deps.dev/ to its pages, and the review's read of 23 December to how it was read. sources.md was rebuilt; no count moved.

**Not checked.** The live pages and ClickPy's commit history (no network), so the quotations of 23 December rest on facts.md and R-0326. The site build and the generated corrections line were not run.

## Resolution, by the driving session

Done as asked: I31's blind spot now reads "exploitation beyond what CISA's catalogue data, added to its records, lists", and sources.md is rebuilt. That meets the note's condition, so version 0.4 and the notices are cleared.
