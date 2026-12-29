# Scout 6, Policy and institutions, run 2026-12-29T1210Z

**In short.** New to the logs: in one week (15 to 18 December) data-protection authorities in Spain, Sweden, the Netherlands and Austria published sharp rises in breach notifications and linked them, with differing strength, to AI. The Dutch one also says it received, in November, a notification of a large attack run with AI agents (bears on P-0061). None of the pages read states a method for the AI judgement; Spain's October report has no AI field. No formal AI Act proceeding seen; nothing new seen at CAISI, AISI, CSRC, NCSC UK or the two IETF working-group lists. FTC still not readable; Virginia's measures not found.

Start 12:12 UTC, end 12:13 UTC (`date -u`), 29 December 2026. Sonnet 5.6 scout. Tools: curl (User-Agent Lighthouse-research) after scripts/robots_gate.py (anthropic, strict), scripts/lh_feeds.py, pdftotext, WebSearch. Quotations are page text; translations are mine. Anthropic makes the models Lighthouse runs on.

## Direct publication checks

| Endpoint | UTC | Interval | Result |
|---|---|---|---|
| https://www.ncsc.gov.uk/api/1/services/v1/news-rss-feed.xml | 12:12 | since 25 Dec | ok; newest 9 Dec; no new entries |

## Pages opened (all gate: allowed)

| URL | UTC | HTTP | Page date | Attributed claim |
|---|---|---|---|---|
| https://www.autoriteitpersoonsgegevens.nl/actueel/ap-veel-meer-datalekken-door-cyberaanvallen | 12:12 | 200 | 17 Dec | Dutch AP: "aanwijzingen" (indications) in notifications that attacks used AI; "more than 500" cyberattack breaches in one week, against nearly 2,500 in all of last year. Last month a notification of a large attack "clearly AI-driven": with AI agents criminals viewed and stole data of nearly 3 million people. Organisation not named; basis for "clearly" not given. |
| https://www.imy.se/nyheter/kraftig-okning-av-personuppgiftsincidenter-som-beror-pa-dataintrang/ | 12:13 | 200 | 15 Dec | Swedish IMY: private-sector attack-caused incident reports 0.9 a day in H1 2026, 9 in November, 16 in December so far. Director-general: "Sannolikt" (probably) attackers more effective because of AI. Says earlier spikes were one processor hit, many controllers reporting; this autumn the number of individual incidents is rising. |
| https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-recuerda-necesidad-reforzar-medidas-seguridad-ante-incremento-brechas-datos-personales | 12:13 | 200 | 15 Dec | AEPD: 1,576 notifications in October, over five times October 2025; over 7,500 in 12 months against 2,765 in 2025. Attacks more capable, "en parte" through malicious AI use; does not say AI explains the rise. |
| https://www.aepd.es/documento/informe-brechas-octubre-2026.pdf | 12:13 | 200 | Nov | Monthly table: 287 (Oct 2025), 939 (Sep 2026), 1,576 (Oct). Of 1,520 by web form, means (not exclusive): phishing 750, unauthorised system access 798, ransomware-type 139. No AI field seen. |
| https://www.aepd.es/prensa-y-comunicacion/blog/incremento-de-las-notificaciones-de-brechas-de-datos-y-medidas-para | 12:12 | 200 | 21 Oct | Contrary: counts alone do not show breaches rose in proportion; concentration in tourism, via shared processors, can multiply notifications. |
| https://www.aepd.es/prensa-y-comunicacion/blog | 12:12 | 200 | n/a | Index only. |
| https://complexdiscovery.com/dutch-and-austrian-regulators-tie-surging-breach-notices-to-ai-assisted-attacks/ | 12:12 | 200 | 20 Dec | Secondary. Austria's DSB (notice 18 Dec) is reported to say notifications quadrupled by November from about 200 a month and to attribute this "mainly" to AI. Says neither the Dutch nor Austrian release explains how AI was decided. |
| https://complexdiscovery.com/spain-and-sweden-report-breach-notice-surges-as-both-regulators-flag-ai-in-attacks/ | 12:12 | 200 | 17 Dec | Secondary; used to find the primaries. |
| https://digital-strategy.ec.europa.eu/en/policies/ai-office and /en/news | 12:12 | 200 | news to 23 Dec | No AI Act proceeding seen in the text read. |
| https://www.nist.gov/caissi | 12:12 | 200 | n/a | Nothing new seen. |
| https://csrc.nist.gov/news , https://www.aisi.gov.uk/blog | 12:12 (AISI again 12:13) | 200 | AISI newest 10 Dec | Nothing in the interval seen. |
| https://datatracker.ietf.org/wg/aipref/documents/ , /wg/webbotauth/documents/ | 12:12 | 200 | newest 14 Dec, 6 Dec | No draft dated after 25 Dec. |
| https://www.gov.ca.gov/newsroom/ | 12:13 | 200 | 28 Dec | No item on the 11 December order's 72-hour encryption direction in the top listing. |
| https://www.governor.virginia.gov/newsroom/news-releases/ | 12:13 | 200 | n/a | Shell only; no release list in the text. |
| https://www.mofo.com/resources/insights/261202-us-ai-laws-2027-regulatory-calendar | 12:13 | 200 | 4 Dec | Law-firm cover page; the calendar itself not opened. |

## Refused, walled or failed

- https://dsb.gv.at/aktuelles/enormer-anstieg-von-meldungen-der-verletzung-des-schutzes-personenbezogener-daten-gemaess-33-dsgvo-data-breach-meldungen : refused under the strict rule (robots.txt unreachable). Not fetched.
- https://www.ftc.gov/news-events/news (a guessed address) and https://www.ftc.gov/industry/technology/super-intelligence (from search): both 404 with the same small "Page Not Found" body. Stopped there; FTC is a gap since 22 Dec.

## Searches (WebSearch; results are leads)

1 January 2027 laws on agents/bots; December regulator notices naming an AI agent; Virginia 15 December; AI Act proceedings; CNIL/ICO/Datatilsynet surges; FTC bots/agents; court rulings on agent access; dated cryptographic guidance; armed robots 27 December.
- 1 January: summaries give chatbot and automated-decision rules (California AB 1609, CCPA rules, Colorado HB 26-1263); none seen aimed at agents or automated traffic. Statutes not opened.
- Virginia: only the 23 October Executive Directive 6 and 18 September EO 22 surfaced; nothing dated 15 December.
- Courts: nothing newer than the Ninth Circuit's August ruling in Amazon v. Perplexity surfaced.
- Cryptography: no new dated official text confirmed for the interval.
- Armed robots: nothing from 25-29 December surfaced; absence means nothing.

## Five best leads

1. **Dutch AP names AI agents as the means of a large breach** (P-0061; second regulator after Spain's). AP URL above. Why: a regulator, not a vendor, reports agent-run theft at scale. Contrary: rests on the organisation's notification, under examination (per the secondary piece's account of a spokesperson); no method; regulator's statement, not a finding.
2. **Four-country breach-notification surge** (AP, IMY, AEPD read; DSB secondary). Why: if attack volume on shared services is rising fast, this is a counted, dated, public series against which the charter's question could be tested; monthly figures exist before the rise (AEPD). Contrary: notifications are not incidents; processor fan-out; reporting habits; AI links are hedged or unexplained; AEPD's own table has no AI field and much phishing. Possible next step: a dated multi-authority series that separates processor fan-out, fixed before reading more figures (values above have been seen).
3. **IMY's own separation of fan-out from incident count** (IMY URL). Why: it answers one rival explanation, on the authority's word. Contrary: no counts of distinct incidents published on the page.
4. **AEPD October report** (PDF above). Why: a structured, recurring instrument with origin and means fields. Contrary: cannot distinguish AI.
5. **No agent-specific rule or proceeding found** at the turn of the year (AI Office, IETF, courts). Why: institutions' response lags their attributions. Contrary: narrow reads in a holiday week; absence means little.

## Unpursued, gaps, lapses

- Unpursued: AP's 2025 breach report and Austria's annual report (linked from the secondary piece); NCSC/DSB statements on method; MoFo calendar; other authorities' counts (CNIL, ICO, Datatilsynet).
- Gaps: FTC; Virginia; DSB primary; Regulation 2026/1755 and China's export notice not retried; no docket read; no Federal Register query; UNIDIR, SIPRI, ICRC not read.
- Lapses: the first FTC address was guessed, against the rule; after its 404 I tried a second FTC page (from search), also 404. No other.
- Safety: nothing withheld; no algorithm named; no victim, indicator, account or email recorded. No watched outcome collected.
