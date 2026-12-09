# R-0279: recheck of what the editor wrote after R-0278, 9 December 2026

**In short.** One fresh reading of the three changes the editor run made after the check R-0278: the This week wordings, the investigation page's count of released pieces, and two investigation-page lines on LH066 and LH068. Every figure and label holds against the retained files. Nothing must be fixed. Two optional wordings: one so the In short's "two released pieces" does not sit oddly beside the page's own list of four, one so a qualifying record is not called a wave.

Rechecker: a fresh subagent (Claude Code, Claude Opus 5.5), 9 December 2026. Read: notes/R-0278-front-2026-12-09.md; `git show HEAD -- site/this-week.md` and the file's header comment; studies/LH063/data/read-2026-12-01T141454Z to read-2026-12-09T141114Z (counts.json, all nine); studies/LH050/checkpoints/2026-12-09-ukraine-notice.md; studies/LH050/LH050.md (Context series, line of 9 December); `git diff investigations/ai-cost-and-spread.md` and that page's header; releases.md (lines for the four listed pieces); the `status:` of articles/gh-archive-missing-pushes.md, articles/rules-for-robots.md and the two essays; the GH Archive piece's opening and its "instrument" paragraph; site/lib/repo.js and site/lib/front.js (how an investigation's pieces are counted); `git show HEAD~1 -- investigations/`; studies/LH066/data/read-*/status.json (all five); studies/LH068/data/2026-12-09T1412Z (meta.json, qualifying.csv). The Ukrainian notice and the English notice body were not reread (R-0278 read the English one). Nothing fetched; no file edited but this note.

## What was checked

1. **site/this-week.md (HEAD 00eb5a7).**
   - "counters unchanged since 1 December": R1 to R5 all-time counters are 2236, 1257, 389, 191, 148 on every read from 1 to 9 December where the repository answered; on 8 December R1, R2 and R5 returned 429 and R3, R4 held. "Since 1 December" is the first read, so it holds. Holds.
   - "now gives October three fewer than its notice of 6 November did, without saying why": checkpoint table, October 31,398 (notice of 6 November, C062) against 31,395 (notice of 8 December), 3 fewer (derived); the checkpoint records that the notice gives no reason. Holds, and no longer implies the ministry announced a revision.
   - Header rules: dates and roll unchanged from what R-0278 checked; three front marks; no internal codes, dashes or voice-of-harm claims in the two changed phrases; "three" derives from the cited notice and the linked reviewed record, as R-0278 accepted. Holds. Optional 2 of R-0278 was not applied, which is the editor's call.
2. **investigations/ai-cost-and-spread.md (uncommitted).** `pieces:` lists two articles and two essays; all four are `status: released` and in releases.md (GH Archive piece 7 December, rules for robots 19 November). The GH Archive piece says "This is a story about an instrument, not about AI", so the gloss is faithful. With essays excluded, "two released pieces" is correct. The site, though, counts every entry in `pieces:` for the investigation card's facts (front.js, `count(inv.pieces...)`), so a reader may see "4 pieces" on the card beside "two released pieces" in the In short. Not wrong, but liable to read as a contradiction; optional 1.
3. **Investigation-page lines (HEAD~1 21003ff).**
   - LH066 (software-updates.md): reads exist for 4, 6, 7, 8 and 9 December (none for 5 December). 4 December: P1 served, P2 to P8 "missing (wall: client challenge)"; the other four: all eight missing at the challenge. "Of five daily reads from 4 to 9 December, the first found one package served and seven behind PyPI's challenge, and the other four found all eight behind it" holds; labelled unreviewed with its provenance. Holds.
   - LH068 (ai-cost-and-spread.md): meta.json, cut 2026-12-08T15:00Z, 118 npm MAL- records published in the window, `qualifying: 0`; qualifying.csv has a header only. Labelled unreviewed. Holds, but "no record that qualifies as a wave" merges the brief's two terms (a qualifying record, and a wave of at least ten packages); optional 2.

## Findings

### Must fix

None.

### Optional

1. ai-cost-and-spread.md In short, so the count matches what the card shows. Replace "and two released pieces: one on" with "and two released articles, beside two essays: one on".
2. ai-cost-and-spread.md, item 3. Replace "The first poll, on 9 December, found no record that qualifies as a wave (unreviewed)." with "The first poll, on 9 December, found none of the 118 new npm malware records mentioning a worm, so no wave (unreviewed)."
