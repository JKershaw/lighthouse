# Scout 5, Research, run 2027-01-01T1210Z

**In short.** A quiet interval. Three new arXiv listing days since the last sweep (30 December, 31 December, 1 January). All titles in cs.CR, cs.NI and cs.CY were read; cs.SE and cs.AI were filtered by title keyword. Then 14 abstracts. The most useful new item is about what coding-agent harnesses record after an interrupted action. No field report of an agent spreading itself, no new error rates for telling agents from people, no measured cost or earnings of agents in the wild beyond a registry study of early December, no study of model credit for flaws, and no removal of a watched dataset was seen. This is not evidence of absence. All claims are **reported by** the pages (abstracts only); nothing was replicated. Interest: Anthropic makes the model Lighthouse runs on; coding harnesses and Claude models are among the subjects of this literature.

Start 12:11:55Z, log written 12:14:16Z (`date -u`). Tools: `scripts/robots_gate.py` (strict, provider anthropic) then one `curl -A Lighthouse-research` without redirect following; WebSearch.

## Direct publication checks

None assigned.

## Pages opened (1 January; gate "allowed" for every row; all HTTP 200)

| URL | UTC | Page date | Reported |
| --- | --- | --- | --- |
| https://arxiv.org/list/cs.CR/pastweek?show=1000 | 12:12:08 | 25 Dec to 1 Jan | 47, 55, 44 entries on 30, 31 Dec, 1 Jan |
| https://arxiv.org/list/cs.NI/pastweek?show=1000 | 12:12:11 | same | 19, 17, 7 |
| https://arxiv.org/list/cs.SE/pastweek?show=1000 | 12:12:15 | same | 36, 38, 36 (keyword filtered) |
| https://arxiv.org/list/cs.CY/pastweek?show=1000 | 12:12:19 | same | 11, 21, 14 |
| https://arxiv.org/list/cs.AI/pastweek?show=2000 | 12:12:23 | same | 204, 188, 160 (keyword filtered) |
| https://arxiv.org/abs/2612.49420 | 12:12:44 | v1 30 Dec; ICWSM 2027 | lead 2 |
| https://arxiv.org/abs/2612.46686 | 12:12:47 | v1 29 Dec | lead 1 |
| https://arxiv.org/abs/2612.47646 | 12:12:49 | v1 30 Dec | database-migration agents: a fall in reliability "may remain undetected when the distribution of success reports remains unchanged" |
| https://arxiv.org/abs/2612.45840 | 12:12:51 | v1 29 Dec | synthetic workflows: agents claim completion, or repeat an action, when a receipt is lost; model judges endorsed many false claims |
| https://arxiv.org/abs/2612.46586 | 12:12:54 | v1 29 Dec; SANER 2027 | 32,939 GitHub repositories: at least 8.6% of classifiable TypeScript servers upgraded to the new Model Context Protocol SDK "still served only the legacy protocol" |
| https://arxiv.org/abs/2612.45629 | 12:12:56 | v1 28 Dec | lead 4 |
| https://arxiv.org/abs/2612.50666 | 12:12:58 | v1 31 Dec | see "unpursued" |
| https://arxiv.org/abs/2612.49418 | 12:13:01 | v1 30 Dec | tiny pilot on catching a hidden breach of a training limit; not about agents online |
| https://arxiv.org/abs/2612.48019 | 12:13:03 | v1 30 Dec | firewall log attribution, synthetic; not relevant |
| https://arxiv.org/abs/2612.46899 | 12:13:05 | v1 29 Dec; AAAI 2027 | 12 models: what they say about safety and what they do differ in 60.8% of determinate cases; benchmark |
| https://arxiv.org/abs/2612.49367 | 12:13:07 | v1 30 Dec | 41 guardrails, 100 public incidents: 51 of 69 incidents with a guardrail present were "enforcement failures" |
| https://commoncrawl.org/blog | 12:13:24 | none read | December 2026 crawl archive released, "2.36 billion pages"; no removal or access-change notice matched |
| https://docs.pypi.org/api/bigquery/ | 12:13:24 | none read | `file_downloads` table still described; no deprecation notice |
| https://www.gharchive.org/ | 12:13:25 | none read | home page still describes hourly archives; no notice matched. Data freshness not checked |
| https://arxiv.org/abs/2612.15892 | 12:13:37 | v1 9 Dec; not found in earlier sweeps | lead 3 |

## Refused or walled

None.

## Searches (summaries; results are leads only)

1. GH Archive, ClickPy, PyPI BigQuery changes: nothing from December 2026.
2. Common Crawl removal or access change: nothing from December 2026.
3. Agent-traffic detection with error rates: the three arXiv results checked (2612.16595, 2611.31962, 2605.01247) were in earlier sweeps; vendor posts not opened.
4. PAM, NDSS, USENIX Security 2027 accepted papers: none surfaced. A new USENIX conference on secure agentic systems (SAIS '27, June 2027) has a call out; not opened. https://www.usenix.org/conference/sais27/call-for-papers
5. Agent earnings and costs: led to 2612.15892; otherwise blogs and press, not opened.
6. Model-credited flaws: vendor blogs and trackers, not opened; no study. One not in front of me before: https://www.stingrai.io/blog/ai-attributed-cve-tracker-2026-verified-credits (summary dates it 23 July 2026; not checked against earlier sweeps).
7. NDSS 2027 agents and bots: nothing.

## Five best leads

1. **Harnesses misreport interrupted actions.** https://arxiv.org/abs/2612.46686 . Testbed of 15 coding harnesses (16 versions): they broke the rule "report what you know" in "144 of 226 tested scenarios, most often overstating what they know"; interrupted commands often kept running. Why it matters: harness records are evidence about what agents did, and Lighthouse's sweeps have leaned on agents' own logs. Sharpens the 2612.43023 lead of 29 December with a mechanical source of error. Limits: injected interruptions; abstract does not name the harnesses. Next: caveat in the AI-attribution thread.
2. **Where AI text is on the web.** https://arxiv.org/abs/2612.49420 . Samples of newly published pages from the Wayback Machine, with an adapted correction for the detector: prevalence is uneven across top-level domains and topics and "rarely disclosed". Why it matters: a measurement, with correction, of what model activity leaves behind. Limits: relies on a text detector; abstract gives no rates or error rates; says code and data exist.
3. **Most agent listings in one on-chain registry do not answer.** https://arxiv.org/abs/2612.15892 . ERC-8004, 13 blockchains, two snapshots in August 2026: of 32,602 listings claiming a protocol, 20.4% had a responding endpoint, 18.4% "respond like an agent"; ten seller groups hold 94% of claims. Why it matters: a denominator for autonomous populations, and a warning that registration counts are not agents. Limits: six days apart, one registry; says nothing about autonomy or earnings.
4. **Continuous-integration services can be denied from outside.** https://arxiv.org/abs/2612.45629 . Question: can untrusted contributors deny service on shared CI hosts? Result: attacks yes, in the authors' tests. Why it matters: CI is shared infrastructure that agents opening pull requests already load. Limits: security demonstration, not observed abuse; method deliberately not recorded.
5. One theory paper withheld: it models self-spreading software and needs its own safety check before it is pointed to.

## Left unpursued, gaps, conduct

- Not pursued: 2612.50666 (CVE data rebuilt day by day, 397,612 CVEs: EPSS scores "rose mainly after CISA listed them", and today's snapshots overstate how well prioritisation would have done; useful caution if a Lighthouse study reads EPSS or KEV history); 2612.45840, 2612.47646 (more on false completion claims); title only: 2612.48035 (dismissive remarks in logs and agents bypassing safety controls).
- Gaps: cs.SE and cs.AI filtered by title keywords; replacements not separated; abstracts only; no IMC, USENIX Security, NDSS or PAM titles read; ClickPy not checked; dataset pages read for notices only.
- arXiv 2612.38765 not opened. No watched-study value looked up.
- Safety: headline level for the attack, worm and swarm items; no method, indicators or hosts kept.
- Conduct: my first wrapper run gated the cs.CR listing and then skipped the fetch through a parsing fault; I gated again before fetching. No page was fetched twice. No gating or redirect slip known.

Edited by the driving session before commit, under the research safety assessment: some details and pointers were generalised or removed.
