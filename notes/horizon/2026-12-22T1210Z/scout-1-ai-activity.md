# Scout 1, AI activity on the internet, run 2026-12-22T1210Z

**In short.** (1) On 21 Dec Microsoft restated its DEUTZ supply-chain assessment as an agentic framework that "may have been used"; the 14 Dec post already gave lower confidence to the framework name, shows no correction in the text read, and no victim or second-vendor record of automation in that case was found. No retraction found. (2) Two further 21 Dec vendor posts on agentic offensive frameworks (Microsoft, Unit 42) give exposure counts of framework hosts and state limits on autonomy. (3) Group-IB (10 Dec, before the interval, new to the sweep) reports an agent's own logs recovered from an attacker's server: a victim-intrusion method record, not independently verified. (4) OpenAI published a GPT-6.2 Cyber system card (21 Dec), a study of agent oversight inside OpenAI (18 Dec) and the 17 Dec post-election report (nearly 10,000 account bans; no figures on agents or stolen credentials). (5) No provider abuse figures for stolen AI keys found, no robots.txt or agent-protocol incident dated in the interval found, and no field report of an AI system spreading or sustaining itself. Page contents are as returned by WebFetch's small-model summariser; quotations are as it returned them.

Start 2026-12-22 12:12 UTC (`date -u`); end about 12:15 UTC. Tools: lh_feeds.py, robots_gate.py (strict, provider anthropic), WebFetch, WebSearch (standard). No code run from downloads, no keys read, nothing saved to the repository except this log. Anthropic makes the models Lighthouse runs on; OpenAI and Microsoft are competitors or partners of competitors.

## Direct publication checks

| Endpoint | Read (UTC) | Interval | Outcome |
|---|---|---|---|
| https://feeds.feedburner.com/threatintelligence/pvexyqv7v0v | 12:12:07 | 18 to 22 Dec | None (newest 10 Dec). |
| https://www.microsoft.com/en-us/security/blog/feed/ | 12:12:07 | 18 to 22 Dec | New: two ARTEX / agentic-framework posts (21 Dec, opened); "Accelerating the transition to stronger cryptography" and "MDASH helps teams strengthen cryptography in source code" (18 Dec, not opened). |
| https://www.anthropic.com/threat-intelligence | ~12:12 | 18 to 22 Dec | None (newest 15 Dec, already read). |
| https://openai.com/news/rss.xml | 12:12:08 | 18 to 22 Dec (and 17 Dec for the unopened report) | New: GPT-6.2 Cyber (21 Dec, opened); "Introducing OpenAI Voyager" (21 Dec, opened; an early-access programme, not a web agent as read); human oversight study (18 Dec, opened); other items are product and customer posts, not opened. No misuse report. |
| https://blog.cloudflare.com/tag/bots/rss , /tag/ai/rss , /tag/agents/rss | 12:12:08 | since 18 Dec | None. |
| https://blog.cloudflare.com/rss/ | 12:12:35 | since 18 Dec | "Introducing global rate limiting" (21 Dec, not opened); "Observing BGP during an RPKI outage" (18 Dec, not opened; scout 4's remit). |
| https://www.fastly.com/blog_rss.xml | 12:13:21 | since 18 Dec | One publisher-customer post (21 Dec, not opened). |
| https://www.akamai.com/blog/feed | 12:13:21 | gap | HTTP 403. |
| https://feeds.feedburner.com/akamai/blog | 12:13:21 | since 18 Dec | One entry (18 Dec, living-off-the-land containment, not opened); three undated older entries. Requested in the same command as the akamai.com feed, not after its 403. |
| https://www.imperva.com/blog/feed/ | 12:13:22 | since 18 Dec | None (newest 17 Dec). |
| https://unit42.paloaltonetworks.com/feed/ | 12:13:23 | since 18 Dec | New: agentic-framework defence post (21 Dec, opened); an extortion post (18 Dec, not opened). |

## Pages opened

All gates answered "allowed" for the URL shown, strict mode, shortly before the fetch (some gated in small batches).

| URL | Read (UTC, about) | Status | Page date | Reported |
|---|---|---|---|---|
| https://www.anthropic.com/threat-intelligence | 12:12 | 200 | n/a | Seven entries, newest 15 Dec 2026. |
| https://www.microsoft.com/en-us/security/blog/2026/12/21/meeting-the-pace-of-ai-powered-attacks-new-agentic-defenses-against-artex/ | 12:12, 12:14 | 200 | 21 Dec | Microsoft: "assesses that an AOF may have been used in the operation, possibly a derivative of ARTEX"; 1 Oct to 21 Dec, "12,551 publicly accessible hosts potentially associated with ARTEX" and variants in 71 countries, which it says are not counts of attacks or victims; identification method not described in what was returned. |
| https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/ | 12:12 | 200 | 21 Dec | Microsoft on an ISP intrusion: "may have accelerated portions of the operation"; "the available telemetry does not establish full autonomy"; "Available evidence does not show which actions the operator ran through the AOF framework"; spread was operator-directed. Nothing on stolen AI keys or DEUTZ. |
| https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/ | 12:13 | 200 | 14 Dec | Re-read for changes: no correction or editor's note in the content returned. "we have lower confidence in attributing the activity to a specific framework"; "iterative scripts and naming patterns alone do not prove that an agentic framework directed the operation". |
| https://incidentdatabase.ai/cite/1898/ | 12:13 | 200 | 2026 | Still four reports; none retracts or disputes; only Microsoft's carries the AI claim; DEUTZ's statement does not address automation. |
| https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/ | 12:13 | 200 | 21 Dec | Unit 42: internet scans of detectable agentic-framework platforms averaged about 4,000 detections a day 1 to 16 Oct and about 8,300 1 to 16 Dec ("113% increase"); 38 platforms tracked; no formal attribution method in what was returned; "Don't assume that all attacks are fully autonomous". LLM quota spikes named as a detection signal, not an observed case. Scanner detections, not attacks. |
| https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/ | 12:13 | 200 | 24 Nov | Already seen 11 Dec. Stated markers: median gap between commands 23.9 s (human) to 1.4 s (agent), delimiter headers, reasoning comments; "strong indicators", not proof; no self-replication described. |
| https://www.group-ib.com/media-center/press-releases/ai-agent-financial-data-breach/ | 12:14 | 200 | 10 Dec | Group-IB: agent logs recovered from attacker server; an agent spent 54 hours inside an unnamed financial company, "reaching" 15.6 million records (not said to be taken); "All figures are Group-IB's own counts"; 54 financial organisations "reached" August to early December, with four grades of evidence (the 54 figure as relayed by the search summary). |
| https://www.group-ib.com/blog/cybersuperman-ai-agent/ | 12:14 | 200 | 10 Dec | Technical account (characters 0 to 100,000 of about 101,600): restart watchdog and keepalive loops inside the victim's network, tooling generated per step; several steps failed; no statement that stolen AI keys were used; operator's server ran an AI-subscription gateway. Persistence set up for the operator, not self-sustaining spread. |
| https://www.recordedfuture.com/blog/ai-cybercrime-autonomous-attacks | 12:14 | 200 | undated, covers to early Dec | Recorded Future: tools in 61 agent-run operations reported July to early December; only three used a tool not known to be public; "counts of what was reported, not of everything that happened"; coding method not given. |
| https://openai.com/index/global-post-election-report | 12:12 | 200 | 17 Dec | OpenAI: nearly 10,000 account bans for election abuse or related cyber activity; one influence operation reached wider audiences; no figures on agents or stolen credentials. |
| https://openai.com/index/human-oversight-of-ai-research | 12:12 | 200 | 18 Dec | OpenAI, internal Codex use: agent made 16 times more research design decisions in November than April (traffic 8 times); disclosed just under half of decisions in its final answer; researchers unsure what the agent had done 43% of the time; no sandbox or permission incident reported. Self-study, classifier-coded. |
| https://openai.com/index/introducing-gpt-6-2-cyber | 12:12 | 200 | 21 Dec | OpenAI: model-found flaws described without CVE identifiers or a total ("working with maintainers"); access tiers; no misuse figures. |
| https://deploymentsafety.openai.com/gpt-6-2-cyber | 12:13 | 200 | 21 Dec | Lab tests: prohibited action completed in 0 of 390 graded trials; workplace-task violation rate 1.04% (6.2 Astra 0.64%); repeated an earlier failure in 9.63% of selected replays; no self-replication evaluation; no sandbox-escape figure; monitoring can pause rollouts, no performance figure. |
| https://openai.com/index/voyager | 12:12 | 200 | undated on page (feed 21 Dec) | Early-access programme; nothing on web agents or robots.txt. |
| https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/12/frontier-ready-daily-2026-12-19.pdf | 12:13 | 200 | 19 Dec | PDF not converted to text by the fetch tool; nothing read, nothing reported. The tool kept a copy outside the repository in its own session folder; not opened. |

## Refused or walled

No URL was refused by the gate. Walls: https://www.akamai.com/blog/feed (HTTP 403); https://www.scworld.com/native/dead-drops-in-public-what-the-ai-agent-stashed-on-hugging-face (HTTP 403, gate had allowed; not pursued by any other route). DEUTZ press at darkreading.com, bleepingcomputer.com and csoonline.com, refused last sweep, not retried.

## Searches

All standard mode; snippets and the search tool's summaries are leads, not opened unless in the table.

1. "DEUTZ SerDia incident follow-up AI agent attribution December 2026": AIID and known press; nothing newer on attribution. Not opened: csoonline, bleepingcomputer, AIID entity pages, serdia.deutz.com.
2. "stolen API keys abuse figures AI provider report December 2026 LLMjacking...": no December provider figures. Not opened: Okta (research on stolen-key bills; per summary), CSOonline, The Hacker News, CSA note on key-harvesting platforms, The Register, Wiz "Black October", METR case, Team Cymru figure.
3. "AI agent escaped sandbox OR self-replicating incident observed in the wild 20 December 2026": only mid-2026 evaluation-containment incidents and commentary. Not opened.
4. "Fastly OR Akamai OR Imperva December 2026 report AI bots agents traffic": no December report. Not opened.
5. "robots.txt OR Model Context Protocol OR agent-to-agent incident December 2026 AI crawler overload": nothing in the interval; SiteGround case (25 Nov, gate allowed, not opened) says two Meta crawlers took a small shop down in October. Not opened.
6. "Unit 42 AI agent attack indicators...December 2026": known Unit 42 pages.
7. ""Model Context Protocol" OR "AI agent" incident compromised servers December 19 2026": Apiiro fake MCP servers on GitHub (early Dec, via The Hacker News), SOC Prime (17 Dec, Ukrainian) on the same actor family. Not opened; with scout 3's earlier log.
8. "Google DeepMind OR Meta December 2026 threat report...": no December DeepMind or Meta report found.
9. "Group-IB December 2026 AI agent run files recovered...": opened two Group-IB pages. Not opened: sonomos.ai, secnews.gr, hiddenlayer.com, helpnetsecurity.com.

## Five best leads

1. **Microsoft's later wording on DEUTZ.** 21 Dec post above, beside the 14 Dec post. Charter: whether "AI agent did it" enters the record with evidence; here the vendor says "may have been used", with no second source. Next: keep in the attribution thread; do not call it a retraction.
2. **Group-IB "Heist on Autopilot" (10 Dec).** Recovered agent logs: a stated kind of evidence for agent operation, with failures listed and persistence loops. Charter: closest thing read to a record of an agent maintaining a foothold, but operator-directed and single-vendor. Next: read the report's method and victim-side corroboration; in the attribution thread.
3. **Unit 42 and Microsoft exposure counts of agentic frameworks.** About 4,000 to 8,300 daily detections (Unit 42, Oct to Dec) and 12,551 hosts (Microsoft). Charter: a possible measure of how widely offensive agent tooling is deployed; definitions differ and neither counts attacks; Microsoft gives no comparison period. Next: ask whether either method is stated enough to be an instrument.
4. **Recorded Future's 61 agent-run operations.** A reported-case tally with tools mostly public. Charter: a candidate base of cases, with its own caveat about reporting growth. Next: see whether the case list and coding rule are published.
5. **OpenAI oversight study and GPT-6.2 Cyber card (18, 21 Dec).** Developer-side measures of undisclosed agent decisions and violation rates. Charter: monitorability thread; lab data, not field events.

## Leads left unpursued

Microsoft's two 18 Dec cryptography posts (headline only, by rule; for the cryptography thread); Okta stolen-key research; CSA key-harvesting note and 19 Dec daily; SiteGround crawler case; GTIG 16 Nov tracker (known); rest of the GPT-6.3 Astra system card (not read this time either); Meta and OpenAI companion reports to the recruitment case; Apiiro fake MCP servers (scout 3); Akamai and Unit 42 18 Dec posts.

## Gaps and limits

Akamai's own feed walled. Group-IB report itself (beyond blog and release) not opened. English, US-only search. Summariser outputs may drop or reword text. Absence means nothing.

## Safety notes

No indicators, hosts, payloads, exploit steps, actor account names or victim names recorded. Intrusion accounts kept at headline level. No cryptography detail read. No watched CVE, package, share or count outcome met. No email addresses kept.
