# R-0257: recheck of the editor's public summary text, 6 December 2026

**In short.** A fresh agent read once what the editor run wrote to resolve R-0256: the day's line and the new 6 December item in site/this-week.md, two status phrases in studies/LH044/LH044.md, and the one new line in proposals.md (L-0270). Both must-fixes are resolved. The day's line no longer mentions Hugging Face, so it says nothing the 4 December horizon gate forbids. The 6 December item is R-0256's replacement text character for character, and it holds against the record's Measure 3 table. The two LH044 status phrases now agree with its `review` field and In short. Neither resolution adds a new problem, and there is no must-fix. One optional wording point on L-0270 is below.

Rechecker: a fresh subagent (Claude Code, Claude Opus 5.5), 6 December 2026, reading R-0256 and the uncommitted working tree (`git diff` against HEAD: site/this-week.md, studies/LH044/LH044.md, proposals.md). Nothing was fetched from the web, and no file was edited except this note.

## What was checked

- **Must-fix 1 (the day's line).** The `today:` line now reads "PyPI's robot check stood in front of all eight packages Island reported as malicious, so today's read couldn't tell whether any is still served. Unreviewed." The Hugging Face sentence is gone, so the line no longer calls the repositories public, which the gate in notes/horizon/2026-12-04T1211Z.md (on L-0250) rules out. The remaining sentence is the one R-0256 checked against studies/LH066/data/read-2026-12-06T141108Z/status.json (all eight 200, 3,038 bytes, `missing (wall: client challenge)`). It treats the wall as missing, not as removal, and attributes the report to Island. It runs to 25 words with "Unreviewed.", under notes/editor/plan.md's "at most about 40", and is labelled unreviewed. Resolved.
- **Must-fix 2 (the 6 December item).** I compared the item in code with the quoted replacement in R-0256, and they are identical. I then checked it against studies/LH044/LH044.md (the Answer's measure 3 bullet, the Measure 3 table at lines 93 to 103, and "What amendment 9 set aside"):
  - "of six that went up between one read and the next": the six are A11, P40, P38 and D02 (read 2), then F05 and D02 (read 4). That is six closings, as the record counts them.
  - "four have had a next read": A11, P40, P38 and D02 (read 2). F05 and D02 (read 4) are pending at read 5. Holds.
  - "only PubMed's still stood at it": A11 was refused at read 2. P40 and D02 were open at their next reads. For P38 the hold was "not compared" because the route's registrant changed, but the table records it as open at read 2, so "still stood" is true of none of the other three. Holds.
  - "on a way of counting we chose after seeing the figures, without which none has": the Answer says that with read 1's changes set aside, there are 3 closings "(none held so far)", and calls the choice post hoc. Holds.
  - "PubMed was open again when we read it on 6 December": read 4 found A11 open. The sentence dates the observation, not the reopening. Holds.
  - The first and third sentences are unchanged from what R-0256 already checked.
- **Optional point 5 (LH044 status phrases).** The header's `status` now reads "reviewed (evidence review, reader-and-inference review and recheck, as the review field says)". The Answer now reads "It has had an evidence review, a reader-and-inference review and a recheck; it is not released." Both match the `review` field (R-0253 cleared; R-0254 resolved and rechecked in R-0255, cleared) and the In short's "(after an evidence review, a reader-and-inference review and a recheck; not released)". "unreleased" is still in the status field, so the record is not presented as released. No other "unreviewed" remains in the record. The "(unreviewed)" in checkpoints/2026-12-06.md belongs to the checkpoint, which was not itself reviewed, and is right as it stands.
- **The header's rules for the changed lines** (site/this-week.md, comment rule 4). I checked every added line in the diff for U+2013 and U+2014 by code point and found none. The prose has no LH, P, R or L codes, row ids or file names; the only code is in the link path. I found no -ize spellings or American forms. Nothing is in Lighthouse's voice about harm or compromise: Island's report is attributed, and walls are described as what our requests met. No figure goes beyond the record or the retained read. The item is three sentences against the header's "one or two"; R-0256 raised this as optional, and other items this week also run to three.
- **L-0270 in proposals.md**, as an editorial lead. It is a reader's report, and today's editor visit note isn't in the tree yet, so the report itself could not be checked. What it says is consistent with the repository. site/lib/front.js (learned items) shows each piece's date as "published, revised or corrected, whichever is latest", so a piece corrected on 5 December shows "5 Dec". site/learned.md's what-we-can-see item says its sources were read in September 2026. L-0228 is about the learned block's order, and L-0269 is the 5 December reader's point about cues and repetition. Filing it as a layout question for the keeper is the right kind for a front-page rule.

## Findings

### No must-fix

### 1. Optional: L-0270's closing cross-reference reads as dating L-0269 to 6 December

"see also L-0228 on the block's order and L-0269 (editor's visit, 6 December)" places the parenthesis right after L-0269, which came from the 5 December visit (L-0268, "a returning reader on 5 December"; L-0269, "the same reader"). The line also sits under the heading "From the editor's visit of 2 December", as L-0268 and L-0269 already do. If the editor wants the source unambiguous, replace the end of the line with:

> ... is a layout question for the keeper (front-page rules). From the editor's visit of 6 December; see also L-0228 on the block's order and L-0269.

## What could not be checked

- No web page was read, and neither the rendered front page nor the site build was looked at.
- The 6 December editor visit note, the source of L-0270's reader observations, is not in the working tree. The observations are checked only for consistency with site/lib/front.js and site/learned.md.
- Derived LH044 figures were taken from the record's table, not recomputed. R-0253 and R-0255 reproduced them.
