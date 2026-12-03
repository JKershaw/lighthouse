# R-0228: reader reading of "What a download shows", stage one

Read only articles/what-a-download-shows.md (version 1.0, 26 September 2026, with its later-evidence notice of 28 September), its short form, and README.md, on 3 December 2026. README.md has had no "Current focus" section since a rewrite, so its opening (the first two paragraphs) was read instead; it frames the download log as one partial view that "stops somewhere". No record, brief, data or note was opened.

## What a reader would believe, written before reading the record

**Finding, said back.** A new version of mcp, a Python library AI agents use, was about half of the library's daily downloads from the day after its 2 April 2026 release, five days before any of nine watched projects pinned it. The log shows downloads, not installations or runs.

**Observed.** Daily download counts and shares by version (22, 48, 51, then 45 to 71 per cent to 22 April); installer shares (uv about four in five); lower uptake through Poetry and Bazel; a build-server flag on 11 per cent of new-version downloads against 49 and 72 per cent for older ones; a smaller weekend dip; one project's 35,024 release downloads lost among 109 million.

**Explained.** The piece says, as its own reading ("we think"), that installers resolving open version ranges, not projects' choices, carried the release. The installer and flag patterns are offered as fitting that, not proving it.

**Caused what.** A reader would likely come away believing range resolution caused the fast uptake, and that a bad release "would travel as fast"; the second is a stated opinion, not a measurement.

**Limits a reader would notice.** One library, one release (plus a similar earlier one); counts read through public copies, not the original; downloads called "Highly inaccurate" by the registry; the build-server flag is self-reported and may undercount; no link between downloads; no person, build server or agent distinguished; the later notice says eleven of 37 large libraries did not follow this pace.

## Stage two: against the record

Read on 3 December 2026: studies/LH005/ (record 0.2, brief with its amendment, data, scripts), studies/LH002/ (record 0.2, brief), studies/LH011/LH011.md (0.4, the record behind the later-evidence notice), investigations/software-updates.md and programme.md's Next headings. Checks are kept as code and output: studies/LH005/review/r0228_checks.py and r0228_checks.txt (offline, from LH005's retained data).

**What the round establishes.** Every figure in the piece and short form matches LH005 0.2 (shares 22.3, 48.1, 51.0, range 45.4 to 70.5; 95.7 and 219.9 million; uv 81.3 per cent of 1.27.0's downloads from 3 to 22 April; CI 10.6 against 48.6 and 72.9; weekend 0.88 and 0.82; 35,024 among 109,023,441; pypistats 17 of 25 days, at most 1.0 per cent). The notice matches LH011 0.4 (26 and 11 of 37; median gap 6.6 points). The measurements are sound. The explanation, installers settling open ranges, is labelled "we think" and is plausible, but the record never tests it against a rival, and two of the piece's supports are weaker than the piece makes them look.

**Material claim problems.**

1. *The neighbours can't speak to what carried the downloads.* Passage: articles/what-a-download-shows.md, "If the neighbours' choices did not carry the new version into those millions of downloads, what did?" and "on our reading not because the projects around it chose it". Evidence: studies/LH005/data/cohort_window_totals.csv; all nine neighbours' packages together had 2,226,011 window downloads, 1.01 per cent of mcp's (r0228_checks.txt, 3), and LH002 says the cohort was chosen because it took the release up. Their timing couldn't have carried the volume either way. Other dependents' decisions (floor raises, exact pins in widely used packages) and direct installs of mcp itself were not examined. Resolution: say the nine made up about 1 per cent of the downloads and couldn't have carried them, and that whose resolution or decision did is not recorded.

2. *The build-server flag points the other way within pip.* Passage: "only 11 per cent of the new version's downloads carried it, against 49 per cent of the previous version's ... the pattern is the one you would expect if builds that have fixed their versions kept the old release while fresh installs took the new." Evidence: clickpy_mcp_daily_by_ci_window.csv, 3 to 22 April: uv 8.0 per cent of 1.27.0 flagged against 58.9 of 1.26.0, but pip 22.4 against 15.8 (r0228_checks.txt, 2). The whole gap is uv's, and 81 per cent of 1.27.0's downloads were uv. The pooled figure partly describes uv's traffic mix. Resolution: report the split and say the flag pattern holds for uv and reverses for pip, so it fits the reading only in part.

3. *A share of fetches read as uptake.* Passage: title (both pieces) "a new release taken up within two days"; body "It shows the new version arriving in days". Evidence: LH005 Limits; LH011 and the investigation page say a download weighs each environment by how often it fetches. Environments that rebuild on every run fetch over and over, so half of downloads needn't mean anywhere near half of environments. Resolution: title on the share, e.g. "...was half of all downloads within two days...", and one sentence saying a share of fetches is not a share of users or machines.

**Readability.** (a) The weekend paragraph could note that the 1.27.0 ratio fell week by week (1.24, 0.91, 0.62); compared with nearby weekdays it is 0.92, 0.90 and 0.80 against 1.26.0's 0.54, 0.49 and 0.54 (r0228_checks.txt, 1), so the contrast with the old version holds. (b) The colophon could say that the record is version 0.2 and was corrected after review.

**Next step.** No new collection for this piece. Fix the three passages, as a dated correction notice in both pieces. Then do a cheap offline check: LH011's retained CI tables (studies/LH011/data/ci/) already split by installer, so they can show whether pip's reversal is peculiar to mcp or general. That would tell whether the flag says anything about pinned builds beyond uv. Who resolved mcp's open ranges can't be told from the download log, since no field links a download to a dependent. A census of dependents' published requirements (LH002's Next) could bound which large dependents pin or raise floors, but that is a separate question.

**Disclosure check.** The pieces and this round clear the combined check: aggregate public download counts of an ordinary library, no hazard and no re-identification.
