# LH068 sources

**In short.** What this study reads and what was read before its brief. Nothing outside Lighthouse's own repository was read for this brief; the sources below are read only by the polls under [brief.md](brief.md), through scripts/lh_fetch.py's robots gate.

| id | source | URL | read before the brief |
|---|---|---|---|
| S26 | OSV's npm export of malicious-package records (`MAL-`), sourced from OpenSSF malicious-packages (sources.md S26, and the OpenSSF entry beside it) | https://osv-vulnerabilities.storage.googleapis.com/npm/all.zip | No. Its robots.txt answered 404 (no rules) to the gate's robots read of 8 December 2026 (notes/horizon/2026-12-08T1210Z.md#gate). |
| npm | npm registry packuments, one per package with a qualifying record | https://registry.npmjs.org/<package> | No. Its robots.txt answered 200 and allowed these paths to the same robots read. |

Read before the brief, all inside the repository: LH041's brief, record 1.1 (opening, Answer, Findings, Limits, Next), collect.py, waves.py, tabulate.py's reading rule and review/groupings_b_unknown.py; the horizon gate of 8 December 2026 and P-0073 in proposals.md; lead L-0278's line in proposals.md (StepSecurity's post itself not read).
