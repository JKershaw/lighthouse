# Scout 1, AI activity on the internet, run 2026-12-04T1211Z

**In short.** Two of the four direct checks found relevant new items. Microsoft's blog of 1 December reports eight intrusions it calls AI-assisted, one tied to a CyberStrikeAI console later swapped for a modified ARTEX, and says its evidence "does not establish complete autonomy". Search found two new reports dated 2 and 3 December: Perplexity's account of a Cairn-driven agent campaign against it and two other firms, and AWS's honeypot account of a 94-action agent intrusion attempt. Neither lab threat index (Anthropic, OpenAI) has a new misuse report, and Google's feed has nothing since 19 November. Everything below is reported by the pages, not observed.

Start 2026-12-04 12:12 UTC; end about 12:25 UTC. Tools: lh_feeds.py, robots_gate.py (recurring strict mode, provider anthropic), WebFetch (summariser, so all quotations came through it), WebSearch. 5 pages opened by fetch.

## Direct publication checks

| Source | Read (UTC) | Interval | Result |
|---|---|---|---|
| Google Threat Intelligence feed | 12:12 | 1 Dec to 4 Dec | No new entries (feed newest 2026-11-19). |
| Microsoft Security Blog feed | 12:12 | same | Four entries: "Threat actors use AI-assisted framework to target Linux systems" (1 Dec, relevant, NEW); "Unpacking the SoftwareOK attack chain: A Python RAT and native backdoor" (2 Dec, title only, not opened); two corporate posts (Gartner, "What's new in Microsoft Security: December 2026"). |
| Anthropic threat-intelligence index | 12:13 | page as read | No new entries; six listed, newest "Detecting and countering misuse of AI: September 2026", 10 Sep 2026. Unchanged. |
| OpenAI News feed | 12:12 | same | Eleven entries 1 to 3 Dec; none a misuse report. Of note by title: "Joint statement on transition to post-quantum cryptography" (2 Dec, opened), "How we measure alignment" (3 Dec, not opened), "The demand for frontier intelligence" (2 Dec, not opened). Misuse index fallback not needed. |

## Pages opened

| URL | UTC | Gate | Status | Page date | Reported by the page |
|---|---|---|---|---|---|
| https://www.anthropic.com/threat-intelligence | 12:13 | allowed | ok | n/a | Index as above. |
| https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/ | 12:14 | allowed | ok | 1 Dec 2026 | CyberStrikeAI, "AI-native platform built for authorized penetration testing"; one ISP intrusion tied to an actor-controlled instance, the operator later replaced it with a modified ARTEX ("Hounded"); seven other intrusions "appear to be AI-driven" across government, retail, telecoms and payments, rail, education, hosting, not linked to one campaign. AI orchestration shortened the adjust-and-retry cycle; evidence "does not establish complete autonomy or a continuous end-to-end command-and-control session". NEW (grep of earlier sweep files finds only a 18 Nov log mention of the name, not this post). |
| https://openai.com/index/joint-statement-post-quantum-cryptography | 12:15 | allowed | ok | 2 Dec 2026 | Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle "strongly support" US guidance urging adoption of NIST post-quantum standards. Page itself says nothing of AI-found results; a link slug mentions "recent advances in cryptographic and cybersecurity capabilities", target not read. NEW. |
| https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261203/ | 12:17 | allowed | ok | 3 Dec 2026 | Secondary briefing on Perplexity's disclosure: two-week autonomous campaign, about 48,000 requests in 13 minutes, "reportedly breached two other companies"; lists primary links. Did not mention the AWS item. |
| https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker | 12:20 | allowed | ok | 2 Dec 2026 | Campaign late Oct to early Nov, peak 2 Nov; "autonomous LLM-driven agent" seeking cloud and AI-service credentials to call two frontier models via Amazon Bedrock; "Our security controls held"; evidence of autonomy is the operator's workspaces found on an exposed attacker server (a worker agent "created 276 follow-up tasks on its own over 19.5 hours"); harness named Cairn; reports intrusions against two other firms (A, B) whom it notified; actor not named, "motive unknown". NEW (Amazon's Cairn post of 20 Nov is known; this Perplexity post and the NorForge mention were not found in earlier sweep files by grep). |

Refused under the strict rule: https://dig.watch/updates/aws-machine-speed-intrusion-autonomous-ai-agents and https://www.theregister.com/security/2026/12/03/amazon-watched-ai-agent-complete-a-94-action-intrusion-attempt-in-127-minutes/5314115 (gate: not allowed; not opened). The Hacker News Perplexity article was gated allowed but not opened.

## Searches

1. "CyberStrike AI-assisted framework Linux threat actors Microsoft December 2026": nine secondary write-ups (Cybersecurity Dive, Aviatrix, GBHackers and others); none opened; snippet only: sources differ on timing (13 or 7 minutes) and one unverified claim of an acquisition of the framework.
2. "AI agent traffic share report December 2026 ...": no December report; snippets conflict (Cloudflare Radar bot share 57% in June versus 39.2% for 11 Oct to 8 Nov by a roundup, unverified); none opened. Bears on P-0054.
3. "AI agents autonomous attack in the wild report December 2026": arXiv items, the CSA briefing (opened), reports of the AWS honeypot item (3 Dec), none opened except CSA.
4. "exposed AI agent servers MCP OpenClaw internet scan December 2026": only earlier-2026 counts (OpenClaw 40,000 to 135,000, differing methods); no December scan; none opened.
5. "Google Threat Intelligence Group AI threat tracker December 2026": no December edition; latest reported is 16 Nov ("Agentic Threat Activity Crosses a Significant Threshold", snippet only), naming multi-agent tools ARTEX, CAIRN, CyberStrikeAI, PentAGI and a patch-to-exploit agent. None opened (not found in the feed, which stops 19 Nov).
6. "AWS MadPot autonomous AI agent 94 actions ...": ten results, all secondary or refused; snippet account below.
7. "Hugging Face malicious model repositories ... Malspark December 2026": snippets repeat the 27 Nov Malspark report (five repositories, 2,428 downloads by 27 Nov, disabled by 29 Nov per one source, a mirror on another hub still up 30 Nov per one). No new primary. None opened. LH063 already watches.
8. "AI-found Linux kernel vulnerability exploit disclosure December 2026 Anthropic Mythos": nothing dated December; only the October disclosure and earlier. None opened.

Not checked one by one against proposals L- and P- lists; grep covered Cairn, MadPot, CyberStrike, Perplexity.

## Five best leads

1. **AWS honeypot, 3 December (primary not read).** https://aws.amazon.com/blogs/security/ is the likely index (gated allowed, not opened); secondary snippets report AWS's MadPot saw an apparent AI agent run 94 actions against a decoy MCP server in 12.7 minutes, "moderate confidence" it was autonomous, and a rise in exploit attempts on AI software from about 680,000 in Q1 to 6.2 million in Q3. Why: a vendor's count of attempts against AI software and a timed agent run, with honeypot scope limits; touches LH059 (Amazon's report, reads to 15 December) and LH042. Locate the primary URL this week.
2. **Perplexity, 2 December.** https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker. A victim's account that the Cairn harness ran a multi-day credential-seeking campaign, with operator workspaces as the evidence of autonomy; goal is access to model compute through stolen cloud credentials. Why: the ARTEX-style credential-to-compute loop (LH055 rests, P-0065 proposed) and LH059's Cairn thread; Perplexity says the attempt failed to reach its objective in three campaigns. Reported by Perplexity, who found an exposed attacker server (not visited by us).
3. **Microsoft, 1 December.** https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/. Eight intrusions called AI-assisted, one ISP case anchored; explicit refusal to claim autonomy; ARTEX fork "Hounded" taken over by an operator. Why: a second vendor's measured hedge beside Perplexity's stronger framing; LH055 and P-0065 inputs; the ISP entry point was a custom PHP application (not the October PHP flaw; no link claimed).
4. **GTIG tracker of 16 November (snippet only).** Reported to name a patch-to-exploit agent and multi-agent tools, and that Google "has not yet seen fully autonomous zero-day attacks against real targets". Primary URL not opened; the Google feed did not list it. Why: a bound on the autonomy claims above; LH059, LH036. Fetch the cloud.google.com post next sweep.
5. **Joint post-quantum statement, 2 December.** https://openai.com/index/joint-statement-post-quantum-cryptography. Eight firms back US guidance; the linked guidance's slug references "recent advances in cryptographic and cybersecurity capabilities". Headline level only. Why: possible policy sign that capability concerns reached cryptography; no study touched; scout 4 or the keeper may want the CISA guidance page.

## Gaps

Not reached: the AWS primary post, The Hacker News and Aviatrix coverage, NorForge's report, the CISA guidance page, GTIG's 16 Nov post, Cloudflare Radar, DataDome Q3, Fastly, Akamai, Imperva, TollBit. No field report of self-propagating agent behaviour found; this means little. No operator-run load report dated after October found. Nothing withheld under the research safety assessment; the exposed attacker server in Perplexity's account was not visited and no identifiers are recorded.

*Edited by the driving session, 4 December 2026, at the gate's request: the name of the other hub said to hold a copy of a reported model is generalised to "another hub", so the record keeps no pointer to where a copy persists.*
