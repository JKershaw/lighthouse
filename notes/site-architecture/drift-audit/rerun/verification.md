# Verification of the re-audit findings (15 December 2026)

Each of the 50 findings in front.md, su.md, cost.md, mfb.md and ref.md was checked against the built site and its sources. The pages and records were the only evidence; no account of the fixes was used.

The site was rebuilt from a clean tree at 3141ad7. The footer showed "f64b78e with uncommitted changes", so the build was stale. During the check, a later commit, 4f1071b, landed. It changes only articles/rules-for-robots.md, investigations/ai-cost-and-spread.md, programme.md (the LH047 line), studies/LH047/LH047.md and three notes. The site was rebuilt again at 4f1071b (footer "at commit 4f1071b"). Every verdict below holds at both commits.

Counts: 45 RESOLVED, 5 PARTLY, 0 NOT RESOLVED, 0 NO LONGER APPLIES.

| ID | Verdict | Evidence |
|---|---|---|
| D-front-1 | PARTLY | /releases/, 15 December now lists "Correction: Where does a software update go once it is released?, its short form" (site/lib/indexes.js releaseIndex adds short-form notices). /corrections/ "Revisions shown without a notice" still has no line for the short form's `revised: 2026-12-15` Version 1.1, because revisionIndex still filters `!p.short`. |
| D-front-2 | RESOLVED | /follow/ now reads "contains only the dated notices on released pieces, their short forms and essays, each titled with its kind and the piece it is on". Feed titles carry markers, e.g. "Correction: Where does a software update go once it is released? (short form)" and "Later evidence: What the watch would see … (essay)". |
| D-front-3 | RESOLVED | site/this-week.md:52 (shown on / and /this-week/): "we read that, after seeing the counts, as making "no longer served" the likelier reason, on the untested assumption that the counters were still being updated". This matches LH063 In short. |
| D-front-4 | PARTLY | This week (site/this-week.md:54, / and the card's Latest line) now says "fell on 11 December for the first time in the 59 days we hold … something we noticed only after seeing the values". releases.md:10 (surface B) still says "after its first fall on 11 December", with no window. |
| D-front-5 | RESOLVED | The / card and the /investigations/ai-cost-and-spread/ "Where it stands" line now say "No reviewed current account yet" with no Provisional badge. |
| D-front-6 | PARTLY | The /watch/ card is now dated "Developing story · 30 November 2026", which matches watch/php.md `ended: 2026-11-30`. Its kind and summary are still fixed strings: site/lib/repo.js:705 has `entryKind: "Developing story"` and `compactSummary: "Reviewed notices and unreviewed watch logs in one dated thread."`. So the card still does not say that the story ended, while /watch/php/ says "Developing story, ended". |
| D-front-7 | RESOLVED | Home kickers now show a state with the date: "Model-found flaw · Revised 15 Dec", "What we can see · Revised 5 Dec" (site/_includes/home.njk:30). The label wording is a separate issue; see new disagreement 5. |
| D-front-8 | RESOLVED | README.md:26: "stands as released: a planned revision waited for PHP's own advisory … when the keeper dropped the revision on 15 December 2026. The watch log holds what those sources showed at each read to 30 November". site/sections.md:126 now says "The site's home page shows only README.md's first paragraph". |
| D-su-1 | RESOLVED | programme.md:67 now has "four of the nine found (four of eight if mcp-mesh …) … post hoc … Record version 0.3 of 3 December 2026 made this correction", and names record "version 0.3 (answer aligned 15 December 2026)". This matches LH007 `version: 0.3`. |
| D-su-2 | RESOLVED | programme.md:73: "uv's 81.3 per cent … close to its 78.6 per cent … the installer share alone does not show the mechanism; … 1.01 per cent … too few to have carried it either way … (post hoc, two comparisons) … only in part". It names version 0.3, which matches LH005. |
| D-su-3 | RESOLVED | programme.md:83: "*Later evidence, 3 December 2026.* … agentcrew's images held 1.27.0 from 8 April … So the four in nine counts repositories". |
| D-su-4 | RESOLVED | studies/LH053/LH053.md:3: "version 0.3 is the reviewed version, and 1.0's changes after the recheck are unreviewed". :20 says "version 1.0, whose figures and readings are those of reviewed version 0.3". The In short says "Version 0.3 of this record is reviewed … 1.0 changed only status lines … no reviewer has read those changes". investigations/software-updates.md:105 says the same. /studies/LH053/ shows Provisional, which is now consistent. |
| D-su-5 | RESOLVED | /studies/LH013, LH030–LH034, LH037, LH039, LH040, LH046, LH049, LH056, LH057, LH060 and LH063 now read "Latest read, <date>, covered by the reviewed record above (version X)". No badge and no "(unreviewed)". |
| D-su-6 | RESOLVED | programme.md:29 now states "This list is not complete: most studies answered since mid-November 2026 … are answered on their investigation pages, which … give every study's current answer". This is the finding's second fix. |
| D-su-7 | RESOLVED | The last sentence of investigations/software-updates.md now points to "the top of this page, from the schedule, with any work waiting" and to proposals.md, not to the programme. |
| D-su-8 | RESOLVED | investigations/software-updates.md:110 (LH060): "with no piece of its own; one finding is carried by the piece on watches that looked and found nothing". |
| D-su-9 | PARTLY | The card date is now 30 November (the date of `ended`). The kind is still "Developing story", not "Developing story, ended" (repo.js:705; /watch/ against /watch/php/). |
| D-su-10 | RESOLVED | site/lib/repo.js:171 adds " with uncommitted changes" when `git status --porcelain --untracked-files=no` is non-empty. The stale build carried that marker ("f64b78e with uncommitted changes"). A clean rebuild reads "3141ad7", then "4f1071b". Residual: untracked new files, such as a new note, do not set the marker. |
| D-cost-1 | RESOLVED | /studies/LH041, LH042, LH046, LH047 (at 3141ad7), LH051, LH052, LH055, LH061 and LH062 read "covered by the reviewed record above (version …)". |
| D-cost-2 | RESOLVED | studies/LH047/LH047.md:17 In short: "A short paper … The web's rules for robots are mostly requests, was released from version 0.3 on 19 November 2026". This is shown on /studies/LH047/. |
| D-cost-3 | RESOLVED (the notice addresses it; its review is in progress) | articles/rules-for-robots.md now has "Later evidence, 15 December 2026. Near the end we say we'd check one later week … We did, on 23 November …". It gives the week-47 figures (2 robots.txt breaks, 53 rule breaks, 1,649 requests), explains the fall from 8 November and links the record. The planning sentence at :79 is unchanged, but the notice now resolves it. At 3141ad7 the notice said "12 of 1,170" and record 0.6. At 4f1071b it says "12 of 1,190" and record 0.7, which matches the record's new W5. |
| D-cost-4 | RESOLVED | studies/LH055/LH055.md: "Round 2 (unreviewed)" and "Round 3 (unreviewed)" markers are gone. The three remaining "(unreviewed)" strings are in the review history and Corrections, about versions 0.4 and 0.7. :379 records the relabel. |
| D-cost-5 | RESOLVED | investigations/ai-cost-and-spread.md:36: "the first dated re-read, on 18 November, got it, and round 3 below weighs it". The "unreviewed observation, for the final round" wording is gone. |
| D-cost-6 | RESOLVED | The same programme.md:29 statement says the list is incomplete and that the investigation pages give every study's current answer. |
| D-cost-7 | RESOLVED | investigations/ai-cost-and-spread.md:30 now says "two released articles of this investigation's own". The LH043 line (:59) names "The piece on watches that looked and found nothing, released 27 November 2026, tells this finding from the unreviewed record". |
| D-cost-8 | RESOLVED | /studies/LH068/ reads "last changed 15 December 2026", which matches its latest read and `git log -1 -- studies/LH068` (15 December 14:12 UTC). |
| D-cost-9 | RESOLVED | Same as D-su-10. |
| D-mfb-1 | RESOLVED | /studies/LH038/ (21 Nov, v0.4), /studies/LH064/ (2 Dec, v0.3) and /studies/LH036/ (14 Dec, v0.4) read "covered by the reviewed record above". |
| D-mfb-2 | RESOLVED | /studies/LH036/ now renders the second paragraph ("By 14 December Ubuntu's main kernel package is fixed …" and "… until 11 January 2027"). |
| D-mfb-3 | RESOLVED | studies/LH038/LH038.md:6 `status: released 2026-11-18; carried also by articles/model-found-flaw-dates.md …`. /releases/ lists it on 18 November. :8 "published on the investigation page on 18 November 2026 (no article)" is consistent with that date. |
| D-mfb-4 | RESOLVED | The /releases/ publication record on 30 November now lists LH036 ("How do the public signals about CVE-2026-98432 move …, released as a reviewed record, also carried by a piece"), generated from LH036 `status: released 2026-11-30`. |
| D-mfb-5 | RESOLVED | On /investigations/model-found-bugs/, "Pieces, in reading order" now shows "… (short form) Correction, 15 December 2026" beside the piece. The list is generated from the notices. |
| D-mfb-6 | RESOLVED | programme.md:29 names "every released record of when a model finds the bug" as answered on its investigation page. |
| D-mfb-7 | RESOLVED | investigations/model-found-bugs.md:44: "The disclosure timeline read on 17 November and, under an amendment of 20 November, once more on 21 November". |
| D-mfb-8 | RESOLVED | studies/LH064/LH064.md:7: `model disclosure: … the model-found flaw's exploit and post are Anthropic's, and every agent that wrote or reviewed this record runs on an Anthropic model …`. |
| D-mfb-9 | RESOLVED | Same as D-su-10. |
| D-ref-1 | RESOLVED | As D-su-1 (programme.md:67). |
| D-ref-2 | RESOLVED | As D-su-2 (programme.md:73). |
| D-ref-3 | RESOLVED | As D-su-3 (programme.md:83). |
| D-ref-4 | RESOLVED | Every Answered entry (LH000–LH052, 22 entries) now names a record version and "answer aligned 15 December 2026". Each named version equals the record's `version:` at 3141ad7, and `node site/content-check.mjs` reports nothing. |
| D-ref-5 | RESOLVED | The 2 December checkpoint text (programme.md:91) no longer holds 15 December insertions. A separate line follows it: "*Later, 15 December 2026:* … OpenAI arm was closed …" (:93). The rule sentence (:107) does not name the "Later" convention. |
| D-ref-6 | RESOLVED | programme.md:291: "was planned on 25 September 2026 to hold … LH002's piece was released on 26 September and the map of instruments (LH035) on 7 November; LH001 has no record yet" (there is no studies/LH001). |
| D-ref-7 | RESOLVED | studies/LH050/LH050.md:107: "its weekly reads began on 19 November, after this version, and are not in it". :115: "Ukraine series. Done: … That read spent Amendment 1's bound". |
| D-ref-8 | RESOLVED | studies/LH050/LH050.md:113: "the essay (R-0176) and the article (R-0177)". |
| D-ref-9 | RESOLVED | studies/LH050/README.md:3: "These ledgers are the study's instruments, not its results: what they hold is reported in the record". |
| D-ref-10 | RESOLVED | site/lib/model.js:11: `title: 'Its current version has completed its reviews'`. The footer key (base.njk:47) is rendered from the same table and agrees with glossary.md:73. |
| D-ref-11 | RESOLVED | Old unreviewed reads carry no badge, e.g. /studies/LH053/ "Latest read, 29 November 2026 (unreviewed)." Live appears only on recent reads (LH050, 10 Dec; LH068, 15 Dec). |
| D-ref-12 | RESOLVED | As D-su-4. |
| D-ref-13 | RESOLVED | /articles/ now shows "Corrected 3 December 2026" (what-moves-a-pin), "Corrected 15 December 2026" (model-found-flaw-dates) and "Later evidence 15 December 2026" (rules-for-robots). Piece headers match. /essays/ shows "Essay · interpretation · Corrected · 8 November 2026". The home kickers are not covered; see new disagreement 5. |
| D-ref-14 | PARTLY | observations.md:3 no longer claims the table is current on 24 November ("a version it names is the one current when that row was last touched"). It adds "the study index above gives each record's current version", but the generated index (site/_includes/generated-observations.njk) has only the columns Study, Investigation, Reads recorded and Newest checkpoint, with no version. So the reader is pointed to a version the page does not show. |

## New disagreements

1. **LH041 says it is not released, but its header says released.**
   - The In short (studies/LH041/LH041.md:16, shown on /studies/LH041/) ends "This version has had an evidence review, a reader-and-inference review and a fresh agent's recheck …; it is not yet released."
   - The header (:6) says `status: released 2026-11-09 (as a reviewed record, no piece)`, and :20 says "(reviewed 7 December 2026; a released record, no piece)".
   - /releases/ lists the record on 9 November 2026.
   - The dated programme checkpoint of 9 November (programme.md:123) also says "Record 0.3 … not released". That is historical, but it conflicts with the release date the header now gives.
2. **LH044 says it is not released, but its header says released.** The In short (studies/LH044/LH044.md:20, shown on /studies/LH044/) says "(after an evidence review, a reader-and-inference review and a recheck; not released)". The header (:7) says `status: released 2026-12-06 (as a reviewed record, no piece)`, and /releases/ lists it on 6 December 2026.
3. **observations.md:3 promises versions the page does not show.** It says "the study index above gives each record's current version", but the generated index has no version column (see D-ref-14).
4. **At 4f1071b, the investigation page calls LH047 0.7 reviewed; the record says it is not.** This commit landed during the check and is part of the robots-notice review chain.
   - investigations/ai-cost-and-spread.md:65 says "**Reviewed record, version 0.7 (15 December 2026)**".
   - studies/LH047/LH047.md has `version: 0.7` and `reviewed: 0.6 (R-0124, R-0125, R-0126)`.
   - /studies/LH047/ (rebuilt at 4f1071b) shows "A study Provisional".
   - The robots piece's notice and colophon now cite record version 0.7.
5. **Home kickers use a weaker label than the listings and piece headers for the same piece and date.**
   - / shows "Model-found flaw · Revised 15 Dec", "What we can see · Revised 5 Dec" and "Rules for robots · Revised 15 Dec".
   - /articles/ and the piece pages show "Corrected 15 December 2026", "Corrected 5 December 2026" and "Later evidence 15 December 2026".
   - home.njk:30 hard-codes `Revised` whenever `k.revised` is set. The label is true but weaker, which is what D-ref-13 asked to stop.

No other mismatch was found in these checks:
- Release days on /releases/ against the 27 records with `status: released YYYY-MM-DD`.
- Study-page and /studies/ read labels against `reviewed:` versus `version:`, at 3141ad7.
- Record versions named next to record links on the four investigation pages.
- Programme Answered versions against the records.
- "Not released" sentences in the bodies of released records, apart from items 1 and 2.

## Who and what

This verification was done by a fresh Claude Code subagent on Opus 5.5 (claude-opus-5-5), on 15 December 2026. It read:
- the five rerun finding files;
- built pages in site/_site, rebuilt at 3141ad7 and again at 4f1071b: /, /releases/, /corrections/, /follow/, /feeds/watch.xml, /this-week/, /watch/, /watch/php/, /articles/, /essays/, /studies/, about 30 study pages, three investigation pages and /observations/;
- source files: README.md, programme.md, releases.md, observations.md, site/this-week.md, site/sections.md, the investigation pages, the record headers and relevant lines of LH002–LH068, studies/LH050/README.md, watch/php.md, articles/rules-for-robots.md, articles/short/where-software-updates-go.md and glossary.md;
- site code: site/lib/indexes.js, repo.js and model.js, and site/_includes/home.njk, index-follow.njk and generated-observations.njk;
- schedule/due.csv rows for LH013, LH041, LH050 and LH053, and notes/writing.md:17 (the release rule).

It did not read notes/site-architecture/04-drift-audit.md or any commit message. It edited no file except this one; the rebuilds touched only the ignored site/_site.

## Resolution, by the driving session (15 December 2026, commit b889581 and after)

- D-front-1: the short form's 15 December revision has a same-day Correction notice, listed under "Notices on short forms"; the "Revisions shown without a notice" list now holds only revisions no same-day notice shows (site/lib/indexes.js revisionIndex), including a short form's own when its full form lacks it, so /releases/ no longer lists a noticed revision a second time.
- D-front-4: releases.md's LH036 note now gives the window ("for the first time in the 59 days we hold").
- D-front-6 and D-su-9: an ended story's card reads "Developing story, ended", with a summary that says so (site/lib/repo.js).
- D-ref-14 and new disagreement 3: observations.md now points to each study's own page for its current version.
- Commit-marker gap: the footer now marks a build with untracked files as uncommitted (ignored files, such as the built site, do not count).
- New 1 and 2: LH041's and LH044's openings say when they were released; content-check now flags any record whose header says released while its In short says "not released" (a test covers it). programme.md's checkpoint of 9 November is dated history and is left as written.
- New 4: settled by the release of LH047 0.7 after its recheck (R-0306); the record's header now reads `reviewed: 0.7`.
- New 5: home-page kickers use the piece's latest-change label (Corrected, Later evidence, Revised) from the same displayState as /articles/ (site/_includes/home.njk).
