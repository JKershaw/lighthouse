# R-0324: recheck of LH070 record 0.3 and the notices of 22 December 2026

**In short.** Version 0.3 and the notices are cleared for release, with the wording changes listed below already made in the working tree. The must-fix points of both reviews are resolved in the text that would be published. The notices were true in the main but had four faults: two said the Python days compared with PHP and Node.js ran "from April to August" when they ran from 8 May to 9 July; the pace notices called nearly all counted days early when about one in seven isn't; two short forms and one piece named installer or build-server shares they don't give; and the investigation page still said that what a log row means for a removed project wasn't established. No figure or answer changed. The site build wasn't run, because its dependencies aren't installed here.

- Rechecker: a fresh subagent of a Claude Code session, on Opus 5.6 (`claude-opus-5-6`, as its harness reports it, not independently checked), 22 December 2026. It is the same model as the writer and both reviewers, so this is a check, not independent confirmation.
- Read: R-0322 and R-0323; LH070 0.3 in full, with its sources and P-0081; the uncommitted changes to 32 files; the pieces, records and accounts around each notice, long ones in the parts that carry download figures; the research-safety page; PyPI's post and the storage configuration, as text on disk. No network request was made and no downloaded code was run.
- Code and output: [recheck_days.py](../studies/LH070/review/recheck_days.py), [recheck_days.txt](../studies/LH070/review/recheck_days.txt). check_retained.py replays to its kept output exactly.

## What was checked

1. **R-0322's six must-fix points.** All resolved: the missed works are listed and carry notices; installer, build-server and month-long shares are covered; "established" stops at 31 August; the urllib3 days that didn't match are reported; Q2 is limited to the download table.
2. **R-0323's five problems.** All resolved: the comparisons with Python are said to be unestablished; the texts for What a download shows and the synthesis are written for those pieces; both short forms and LH006 are included; "every share" is gone; the four summaries and three short-form summaries that give the figure carry the sentence.
3. **Each notice in its text.** Version numbers follow on from each file's last one, header and Corrections lines agree, and every link added resolves from its folder. The notices on LH005, LH006, LH007, LH012, LH013, LH040, LH056 and LH066, and those on Old versions, Seven nothings, What moves a pin, What an image holds and the synthesis, are true of their texts and unchanged.
4. **Current accounts.** The front page, investigation page, programme, glossary and sources agree with the record at the same certainty, after the changes below.
5. **Front-page item 5 (A month after two fixes).** Still holds: it gives only PHP and Node.js figures and makes no comparison with Python. Its `checked` line now names this note.
6. **Safety.** Clears. The record, notices and sources name no package file, address or route, and say no more about removed files than the brief's gate allowed and earlier released records already report.
7. **Site.** `node site/content-check.mjs` has nothing to report. Of 84 site tests, 79 pass; four files fail only because `nunjucks` or `markdown-it` isn't installed. The build itself needs Eleventy, which is missing, so rendered pages were not seen.

## What I changed

- **A month after two fixes, and the essay:** "the days counted run from April to August" is now "from May to July", for the four fixes. The essay also gives build-server shares, and 4 of those 104 releases came out after the change, so its notice now says "mostly" and which.
- **LH033 and LH034:** their tables also hold medians of 37 projects, and 105 of 424 releases have their thirtieth day after the change. The notices now say "mostly", all for the four fixes and most for the medians. "Rows" became "comparators".
- **The two pace pieces, their short forms, LH011 and LH014:** "Nearly all the days counted here" is now "Nearly all the days that decide the two-day figures, and most of the others counted here"; 14.4 and 13.4 per cent of the counted days come after the change. "Nearly every share" is now "most shares", since about a quarter of the month-on shares come after it. Installer and build-server shares are named only where the text gives them. "One release in five or six" is one in five for LH011 and one in six for LH014.
- **Seven summaries:** "The package index's log then also counted" had no date to refer to. It now opens "Until 24 August 2026 the Python package index's log also counted".
- **What a download shows and its short form:** the colophon's Corrections line names both notices.
- **Investigation page:** the entry on Island's eight packages said a row's meaning wasn't established; it now gives LH070's reading. The PHP entry says the order against Python isn't established for downloads alone.
- **programme.md:** LH012's notice could be read either way ("unaffected ... is not"); it now says which part is affected.
- **sources.md:** a clearer clause for S21.
- **LH070:** Next said ClickPy's table "keeps file names" as if checked for the days needed; it now says a query must show it. Corrections names this recheck. In its sources.md, the storage file's hash is filled in and its row put in order.
- **P-0081:** "nearly all their days" is now "most of their days, and nearly all those that decide the two-day figures"; the cost line follows the new order of work.
- **site/learned.md:** the `checked` line.

## Left for the release

Nothing blocks. The release still has to set LH070's `reviewed` and `status` lines, which say "none" and "not released" while the investigation page already says "released". site/this-week.md's item of 18 December says a logged fetch's meaning for a removed project "isn't established"; it is a dated item and I left it, so a new item for LH070 should say what is now known. The build should be seen to pass before or just after the push.

## Verdict

Cleared for release: LH070 version 0.3 and the dated notices of 22 December 2026, as they stand in the working tree with the changes above.
