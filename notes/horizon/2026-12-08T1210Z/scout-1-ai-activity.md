# Scout 1, AI activity on the internet, run 2026-12-08T1210Z

**In short.** The AWS honeypot account of 3 December now has a primary: Amazon's own news page (About Amazon, by AWS's CISO), not the AWS Security Blog. It reports a 94-action agent intrusion on a decoy MCP server (12.7 minutes, "moderate confidence" autonomous) and a rise in exploit attempts on AI software from about 680,000 (Q1) to 6.2 million (Q3 2026). The only other new item in my remit is the joint OpenAI and Anthropic statement of 5 December on flaws in some internet cryptography that researchers at both found while testing unreleased models. Google's and Microsoft's feeds and Anthropic's index have nothing new; OpenAI's feed has no misuse report. No field report of self-propagating agent behaviour was found; only lab papers. Everything below is reported by the pages (relayed via WebFetch summary), not observed.

Start 2026-12-08 12:12 UTC; end 12:14 UTC by the shell clock. Tools: lh_feeds.py, robots_gate.py (strict, provider anthropic), WebFetch, WebSearch (standard). Nothing saved, no code run, no keys read.

## Direct publication checks

| Endpoint | Read (UTC) | Interval | Outcome |
|---|---|---|---|
| Google Threat Intelligence RSS | 12:12 | 4 to 8 Dec | No new entries (feed newest 2026-11-19; gap continues since 19 Nov). Index fallback not read. |
| Microsoft Security Blog RSS | 12:12 | same | No entries in window (feed newest 2026-12-03, already known). |
| Anthropic threat-intelligence index | 12:13 | as read | No new entries; six listed, newest "Detecting and countering misuse of AI: September 2026" (10 Sep 2026). Unchanged. |
| OpenAI News RSS | 12:12 | same | Three entries 4 to 5 Dec; none a misuse report. Relevant: "Joint statement from OpenAI and Anthropic on recent advances in cryptography" (5 Dec, opened). Others (California public servants; Sierra/Codex customer story) not relevant. Misuse index not needed. |

## Pages opened

| URL | Gate | Page date | Reported |
|---|---|---|---|
| https://www.anthropic.com/threat-intelligence | allowed | n/a | Index as above. |
| https://aws.amazon.com/blogs/security/ | allowed | n/a | Fetch returned navigation only, no post list; no MadPot post found there. |
| https://openai.com/index/joint-statement-recent-advances-cryptography | allowed | 5 Dec 2026 | Researchers at both firms, "while testing unreleased models", separately found flaws in some internet-protecting cryptography; says flaws are in the math, "have always existed", do not affect NIST post-quantum standards, are not an immediate public threat; reported to the US government (referenced in its 2 Dec announcement); urge faster post-quantum migration (their own to first half of 2027), pre-release testing of models' cryptographic abilities, restricted access to findings (methods and timelines withheld). Relayed via summary. |
| https://aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence | allowed | 3 Dec 2026 (Amy Herzog, AWS CISO) | On a decoy MCP-server sensor an agent using decoy cloud credentials took 94 actions in 12.7 minutes: persistence via scheduled jobs, mapping of storage and identity resources, a request for a Bedrock API key, five attempted data-exfiltration routes; AWS "moderate confidence that this was an autonomous AI agent". Exploit attempts against known CVEs in AI systems about 680,000 (Q1) to 6.2 million (Q3), about 800%, versus about 80% for other technologies. August 2026: an unauthorised user tried to write fake tool definitions with embedded instructions into a decoy MCP server; never registered, no agent read them. Page links no separate blog post, only the general AWS Security Blog. Relayed via summary. |
| https://labs.cloudsecurityalliance.org/research/csa-research-note-aws-madpot-ai-infrastructure-attack-surge/ | allowed | 6 Dec 2026 | Secondary. Adds figures attributed to AWS: median time for AI-targeted exploit to reach a new sensor 19.5 hours (2024) to 107 minutes (2026); fastest 87 seconds; more than 70% of 2026 AI-targeted exploits new to MadPot's data. Notes limits: counts targeting not exposure; growth partly reflects disclosure pace; alternative explanations for the agent (keyword script, LLM-assisted human) not fully excluded. Relayed via summary. |

## Refused under the strict rule (not opened)
https://www.theregister.com/a/5314115 (gate: Disallow /).

## Searches
1. AWS MadPot decoy MCP 94 actions: primary found (About Amazon). Not opened: itwire, vmblog, ppc.land (gate allowed, not opened), letsdatascience, fourweekmba, techjacksolutions, versich, securityweek (older MadPot item).
2. "self-propagating AI agent field report worm December 2026": no in-the-wild report. Snippets only: June 2026 preprint (arXiv 2606.03811) on an adaptive AI worm in an isolated test (88% replication, 61.8% of hosts in seven days, as reported); March 2026 ClawWorm paper (arXiv 2603.15727) against an agent framework; an OpenAI "self-replicating prompt injection" item. None opened.
3. Autonomous attack reports December 2026: nothing dated December. Snippets of older material: Unit 42 on more than 10 campaigns July to September 2026; GTIG September tracker; a July 2026 model-hub intrusion said to be driven by an autonomous agent system (snippet only, not opened, unverified). Not opened.
4. Cloudflare AI crawler/agent traffic December 2026: no December 2026 report. Snippets: Cloudflare blog "Content Independence Day, one year on" (mid-2026: AI training crawlers 52% of crawler requests in June 2026, per snippet); Radar AI Insights live page. None opened. Bears on P-0054.
5. MCP in-the-wild incidents December 2026: none dated December; snippets are 2025 items and an undated November 2026 SDK design-flaw item. None opened.

## Five best leads

1. **AWS MadPot report, 3 December.** https://aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence. Primary located (answers the L-0251 request); no separate AWS blog post found, so figures are Amazon's narrative, with no method detail. Matters: a vendor's timed agent run and an attempts-on-AI-software series with named limits (targeting, not exposure; disclosure pace). Touches LH059, P-0065, P-0054 adjacent. Next: record as the primary of L-0251; look for a technical post; treat 800% as attempts on known CVEs.
2. **OpenAI and Anthropic joint statement on cryptography, 5 December.** https://openai.com/index/joint-statement-recent-advances-cryptography. Model-assisted findings in deployed cryptography, reported to government, details withheld. Matters: models found flaws in shared infrastructure's foundations; disclosure practice is itself the datum (P-0033, P-0037, LH036). Safety: headline level only; nothing about the flaws is retained. Next: scout 6 for the US government announcement of 2 December; watch for later CVE or advisory records.
3. **Decoy MCP tool-definition poisoning, August 2026 (same Amazon page).** An attempt to plant instructions in tool definitions aimed at agents that would read them; no agent did. Matters: agent-targeted lures on shared protocol infrastructure; relevant to P-0032 inverse (operators defending against agents) and the MCP surface. Next: proposal-level only.
4. **No in-the-wild self-propagation found.** Lab results only (June 2026 worm preprint, March 2026 ClawWorm). Matters as the baseline for the charter question: the gap between lab replication and any field report. Next: scout 5 to read the two preprints; keep the search standing.
5. **Google and Anthropic quiet.** Google's feed silent since 19 November; Anthropic's index unchanged since 10 September. Matters: absence may mean only publication cadence; GTIG's 16 Nov tracker primary (carried from last sweep) still unread by me. Next: read cloud.google.com threat-intelligence index next sweep.

## Unpursued and gaps
Not checked: Google index fallback, Microsoft index, GTIG 16 Nov primary, Unit 42 campaigns post, Palo Alto and Radware items, the model-hub intrusion snippet, Cloudflare Radar AI Insights, Fastly, Akamai, Imperva, TollBit, DataDome, Perplexity and Cairn follow-ups, system cards. Search was standard mode, English, US-only; absence means nothing. Nothing withheld under the research safety assessment.
