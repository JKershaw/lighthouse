# LH068 brief: fresh check before commit, 8 December 2026

**In short.** A fresh agent checked LH068's brief and collector against the horizon gate's twelve conditions for P-0073 and against LH041's record, before anything was committed or read. It found seven things to fix and several smaller holes; all were folded into protocol 0.1 before its commit. Nothing was fetched.

- **Checker:** a subagent on Claude Opus 5.5 in Claude Code, dispatched by the Research run 2026-12-08T151000Z-anthropic-research; it wrote none of the brief. Read-only; no network request. Cost: in the run's subagent line of schedule/costs.csv.
- **Read:** the gate (notes/horizon/2026-12-08T1210Z.md#gate), the brief and collect.py as drafted, LH041's brief, record 1.1 (post hoc view, clusters that began together, b′), groupings_b_unknown.py, tabulate.py's reading rule, notes/writing.md and schedule/research-safety.md, the new queue rows.

## Found, and what changed

1. The brief said no LH041 wave could qualify; OSV can publish late records for old waves. Reworded, and a rule added: a triggered wave whose registry times mostly predate its anchor is a late-recorded earlier wave, analysed but not counted toward the two-wave stop.
2. The brief misstated LH041: its two post hoc choices were only applied together, and they changed membership and gave Miasma its reading; the 60-second figures are the post hoc view's (13 and 1 in the brief's view). Corrected.
3. The 60-second "fit" rule could not discriminate (4 of LH041's 6 multi-group waves had none). Now reported with no verdict, beside LH041's distribution; LH041's own hedged reading is quoted.
4. npm's trusted publishing may record a shared identity as `_npmUser`, which would fake a span. The collector now keeps a `trustedPublisher` boolean; such versions are left out of span detection, and the tabulator row reads npm's documentation once to confirm. Not checked at the brief (no network).
5. Cross-poll linkage was undefined and underpowered. "Unlinked class" is defined; the class count is called an upper bound; (b) is said likely to be inconclusive or weak.
6. Shared numbering of maintainer and publisher codes, with scoped package names, could resolve codes to accounts. Publishers now have their own numbering; "publisher is a current maintainer" is a boolean computed in memory; the brief says plainly the codes are not anonymisation.
7. The budget did not add up ($5 a week over 16 weeks exceeds $60). Restated as about $3.50 a week, the $60 ceiling governing.

Smaller holes fixed: `\bworm` matched "wormhole" (now `\bworm(s|able|like)?\b`); the anchor is defined exactly; late-March truncation and the post hoc view's in-window registry time stated; choice 1's window called an adaptation; the identification reading said plainly to be untestable here; LH041's figures in "why 10 and 72 hours" corrected; the collector now fetches through lh_fetch's gated urlopen with redirect checks, accepts only string names, deletes the export in a finally block, stops packument reads at the first wall, and keeps one row per (record, package). The record deadline is read as 21 days from the second wave's membership close; the closure row notes it moves with an early stop.

**Safety (checker's finding):** collect.py never writes, prints or logs a username, address, hash, the salt, record text or a packument body; the export is held outside the repository and deleted. The offline synthetic test was rerun after the changes and found no name, address or trusted-publisher detail in any retained file.

A second agent's agreement is a review contribution, not independent confirmation.
