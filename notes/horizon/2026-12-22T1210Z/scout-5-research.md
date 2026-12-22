# Scout 5, Research, run 2026-12-22T1210Z

**In short.** Read titles for the past week (16 to 22 December) in cs.NI, cs.AI, cs.CR, cs.SE and cs.CY, by keyword filter (cs.CY 21 and 22 December and the unfiltered cs.CR/cs.NI remainder by eye), then 26 abstracts and two methods sections. This covers cs.AI and cs.NI and cs.CR entries 87 to 90, which the 18 December run did not read. All claims are **reported by** the authors' pages; nothing measured or replicated. In what was read: no field report of an AI system spreading or sustaining itself on shared infrastructure, no comparison period for precautionary shutdowns, no provider figures for abuse of stolen AI access, and no new study dated in the interval of whether model-found flaws are credited in CVE records (a 19 November-era lead and older pages only). Absence means nothing. Interest: Anthropic makes the models Lighthouse runs on; it and competitors appear in several rows.

Start 12:12Z, end 12:15Z by `date -u`. Tools: Python through `scripts/lh_fetch.py` (gates each URL and redirect immediately before the request, strict mode, provider anthropic, 3 s spacing), WebSearch. Text below was read from the page HTML, not a summariser, except search results. Saved bodies stayed in the scratchpad and were deleted after reading.

## Direct publication checks

None assigned.

## Pages opened (gate "allowed", robots 200, group *)

| URL | Gate | Read (UTC) | Page date | Reported |
| --- | --- | --- | --- | --- |
| https://arxiv.org/list/cs.NI/pastweek?show=500 | allowed | 12:12:16 | 16 to 22 Dec | 106 entries |
| https://arxiv.org/list/cs.AI/pastweek?show=2000 | allowed | 12:12:20 | 16 to 22 Dec | 1,680 entries, titles filtered |
| https://arxiv.org/list/cs.CR/pastweek?show=1000 | allowed | 12:12:23 | 16 to 22 Dec | 323 entries |
| https://arxiv.org/list/cs.SE/pastweek?show=1000 | allowed | 12:12:27 | 16 to 22 Dec | 279 entries |
| https://arxiv.org/list/cs.CY/pastweek?show=500 | allowed | 12:12:31 | 16 to 22 Dec | 174 entries |
| https://arxiv.org/abs/2612.31460 and /html/2612.31460 | allowed | 12:13:38, 12:14:38 | 18 Dec | 71 "documented LLM-powered offensive campaigns", Jan 2023 to Oct 2026, from vendor, provider, academic and news reports; "median ITW Time-to-Weaponization (TTW) has compressed to 5-6 months". Methods below |
| https://arxiv.org/abs/2612.34896 and /html/2612.34896 | allowed | 12:13:53, 12:14:41 | 21 Dec | Nine hyperactive developers, 146,587 commits, 443 repositories, Sep 2025 to Apr 2026; "commit trailers measure disclosure rather than agent use"; 60.1% of the median developer's commits carry no detectable harness signal; Claude Code (Anthropic) the most frequent signal for seven. Methods below |
| https://arxiv.org/abs/2612.24445 | allowed | 12:13:04 | 15 Dec (listed 16) | Akvan, an LLM-based worm prototype in an isolated testbed; "none of the traditional worm containment strategies can eliminate the threat in practice". The page asks that it not be used for AI training, so only facts and this quote are kept; method not read |
| https://arxiv.org/abs/2612.29291 | allowed | 12:13:56 | 17 Dec | Emergency-shutdown coordination (logged 18 Dec): "affected services can see the harm but those with control are unable to intervene"; proposes private reporting channels and a clearinghouse; no incident count |
| https://arxiv.org/abs/2612.33242 | allowed | 12:13:22 | 20 Dec | Source reading of 45 open-source AI attack frameworks: 29 to 31 "ship nothing about deception". Static code, not use in the field |
| https://arxiv.org/abs/2612.32096 | allowed | 12:13:25 | 19 Dec | Decoys against agent attackers, 675 runs, three open-weight models: success 81% to 68 to 73%. Lab |
| https://arxiv.org/abs/2612.34291 | allowed | 12:13:16 | 21 Dec | A bot copying one person's solving times and accuracy "cannot be told apart"; human data simulated |
| https://arxiv.org/abs/2612.34309 | allowed | 12:13:19 | 21 Dec | BEACON, abuse investigation over 2.46 million "real requests", one incident with enforcement; provider not named in abstract; no abuse base rate |
| https://arxiv.org/abs/2612.35142 | allowed | 12:13:28 | 21 Dec | Theory: when surviving records cannot identify which agent or party originated an incident; copies of one source "add no evidential weight". No measurements |
| https://arxiv.org/abs/2612.32947 | allowed | 12:13:31 | 20 Dec | An agent withholding its own log shifts LLM judges' blame; lab traces |
| https://arxiv.org/abs/2612.34034 | allowed | 12:13:10 | 21 Dec | Pre-registered re-measurement of DNS filters on 9,646 fresh phishing domains, 27 Nov to 4 Dec; public feeds are not independent of the filters that ingest them (82% of one live sample from CERT Polska's list) |
| https://arxiv.org/abs/2612.31607 | allowed | 12:13:13 | 5 Nov (listed 22 Dec) | Common Crawl: text of three publishers that reserved it persists on third-party hosts; "Absence from the publisher's own domain is therefore an incomplete measure of an opt-out" |
| One paper withheld under the research safety assessment. | allowed | | | |
| https://arxiv.org/abs/2612.27093 | allowed | 12:13:07 | 16 Dec | Theoretical containment of self-replicating AI; one author; calculations, no experiment. Headline level only |
| https://arxiv.org/abs/2612.29676 | allowed | 12:14 | 17 Dec | 25 model releases; newer do not consistently hallucinate fewer package names; 241 hallucinated names registered on PyPI after a producing model's release (registration, not shown malicious) |
| https://arxiv.org/abs/2612.25497 | allowed | 12:14 | 15 Dec | 240 loaders, 210 resource-exhaustion cases, 4 accepted as vulnerabilities |
| https://arxiv.org/abs/2612.29582 | allowed | 12:14 | 17 Dec | Active probing for IoT botnet controllers, 1,067 found in 4.2M address:port pairs. Active probing is outside Lighthouse's conduct; no hosts opened |
| https://arxiv.org/abs/2612.26154 | allowed | 12:13:50 | 16 Dec | SoK on LLM vulnerability discovery, codes made by agents, human check not yet reported |
| https://arxiv.org/abs/2612.28333 , https://arxiv.org/abs/2612.34266 , https://arxiv.org/abs/2612.29906 , https://arxiv.org/abs/2612.30286 , https://arxiv.org/abs/2612.29935 , https://arxiv.org/abs/2612.32876 , https://arxiv.org/abs/2612.34508 , https://arxiv.org/abs/2612.28412 | allowed | 12:13 to 12:15 | 15 to 21 Dec | Read, not pursued: cybercrime index (2023 survey); threat-record fields lost between platforms; smart-home hub authority; decentralisation metrics under attribution uncertainty; CVE triage; agent skills; oversight mining protocol; detection rules |
| https://labs.cloudsecurityalliance.org/research/csa-research-note-precautionary-shutdown-force-majeure-20261/ | allowed | 12:15:03 | 8 Dec | Cloud Security Alliance note: "what the defender switched off mattered as much as what the attacker damaged"; a case catalogue (opens with Transnet, 4 Dec) with contract and insurance questions. Keyword search of its text found no frequency or comparison period |

## Methods of the two most relevant

**2612.31460 (campaigns).** Sources: vendor threat intelligence, AI providers' threat reports, academic work, security news. Included: operations integrating an LLM in the attack lifecycle with "sufficient technical detail"; traditional ML excluded. Attribution of AI use is inherited from each report; the paper does not state a test of its own. Categories separate in-the-wild from proof-of-concept and "evaluation breakouts". TTW is report disclosure date minus model release date, on 49 of 71 campaigns with an identifiable model; where only a product name is given, the latest model then available is assumed (which shortens TTW). Limits stated: public reports are "an observable lower bound"; report dates lag activity by weeks or months. Scout's reading: a catalogue of published claims, not a measurement of prevalence; the authors used Claude and Gemini models to help assemble it.

**2612.34896 (commits).** Cohort: nine developers, chosen by qualitative curation from activity leaderboards (including a Claude Code usage board) and public aggregators, so selected on the outcome. Commits from repositories active in the 90 days before collection (GraphQL, 100 per query, not paginated; reached for two developers); 146,587 of 151,421 reported commits retrieved. Harness attribution by trailers, message patterns and harness files. Limits stated: purposive outliers, one eight-month window, quality only during construction. Use to Lighthouse: an instrument critique for any count of agent activity from commit trailers.

## Refused or walled

None.

## Searches (4, standard; results are summaries, none of the listed result pages opened unless said)

1. "arXiv December 2026 measurement LLM agents in the wild traffic honeypot field study autonomous agents web servers": nothing new dated December. Not opened: https://arxiv.org/abs/2410.13919 , https://arxiv.org/pdf/2611.19295 , https://www.lesswrong.com/posts/mmXx7KWviAtT3FixP/hunting-for-ai-hackers-llm-agent-honeypot
2. "December 2026 study CVE records crediting AI-discovered vulnerabilities measurement": not opened: https://arxiv.org/pdf/2611.26601 (read by earlier sweeps; summary now says records crediting LLM systems grew 8.8x a year, unverified, worth a re-read for the credit thread), https://arxiv.org/pdf/2611.06629 (read 11 Dec), https://www.stingrai.io/blog/cve-credit-ai-attribution-gap-2026 , https://thenextweb.com/news/ai-discovered-vulnerabilities-exploitation-vulncheck-anthropic-ledger , https://www.infosecurity-magazine.com/news/one-percent-ai-vulnerabilities/
3. "precautionary shutdown ... base rate study 2026": opened the CSA note. Not opened: https://www.techtarget.com/cybersecurity/news/366651864/Kiteworks-CISO-Why-We-Shut-Down-Systems-Before-Finding-Vulnerability , https://www.csis.org/analysis/whats-going-cyberspace-what-recent-technology-failures-reveal-about-americas-cyber-and
4. "AI agent self-propagating observed in the wild December 2026": lab work only per summary. Not opened: https://arxiv.org/abs/2606.03811 (seen 4 Dec), https://arxiv.org/abs/2603.15727 , https://www.techtarget.com/news/Researchers-build-autonomous-AI-worm-that-can-reason-and-adapt/836203/

## Five best leads

1. 2612.24445 (Akvan): a lab worm that uses compromised devices' own compute; the nearest thing in this read to the self-sustaining question. Lab only; the authors' claim about containment is untested outside their testbed. Next: thread note under containment; apply research safety before any method is read.
2. 2612.31460 (campaign catalogue): a dated public list separating in-the-wild from demonstrations. Charter: how AI-driven activity enters the record. Limit: inherits each report's attribution.
3. 2612.34896 (commit study): agent activity in public repositories is mostly unmarked in this cohort; bears on any instrument counting agents by self-declaration.
4. One paper withheld under the research safety assessment.
5. 2612.35142 (identifiability) with 2612.32947: limits on attributing incidents from agents' own records; theory and lab, useful for the attribution thread.

## Left unpursued

2612.29291 (no incident data); 2612.33242, 2612.32096 (decoys); 2612.34034 (feed non-independence, a design caution for blocklist instruments); 2612.31607 (Common Crawl opt-outs); 2612.34309 (abuse investigation at a provider); 2612.29676 (package names); 2611.26601 newer figures.

## Gaps

- cs.AI and most of cs.SE/cs.CY filtered by title keywords only; a paper with an unrevealing title is missed. "pastweek" lists new and cross-listed entries, not replacements.
- IMC, USENIX Security, NDSS, PAM not read.
- Only two methods sections read; the in-the-wild/demonstration split of 2612.31460 was not tallied.

## Safety

No exploit steps, indicators, hosts or actor names kept. Method of the worm paper not opened. Cryptography at headline level; no algorithm recorded or inferred. No email addresses. No running study's outcome sources looked up or met.
