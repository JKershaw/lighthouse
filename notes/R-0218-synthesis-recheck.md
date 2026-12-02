# Recheck of the review resolution in the synthesis, Where does a software update go once it is released?

Date: 2 December 2026. Reviewer: a fresh Opus 5.5 subagent. Version rechecked: 1.1 (articles/where-software-updates-go.md as left by the driving session's resolution of notes/R-0217-synthesis-reader.md), plus the one bullet of investigations/software-updates.md changed for consistency with it. This is the single fresh reading after a review's resolution that AGENTS.md asks for; the changes it makes are listed here and not sent to another reader.

## What was checked

Read: notes/R-0217-synthesis-reader.md with its Resolution; the diff of both files (`git diff`); the piece as it stands; studies/LH010/review/P0011-synthesis-checks.py and .txt (rerun with `python3 -I`; output identical to the retained .txt); studies/LH005/data/mcp_installer_and_file_type_window.csv; studies/LH010/data/qualifying_advisories.csv (all twelve non-qualifying rows read, not only the high and critical ones the script prints); studies/LH010/LH010.md (header, The list, Clocks, Limits); studies/LH008/LH008.md (Findings on pyjwt's NVD and PYSEC records, Limits); studies/LH011/LH011.md (litellm, ten of eleven, Correction for version 0.4); articles/two-days-for-most.md (its Correction of 29 September and body); the piece's own notice of 3 November.

Changed passages, one by one:

- **The ten, the Correction's litellm clause, the closing paragraph.** Exact. LH011 Findings: "no release of ten of them reached half by day 30"; litellm 6 of 46 did, all first on 1 May 2026; none of the eleven within two days (LH011, and the 28 September notice). The closing sentence's "it did, over two more weeks to 11 October" matches the 3 November notice ("It held", 28 September to 11 October, 32 of 37 within five points), which it names. "This account covers the Python readings only" is true: every reading and notice in the piece concerns Python packages, PyPI's log or Python projects' images and workflows. "PHP and Node.js" does not list every later study (WordPress and npm releases too) but claims no completeness and points to the investigation page; left as is.
- **The uv passage.** Exact against the CSV: uv 79.21 per cent of all mcp downloads 3 to 22 April and 81.26 per cent of 1.27.0's ("about four in five" for both); 1.27.0 was 58.85 per cent of uv's and 53.1 per cent of pip's (59 and 53); Poetry, PDM and other project managers 21.23 per cent ("about a fifth of theirs"). "We think" kept; "the log can't show that by itself" matches LH005's limit. The images are the firmer support, as R-0217 said. The header item's "matched" (81 against 79) is fair.
- **Fix before warning.** pyjwt: release 21 May 2026 19:54, NVD CVE records and PYSEC records 28 May, GHSA 15 June (LH008 Findings): 18 days before GitHub's advisory, about a week after release. Supported. The LH010 figures were not: the 227 records (27 March to 27 August) split 215 qualifying, 11 "not a calendar day before" and 1 "not on PyPI". Of the 11, nine had the fix uploaded earlier on the same day (cryptography, pydantic-settings, langchain-core, pypdf, authlib, langsmith, dulwich twice, langchain-openai), so those advisories also came after their fix; two came before it: nltk's GHSA-p4gq-832x-fm9v (16 June, fix 3.10.0 uploaded 8 July, about three weeks) and pip's GHSA-58qw-9mgm-455v (20 April, fix 26.1 uploaded 26 April, six days); pip's GHSA-qwm4-qh6w-59xr names 26.2.0, not on PyPI as read on 27 September. So "215 of 227 came after their fix, and one came about three weeks before it" understated those after (224) and omitted pip's. The same "215 ... before" wording, without "a day or more", was in the header item, the Correction notice and the investigation page bullet. Corrected below.
- **Colophon.** Accurate; links to R-0217 and this note.
- **Investigation page bullet.** Same issue as above; fixed the same way. Citing LH010's wider list in a bullet about why the question moved after LH008 is a little anachronistic but not wrong.

No absolute lacks its window (the 68 keep "late March to late August"; the 227 now carry "over the same months"). No em or en dashes in either file. British English.

## Changes made

1. articles/where-software-updates-go.md, `revised` header item. Old: "and the fix came before GitHub's advisory for 215 of 227 advisories, not as a rule." New: "and the fix came a day or more before GitHub's advisory for 215 of 227 advisories, not as a rule."
2. Same file, Correction notice. Old: "where it held for 215 of 227 advisories we read." New: "where the fix came a day or more before GitHub's advisory for 215 of 227 advisories we read, and after it for two."
3. Same file, body. Old: "across the 500 most downloaded projects and every severity, 215 of 227 such advisories came after their fix, and one came about three weeks before it;" New: "across the 500 most downloaded projects and every severity, over the same months, 215 of 227 such advisories came a day or more after their fix and nine more later the same day, but two came before it, one by about three weeks and one by six days, and for one the fix wasn't on the registry when we read it;"
4. investigations/software-updates.md. Old: "fixes came out before GitHub's advisories for 215 of the 227" New: "fixes came out a day or more before GitHub's advisories for 215 of the 227"

Calculation: no new code; the counts above are read from the twelve non-qualifying rows of studies/LH010/data/qualifying_advisories.csv (`grep -v ',yes'`), comparing `published` with `fixed_uploaded`.

## Verdict

Cleared for release with the four changes above; no other passage needs fixing. Every other figure, date and qualification in the changed passages matches the retained files.

Combined disclosure: the changed passages add only counts, dates and package names already public in OSV and the records; no exploit detail, host or re-identification, so no concern under schedule/research-safety.md.
