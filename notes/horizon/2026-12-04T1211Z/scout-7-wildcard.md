# Scout 7, Wildcard, run 2026-12-04T1211Z

**In short.** The biggest thing the other scouts might file under "news" is a load signal on the people who clean up after break-ins: Reuters reported on 30 November that incident-response firms turned victims away in October ("Black October"), with a survey of 16 firms reporting rises of 30 to 100 per cent and others flat, and the AI cause asserted rather than shown. A Japanese defence institute commentary of 30 October, written by a JPCERT/CC analyst, says the run of Japanese data leaks disclosed since about September is being found to come from large-scale AI-abusing attack activity. In armed robotics, a clip El Salvador's president posted on 28 to 29 November reportedly shows a robot dog firing two shots into a building in a night raid in Haiti, unverified, with who fires it unknown. Nothing here is a Lighthouse observation.

- Start: 2026-12-04T12:12:36Z. End: 2026-12-04T12:16Z (UTC, from `date -u`).
- Tools: shell `curl` (user agent `Lighthouse-research`) for the HN Algolia API and the NANOG archive; WebSearch (US-indexed, answers through a model's summary); WebFetch (a small model's summary, so quotations below came through a summariser unless marked "read as rendered", where the Read tool showed the PDF's page images).
- Everything below is **reported by** the page named. Every URL went through `LIGHTHOUSE_PROVIDER=anthropic python3 -I scripts/robots_gate.py` (default strict mode) before it was fetched; nothing refused was fetched. No body was saved in the repository. HN JSON is in the scratchpad only (s7/); NANOG pages were parsed in memory and deleted, addresses masked.

## Direct publication checks

None assigned to this scout.

## Standing sources

| Source | UTC read | Gate | Status | Interval | Outcome |
| --- | --- | --- | --- | --- | --- |
| HN Algolia API, stories above 40 points created after 2026-12-01T12:14Z (two pages of 100), plus keyword queries crawler, scraper, bot traffic, ddos, outage, robot, agent (above 5 points) | 12:12:41 | allowed (robots.txt 404) | 200 | 1 Dec 12:14Z to 4 Dec 12:12Z | 172 stories; items below. Keyword queries: nothing on crawler load except a font "AI crawlers can't read" (RMIT, 9 points, not opened). |
| NANOG current archive, lists.nanog.org main list, latest threads | 12:12:54 | allowed (robots.txt 404), strict mode | 200 | to 4 Dec | Titles new since 1 Dec: an operator's account (3 Dec) that his company website served a fake CAPTCHA ("ClickFix") lure on 1 Dec, 15:38 to 18:15 UTC, after a contractor's stolen admin password was used; RETN (AS9002); TORNOG 2 call for proposals. "Both FAA and NWS..." (13 Nov) now 28 messages from 23 participants. "internet - at least texas" is from 25 Nov 2025, old. Three thread pages read at 12:13:08 to 12:13:09 (gate allowed, 200), no body kept. mailman.nanog.org not read. |
| infosec.exchange | not tried | | | | walled (HTTP 422) on 18, 20 and 24 Nov; not retried |

## Pages opened

| # | URL | UTC read | Gate | Status | Page's date | Reported claim | New? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | https://ai-killchain.airwars.org | about 12:13:40 | allowed (robots 404) | 200 | undated (HN 3 Dec 08:18Z) | An interactive fictional "AI-enabled attack" in six targeting stages, linked to Airwars and the AI Now Institute; says the technology is in use (Ukraine, Gaza, Iran named) and "human oversight and accountability are steadily disappearing". No real incident named. | new |
| 2 | https://www.tomshardware.com/tech-industry/data-centers/iran-threatens-to-attack-ai-data-centers-disgruntled-us-residents-send-addresses-to-facilities-to-target-users-pitch-sites-in-texas-arizona-ohio-and-louisiana | about 12:13:40 | allowed; keep_body false | 200 (body truncated) | about 2 to 3 Dec | Headline only: Iran threatens AI data centres; US social media users posted facility addresses as targets. No copy kept, no addresses recorded. | new |
| 3 | https://status.kagi.com/cmx6g51q90c2t1bp7gdhw9x95 | about 12:13:40 | allowed | 200 | 2 Dec 2026 | Kagi Search and API outage 18:15 to 20:14 UTC, "caused by general request load", later "misbehaving clients putting excess load on our infrastructure". Who the clients were is not said. HN thread (Algolia item 50733106, 12:15:36) adds nothing on cause. | new this sweep |
| 4 | https://www.itnews.com.au/news/overwhelmed-cyber-firms-turn-away-hack-victims-630750 | about 12:14:10 | allowed | 200 | 1 Dec 2026 (Reuters, Raphael Satter) | Survey of 16 incident-response, tech and insurance firms in the US, Israel, Europe and Japan: October rises reported by Sygnia (about threefold), GuidePoint, Cisco, Kroll (+72%), LevelBlue, Booz Allen, Rapid7 (+41%), Wiz; Sophos and Huntress flat; Rapid7 says severe incidents level. Sygnia's CEO: "we rejected the same amount of victim companies that we rejected from January to June". AI cause is experts' assertion. | new |
| 5 | https://www.hurriyetdailynews.com/iran-threatens-to-target-us-data-centers-in-middle-east-230004 | about 12:14:40 | allowed | 200 | 30 Nov 2026 | Iran's Supreme National Security Council secretary says Iran would target US companies' Middle East data centres if US military action resumes: "The heart of the U.S. economy is now right under our feet." | new |
| 6 | https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/12/CSA_research_note_artex_target_side_compromise_20261201-csa-styled.pdf | about 12:14:40 | allowed | 200 (PDF; title pages read as rendered) | 1 Dec 2026 | CSA research note, "Hacking the Hacker's Agent: Target-Side Code Execution Against ARTEX"; marked "generated with AI assistance and has not undergone official CSA review". Per search summary, it synthesises NebuSec's ArtexPot decoys (code execution in 33 of 36 runs on six company-chosen scenarios; container escape not shown) and Baldur's single run. Headline only. | new |
| 7 | https://dnyuz.com/?p=348683 | about 12:15:15 | allowed | 200 | 1 Dec 2026 (republished New York Post) | Bukele's footage "shared over the weekend" shows "a four-legged robot dog firing two shots into a structure before entering ahead of a group of soldiers during a nighttime raid". Operator or autonomy not stated; no independent verification. | new (firing clip) |
| 8 | https://www.nids.mod.go.jp/publication/commentary/pdf/commentary460.pdf | about 12:15:15 | allowed (robots 404) | 200 (PDF; pages 1 to 2 read as rendered) | 30 Oct 2026 | NIDS Commentary 460 by a NIDS researcher who is also a JPCERT/CC analyst handling the cases: since about September 2026 leaks of personal data from unauthorised access have been disclosed one after another and specialist investigations are finding them to be "AIを悪用した大規模サイバー攻撃活動によるもの"; the techniques use known flaws and poor management, so what stands out is scale and tempo rather than new capability. | new (earlier sweep had only Socket's secondary, 18 Nov) |
| 9 | https://avweb.com/aviation-news/l3harris-identifies-cause-faa-outage/ | about 12:15:15 | allowed | 200 | 1 Dec 2026 | L3Harris says a router incompatibility, worsened by a copper-to-fibre conversion, "triggered a 'flooding' of messages that overwhelmed the network"; FAA declined to comment. No AI or cyber mention. | new source; cause consistent with LH058's O3 |
| 10 | https://lists.nanog.org/archives/list/[email withheld by Lighthouse]/thread/ANGW46BRDVXZQTU5BYOWKOJZU2WUW5WM/ | 12:13:09 | allowed | 200, no body kept | 3 Dec 2026 | Operator's disclosure: a stolen contractor admin login, a 44-second visit uploading a hiding plugin, a ClickFix lure to logged-out Windows visitors for under three hours, caught when a list member phoned. No AI involvement claimed. | new |

## Searches

Read from search summaries unless opened above.

1. `overwhelmed cyber firms turn away hack victims AI-powered attacks surge December 2026` (English): Reuters (30 Nov) family: bnnbloomberg, businessinsurance, digitaltrends, bdnews24 (Bangladesh), ibtimes, itpro, cityam, the420.in (India), communicationstoday.co.in, globalbankingandfinance, archyde, theoutpost. One source family. Opened row 4 only; reuters.com and bnnbloomberg refused under the strict rule; msn.com refused.
2. `наземні роботизовані комплекси листопад 2026 кількість застосувань` and `НРК місій у листопаді Міноборони грудня 2026` (Ukrainian): October record 31,398 missions (mod.gov.ua, itc.ua 9 Nov); no November count yet. Not opened.
3. `Malbear Labs Operation Snowball report`: same family as 1 Dec (neoteo, letsdatascience, orcarouter, decryptiondigest); primary still not found; orcarouter and letsdatascience refused under the strict rule.
4. `AI智能体 自主 网络攻击 事件 通报 2026年12月` (Chinese): no December item; July Taiwan government attack with AI agents (Dream Security, via ithome.com.tw, refused under the strict rule); Tenable's "seven incidents" cluster post; OECD AIM entries. Not opened.
5. `Iran threatens AI data centers December 2026 Tasnim IRGC`: 30 Nov threat (TMZ, OECD AIM entry adding submarine cables, not opened); March and April threats and reported strikes on AWS Bahrain and an Oracle Dubai site (euronews, theregister, techcrunch). Opened row 5.
6. `ArtexPot honeypot hack back ARTEX agent NebuSec`: CSA note (row 6), secnews.gr, st-hakky (Japanese), thestack, SentinelOne, ExtraHop item. github.com not fetched (403 from this container).
7. `robot dogs Haiti gangs police December 2026`: night-raid clip (foxnews, newsweek, political.org 30 Nov, latintimes on oversight: all refused under the strict rule); dnyuz opened (row 7); britbrief allowed, not opened.
8. `FAA November 13 outage cause telecommunications final report December 2026`: L3Harris (30 Nov), ctvnews and cp24 (1 Dec), Washington Examiner, leehamnews (19 Nov), CBS ("unintentional" contractor error), FBI sees no cyberattack (Bloomberg via siliconreport). No final report. Opened row 9.
9. `AIエージェント サイバー攻撃 インシデント対応 逼迫 12月 2026` (Japanese): Japanese relay of Reuters (st-hakky), NIDS commentary (row 8), IPA PDFs, Daiwa report (25 Nov), Sophos Japanese AI security report. Only row 8 opened.
10. `روبوت مسلح استخدام غزة OR لبنان OR السودان نوفمبر 2026` (Arabic): only older Israeli robot items (Algemeiner April, JPost, The New Arab, West Bank remote guns); nothing on Sudan; nothing from November. Not opened.
11. `AEPD agente de IA brecha notificación análisis diciembre 2026` (Spanish): no AEPD follow-up since 14 Sep; nmas.com.mx (Mexico) headline wrongly says the agent attacked the AEPD itself. Not opened.
12. `AI 에이전트 해킹 침해사고 신고 급증 KISA 2026년 11월` (Korean): KISA's first-half figures (1,236 reports, up 19.5%; 30 Jul); no November release. Not opened.
13. `unmanned ground vehicle armed malfunction OR friendly fire OR withdrawn November 2026`: no November failure or withdrawal; OECD AIM entries and older items. Not opened.

## Other items seen on HN, not opened

NSA advisory urging immediate post-quantum transition (2 Dec, 2,737 points) and a cascade of responses (OpenAI and Anthropic joint statement, Cloudflare, Mozilla, Tailscale, OpenSSH, WireGuard; four dormant 2009-era bitcoin wallets moving 50 BTC each, CoinDesk 3 Dec): scouts 2 and 6's beat, but a reaction to model-found cryptanalysis worth P-0059 and LH065. "Dev behind unofficial GTA 6 PC port allegedly arrested over Claude AI exploit" (dexerto, refused under the strict rule). "Anthropic suspended us in the busiest week of the year" (weli.dev, 1 Dec). Redmond, Washington police AI surveillance (eastsidewatch). "Can we stop with the vulnerability FUD" (shubs.io, 2 Dec). GameMaker adopting Godot's AI contribution policy (2 Dec), Eugen Rochko's "Objections to AI" (2 Dec). NPM passing one trillion monthly downloads in September (jonchurch.com). China's proposed rules on humanoid robot attachment (Independent, 9 points). A methane cloud in the gas supply of xAI's data centre (datadesk.eco).

## Five best leads

### 1. "Black October": incident responders turning victims away

- **Primary URL.** Reuters, 30 Nov (reuters.com refused under the strict rule); read via iTnews, https://www.itnews.com.au/news/overwhelmed-cyber-firms-turn-away-hack-victims-630750 (1 Dec).
- **Why it matters.** The repair capacity of the internet is shared infrastructure too. If agent-assisted intrusions outrun the people who clean up, harm accumulates without a new kind of attack. The survey is 16 firms' own counts, some flat, with AI as experts' assertion; a capacity crunch at responders is a measurable load signal the watch has not tracked. Not in any earlier sweep file (grep: Sygnia, "Black October").
- **Touches.** The cost investigation (load; LH061 and LH062 on containment and recovery), P-0061.
- **Time-sensitive.** Moderately: firms' November figures and Wiz's 23 Nov post could be read before they are revised.

### 2. Japan: a JPCERT/CC analyst says this autumn's run of leaks is AI-abusing attack activity

- **Primary URL.** https://www.nids.mod.go.jp/publication/commentary/pdf/commentary460.pdf (30 Oct 2026).
- **Why it matters.** A national CSIRT analyst, writing under a defence institute's name, says specialist investigations are attributing a series of publicly disclosed Japanese leaks to large-scale AI-abusing attacks, and that it is scale and tempo, not new technique. With the AEPD notice (1 Dec sweep), it is the second public body outside the US vendor press to say this. Japanese only; one author; the investigations it cites were not read.
- **Touches.** P-0061 (regulators' breach notices naming an AI agent), the cost investigation's open-internet activity strand, LH059's "on their own" question.
- **Time-sensitive.** No.

### 3. Haiti: a clip reportedly shows an armed robot dog firing in a night raid

- **Primary URL.** Bukele's X post (not fetched); republished NY Post via https://dnyuz.com/?p=348683 (1 Dec).
- **Why it matters.** The first reported firing by the armed robots in Haiti, from a head of state's own footage, unverified, with nothing on who fired or whether a person was in the loop. One source family (NY Post, Fox, Newsweek, political.org, latintimes), rooted in one post. Newsweek is reported as saying there is no verified evidence of engagement.
- **Touches.** LH050's panel (reads to 24 December) and the physical-authority investigation, which so far found no source saying who decides force.
- **Time-sensitive.** Yes: Spanish and Haitian local reports, and any human-rights body's reaction, are likeliest in the next week.

### 4. Iran's threat to US data centres, and residents listing sites

- **Primary URL.** https://www.hurriyetdailynews.com/iran-threatens-to-target-us-data-centers-in-middle-east-230004 (30 Nov); Tom's Hardware headline (row 2).
- **Why it matters.** Physical risk to AI compute is a cost to shared infrastructure that nothing in the programme follows; earlier in 2026, strikes on AWS Bahrain and an Oracle Dubai site were reported (search 5, not opened). Not in any earlier sweep file by grep. Outside the charter's core (people, not AI activity), so a note, not a study.
- **Touches.** LH045 (compute), LH058 if an outage follows.
- **Time-sensitive.** Only if fighting resumes.

### 5. ARTEX turned against itself: CSA note and NebuSec decoys

- **Primary URL.** https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/12/CSA_research_note_artex_target_side_compromise_20261201-csa-styled.pdf (1 Dec, AI-generated, unreviewed by CSA); NebuSec ArtexPot (github.com, not fetched).
- **Why it matters.** Defenders reportedly getting code to run inside an attacker's agent container is new evidence on how such agents can be contained or turned, and a legal and ethical tangle (hack-back). Company-reported run counts on chosen scenarios.
- **Touches.** LH055 (resting) and P-0065, LH061.
- **Time-sensitive.** No.

Also worth a line: the FAA's contractor-stated cause (row 9) for LH058's next read; Kagi's "misbehaving clients" outage (row 3), cause unknown; a NANOG operator's own ClickFix disclosure (row 10), a human attack with no AI claimed.

## Withheld

Nothing withheld under the research safety assessment. The ARTEX decoy work and the ClickFix compromise are recorded at headline level only; no addresses from the data-centre story were recorded; no host or indicator was looked up.

## Gaps

- Refused under the strict rule, not fetched: reuters.com, bnnbloomberg.ca, msn.com, dexerto.com, orcarouter.ai, letsdatascience.com, ithome.com.tw, latintimes.com, political.org, newsweek.com, foxnews.com. Not tried: infosec.exchange (walled before), github.com (403 here), mailman.nanog.org (refused).
- Bukele's original post, Malbear's primary report and NebuSec's repository were not read. NIDS commentary read to page 2 of 18 only.
- Languages searched: English, Ukrainian, Chinese, Japanese, Arabic, Spanish, Korean. Pages opened: English and Japanese. Geography of opened pages: US, Australia (relaying Reuters), Turkey (Hürriyet), Japan. Africa, South and Southeast Asia and Latin America beyond Haiti appear in no page opened; Russian and German were not searched this run.
- 14 searches, 10 pages opened, plus the HN API and NANOG reads; every fetch gated first; no file edited but this log.
