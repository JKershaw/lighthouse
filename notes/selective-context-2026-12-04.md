# Selective working context

Design and author review, 4 December 2026. The keeper agreed to a broader pass following the Horizon distillation. The aim is to reduce irrelevant influences and repeated reading, without reducing required evidence or changing Lighthouse's scientific method.

## Findings and changes

The shared instructions previously included a maintained summary of individual studies, their results and closures (2,155 words including the heading and consistency instructions). This duplicated the schedule, investigation pages, programme and study records. It was potentially inherited by unrelated subagents, including reviewers. The replacement is a stable navigation section, not another maintained status file. The runner and Editor no longer maintain the duplicate digest; they still maintain the authoritative public accounts.

Shared safety, evidence, commissioning, review and completion responsibilities remain in AGENTS.md and the runner. Writing, brief and record instructions move to notes/writing.md, with task-specific headings; Claude Code execution instructions move to notes/claude-code.md and are explicitly loaded by that driver. The prior review log and known-answer replay move intact to notes/reader-review-history.md. The two-stage reviewer dispatch, disclosure assessment and recheck remain in notes/reader-review.md. Its driver appends the log to the new location, not the dispatch prompt.

The large programme and proposal register remain intact. Their history is research material, not disposable text; existing IDs, site consumers and historical references must keep working. The instructions now select relevant headings, task IDs and current decisions before retrieving the relevant sections. Horizon still has to re-rank the current backlog and Editor still reads all intervening handovers. Selectivity cannot exclude required evidence, counterevidence or the combined disclosure bundle.

The [original manual](https://github.com/JKershaw/lighthouse/blob/64913ad706272fe2f54076bc02dfa660dbd73db0/AGENTS.md) and [original runner](https://github.com/JKershaw/lighthouse/blob/64913ad706272fe2f54076bc02dfa660dbd73db0/schedule/runner.md) retain the exact historical text, including the former status digest, examples and decision provenance. Existing dated research records are not edited.

## Checks and limitations

- Author read the before/after operating instructions, checked the existing site references to AGENTS.md, and retained its title, core headings and consistency rule. The original study status paragraphs are recoverable from the pinned commit above. The physical-authority pilot's resource and end-date terms remain in its commissioning record/brief; ARTEX's closure boundary remains in its commissioning record. Neither is renewed by this change.
- The review log and replay text were compared byte for byte after relocation. The new reading boundaries do not establish enforced isolation. Record injected project instructions and other deviations when material; existing fixed protocols govern whether to stop or continue.
- LH065 is a particular example: its frozen brief records AGENTS.md as an inherited context in its Anthropic arm. No brief, prompt, response, outcome or queue row is changed. Do not silently treat a future run under this altered context as a matched replication. Follow the fixed brief and record any material difference in context before any authorised new collection.
- No executable instruments, dependencies, queue rows, trigger cadence, scientific record, source table or safety assessment are changed. Historical citations continue to refer to their historical versions. Review code or checks may need to flag stale links if any are found; no independent reviewer or local test harness was available to the author.
- The word counts describe files, not actual context windows, token consumption or cost. AGENTS.md was 6,005 words and the proposed version is 2,145; reader-review.md was 4,730 and is 1,237, with history available separately. Additional task-specific instructions still have to be read when needed. Runtime behaviour and effects on judgement have not been measured.

## Next

Review the proposed diff for missing authoritative constraints, incorrect role handovers, accidental loss of evidence or over-optimistic assumptions about harness context. If adopted, inspect actual context use and handovers in a small sample of ordinary sessions, rather than asserting a saving from file size. A further structural split of programme.md or proposals.md should be justified by actual retrieval difficulties, and preserve the public site's consumers and scientific records. This note is rationale for a change, not a standing instruction or a new scheduled task.
