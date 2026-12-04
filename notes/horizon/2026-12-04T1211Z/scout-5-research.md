# Scout 5, Research, run 2026-12-04T1211Z

**In short.** This time the cs.NI listing (all 15 entries) and a first part of cs.AI, cs.CR, cs.SE and cs.CY "new" listings for 4 December were read, so the cs.NI and cs.AI gap of last sweep is partly closed (cs.AI only about 200,000 of 755,028 characters). The best lead is a pair of arXiv papers (2612.02670, 2612.05157) comparing how fast AI crawlers fetch and refetch pages with Googlebot, from Prerender customer logs. No new paper on worms or self-propagating agents appeared in the parts read. Everything is **reported by** the page, read through WebFetch's summariser, and nothing was measured.

Started 12:12Z, ended about 12:14Z, 4 December 2026 (`date -u`). Tools: robots_gate.py, WebFetch, WebSearch, grep of notes/horizon and proposals.md. The export RSS was not tried (refused under the strict rule last time); listing pages used.

## Direct publication checks

None assigned.

## Pages opened (all gated "allowed" in strict mode, rule "Allow: /list" or arXiv abs allowed; WebFetch summaries, status 200)

| URL | Read (UTC) | Page date | Reported by the page |
| --- | --- | --- | --- |
| arxiv.org/list/cs.NI/new | ~12:13 | 4 Dec | 15 entries, all seen. Two on AI crawlers (below); 2612.05843-range items on DNS client testing and a TLS scanner measurement; rest 6G, eBPF, GPU scheduling. |
| arxiv.org/list/cs.AI/new | ~12:13 | 4 Dec | 419 entries; characters 0 to 200,000 seen (about the first 88). Agent benchmarks (2612.04464 ORGWorld, 2612.04538 BankGateBench), 2612.04866 small agents flag a corrupted result yet act on it, 2612.04545 "Intelligence as a Resource" (AI risk framing), 2612.04590 auditing shared and cached MCP work. Nothing on propagation or exploitation. 555,028 characters unread. |
| arxiv.org/list/cs.CR/new | ~12:13 | 4 Dec | 88 entries; characters 0 to 200,000 seen of 203,104. 2612.04546 Hyenas (repository-wide vulnerability discovery with coordinated agents), 2612.04826 OverReach (permitted MCP tool calls reaching beyond the grant), 2612.05686 (MCP-to-IoT authorization flaws, 1,616 candidate repositories), 2612.04649 (injection across multi-agent pipelines, not a worm), 2611.27920 (an LLM implants backdoors into models; a replacement). Last 3,104 characters unread. |
| arxiv.org/list/cs.SE/new | ~12:13 | 4 Dec | 63 entries; first 45 seen. 2612.04419 (Dependabot PRs and later automation), 2612.06042 (VEX claims' verifiability), 2612.06202 (coding agents across 350 repositories at Microsoft), 2612.05271 (review agents and vulnerable PRs). Entries 46 to 63 unread. |
| arxiv.org/list/cs.CY/new | ~12:13 | 4 Dec | 33 entries, all seen. 2612.04738 (468 paired runs on coding agents), 2612.06139 (real incidents plus controlled experiments with agents), 2612.06041 (algorithmic amplification on X before European elections). Nothing on compute costs or autonomous weapons. |
| arxiv.org/abs/2612.05157 | ~12:13 | submitted 3 Dec | "How soon AI crawlers fetch new pages: a paired comparison with Googlebot" (d'Hondt and Walsh). Crawl logs from 2,677 Prerender accounts, Feb 2025 to Sep 2026. "Within 30 days AI search crawlers reached 28% to 47% of new pages on the median site, training crawlers 31% to 65%, Googlebot 80% to 97%"; ChatGPT-User 22%. Crawlers reached established pages as often as new ones. |
| arxiv.org/abs/2612.02670 | ~12:13 | v1 1 Dec, v2 3 Dec | "Refetch times of AI crawlers: a paired comparison with Googlebot". Ten crawlers, eight AI. Googlebot median refetch 13 days; OpenAI search 28, Perplexity over 90; training crawlers Meta 6, Anthropic 46, OpenAI 66 days; user fetchers 10 (OpenAI). Sample sizes not on the abstract page. |

Gate for abs pages: allowed (not individually saved; same arXiv robots.txt, sha256 eda2bc85...).

## Searches (2, standard)

1. "arXiv December 2026 LLM agents autonomously exploit vulnerabilities measurement self-propagating agents": results all earlier work (2603.15727 ClawWorm, 2606.03811 adaptive AI worms, 2404.08144, 2604.22427); none dated December. None opened.
2. "arXiv 2612 AI agent traffic share web measurement bot traffic LLM crawlers": 2606.30119 and 2609.11152 (both already in the 7 November scout 5 log), Cloudflare and HUMAN/Thales figures via Fortune, DeepLearning.AI (secondary; not opened). Relevant to P-0054 but nothing new.

## Novelty check

grep of notes/horizon/ and proposals.md: new, not previously seen: 2612.02670, 2612.05157, 2612.04546, 2612.04826, 2612.04590, 2612.04419, 2612.06042, 2612.05686, 2612.04545, 2612.04738, 2612.06139. Seen before: 2606.30119, 2609.11152 (7 Nov). The word Googlebot appears once in notes/horizon (6 Nov-10 Nov policy log), not this paper pair.

## Five best leads

1. **Refetch times of AI crawlers**, https://arxiv.org/abs/2612.02670 (v2 3 Dec), and companion **How soon AI crawlers fetch new pages**, https://arxiv.org/abs/2612.05157 (3 Dec). Reported paired comparisons with Googlebot on Prerender customer sites: AI crawlers fetch a smaller share of each site and revisit slowly. This is an outside measure of load on shared infrastructure by AI fetchers, a different instrument from our own request logs. Touches ai-cost-and-spread, LH044, P-0054 and the robots paper. Not time-sensitive; check sample sizes and data release in the PDFs.
2. **OverReach**, https://arxiv.org/abs/2612.04826 (4 Dec, cs.CR). Reported measure of permitted MCP tool calls reaching beyond a grant across four backends. Context for what agents can do once connected; touches LH042 and the defensive-side studies only loosely. Backlog.
3. **Hyenas**, https://arxiv.org/abs/2612.04546 (4 Dec). Reported coordinated LLM agents finding vulnerabilities across whole repositories. Capability evidence for model-found flaws; touches the model-found-bugs investigation (LH059 context). Details of method not read; read only abstract if opened.
4. **Not Affected, Says Who?**, https://arxiv.org/abs/2612.06042 (4 Dec, cs.SE and cs.CR). Reported empirical study of how verifiable vendors' VEX "not affected" claims are. Bears on how advisory statements are read, close to php-advisory-gate and the vendor-statements study (LH037). Not time-sensitive.
5. **The Second Life of a Human Decision**, https://arxiv.org/abs/2612.04419 (4 Dec). Reported study of Dependabot dependency-update PRs and how human choices feed automation. Touches software-updates uptake work. Not time-sensitive.

Nothing urgent: all five are preprints that stay up.

## Gaps

cs.AI past about entry 88 of 419 (555,028 characters unread), cs.SE entries 46 to 63, last 3,104 characters of cs.CR, cs.CR cross-lists and replacements only partly seen. No PDFs opened, so no sample sizes beyond abstracts (the crawler pair's data release unchecked). No venue pages (NDSS, USENIX Security, IMC, PAM) checked this sweep; no search for correct accepted-paper URLs. The 2612.05157 listing page showed "2612.05843" among cs.NI exclusions described as DNS testing; titles of those excluded entries were not read. Only two searches made.
