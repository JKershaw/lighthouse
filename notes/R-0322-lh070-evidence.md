# R-0322: evidence review of LH070 record 0.1

**In short.** The record's three answers hold up against the code. PyPI's file servers were configured to log a download only for a 200 or 206 answer at every commit from 5 December 2025 to 21 December 2026, and nothing in PyPI's code or its storage configuration deletes a package file when a project, release or file is removed or quarantined. Every quotation, commit, date and hash checked is right, and the script replays exactly. Six things must be fixed first. The main ones: the list of affected work misses three released pieces, one short form and an essay that use the inflated counts; the notices name too few of the affected figures; and one cross-check reports only the days that agreed.

- Queue row: LH070-evidence-review. Reviewer: a review subagent in Claude Code, Opus 5.6 (claude-opus-5-6, as reported by the harness), 22 December 2026. Same model as the writer, so this is a review contribution, not independent confirmation.
- Reviewed: studies/LH070/LH070.md version 0.1, against its brief (protocol 0.1 and amendment 1), sources.md and the four repositories on disk. I read code as text, ran none of it, and made no network request.
- Code and output: [evidence_config.py](../studies/LH070/review/evidence_config.py) and [.txt](../studies/LH070/review/evidence_config.txt) (hashes, the logging condition at every commit, storage methods); [evidence_retained.py](../studies/LH070/review/evidence_retained.py) and [.txt](../studies/LH070/review/evidence_retained.txt) (kept counts, own code).

## What was checked

1. **Commits, hashes, quotes.** All four HEADs match sources.md, as do all 20 file hashes. Line numbers, both commit times (15:04 UTC on 24 August, 16:32 UTC on 9 October) and every quotation in the record and sources.md match the files. The post's address follows the blog's own address setting; the page itself was not opened.
2. **The logging condition.** The 200/206 test and the GET/OPTIONS test are the same at all 11 commits held that touched the file with the logging condition. The file-name test arrives on 24 August 2026 and the method, status and bytes on 9 October. Requests between the network's own servers and the internal fetches of file segments are left out, so one client request makes at most one line, whether or not it came from cache. HEAD, redirects, 304 and errors fail the test.
3. **Other writers.** One other service writes to the same log store: the index pages, for answers 200 and 304. Linehaul loads those into a different table.
4. **Removal and quarantine.** Owner deletion of a project, a release and a file, administrators' deletion of each, malware removal and both quarantines change database rows only. The only storage classes that can delete are those for hosted documentation. I found no task, command or cache purge that touches package files. The index leaves out quarantined projects and releases. The record's table is right.
5. **The post of 31 August.** The 40 per cent, the urllib3 table (38.7 to 40.5 per cent on 18 to 23 August, 0 on 25 August) and the title are as quoted.
6. **The kept counts.** check_retained.py's output is byte identical. My own code gives the same figures: 50 of 50 projects lower, median 0.656, urllib3 0.640; LH056's highest indexes 0.459 and 0.266 and its 221 to 450 fetches, with or without the two early releases. As a baseline the record lacks, across the eleven other Tuesday-to-Thursday pairs from 7 July to 22 September the median ratio ran from 0.987 to 1.062 and never were all 50 projects lower. This is post hoc: twelve pairs, one of them the record's.
7. **Counted days** of the eight named studies, and a search of articles/, essays/, studies/, the front page, the investigation page, programme.md, glossary.md and sources.md for other uses of these counts.
8. **Each drafted notice**, against the piece or record it will sit in.
9. **Safety.** The record and sources.md name no address pattern, package file or route. They say removed files may still be served, which the gate allowed and LH056 already reports from StepSecurity. Nothing needs to come out. Notices should stay at this level.

## What could not be checked

What actually ran in production; storage settings changed outside the repository; deletions by hand; PyPI's own table; the page at blog.pypi.org; anything before 5 December 2025.

## Must fix

1. **"What it touches" misses affected work.** Three uses are absent.
   - LH007 counts `mcp` downloads from 19 May to 28 July 2026. articles/what-moves-a-pin.md gives 46.7 per cent the day after release and 43.2 to 62.0 per cent after; its short form says "about half of each day's total".
   - articles/what-an-image-holds.md repeats LH005's 48 and 54 per cent, for 3 and 8 April.
   - LH033 and LH034 reuse LH011's shares for four security fixes. articles/a-week-after-two-fixes.md gives "between 57.3 and 72.3 per cent" and draws it as a band. essays/seen-from-outside-seen-from-inside.md gives 54 to 61 and 57 to 72 per cent, and 32 against 41 per cent for build servers.

   Proposed, after the first sentence of that paragraph: "So are LH007's (19 May to 28 July), and the Python shares LH033 and LH034 took from LH011. Four released texts carry these: What moves a pin, What an image holds, A month after two fixes, and the essay Seen from outside, seen from inside."

   Proposed notice for the four texts, the short form of What moves a pin, and records LH007, LH033 and LH034: "*Later evidence, 22 December 2026.* The shares of Python downloads given here come from days before 24 August 2026, when PyPI's log also counted requests for small metadata files ([its post of 31 August](https://blog.pypi.org/posts/2026-08-31-download-counts/)). They are shares of both kinds of request together, and we haven't measured how far that moves them ([what we checked](../studies/LH070/LH070.md))." In the essay and in A month after two fixes, add that the PHP and Node.js figures are not affected.

   The row that applies the notices should also cover the current accounts that state the two-day figures: README.md (line 54), investigations/software-updates.md (lines 68, 72 and 92), the LH005, LH011, LH012 and LH014 answers in programme.md, and the descriptions of the log in glossary.md ("Download") and sources.md (S20, S21).

2. **The notices name only counts and the new version's share; other published figures rest on the same rows.** LH005 and its piece give uv 79 per cent and pip 20 per cent of downloads, and compare build-server flags. LH011 and LH014 compare flags too. Installers differ in how often they ask for metadata files, so these could move as well. The synthesis carries `mcp` figures besides the two-day ones: 45 to 71 per cent, uv's four in five, 35,024 of 109 million.
   - Pace notice, replace "and a new version's share is its share of both kinds of request together" with: "and every share here, a new version's, an installer's or a build server's, is a share of both kinds of request together".
   - What a download shows, replace the ending with: "The days its shares count are all earlier, so the 3,201,463 downloads on 3 April almost certainly include such requests, and the shares by version, installer and build-server flag mix both kinds, by an amount we haven't measured." The draft's "The days counted here are all earlier" is untrue of record LH005, whose cross-checks run to 25 September; that `mcp`'s own metadata files were requested was not checked, hence "almost certainly".
   - Synthesis, replace "naming the two-day figures as the ones affected" with: "naming the two-day figures and every figure for `mcp`'s downloads as the ones affected".

3. **Month-long comparisons cross the change, and the record doesn't say so.** In LH011, 81 of 424 releases have their second day before 24 August and their thirtieth after it; in LH014, 77 of 491. The pieces' second claim, that a share set early changes little over the month, compares the two. So for about a fifth and a sixth of releases the two shares count different things.
   Proposed, in "What it does to them": "For 81 of LH011's 424 releases and 77 of LH014's 491, day 2 falls before the change and day 30 after it, so their month-long comparison sets one kind of count against another (derived)." Proposed for the pace notice, before the last sentence: "About one release in five or six was also followed across the change, so its share a month on isn't counted the same way as its share in the first days."

4. **"Established" is too strong for the metadata row.** The brief allows "established" only with an operator's statement covering the time. The post is dated 31 August, its query covers one library to 25 August, and the window runs to 16 December. The row above it in the table already makes this distinction.
   Proposed cell: "Established to 31 August 2026, by PyPI's post (its query shows none for urllib3 on 25 August); supported from then to 16 December, the line being unchanged. That metadata requests were counted before 24 August is established by the same post."

5. **The urllib3 check reports only the days that agreed.** Totals match exactly on 21, 22 and 25 August, but on 18, 19 and 20 August ClickPy is 7.1, 4.8 and 5.0 per cent below PyPI's figures. Those are the "before" days of the 0.66 ratio. pypistats.org's totals, kept by LH011 for five other libraries, show ClickPy 1.3 to 2.0 per cent low on the same three days. The effect is to understate the drop slightly.
   Proposed: "For urllib3, ClickPy's totals equal PyPI's published ones exactly on 21, 22 and 25 August and are within 0.02 per cent on 23 and 24 August, but are 4.8 to 7.1 per cent lower on 18 to 20 August. Those are the earlier days compared here, so the real drop was probably a little larger."

6. **Q2's answer is firmer than the record's own table.** "Nothing else is logged" is stated flatly in the Answer, while the table says no operator statement confirms it. Read literally it is also wrong, since requests for index pages are logged too, into another table.
   Proposed: "**Q2. Which statuses?** 200 (the whole file) and 206 (a part of it). By the configuration, nothing else makes a row in the download table: not a missing file, a refusal, a redirect or a check that asks for no content. (Requests for index pages are logged too, but into a separate table.)"

## Should fix or optional

1. **Limits, "Storage rules ... were not seen".** They are in the infra repository at the commit read (terraform/file-hosting/main.tf), and no rule there expires or deletes files. Proposed: "The published storage configuration has no rule that deletes files; settings changed outside it, deletion by hand and older code were not seen." Add the file to sources.md. This strengthens Q3.
2. **ClickPy "filter none" needs its counter-evidence.** The README in the same repository shows an import that drops rows with no Python version or system, and LH013 relied on it. load.sh also doesn't select the file name, which the live table holds (LH013), so the published scripts aren't the whole import. Better support is the exact match with PyPI's totals on three days. Say so.
3. **A not-modified check.** The brief asked about this. The configuration removes the headers that would allow a 304, so a client only checking for a change is sent the file and logged as 200. One sentence would answer it.
4. **"The line is written when the server answers"** isn't supported by a source read; the line now carries bytes sent, which suggests it is written afterwards. Proposed: "The condition tests the answer's status, not how much arrived, so a row doesn't show that the client received all of the file, or kept, installed or ran anything."
5. **OPTIONS.** The 204 answer dates from 15 April 2026 and the 405 from 19 August. Before then such requests went on to storage, which by the configuration's comment answered 501. That matters only for LH040's March calibration.
6. **Better support for "supported".** The post says the change to this repository is the one that altered the live log. That is stronger evidence that the configuration is applied than the workspace binding alone; cite it.
7. **"Since 2023, installers can read a small metadata file"** has no source in the record. Cite LH012.
8. **Table label.** "Project or release deleted by its owner" should include a single file; the code is the same.
9. **LiteLLM.** Its total fell most of the 50, to 0.113 of the earlier days. That is worth a line, since it is one of the eleven libraries in the pace piece and the subject of LH040's March check. It does not show what March's rows held.
10. **LH056's notice** is true: every class and reading stands without the two releases. The ratios do move (1.26.1 by installers from 1.77 to 1.90 times the median to 1.60 to 1.73), which could be added.
11. **Short forms.** The notice for Seven nothings applies to its short form. The short form of Old versions, new Pythons doesn't carry the affected test and needs none.

The notices for LH040, LH066, Old versions and Seven nothings are true of their texts and at the right strength. "Correction" is right for the pace pieces and What a download shows, which called every row a download. "Later evidence" is right for the others.

## Verdict

Version 0.1 is not ready for release. The answers to Q1 to Q3 stand, and no figure in it is wrong. After the six fixes, all in wording and coverage, it can go to the reader review.

## Resolution, by the driving session

22 December 2026. All six must-fix points are taken in record 0.2, in the wording proposed or close to it. Optional points 1 to 8 and 11 are taken; 9 (litellm's fall) and 10 (LH056's ratios) are left here, since neither changes a reading. The review's cost: 3.26 USD at list rates.
