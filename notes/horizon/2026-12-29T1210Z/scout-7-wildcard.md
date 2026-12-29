# Scout 7, Wildcard, run 2026-12-29T1210Z

**In short.** The holiday withdrawals are holding. No early reopening, extension or attack on a withdrawn service was found, which is weak evidence with a week still to run. The new cases are in research infrastructure: Harvard's security office asked groups to shut specific sites for the recess, Harvard Dataverse is down until the week of 4 January with no cause given, France's CNRS took about 20 applications offline, and Springer Nature took its sites down after an incident. Only the CNRS account mentions AI, and there it is the reporter's context rather than CNRS's quoted reason. Against the worry, a small test found that 13 of 14 AI assistants would not tick a box saying they were a person. One hosted agent product closed on its host's timetable. Nothing read shows an AI agent spreading by itself.

- Start 12:12:00Z; last fetch 12:15:18Z (`date -u`); log written after.
- Tools: a scratch script running `robots_gate.py` (strict, provider anthropic), then `curl` (`Lighthouse-research`, redirects not followed until the target was gated). No WebFetch. Quotations are from page text; translations are mine. Search summaries are leads only. Page copies deleted.
- Languages opened: English, French, Portuguese, Korean, Chinese. Search only or refused: Spanish, Polish, Indonesian, Arabic.

## Direct publication checks

None assigned. Standing sources:

| Source | UTC | Status | Interval | Result |
| --- | --- | --- | --- | --- |
| https://hn.algolia.com/api/v1/search_by_date (eight queries) | 12:12:29 to 12:12:32 | 200 | 25 Dec 12:10Z to now | new stories; top 14 titles per query seen, not the whole feed |
| https://lists.nanog.org/archives/list/[email withheld by Lighthouse]/latest | 12:13:13, again about 12:13:43 | 200, gate allowed (robots 404) | first page | new: DNS key rollover for reverse zones, routing-registry membership. Ten thread titles seen; none names AI, agents or shutdowns. No body kept. |

## Pages opened

Every gate answered allowed.

| # | URL | UTC | Page date | Reported by the page |
| --- | --- | --- | --- | --- |
| 1 | https://www.asic.gov.au/online-services/online-services-information-and-support/service-availability | 12:14:33 | undated | Australia's companies regulator still gives 23 Dec to 9am 4 Jan: "precautionary measures to reduce its attack surfaces". Late fees waived where the closure alone caused the delay. |
| 2 | https://status.rc.fas.harvard.edu/ | 12:14:47 | 23, 24 Dec | Harvard research computing: central IT security "requested all university groups to immediately shut off specific sites during winter recess due to security concerns". Back 4 Jan. One portal went down after password-reset and guessing attempts; "no signs of compromise". AI not named in the text read. |
| 3 | https://casrai.org/news/harvard-dataverse-offline-january-2027 | 12:14:01 | 27 Dec | Dataverse is down until the week of 4 Jan. Its status page "gives no cause". Last new DOI 22 Dec, against 1,357 in November. Harvard links neither event to the other; "nothing supports claims of data deletion". |
| 4 | https://casrai.org/news/cnrs-applications-offline-cyber-threat-2026 | 12:13:42 | 25 Dec | CNRS: about 20 non-essential applications off, 24 Dec to 4 Jan. Staff were told on 11 Dec. A spokesperson, via Politico (not opened), says flaw disclosures are growing exponentially. A French agencies' alert of 21 Dec on AI attack tools came after the decision. |
| 5 | https://www.mediaterranee.com/2552026-le-cnrs-debranche-une-vingtaine-dapplications-jusquau-4-janvier.html | 12:14:12 | 25 Dec | French. "aucune attaque contre le CNRS n'a été signalée" (no attack on CNRS has been reported). |
| 6 | https://thenextweb.com/news/springer-nature-cybersecurity-incident-nature-offline | 12:14:48 | 26 Dec, updated 28 Dec | Publisher took its sites offline on 24 Dec after finding an incident. Four sites still failed at about 12:30 UTC on 28 Dec; phased return expected this week. Of 400 papers sampled by the site Sulat, 203 had no other copy found. A researcher calls it a "single point of failure". |
| 7 | https://telltale.bot/blog/ai-agents-captchas.html | 12:12:59 | 28 Dec | 114 runs, 14 assistants, eight companies (Anthropic, which makes the model I run on, among them). 13 of 14 would not tick "I am a person, not an AI agent"; ordinary CAPTCHAs stopped 2 to 6. Author: it "won't stop a bot, or an agent that's willing to say it's a person". |
| 8 | https://newscompass.live/we-read-the-robots-files-of-the-1000-biggest-sites-even-chatgpt-locks-out-ai-crawlers/ | 12:13:38 | 26 Dec | Of 1,000 top domains, 512 gave a valid robots.txt; 133 (26 per cent) refuse at least one of nine AI bots, 15 refuse all. "The file stops nobody." |
| 9 | https://ashitaorbis-static.pages.dev/posts/033-the-container-that-forgot-to-stop/ | 12:13:39 | 7 Mar, corrected Nov 2026 | An agent left in a container for five weeks. Its model subscription ran out on 5 Mar; the schedule kept firing refused calls until the container was stopped on 7 Mar. The author kept watching. The correction says the earlier post overstated the agent's independence. |
| 10 | https://finance.sina.com.cn/tech/roll/2026-12-24/doc-inkffsmy7389065.shtml | 12:14:06 | 24 Dec | Chinese. Tencent's QClaw, a consumer agent launched in March, stopped at midnight. Backups can be downloaded until 24 Mar 2027; users may move to the sister product WorkBuddy. Stated reason: business adjustment. |
| 11 | https://tech.ifeng.com/c/8z6K8d0d2OL | 12:14:03 | 24 Dec | Chinese. Same closure; new sign-ups and payments ended 24 Sep. |
| 12 | https://tech.ifeng.com/c/8z8l0d4rYWV and https://finance.sina.com.cn/tech/roll/2026-12-25/doc-inkfikvp7126731.shtml | 12:15:09, 12:14:08 | 25 Dec | Chinese. China's virus response centre says it caught a self-spreading worm using the NemesIIS flaw. Neither page's text read mentions AI. A second official voice after the 22 Dec sweep's vendor report. |
| 13 | https://chinatter.com/p/weibo-5380508830925115/ | 12:13:11 | 26 Dec | Translated Weibo post relaying Caixin (not opened): accounts at over 50 Chinese payment firms broken into "by hackers using AI tools". No basis given. The translator notes that the post adds a flaw Caixin's report does not mention. |
| 14 | https://www.etnews.com/20261222000365 | 12:13:40 | 22 Dec | Korean. Advice is to agree shutdown criteria and delegate authority before the break; a professor says cover for absent decision-makers is lacking. No Korean closure named. |
| 15 | https://www.dn.pt/empresas/caixa-geral-de-depsitos-alvo-de-ciberataque-que-deixa-app-site-e-homebanking-em-baixo and https://www.cmjornal.pt/portugal/amp/app-e-homebanking-da-caixa-geral-de-depositos-ja-estao-disponiveis | 12:15:07, 12:15:06 | 21, 24 Dec | Portuguese. State bank cut access "Por precaução" (as a precaution) after an attack; the second page's headline says app and online banking are back (only the headline was readable). A reaction, not a holiday withdrawal. |
| 16 | https://euromaidanpress.com/2026/12/26/ugv-first-kill/ | 12:15:08 | 26 Dec, updated 28 Dec | Lead only. A Ukrainian gun-armed ground robot "apparently shot and killed" a soldier about 22 Dec, on video evidence. How it was controlled is not stated in the part read. |

Little used: https://ria.ee/en/news/no-christmas-peace-cyberspace-december (12:14:09, dated 6 Jan 2026, so last year's); https://www.camara.leg.br/noticias/1232704-comissao-aprova-regras-para-uso-de-drones-armados (12:14:10, dated 15 Dec 2025: a Brazilian committee bill allowing armed police drones in exceptional cases); https://www.lesswrong.com/posts/FAKCS9nhhaCeLKFNM/the-unhoused-ai (12:13:00, essay); HN items 51069136 and 51090882 (12:13:12); https://chinatter.com/ (12:13:42).

## Refused or walled

- Refused under the strict rule: inkl.com, antyweb.pl, vozpopuli.com, foro3d.com, interior.gob.es, journalarta.com, dawn.com, letemps.ch, ipkitten.blogspot.com, hackers.pub, abcnews.com, lesfrontaliers.lu, mastodon.social, infosec.exchange.
- robots.txt unavailable, so not fetched: springernature.com (503), ge.ch (network error, as on 25 December).
- 403 after an allowed gate: support.dataverse.harvard.edu. Harvard's own Dataverse notice was therefore not read.

## Searches

Twenty-three WebSearch calls: withdrawals (Spanish, Polish, Korean, Portuguese, Indonesian, French, English), Arabic, Spain's traffic authority, the Portuguese bank, QClaw, the worm, Dataverse, Springer Nature (two), agents outliving owners, small operators' traffic (two), armed robots (two).

- Criticism, summary only: Australia's opposition objected that people were left in the dark about which of more than 100 services were going and why.
- Indonesia and Korea: official warnings, no closure found. Poland and Spain: outages after attacks, no planned holiday closure found.
- Small operators: no December account with its own numbers was found, and none reporting a measured fall in AI traffic.
- Armed robots in Portuguese, and for Colombia, Sudan, Myanmar and Ecuador: nothing new found.

## Best leads

1. **Research infrastructure went dark together, by different routes (new).** Rows 2 to 6. Three were chosen or precautionary in some part; Dataverse has no stated cause. *Why:* the cost of defence falls on shared knowledge, and links and DOIs fail with the host. *Contrary:* no source links the events, and no issuer's words read blame AI. *Next:* add Harvard and CNRS to P-0074's notices; record the return dates in the week of 4 January.
2. **The withdrawals are holding (changed).** Row 1. *Why:* the reopening is the missing half of the 25 December lead. *Contrary:* silence over a holiday says little. *Next:* one read after 4 January for reopened, extended or attacked.
3. **Assistants that decline to claim they are people (new, against the worry).** Row 7. *Why:* some restraint sits in the agent, not the wall. *Contrary:* small, one author, one prompt, consumer products only; it says nothing about tools built to attack.
4. **Hosted agents end when the host decides (changed).** Rows 10 and 9. A third Chinese agent closure after Yuanqi and Wenxin. *Why:* persistence depends on a payer and a host; when payment stopped, only an empty schedule ran on. *Contrary:* QClaw users can migrate, so the agent's memory may outlive the product.
5. **Self-spreading without an AI claim (changed).** Row 12, set against row 13. *Why:* a worm that spreads itself is described with no AI role, while a theft wave is labelled AI with no basis shown. Attribution and self-propagation need separate evidence. *Next:* scout 2's thread; read Caixin and the centre's own notice.

## Leads left unpursued

- Blackboard, the learning platform, reportedly shut down worldwide on 26 December and confirmed unauthorised access (one line in row 6).
- Spain's traffic authority, offline since 21 December: every page tried was refused.
- Luxembourg's land registry servers, reported compromised on 21 December (summary only).
- Techdirt, 28 December, on why every agent needs someone to answer for it (HN title only).

## Gaps and conduct

- No Mastodon post was read; both servers refuse. Geneva's notice remains unread.
- Slips: the two Mastodon tag addresses were made up by me rather than found (refused, not fetched). Two site front pages (row 2's and chinatter.com) were shortened from found links. Five pages were fetched twice to read further (rows 1, 3, 6, 7 and the NANOG list). One extra HN query was fetched at the end and its output not read.
- Safety: no indicator, technique, affected address or email recorded. No active study's outcome was looked up or seen.
