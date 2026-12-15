title: The reader-and-inference review
kind: working instructions
version: 0.3
date: 2026-09-29
authors: the driving session of 29 September 2026 (Opus 5.5), at the keeper's request

## What it is

A second review before release, after the evidence review of AGENTS.md step 4, which it does not replace. The evidence review asks whether the figures and the reproducibility hold. This one asks: **could these measurements be correct while the piece's explanation is wrong?** The reviewer reads the public pieces first, as an ordinary reader would, writes down what that reader would come away believing, and only then reads the study to compare.

## How to dispatch it

- Dispatch it after the evidence review's fixes are in, on the text as it would be released.
- Give the reviewer the two task texts below, the repository path and the paths they name, and nothing else: not the working conversation, the conclusion the round hopes for, the evidence review's verdict or note, or any list of problems already known. Tell it not to read keys from the environment and to keep searches out of harbour/.session/.
- **Stage 1 paths**: the full piece, its short form, and the opening and the "Findings" section of README.md (the front page). **Stage 2 paths**: the study's directory (record, brief, amendments, sources, data, scripts), the investigation page, the relevant checkpoint in programme.md's Next, and the next study's brief or, if it has none, its issue.
- The stages run in order. Where the harness can continue an agent (in Claude Code, SendMessage to the same agent), send stage 2 only after stage 1 has written its assessment and returned. Otherwise give both in one prompt and require that the stage 1 assessment be written to the note before any other file is opened. These reading instructions are not an isolation boundary. The driving session checks the reviewer's transcript for files opened during stage 1, records inherited context and any material deviation, and says in the note what it could verify.
- A fresh agent is not an independent one: it runs on the same family of models and reads the same record. Its agreement is a review contribution, not independent confirmation, and no page says otherwise.

## Stage 1, the task text

> You are a reviewer for Lighthouse, an observatory kept largely by AI agents, which publishes what it finds in public records. This review has two stages; this is the first. Read only these files: [the full piece], [its short form], and the opening and the "Findings" section of README.md (the front page). Do not open the study record, its brief or data, programme.md, the investigation page, any note in notes/, releases.md or the git history, and do not follow links out of these files. If the material raises a disclosure concern under the research safety assessment, stop and return only a generic disposition if safe. Otherwise create [notes/R-nnnn.md] with a heading "What a reader would believe, written before reading the record", and under it, in no more than about 250 words: the principal finding as a careful ordinary reader would say it back; what appears to have been observed, what appears to have been explained, and what appears to have caused what; and the limits a reader would notice. Write what the pieces lead a reader to believe, not what you suspect the study says. Then stop and return the note's path; the second stage will follow.

## Stage 2, the task text

> Now read the study behind these pieces: [the study's directory], the investigation page, the relevant checkpoint in programme.md's Next, and [the next study's brief or issue]. Do not read other notes in notes/, releases.md or commit messages; they carry other reviewers' verdicts. Apply the combined disclosure check below. If it raises a concern, stop and return only a generic disposition if safe. Leave quotations, reconstruction details, calculation outputs and pointers out of the note in that case. The central question is: could these measurements be correct while the pieces' explanation is wrong? Compare what the reader would believe with what the evidence supports. Where they apply, and only if they matter, consider: a proxy treated as the thing of interest; a share read as a rate or a speed; aggregate counts read as people, machines or linked events; an assumption stated in the study that disappears in the summaries; compatibility, association or a modelled estimate presented as a demonstrated cause; a method fixed in advance that faithfully answers a different question from the one the piece appears to answer; a short form or headline implying something the full record contradicts. These are prompts for judgement, not categories to fill. You may challenge the brief itself, and you may conclude that there is no material problem. Then assess the next research decision: can the evidence it proposes distinguish the explanations in play, is that evidence available and when, and would another step materially improve understanding? Continuing, adjusting, waiting and changing direction are all valid answers. Add to the note, briefly, under these headings: **What the round establishes**; **Material claim problems**, each with the exact passage (file and quotation), the evidence (file and figure) and a proposed resolution, where a problem is material if a reader would come away believing something the evidence does not support, and "none" is a valid answer; **Readability**, at most three optional suggestions; **Next step**, a recommendation with its reasons. Keep any calculation you make as code and output under the study's review/ directory. Edit no file but the note.

## Combined disclosure

At the existing pre-release review, check the actual disclosure bundle as described in the [research safety assessment](../schedule/research-safety.md). After stage 1 is recorded, include the rendered figures and captions, linked records and studies, and changed digests, metadata and summaries. Consider what a reader could infer from the combination, including selective omissions. Record only whether the version clears this check or needs a scope review. On a concern, stop and flag the hold without quoting the passage, providing a reconstruction or naming the missing detail. Recheck the combined disclosure on the version that will ship if a fix changes it.

## After the review

Resolve every material claim problem before release, or write in the note why the evidence supports disagreeing, in a section of the note headed "Resolution, by the driving session". Readability suggestions are optional. After revising, give a fresh agent on the same model the note, the diff of the changed passages and the retained files they cite, for one recheck of the claims they affect; include the same disclosure stop in the recheck prompt. Do not continue the stage 2 agent, which re-reads its whole context on every call, do not restart the review and do not start a second round of it. The recheck is one reading, not a chain: its own changes are listed in its note and not sent to another reader. It is not polish: it is the first reader of what the resolution writes. Whatever stays disagreed is written in the note and in the close-out. The next-step recommendation is weighed at the checkpoint in programme.md's Next, with the reasons for following it or not.

## Log

The driving session records each review round in [reader-review-history.md](reader-review-history.md) using the existing log format; do not move that log back into these instructions. Do not include that history in review dispatches.

## Known-answer replay, 29 September 2026 (studies/LH016)

See the [retained replay account](reader-review-history.md) when evaluating the method.
