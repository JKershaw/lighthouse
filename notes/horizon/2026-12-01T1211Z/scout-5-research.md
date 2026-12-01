# Scout 5, Research, run 2026-12-01T1211Z

**In short.** The cs.SE, cs.CY and cs.CR "new" listings for 1 December were read (first 100,000 characters of each; the cs.CR page shows 46 of 68 entries). The most useful new leads are an arXiv measurement of how sites treat declared AI agents (about one in five refuse them, set by a few intermediaries) and an MCP census of 101,363 open endpoints. No new paper on worms or self-propagating agents appeared in the parts read. Venue pages gave nothing current. Everything is **reported by** the page, read through WebFetch's summariser.

Started 12:13Z, ended about 12:17Z, 1 December 2026 (`date -u`). Tools: robots_gate.py, WebFetch, WebSearch, grep of notes/horizon and proposals.md. No direct publication checks assigned. The cs.CR RSS on export.arxiv.org was refused under the strict rule (Disallow: /), so not fetched; listing pages (gate: allowed, Allow: /list) were used instead.

## Direct publication checks

None assigned.

## Pages opened (all gated "allowed" in strict mode, WebFetch summaries, status 200 unless noted)

| URL | Read (UTC) | Page date | Reported by the page |
| --- | --- | --- | --- |
| arxiv.org/list/cs.SE/new | ~12:14 | 1 Dec | First 45 entries; none on exploitation or malware. Agent-engineering items only, e.g. 2611.40659 (Agent Package Manager), 2611.39113 (MCP repair). 102k characters unread. |
| arxiv.org/list/cs.CY/new | ~12:14 | 1 Dec | Agent-control and governance papers (2611.41026, 2611.38407, 2611.40996, 2611.39305), 2611.39777 dark compute via grid power. Last 4k characters unread. |
| arxiv.org/list/cs.CR/new | ~12:14 | 1 Dec | 46 of 68 entries seen; 2611.38549 cloaking, 2611.38652 geography and web security, 2611.38656 agents and crypto-proof flaws. 232k characters unread. |
| arxiv.org/abs/2611.38549 | ~12:15 | submitted 28 Nov | Parallax compares a declared agent with an identical browser; "about one in five sites refuses a declared AI agent"; refusals "set by a few intermediaries and stated in no published policy"; a verified fetcher passes most. Site count not in abstract. |
| arxiv.org/abs/2611.40659 | ~12:15 | 30 Nov | First empirical study of the Agent Package Manager, 126 GitHub repositories; it "primarily complements rather than replaces existing configurations." |
| arxiv.org/abs/2611.41026 | ~12:15 | 30 Nov | Hand analysis of a five-agent architecture; 10 of 31 coalitions let a termination violation through; no experiments, no claim capture has occurred. |
| arxiv.org/abs/2611.39113 | ~12:15 | 28 Nov | 221 MCP issues with verified fixes; "no significant differences in repair timing"; MCP-RepairBench. |
| arxiv.org/abs/2611.28911 | ~12:16 | 21 Nov | Sent an unauthenticated MCP handshake to 332,130 endpoints on 12 Nov 2026; 101,363 open endpoints; ads on "only 0.57%"; 226 ad-returning servers; "Only 9.3% of the ads carry an explicit sponsored label." |
| arxiv.org/abs/2605.01247 | ~12:16 | 2 May | FP-Agent: behavioural signals identify seven browsing agents where "Cloudflare detects only one". |
| ndss-symposium.org/ndss2027/accepted-papers/ | ~12:15 | none | Page served the 2017 list; no current content. |
| conferences.sigcomm.org/imc/2026/ | ~12:15 | none | IMC 2026 held 12 to 16 Oct; accepted list linked but titles not shown. |
| pam2027.github.io/ ; usenix.org/conference/usenixsecurity27/cycle2-accepted-papers | ~12:16 | n/a | Both HTTP 404 (guessed URLs). |

## Searches (2, standard)

1. "arXiv November 2026 AI agents self-propagating worm measurement internet agent traffic crawlers": results all earlier papers (2603.15727, 2605.02812, 2605.06760, 2606.03811, 2609.35576 already seen or old); only 2605.01247 opened. 2605.02812, 2609.35576 and 2603.15727 not opened.
2. "arXiv 2611 exposed MCP servers internet-wide scan agent infrastructure measurement": 2611.28911 opened; 2608.00150 (Exposed by Design, July 2026 runs: 640 production MCP servers confirmed, "91.8%" lacking OAuth per snippet), 2611.36552 (SCAN-MCP, 10,121 servers) and 2607.11086 not opened.

## Novelty check

grep of notes/horizon/ and proposals.md: new, not previously seen: 2611.38549, 2611.40659, 2611.41026, 2611.39113, 2611.28911, 2611.36552, 2608.00150, 2605.01247. Already seen: 2605.06760, 2606.03811. I did not check each against L-0001 to L-0229 by text beyond that grep (the grep covered proposals.md).

## Five best leads

1. **Agent-Targeted Cloaking on the Web**, https://arxiv.org/abs/2611.38549 (28 Nov). Reported measure that about one in five sites refuses declared AI agents, via a few intermediaries, bears on how the web is rationing agent access, the load side of the charter's question. Touches ai-cost-and-spread, LH044 and the robots work (rules-for-robots). Not time-sensitive (preprint stays); check for the site count and data release.
2. **Ads for Agents: Measuring Ad-Serving MCP Servers**, https://arxiv.org/abs/2611.28911 (21 Nov). A census of 332,130 endpoints on 12 Nov gives a dated count of open MCP endpoints (101,363) and a monetisation layer growing on agent infrastructure. Touches exposed AI infrastructure; candidate instrument comparison. Mildly time-sensitive: the census is a single dated snapshot, a repeat would need to be soon to give a series.
3. **Exposed by Design**, https://arxiv.org/abs/2608.00150 (July runs; snippet figures only, unopened). Companion to 2 on exposed MCP servers and missing authentication. Touches the same investigation; backlog, not time-sensitive.
4. **Early Adoption, Use, and Maintenance of the Agent Package Manager**, https://arxiv.org/abs/2611.40659 (30 Nov). First look at a dependency manager for agent resources across 126 repositories, a new supply-chain surface. Touches software-updates and supply-chain scout leads. Not time-sensitive.
5. **Compute-Sovereignty Capture**, https://arxiv.org/abs/2611.41026 (30 Nov). A hand-analysed threat model (10 of 31 coalitions defeat a stop) with explicit no-deployment claim; context for the defensive-side desk studies (LH061, LH062), not evidence. Not time-sensitive.

## Gaps

cs.CR entries 47 to 68 and the rest of its text, cs.SE past entry 45, cs.CY last 4k characters, cs.NI and cs.AI listings not reached. Venue pages: NDSS 2027, USENIX Security 2027, PAM 2027 and IMC 2026 accepted lists not usefully read (wrong or stale pages; no search for correct URLs). Abstract pages only; no PDFs, so no sample sizes beyond what abstracts state. No SIGCOMM/CoNEXT or WWW venue check.
