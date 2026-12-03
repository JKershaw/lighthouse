# R-0231: recheck of the R-0229 resolution ("The lead was a few libraries" 2.1, synthesis 1.2)

Read on 3 December 2026 by a fresh Lighthouse agent on Opus 5.5, once, as AGENTS.md step 4 asks of text written to resolve a review. No network.

## What I read

AGENTS.md; notes/R-0229-lead-reader.md with its resolution; `git diff 77526fc~1 77526fc` (both forms of the lead piece, its figure, the synthesis, investigations/software-updates.md); studies/LH010/LH010.md version 0.3 (Answer and its bullets); studies/LH010/data/reanalysis/comparisons.csv (all 36 rows); studies/LH010/review/r0229_lean_checks.txt; schedule/research-safety.md on release checks. The figure was rendered with the headless Chromium in light and dark and looked at.

The one thing to hold each changed sentence to: in comparisons.csv, all 18 whole-window pooled ratios exceed 1, but the library medians lean the silent way under the "incidental security words dropped" reading at the brief's clock (3.17 against 4.18, both case sets), and under the clock with NVD times the pooled interval excludes 1 (1.44 to 6.86) and the strict class's permutation p is 0.035. So "both lean the same way" and "neither can tell it from chance" hold by the brief's rule (its clock, its classes, the whole window), not for every reading, as the resolution itself says.

## Changed passages and verdicts

Lead piece (articles/the-lead-was-a-few-libraries.md):

- Title. Not true as written: "added up or library by library, it leans that way; neither count can tell it from chance" carried no rule, and a title is read without the body. Changed (below).
- Summary. True; "by our own rule" governs the lean and the clock caveat follows. Unchanged.
- Second paragraph ("may be working as a warning ... not whether anyone read them"). True to the brief's Measures and the record's Limits. Unchanged.
- Third paragraph. "under every clock and every reading of the notes we tried, counted over the whole stretch" holds for the pooled ratios (18 of 18 above 1). But "But neither way of counting could tell its lean from chance" followed that sentence and so read as holding under every clock, which the NVD-clock pooled interval contradicts. Changed to "by that same rule". "were taken up faster" changed to "moved to ... faster", matching the short form's proxy fix.
- Correction notice. True: 1.46 against 1.17, interval 0.52 to 3.96, p = 0.8916, medians 3.21 and 2.74; carries "By our rule". Unchanged.
- "Here both lean the same way" (Two ways to add it up). No rule, and the notes section later shows a reading where the medians lean the other way. Changed.
- Pooled paragraph's "So the pooled lead is within reach of no difference." True (0.52 to 3.96). Library paragraph's "the lean is the same way, and smaller" true at the brief's rule (ratio 1.17 against 1.46), in a paragraph whose figures are the brief's. Unchanged.
- Caption ("Counted to the advisory our rule picked ..."). True; names the rule. Unchanged.
- "how much a few libraries steer the pooled count". True; the resolution rightly did not claim the weighting explains why the pooled count leans harder. Unchanged.
- "of every hundred waiting projects" in the days-three-to-seven sentence. True (silent median 1.46, 8 libraries with time; announced 9 of 16 with none). Unchanged.
- NVD sentence, "a record naming the fix". True to LH010.md's clock bullet. Unchanged.
- Closing section, "The typical library whose fix said so moved a little faster ... by no more than shuffling gives". True at the brief's rule only. Changed to start "By our rule,".
- revised line and Corrections bullet: added "by our rule" where they restate the lean.
- Colophon: now links the reader review and this recheck separately.

Figure heading ("Both ways of counting lean the same way; neither tells it from chance"). The figure shows the brief's rule only and the caption says so; true of what it plots. Fits the width in light and dark with no overlap. Unchanged.

Short form (articles/short/the-lead-was-a-few-libraries.md): summary true (carries "by our own rule"); title changed as the lead's; correction notice given "by our rule"; proxy clause true to the record's "A move is a request". Body was 281 words, over the Writing rule's about 150 to 250; trimmed to 260 without losing a limit (the resampled range, the shuffle, the proxy clause, the clock limit and the post hoc label all stay). Corrections bullet's "the second paragraph" made unambiguous. Colophon links the recheck separately.

Synthesis (articles/where-software-updates-go.md 1.2): the paragraph's figures and the library-by-library sentence are true, and "by our own rule" was already on the pooled figure; but its opening "both leaned the same way ... without either telling the lean from chance" and the "What held" sentence stated the lean and the null without the rule. Added "by our own rule" there, in the revised line and in the correction notice. Colophon already links this recheck.

Investigation page (line 69): same, "by our rule," added.

Consistency after these changes: title, summary, notice, body, caption, figure heading (which plots the rule's data), short form, synthesis and investigation page all say both counts lean towards the announced fixes by the brief's rule, the pooled one by more, and neither tells its lean from chance by that rule, with earlier clocks chosen post hoc. No other surface carries the title (grep; notes/knowledge-lineage/ is generated).

## My changes (old, then new)

Lead piece:
1. Title (both forms): "Across thirty libraries, added up or library by library, it leans that way; neither count can tell it from chance" -> "Across thirty libraries, by our rule, both ways of counting lean that way; neither can tell it from chance".
2. "the fixes that said so were taken up faster before the advisory," -> "pinned software moved to the fixes that said so faster before the advisory,".
3. "But neither way of counting could tell its lean from chance." -> "But by that same rule neither way of counting could tell its lean from chance."
4. "Here both lean the same way," -> "By our rule, both lean the same way here,".
5. "does not resolve that doubt. The typical library" -> "does not resolve that doubt. By our rule, the typical library".
6. revised line "against each other: both lean" -> "against each other: by our rule both lean"; Corrections "since both lean" -> "since by our rule both lean".
7. Colophon "and rechecked by a fresh agent before release ([the reader review and its recheck](R-0229))" -> "([the reader review](R-0229)), and rechecked by a fresh agent before release ([the recheck](R-0231))".

Short form:
8. revised line "since both lean" -> "since by our rule both lean"; notice "In fact both lean" -> "In fact, by our rule, both lean".
9. "they may be working as a warning, though a count like this can show" -> "they may be working as one, though a count like this shows"; "but two libraries carried" -> "but two carried".
10. Third paragraph rewritten shorter, now "By our rule, added up across every project, pinned software moved to the fixes that said so about one and a half times faster before the advisory (a move changes what a project asks for, not what was installed), but resampling the libraries puts that anywhere from about half to four times. Counted one library at a time, the typical library whose fix said so moved faster too, by less, and shuffling the labels gives a gap as large 89 times in a hundred. Both counts lean the same way; neither can tell the lean from chance."
11. "The biggest limit is which public notice counts as the advisory. Counted to earlier notices, the pooled lead widens, while ... chance, and we chose those readings after seeing the results." -> "The biggest limit is which notice counts as the advisory. Counted to earlier ones, the pooled lead widens while ... chance, readings we chose after seeing the results."; "sets out both ways of counting and every limit" -> "gives every limit".
12. Corrections "the second paragraph" -> "the paragraph on the two counts"; colophon as item 7.

Synthesis: "described: both leaned" -> "described: by our own rule both leaned"; "They didn't: both leaned" -> "They didn't: by our own rule both leaned"; "and both leaned the same way," -> "and by our own rule both leaned the same way,"; "and across thirty it still leaned that way" -> "and across thirty, by our own rule, it still leaned that way".

Investigation page: "unsettled: added up or library by library it leans" -> "unsettled: by our rule, added up or library by library it leans".

## Disclosure

Combined disclosure check: the changes add qualifiers only, with no source, host, mechanism, name, join or pointer; no concern.

## Verdict

Cleared, with the changes above: the lead piece 2.1 (both forms) and the synthesis 1.2. These changes were not sent to another reader, as step 4 asks.
