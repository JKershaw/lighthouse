# R-0251: recheck of the editor's public summary text, 5 December 2026

**In short.** Not cleared yet, but close. All twelve of R-0250's findings were applied as given (finding 11 to README.md only, as intended), and corrections.md, site/learned.md, README.md and the two new proposals lines are cleared. Two sentences in site/this-week.md, both written by R-0250 as optional replacements, must be fixed before release because they now say more than their pieces: the xz item places the memory checker's errors in "Red Hat's systems" and says the piece "no longer says so" when it still says the tools would have missed the sign; and the 4 December item says "the first from its automated build" where the notice says the first *we read*. Exact replacements are below. Once they are applied as given, no further reading is needed.

Checker: a fresh subagent in Claude Code (Claude Opus 5.5), 5 December 2026. I read R-0250 in full; the working-tree diff against HEAD for README.md, corrections.md, proposals.md, site/learned.md and site/this-week.md; the header comments of site/this-week.md and site/learned.md; every notice blockquote in articles/what-we-can-see.md, the-xz-backdoor.md, fixes-that-said-so.md, what-an-image-holds.md, where-software-updates-go.md and the short forms of what-we-can-see, the-xz-backdoor, what-an-image-holds, fixes-that-said-so and pins-move-over-weeks; what-we-can-see's front matter, opening, figure alt text and caption; the-xz-backdoor's revised line and its paragraphs at lines 43 to 51; corrections.md's list of headings and lines; and the lead rule comment in site/lib/front.js. I did not recount the notices or reread the LH063 counts, which R-0250 recorded with its commands; nothing in the resolution changed them. Nothing was fetched from the web.

## What was checked

R-0250 findings, as applied:

1. xz short-form line in corrections.md: applied word for word; matches the short form's notice.
2. Short-forms header: applied word for word. The exceptions it names are right: the xz short-form notice has no full-piece counterpart, and the first point of the what-we-can-see short-form notice ("we took no measurement ourselves and did not look for anyone else's") is the short form's own. The other points match full-piece notices (the GH Archive point matches the full piece's 9 November Later evidence; pins-move-over-weeks' second point matches the Later evidence brought forward).
3. learned.md what-we-can-see item: applied word for word; agrees with the piece's revised summary ("Seventeen public sources each see part of it, some only mixed in with people's activity, and none says how much its view overlaps the others").
4. learned.md `date` set to 2026-12-05 and R-0250 and this note added to `reviews:`. The two lines sit between R-0145 and R-0169 rather than at the end (Optional 3 below). The learned text needs nothing from the must-fixes below, which are in site/this-week.md only.
5. "as far as their documentation shows": applied.
6. "earliest noticed sign": applied.
7. what-we-can-see short-form parenthesis: applied word for word (Optional 2 on one phrase in it).
8. this-week 5 December what-we-can-see item: applied word for word; agrees with the Correction ("It can be among the public code and package records ... their documentation, as we read it, names no identifier shared").
9. this-week xz item: applied word for word, but see Must-fix 1.
10. this-week 4 December item: applied word for word, but see Must-fix 2.
11. README alt text: applied; the README caption is the piece's caption at articles/what-we-can-see.md line 34 word for word. The piece's own alt text (line 32) is left for its reviews, as instructed.
12. "as the person who keeps Lighthouse asked": applied.

Other checks on the resolution's text: no em or en dashes in any added line (checked by code point over the diff); no internal codes in site/this-week.md or site/learned.md prose (the only code matches are the `reviews:` file paths, which are data, not prose); no American spellings found; every figure in the new text (37, 15, 22, 25, 10, 15, sixteen days, a day and a half, 22 April, 8 April, 4 March, seventeen, ten) appears in its notice, piece or R-0250's recount; the week runs 2026-11-29 to 2026-12-05 with `updated` 2026-12-05, both 28 November items are gone, and exactly three items carry `front`. In corrections.md, the five new full-piece lines and three new or changed short-form lines each say no more than their notices; the full-piece images line keeps "the first image we read".

proposals.md L-0268 and L-0269 are attributed to the reader ("found", "saw", "wanted") and state no Lighthouse finding; the questions they raise are framed as decisions. L-0268's "the corrected piece leads the front page" fits the lead rule in site/lib/front.js (newest in Latest order, which counts corrections); I did not build the site to confirm which of the two 5 December corrections leads.

## Findings

1. **Must-fix.** site/this-week.md, 5 December xz item. Two problems. "a memory checker's errors in Red Hat's systems" can be read as saying the checker ran on Red Hat's machines, which is exactly what the correction says the sources don't establish; the piece (line 43) and its notice say "Red Hat's distributions". And "so the piece no longer says so" reads as if the piece dropped its claim that the proposed tools would have missed the sign. It didn't: line 51 still says none would have recorded it, now because none read what a memory checker or a test reports; what was withdrawn is that the errors came from test runs (the piece's `revised` line). Replace the whole item with:

   `- 2026-12-05 | lighthouse | We corrected our account of the xz backdoor. It had said the watching tools we proposed would have missed the earliest noticed sign, a memory checker's errors in Red Hat's distributions from 4 March, because none of them read test results; the sources don't say those errors came from tests, so it now says none of the tools read what a memory checker or a test reports. [The corrected piece](articles/the-xz-backdoor.md)`

2. **Must-fix.** site/this-week.md, 4 December item: "the first from its automated build came a day and a half before the lockfile changed" drops the notice's "we read". The notice says the automated builds in between, from 12 April, weren't read, so how early they moved isn't known; as written, the item says the automated build first carried the version on 22 April. Replace "the first from its automated build came a day and a half before the lockfile changed" with:

   `the first we read from its automated build came a day and a half before the lockfile changed`

3. **Optional.** site/learned.md `reviews:`. The two new paths are inserted between R-0145 and R-0169; the list is otherwise in order. Move `- notes/R-0250-front-2026-12-05.md` and `- notes/R-0251-front-recheck-2026-12-05.md` to after `- notes/R-0181-front-recheck-2026-11-28.md`.

4. **Optional.** corrections.md, what-we-can-see short-form parenthesis: "GitHub's event archive" could be read as an archive GitHub keeps; GH Archive is a separate project, and the notice says "the archive of GitHub's public events". Replace "GitHub's event archive lacked" with `the archive of GitHub's public events lacked`.

5. **Optional.** corrections.md, images short-form line: "the hand-built image" is firmer than the notice's "looks as if it was built on someone's own machine ... we can't say how it was built". Replace "(the hand-built image and the automated build of 22 April; the gap was with the lockfile)" with `(the image that looks hand-built and the automated build of 22 April; the gap was with the lockfile)`.
