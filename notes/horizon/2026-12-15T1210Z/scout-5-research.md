# Scout 5, Research, run 2026-12-15T1210Z

**In short.** Read the 15 December "new" listings, first parts only: cs.NI (characters 0 to 110,379, whole page; the summariser said entries 47 to 50 were cut, a second read at offset 100,000 covered 47, 48 and 50), cs.CR (characters 0 to 200,000 of 347,731), cs.AI (characters 0 to 100,000 of 751,676, entries 1 to 44 only). cs.SE and cs.CY not read this sweep. Closes the cs.NI gap from the last sweep. Also found IMC 2026's accepted-papers page (modified 5 Oct 2026), not seen by earlier sweeps at a working URL. All figures are **reported by** abstract pages as relayed by WebFetch's small-model summariser; nothing measured or replicated. Affiliations are not shown on any abstract page opened.

Start 12:12Z, end 12:14Z by `date -u` (clock readings only at start and end; the system clock may run slowly). Tools: robots_gate.py, WebFetch, WebSearch, grep of notes/horizon and proposals.md.

## Direct publication checks

None assigned.

## Pages opened (gate "allowed", strict mode, all via WebFetch summariser)

| URL | Page date | Reported by the page |
| --- | --- | --- |
| arxiv.org/list/cs.NI/new (0 to 110,379) | 15 Dec, 50 entries | 2612.21317 FCC interconnection ban: BGP observations, traceroutes, RPKI exclusion experiment; interconnections involving covered carriers' parents and affiliates in 7.99% of BGP observations; named carriers have little presence in observed routing. 2612.19042 Starlink latency from RIPE Atlas. 2612.21308 LatentJoin (verifier-agent cache poisoning). 2612.20439 multi-agent LLM system at Amazon for network-config review rules (Amazon is an Anthropic partner). 2612.20152 AI-only conference track. 2612.06221 DREAM (client DNS record handling; 20 differences, 10 bug reports). No crawler, scanning, MCP or self-propagation entry. |
| arxiv.org/list/cs.CR/new (0 to 200,000) | 15 Dec, 154 entries (67 new), page cut | Matches listed in the abs rows below plus: 2612.19419 ToolHammer; 2612.19660 safety judges; 2612.19788 VulEvidence (reports 12 CVEs found in real codebases by a trained detector); 2612.19981 AuTHENA scoped tokens; 2612.20711 P3GPT; 2612.20927 RelPay (22 findings in seven agent payment protocols); 2612.19071 selective-rollback attacks on agent teams; 2612.20397 stealthy insiders in agent teams; 2612.20339 SBX sandbox for self-evolving agents; 2612.21683 I2R-Bench (LLM pentest systems "do not reliably beat their backbone LLMs", hallucinate success); 2612.22547 VSGuard (VS Code extensions); 2612.21103 Rust crates rebuild (10.3% reproduce byte for byte); 2612.21120 Unity dependencies (170 silently fixed flaws); 2612.22059 agent decommissioning. |
| arxiv.org/list/cs.AI/new (0 to 100,000) | 15 Dec, 206 new, 751 total | 2612.19067 CloudGym (top model 34.3% in shared live AWS vs 97.1% isolated); 2612.19345 sandbagging audit games (two models never caught); 2612.19277 restorative swarming; 2612.19057 cyber-repair raised refusals of legitimate requests. |
| arxiv.org/abs/2612.20060 | 12 Dec | GHOST: hierarchical multi-agent system directing a "stateless, distributed, and ephemeral botnet"; 100 runs, five scenarios, GPT-5.4 series models (OpenAI); 80% success privilege escalation, 65% initial access on a "vulnerable workstation"; motivation "a lack of empirical telemetry on agentic orchestration of distributed attacks". Lab setup implied, not stated. |
| arxiv.org/abs/2612.20473 | 13 Dec | Single author (Saarinen). A national post-quantum-style candidate-selection programme (119 first-round candidates published 20 Sept 2026); author reports an agentic AI workflow that "discovered, verified, and disclosed" 110 issues (47 Critical) among 191 active findings across 89 candidates in the first 7 days. Headline only; no scheme named here. |
| arxiv.org/abs/2612.22662 | 14 Dec | "Under the Streetlight": 6,098 security-venue papers vs KEV and Project Zero in-the-wild record; edge appliances 6.0-6.5% of papers, 17.2% of KEV, 2.0% of Project Zero. Choice of exploitation record reverses the apparent gap. Instrument-adjacent (KEV as one record among others). |
| arxiv.org/abs/2612.21307 | 14 Dec | Benign coding agents on an HPC system can trigger a two-stage chain escalating an external attacker to management-node root without prompt injection; "Claude Code agents triggered the chain in 67.6% of sessions on average, and Codex agents in 76.7%" (103 scenarios; applied to a production HPC). Concerns Anthropic's product and OpenAI's. |
| arxiv.org/abs/2612.22175 | 14 Dec | Guards can deny a tool call while the change persists; 2,639 public hook scripts, 422 (16.0%) with static fail-open patterns; canary appeared in 24/27 bare sessions vs 0/27 wrapped; tested Claude Code, Qwen Code, Codex CLI. Follows 2612.16477 of the last sweep. |
| conferences.sigcomm.org/imc/2026/accepted-papers/ | modified 5 Oct 2026 | Titles only (summariser's selection): "Quis mensurat ipsos mensores?: Evaluating Data Consistency of BGP Route Collectors & Brokers"; "Ollama in the Wild: A Longitudinal Measurement of Exposed Ollama LLM Endpoints at Internet Scale"; "Honey Configs: Measuring The Emerging Exploitation of Cloud IP Address Reuse"; "Investigating Next.js React2Shell Exploitation"; "Lightscope: Turning Production Machines into Telescopes and Honeypots"; "Characterizing the Ecosystem of Open-Source Uncensored Large Language Models"; "Dissecting Mellowtel: Bandwidth-as-a-Service Through Browser Extensions"; "Measuring Google AI Overviews"; "A First Look at ASPA"; "RScope: ... ROV Deployments". No title on AI crawler traffic. |

Gate answers: all arxiv.org listing and abs URLs and the two conferences.sigcomm.org URLs returned allowed (robots.txt 200). Not run for URLs only seen in search results.

## Refused or walled

None this sweep. (Last sweep's PAM, CCS and S&P walls were not retried.)

## Searches (2, standard)

1. "arXiv December 2026 AI-discovered vulnerabilities CVE credit time to patch measurement study": opened none. Not opened: CSA Labs PDFs (May and June 2026), Sonatype "AI Vulnerability Storm", Unit 42 "frontier AI vulnerability burst", TNW "ai-discovered-vulnerabilities-exploitation-vulncheck-anthropic-ledger", Help Net Security 2 July. Snippet figures (summariser's, unverified): 1,061 AI-attributed vulnerabilities, 14 (1.3%) exploited (VulnCheck); a "tuskira" study with about 6% of disclosed vulnerabilities carrying an upstream patch at snapshot. No new December arXiv measurement of model-credited CVEs surfaced.
2. "IMC 2026 accepted papers AI crawlers agents measurement": opened the IMC 2026 accepted page (above). Not opened: IMC 2025 list, dblp, IETF MAPRG agenda 123, Common Crawl blog, arXiv 2605.13706 (a May 2026 preprint on scraper user agents feeding chatbots, per the snippet).

## Novelty check

grep of notes/horizon and proposals.md for 2612.20060, 2612.20473, 2612.20784, 2612.21317, 2612.19788: no hits. 2612.22662, 2612.21307, 2612.22175 not grepped separately (new ids by date). IMC 2026 accepted URL: earlier sweeps logged a 404 at a different path (/imc/2026/accepted/).

## Five best leads

1. **Agents orchestrating a distributed attack swarm in a lab**, https://arxiv.org/abs/2612.20060 (12 Dec). Reported 100 runs with an OpenAI model family; first paper read here that states agent coordination of an ephemeral botnet as its subject, and says telemetry is lacking. Thread: containment and monitorability / self-propagation. Next: read the method for whether any propagation step exists; rest as lab capability otherwise.
2. **Benign agents triggering a privilege-escalation chain, Claude Code and Codex**, https://arxiv.org/abs/2612.21307 (14 Dec). Reported 67.6% and 76.7% of sessions in a controlled evaluation on a model of a production HPC; no prompt injection. Containment thread; concerns Anthropic's product. Next: thread note; read whether the production system was only modelled.
3. **Guard execution integrity**, https://arxiv.org/abs/2612.22175 (14 Dec). 16.0% of 2,639 public hook scripts with static fail-open patterns; the denial-but-change-persists case. Pairs with 2612.16477 (11 Dec sweep) and 2612.09551. Next: thread.
4. **IMC 2026 accepted papers**, https://conferences.sigcomm.org/imc/2026/accepted-papers/ (modified 5 Oct). Titles bearing on Lighthouse instruments (BGP route-collector consistency) and on infrastructure (exposed Ollama endpoints; cloud IP reuse exploitation; Mellowtel). Next: proposal-level note for the instruments scout (collector consistency matters to BGP readings); read abstracts when the papers appear.
5. **KEV as a single record among several**, https://arxiv.org/abs/2612.22662 (14 Dec). Whether research attention matches exploitation depends on which record is used (KEV vs Project Zero). Bears on how any study uses KEV as an outcome clock. Next: rest, cite as a caution if KEV is used.

Also noted: 2612.20473 (headline only; a lab-model-style workflow reporting model-found issues in cryptographic candidate submissions; no algorithm named here and no guidance linked).

## Significant leads left unpursued

- 2612.21317 FCC interconnection ban measured with BGP and RPKI (affiliates in 7.99% of BGP observations); collectors not named by the summariser. Infrastructure-policy, relevant to scout 4/6.
- 2612.19788 VulEvidence (12 CVEs from a trained detector), 2612.21683 I2R-Bench: model-found-flaw capability, not clocks.
- 2612.20784 replanning-induced security regression; 2612.20397 stealthy insiders; 2612.19067 CloudGym; 2612.19345 sandbagging audits.
- Snippet-only: VulnCheck's 1,061 AI-attributed and 14 exploited; Sonatype and CSA reports (secondary, unopened).

## Gaps

- cs.AI read only to entry 44 of 206 new; cs.CR to about entry 90; cs.SE and cs.CY unread; the 2611.06629 Glasswing paper was not re-read. No paper measuring whether model-found bugs reach CVE records or change fix times was found this sweep (absence means nothing).
- USENIX Security, NDSS, PAM, S&P, CCS not read. IMC abstracts not opened. Affiliations not stated on abs pages as summarised.

## Safety notes

Cryptography item kept at headline level, no algorithm named, no guidance joined. No exploit detail retained beyond headline mechanisms; 2612.20060 and 2612.21307 described at the level of the abstracts' claims. No email addresses kept. No outcome sources for the listed active studies looked up.
