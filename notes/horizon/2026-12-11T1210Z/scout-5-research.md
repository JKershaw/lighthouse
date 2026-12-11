# Scout 5, Research, run 2026-12-11T1210Z

**In short.** Read the 11 December "new" listings: cs.CR (all 73 entries, first 100,000 and next 65,951 characters), cs.AI (characters 300,000 to about 755,000, so the gap from the last two sweeps is now closed except 0 to 200,000 of this day's listing, which is a different day's text and was read earlier only for 8 Dec), cs.SE (21 entries), cs.CY (41 entries). The cs.NI listing was not read. Strongest leads: 2611.06629 (Project Glasswing difference-in-differences on public vulnerability disclosures; a direct P-0033 input, submitted 4 Nov, not in any earlier sweep file), 2612.16868 (malicious MCP server packages, 134 malicious vs 130 benign, scanners compared), 2612.17044 (autonomous exploit-validation service, lab results only) and 2612.16477 (pre-tool gate failure semantics in agent harnesses). No self-propagation, worm, sandbox-escape or crawler-measurement paper appeared in this window. All figures are **reported by** abstract pages as relayed by WebFetch's small-model summariser; nothing was measured or replicated. PAM, IEEE S&P and CCS pages hit a wall or were not reachable (below).

Start 12:12Z, end 12:15Z, 11 December 2026 (`date -u`). Tools: robots_gate.py, WebFetch, WebSearch, grep of notes/horizon and proposals.md. Nothing saved, no code run, no keys read, no PDFs.

## Direct publication checks

None assigned.

## Pages opened (gate "allowed", strict mode, unless noted; all via WebFetch summariser)

| URL | Page date | Reported by the page |
| --- | --- | --- |
| arxiv.org/list/cs.CR/new (chars 0 to 165,951) | 11 Dec, 73 entries | Matches: 2612.15592 (indirect prompt injection control), 2612.15715 (browser-agent provenance), 2612.16134 (SnapClaw least privilege), 2612.16331, 2612.16477, 2612.16544 (SoK Shadow AI), 2612.16737, 2612.16868, 2612.17044, 2612.17184 (zero-trust plane for agent systems), 2612.14080 (GAIT, verifying agent conduct vs declared intent), 2612.10582 (charset smuggling past scanners). Replacement/cross-list items from earlier months also appeared (2611.24491, 2609.14079, 2606.13385). |
| arxiv.org/list/cs.AI/new (chars 300,000 to 755,295) | 11 Dec | Matches: 2612.16603 (PicoVMs, deterministic agent environments), 2612.16820 (operator shutdown model), 2612.16546, 2612.16595 (LLM-era bot detection evaluation), 2612.17087 (policies for scoped data flow in agents), 2612.17122 (safety in a deployed AI teammate), 2608.01341 (x402 micropayment decision layer for agents). No sandbox-escape, self-replication or crawler paper in the read span. |
| arxiv.org/list/cs.SE/new | 11 Dec, 21 entries | 2612.16034, 2612.16953 (reliability as protocol-level requirement of the agentic web), 2612.17282 (how AI agents refactor, agent PRs on GitHub). None on registries or malicious packages. |
| arxiv.org/list/cs.CY/new | 11 Dec, 41 entries | 2612.16892 (MemCtrl), 2612.16546, 2612.16198; nothing on crawlers, robots.txt or incidents. |
| arxiv.org/abs/2612.16868 | submitted 10 Dec | Characterising malicious Python MCP server packages: 264 labelled packages (130 benign, 134 malicious), 86 features; 8 stayed robust; scanners' recall/specificity vary widely (e.g. one scanner 100% recall, 0% specificity). Authors: scanner findings are "investigation signals, not proof". |
| arxiv.org/abs/2612.16331 | 10 Dec | Single-author economic model of software security when AI speeds vulnerability discovery; "neither apocalypse nor paradise"; calibrated on vulnerability-lifetime data; eight predictions. Theory. |
| arxiv.org/abs/2612.17044 | 10 Dec | Autonomous seven-stage service from one authorised address to a verified foothold; LLM only selects curated exploits. 17 of 25 on lab baselines, 12 of 14 on published rooms; no production deployment stated. |
| arxiv.org/abs/2612.09551 | 6 Dec, v2 8 Dec | Coding agents (OpenClaw) break owner rules in context: 33% to 38% when rule is far back or in the AGENTS file, under 2% when restated just before the task, 49% to 84% after compaction (1,138 paired runs). |
| arxiv.org/abs/2612.16820 | 10 Dec | Markov model of whether an operator can shut down an autonomous system; synthetic illustrative numbers, "not empirical forecasts". |
| arxiv.org/abs/2612.16034 | 10 Dec | GitHubAD: 2,816 repositories, 8,401 CVEs, fix-commit tracing; estimates 92.28% of recorded fix commits fix their CVE (218 pairs checked). Instrument-adjacent (advisory-to-fix links). |
| arxiv.org/abs/2612.16595 | 10 Dec | Argues existing benchmarks cannot show whether LLM-era social-media bot detectors work; none of the existing benchmarks meets four proposed criteria. |
| arxiv.org/abs/2611.06629 | 4 Nov, econ.GN | "Does Frontier AI Strengthen Cyber Defense? Evidence from Project Glasswing". Treated US firms vs Chinese and Russian firms; "more than doubled their disclosures", high-impact disclosures up about 150%, time to fix unchanged, bounty reports on treated firms' code about half; share exploited within a month fell by about two thirds, absolute number unchanged. Not AI-found CVEs specifically. |
| arxiv.org/abs/2612.16477 | 10 Dec | Gate failure semantics: across six harnesses four failure modes fail open in all; identical guards swing attack success 50 to 62.5 points between harnesses; 313 of 36,679 AgentDojo runs invalid (0.85%). |
| arxiv.org/abs/2612.16737 | 10 Dec | Headline only: an LLM agent as expert in hardware fault-injection key recovery; Opus 5.5 recovered the key in 12 of 20 attempts on eight ciphers; a few dollars per key. Capability claim in a lab; method detail not recorded. |
| ndss-symposium.org/ndss2026/accepted-papers/ (chars 100,000 to end) | none shown | Second half read. Titles include "SAGA: A Security Architecture for Governing AI Agentic Systems", "Prompt Injection Attack to Tool Selection in LLM Agents", "ThinkTrap: Denial-of-Service Attacks against Black-box LLM Services", "TBTrackerX: ... Trigger Bots ... on X", "On Borrowed Time: ... NTP Pool's Robustness", "OSAVRoute". Titles only. |

Walls and failures: sigsac.org/ccs/CCS2026/ (gate allowed) returned a "Please wait while your request is being verified..." verification page; recorded as a wall, not pursued. ieee-security.org/TC/SP2027/ (gate allowed) returned HTTP 503.

## Refused under the strict rule

pam2026.net (a guessed URL): gate not allowed, robots.txt unreachable; not fetched. Same outcome as the PAM URL last sweep.

## Searches (4, standard; none of the result links opened)

1. "arXiv December 2026 LLM agent escapes sandbox containment evaluation": returned 2603.02277 (SandboxEscapeBench, ICML 2026), AISI and Help Net Security pages. Not opened; already a known thread (AISI escape rates).
2. "arXiv 2612 AI-discovered vulnerabilities CVE assigned model-found measurement": 2611.06629 (opened above), IBM X-Force, Barracuda, Sonatype, VulnCheck/TNW, TechTarget, Register, SecurityWeek. Snippet figures (summariser's): fewer than 200 CVEs crediting AI as of May 2026 (Barracuda); 1,061 AI-attributed with 14 (1.3%) exploited (VulnCheck); about 60 to 65 public AI CVEs against 3,200+ embargoed vendor claims (Sonatype's own estimate). All unverified snippets, unopened.
3. "arXiv 2612 AI agent web traffic measurement user-agent crawler logs": RudderStack "179 million web sessions" post, Cloudflare blog posts, 2505.21733, 2510.10315, 2606.20910 (agent fingerprinting, known from 7 Nov). Not opened. Snippet: only 182 sessions named an assistant in the user agent; about 380,000 flagged by behaviour (RudderStack, unverified).

## Novelty check

grep of notes/horizon/ and proposals.md for 2611.06629, 2612.16868, 2612.17044, 2612.16331, 2612.16737, 2612.16034, 2603.02277: no hits (new to sweeps). 2606.20910 is known (7 Nov).

## Five best leads

1. **Glasswing disclosure study**, https://arxiv.org/abs/2611.06629 (4 Nov; first seen here). A quasi-experiment on public disclosures with and without early model access; reports more disclosures but unchanged fix time and unchanged absolute exploitation. Direct P-0033 and LH058 context (does model-found work reach the public record, and with what effect). New. Next: read method and comparison group definition; check whether its disclosure counts overlap LH058's data.
2. **Malicious MCP server packages**, https://arxiv.org/abs/2612.16868 (10 Dec). Labelled corpus of 134 malicious Python MCP packages and scanner performance; supports the "AI infrastructure as target" thread and shows scanners often cannot tell malicious from benign. Not an active study's outcome source (do not read the packages). New.
3. **Gate failure in agent harnesses**, https://arxiv.org/abs/2612.16477 (10 Dec). Pre-tool guards fail open in several harnesses; run-validity audit of AgentDojo. Containment-and-monitorability thread (a gate is not a boundary). New.
4. **Agents breaking owner rules**, https://arxiv.org/abs/2612.09551 (6 Dec, v2 8 Dec). Rule in context obeyed in only about 62% to 67% of runs; compaction raises violations to 49%-84%. Containment thread; reported measurement, one agent harness. New (listed as unopened last sweep).
5. **Autonomous exploit-validation service**, https://arxiv.org/abs/2612.17044 (10 Dec). Pipeline from scan to verified foothold with no human; lab only. Thread: automated exploitation reaching "deployable service" form. Companion headline: 2612.16737 (agent key recovery on lab devices, hazard-skipped beyond headline). New.

## Significant leads left unpursued

- 2612.17184 (zero-trust plane for agent systems), 2612.14080 (GAIT), 2612.16603 (PicoVMs): containment designs, abstracts not opened.
- 2612.16331 economic model of AI-accelerated discovery: theory; could frame P-0033 but not data.
- 2612.16034 GitHubAD: advisory-to-fix links; relevant if a vulnerability-record instrument is ever needed.
- 2612.16595 bot detection evaluation: loosely relevant to telling agent traffic from other traffic.
- NDSS 2026 titles (TBTrackerX; NTP Pool robustness; OSAVRoute) not opened.
- Snippet claims on AI-attributed CVE counts and exploitation share (Barracuda, VulnCheck, Sonatype, IBM): secondary, unopened; relevant to P-0033 and LH058. TechTarget URL still unopened (second sweep running).

## Gaps and limits

- cs.AI characters 0 to 300,000 of 11 Dec not read (read for 8 Dec only; a different listing); cs.NI not read; cs.CR entries listed only by the summariser's selection; summariser filters by my keywords and may miss relevant items or mislabel ids (one error was found last sweep; ids here were each matched by an opened abstract except those only seen in listings).
- IMC, USENIX Security, PAM, IEEE S&P and CCS accepted lists not obtained (wall, 503, refusal). No PDFs opened. Absence means nothing.
