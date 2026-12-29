# Scout 4, Internet infrastructure and measurement, run 2026-12-29T1210Z

**In short.** A quiet holiday interval. No new large outage with a stated cause was met; Azure's history shows no newer post-incident review than JR7S-M18 and YG6T-SK8. Cloudflare reports a short route leak by an unnamed peer (28 Dec). Two instruments on agent or AI-marked traffic are new to these logs, both older than the interval: GreyNoise's tracker (11 Dec) and a dataset whose pointer is withheld. No new measure of agent or crawler load on a shared service, and no evidence that such load is falling, was found in the searches; that says nothing about absence.

Start: first fetch 12:12:03 UTC; end of reading 12:14:45 UTC, log written by 12:15:22 UTC (`date -u`, 29 Dec). Tools: lh_feeds.py; robots_gate.py (provider anthropic, strict) immediately before each curl (User-Agent `Lighthouse-research`, no redirect following); local text extraction; standard WebSearch (its summaries are leads only). Anthropic makes the model this scout runs on.

## Direct publication checks (interval 25 to 29 Dec unless said)

| Endpoint | UTC | Result |
| --- | --- | --- |
| https://blog.cloudflare.com/tag/cloudflare-radar/rss | 12:12:03 | none (newest 16 Dec) |
| https://blog.cloudflare.com/rss | 12:12:04 | none (newest 23 Dec) |
| https://labs.ripe.net/feed.xml ; https://letsencrypt.org/feed.xml | 12:12:04-05 | none (newest 18 and 10 Dec) |
| https://blog.apnic.net/feed/ | 12:12:05 | two retrospectives (post-quantum, RPKI); no incident |
| https://www.cloudflarestatus.com/history.rss | 12:12:06 | maintenance; a route leak, two dashboard faults, a billing fault |
| https://www.githubstatus.com/history.rss ; https://status.openai.com/feed.rss | 12:12:12 | none |
| https://status.claude.com/history.rss | 12:12:13 | one (27 Dec) |
| https://status.cloud.google.com/en/feed.atom ; https://azure.status.microsoft/en-us/status/feed/ | 12:12:13 | nothing dated in interval (Google's feed reaches only early Nov; Azure's is empty) |
| https://status.aws.amazon.com/rss/all.rss | 12:12:14 | one minor Amazon Connect metrics issue (28 Dec, resolved) |
| https://diff.wikimedia.org/feed/ ; https://status.sr.ht/index.xml ; https://blog.codeberg.org/feeds/all.atom.xml ; https://blog.arxiv.org/feed/ ; https://kinsta.com/feed/ | 12:14:29-34 | nothing relevant |
| https://www.thousandeyes.com/blog/rss.xml ; https://www.kentik.com/blog/feed.xml ; https://about.readthedocs.com/blog/atom.xml | 12:12-14 | 403; 404; 404 |

## Pages opened (gate allowed; 200)

| URL | UTC | Page date | What it says (attributed) |
| --- | --- | --- | --- |
| https://www.cloudflarestatus.com/incidents/kxgowb1vekx6 | 12:12 | 28 Dec | 17:35 to 18:10 UTC: "One of Cloudflare's peers experienced a route leak, affecting network performance in South America." Peer not named. |
| https://www.cloudflarestatus.com/incidents/v17wnpxzsg3p , /51k7cxbjprwx , /4m4ump8uy66q | 12:12 | 26 to 28 Dec | Dashboard unavailable to some users twice ("data plane traffic is not impacted"); AI Search overcharging reports. No causes. |
| https://status.claude.com/incidents/vvbkfxvwkx5m | 12:12 | 27 Dec | Anthropic: an "upstream cloud provider issue" left some Claude Code on the web and Cowork sessions unresponsive; "Some files in cloud sessions may be missing or damaged". Provider not named in what was read. |
| https://www.greynoise.io/ and /blog/rss.xml | 12:12 | 9 to 21 Dec | GreyNoise (sells the data): from 11 Dec "tracking Internet attack activity that carries detectable signs of AI: named AI offensive frameworks ... and habits common in AI-written attack tooling". |
| (pointer withheld) | 12:13 | | A public dataset of one agent fleet's traffic exists; pointer withheld pending a safety assessment. |
| https://developers.cloudflare.com/radar/release-notes/ | 12:13 | 26 Oct entry | Cloudflare: a bug in its Markdown for Agents savings metric included non-AI-bot conversions, "overstating the median response size since August 27"; history corrected. |
| https://commoncrawl.org/blog | 12:13 | 8 to 21 Dec | December crawl and web graph released; 8 Dec guide to a tool for "reliable, efficient and polite bulk downloads". |
| https://azure.status.microsoft/en-us/status/history/ | 12:14 | 14 Dec | No new review. |
| https://blog.github.com/changelog/feed/ (feed); https://blog.apnic.net/2026/12/28/three-of-the-best-rpki-7/ (not read) | 12:12-14 | | Nothing used. |

## Rotation I33 to I40

- **I33 GitHub Advisory Database: URL moved.** The row's docs page now 301s to https://docs.github.com/en/code-security/concepts/vulnerability-reporting-and-management/github-advisory-database (200). It says malware advisories are published from "the npm security team and the OpenSSF Malicious Packages repository": consistent with the row. Small row edit (URL) possible.
- I34 https://www.first.org/epss/faq: unchanged from 8 Dec (daily after 13:30 UTC; work "underway" on reserved CVE IDs).
- I35 https://www.exploit-db.com/about-exploit-db ; I36 Atlantic Council dataset page (still 250 entries, Update 3); I40 https://www.measurementlab.net/about/ : no change seen.
- I37 https://isc.sans.edu/data/ and feed: same kinds of data; current to 28-29 Dec. (A later diary page hit a block redirect, below.)
- I38 GreyNoise: new tracker (above); blog 21 Dec (alerting product).
- I39 http://mawi.wide.ad.jp/mawi/: latest long trace still 2026/04/08.
- I40 blog https://www.measurementlab.net/blog/: posts of 16, 22, 23 Dec (own-server package, community review, IMC hackathon); titles only.

## Refused or walled

- Walls, stopped at host: https://isc.sans.edu/diary/rss/33648 ("1.1.1.1 Leaves Belgium") 302 to /blockme.html; https://www.humansecurity.com/learn/blog/ 403; https://radar.cloudflare.com/ai-insights 403; https://www.baselland.ch/politik-und-behorden/besondere-behoerden/landeskanzlei/bl-digital-plus/aktuelles 403; https://viz.greynoise.io/articles/9a21fe84-83f8-4a15-a4b1-30baa011bce6 403; thousandeyes.com feed 403.
- Refused under the strict rule (ClaudeBot), not fetched: https://pulse.internetsociety.org/feed/ ; https://sbs.com.au/news/article/government-services-to-go-offline-over-christmas-amid-heightened-cyber-attack-risk/qvylkmb56 ; https://www.dawn.com/news/2053646/cyberattack-fears-take-australian-govt-services-offline ; https://www.swissinfo.ch/ger/kanton-solothurn-schr%C3%A4nkt-online-dienste-tempor%C3%A4r-ein/92589298
- ato.gov.au not tried: walled in the 25 Dec sweep.

## Searches (standard)

Crawler load Dec 2026; outage root cause 26 Dec; services disabled because of agents; new AI-traffic datasets; HUMAN's December report; 1.1.1.1 Belgium; crawler traffic falling or overstated; agents overwhelming servers; BGP, DNS or CA incidents; holiday service suspensions; ATO offline services; Basel-Landschaft notice. Load and incident searches returned mostly 2025 to August 2026 material, nothing new opened from them.

## Five best leads

1. **GreyNoise's tracker of attack traffic with "signs of AI"** (https://www.greynoise.io/). New to these logs. Why: a standing, sensor-side measure of AI-marked activity on shared addresses, a candidate instrument for the watch. Contrary: a vendor's markers (tool names, coding habits) show neither autonomy nor spread; false and missed attributions unknown; method and counts unread (tracker host 403). Next: read its method post if one is published on www.greynoise.io; bears on the attribution thread.
2. A public dataset of one agent fleet's traffic exists; pointer withheld pending a safety assessment.
3. **Canton Solothurn reported to restrict online services** (swissinfo URL above, refused: headline seen in search only). Would add to Basel-Stadt and Basel-Landschaft, both already logged. Why: defence against expected attack removing public services. Contrary: page unread; reason unknown, no AI link established. Next: a primary so.ch notice.
4. **Cloudflare's correction of its agent-format savings metric** (release notes, 26 Oct). Why: an overstatement in an instrument (I09) that reports how much agent-friendly formats cut load. Contrary: a narrow bug, corrected by the operator; it says nothing on total agent load.
5. **28 Dec route leak** (status page above). A non-AI baseline for shared-infrastructure degradation: 35 minutes, one region. Contrary: nothing links it to AI or automation; cause and peer unstated.

## Unpursued, gaps, conduct

Unpursued: the upstream provider behind the 27 Dec Claude incident; M-Lab's December posts and HERMES; Common Crawl's download tool; ATO's and other Australian agencies' notices (the 25 Dec sweep logged the wave). Cloudflare's 1.1.1.1 withdrawal from Belgium takes effect 2 Jan (logged 11 Dec); worth a look after that date as a non-AI deliberate loss of service. Not read: Radar outage centre, ThousandEyes, Kentik, NANOG.

Conduct: the isc.sans.edu block came after two earlier 200 reads of that host; no request followed it. The ISC data page and GreyNoise home page printed network addresses on screen; none recorded or visited. No study CVE looked up; no LH069 material. Bodies held in scratch only. Only this file written in the repository. Research safety: nothing withheld; lead 2 kept to headline level.
