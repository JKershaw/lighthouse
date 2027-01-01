# Scout 7, Wildcard, run 2027-01-01T1210Z

**In short.** The holiday withdrawals have been gathered by one person into an open list: 157 organisations in 21 countries on 1 January, many more than Lighthouse had found. Issuers' reasons vary, and some are blank. One withdrawal was followed by an attack: Slovakia's Government Office cut some services on 21 December, naming AI agents among the threats, and reported an attack on 29 December; its essential services stayed up. Nobody says whether the early cut helped. Two small sites give their own numbers for AI traffic. Neither reports an outage, and on one the traffic fell away without explanation. No report read shows an AI agent spreading by itself.

- Start 12:11:56Z; last fetch 12:15:03Z (`date -u`); log written after.
- Tools: a scratch script running `robots_gate.py` (strict, provider anthropic), then `curl` (`Lighthouse-research`, redirects not followed). No WebFetch. Quotations are from page text; translations are mine. Page copies stay in the scratchpad.
- Languages opened: English, Japanese, Italian, German, Slovak, Hindi (the last five not opened last time). Search only or refused: French, Dutch, Spanish, Polish, Russian, Turkish, Arabic, Swedish, Norwegian.

## Direct publication checks

None assigned. Standing sources:

| Source | UTC | Status | Interval | Result |
| --- | --- | --- | --- | --- |
| https://hn.algolia.com/api/v1/ (14 queries, 3 items) | 12:12:16 to 12:14:41 | 200 | 29 Dec about 12:17Z to now | new stories; at most 14 per query, not the whole feed |
| https://lists.nanog.org/archives/list/[email withheld by Lighthouse]/latest | 12:12:20 | 200, gate allowed (robots 404) | first page, ten threads | one relevant (row 9); none names AI, agents or shutdowns in its title. No body kept. |

## Pages opened

Every gate below answered allowed; every status was 200.

| # | URL | UTC | Page date | Reported by the page |
| --- | --- | --- | --- | --- |
| 1 | (address held until LH071's second read, due by 18 January) | 12:14:16 | updated 1 Jan, 10:14 CET | "157 organisations in 21 countries", "switched off or restricted as a precaution or because of recovery from an incident". Gives dates, reasons, source links and screenshots. By its own account it is "not complete", began with web searches to 29 Dec, and is open to additions on GitHub. It later added services down after attacks, as "Incident recovery". Some reasons are blank; some are translated or shortened. |
| 2 | https://www.teraz.sk/slovensko/uv-sr-reaguje-na-rastuce-kyberneticke/1017250-clanok.html | 12:14:20 | 21 Dec | Slovak (TASR agency). Government Office limits or switches off some sites and services over Christmas, citing its security authority and CERT-EU on threats including "autonómnymi AI agentmi" (autonomous AI agents). |
| 3 | https://www.teraz.sk/najnovsie/urad-vlady-sr-celi-kybernetickemu-/1018809-clanok.html | 12:14:19 | 29 Dec | Slovak (TASR). The office reports an attack on its systems. Basic services "nie sú zasiahnuté" (are not affected). Some services had been switched off earlier as a precaution. AI is not named as the cause. |
| 4 | https://www.noviny.sk/slovensko/1306925-urad-vlady-sr-kyberneticky-utok-bezpecnost | 12:14:19 | 29 Dec | Slovak, same TASR source. Adds that on 18 Dec the security authority asked operators to consider disconnecting some systems for the holidays, to cut the number of possible targets. |
| 5 | https://telanganatoday.com/cyberattack-disrupts-rajasthan-government-portals | 12:15:01 | 25 Dec | IANS agency. Over 100 websites of India's Rajasthan state hit on 24 Dec; the IT department took systems offline and blames a wider ransomware wave. Property registration stopped. AI not named. |
| 6 | https://www.patrika.com/dholpur-news/cyberattacks-shake-up-online-systems-during-the-cold-season-21370434 | 12:15:00 | 30 Dec | Hindi. Same event, citing unnamed sources: more than 55 departments; work is returning to normal. AI appears only in police advice about faked voices. |
| 7 | https://newscompass.live/metas-ai-bot-came-to-us-7660-times-in-six-days-facebook-tells-such-bots-to-keep-out/ | 12:12:54 | 25 Dec | A small new site's logs since 19 Dec: Meta 7,660 requests, OpenAI 7,635, Anthropic 5,672 (Anthropic makes the model I run on). Together about 280 MB: "little for a server today". The site checked source networks. "The bots broke no rule of ours." It also read 41 robots.txt files and says Facebook bars Meta's own crawler. |
| 8 | https://dev.to/peateasea/i-think-the-bots-dont-like-me-anymore-3l6c | 12:12:59 | 10 May 2026 | A hobby blog on shared hosting. US traffic rose from about 8,000 hits and 700 MB (Sept 2025) to 50,000 hits and 12 GB (March 2026), then fell sharply from 19 to 24 March. The author cannot explain the fall. Most hits are not tied to a named bot. |
| 9 | https://lists.nanog.org/archives/list/[email withheld by Lighthouse]/thread/RJRSBLUJWCL6LOZNQISSBMECL4Y4VSFL/ | 12:13:51 | 29 Dec | An operator sees "more and more" attacks from cloud addresses and proposes that clouds limit how fast each customer opens new outbound connections. Ten comments, seven participants; only the opening message read. No AI claim, no figures. |
| 10 | https://status.latitude.sh/ | 12:15:02 | 31 Dec | Server host still rebuilding "on new infrastructure" since 7 Dec. New deployments and virtual machines unavailable; running servers unaffected. No cause in the part read. |
| 11 | https://status.paperspace.com/ | 12:14:59 | last update 23 Dec | AI computing host, owned by DigitalOcean according to the comment below. Console and password reset failing since 22 Dec; "the underlying cause has not yet been confirmed". A Hacker News comment of 30 Dec (item 51119058) instead says the platform was shut down voluntarily over "suspicious activity", according to a customer email. The status page does not say that. |
| 12 | https://www.itmedia.co.jp/enterprise/spv/2612/23/news037.html | 12:12:58 | 24 Dec | Japanese. National cyber office and IPA (17 Dec) say temporary shutdown of non-essential systems is one option where holiday cover is thin, and that AI may have been used to scout targets. IPA's own two advice desks close 29 Dec to 3 Jan. |
| 13 | https://www.laregione.ch/cantone/ticino/1963907/dati-usi-accesso-particolare-ateneo?noamp=mobile | 12:13:56 | 19 Nov | Italian. A Swiss university says outsiders reached a forms server between 9 and 17 Nov through a software flaw. No AI in this text. |
| 14 | https://hackaday.com/2026/07/25/how-film-industry-data-website-the-numbers-com-got-mauled-by-bots/ | 12:13:57 | 25 Jul | Film data site largely offline for months after bot load; much of the traffic came from prediction-market bots. Background: the site was already in the 24 November log. |
| 15 | https://www.wosu.org/politics-government/2026-06-17/dubbot-robot-retires-from-dublin-police-after-less-than-a-year-of-service | 12:14:22 | 17 Jun | Unarmed police patrol robot in Ohio returned to its maker; net cost $67,548, no incidents identified. Known case. |

Little used: https://therecord.media/arizona-cyberattack-university-ai (12:13:25, 28 Dec: US campus attacks, one institution calling its own AI-assisted); one Hacker News thread about row 1 (12:13:24; address held with it); https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein (12:14:17, German, already logged on 25 December); https://www.digitalocean.com/blog/an-update-on-last-weeks-customer-shutdown-incident (12:13:51, dates from 2019, irrelevant); HN items 51115480, 51143019, 51142296 (12:12:55 to 12:12:56, personal posts).

## Refused or walled

- Refused under the strict rule: rsi.ch, vrt.be, forklog.com, impots.gouv.fr, amarujala.com.
- Not fetched: dutchitchannel.nl (robots.txt 403), asnbank.nl (robots.txt 503).
- 403 after an allowed gate: beincrypto.com, lowendtalk.com, help.codecademy.com, lnu.se (see Gaps).

## Searches

Twenty-four WebSearch calls in the languages above: withdrawals, small sites and forums closing, hosts banning agents, armed robots (three), and follow-ups.

- France: a search summary says the tax authority's own notice calls its 31 Dec to 4 Jan closure planned maintenance. Row 1 quotes a "surge in cyberattacks". The notice is refused to us, so this is unresolved.
- A search summary of RSI says the Swiss university in row 13 attributed the theft to AI agents, mainly from the speed seen in logs. RSI was refused; not verified.
- No host found closing agents' accounts, no small site found closing in late December because of bots, no new armed-robot case. Absence here means little.

## Best leads

1. **An open list of the withdrawals (new).** Row 1. *Why:* it is the widest view yet of services going dark by choice, with screenshots that may outlast the notices. *Contrary:* crowd-sourced, started from web searches, and mixes precaution with recovery, so its totals are not a rate. Entries where I saw AI named are a minority, but I did not count. *Caution:* it includes universities and their reasons, so it could contaminate LH071 (see Gaps).
2. **Withdrawn, then attacked anyway (new).** Rows 2 to 4, one agency source. *Why:* it bears on whether switching off helps. *Contrary:* one case; the office does not say which systems were hit, whether AI was involved, or whether the withdrawal limited the damage. *Next:* the office's own statements, after 5 January.
3. **Small sites' own numbers for AI traffic (new to these logs).** Rows 7 and 8. *Why:* this answers last sweep's gap. *Contrary:* two sites. Row 7 calls the load small; row 8's traffic collapsed unexplained, which cuts against steady growth. These are mostly crawlers, not shown to be agents.
4. **Rajasthan's portals (new).** Rows 5 and 6. *Why:* over 100 government sites lost at once, outside the countries watched so far. *Contrary:* officials call it ransomware; no AI claim.
5. **Operators ask clouds to limit outbound connections (new).** Row 9. *Why:* a brake at the source would slow any automated scanning, whoever runs it. *Contrary:* one person's proposal; the replies were not read.

## Leads left unpursued

- Paperspace and Latitude.sh (rows 10, 11): two hosts impaired for weeks, causes unstated. Scout 4's ground.
- A customer's post that an AI support agent posing as a person cost them a flight (HN 51142296; one unverified account).
- Row 1's other entries outside education: notices not opened.

## Gaps and conduct

- **LH071 exposure:** row 1's page showed me its total of education entries and a few universities' reasons. None is recorded here. Whoever codes or reads for LH071 should not open that page before collection ends.
- **Rule broken:** lnu.se's robots.txt answered 403. The gate tool reports that as allowed, and my script fetched the page once before I noticed (403, nothing read). I then made the script stop on 403 or 429.
- Basel-Stadt's page was opened although already logged on 25 December. DigitalOcean's page was fetched at its redirect target after a fresh gate check.
- No Mastodon post was read: both servers refused last time and were not retried. Nothing opened from Africa or Latin America.
- No reopening was checked. No indicator, technique or actor name recorded.

Edited by the driving session before commit, under the research safety assessment: some details and pointers were generalised or removed.
