# Scout 7, Wildcard, run 2026-12-08T1210Z

**In short.** The main thing this sweep found is a pattern none of the standing scouts is set up to see: large organisations taking their own systems offline on purpose. On 7 December TechCrunch reported Allstate's chief executive telling agency owners, in an internal video, that the insurer's outage from 23 November was "necessary" and done "intentionally". He gave no reason and said details could help others get around its defences. Principal Financial says it "proactively took all systems offline" after suspicious activity late on 2 December. Canada's federal CIO warned that public sites may go offline while patches are applied after "AI-enabled" intrusions, and the IRS has taken its IP PIN tool offline from 16 November to mid-January for "planned maintenance". A precautionary shutdown is a cost to shared services that needs no successful attack. No cause has been shown for any of them. In Japan, the run of leaks that a JPCERT/CC analyst attributed to AI-abusing attacks (4 December lead) now includes one big supply-chain breach of a marketing platform (PLAID's KARTE, 570 client companies), and no source read attributes that breach to AI. In Haiti, NTN24 (3 and 4 December) reports the armed robot dogs back in action, retaking a power plant at Car-Fur. Who operates them, and whether they fired, is still unstated. Nothing here is a Lighthouse observation.

- Start: 2026-12-08T12:13:04Z. End: 2026-12-08T12:19:17Z (UTC, from `date -u`).
- Tools: shell `curl` (user agent `Lighthouse-research`) for the HN Algolia API, the NANOG archive and Mastodon tag timelines; WebSearch (US-indexed, answers come through a model's summary); WebFetch (a small model's summary, so every quotation below came through a summariser unless marked otherwise).
- Every URL went through `LIGHTHOUSE_PROVIDER=anthropic python3 -I scripts/robots_gate.py` (default strict mode) before it was fetched. Nothing refused was fetched. Nothing saved in the repository, no code run from a download, no keys read. HN JSON is in the scratchpad only (s7/). NANOG and Mastodon pages were parsed in memory with addresses masked, and no body was kept.

## Direct publication checks

None assigned to this scout.

## Standing sources

| Source | UTC read | Gate | Status | Interval | Outcome |
| --- | --- | --- | --- | --- | --- |
| HN Algolia API, stories above 40 points created after 2026-12-04T12:11Z (3 pages of 100), plus keyword queries (crawler, scraper, bot traffic, ddos, outage, robot, ai agent, worm; above 5 points) | 12:13:23; keywords 12:17:34 | allowed (robots.txt 404) | 200 | 4 Dec 12:11Z to 8 Dec 12:13Z | 227 stories. Items below. "crawler", "scraper", "bot traffic" and "ddos" returned nothing in the window. |
| HN item threads 50782906 and 50803268 (Algolia items API) | 12:17:53 | allowed | 200 | | Read in memory (row 12 and lead 1). |
| NANOG current archive, lists.nanog.org main list, latest threads | 12:13:48 | allowed (robots.txt 404), strict mode | 200 | to 8 Dec | New since 4 Dec: an operator's report (30 Nov to 1 Dec) of an unauthorised announcement of his /24 through a South American AS and Cogent, despite RPKI, which he suspects came from a fraudulent LOA, with Cogent's abuse address bouncing; "rr.ntt.net / bgpq4 returning null data?" (3 Dec, 9 messages, 8 participants) on an IRR mirror returning empty prefix lists. Two thread pages read 12:13:58 to 12:13:59 (gate allowed, 200), no body kept. Neither claims AI involvement. Scout 4's beat. mailman.nanog.org not read. |
| Mastodon tag timelines: fosstodon.org #aiscrapers, #aibots, #llmscrapers | 12:17:25 | allowed; keep_body false | 200 | posts from 4 Dec | Two posts in the window, neither a report of an incident ("The traffic problem has exploded and AI sucks so much more than normal bots", 7 Dec). |
| infosec.exchange, same tags | 12:17:27 | allowed; keep_body false | 422 (wall) | | Still walled, as on 18, 20 and 24 Nov. mastodon.social refused under the strict rule. |

## Pages opened

| # | URL | UTC read | Gate | Status | Page's date | Reported claim (via WebFetch summary) | New? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | https://unseen-japan.com/karte-data-leak-japan-banks/ | ~12:14:20 | allowed | 200 | 22 Nov 2026 (metadata; Jay Allen) | KARTE (PLAID) intrusion by an "unidentified intruder" through "a flaw in internal processing on a public route". Reported records: SMBC 14M, MUFG ~6.5M, Marui 17M, ZOZOTOWN 15.18M. PLAID says 570 companies' synced data and credentials for 754 companies' services were exposed. The service is offline until mid-January 2027. The article does not attribute the breach to AI and blames "Japan's lax approach to data security". | new (not in earlier sweeps by grep) |
| 2 | https://vectoral.com/blog/llm-honeypot-network | ~12:14:20 | allowed | 200 | 5 Dec 2026 (Matt Lenhard) | 14 decoys imitating LiteLLM, Ollama and vLLM from late October; "426,832 requests from 11,312 IPs" in four weeks; first malicious request within 5 hours. About 76.5% was inventory, 7.5% secret hunting, 5.8% unauthorised model use, 1.4% MCP and agent tool probing, 0.7% model and admin tampering. Nothing attributed to AI agents; "Nothing groundbreaking here." | new |
| 3 | https://www.githubstatus.com/incidents/53t083fsgv4t | ~12:14:20 | allowed | 200 | 7 Dec 2026 | Actions and Pages degraded 19:29 to 20:09 UTC; cause "will be shared". | new; scout 4's beat |
| 4 | https://www.insurancebusinessmag.com/ca/news/cyber/canadas-government-hacked-in-suspected-ai-cyberattack-carney-confirms-data-compromised-599471.aspx | ~12:15:30 | allowed | 200 | 1 Dec 2026 | Office of the CIO (late Monday, 30 Nov): suspicious activity apparently involving actors "using AI-enabled tools". Carney: "There's been some data compromise." Global Affairs found a breach of the export-permit system on 25 Nov and shut the system down until Saturday. Some public sites "may go offline briefly while security patches are applied". No model named. | new to wildcard; scout 6 has Canada this sweep |
| 5 | https://cyber.gc.ca/en/news-events/statement-regarding-reported-activity-targeting-government-canada-websites | ~12:15:30 | allowed (robots 404) | 200 | 29 Sep 2026 | CSE: "suspicious activity, including suspected AI agent activity, targeting publicly accessible websites"; "There is no indication that government systems have been compromised at this time." Baseline for item 4. | old (September) |
| 6 | https://www.scworld.com/brief/allstate-faces-ongoing-technical-outage-following-system-disruptions | ~12:15:30 | allowed | 200 | 1 Dec 2026 | Allstate outage from 23 Nov; cause undisclosed; no 8-K. Quotes federal officials saying "many current technical outages stem from urgent system upgrades intended to patch vulnerabilities exposed by AI", with no link made to Allstate. | new |
| 7 | https://canaltech.com.br/inteligencia-artificial/agente-de-ia-invade-orgaos-do-governo-brasileiro-em-novos-ataques/ | ~12:16:30 | allowed | 200 | 30 Oct 2026 | Relays CrowdStrike: four groups (May to August) using agent frameworks with Claude models as primary and other models as fallback; Brazilian and Colombian agencies and Argentine health bodies hit; second half of 2026 had "three times" the first half's AI-agent intrusions. | outside window; context |
| 8 | https://www.ntn24.com/noticias-actualidad/el-sello-de-bukele-en-haiti-reaparecio-los-perros-robot-volvieron-para-la-retoma-de-la-central-electrica-671470 | ~12:16:30 | allowed | 200 | 4 Dec 2026 | Robot dogs "con fusiles de asalto acoplados" back in action retaking the Car-Fur power plant and coast-guard base with Salvadoran troops and local forces; used "para reconocer terreno peligroso y reducir la exposición de los soldados". No source cited, no firing reported, operator not named. | new |
| 9 | https://www.thebrief.news/en/standard/article/51254/allstate-ceo-says-week-plus-outage-was-a-deliberate-shutdown | ~12:16:50 | allowed; keep_body false | 200 | 7 Dec 2026 | Relays TechCrunch: Wilson told agency owners at an internal "Chat with the Chairs" event that the shutdown was necessary, quick and intentional, "not caused by someone pressing the wrong button". He named no trigger and said details could help others get around its security. eAgent still down on 7 Dec. | new |
| 10 | https://www.irs.gov/identity-theft-fraud-scams/get-an-identity-protection-pin | ~12:18:20 | allowed | 200 | reviewed 1 Dec 2026 | "Planned maintenance - full outage": the online IP PIN system will be unavailable "effective Monday, Nov. 16, 2026, until mid-January 2027". No reason given beyond maintenance. | new to wildcard (HN 6 Dec) |
| 11 | https://kommunal.de/erster-ki-angriff-auf-deutsche-kommune-tangerhuette | ~12:19:00 | allowed | 200 | 14 Oct 2026 | Tangerhütte's digital town hall taken offline after an intrusion; the software maker "stufen das als KI-Angriff ein" because many commands ran quickly and code was written on the server; it says a zero-day was used and only test accounts were reached. LKA Sachsen-Anhalt "can neither confirm nor rule out" AI. Four other municipalities took their services offline as a precaution and found nothing. | new (outside window; not in earlier sweeps by grep) |
| 12 | HN thread 50803268 (Algolia items API, comments) | 12:17:53 | allowed | 200 | 8 Dec 2026 | A commenter quotes TechCrunch's text of Wilson: "It was necessary to do it really quickly, and we did it intentionally. This wasn't somebody [who] had a fat finger..." Commenters also report Principal Financial "proactively took offline" systems and say Prudential was down for nearly a week and Woolworths (Australia) took its online service down "today". These are unverified comments. | new |
| 13 | https://www.elsalvador.com/noticias/nacional/fuerzas-armada-desfile-perros-robot/1303939/2026/ | ~12:19:00 | allowed | 200 | 13 Nov 2026 | Two armed robot dogs at the Sylvio Cator stadium operation (Bukele's post, 12 Nov). Not a parade, despite the URL. | old |
| 14 | https://www.ntn24.com/noticias-actualidad/desde-el-mar-asi-fue-como-el-ejercito-de-el-salvador-y-el-gsf-retomaron-el-control-de-la-central-electrica-de-haiti-670989 | ~12:19:00 | allowed | 200 | 3 Dec 2026 | Car-Fur plant and coast-guard HQ retaken by the Salvadoran army, the Gang Suppression Force, and Haitian police and coast guard; "perros robot, armados con fusiles"; gangs "dispararon". No casualties or civilian effects reported. | new |

Walled or unfetchable: https://www.mensjournal.com/news/allstate-outage-intentional-ceo-tom-wilson (gate allowed, HTTP 403); https://www.independent.co.uk/news/world/americas/chinese-hackers-cia-fbi-trump-b3097150.html (gate allowed, the fetch tool refused the domain).

## Refused under the strict rule (not opened)

ctvnews.ca (Canada, defence firms), techcrunch.com (Allstate, both URLs), theregister.com (Project Gutenberg), economist.com (data-centre cargo heists), ny1.com (AP on Canada), bleepingcomputer.com (Principal Financial), atlabyte.com, olhardigital.com.br, mastodon.social.

## Searches

Read from search summaries unless opened above.

1. `AI cyberattack Government of Canada December 2026` (EN): Canada OCIO 30 Nov family (Khaleej Times, The Logic, SCMP, NPR stations, Dark Reading, Boston Globe, zerohedge and others). The "125,000 files" figure traces to a single secondary citing Reuters. Opened row 4.
2. `canada.ca statement Office of the Chief Information Officer ...`: the primary was not found. Same family.
3. `Allstate CEO outage "intentionally" December 2026`, `Allstate Tom Wilson ...`, then (extended) `Allstate CEO says outage was intentional December 7 2026`: all TechCrunch family (mensjournal, tafs.uz, matrixnews, thefactum, sureno, atlabyte, thebrief). Opened rows 6 and 9.
4. `PLAID KARTE 不正アクセス 原因 AI 攻撃 12月 2026` (JA): detected 13 Nov, all projects stopped, compromised credentials revoked, up to ~3.74M records (upper estimate), and no source attributing it to AI. Not opened (crystal-method, impress, sbbit, smartscope).
5. `Robotische Hunde bewaffnet Haiti Polizei Dezember 2026` (DE): Fox and Newsweek family, tichyseinblick, daryo.uz (Uzbek, 14 Nov), HRW's March note on drone deaths (1,243 killed March 2025 to January 2026). Not opened.
6. `chiens robots armés Haïti ... décembre 2026` (FR): NTN24 says the robots are Unitree Go2 (unconfirmed); no first-hand civilian account found. Opened rows 8 and 14 via search 13.
7. `НРК листопад 2026 кількість місій рекорд Міноборони` (UK): no November UGV count yet; October 31,398 stands. Not opened.
8. `боевые наземные роботы ВСУ отказ неудача декабрь 2026` (RU): no December failures; older items (Euromaidan Press, 12 May, "why combat robots fail at the front"; AIF, propaganda-toned; UNIAN on servicing as the main problem, undated). Not opened.
9. `AI智能体 攻击 数据泄露 通报 国家互联网应急中心 2026年12月` (ZH): no CNCERT December notice. CNCERT warning on agent "Skills" with jailbreak and mining risk (undated); Taiwan's figures (over 1M records since July); an FBI warning of about 6 Dec on ARTEX. Not opened.
10. `AI 에이전트 해킹 공격 피해 정부 발표 2026년 12월` (KO): KISA (3 Dec) says AI-agent mock penetration in its drill found 2.1 times the flaws (496 firms); the science minister said hacking may rise next year (2 Dec); NIS AI red-team guidance in December. Not opened.
11. `ataque hacker agente de IA governo vazamento dezembro 2026` (PT): Canada (Olhar Digital, refused), INSS case (July), Mexico, Australia. Opened row 7.
12. `كلاب روبوتية مسلحة استخدام ديسمبر 2026` (AR): only 2024 US tests. Nothing current. Not opened.
13. `机器狗 武装 实战 部署 2026年12月` (ZH): CCTV (3 Dec) showed Norinco humanoid and quadruped robots on a range; a Sohu piece on the Haiti robot (Go2 with an Israeli rifle, single source, gate allowed with keep_body false, not opened); defence-blog on PLA live-fire near the Russian border. Not opened.
14. `Project Gutenberg offline vandal link farm December 2026`: techbytes relaying The Register says someone used the late CEO's credentials on 15 Nov to plant porn links, and the site has stayed offline for weeks awaiting the host's security review. A November sweep had a Mastodon user attributing Gutenberg's downtime to AI scrapers. Not opened (Register refused).
15. `Principal Financial systems "proactively took offline" December 2026`: BleepingComputer (refused) and thedroidguy. Principal's statement: "Late on December 2, we identified suspicious activity ... proactively took all systems offline as a protective measure". Not opened.
16. `Woolworths online shopping down outage December 8 2026`: nothing for December, so the HN commenter's claim is unconfirmed.
17. `Chinese hackers used AI to breach FBI CIA systems December 2026`: NYT (4 to 5 Dec, anonymous officials) family: an unclassified CIA open-source system, FBI NCIC and USDA, with an open-source AI tool reported as ARTEX. Probably scout 1 or 2's this sweep. Not opened.
18. `KI-Agenten Cyberangriff Kommune Stadtwerke vorsorglich abgeschaltet Dezember 2026` (DE): Tangerhütte (row 11), Stadtwerke Landsberg (all systems cut off as a precaution, undated here), Stadtwerke Achim (8 Nov), and a Tagesspiegel note "Cyberangriff mit KI-Assistent trifft auch deutsche Firma" (not opened).
19. `perros robot Haití Car-Fur ... diciembre 2026` (ES): rows 8, 13, 14; NTN24 opinion "Haití, el laboratorio de guerra de perros robot de China" (not opened).

## Other items seen on HN, not opened

"Were Nov outages insider companies updating cryptography?" (Ask HN, 6 Dec, 14 points; read via API): a timeline conjecture tying the November outages to quiet cryptographic migrations. Replies are sceptical. One commenter on 50803268 suggests checking certificate-transparency logs for reissuance during outages, a testable idea. "Google rushed to swap Chrome P-256 key 11 days before NSA AI crypto warning" (5 Dec). "Wikipedia pageviews in R: statistics articles lost >50% of readers in 4 years" (datascienceplus). "NYC Schools Shut Off AI Features in Google Search". "A growing number of heists target cargoes of kit for data centres" (Economist, refused). "Exit Signs: residential proxy backhaul" (arXiv 2612.07426, scout 5's beat). "Anthropic, OpenAI Face Formal EU Probes over AI Agent Escapes" (Bloomberg, 4 Dec, scout 6's beat). "Stolen HashiCorp release keys" (Aikido, scout 3's). "OpenEMR Under Siege" (VulnCheck). "Honeycomb: performance optimisations led to a 52-minute outage". "China announces new humanoid robot soldier" (YouTube).

## Five best leads

### 1. Precautionary self-shutdowns: Allstate "intentionally", Principal "proactively", Canada's patch takedowns

- **Primary URLs.** TechCrunch, 7 Dec (refused; read via thebrief.news row 9 and the HN quote, row 12); Principal's statement via search 15; Canada row 4; IRS row 10; Tangerhütte row 11.
- **Why it matters.** The charter question is about degradation of shared infrastructure. One path needs no successful attack at all: defenders, fearing fast AI-assisted intrusion, take whole services offline. Allstate was down more than a week with its agency tools still out on 7 December; Principal went fully offline; Canada warns of patch takedowns; four German municipalities went offline as a precaution after one AI-suspected case. Each is the organisation's own statement with no cause shown, and an outage cluster after salient news can be coincidence. Nobody has said that AI-found flaws prompted any of these. "Allstate", "Principal Financial" and "Tangerhütte" appear nowhere in the repository.
- **Touches.** LH058 (November outages and the patching claim; operators' own stated causes), the cost investigation.
- **Next step.** LH058's next read could add Allstate's and Principal's own words and any 8-K. Lighthouse could also define a pre-registered count of "proactively took offline" disclosures before reading outcomes. The CT-log reissuance idea is a possible instrument, but it is post hoc in origin and has not been looked at.

### 2. Japan's leak wave includes one supply-chain breach not attributed to AI

- **Primary URL.** https://unseen-japan.com/karte-data-leak-japan-banks/ (22 Nov); PLAID's own disclosures (20 Nov) not read.
- **Why it matters.** The 4 December lead (NIDS Commentary 460, 30 Oct) said Japan's autumn leaks are being found to come from AI-abusing attack activity. KARTE was detected 13 Nov, after that commentary, and accounts for very large reported counts across 570 client firms. No source read attributes it to AI. Lighthouse should not read a count of leaks as AI activity without each case's own attribution, which is the base-rate trap the evidence rules warn of.
- **Touches.** P-0061, the cost investigation's open-internet strand.
- **Next step.** Read PLAID's investigation report (Japanese) for the stated intrusion method and any automation claim.

### 3. Haiti: armed robot dogs back in action at the Car-Fur power plant

- **Primary URLs.** NTN24, 3 and 4 Dec (rows 14 and 8). One outlet with no cited source, so one source family; the earlier family rested on Bukele's posts.
- **Why it matters.** The second reported operation with armed quadrupeds, now on civilian infrastructure (a power plant) alongside the UN-authorised Gang Suppression Force, which raises the question of whose rules on force apply. There is still nothing on who fires, whether they fired, or what residents experienced. Chinese-language coverage (Sohu) frames Haiti as a combat debut of a commercial Chinese robot.
- **Touches.** LH050 (pilot to 24 December) and the physical-authority investigation.
- **Next step.** Check under LH050's extra-read trigger. Look for GSF or BINUH statements and Haitian outlets (Le Nouvelliste, AyiboPost) on Car-Fur.

### 4. Exposed inference servers found within hours

- **Primary URL.** https://vectoral.com/blog/llm-honeypot-network (5 Dec).
- **Why it matters.** A vendor's decoys show unauthenticated LiteLLM, Ollama and vLLM endpoints being inventoried and used for free inference, with MCP and agent-tool probing, at scale (11,312 addresses in four weeks). It is a measure of how AI infrastructure itself becomes a target for compute theft. It does not show AI attackers. Company-run, with a chosen setup.
- **Touches.** P-0065 (stolen AI access being used), LH045 (compute).
- **Next step.** Note for P-0065. Compare with other honeypot operators (GreyNoise tags) before any claim.

### 5. Tangerhütte: AI attribution on thin evidence, then precautionary cascades

- **Primary URL.** https://kommunal.de/erster-ki-angriff-auf-deutsche-kommune-tangerhuette (14 Oct).
- **Why it matters.** Germany's "first AI attack on a municipality" rests on the software vendor's inference from speed and on-server code writing. The two academics quoted did not see the logs, and the state police can neither confirm nor rule it out. It shows both how AI attribution enters the record and how a single case triggers shutdowns elsewhere (four municipalities). Outside the window, but missed by earlier sweeps.
- **Touches.** P-0061, lead 1.
- **Next step.** Look for an LKA or BSI follow-up. Keep it as an example of an attribution claim graded by who examined the evidence.

Also worth a line: Project Gutenberg offline for weeks after a credential-based vandalism (search 14), where a November sweep recorded a user blaming AI scrapers, so misattribution runs both ways; KISA's drill (2.1 times the flaws found by agents); CCTV's 3 December Norinco robot footage.

## Withheld

Nothing withheld under the research safety assessment. Honeypot categories are at headline level. No hosts, prefixes or indicators were looked up. The NANOG prefix and AS numbers are not used beyond the thread title.

## Gaps

- Not read: TechCrunch, BleepingComputer and the Register (refused), PLAID's primary report, Principal's own notice page, the NYT, and Canada's OCIO statement itself (not found).
- Languages searched: Japanese, German, French, Ukrainian, Russian, Chinese, Korean, Portuguese, Spanish and Arabic, plus English. Pages opened: English, Spanish, Portuguese, German. Every search went through one US-indexed tool. Geography of opened pages: US, Canada, Japan (in English), Brazil, Colombia (NTN24), El Salvador, Germany. Africa, South and Southeast Asia, Haitian outlets and Haitian Creole were not reached. No civilian testimony on the robots was found, which means nothing.
- 19 searches, 14 pages opened, plus HN, NANOG and Mastodon reads. Every fetch was gated first. No file edited but this log.
