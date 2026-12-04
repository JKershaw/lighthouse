# A more continuous horizon

Design record, 4 December 2026. The keeper agreed to improve the discovery methodology and prompts, rather than accumulate rules, and to prepare the combined changes for review. This records the agreed methodology design, not a finding, a commissioned study or permission to change an existing brief.

## What prompted it

The sweeps of [27 November](2026-11-27T1212Z/scout-7-wildcard.md), [1 December](2026-12-01T1211Z.md) and [4 December](2026-12-04T1211Z.md) provide a useful design case. P-0055 remained at its original priority while reports of cryptographic research and institutional responses developed. On 4 December, [scout 1](2026-12-04T1211Z/scout-1-ai-activity.md) opened the joint industry statement, [scout 2](2026-12-04T1211Z/scout-2-security.md) noticed government and vendor guidance in publication indexes, and [scout 7](2026-12-04T1211Z/scout-7-wildcard.md) recorded further responses seen in a discussion index, but did not open them and considered the topic other scouts' remit. L-0263 retained the joint statement as context. The sweep did not record a reconsideration of P-0055.

This is a gap in integration and continuity, not proof that the scouts failed to find the material or that their recorded priorities were unreasonable individually. The reports do not establish why each agent made its choices, the technical severity of the developments, or that a different process would necessarily have changed the result. Discovery can legitimately leave a subject outside the charter's core.

## Six design questions, three changes

- Continuity, attention and adaptive discovery: keep a concise working memory of developing threads in proposals.md. It is neither a new proposal lane nor a commitment to collect outcomes. Use the existing sweeps, broad standing sources and temporary question-led reading. Allow a thread to rest without creating work to close it.
- Synthesis and ownership: the driving session understands the scouts' discoveries together and considers earlier judgements, with one bounded follow-up pass where useful. Scouts' remits are starting perspectives; the session owns the combined result. Reconsider materially changed uncommissioned proposals through the existing gate. Preserve independent scientific review, fixed briefs, keeper authority and the distinction between evidence urgency and attention.
- Self-evaluation: evaluate the discovery instrument once there is experience of the revised method, rather than create a new permanent role or report.

The existing seven scouts, schedule, evidence-preservation priority, queue, research safety assessment, source-access rules and publication reviews stay in force. A discovery thread cannot grant permission to collect outcomes, extend a study, resume a held study or release a finding. Safety applies to the combination of sources and pointers as well as to each individually.

No thread is seeded by this change: the first revised sweep chooses what deserves attention from existing records and current discoveries. The cryptography example explains the design; it does not commission cryptography work or require a particular future judgement. LH065 remains separate.

## How to evaluate it

Proposed checkpoint: after four completed sweeps using the revised plan, consider a single bounded methodological evaluation through the normal proposal/gate process. No task or extra trigger is created by this note. The number of sweeps is a suggested pilot window, not a scientific sample-size claim or a new standing rule.

Before evaluating, fix a brief with a small case-selection frame, comparison, limits, criteria and resource stop. Separate the design case from evaluation cases. Include both significant and routine developments, cases correctly left alone, and cases found but not connected. The ARTEX discovery gap, PHP response, and the outage-attribution question are possible examples, not a selected sample. Avoid choosing cases solely because the old process missed them.

Use retained dated scout logs, sweeps, proposals and run/cost records to distinguish:
- first discoverable evidence (where independently dateable), first recorded discovery, recognition of material significance, connection and reassessment;
- source coverage versus interpretation, handoff or prioritisation;
- unnecessary follow-up, unsupported synthesis, neglected wider coverage and resource cost, with incomplete cost coverage labelled.

For retrospective comparisons, distinguish evidence available at the time from later knowledge, and do not equate a replay with a live sweep unless its inputs and limits are credibly reconstructed. If a comparison cannot separate the methodology from news volume, model, search results, harness or source-access differences, report the limitation. Agreement among agents is not independent confirmation. Do not treat story counts, activity, or publication volume as measures of scientific progress.

The evaluation may recommend retaining, simplifying, changing or reverting the method. It should be judged on whether Lighthouse notices material changes, keeps competing explanations alive and uses attention well, not whether it follows the example that motivated the design.

## Distillation before adoption

The keeper agreed that examples and decision history should not be loaded at every execution: remember generously, retrieve selectively, instruct sparingly. The operational plan now contains current behaviour rather than the incidents that prompted it. The proposal register contains current thread notes, not a narrative of their introduction. The programme has no added historical decision paragraph; this record is the decision history, available on demand, and the evaluation above remains a proposed checkpoint rather than a task.

Historical provenance for the source-access instructions is retained in the [earlier plan at its exact commit](https://github.com/JKershaw/lighthouse/blob/4c81094a134d1a4d59e30784373240c9c94668e9/notes/horizon/plan.md) and these underlying records:
- 20 November: [ungated fetch incident](../incidents/2026-11-20-ungated-pdf/README.md); gate every newly encountered URL immediately before fetching, record its gate result, and recheck opened URLs before integration.
- 24 November: [gate decision](2026-11-24T1213Z.md#gate); recurring strict discovery and separately authorised one-off study reads differ, and the NANOG sister-host restriction needed a check.
- 27 November: [sweep](2026-11-27T1212Z.md#outward-the-seven-scouts) settled the NANOG question; retain the current strict/no-copy permission for lists.nanog.org and do not read mailman.nanog.org. The earlier conditional instruction has served its purpose.
- The dated introduction of the feed checks and the physical-authority remit are in the earlier plan. Their current source panel and active scope remain in the live plan; the extra-read trigger and dates are authoritative in LH050's unchanged brief.

No example from this record is to be put in routine dispatch prompts. This is history, not a required read. Existing historical records and unrelated operational documents are outside this change; a broader review of routinely loaded context is separate.

## Review and rollout

This proposal changes documentation only. Review the whole diff against the current charter, gate, queue, source-access and disclosure boundaries before merging. An independent reader should look for ambiguous ownership, unintended changes to commissioning authority, excessive working memory or follow-up, and any weakening of scientific safeguards. No historical record, active study, scheduled row, trigger or executable instrument needs changing. The keeper subsequently authorised adoption on main after the distillation pass. The existing Horizon kickoff reads the revised instructions at its next eligible run. Existing historical sweep files remain historical; rollback is a new documentation change, not restoration of an old queue or deletion of newer records.
