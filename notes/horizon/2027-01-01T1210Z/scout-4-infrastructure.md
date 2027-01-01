# Scout 4, Internet infrastructure and measurement, run 2027-01-01T1210Z

**In short.** A quiet holiday interval. No new large outage with an operator's final cause was met. Two deliberate withdrawals of service have operator-stated causes: arXiv paused new registrations after password-reuse logins, and Canton Solothurn restricted online services as a precaution (read through a news agency report; the canton's own page was not fetched). Neither page states an AI link. No new dated measure of agent or crawler load on a shared service, and no method page for GreyNoise's tracker, was found in the searches and pages below; that says nothing about absence.

First fetch 12:12:04 UTC, last 12:14:34 UTC (`date -u`, 1 Jan 2027). lh_feeds.py; robots_gate.py (provider anthropic, strict) before each curl (User-Agent `Lighthouse-research`, no redirect following); standard WebSearch (leads only). Anthropic makes the model this scout runs on.

## Direct publication checks (since 29 Dec)

| Endpoint | UTC | Result |
| --- | --- | --- |
| https://blog.cloudflare.com/tag/cloudflare-radar/rss | 12:12:04 | none (newest 16 Dec) |
| https://blog.cloudflare.com/rss | 12:12:04 | none (newest 23 Dec) |
| https://labs.ripe.net/feed.xml | 12:12:05 | none (newest 18 Dec) |
| https://letsencrypt.org/feed.xml | 12:12:05 | new: https://letsencrypt.org/2026/12/30/community-gratitude.html |
| https://blog.apnic.net/feed/ | 12:12:06 | two retrospectives (30, 29 Dec UTC); not opened |
| https://www.greynoise.io/blog/rss.xml ; https://commoncrawl.org/blog/rss.xml | 12:12:06-07 | none (newest 21 Dec) |
| https://www.cloudflarestatus.com/history.rss | 12:12:07 | maintenance; a Phoenix interconnect fault; an R2 custom-domain fault |
| https://www.githubstatus.com/history.rss | 12:12:07 | two Actions incidents (30, 31 Dec) |
| https://status.openai.com/feed.rss | 12:12:07 | one (31 Dec) |
| https://status.claude.com/history.rss | 12:12:08 | one, app purchases (1 Jan); not opened |
| https://status.cloud.google.com/en/feed.atom ; https://azure.status.microsoft/en-us/status/feed/ | 12:12:09 | nothing new (Google's one entry is from Nov; Azure's is empty) |
| https://status.aws.amazon.com/rss/all.rss | 12:12:09 | gap: newest entry 15 Sep, yet the 29 Dec log reports a 28 Dec item from this feed; unexplained |
| https://diff.wikimedia.org/feed/ ; https://status.sr.ht/index.xml ; https://blog.codeberg.org/feeds/all.atom.xml | 12:12:10-12 | none |
| https://blog.arxiv.org/feed/ | 12:12:14 | new: account security notice (29 Dec) |

## Pages opened (gate allowed; 200 unless said)

| URL | UTC | Page date | What it says (attributed) |
| --- | --- | --- | --- |
| https://blog.arxiv.org/2026/12/29/account-security-incident/ | 12:12:48 | 29 Dec, updated 31 Dec | arXiv: on 25 Dec it found "successful attempts to log in to arXiv.org using passwords obtained from other sites"; "new user registration has been temporarily suspended" as of 31 Dec "out of an abundance of caution over the holiday", to reopen 4 Jan. It had earlier paused and reopened (28 Dec) registration. No AI or automation claim. |
| https://www.nau.ch/politik/regional/kanton-solothurn-schrankt-online-dienste-temporar-ein-67218875 | 12:14:34 | 23 Dec | Keystone-SDA relaying the State Chancellery: access to eleven online services restricted 24 Dec to 4 Jan to listed European countries; a "reine Vorsichtsmassnahme" (pure precaution), no acute incident; the risk of "automatisierter oder gezielter Cyberangriffe" rises over holidays; more services may go offline if new critical flaws appear. |
| https://www.cloudflarestatus.com/incidents/0f4y1p51axmn | 12:12:35 | 30 Dec | Cloudflare: R2 custom domains on paused zones failed 29 Dec 12:02 to 30 Dec 01:57 UTC. No underlying cause in what was read. |
| https://www.cloudflarestatus.com/incidents/0cff0oosv7m5 | 12:12:35 | 30 Dec | Cloudflare: "a hardware failure affecting a small number of Cloudflare Network Interconnect (CNI) connections in Phoenix". |
| https://www.githubstatus.com/incidents/7tc25rmr251l | 12:12:35 | 30-31 Dec | Delayed Actions job starts; "A detailed root cause analysis will be shared". No cause yet. |
| https://www.githubstatus.com/incidents/2cybvqg9d47d | 12:12:36 | 30 Dec | Delayed runner-group updates; same promise of a later analysis. |
| https://status.openai.com//incidents/01MB7AAGHASVXSPJ2ZP2PPWX8S (308) then https://status.openai.com/incidents/01MB7AAGHASVXSPJ2ZP2PPWX8S | 12:12:47-55 | 31 Dec | About 18 minutes of errors in ChatGPT Work and Projects; no cause. |
| https://letsencrypt.org/2026/12/30/community-gratitude.html | 12:12:48 | 30 Dec | Says it protects 780 million websites; plans post-quantum certificates in 2027. No incident. |
| https://azure.status.microsoft/en-us/status/history/ | 12:12:48 | 14 Dec | Newest reviews still JR7S-M18 and YG6T-SK8. |
| https://www.greynoise.io/blog | 12:13:33 | n/a | Link list of posts; none of the slugs is a method post for the AI-marked tracker. |
| https://www.greynoise.io/blog/threat-actors-posing-as-ai-crawlers | 12:13:46 | 28 Aug | GreyNoise (sells the data): scanners forging AI companies' crawler names, Anthropic's among them, asked for secret-bearing files; "none of the six requested /robots.txt" within one cluster. Older than the interval; no earlier log entry found by grep. |
| https://securityaffairs.com/206010/... (301) then https://securityaffairs.com/205921/ai/artex-cyberstrikeai-and-more-tracking-the-rise-of-offensive-ai-frameworks.html | 12:13:33-45 | Dec (cites data to 16 Dec) | Counts of exposed hosts running offensive AI frameworks, using Hunt.io's data. Not GreyNoise's method; not used further. |
| https://www.greynoise.io/category/greynoise-research (301, not followed) | 12:13:26 | | Nothing read. |

## Rotation I41 to I48 (last rotation 11 Dec)

| Row | Page (200; UTC 12:13) | Since 11 Dec |
| --- | --- | --- |
| I41 | https://www.caida.org/catalog/datasets/as-facilities/ | Nothing new: April 2017 data, "Last Modified June 24, 2020". |
| I42 | not fetched | Skipped: DNS Coffee's terms forbid automated access. |
| I43 | https://docs.docker.com/docker-hub/usage/ | No dated change. Unauthenticated limit still 100 per IPv4 or IPv6 /64. Page also states an "abuse rate limit" on all requests, "thousands of requests per minute"; not in the row, age unknown. |
| I44 | https://huggingface.co/docs/hub/models-download-stats | No change seen (GET and HEAD count; GGUF double count; publisher-only granular logs). |
| I45 | https://netlas.io/pricing then /pricing/ (308) | No change: 50 requests a day free; newest date on page 27 Nov. |
| I46 | not fetched | Behind an Anubis challenge on 20 Nov and 11 Dec; not retried. Unknown. |
| I47 | https://www.nist.gov/itl/nvd | Nothing after 26 Aug. |
| I48 | https://stat.ripe.net/docs/data_api (302) then https://stat.ripe.net/docs/data-api/ripestat-data-api | **URL moved** (small row edit). Same terms: 8 concurrent requests, plan to remove HTTP; "Last updated" blank. |

## Thread questions

- **Deliberate withdrawal with stated cause:** arXiv and Solothurn, above. Both are defence-side losses of service; neither names AI.
- **Load of agents or crawlers:** nothing new and dated in two searches. Results were Cloudflare's Year in Review coverage and older accounts.
- **GreyNoise method:** no readable method page found (blog index, RSS, two searches). A search summary (unverified, source unclear) names two tracker categories, one for named frameworks and one for "likely AI agent behavior".

## Refused or walled

- https://so.ch/robots.txt unreachable at 12:14:15 and 12:14:28: so neither canton page (temporaere-einschraenkung-einzelner-online-dienste ; elektronische-fischerei-und-jagdverwaltung-derzeit-nicht-verfuegbar, both under https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/) was fetched.
- No 403 or 429 met. Not opened: swissinfo (refused on 29 Dec), viz.greynoise.io (walls us), radar.cloudflare.com (403 on 29 Dec).

## Five best leads

1. **Canton Solothurn restricted eleven online services over the holidays** (nau.ch above; canton's page https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/, unread). Why: a public body removed service by choice, citing automated or targeted attack risk; joins Basel-Stadt and Basel-Landschaft. Contrary: precaution, no incident, no AI link, a holiday practice may predate AI. Next: the primary when so.ch answers; watch for restoration on 4 Jan.
2. **arXiv suspended new registrations** (above). Why: a shared scholarly service narrowed access to defend against automated-looking account abuse. Contrary: arXiv reports reused passwords and limited accounts; no scale, automation or AI claim. Next: any follow-up after 4 Jan.
3. **Forged AI-crawler names used to hunt secrets** (GreyNoise, 28 Aug). Why: counts and blocking rules keyed on user-agent names can mix attackers with AI companies' crawlers, which bears on how agent load is measured. Contrary: one vendor's sensors; share of "AI crawler" traffic that is forged is unknown.
4. **GreyNoise's AI-marked tracker remains without a readable method.** Why: candidate instrument, unusable as evidence until its method is read. Next: rest until a method post appears.
5. **RIPEstat API documentation moved** (above). Why: instrument upkeep only.

## Unpursued, gaps, conduct

Unpursued: root-cause reports GitHub promised for 30 Dec; APNIC's retrospectives; Cloudflare's 1.1.1.1 withdrawal from Belgium (takes effect 2 Jan); the Hunt.io-based host counts (scouts 1 or 2); ATO and other Australian notices. Not read: Radar outage centre, ThousandEyes, Kentik, NANOG (no check of them this time).

Gaps: AWS feed discrepancy above; so.ch unread; I46 unknown; searches are English or German, one pass each.

Conduct: one cloudflarestatus URL was gated twice before its single fetch (a bug in my helper script). Some pages printed reader comments and user names on screen (nau.ch, arXiv blog); none retained. Bodies held in scratch only; only this file written. Research safety: nothing withheld; no indicators recorded.
