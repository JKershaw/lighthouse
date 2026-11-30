# R-0192: LH036 version 0.3, recheck of what the two reviews wrote

Rechecker: a fresh Claude Code subagent on Opus 5.5 (claude-opus-5-5), 30 November 2026, under AGENTS.md step 4 (one reading of what a round wrote in response to reviews; not a chain). Model disclosure: the study follows an exploit Anthropic described, and this rechecker runs on an Anthropic model. Offline; no network requests; nothing committed by the rechecker.

**Verdict: cleared**, with four small corrections made in studies/LH036/LH036.md and listed below. No figure and no conclusion changed.

## Scope

The changes from the draft commit 50c00e4e ("LH036: interim record 0.3 ... (unreviewed)") to HEAD (1bab933f) in studies/LH036/LH036.md: those made by the evidence review notes/R-0187-lh036-v03-evidence.md (reviewer edited the record directly) and by the driving session's resolution of the reader-and-inference review notes/R-0191-lh036-v03-reader.md.

## What was checked, and against what

- **Same-day EPSS comparison.** Reran `python3 -I studies/LH036/review/r0191_epss_same_day.py`; output byte-identical to the retained r0191_epss_same_day.out. It reads LH048's retained EPSS bodies of 23 and 30 November and LH054's of 30 November. 19 flaws with a 20/21 November pair; two stepped on 21 November: CVE-2026-98432 (0.00777 to 0.82130, x105.7) and CVE-2026-99288 (0.00289 to 0.00591, x2.045), which rounds to the In short's 0.29 to 0.59 per cent. Of the other 17, 16 unchanged and CVE-2026-113212 up x1.070. The "0.3 points" and "81 points" in the Answer check (0.302; 81.35).
- **The 17 are flaws LH048 follows from the post.** studies/LH048/selection.json: CVE-2026-33096 (Windows, named by the post), CVE-2026-43715 (Safari S1, identified), CVE-2026-113192 (Chrome C1/C2 candidate, ambiguous), and the 14 CVEs of the linked set, Chrome entries the release note the post links credits to Xinyang Ge, one of the post's listed contributors (studies/LH048/brief.md, selection rule). Confirmed. Since the post names only two, the Answer now says what the 17 are.
- **Other kept EPSS series.** A search of the other studies' retained data for EPSS bodies found none beyond LH036, LH048 and LH054 (LH035's hits are literature metadata), so "the 19 flaws whose daily scores Lighthouse's studies keep for 20 and 21 November" holds.
- **No cause implied.** The In short says nothing read says why either score moved; the Answer calls the shared date a coincidence with no cause read. Holds. The opening's earlier "25 days after the post" anchor is gone.
- **"Model's forecast".** Accurate for EPSS, but in the In short it sat a sentence after "its model wrote a working exploit", so a reader could take it as Anthropic's model. Corrected (2).
- **Red Hat, three entries.** notes/R-0187-lh036-v03-evidence/reproduce.out: RHEL 9 kernel-rt and RHEL for NVIDIA 26 Affected at 2 November, absent at 5 November; RHEL AI 3 Affected 5 to 23 November, absent at 26 November with "RHEL AI" gone from the body; OpenShift rows left Affected when fixed releases were listed. Matches the record's Measure 4 ("Three Affected rows ...") and the In short.
- **SUSE 44 of 121 unchanged since 19 November.** reproduce.out: Released 42 on 16 November, 44 at 19, 23, 26 and 30 November; 121 with a main kernel package from 16 November; OnlyAffected 73 from 16 November. In short correct. The Answer's "with 73 listing only Affected, a count unchanged since 16 November" was true of the 73 but read as contradicting the In short; corrected (4).
- **SUSE dates.** Retained studies/LH036/data/read-2026-11-30T1416Z/suse.raw.gz: "SUSE-SU-2026:24386-1, published Thu Oct 29 13:04:53 CET 2026" and the same stamp for 24422-1 (12:04:53 UTC); reproduce.out shows the same earliest stamp at all ten reads and none before 28 October. studies/LH038/LH038.md version 0.4: Release Date of 24 October on the four earliest followed advisories' own pages; announcement list and CVE page on 29 October; what the Release Date marks not stated; "announced" and "released" kept apart. The record's wording is consistent with LH038 0.4 and does not revive 0.3's withdrawn reading.
- **Other R-0187 changes.** The post's bytes (same at the first two reads) and EPSS's ~30-day return window are as R-0187's reproduce.out shows; the stop wording matches the brief's amendment; the post hoc label on the list of changes around the step is present.
- **Absolutes and windows.** "didn't step"/"doubled" now carry "that day"; "every affected Ubuntu release", "no product as still affected", "No tracker page we read" sit under "By 30 November"; CISA's absence is dated to the catalogue of 27 November.
- **Post hoc labelling and test.** The Answer labels the comparison post hoc with one date; the In short did not; corrected (1). AGENTS.md asks a round that puts a post hoc reading on a public surface to name what will test it; proposals.md holds P-0057 for this, and the Answer now names it (3).
- **Style.** No internal codes in the In short; British English; no em or en dashes in the file (checked by code point).

## Changes made

1. In short: "The same day the person-found kernel flaw ... also doubled ... while the 17 other flaws ... didn't step" followed a sentence ending on 29 November, so "the same day" could be read as 29 November, and "step" is undefined there. Now: "On 21 November, too, the person-found kernel flaw we follow for comparison doubled, from 0.29 to 0.59 per cent, while none of the 17 other flaws we follow from Anthropic's post doubled that day (a check made after the scores were seen)".
2. In short: "a model's forecast" now "a statistical model's forecast".
3. Answer: added which 17 flaws are followed from the post, and that P-0057 would test the same-day pattern on EPSS's whole published daily file.
4. Answer: "with 73 listing only Affected, a count unchanged since 16 November" now "with 73 listing only Affected (the 44 unchanged since 19 November, the 73 since 16 November)".

Also updated, as the task asked on clearing: the header's version line, the Answer's status sentence and the Limits "Reviews" bullet now say R-0191 was resolved and R-0192 cleared both rounds' changes; a Corrections line was added. These corrections are listed here and not sent to another reader, as step 4 says.
