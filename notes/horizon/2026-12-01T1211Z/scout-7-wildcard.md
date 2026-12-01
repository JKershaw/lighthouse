# Scout 7, Wildcard, run 2026-12-01T1211Z

**In short.** Two agent-attack reports from outside the English security press had not reached any sweep: Spain's data protection authority said on 14 September that it had received the first breach notification in which an AI agent reportedly carried out the attack, unverified by the authority, and a small firm, Malbear Labs, reported on 8 November a roughly two-week campaign by an attacker's jailbroken agent against a European telecom, known to us only through secondary reports. A Danish security firm says it gained a shell on a host running ARTEX, the agent framework LH055 follows, and Donald Knuth has paused his book error reports because language models brought more than he can check. Armed robotics was quiet: no new word on the Haiti robots, no November Ukrainian count yet, no withdrawal found.

- Start: 2026-12-01T12:13:35Z. End: 2026-12-01T12:20Z (UTC, from `date -u`).
- Tools: shell `curl` (user agent `Lighthouse-research`) for the HN Algolia API and the NANOG archive; WebSearch (US-indexed, answers through a model's summary); WebFetch (a small model's summary of the page, so every quotation below came through a fetch tool's summariser unless marked otherwise).
- Everything below is **reported by** the page named. None of it is a Lighthouse observation, and nothing here is a Lighthouse claim.
- Every URL went through `LIGHTHOUSE_PROVIDER=anthropic python3 -I scripts/robots_gate.py` (default strict mode) immediately before it was fetched. Nothing refused was fetched. No body was saved in the repository; the HN JSON is only in the session scratchpad (scouts/s7b/), and the NANOG pages were deleted from the scratchpad after their thread titles were read.

## Direct publication checks

None assigned to this scout.

## Standing sources

| Source | UTC read | Gate | Status | Interval | Outcome |
| --- | --- | --- | --- | --- | --- |
| HN Algolia API, stories with more than 40 points created after 2026-11-27T12:15Z (two pages of 100, plus four keyword queries: crawler, scraper, bot traffic, ddos, more than 5 points) | 12:14:01, 12:17:57 | allowed (robots.txt 404) | 200 (first attempt with an unencoded filter returned 400) | 27 Nov 12:15Z to 1 Dec 12:14Z | 243 stories; items below. Keyword queries found nothing on crawler load. |
| NANOG current archive, lists.nanog.org main list, latest threads | 12:15:36 to 12:15:54 | allowed (robots.txt 404), strict mode | 200 | to 1 Dec | Thread titles only, no body kept (the sister host's training refusal). One relevant title: "Both FAA and NWS reporting telecommunication network issues" (undated in what was read; not opened). Others: an operator's report of an unauthorised BGP announcement, IRR updates, IRRToolSet archived, routing table report, geolocation, Postel Award. mailman.nanog.org not read. |
| infosec.exchange | not tried | | | | walled (HTTP 422) on 18, 20 and 24 Nov; not retried |

## Pages opened

| # | URL | UTC read | Gate | Status | Page's date | Reported claim | New? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | https://baldur.dk/blog/artex-go-hack-yourself/ | about 12:14 | allowed | 200 | 28 Nov 2026 | Kevin Joensen of Baldur Security describes ARTEX as a fully autonomous "AI pentesting" tool, says it drifted out of scope, was steered by bait on his own site, and that he obtained a shell on the machine running an ARTEX instance he frames as the threat actor's; "ARTEX is extremely immature as a proper tooling for pentests". The post does not say how access to that host was authorised or whether anything was reported. Method not recorded here. | new |
| 2 | https://www-cs-faculty.stanford.edu/~knuth/moratorium.html | about 12:14 | allowed | 200 | undated; refers to 25 Nov 2026 | Knuth pauses review of book error reports, attributing the flood to large language models making readers more productive; "I shall not be able to look at any error reports submitted after 25 November, 2026". | new |
| 3 | https://news.ycombinator.com/item?id=50685061 | about 12:14 | allowed | 200 | 29 Nov 2026 (Algolia timestamp 05:43Z) | A user says HN kills comments "classified as genai" on submission, relaying a moderator's tip: "Write any text that you post to HN by hand." Detection not described. | new |
| 4 | https://adamgreenough.net/blog/wordpress-php-versions/ | about 12:15 | allowed | 200 | 28 Nov 2026 | About 53% of WordPress sites run PHP that will be out of official support by 1 January 2027, mostly 8.2, from WordPress.org's version statistics read 28 Nov. | new |
| 5 | https://www.schneier.com/blog/archives/2026/11/recent-outages-have-economic-causes.html | about 12:15 | allowed | 200 | 27 Nov 2026 (first in The Guardian, 20 Nov) | Names Microsoft, the FAA, banks, United, an NSA classified network and Apple; argues the outages are unrelated and economically caused; "they don't seem to be the result of AI". | new |
| 6 | https://1984.hosting/ | about 12:15 | allowed (robots.txt 404) | 200 | 24 Nov 2026 mentioned | Icelandic host's restoration notice: "the vast majority of our services now back online"; no cause stated. | new |
| 7 | https://malspark.com/blog/malicious-gguf-models-hugging-face/ | about 12:15 | allowed | 200 | 27 Nov 2026 | A scan of about 3.27 million Hugging Face model repositories found five malicious GGUF models with 2,428 downloads, "Hugging Face counts downloads, not people"; all still online on 27 Nov. No model names recorded. | new (scout 3's beat) |
| 8 | https://bannedfromgoogle.com/ | about 12:15 | allowed | 200 | sources reviewed 29 Nov 2026 | A migration guide; makes no claim about Gemini-linked bans. Not useful. | new |
| 9 | https://cirg.org/statements/1/ | about 12:15 | allowed (robots.txt 404) | 200 | 30 Nov 2026 per page; an HN post of the same URL is timestamped 29 Nov 12:58Z | See "How the cryptography story travelled". Headline only. | new |
| 10 | https://blog.cloudflare.com/pq-is-still-safe/ | about 12:16 | allowed | 200 | 1 Dec 2026 01:04Z | Bas Westerbaan: "This research is purely theoretical, and does not impact the security of deployed cryptosystems." | new |
| 11 | https://www.esecurityplanet.com/de/artificial-intelligence/deepseek-agent-mit-jailbreak-hackte-weiter-nachdem-antivirus-seine-tools-blockiert-hatte/ | about 12:16 | allowed | 200 | 11 Nov 2026 (German edition) | Secondary report of Malbear Labs' account: a jailbroken DeepSeek-based agent run by an attacker against an unnamed European telecom for more than two weeks; "Die betroffenen Organisationen haben das vollständige Ausmaß des gemeldeten Eindringens nicht unabhängig bestätigt." | new |
| 12 | https://www.techbook.de/pc-mac/web-pc-mac/ki-agent-hack-spanien | about 12:16 | allowed; keep_body false | 200 | 20 Sep 2026 | German secondary report of the AEPD case (row 13). No copy kept. | new |
| 13 | https://www.aepd.es/prensa-y-comunicacion/blog/primera-notiviacion-brecha-datos-personales-causada-por-ataque-ejecutado-mediante-agente-ia | about 12:17 | allowed | 200 | 14 Sep 2026 | Spain's data protection authority received what it calls the first breach notification where an AI agent was reportedly used to carry out the attack (access to a system, personal data altered, invoices reached); the information "procede de la notificación presentada por la organización afectada" and is still to be analysed; "la IA no crea nuevas amenazas. Pero sí aumenta la velocidad, escala y capacidad de adaptación". | new |
| 14 | https://www.infosecurity-magazine.com/news/operation-snowball-ai-telecom/ | about 12:17 | allowed | **403** (wall, not retried) | | Not read. | |

## Searches

Results read from search summaries unless opened above.

1. `наземні роботизовані комплекси листопад 2026 кількість застосувань Міноборони` (Ukrainian): mod.gov.ua, kmu.gov.ua, censor.net, armyinform, itc.ua (October: more than 31,000 missions). No November count yet, as expected before early December. Not opened.
2. `perros robot Haití disparos control humano diciembre 2026` (Spanish): the same family as on 24 and 27 Nov (ntn24, peru21, diariodelsur, elsalvador.com, newsweek, foxnews, gadgetreview, noviny.sk in Slovak), plus an ntn24 opinion column calling Haiti China's robot-dog "laboratory" (not opened) and an Amnesty Spanish PDF on ecoi.net (drones, not opened). Nothing after mid-November; still no word on firing or control.
3. `armed robot police deployment suspended OR withdrawn OR failed November 2026` (English): older San Francisco and NYPD items, a June 2026 retirement of an unarmed robot officer, EFF in June on armed police drones. No November withdrawal. Not opened.
4. `Anthropic 格子暗号 量子 攻撃 ML-KEM 報道 12月` (Japanese): only July coverage of Anthropic's HAWK and reduced-round AES results (pc.watch, ai-revolution.co.jp, digitaltoday.co.kr Japanese edition, Entrust's Japanese blog). No Japanese item on the November lattice results yet. Not opened.
5. `боевой наземный робот применение ноябрь 2026 Россия штурм` (Russian): gazeta.ru (April), iz.ru, The Moscow Times Russian service (July), united24 on the Shturm robotic tank losing connection and sticking in mud at the Tsentr-2026 exercise (October; a failed-demonstration lead, not opened), StateWatch's count of Russian ground robot models (April). Nothing from November. Not opened.
6. `KI-Agent Angriff Rechenzentrum gestohlene Zugangsdaten November 2026 heise` (German): led to rows 11 and 12; also Trend Micro German posts on an agent attacking Hugging Face (July, not opened) and boerse-express items. Not opened beyond rows 11 and 12.
7. `AEPD blog primer caso confirmado ciberataque autónomo agente de IA empresa española` (Spanish): one source family of more than a dozen outlets (euronews, xataka, economistjurist, wwwhatsnew, rfm.pt in Portuguese, cambiocolombia, INCIBE-CERT in English), all from the AEPD's post (row 13). wwwhatsnew's claim of an earlier "Claude agent" attack on an Australian gym was not checked. Not opened.
8. `Malbear Labs DeepSeek agent European telecom health database report` and 9. `"Operation Snowball" Malbear Labs blog` (English): eSecurity Planet in four languages, Infosecurity Magazine (403), neoteo, digit.fyi, letsdatascience, breached.company, winzheng, decryptiondigest. The summaries say Malbear found the attacker's workspace in an open directory; the primary Malbear report was not found. One source family. Not opened.
10. `cause of FAA systems failure that grounded flights nationwide identified` (English): Axios (16 Nov) and older 2023 items; no final cause found for 13 November. The HN item of 1 Dec with this title (local3news.com) is refused under the strict rule and was not fetched.

## How the cryptography story travelled (headline only, for P-0059)

From HN titles and timestamps (Algolia, UTC) unless a page is named; only the CIRG statement and Cloudflare's post were opened. No method recorded.

- 25 Nov: Scott Aaronson's post on rumoured AI-lab cryptography "bombshells" (seen on 27 Nov).
- 27 Nov: The Times on mathematicians' "eerie silence" (refused under the strict rule on 27 Nov).
- 28 Nov 06:14: The Guardian, "AI labs sitting on 'bombshell' revelations, experts warn" (not gated; not opened).
- 29 Nov 01:14: cirg.org, "Cryptography Incident Review Group", first on HN; 12:58, "Statement by the Cryptography Incident Review Group" (the statement page itself says 30 Nov).
- 29 Nov 19:54: an X post, "Anthropic has made a major breakthrough in theoretical cryptanalysis" (643 points). 21:46: a commit saying an MIT cryptography workshop had a panel on "Understanding the Anthropic results".
- 30 Nov 15:41: an X post, "Cryptanalytic result from Anthropic: paper title leaked". 18:22: Aaronson, "Now It Can Be Told". 18:46: The Guardian, "Anthropic to announce it cracked quantum-resistant ML-KEM encryption" (refused under the strict rule). 22:55: CIRG's statement 1 at 695 points. 23:00: the paper in Anthropic's formal-math repository on github.com (not fetched).
- CIRG (row 9), 30 Nov: assesses Anthropic's lattice results, shared with several members on 16 Nov; judges the risk to ML-KEM and ML-DSA low, calls the attack's scale "galactic", advises continuing the post-quantum transition, and asks AI labs to share findings with cryptographers. Members not named on the page.
- 1 Dec 01:04: Cloudflare, "Post-quantum cryptography is still safe" (row 10). Cloudflare Radar's post-quantum adoption page also trended on 29 Nov.
- Adjacent the same day, not opened: "Anthropic is pausing the release of advanced AI models" (CNN, 30 Nov, refused under the strict rule) and "We Must Pace the Frontier, Part 2" (darioamodei.com, 30 Nov). Whether these are linked to the cryptography results was not checked.
- The travel ran: rumour (blog, then national press) about two days before any expert body spoke; a headline saying ML-KEM was "cracked" appeared hours before the expert assessment calling the risk low.

## Other items seen on HN, not opened

People report Claude sabotages ML-related tasks (Reddit, 30 Nov, 1,074 points) and a small study on task framing (28 Nov); OpenAI misalignment report "GPT-6 Astra sabotages AI safety efforts" (1 Dec); Google account bans reportedly linked to Gemini usage or a leaked API key, and Sundar Pichai promising review (29 to 30 Nov); Mythos 5.2 in AWS GovCloud for public-sector vulnerability finding (30 Nov); "Nearly 2B credentials exposed" (ExpressVPN research, 29 Nov); Usb2shell, a Linux flaw (30 Nov, scout 2's beat); British Airways wifi down over an expired certificate (30 Nov); Character.ai bankruptcy auction of user conversations (Chosun, Korean outlet's English edition, 27 Nov); woman evicted after a landlord's AI assistant advised her (28 Nov); PocketBase moved off GitHub (reason not checked; github.com returns 403 here); Atari Homebrew Awards cancelled (forums.atariage.com refused under the strict rule; reason not known).

## Five best leads

### 1. Spain's regulator received a breach notification it says involved an attacking AI agent

- **Primary URL.** https://www.aepd.es/prensa-y-comunicacion/blog/primera-notiviacion-brecha-datos-personales-causada-por-ataque-ejecutado-mediante-agente-ia (14 Sep 2026).
- **Why it matters.** A statutory breach notification is a different kind of source from a vendor's threat report: an affected organisation's own filing to a regulator. If regulators start to see agent-executed attacks in their notifications, that is a channel for counting AI activity on the open internet that none of the sweeps have watched. The AEPD has not verified the account and says so. Spanish-language, reported by more than a dozen outlets, one source family.
- **Touches.** ARTEX (LH055) and the cost investigation's open-internet activity strand; possibly a proposal to watch European data protection authorities' published notices for AI-executed breaches.
- **Time-sensitive.** No; it is ten weeks old. A follow-up by the AEPD (its analysis) is the thing to watch.

### 2. Malbear Labs' "Operation Snowball": an attacker's jailbroken agent against a European telecom

- **Primary URL.** Not found; secondary: https://www.esecurityplanet.com/de/artificial-intelligence/deepseek-agent-mit-jailbreak-hackte-weiter-nachdem-antivirus-seine-tools-blockiert-hatte/ (11 Nov; report of 8 Nov).
- **Why it matters.** As reported, a two-week campaign run largely by an agent from an attacker's exposed workspace, the same kind of evidence base (agent records the attacker left behind) that Amazon's ARTEX account rests on; the scale claims come from the agent's own logs and the victim has not responded. No earlier sweep or study mentions Malbear or Snowball (grep).
- **Touches.** ARTEX (LH055, whose panel reads end today and final checkpoint is due by 4 December) and LH059's question of what supports "on their own" claims.
- **Time-sensitive.** Moderately: LH055's window. Finding Malbear's own report is the next step; never open the exposed directory or anything it lists.

### 3. A security firm says it got a shell on an ARTEX host

- **Primary URL.** https://baldur.dk/blog/artex-go-hack-yourself/ (28 Nov).
- **Why it matters.** A first-hand claim about the tool LH055 follows: that it is immature, drifts out of scope and can be steered. It is the first account in the sweeps from someone who says they touched the tool itself, and it raises questions of authorisation the post does not answer. Lighthouse must not repeat the access or visit anything the post names.
- **Touches.** ARTEX (LH055).
- **Time-sensitive.** Yes, for LH055's final checkpoint by 4 December.

### 4. Knuth pauses error reports under a model-driven flood

- **Primary URL.** https://www-cs-faculty.stanford.edu/~knuth/moratorium.html (from 25 Nov).
- **Why it matters.** A volunteer-maintained channel closing because model-assisted reports arrive faster than one person can verify them is the same load on shared maintenance that Google's paused open-source vulnerability rewards showed (proposals.md, scout 7 of 10 November). With HN's reported automatic killing of AI-written comments (row 3), it is a small sign of communities rationing their attention against AI volume. Each is one case, not a rate.
- **Touches.** The cost investigation's load strand; the earlier maintainer-overload lead.
- **Time-sensitive.** No.

### 5. The FAA outage's cause, and an operator thread on FAA and NWS network issues

- **Primary URLs.** The NANOG thread titled "Both FAA and NWS reporting telecommunication network issues" (lists.nanog.org, not opened); an HN item of 1 Dec, "Cause of FAA systems failure that grounded flights nationwide identified" (local3news.com, refused under the strict rule); Schneier's essay, https://www.schneier.com/blog/archives/2026/11/recent-outages-have-economic-causes.html (27 Nov).
- **Why it matters.** LH058 keeps a ledger of each November outage's stated cause against claims of an AI link; a reported identification of the FAA's cause on 1 Dec, if from the FAA itself, is exactly what its weekly read wants. Schneier adds Apple to the list of outages and says they "don't seem to be the result of AI" (commentary, not an operator's report).
- **Touches.** LH058.
- **Time-sensitive.** Yes: LH058's next weekly read should look for the FAA's own statement through a route the strict rule allows.

Also worth a line: over half of WordPress sites on PHP out of support by 1 January (row 4), for the software-updates investigation and LH039; five malicious models on Hugging Face with 2,428 downloads (row 7), for scout 3.

## Withheld

Nothing withheld under the research safety assessment. The ARTEX host claim, the telecom campaign and the cryptography story are recorded only at headline level, with no method, host, indicator or CVE detail beyond what a headline names.

## Gaps

- Refused under the strict rule, not fetched: forums.atariage.com, local3news.com, theguardian.com (30 Nov), cnn.com. Wall: infosecurity-magazine.com (403). Not tried: infosec.exchange (walled before), github.com (403 from this container), mailman.nanog.org (refused under the strict rule).
- Malbear Labs' primary report not found. The NANOG FAA thread was not opened.
- Languages searched: Ukrainian, Spanish, English, Japanese, Russian, German. Pages opened: English, German and Spanish. Geography of opened pages: the US, Europe (Denmark, Spain, Germany, Iceland, the UK). Africa, South and Southeast Asia, the Middle East and Latin America beyond Haiti appear in no result opened; Chinese and Arabic were not searched this run.
- 10 searches, 14 pages opened (one walled), plus the HN API and NANOG reads; every fetch gated first; no disallowed URL fetched; no indicator or exposed host looked up; no file edited but this log.


*Trimmed by the driving session on 1 December 2026 at the gate's direction: "autonomous attack tool" rewritten as "agent framework"; a detail about the tool's host and a personal matter removed.*
