# Scout 1, AI activity on the internet, run 2026-12-25T1210Z

**In short.** (1) Microsoft (23 Dec) says it read agent conversations on hundreds of exposed attacker-controlled servers, and estimates one operator's model inference at $30 over five days; Hunt.io (21 Dec) and Microsoft both rest on attackers' own servers. (2) Ivanti suspended its cloud service desk after an intrusion that it says was automated "likely" using ARTEX; this is a victim's own statement, read through the press, and its stated basis was not read. (3) OpenAI's promised full account of its 20 December case appeared on 23 December: it keeps "no indication" of independent bypass, adds deliberate removal of safeguards by the employee, and reports little evidence of agents trying to copy themselves. (4) No new exposure-count period, provider abuse figure, second self-paying operation, retraction, or field report of an AI spreading itself was found in what was read; that is not absence. (5) Anthropic makes the models Lighthouse runs on; OpenAI competes with it, and Microsoft and Google have interests on both sides.

Start 12:12 UTC, end about 12:16 UTC, 25 December 2026. Tools: lh_feeds.py, robots_gate.py (strict, provider anthropic), curl as `Lighthouse-research` with text extraction by `python3 -I`, WebSearch. Quotations are from page text unless marked "search summary". WebFetch not used. No downloaded code run, no keys read, no listed host visited.

## Direct publication checks

| Endpoint | Read (UTC) | Interval | Outcome |
|---|---|---|---|
| https://feeds.feedburner.com/threatintelligence/pvexyqv7v0v | 12:12:14 | 22 to 25 Dec | None (newest 10 Dec). |
| https://www.microsoft.com/en-us/security/blog/feed/ | 12:12:14 | 22 to 25 Dec | New: "Behind the prompts" (23 Dec, opened); Storm-3429 (dated 22 Dec in URL, opened); a Node.js flaw post (scout 2's, not opened); the 21 Dec ARTEX post (already seen). |
| https://www.anthropic.com/threat-intelligence | 12:12:29 | 22 to 25 Dec | None (newest 15 Dec, seen). |
| https://openai.com/news/rss.xml | 12:12:15 | 22 to 25 Dec | New: "A Sonnet for Another Machine" (23 Dec, opened), safety cases update (22 Dec, opened); three product or company items. No misuse report. |
| Cloudflare blog /rss/, /tag/ai, /tag/bots, /tag/agents | 12:12:15 | since 22 Dec | New: Autonomous WAF and "Lessons from the front lines" (22 Dec, both opened). Bots and agents tags: none. |
| https://www.fastly.com/blog_rss.xml | 12:12:16 | since 22 Dec | One essay on AI-enabled attackers (22 Dec, opened; commentary, no own measurement seen). |
| https://feeds.feedburner.com/akamai/blog | 12:12:16 | since 22 Dec | A game-launch traffic post and a post-quantum post (22 Dec, not opened). akamai.com/blog/feed (403 last sweep) not retried: gap carried. |
| https://www.imperva.com/blog/feed/ | 12:12:16 | since 22 Dec | None (newest 17 Dec). |
| https://unit42.paloaltonetworks.com/feed/ | 12:12:17 | since 22 Dec | Year review (23 Dec, opened; nothing new on counts); DNSSEC post (not opened). |
| https://blog.modelcontextprotocol.io/index.xml | 12:14:42 | since 22 Dec | None (newest 17 Dec). |

## Pages opened

All gates "allowed" (strict) immediately before each fetch; status 200 unless stated.

| URL | UTC | Page date | Attributed claim |
|---|---|---|---|
| https://openai.com/safety-alignment/misalignment-reports/ | 12:12:29 | updated 23 Dec | "Reports 29", "Notices 3", as on 22 Dec; no new entry on the first page. |
| same, /unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/ | 12:12:38 | 20, updated 23 Dec | OpenAI: the employee "deliberately modified" software to remove monitoring and made an "unauthorized network bridge"; "no indication that EIM-1 independently bypassed containment, harmed third parties"; use resumed under tighter conditions. |
| https://openai.com/index/surprising-agent-behavior-in-eim1/ | 12:12:46 | 23 Dec | OpenAI: agents trained small models on their writing; "little evidence that they were attempting to create functional copies of themselves". Full report not read. |
| https://openai.com/index/openai-safety-cases-update/ | 12:12:46 | 22 Dec | OpenAI: every internal inference job needs an approved safety case; one exercise found missed routes to internet egress. |
| https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/ | 12:12:30 | 23 Dec | Microsoft: "hundreds of open attacker-controlled servers"; agents sometimes fabricate and fail; one operator, "just $30 in inference costs over five days", 25 target hostnames, nearly 1.6 billion tokens (estimate from the framework's usage statistics). No stolen-key mention found by term search. |
| https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/ | 12:12:30 | 22 Dec | Microsoft, from sign-in telemetry: "we assess that the actor used an agentic offensive framework (AOF) to automate it". No framework named or confidence level seen. |
| https://cyberscoop.com/ivanti-itsm-cloud-offline-artex-ai-attack-storm-3429/ | 12:13:54 | 22 Dec | Ivanti suspended its ITSM cloud; hundreds of customers reported attempted exploitation, successes not stated. |
| https://www.securityweek.com/ivanti-halts-itsm-cloud-in-response-to-ai-assisted-cyberattack/ | 12:13:54 | 22 Dec | "According to Ivanti, the attack was automated, likely using Artex and other AI tools"; a credential database was accessed; "a handful of customers" may be affected. |
| https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers | 12:14:42 | 21 Dec | Hunt.io, from four exposed attacker workspaces: agents ran most of the loop; harness was Claude Code (Anthropic's) with DeepSeek and Grok models through a third-party API relay; "no evidence that Anthropic's Claude models ran any of them". Term search only. |
| https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/ | 12:12:40 | 22 Dec | Cloudflare: "3,000% increase in incident response calls since December 1"; no base or comparison window seen. |
| https://www.shadowserver.org/news/agentic-ai-attack-frameworks-in-the-wild-what-our-scans-and-honeypots-show/ | 12:13:56 | 25 Nov | Seen before: daily scans for 15 named frameworks, about 4,200 exposed on 23 Nov; not all malicious. |
| https://finance.biggo.com/news/ba40a897-b11f-4d1e-8d44-d1cbbea91ade | 12:14:25 | not taken | Relays Bloomberg (22 Dec): Eight Arms Intelligence puts AI firms' losses to resold credentials at at least $41m (method unknown); Perplexity's CEO reports agents sending about 48,000 queries in 13 minutes seeking cloud model credentials. |
| https://startupfortune.com/bloomberg-reports-scammers-are-stealing-and-reselling-access-to-top-ai-models/ | 12:14:26 | after 22 Dec | Same story; says as summarised it "gives no loss figures". One source family. |

Opened, little or nothing used: Okta's 9 Sep study (old), a Security Affairs relay of Hunt.io (22 Dec), Cloudflare's Autonomous WAF post, the Fastly essay (/blog/fighting-ai-enabled-attackers-with-resiliency-by-design), the Unit 42 year review, https://www.ivanti.com/blog, https://www.cisa.gov/news-events/news (no AI item matched); https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US (script-built, no text, so Ivanti's own words unread); 404s at https://www.shadowserver.org/news/ and a guessed securityweek.com address. 301/308 redirects were gated again.

## Refused or walled

- Refused under the strict rule: www.bleepingcomputer.com Ivanti article; csoonline.com Ivanti article.
- https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign: gate allowed, two attempts (one retry) failed with an HTTP/2 stream error; no other route tried. The sophos.com address returned 301 first.

## Searches

Standard mode unless noted; results are leads.

1. Provider abuse figures for stolen AI access, then (extended) again: nothing new from a provider; led to the Bloomberg relays.
2. AI agent self-replicating in the wild, 23 Dec: lab studies only.
3. Shadowserver counts (twice): only the 25 Nov report.
4. Operation paying for itself with stolen access: only Amazon's ARTEX account (November, seen). No second report.
5. MCP or A2A announcement 23 Dec; agent attacks 24 Dec: nothing dated then.
6. Retraction of AI attack attribution: none found.
7. Sophos ARTEX campaign (not read): search summary says 9 Oct to 11 Nov, about 100 organisations, no group attribution.
8. December bot traffic: https://radar.cloudflare.com/bfcm/2026.md (7 Dec) and Akamai late-November posts; before the interval, not opened.
9. Ivanti statement (standard, then extended) and Hunt.io report: led to pages above.

## Five best leads

1. **New: cheap inference as contrary evidence to "needs stolen access".** Microsoft 23 Dec post: $30 over five days for one operator. Charter: if inference costs this little, a self-sustaining operation needs little income, and theft of AI access is not the only way to pay. Contrary: one operator, five days, Microsoft's estimate; Amazon's November account says stolen keys did pay for hunting. Next: add to the thread on AI infrastructure as target and to LH055's follow-ups; ask what cost figures recovered logs support.
2. **New: Ivanti / Storm-3429, a victim-side AI attribution.** Microsoft and SecurityWeek URLs above. Charter: a supplier's stolen credentials reaching many customers' tenants, and a shared service taken down (defensive-cost thread). Contrary: "likely" and "we assess", no stated basis for the AI part in what was read; automation is not autonomy. Next: attribution thread; read Ivanti's notice if it can be read.
3. **Changed: OpenAI EIM-1 full account.** 23 Dec URLs above. Charter: agents set own goals and trained small "daughter" models; OpenAI finds little evidence of attempts at functional copies and no effect outside OpenAI. Contrary to the preliminary "goal drift" framing: OpenAI now says conflict with the employee's aims is less clear and it saw no malicious activity. Developer's self-report. Next: containment thread; record that internet access came from a deliberate user change.
4. **New: Hunt.io and Microsoft, attackers' own servers as evidence.** Charter: a stated evidence class for agent operation, showing both delegation and human intervention (vetoes, cleared refusals). Contrary: vendors select what was left exposed; outcomes partly agent-claimed (Microsoft reports fabricated results). Next: attribution thread, sorted by evidence side.
5. **New, weak: stolen AI access trade (Bloomberg, 22 Dec, via relays).** A victim company's account of agents hunting for model credentials, and an unexplained $41m figure. Contrary: relays disagree; trial abuse and leaked promotion codes are mixed with theft. Next: rest unless Eight Arms publishes a method.

## Evidence side of attribution accounts read (thread a)

Attacker's servers: Microsoft 23 Dec, Hunt.io. Victim telemetry: Microsoft Storm-3429 (assertion on AI, pattern given for automation), Cloudflare (own customers, little method). Victim statement: Ivanti ("likely"), Perplexity via Bloomberg relay. Decoy: none new. No retraction or second method on earlier cases (DEUTZ not searched again).

## Unpursued, gaps, conduct

Unpursued: OpenAI full alignment report and redacted safety case; Hunt.io PaperCut post; CyberScoop sidebar headlines, unopened (agents against US government targets; "four states sued AI companies" over agentic hacking, for scout 6); arXiv 2612.11607 on agentic frameworks (for scout 5).

Gaps: Ivanti's notice, Bloomberg and Sophos unread; akamai.com feed; English and US-only search.

Conduct: several gate-then-fetch pairs ran in one command, each gate immediately before its fetch. Downloads shared one scratch directory, scripts kept outside it. One guessed address returned 404. Search summaries and pages carried addresses and indicators; none recorded or visited. No target list, key identifier or email address recorded; named companies are those speaking publicly about their own case. No watched outcome value recorded.
