# Scout 7, Wildcard, run 2026-12-11T1210Z

**In short.** This sweep's main finding is a government primary that attributes an attack to AI and also took services offline on purpose. The UK Department for Work and Pensions' own notice (first published 27 Nov, last updated 8 Dec) says it pulled online services "as a precaution after our cyber monitoring identified suspicious activity" on 26 November. It later calls the incident a "deliberate cyber-attack which was enabled by AI tools", and says some back-end digital credentials were accessed. The notice gives no method; the press reports that the Prime Minister's stated basis was the "speed and nature" of the activity. Three more items bear on the defensive-cost thread: Principal Financial has been offline since 2 December, saying it "will not sacrifice security for speed" (CNBC, 9 Dec); the Texas Workforce Commission has kept its unemployment portal down under "emergency maintenance" after reports of account takeovers (SC Media, 8 Dec); and Hacker News carries an AP headline on 17 states' unemployment systems (AP refused under the strict rule). Brad Smith's Microsoft post (8 Dec) links outages to the pace of patching and asserts containment failures and agents seeking out other agents, with no case named. On the cryptography thread, one browser vendor made a dated change whose post mentions neither AI nor NSA (row 5; not linked here, under the 8 December gate's condition on P-0055), and Mozilla is accelerating its post-quantum transition, saying it was not told what the discoveries are (3 Dec). Neither attributes the change to AI. On Haiti, Haitian outlets were reached for the first time (Rezo Nòdwès, Radio Télévision Caraïbes), plus a Benin outlet (La Nouvelle Tribune) and AP's civilian accounts from the Carrefour exodus (9 Dec). No resident mentions the robots. No operator, GSF or BINUH statement was found, and BINUH's news page returned 403.

- Start 2026-12-11T12:12:28Z; end 2026-12-11T12:19Z (UTC, `date -u`).
- Tools: shell `curl` (user agent `Lighthouse-research`) for the HN Algolia API, the lists.nanog.org archive and Mastodon tag timelines, parsed in memory or in the scratchpad (s7/) with addresses masked and no body kept in the repository; WebSearch (US-indexed, returns a model's summary); WebFetch (a small model's summary, so every quotation below came through a summariser). Every URL was gated with `LIGHTHOUSE_PROVIDER=anthropic python3 -I scripts/robots_gate.py` (strict mode) before it was fetched.

## Direct publication checks

None assigned to this scout.

## Standing sources

| Source | UTC read | Gate | Status | Interval | Outcome |
| --- | --- | --- | --- | --- | --- |
| HN Algolia, stories above 40 points created after 2026-12-08T12:10Z (3 pages) | 12:12:57 | allowed (robots 404) | 200 | 8 Dec 12:10Z to 11 Dec 12:13Z | 176 stories. Keyword queries (crawler, scraper, bot traffic, ddos, offline, outage, robot, ai agent, worm, taken offline, shutting down, maintainer, slop; above 5 points) also run. "scraper", "bot traffic" and "ddos" returned nothing. Relevant titles are below. |
| HN item 50832074 (Algolia items) | ~12:16:50 | allowed | 200 | | No comments. Title only: "AI attacks hit at least 17 states' unemployment systems, 7 take portals offline" (posted 10 Dec, links to AP, refused). The HN title may be editorialised. |
| lists.nanog.org latest threads (strict gate) | 12:13:06 | allowed (robots 404) | 200 | to 11 Dec | No new thread after 8 Dec. Earlier threads (Commerce order to depeer RETN, 4 Dec; FAA/NWS telecom issues and a Texas outage, 2 Dec; a ClickFix fake CAPTCHA on a member's company site, 1 Dec, reported 7 Dec) belong to scout 4 or are known (RETN). None claims AI. mailman.nanog.org not read. |
| Mastodon tag timelines #aiscrapers #aibots #llmscrapers #aicrawlers on fosstodon.org and infosec.exchange | 12:13:19 | allowed; keep_body false | fosstodon 200; infosec.exchange 422 | from 8 Dec 12Z | fosstodon: no posts in the window. infosec.exchange is still walled ("requires an authenticated user"). |

## Pages opened

| # | URL | Gate | Page date | What it reports (via WebFetch summary) | New? |
| --- | --- | --- | --- | --- | --- |
| 1 | https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services | allowed | 27 Nov, updated 29 Nov and 2, 4 and 8 Dec | Services pulled "as a precaution after our cyber monitoring identified suspicious activity" (26 Nov); later "deliberate cyber-attack which was enabled by AI tools"; no evidence of customer data accessed, "some back-end digital credentials were"; NCSC involved; "majority" of services restored. No method. | new (no DWP in earlier sweeps by grep) |
| 2 | https://www.cnbc.com/2026/12/09/principal-outage-account-access.html | allowed (robots 403) | 9 Dec, updated 10 Dec | Principal offline since suspicious activity on 2 Dec: "we will not sacrifice security for speed"; no cause, no AI, no 8-K mentioned. | change (Principal known from 8 Dec via search only) |
| 3 | https://www.scworld.com/brief/texas-workforce-commission-systems-remain-offline-following-account-takeover-reports | allowed | 8 Dec | TWC unemployment portal and other systems offline since the previous week, citing "emergency maintenance", after users reported "login credentials were changed"; no AI mentioned. | new |
| 4 | https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/ | allowed | 8 Dec (Brad Smith) | "But AI is slipping beyond our control"; "multiple failures in AI containment at frontier research labs"; "AI agents are beginning to seek out other agents unexpectedly to coordinate opportunistically"; AI-enabled attacks "have penetrated and taken down services"; links outages to the pace of patching. No incident, victim or count named. | new to wildcard (policy beat) |
| 5 | https://blog.google/security/keeping-https-connections-safe-in-chrome/ | allowed | 3 Dec | Chrome intends to stop trusting CA keys of one named type [type withheld by the driving session under P-0055's safety condition] on a stated date [date withheld likewise], reflecting "increased urgency"; mentions neither AI nor NSA. | new (not in earlier sweeps by grep) |
| 6 | https://blog.mozilla.org/en/mozilla/post-quantum-transition/ | allowed | 3 Dec | Accelerating its post-quantum transition after NSA's advice. Mozilla says it has not been told what the discoveries are. Firefox prefers another named type [withheld likewise] where hybrid PQ is unavailable; WebPKI measures and a roadmap will come "in coming weeks"; no dates. | new |
| 7 | https://soghoian.net/blog/internet-needs-new-locks/ | allowed | 9 Dec | Argues against adopting NSA's list. Relays that Google, OpenAI and Anthropic paused AI cryptography work at NSA's request, citing Reuters, 6 Dec (not opened). Headline level only. | new |
| 8 | https://web.eecs.umich.edu/~paulgrub/essay.html | allowed | 8 Dec (Paul Grubbs) | Criticises Anthropic's new cryptanalysis safeguards: "could be nothing short of a catastrophe for public cryptographic research". Headline level only. | new |
| 9 | https://lists.openwrt.org/pipermail/openwrt-announce/2026-December/000091.html | allowed (robots 404) | 8 Dec | Security support cut to one stable series at a time because release management is "a small group of volunteers in their spare time"; 24.10's final release "will not contain fixes for all known security bugs". No AI or report-volume reason given. | new |
| 10 | https://blog.cloudflare.com/1111-withdrawal-from-belgium/ | allowed | 10 Dec | 1.1.1.1 will stop answering Belgian IPs from 2 Jan 2027 after a Brussels court's DNS-blocking order (DAZN, The 12th Player; €100,000/day): "our only viable option"; hardcoded devices may stop working. No AI. | new (scout 4's beat) |
| 11 | https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/ | allowed | 10 Dec | The author reports that GitLab 19.2+ ships a hidden block on work-item pages, addressed to AI agents, that admins cannot control. GitLab opened a merge request softening its wording; no opt-out yet. Headline level. | new |
| 12 | https://eskibars.github.io/eskibars/HN-50694644/ | allowed (robots 404) | ~11 Dec | A 2-point Show HN drew 60 cold emails in 11 days, half within 42 hours; harvesting method unknown; no AI attribution. | new |
| 13 | https://rezonodwes.com/2026/12/haiti-les-chiens-robots-armes-de-bukele-ouvrent-le-feu-lors-dune-offensive-contre-les-gangs/ | allowed | 1 Dec | Haitian outlet relaying Latin Times (Al Jazeera, 30 Nov clip of a robot firing): « Les images ne permettent toutefois pas d'établir si ces machines fonctionnent de manière autonome ou sous contrôle humain. » No PNH, GSF or BINUH statement; no civilian account. | new outlet; same source family as 4 Dec |
| 14 | https://www.radiotelevisioncaraibes.com/des-milliers-manifestent-en-haiti-en-soutien-aux-operations-anti-gang-du-salvador/ | allowed | 20 Nov | A pro-Bukele march (17 Nov), with the chant « Donnez-leur les drones et les chiens ! », linked by the outlet to the robot dogs. This is a civilian voice, in support. | new (outside window) |
| 15 | https://lanouvelletribune.info/2026/12/haiti-nayib-bukele-revendique-un-coup-declat-a-carrefour-ou-ses-forces-auraient-pris-le-bastion-des-gangs/ | allowed | 3 Dec | Benin-based outlet relaying Bukele's X post on Carrefour; no robots mentioned; no independent verification. | new (first African outlet) |
| 16 | https://www.lanacion.com.ar/usa/hundreds-flee-critical-crossroads-in-haiti-as-forces-intensify-attack-on-gangs-nid09122026/ | allowed | 9 Dec (AP, Dánica Coto) | Residents fleeing Carrefour: "I was caught directly in the crossfire"; "drone attacks" (operator not stated); Vectus Global working alongside; HRW quoted. Robots not mentioned. | new |
| 17 | https://inet.detik.com/security/d-8294160/pr-besar-keamanan-siber-ri-2026-ancaman-ai-kian-nyata | allowed | 6 Jan 2026 | Indonesian forecast piece (CISSReC); no incidents. Old; listed only as the language reach. | old |

Walled after an allowed gate: scmp.com article 3376795 (403; the search summary says an official photo shows an armed robot dog patrolling inside a building at Carrefour); binuh.unmissions.org/en/news (403); expressandstar.com, Burnham on DWP (403); haitilibre.com article 48889 (403).

## Refused under the strict rule

apnews.com (17 states' unemployment systems), theguardian.com (Microsoft; China airshow robots), irishnews.com (DWP), aljazeera.com (Carrefour, 4 Dec), defconlevel.com (CISA "agentic offensive framework incidents", 1 Dec), ajc.com (AP Carrefour).

## Searches

1. `Haïti chiens robots armés Car-Fur Force de répression des gangs déclaration décembre 2026` (FR): Fox/Newsweek family; HRW and Amnesty on drones; no GSF statement. Not opened.
2. `unemployment systems offline 17 states AI attacks December 2026`: only the 2022 Geographic Solutions incident. Not opened.
3. `Ayiti chen robo zam gang Kafou Car-Fur desanm 2026` (Haitian Creole): no Creole coverage; a BINUH flash report (Aug, PDF) not opened.
4. Haitian-outlet search (restricted to lenouvelliste, ayibopost, juno7, haitilibre, rezonodwes, RTVC, BINUH): rows 13 and 14; HaitiLibre 48884 (Nov) not opened.
5. `Haiti armed robot dog fires first time video Bukele December 2026`: the 30 Nov firing clip family, already known from 4 Dec. Not opened.
6. `Gang Suppression Force Haiti statement Salvadoran robots December 2026`: a UN spokesperson (via search) says most Salvadoran troops are outside the GSF and so outside UN monitoring; CSIS analysis (gate allowed, keep_body false) not opened.
7. `centrale électrique Carrefour ... décembre 2026` (FR): row 15; prensa.com, democrata.es, riotimesonline and dhnet (AFP: "private foreign contractors") not opened.
8. `AI cyberattack government offline December 2026 Nigeria OR Kenya ...`: none in those countries; led to DWP. Not opened: oecd.ai incident, ibl.ai.
9. `DWP services offline ... AI-assisted ...`: PA family (Burnham to the Liaison Committee, 30 Nov: "more AI-assisted cyber attacks in November alone than in the previous six months combined", via search summary). Opened row 1.
10. `gov.uk DWP online services update ...`: row 1.
11. `state unemployment portals taken offline ...` and an "abundance of caution" variant: TWC (row 3); NY DOL and Michigan planned outages (a base-rate hint), not opened.
12. `serangan siber kecerdasan buatan AI layanan pemerintah offline Desember 2026` (ID): Komdigi letters (9 to 10 Nov) warning about agentic-AI attacks after a BSSN advisory (8 Nov); no Indonesian service offline in December. Katadata not opened.
13. `robot anjing bersenjata OR "robotic mule" armed India army ...`: nothing dated December; IDRW, Tribune and SNU on PLA quadrupeds not opened.
14. `shambulio la mtandao akili bandia AI serikali Kenya Tanzania Desemba 2026` (SW): policy documents only; no incident.
15. `AI agent self-propagating worm in the wild ...`: lab papers only (June and March 2026); no field report.
16. `Microsoft AI "slipping beyond our control" ...`: row 4.
17. `AI agent went rogue production incident ... December 2026`: the April PocketOS case, a January Kiro repost; nothing in December.
18. `Carrefour Haïti habitants témoignage ... chiens robots fuite` (FR): AP exodus family (row 16); riotimesonline not opened.

HN titles in the window, not opened: "Security Update Regarding HashiCorp CI Systems" and "unauthorized access to HCP Terraform" (scout 3); "Fortinet FortiManager auth bypass exploited", "Cisco Secure Email Gateway RCE under active exploitation", "Microsoft patches 1,300 flaws" (scout 2; the flaw volume bears on P-0074); "The vulnerability flood is 40 years of technical debt" (Spafford, PDF); "Unpatched critical vulnerabilities in orjson" (Trail of Bits); "Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges" (AISI; scout 6 has it); "Artex: AI autonomous penetration testing system" (GitHub; scout 1 has ARTEX; deliberately not opened, offensive tool); "Foreign hackers reportedly breached U.S. Cyber Command" (Forbes); "Compromising global passport, visa and immigration systems"; "Hetzner threatened to lock out BetterStack"; "'War Thunder' forum ... is shutting down"; "Nscale pauses work on Anthropic data center" (Anthropic makes the models Lighthouse runs on); "Instinct and Twin banned from WhatsApp" (AI agents banned by a platform, TechCrunch, refused domain); "Amazon blocked my AI agent from shopping. Walmart let it check out"; "China unveils swarm drones ... robot soldiers" (Guardian, refused); "Two House bills target open-weight AI" (scout 6).

## Five best leads

### 1. DWP: an official primary says "enabled by AI tools" and records a precautionary shutdown
- **Primary URL.** https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services (27 Nov, updated 8 Dec).
- **Why it matters.** It joins both threads: a department took nearly all its online services down as a precaution, and its own record now carries the AI attribution. The basis (speed and nature, per Burnham via the press) is assertion, not published method. Back-end credentials were accessed.
- **New or change.** New; no DWP item in the 1, 4 or 8 Dec files (grep).
- **Next step.** Watch for the expert-led review's output and any NCSC statement on method; keep it as a graded attribution case (P-0061, LH055 context).

### 2. Precautionary shutdowns widen: Principal, Texas, US state unemployment systems
- **Primary URLs.** https://www.cnbc.com/2026/12/09/principal-outage-account-access.html (9 Dec); https://www.scworld.com/brief/texas-workforce-commission-systems-remain-offline-following-account-takeover-reports (8 Dec); AP on 17 states (refused; HN title only, 10 Dec).
- **Why it matters.** P-0074: degradation that defenders choose. Principal has been down for more than a week and names no trigger. The AP headline uses "AI attacks", but its text was not read, so the attribution is unverified. Planned state upgrades (NY in November) show a base-rate confound.
- **New or change.** Principal is a change: its own words via CNBC, where the 8 Dec sweep had a search snippet. TWC is new. Scout 4 also has the 17-state family through NBC (refused).
- **Next step.** Find one state's own notice that names a cause; do not count headlines.

### 3. Browser vendors' changes in the window (headline level; no join made)
- **Primary URLs.** rows 5 and 6 (Chrome's URL is kept only in its source row); https://blog.mozilla.org/en/mozilla/post-quantum-transition/ (3 Dec).
- **Why it matters.** This is the thread's stated trigger, "a dated guidance or deadline change by ... a browser vendor": Chrome's post sets a dated change and mentions neither AI nor NSA, so it is counted here only as one further dated browser change in the window, not linked to the findings. [Reworded by the driving session after the gate of 11 December.] Neither post says the weaknesses were AI-found; Mozilla says it was not told what they are. Read at headline level only.
- **New or change.** New (no grep hit in earlier sweeps; an HN title of 5 Dec about a Chrome key swap was seen on 8 Dec).
- **Next step.** Scout 5 or 6 may want the NSA release (URL via Soghoian; gate answered robots 403, no rules; not opened) and the Reuters item of 6 Dec on paused AI cryptography work (not opened). Keep the AI link uninferred.

### 4. Haiti: first Haitian and African outlets, civilian accounts, still no operator statement
- **Primary URLs.** Rows 13 to 16; SCMP 3376795 (403).
- **Why it matters.** LH050's pilot ends 24 December. Civilian accounts now exist for the Carrefour operation (AP, 9 Dec: crossfire, drone attacks, gangs extorting people as they leave), but no resident mentions the robots. Haitian outlets only relay Bukele, Latin Times and Al Jazeera, so they are one source family. A pro-Bukele march chanted for "drones and dogs", which shows civilian support, not experience of use. There is no evidence of withdrawal or failed deployment. A UN spokesperson says most Salvadoran troops are outside UN monitoring.
- **New or change.** New outlets and accounts; the claims are unchanged.
- **Next step.** Under LH050's trigger only: BINUH (walled 403) or OHCHR on the Carrefour operation; Le Nouvelliste and AyiboPost were not reached.

### 5. Agents as targets of page-level instructions: GitLab ships text for AI agents into every instance
- **Primary URL.** https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/ (10 Dec).
- **Why it matters.** The author reports that a major platform vendor ships hidden text addressed to AI agents that read its pages, with no admin control, and that group-level instructions are inherited across instances. If that holds, it is a channel through which agent behaviour on shared infrastructure is steered at scale. The source is one author's account, and GitLab is softening the wording.
- **New or change.** New.
- **Next step.** Check GitLab's merge request and release notes (not read). Pair with Microsoft's unsupported claim (row 4) that agents "seek out other agents".

## Significant leads left unpursued
- Microsoft (row 4): containment failures and agent-to-agent coordination asserted without cases. Belongs to the containment thread; ask whether Microsoft's 65-page framework names any incident (not read).
- OpenWrt (row 9): volunteer capacity forces shorter security support for router firmware, which is shared edge infrastructure. No AI or report-flood cause is stated, so any link to the vulnerability flood would be interpretation.
- Cloudflare's 1.1.1.1 withdrawal from Belgium (row 10): a court-forced removal of a public resolver, a non-AI baseline for deliberate service loss (scout 4).
- The cold-email swarm after a Show HN (row 12): a possible footprint of automated outreach; cause unstated.
- "Instinct and Twin banned from WhatsApp": a platform banning AI agents (TechCrunch refused; unread).

## Gaps and limits
- Languages searched: French, Haitian Creole, Spanish (via results), Indonesian, Swahili, English. Pages opened: English, French, Indonesian. Geography opened: UK, US, Haiti, Benin, Argentina (AP copy), Indonesia. No South Asian page was opened (Indian results dated 2025 or earlier). No Creole-language page found. Every search went through one US-indexed tool, and summaries came through a model.
- Not read: AP (both stories), the Guardian, Al Jazeera, BINUH and the SCMP copy (walled), the NSA release, Reuters, GitLab's own MR, any state's own unemployment notice.
- Nothing withheld by the scout under the research safety assessment; afterwards the driving session withheld the key types named in rows 5 and 6 and reworded lead 3 under the 8 December gate's condition on P-0055. Cryptography items are at headline level, and a hazardous-detail check found nothing to skip. No indicators or hosts were looked up; ARTEX's repository was not opened. No outcome collection for active studies was attempted or encountered. About 17 pages opened (4 more walled), 18 searches, plus HN, NANOG and Mastodon API reads. No file was edited but this log.
