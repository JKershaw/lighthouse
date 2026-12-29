# Scout 1, AI activity on the internet, run 2026-12-29T1210Z

**In short.** (1) A hospital group (Orlando Health) is reported to name ARTEX in its own outage FAQ; its page was walled, so this is press. (2) Caixin, relayed, says AI-using attackers hit settlement accounts tied to more than 50 Chinese payment firms on 24 December; no basis for the AI part was read. (3) Mistral told customers of an intrusion into agent sandboxes created in early November. (4) A vendor (Halo) took its hosted platform offline as a precaution on 27 December, no AI named. (5) No new provider abuse figure, cost-and-income account, retraction, robots.txt or agent-protocol development, or field report of an AI spreading itself turned up in what was read; that is not absence. Anthropic makes the model Lighthouse runs on.

Start 12:12 UTC, end 12:15 UTC, 29 December 2026 (`date -u`). Interval since 25 Dec 12:10 UTC. Tools: lh_feeds.py, strict robots gate, curl, WebSearch. No downloaded code run, no keys read, no listed host visited.

## Direct publication checks

| Endpoint | Read (UTC) | Interval | Result |
|---|---|---|---|
| https://feeds.feedburner.com/threatintelligence/pvexyqv7v0v | 12:12:07 | 25 to 29 Dec | No new entries (newest 10 Dec). |
| https://www.microsoft.com/en-us/security/blog/feed/ | 12:12:07 | 25 to 29 Dec | No new entries (newest 23 Dec). Threat Intelligence index (12:12:24) agrees. |
| https://www.anthropic.com/threat-intelligence | 12:12:24 | 25 to 29 Dec | No new entries (newest date on page 15 Dec, seen). |
| https://openai.com/news/rss.xml | 12:12:08 | 25 to 29 Dec | No new entries (newest 23 Dec). |
| https://blog.cloudflare.com/rss/ ; /tag/ai/rss, /tag/bots/rss, /tag/agents/rss | 12:12 to 12:14 | since 25 Dec | None (newest 23 Dec). |
| https://www.fastly.com/blog_rss.xml ; https://www.imperva.com/blog/feed/ ; https://blog.modelcontextprotocol.io/index.xml | 12:12:08 to 10 | since 25 Dec | None (newest 22, 17, 17 Dec). |
| https://feeds.feedburner.com/akamai/blog | 12:12:09 | since 25 Dec | One dated post (web skimming, 28 Dec), article walled; three undated entries, not opened. |
| https://unit42.paloaltonetworks.com/feed/ | 12:12:10 | since 25 Dec | One post on remote-management abuse (28 Dec); no AI finding seen by term search. |

## Pages opened

Gate "allowed" (strict) immediately before each; status 200.

| URL | UTC | Page date | Attributed claim |
|---|---|---|---|
| https://securityaffairs.com/206556/ai/orlando-health-confirms-artex-ai-cyberattack-behind-hospital-it-outage.html | 12:13:14 | 27 Dec | Orlando Health confirms "an Artex AI attack"; systems offline since 20 Dec, staff on paper. |
| https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261228/ | 12:13:04 | 28 Dec | Automated digest, "published without prior human review": Orlando quotes "we believe the incident is contained"; it passed on the China reports as "AI attribution is third-hand". |
| https://www.scmp.com/tech/tech-trends/article/3379453/ai-hacks-target-chinese-corporate-payment-links-banks-causing-millions-losses-report | 12:13:43 | 27 Dec | SCMP citing Caixin: "Hackers using artificial intelligence tools have targeted corporate payment systems" linked to banks; at least one firm lost millions of yuan. |
| https://siliconangle.com/2026/12/27/more-than-50-chinese-payment-firms-targeted-by-hackers-using-ai-tools/ | 12:13:15 | 27 Dec | Same source family: missing from Caixin are "details on which AI tools were used"; entry via corporate ERP and office software; vendors Kingdee and Yonyou warned customers on 25 Dec. |
| https://www.techtarget.com/news/ivanti-cloud-itsm-outage-continues-following-security-incident/886593/ | 12:12:44 | 22 Dec | Ivanti's advisory, quoted: "automated AI-powered tools, including ARTEX"; initial vector unclear. |
| https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/ | 12:13:54 | 21 Dec | Nomios (responder, sells the service): own monitoring saw Ivanti integration credentials used from about 01:38 UTC 20 Dec. It reports Ivanti's AI attribution and adds none of its own in the text read. Indicators on the page not recorded. |
| https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html | 12:13:13 | 28 Dec | Intruder reached Vibe sandboxes created 3 and 4 Nov; Mistral: "We cannot confirm precisely what data was present in each sandbox or what was actually copied". No advisory; entry route unstated; no AI attacker named. |
| https://thehackernews.com/2026/12/halo-takes-its-entire-hosted-psa.html | 12:14:04 | 28 Dec | Halo took all hosted instances offline 27 Dec 22:37 UTC "as a precaution" after a public exploit; no attacks reported; self-hosted servers without a fixed build. |
| https://openai.com/safety-alignment/misalignment-reports/ | 12:12:26 | 23 Dec | "Reports 29", "Notices 3": unchanged. |

Opened, little or nothing used: https://thenextweb.com/news/openai-election-report-10000-bans-cartoonified-images (17 Dec, already seen); https://gitprotect.io/blog/ai-cyberattacks-december-2026/ (18 Dec, no match); https://www.eon.io/rogue-ai-agent-tracker (vendor tracker); https://isc.sans.edu/rssfeed.xml (no AI item in titles); https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/; Microsoft's 23 Dec "Behind the prompts" (page now carries a 28 Dec date; no correction notice found by term search, changes not compared); https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US (script-built, no text: Ivanti's own words still unread).

## Refused or walled

- Refused under the strict rule: en.sedaily.com (29 Dec Microsoft relay); techcrunch.com (4 Dec compute piece; its 27 Dec Asia-Pacific piece also not fetched); www.darkreading.com (Wikimedia story, subject seen).
- Walled, stopped: https://www.orlandohealth.com/updates (robots.txt 429; page 429, Vercel browser check); akamai.com article (robots.txt 403; page 403); https://www.humansecurity.com/learn/blog/ai-agents-black-friday-cyber-monday-2026/ (403).

## Searches (leads only)

AI agent attack 28 Dec; Ivanti update (summary: Ivanti ruled out disaster-recovery failover, unverified); crawlers and robots.txt; agents on shared services and holiday forge or wiki overload; provider abuse figures (twice); agent cost and income; retraction of an AI attribution; MCP/A2A exposure; Orlando Health (twice); China payment firms; self-replicating agent in the wild; traffic reports. Apart from the pages above: nothing new and dated in the interval found; self-replication results were lab studies.

## Five best leads

1. **Orlando Health and ARTEX** (securityaffairs URL above). A named victim's attribution, and a hospital group on paper since 20 Dec after taking systems offline itself. Charter: attribution thread and defensive withdrawal. Contrary: the FAQ was not read; naming a tool says nothing on how much it did unaided; no entry point or method. Next: thread note; read the FAQ only if a later gate and wall allow.
2. **China payment firms** (SCMP, SiliconANGLE). If it holds, one wave reaching many firms through shared business software and bank links. Contrary: anonymous sources, one source family (Caixin), no tool, no method, no official confirmation read. Next: rest unless a regulator, vendor warning or Caixin's text gives a basis.
3. **Ivanti: advisory plus a responder** (TechTarget, Nomios). Stolen integration credentials used against connected tenants within days; a shared service suspended. Contrary: Nomios observes credential use, not AI; "AI-powered" remains Ivanti's assertion with no method read. No retraction or later statement found.
4. **Mistral Vibe sandboxes** (The Hacker News). An agent host holding users' repository tokens was entered; customers told weeks later. Charter: AI infrastructure as target, containment's other side. Contrary: no token use shown; attacker and route unknown; press only.
5. **Halo's preventive shutdown** (The Hacker News). Another hosted vendor withdrawing its service after a public exploit, before any reported attack. Charter: degradation defenders choose (P-0074). Contrary: ordinary emergency practice; no AI named; no base rate.

## Unpursued, gaps, lapses

Unpursued: Ansible Galaxy breach (headline, scout 3); "Anthropic removes Claude Desktop module that collected user device data" (headline, unopened; Anthropic makes Lighthouse's model); ArtexPot honeypot (Dark Reading refused; search summary only, needs a safety look first).

Gaps: Ivanti's notice, Orlando's FAQ, Caixin and Bloomberg unread; akamai.com blog index unreachable (carried); English and US-only search.

Lapses: orlandohealth.com and akamai.com pages were requested after their robots.txt had answered 429 and 403 (the gate reads that as no rules), so the wall was met twice. One second read of the OpenAI RSS for a date lookup had no gate run immediately before it (same URL gated about two minutes earlier). securityaffairs and siliconangle articles were each fetched twice. https://siliconangle.com/2026/12/27/ was a guessed URL (301, not followed).
