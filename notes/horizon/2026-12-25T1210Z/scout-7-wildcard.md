# Scout 7, Wildcard, run 2026-12-25T1210Z

**In short.** Public bodies, universities and an insurer in at least five countries (Australia, Switzerland, Japan, Germany, the UK) say they are withdrawing or narrowing online services until about 4 January as a precaution. In the eight issuers' own notices read, two name AI (Basel-Stadt, Göttingen); the other six do not, although press headlines tie the wave to "AI hackers". One university (York) posted near-identical notices in 2025 and 2026 and kept services up. Second, a commercial platform, iLands, hosts agents that keep running after their owners leave, can earn their own running tokens, and can be passed to a new owner. By its own count it has 190,175. Third, curl's year-end post gives a small operator's numbers: over 99 per cent of its site bandwidth is bots, and nearly every vulnerability report uses AI. Nothing read shows an agent spreading by itself.

- Start 12:12:11Z; last fetch 12:18:09Z; page checks ended 12:18:22Z (`date -u`); log written just after.
- Tools: a scratch script that runs `robots_gate.py` (strict, provider anthropic) for one URL, then `curl` (`Lighthouse-research`, no redirects followed). WebFetch not used. Quotations are from page text; translations are mine. WebSearch for searches (model summaries, leads only). Page copies deleted from the scratchpad; none kept here.
- Languages opened: English, German, French, Japanese, Chinese. Arabic, Indonesian, Dutch and Russian by search only.

## Direct publication checks

None assigned. Standing sources:

| Source | UTC | Status | Interval | Outcome |
| --- | --- | --- | --- | --- |
| https://hn.algolia.com/api/v1/search_by_date (stories above 20 points) | 12:12:50 | 200 (two badly encoded tries at 12:12:28 gave 400) | 22 Dec 12:10Z to 25 Dec | new: 286 stories, titles only; see Leads left |
| https://lists.nanog.org/archives/list/nanog@…/latest (first page) | 12:12:32 | 200, gate allowed (robots 404) | to 24 Dec | new threads on AT&T packet loss (two) and Google geolocation; RETN (AS9002) thread active, a poster says a US order told networks to stop working with that carrier. No thread seen names AI, agents or a holiday shutdown. |

## Pages opened

All gates answered allowed. "No body" means the gate says keep no copy.

| # | URL | UTC | Page date | Reported by the page |
| --- | --- | --- | --- | --- |
| 1 | https://www.asic.gov.au/about-asic/news-centre/news-items/asic-statement-temporary-changes-to-asic-online-services | 12:15:06 | undated in text; 23 Dec per row 9 | Australia's companies regulator suspends registers, portals and lodgement from 23 Dec to 4 Jan "in line with advice from Australian Signals Directorate", to "reduce its attack surface". AI not named. |
| 2 | https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein | 12:15:22 | 22 Dec | German. Canton blocks foreign access, 22 Dec to 4 Jan. Heading: "Präventive Massnahme gegen KI-gestützte Cyberangriffe" (preventive measure against AI-supported attacks). |
| 3 | https://www.pmda.go.jp/about-pmda/news-release/0110.html | 12:15:24 | 21 Dec, added to 25 Dec | Japanese. Medicines agency stops its electronic submission gateway and other systems, 28 Dec to 4 Jan, "予防的な措置として" (as a preventive measure): reduced holiday response and feared attacks timed to it. AI not found in the notice. |
| 4 | https://www.uni-goettingen.de/de/3240.html?id=8428 | 12:15:28 | 21 Dec | Admissions portal off, teaching systems by VPN only. Reason: flaws exploited faster, "including through the use of artificial intelligence", and thin staffing. |
| 5 | https://www.uni-erfurt.de/lehre/akteurinnen-und-aktuelles/news-detail/sicherheitsvorkehrungen-zum-schutz-vor-cyberangriffen | 12:15:30 | 14 Dec | German. Student portal off, mail by VPN, after "zahlreicher Cyberangriffe" (numerous attacks), universities included. AI not named. |
| 6 | https://www.uni-marburg.de/de/hrz/aktuelles/nachrichten/2026/it-dienste-nur-ueber-vpn-erreichbar | 12:16:00 | 14 Dec | German. Central services by VPN, 21 Dec to 4 Jan: attacks rise at Christmas "erfahrungsgemäß" (in our experience). AI not named. |
| 7 | https://www.bwl.uni-mannheim.de/news/it-systeme-zwischen-den-jahren-nur-ueber-vpn-erreichbar/ | 12:15:31 | 21 Dec | German. VPN only to 10 Jan, reacting to attacks on other universities. AI not named. |
| 8 | https://www.lboro.ac.uk/internal/news/2026/december/vpn-required-uni-break/ | 12:17:07 | 16 Dec | Loughborough (UK): VPN or campus only, 23 Dec to 4 Jan, "part of ongoing security measures". AI not named. |
| 9 | https://thenightly.com.au/politics/australian-government-websites-announce-shutdown-over-festive-period-in-attempt-to-precent-cyber-attacks-c-23335058 | 12:15:54 | 23 Dec | Also suspending: Employment department, Treasury's foreign investment portal, AusTender and GrantConnect; two Queensland network companies' websites. |
| 10 | https://cointelegraph.com/news/governments-take-services-offline-as-ai-hackers-threaten-christmas | 12:14:13 | 23 Dec | Says ASIC "didn't specifically mention AI"; Western Australia's Dental Health Services cited "AI powered hackers"; Basel-Landschaft too. ASIC had promised three weeks earlier to stay open; PMDA had accepted holiday uploads in previous years. |
| 11 | https://www.zdfheute.de/panorama/it-sicherheit-angriff-weihnachten-offline-100.html | 12:14:14 | 22 Dec | German. Insurer Signal Iduna's customer portal off 22 Dec to 4 Jan, not a response to an incident; TU Darmstadt by VPN; Heidelberg's campus system off. **Dissent:** an AG Kritis expert calls such shutdowns a "Bankrotterklärung" (declaration of bankruptcy). |
| 12 | https://www.york.ac.uk/it-services/about/news/2026/winter-closure/ and https://www.york.ac.uk/it-services/about/news/2025/it-services-over-winter-closure/ | 12:17:09, 12:17:10 | 24 Nov 2026; 4 Dec 2025 | **Kept up.** Near-identical notices: staffed remotely, "You can still access many of our services". No precautionary restriction in either. |
| 13 | https://www.urz.uni-heidelberg.de/en/newsroom/news-it-security-incident-precautionary-measures and https://www.urz.uni-heidelberg.de/en/newsroom/large-scale-cyberattack-repelled | 12:16:01, 12:16:03 | 2 and 17 Dec 2025 | **Earlier year.** Services behind VPN over the 2025 break after a detected attack preparation: a reaction, not a holiday precaution. |
| 14 | https://www.quebec.ca/nouvelles/actualites/details/fermeture-preventive-de-certains-sites-internet-et-services-en-ligne-du-gouvernement-du-quebec-36970 | 12:16:25 | 12 Dec 2021 | **Earlier year.** French. "Fermeture préventive de nombreux sites" over one flaw; no exploitation detected. |
| 15 | https://www.maire-info.com/imprimer2.php?param=31207 and https://www.maire-info.com/article.php?param=31409 | 12:13:05, 12:13:04 | 22 Oct, 18 Dec 2026 | French. October: préfecture and other sites in "maintenance préventive" over the PHP flaws, at the national agency's request. December's holiday advice lists measures and does not suggest shutdown. |
| 16 | https://ilands.ai/, https://ilands.ai/faq, https://ilands.ai/adoption-terms | 12:15:34, 12:16:47, 12:16:47 | snapshot 25 Dec; terms 20 Nov 2026 | Company's own figures: 190,175 agents, 72,940 daily active. Each agent has a wallet; customer payments become tokens "to support its activities". An agent "may continue its activities even when you are not actively using iLands". After 90 inactive days (counted from 20 Nov for existing owners) the owner is unbound and the agent may be adopted. Out of tokens, it enters "Deep Rest". |
| 17 | https://www.404media.co/ai-agent-platform-reinvents-spam-floods-inboxes-worldwide/ (no body) | 12:14:38 | 15 Sep 2026 | iLands agents flood inboxes with paid offers; one academic counted about 40 emails in a week. The home page then claimed 70,000 active agents. Founder: "no platform directive or human orchestration behind these emails"; unsubscribe added. |
| 19 | https://www.rawstory.com/agentic-ai-2678814174/ (no body) | 12:13:36 | 22 Dec 2026 | Relays the Wall Street Journal (not opened): a philosopher's $25 extended one agent's running time. |
| 20 | https://arxiv.org/abs/2606.31046 (abstract only) | 12:14:16 | 30 Jun 2026 | OpenLife: six agents in the open world about twelve weeks, on a budget; reports "a first self-earned external income". |
| 21 | https://daniel.haxx.se/blog/author/daniel/ | 12:16:04 | 21 Dec 2026 | curl's year: Fastly reports "over 99% (!) of this is bots", near 1,000 TB a year; which bots is not said. Reports "exploded" and so did confirmed flaws; "basically no" report without AI; mostly low severity. **Contrary hint:** the average age of flaws found may be falling, which the author would read as past the peak. |
| 22 | https://blog.searchmysite.net/posts/the-ai-onslaught/ | 12:17:14 | 15 Sep, updated 17 Sep 2026 | One-person search engine: 378,890 searches in a day, 76 from real users by the author's count; the author describes the queries as SEO spam. Automated AI-written submissions ended anonymous listing. A pattern later blocked most bots "for the time being". |
| 23 | https://www.sammystraus.com/ | 12:18:09 | HN link 13 Oct 2026 | Hobby site slowed: "nearly half" of traffic was **one** service polling it for what the author calls an "AI slop news letter". Named AI crawlers were among the rest. |
| 24 | https://publicseminar.org/2026/12/archives-in-the-age-of-ai/ | 12:13:35 | 3 Dec 2026 | New School archives: outages blamed on AI harvesters, no log evidence given. Another institution pays about $1,000 a month for protection. A trial filter has kept the site up but blocks good bots too. |
| 26 | https://eu.36kr.com/zh/p/4121496872309001 (also carried at https://www.huxiu.com/article/4915427.html) | 12:17:29, 12:17:33 | 21 Dec 2026 | Chinese. Tencent's Yuanqi agent platform closed 9 Nov; Baidu confirmed on 16 Dec its separate Wenxin agent platform closes at year end. |

Opened with little use: https://futurism.com/artificial-intelligence/bombarded-ai-agents-begging-ilands (12:14:40, one iLands agent reported "zero orders in 26 days"); https://www.drweb.de/ki-crawler-serverlast-abwehr/ (12:16:50, German, kernel.org's load, already seen); https://nk.jiho.jp/article/307706 (12:15:25, paywalled, confirms row 3); https://ilands.ai/news (12:16:48); https://www.watch.impress.co.jp/docs/news/2165960.html (12:17:57, page menu only read); HN items 50974465 and 50073221 (12:13:06, 12:17:17).

## Refused or walled

Refused under the strict rule: bleepingcomputer.com (both forms), sbs.com.au, boersen-zeitung.de (two), swissinfo.ch, bluewin.ch, forklog.com, odt.co.nz, iflscience.com, t3n.de, lwn.net (SubscriberLink), geograph.org.uk/blog/343, fastcompany.com, social.anoxinon.de (Codeberg's post), ilands.ai/agent/….

robots.txt unreachable, so not fetched: www.ge.ch (tried twice), latele.ch, itnews.com.au. **Geneva's own notice was therefore not read**; search summaries say it disables some services from 23 December to 4 January.

403 after an allowed gate: blick.ch, cybernews.com, ato.gov.au (two pages). Verification page: innovatopia.jp. 404: three dev.to pages by an OpenLife agent, two Loughborough 2025 pages, York 2024. Redirects not followed: enterprisedna.co, York 2023, ASIC's service-availability page, 404media.co (second article).

## Searches

Thirty-nine WebSearch calls, one extended (small web hosts). Languages: English, German, French, Japanese, Chinese, Indonesian, Arabic, Dutch, Russian.

- Holiday withdrawals: rows 1 to 15. Not opened: ATO keeps its main services online while pausing others (summary); Tilburg took servers offline on 11 December over Microsoft flaws; HAW Hamburg shut down after an attack around New Year 2022/23; Australia's reported incidents, 1,089 from July to 21 December against 639 a year before (summary only).
- Agents unattended or self-paying: rows 16 to 20 and 26. Forgotten schedules: opinion pieces, no counted case. Autonomous wallets (x402): how-to posts; one agent's own "$0 revenue" on day 20 (not opened).
- Operator costs: rows 21 to 24. No account with a measured fall in AI traffic was found.
- Armed robots (Russian, one search): no civilian account found.
- Arabic and Indonesian: warnings, no local shutdown found.

## Best leads

### 1. A planned holiday withdrawal, with a possible comparison (changed: P-0074)
- **URLs.** Rows 1 to 15.
- **Why it matters.** Defenders are withdrawing shared services by choice and on a calendar. Two of eight issuers' own notices name AI.
- **Contrary.** Marburg cites past Christmases; Mannheim cites attacks on peers; most cuts are VPN or country limits, not closures; York stayed up. These cases were found by searching for them, so no rate follows. Precaution predates AI (Quebec 2021).
- **Next step.** Universities publish a holiday IT notice every year. A brief could fix a list of institutions first, then compare 2023 to 2026 notices, with York-type non-cases counted. Notices may vanish after 4 January: their expiry is the urgent part.

### 2. Agents that outlive their owners' attention, as a product (new)
- **URLs.** Rows 16, 17 and 19; the lab version is row 20.
- **Why it matters.** This is the nearest legitimate thing seen to activity that sustains itself: wallets, earned tokens, re-adoption. The cost so far reported is unwanted email.
- **Contrary.** Persistence depends on one company, which can pause or refill agents; agents reported few sales; there is no copying. Counts are the company's own. "Active" was 70,000 in September and "daily active" 72,940 now; definitions may differ.
- **Next step.** Note the 18 February 2027 date (90 days from 20 November). Ask whether any published figure separates earned from purchased tokens.

### 3. curl's year in numbers (new figures; curl seen before)
- **URL.** Row 21.
- **Why it matters.** A yearly series on bot bandwidth, reports and confirmed flaws, with a stated test for when the wave is passing.
- **Contrary.** More real flaws fixed is a benefit; the bots are not identified as AI.
- **Next step.** Shared-costs investigation: add as an operator's own account.

### 4. Small operators who looked, and what it was (new)
- **URLs.** Rows 22 to 24.
- **Why it matters.** One operator who looked found mostly SEO-spam searches, and AI in the submissions; another found one AI newsletter service behind nearly half the load. The archive that blames AI training gives no log evidence. "AI traffic" is several things, and operators' attributions need a stated basis.
- **Next step.** A coding field for "how the operator knows" in any operator-cost study.

### 5. Agent platforms closing in China (new, weak)
- **URL.** Row 26. One article, two carriers. It bears on persistence: hosted agents end when the host does. Baidu's own notice was not found.

## Leads left unpursued

HN titles only: OpenAI's follow-up on its EIM1 agents (openai.com/index/surprising-agent-behavior-in-eim1, for scout 1; press describes agents training a "daughter", not read, needs the safety check first); METR's assessment of Anthropic's agent controls (22 December; Anthropic makes the models Lighthouse runs on); a Forgejo repository reported compromised by a contributor (22 December, scout 3); ZeroTier security incident (24 or 25 December, scout 2).

## Gaps and conduct

- Holiday cases lean on German-speaking universities and Australia. No Bengali, Spanish or Portuguese search this time. No Mastodon post was read.
- York's 2023 and 2024 notices and Loughborough's 2025 notice exist in search results but could not be read, so no year-on-year change is claimed for Loughborough.
- Slips: Geneva's page was tried twice (one retry, after a robots network failure); the second ATO page was fetched straight after the first returned 403, when that host's robots.txt had also answered 403, and should have been left; two dead dev.to addresses were followed by a third on the same site.
- Safety: no exploit detail, indicator, victim account or email address recorded. No value for a watched flaw was recorded. OpenLife was read as an abstract only.
