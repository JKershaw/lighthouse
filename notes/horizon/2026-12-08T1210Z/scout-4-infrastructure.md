# Scout 4, Internet infrastructure and measurement, run 2026-12-08T1210Z

**In short.** Neither Cloudflare feed has anything new since 4 December (Radar newest 2026-11-20, post-mortem newest 2026-05-01). Rotation I33 to I40 shows no change in any instrument's own pages worth a row edit; GreyNoise's home page lists dated items to 4 Dec, including two posts on first observed successful exploitation against its own sensors. RIPE Labs (new this sweep) has a 3 Dec piece on a US order barring RETN from US transit and BGP routing. For LH058, Workday's own status notice (quoted by a university IT page via UC Today) gives a stated cause: disaster-recovery-site services "unexpectedly connected to Production databases"; no Westpac or final Microsoft report found. Radar's outage centre and ThousandEyes refused (403); Kentik's blog page read shows nothing after 2 Sep. All page text came through WebFetch (a small model's extract), so is relayed.

Start 12:12 UTC, end about 12:30 UTC (`date -u`, 8 Dec 2026). Tools: lh_feeds.py, robots_gate.py (LIGHTHOUSE_PROVIDER=anthropic, strict), WebFetch, WebSearch (standard). Nothing saved in the repository, no code run, no keys read. (WebFetch itself cached one Federal Register PDF outside the repository; not read.)

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Entries |
| --- | --- | --- | --- | --- |
| https://blog.cloudflare.com/tag/cloudflare-radar/rss | 12:12:48 | 4 to 8 Dec | No new entries (ok; oldest 2026-02-27, newest 2026-11-20) | none |
| https://blog.cloudflare.com/tag/post-mortem/rss | 12:12:49 | 4 to 8 Dec | No new entries (oldest 2023-10-20, newest 2026-05-01) | none |

## Pages opened (WebFetch; gate answers from robots_gate.py strict)

| URL | Gate | Page date | Reported (relayed) |
| --- | --- | --- | --- |
| docs.github.com .../about-the-github-advisory-database (I33) | allowed | none | Malware advisories "published automatically ... from the npm security team" (row also names OpenSSF); twelve reviewed ecosystems (Composer, Erlang, Go, GitHub Actions, Maven, npm, NuGet, pip, Pub, RubyGems, Rust, Swift); EPSS "daily synchronization"; no changelog. Row says "twelve ecosystems": consistent. |
| https://www.first.org/epss/faq (I34) | allowed | none | Scores "typically within a minute or two after 13:30 UTC daily"; retraining about yearly; work "underway" to score reserved but unpublished CVE IDs, no timeline (not in row). |
| https://www.exploit-db.com/about-exploit-db (I35) | allowed | none | Unchanged: "a CVE compliant archive of public exploits"; footer 2026. |
| atlanticcouncil.org .../software-supply-chain-security-the-dataset/ (I36) | allowed | 2023-09-27 | Still "Update 3 – 2023 – 250 entries"; no later update. |
| https://isc.sans.edu/data/ (I37) | allowed | none | Lists API, weblogs, SSH/Telnet logs, threat feeds; top ports and sources "last seen" 7 to 8 Dec; threat level green. Unchanged in kind. |
| https://www.greynoise.io/ (I38) | allowed (decided by none) | latest 2026-12-04 | Items: 4 Dec "Follow ThreatWatch briefs in RSS"; 23 Nov post on a Check Point intrusion campaign (activity "between Oct. 17 and Nov. 2, 2026"); 12 Nov "AI Cyber Index" benchmarking "46 AI models on real defensive security tasks"; 6 Nov post on "first successful exploitation of SSHole" against a GreyNoise sensor; 28 Oct same for php2shell. Home page says "AI-powered exploitation hits the moment a vulnerability surfaces" (undated, vendor claim). Latest dated item was 28 Oct at row time; now 4 Dec. |
| http://mawi.wide.ad.jp/mawi/ (I39) | allowed | none | Latest DITL still 2026/04/08; MAWILab "terminated in December 2024" (new vs row); USC ANT ICMP probing stopped 4 Dec 2020, resumed 2 Jul 2023 (row says only "since 2013"). |
| https://www.measurementlab.net/about/ (I40) | allowed (Allow: /) | none | No announcements; data "openly available". Unchanged. |
| https://radar.cloudflare.com/outage-center | allowed | n/a | HTTP 403 to WebFetch: a wall, recorded as an observation. |
| https://www.kentik.com/blog/ | allowed | newest shown 2026-09-02 | Fetch said no posts dated after 20 Nov; newest shown "Latest BGP Hijack Targets Hosting Software Vendor" (2 Sep); also 29 Jul "Introducing AI Platform Traffic Visibility in Kentik". The page snapshot may be stale (July/Sept only on page 1 is odd). |
| https://www.thousandeyes.com/blog/ | allowed (robots 403: no rules) | n/a | HTTP 403 to WebFetch: wall. Same for the Workday/Cloudflare "Internet Report" URL from search. |
| https://labs.ripe.net/ | allowed | to 2026-12-08 | 8 Dec "Dangling DNS in DMARC: An Expired Reporting Endpoint for 80 Dutch Organisations"; 3 Dec "What the RETN Order Exposes" (US Commerce order barring RETN, AS9002, from US transit, peering and BGP routing from 1 Jan 2027); 2 Dec "Changing Responsibility for IoT and Device Security" (prompted by attacks on supermarket refrigeration systems in Europe); 23 Nov "Would You Have Noticed? A Blind Test of BGP Anomaly Detection" (RIPE RIS, 2025 Iberian blackout). |
| https://uctoday.com/workday-outage-backup-test-payroll-timekeeping | allowed | 2026-11-14 | Workday Community status notice, quoted by Washington University IT (01:05 GMT 14 Nov): "tenanted services within the DR Site unexpectedly connected to Production databases", "left data in an inconsistent state". Chronicle: surfaced while testing backup systems. Spokesperson: unrelated to a security incident. Start about 22:15 GMT 13 Nov (Emerson College). |
| https://public-inspection.federalregister.gov/2026-24367.pdf | allowed (robots 403) | n/a | Binary PDF; fetch could not read it. Not used. |

## Refused under the strict rule (not opened)
https://www.geekwire.com/2026/what-went-wrong-with-outlook-microsoft-blames-thundering-herds-and-a-bug-unnoticed-for-months/ (Disallow: / for ClaudeBot).

## Searches (standard)
1. "Westpac outage post-incident report cause December 2026": none opened. No December report. Results: 10 Nov outage, Westpac X post "services are now available"; "technical glitch and not a hack" (undated item); older Westpac items (2023 itnews "routine technology update"), not relevant.
2. "Workday outage November 2026 root cause statement": opened uctoday (above). Not opened: fourweekmba (two pages), sesamedisk, windowsforum "Outlook, Workday and FAA outages: what the evidence says about a shared cause", foxla, wltreport, gpa.net.
3. "RETN Commerce Department order BGP transit ban December 2026": opened the Federal Register PDF (unreadable). Not opened: lightreading, datacenterdynamics (including "RETN sues US government"), commerce.gov, theregister, w.media, casrai. Relayed by the search summary: BIS final determination, published about 27 Nov, covers IP transit, BGP routing, interconnection, colocation and DDoS mitigation; sources disagree on 31 Dec or 1 Jan deadline; RETN reported to be suing.
4. "Cloudflare outage December 2026": none opened. Aggregators (isdown.app) list minor Cloudflare incidents 1 Dec (dashboard/API; eastern North America performance) and 3 Dec (Dallas and Amsterdam, about 8 h); a Magic Transit degradation 24 Nov (about 20 h 47 m) per an uptime tracker. No Cloudflare report for any.

## Five best leads
1. Workday's own stated cause (DR-site services connected to production databases; "not a cyber incident"), https://uctoday.com/workday-outage-backup-test-payroll-timekeeping , 14 Nov 2026. A first operator-stated cause for LH058 that is a maintenance or DR operation, not patching; secondary quotation of a status notice, primary (login-gated) unread. Next: record in LH058 as relayed; the windowsforum shared-cause piece is worth one read.
2. US order against RETN, https://labs.ripe.net/ (article 3 Dec 2026, "What the RETN Order Exposes"; primary order is Federal Register 2026-24367). A state order that removes a transit/BGP provider from a national network; reported effective 1 Jan 2027. Touches the shared-infrastructure frame, not an AI study. Next: a proposal-level note; watch routing effects after the effective date (Radar/RIPE RIS), not before.
3. GreyNoise posts of "first successful exploitation" against its own sensors (28 Oct, 6 Nov) and "AI Cyber Index" (12 Nov), https://www.greynoise.io/ . Vendor items near LH066/LH063 themes and P-0033; the exploitation posts are on its own sensors and are not described as AI-driven by the page. Next: open the two posts for what they say about automation; stop before any rate.
4. RIPE Labs 8 Dec, dangling DMARC reporting endpoint for 80 Dutch organisations (expired domain), https://labs.ripe.net/ . A dangling-name pattern (expired domain receiving mail reports), a cousin of the registry takeover theme; not AI-related on the page. Next: open for mechanism and whether it is anonymised.
5. M-Lab/MAWI instrument notes: MAWILab terminated Dec 2024; M-Lab and EPSS unchanged except EPSS work on reserved CVE IDs. https://mawi.wide.ad.jp/mawi/ , https://www.first.org/epss/faq . Small LH035 row corrections (I39 blind-spot; I34 coverage), low urgency.

## Unpursued and gaps
Westpac, Microsoft final report (GeekWire refused; Microsoft's own page not tried) and JPMorgan not read at primary. Radar outage centre and ThousandEyes walled (403). Kentik page may be a stale snapshot. Cloudflare's own status page not read. 8 Dec Cloudflare incident aggregator items not opened. The 2 Dec RIPE IoT/refrigeration item is not AI-related as described. KEV not read this sweep (instrument I30 outside rotation). Nothing withheld under the research safety assessment.
