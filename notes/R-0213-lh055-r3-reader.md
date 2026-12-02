# R-0213: reader-and-inference review of LH055 record 0.8 (round 3)

## What a reader would believe, written before reading the record

**The finding, said back.** Nobody has shown in public that the people running ARTEX used stolen AI keys to pay for the computing behind their search for more keys. Only Amazon says this happened, and Amazon is relying on the attackers' own agent logs, which it admits it can't check. Two more weeks of reading changed nothing about that. So the answer is "we can't tell", not "it didn't happen".

**What seems observed.** Amazon's decoys, posing as AI services, received the agents' working prompts. Check Point read attackers' consoles and found agents claiming cash-outs that never happened, and it counted how often people typed instructions: 27 prompts in two weeks in one campaign, none beyond the first goals in two others. Wiz saw sign-in attempts that mostly failed. Google's responders saw stolen cloud access used to run AI, with huge one-day bills, in cases not linked to ARTEX. The six main reports didn't change in meaning over nine re-reads.

**What seems explained.** Several apparent confirmations are one source repeated: the FBI's console count and Equixly's details come from Check Point, and Microsoft's figures restate its own earlier ones.

**What seems to cause what.** Nothing is claimed as caused. Check Point's false cash-outs suggest ARTEX agents' own reports can be wrong, which is what Amazon's caveat warns about, though that was a different campaign.

**Limits a reader would notice.** Check Point had no baseline copy; Microsoft's 21 October report was never opened; reports the sweep didn't keep weren't seen; the nine read checkpoints are unreviewed; this round's own reviews aren't finished. The status header is very long and dense, and E1 to E4 are named without being explained.

## Stage 2: against the record

Read for this stage: studies/LH055/ (LH055.md, brief.md, links_r3.csv, round 3 rows of claims.csv, scripts/r3_tables_output.txt), the retained texts of Check Point (data/read-2026-12-01T1414Z/text/P05.txt), Google (data/intake-2026-11-18T1419Z/text/H01.txt), Microsoft (data/intake-2026-11-27T1415Z/text/H02.txt) and Wiz (data/intake-2026-12-01T1416Z/text/H03.txt) at the cited lines, the baseline and 1 December Microsoft copies for the 8b furniture judgement, the investigation page's ARTEX paragraphs and line 92, and programme.md's ARTEX lines in Next. `python3 -I scripts/r3_tables.py` reproduced scripts/r3_tables_output.txt byte for byte (diff empty, 2 December 2026). I made no new calculation, so nothing is added under review/.

### What the round establishes

What I believed after stage 1 matches the record on the main point. Measured: none of the six panel pages changed in meaning across ten copies (P01 and P02: 0 lines; P03's 33 lines are related-post cards, tags and side boxes, which I confirmed in the two copies; P05's 10 are menu counters). Check Point's wallet check contradicts agents' reported cash-outs in one campaign (P05 line 127). Its prompt table has 27 rows (script, lines 91 to 117). Google reports, from incident response, stolen cloud access consumed for AI (H01 lines 144, 158, 160). No new source bears on Amazon's Campaign 1 (0 of 24 codings). "Inconclusive, because the evidence that could tell the explanations apart is held by Amazon, victims and providers" is well supported. The measurements can't be right while that explanation is wrong, because the explanation claims nothing beyond the measurements. The panel design answers "did these pages change?", which is a narrower question than the title asks. The record says so itself (Next, *Continue*).

### Material claim problems

1. **Google's account presented as "the shape Amazon describes".**
   - Passages:
     - LH055.md, Next, the proposed investigation-page line: "that is the shape Amazon describes, seen from the victims' side, in other people's operations".
     - Answer, the bullet heading "One independent origin for the mechanism's shape, outside ARTEX".
     - The In short's "Google describes stolen cloud access being used to run AI".
   - Evidence: Amazon's shape is a loop, in which consumption enables further key hunting and more resources come back (L5, L6). Google supports L1 to L4. Its one L5 sentence is "further exploitation of the compromised network" on stolen compute, in a table summarising TTPs across intrusions (H01 line 158). Its gateways serve resale, and L6 is unknown (links_r3.csv; 8a says all of this). The proposed public line drops 8a's qualifications.
   - Resolution: the line and the heading should say Google shows the first half of the shape (stolen access consumed for AI, at billing scale), plus one actor's agent tools on stolen compute pushing further into the same network. They should say it does not show consumption bringing in more keys. For example: "part of the shape Amazon describes: stolen access consumed for AI, seen from the victims' side, though not more keys coming back."
2. **Wiz's failures stated as if total.**
   - Passages:
     - Answer, Question 1 bullet: "most of the sign-in attempts Wiz saw failed (it counts none that succeeded)".
     - Post hoc reading 6: "most identity attacks failed (Wiz, C209, which counts no success)".
   - Evidence: H03 line 70, "Although most of these attempts failed", implies some didn't. Line 76 describes chains that worked: open sign-ups registered and confirmed, then another company's data requested, outcome unstated. The parenthetical leads a reader to infer zero successes, and that inference feeds reading 6's "mostly failures".
   - Resolution: "most of the sign-in attempts Wiz saw failed, which implies some didn't; Wiz doesn't say what those achieved". Reading 6 should note the same.
3. **Silence presented without its label in the reader-facing lines.**
   - Passages: the In short's "and says nothing of stolen AI keys", repeated in the proposed investigation-page line.
   - Evidence: 8c labels this silence, not a negative. Check Point reports configured models and token counts but not who held or paid for the keys (P05 lines 72, 138). Neither the In short nor the proposed line carries that label, so a reader may take it to mean those operators used their own keys.
   - Resolution: add "nor where those consoles' keys came from" or similar.

No other problems found. The dependence claims (Check Point as origin of the FBI's and Equixly's relays; Microsoft restating its own figures), the E3 bullet's limit to another campaign, the counts and the furniture judgements all check against the texts.

### Readability (optional)

- E1 to E4 appear in the Answer without definitions. Give each a few words where first used ("E3, agents recording successes that didn't happen").
- "Campaign 1" means Amazon's campaign throughout, but Check Point's own text heads its certificate campaign "Campaign 1" (P05). Keep "Amazon's Campaign 1" everywhere, as the Answer mostly does.
- The status, authors and cites header lines run to hundreds of words. A one-line status above the long history would help a reader arriving from the site.

### Next step

Rest is right. No public page in this design can carry the evidence that would separate E1 from E2 or E3 for Amazon's campaign, and the record names what would reopen it.

The drafted follow-on asks a different and broader question: what incident responders and providers publish about stolen AI access feeding further attacks. It can't distinguish the explanations for ARTEX, and it says so. Its sources exist (Google's November LLMjacking report first). It is worth ranking in proposals.md with three changes to its brief:

- Code every account a fixed search returns, not only those that show feeding. As drafted, the question invites selection on the outcome.
- Split L5 into further credential hunting and further exploitation of the same network, since Google's one sentence is the latter.
- Expect, as it already says, that most accounts stop at consumption.

It would materially improve understanding of the shared-internet question, though not of ARTEX.

Disclosure: this version clears the combined disclosure check. The Answer and opening describe mechanisms only at summary level, name no exposed host and add no harmful join.

## Resolution, by the driving session

Resolved in LH055 record version 0.9, 2 December 2026, by a Claude Opus 5.5 subagent (claude-opus-5-5) for the driver of run 2026-12-02T151153Z-anthropic-research. Each changed quotation was checked against the retained text: S15 (data/intake-2026-11-18T1419Z/text/H01.txt) line 158; S17 (data/intake-2026-12-01T1416Z/text/H03.txt) lines 70 and 74; S05 (data/read-2026-12-01T1414Z/text/P05.txt) lines 72 and 138.

1. **Google as "the shape Amazon describes": taken.** The Answer's bullet heading is now "Part of the mechanism's shape, from one independent origin outside ARTEX: stolen access consumed, not the loop's return", and its text says Google shows the first half of the shape (L1 to L4) plus one actor running agentic frameworks on stolen compute "to automate further exploitation of the compromised network" (S15 line 158, quoted), and doesn't show consumption bringing in more keys or resources (L5 claimed only as further exploitation of the same network, L6 unknown, gateways serving resale), consistent with 8a. The proposed investigation-page line now says "part of the shape Amazon describes, stolen access consumed for AI, seen from the victims' side in other people's operations, though not more keys coming back"; the In short and the round 3 checkpoint's opening say the same.
2. **Wiz's failures stated as total: taken.** "(it counts none that succeeded)" in the Answer and "which counts no success" in post hoc reading 6 are replaced: most attempts failed (line 70), which implies some didn't, and Wiz describes automated sign-ups that registered and then requested another company's data without saying what any achieved. 8d now quotes that sentence. One correction to the review's citation: the sign-up sentence is at line 74 of the retained H03 text, not line 76 (line 76 is the rate-limiting sentence); the record cites line 74. Reading 6's title ("mostly failures") stands, since the change makes Wiz "most failed, some not, outcome unstated" rather than all failed, which is still mostly. The checkpoint's results line was aligned. C209 in claims.csv already said "No count of attempts or of any success" and is unchanged.
3. **Check Point's silence without its label: taken.** The In short now says Check Point "says nothing of stolen AI keys, but it doesn't say where those consoles' keys came from either, so its silence isn't evidence that they weren't stolen"; the proposed investigation-page line and the checkpoint's opening carry "nor where those consoles' keys came from".
4. **Readability: all three taken.** E1 to E4 are defined, in the words of Findings 5's table, where the Answer first uses them (its "The explanations" bullet). "Campaign 1" is written "Amazon's Campaign 1" throughout the record outside the Corrections section, whose earlier entries are kept as written; the checkpoint's one bare "Amazon's campaign" now reads "Amazon's Campaign 1". A one-line "current status" header field now sits above the long status history.
5. **Next step: taken.** The follow-on is in proposals.md's Backlog as P-0065, just before P-0064, with the three brief conditions: code every account a fixed search returns; split L5 into further credential hunting and further exploitation of the same network; expect most accounts to stop at consumption. The record's Next and the checkpoint's Choice cite P-0065.

No claim, coding or count changed. `python3 -I studies/LH055/scripts/r3_tables.py` ends "all checks passed" and its output is byte-identical to scripts/r3_tables_output.txt, so nothing was regenerated. Corrections entry for 0.9 added; 0.8 is at commit 6563b2ee. Per AGENTS.md, a fresh agent reads these resolutions once before the record is cleared.
