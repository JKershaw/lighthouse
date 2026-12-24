# R-0333: evidence review of LH050's final record, version 1.0

**In short.** The final record on armed robots is mostly sound: its quotations, its matrix counts, its reading of the Geneva text and Ukraine's figures all match the kept sources. Four things must be fixed before release. A count of newly linked conference papers is wrong (22, not 18). The record and the article say or imply that Lighthouse holds no readable record of an armed ground robot, when our own sweeps opened one from the US Army. The essay says the weekly pages showed no change, though one of them did. And the article's colophon still carries a placeholder.

Reviewer: a fresh Claude subagent, reported by the harness as Claude Opus 5.6 (claude-opus-5-6), under Claude Code, 24 December 2026, given the task by the research run that wrote version 1.0. Its agreement is a review contribution, not independent confirmation. Nothing was fetched. Apart from this note and `studies/LH050/review/r0333_*`, nothing was edited. Cost: not measured here.

Read at: `studies/LH050/LH050.md` version 1.0 (commit 26b2871) and the uncommitted edits to the article, the essay and the investigation page.

## What was checked

- **Quotations.** Every quoted string of six characters or more in the record, the article, the investigation page and the collection-stop checkpoint was searched for in every kept body ([r0333_checks.out](../studies/LH050/review/r0333_checks.out), section 3). All those attributed to a source are there. The strings not found are the record quoting itself or the brief. The essay's changed passages contain no source quotation; the rest of the essay was not rechecked.
- **Matrix.** Rebuilt, byte-identical. Recounted: 45 cells, 7 supported, 23 not established, 14 unavailable, 1 conflicting. The readable rows give stage 4 of 4 and control 1 of 13. All correct.
- **Closing script.** `final_check.py` replays identically. For the Foundation reports it sees only `<p>` text of 60 characters or more, so it misses headlines, subheadings, bylines and shown dates. An independent comparison of all visible text ([r0333_panel.out](../studies/LH050/review/r0333_panel.out)) covers those too. The three article texts, headlines and publication dates are the same at all seven reads. What moved is around them: story lists, buttons, "GMT" added to The Next Web's shown date, and one sidebar byline label. The record's conclusion holds.
- **Policy pages.** The same comparison supports "nothing in the text" for UN Geneva, the ICRC's FAQ and the JSP 936 page. The conference page row does not hold (must fix 1).
- **Policy table.** PA-S19, S20, S33 to S36, S39 to S42 and S44 were read as extracted text. Each cell is supported, with the two reservations under should fix 1 and 2.
- **Ukraine.** All five notices' monthly figures were re-extracted. The sum is 203,019, English and Ukrainian agree, and the revisions are 1, 34 and 3. No notice explains them.
- **Claims cited.** Every claim ID cited in the record was read against its sentence, and the sources behind the Foundation, Changi, policy and Ukraine claims were read for the statements used.

## Must fix

1. **The count of working papers that gained links.** Record, weekly panel: "Eighteen working papers that the conference page listed by symbol gained links to files in December (twelve seen on 17 December, six on 24 December)", and in the table "in December only links and labels for papers already listed".
   Evidence: `data/2026-11-27T1415Z/bodies/S16_unoda.html` against `data/2026-12-03T1414Z/bodies/S16_unoda.html`. WP.4, WP.21, WP.22 and WP.23 had no link on 27 November and have one on 3 December. The 3 December checkpoint missed them, because it compared visible text only. A second entry for WP.12 (Russian Federation) was also dropped by 3 December. Output: [r0333_links.out](../studies/LH050/review/r0333_links.out).
   Proposed: "Twenty-two working papers that the conference page listed by symbol gained links to files between 27 November and 24 December (four seen on 3 December, which that day's checkpoint missed, twelve on 17 December and six on 24 December; derived, review/r0333_links.out). None was read." In the table: "in December, links and labels for papers already listed, and one duplicate entry removed", basis "Checkpoints, and review/r0333_links.out for the links".
   The 24 December checkpoint also says eight entries remain without links, including WP.3 and WP.6. In the kept page both are linked, as are CCW/CONF.VII/1 and 2, and four remain: WP.12 and WP.24 to WP.26. Checkpoints are history, so a line in the record's Corrections is enough.

2. **"We hold neither", and "No record turned up".** Record, What this method can and cannot observe: "What would settle the question left open is a readable first-party or independent record of an armed ground robot that has been tested or fielded. [...] We hold neither." Article notice: "No record turned up of who controls force for a robot that carries a weapon."
   Evidence: Lighthouse's sweeps opened a US Army page on 13 November and again on 15 December (`notes/horizon/2026-11-13T1452Z/scout-6-policy.md`, row 14; `notes/horizon/2026-12-15T1210Z/scout-6-policy.md`; proposals.md L-0083 and L-0311). As the sweep notes give it, an armed unmanned vehicle with a remotely operated gun was delivered for a demonstration, with soldiers "on the loop, rather than in the loop" and "retaining positive control of lethal decisions". L-0083 and L-0124 list others whose reports speak of operator control. They were rightly not admitted as cases. But the record says of the leads only that nothing was found on who controls the Haiti robots, so a reader learns of the silent lead and not of those that speak. That bears directly on whether public records are silent. This reviewer read the sweep notes, not the Army page.
   Proposed for the record, in place of "We hold neither": "This study admitted neither. Our sweeps have opened at least one page of the first kind, a US Army account of an armed vehicle delivered for a demonstration, which speaks of soldiers "on the loop" (proposals.md, L-0083 and L-0311). It is an unreviewed lead, seen outside the study's rules, and a statement of intent rather than evidence of practice. It does suggest that public records aren't wholly silent, and it is where a renewal should start." In Limits, after the sentence on Haiti: "Some of the others do say something about operator control, as the sweeps noted them; none was assessed here."
   Proposed for the article notice: "None of the pages we reread says who controls force for a robot that carries a weapon. Our wider searches did meet a few reports about other armed robots, some with a line about operators keeping control. We haven't assessed them, and this study's rules didn't let us add them."
   The article's "didn't search for new reporting" then needs "in this study".

3. **The essay says the pages showed no change.** "It could have seen a change on those pages, such as an edit to one of those four articles that mentions a delivery, a withdrawal or a control arrangement, and it saw none".
   Evidence: the conference page had changed at five of the six weekly reads (all but 10 December), and on 26 November it first listed the adopted final document.
   Proposed: "It could have seen an edit to one of those four articles that mentions a delivery, a withdrawal or a control arrangement, and it saw none; the conference's page did change, as its documents were posted; and it didn't look for new reporting." The colophon's "saw no such change" then becomes "saw no such edit".

4. **A placeholder in the article's colophon.** "rewrote the last paragraph when the weekly rereads ended, after REVIEWS11". Replace it with links to the actual reviews, or remove it, before release.

## Should fix

1. **The interpretation sentence is too general.** "It does not adopt the negotiating mandate, the longer meeting time or the 2027 date that the proposals we read asked for." The unattributed proposal (PA-S20) asked for 2028, the date adopted. Only the seven states and the ICRC asked for 2027, only PA-S20 and the seven states asked for more days, and the Non-Aligned Movement's paper sets neither.
   Proposed: "It does not adopt the negotiating mandate that three of the texts we read proposed (C054, C086, C088), the longer meeting time in two of them (C054, C086) or the 2027 date in two (C086, C088)."

2. **Human control and the endorsed elements.** The table says the phrase does not appear in the adopted text, and the record says the unread elements document "may say more about human control". Papers we did read already say something. The ICRC (PA-S40, para 47) says the expert group "confirmed that control and human judgment is needed for compliance with international law in armed conflict", and the Non-Aligned Movement's paper (PA-S42, para 8) welcomes a conclusion to that effect. The Holy See (PA-S41, para 13) quotes a draft of the group's report. Without this, a reader may take the point as dropped.
   Proposed, after "may say more about human control (C097)": "Two papers we read say the group's report does: the ICRC says it "confirmed that control and human judgment is needed for compliance with international law in armed conflict" (PA-S40, para 47), and the Non-Aligned Movement's paper welcomes that conclusion (PA-S42, para 8). We have not checked this against the report." The article's matching sentence could carry the ICRC's words.

3. **Ukraine's December notice mentions an armed type.** The record says no document states whether a counted mission was armed. That is right. But both December notices close by recalling that the ministry codified a "reconnaissance-and-strike" ground vehicle, without linking it to the counted missions. C106 notes it for the English version; C108 omits it for the Ukrainian.
   Proposed: add "The December notice does recall, separately, that the ministry has codified a "reconnaissance-and-strike" ground vehicle, without tying it to the missions it counts (C106)." Add the same note to C108.

4. **"One of them drawing on an interview" (Limits).** Both eWeek and The Next Web attribute the chief executive's remarks to CNBC, and TechCentral cites a Forbes article. Proposed: "two of them relaying the same CNBC interview and one citing Forbes".

5. **"Of the 36 baseline requests, 13 ended unavailable".** Eight of the 13 were never requested, because robots.txt refused them, and one (LH050-R031) was a page then read at another address. Proposed: "Of the 36 baseline log rows, 13 are marked unavailable, eight of them never requested because robots.txt refused us".

6. **The replacement search.** "found no first-party test record in its first ten results" should add "judged from site and title; none was opened", as the article and the retained search file do.

7. **Collection and review effort.** The brief promises it with the statement of what the method can observe. The header defers cost to the closing checkpoint, but the section doesn't mention effort. Add one sentence there saying so.

8. **"Slots filled".** The Main Committee draft (PA-S36, para 17) also held a placeholder in the preamble and declaratory part, which was never adopted. Proposed: "Slots in the parts adopted filled by Decision 1 [...]".

9. **The Haiti leads' numbers.** The record cites only L-0083 and L-0124, and neither covers Haiti. Add L-0188, L-0256, L-0279 and L-0297.

10. **The basis column.** The three unchanged policy pages now have a replayable comparison. "What rests on checkpoints alone" can drop them and cite review/r0333_panel.out.

11. **Investigation page.** Its "Candidates our sweeps have already seen" is accurate but doesn't say that one is a first-party page that mentions control. Say so in the same words as the record. The header still says `attention: active` while the text says it rests; the closing checkpoint should settle that. "We reread eight fixed pages each week" should note, there and in the article, that one page didn't answer in one week.

## Agreement between the pages

On the cases, the policy text and Ukraine, the record, investigation page and article agree at the same certainty, and unread sources are described as unread. They part company only where listed above: the essay on change (must fix 3) and the article notice on what turned up (must fix 2). The collection-stop checkpoint's counts and gaps are right.

## What could not be checked

- Assembly's article after 19 November: no body is kept. For 13 and 19 November the two derived files hold the same article-text hash, so that pair can be compared.
- The US Army page and the other sweep leads: only our notes on them were read.
- The elements document, the issued final document and the linked working papers: unread, as the record says.
- Whether pages load further text by script.
- Rendered pages and figures: no figure changed, so none was looked at.

## Verdict

**Not cleared.** Four must-fix items, all repairable by wording from files already held. None changes the matrix, the policy finding or the main conclusion that the readable sources don't say who decides on force in practice. Must fix 2 narrows what may be said about what Lighthouse has seen.

## Resolution, by the driving session

All four must-fix items and the should-fix items were taken on 24 December 2026, except the note proposed for claim C108, which already carries it, after the link counts, the ICRC paper's paragraph 47 and the sweep notes behind L-0083 and L-0311 were checked against the kept files. The investigation's attention field changes with the closing checkpoint. The changed passages are read in the reader review and the recheck that follow.
