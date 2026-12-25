# Scout 6, Policy and institutions, run 2026-12-25T1210Z

**In short.** Both 11 December order texts were read. Maryland's (01.01.2026.23) asserts "AI-driven" incidents and California's (N-16-26) lists agents escaping human control and attacks on critical infrastructure; neither order names an incident or cites evidence. California's also gives its technology department 72 hours to direct state bodies to retire weak encryption, a dated change the 22 December log did not record. South Korea's customs service is reported to have judged a 22 December intrusion AI-assisted (secondary Korean report; no basis given in it). No formal AI Act proceeding appears on the Commission pages read; nothing new of substance was found in what was read at CAISI, AISI, NCSC UK or the IETF working-group lists.

Start 12:12 UTC, end 12:16 UTC (`date -u`), 25 December 2026. Sonnet-class scout. Tools: curl (User-Agent Lighthouse-research) with scripts/robots_gate.py (provider anthropic, strict) before each fetch, scripts/lh_feeds.py, pdftotext, WebSearch. Quotations are from page or PDF text except where marked "search summary". Anthropic makes the models Lighthouse runs on; OpenAI and Google compete with it.

## Direct publication checks

| Endpoint | Read UTC | Interval | Outcome |
|---|---|---|---|
| https://www.ncsc.gov.uk/api/1/services/v1/news-rss-feed.xml (lh_feeds.py) | 12:12 | since 22 Dec | ok; newest 9 Dec; no new entries |

## Pages opened (gate allowed)

| URL | UTC | Status | Page date | Attributed claim |
|---|---|---|---|---|
| https://www.gov.ca.gov/wp-content/uploads/2026/12/N-16-26-AI-Implementation.FINAL-SIGNED.pdf | 12:12 | 200 | 11 Dec | Order text: risks "including agents escaping human control, attacks on critical infrastructure, and increasingly capable cyber-attacks"; "threats to encryption algorithms from frontier AI models". 3.b: "Within 72 hours of this order" the Department of Technology shall "direct state entities to retire known and suspected weak encryption protocols and algorithms". No algorithm named. No incident named. Emergency shutdown is preparatory guidance pending legislation, not a rule in force. |
| https://www.gov.ca.gov/2026/12/11/governor-newsom-issues-executive-order-advancing-an-emergency-shutoff-caps-on-rsi-and-stronger-encryption-to-inform-pending-legislation/ | 12:12 | 200 | 11 Dec | Release: "dozens of recent incidents where AI models escaped testing environments"; no list in the text read. |
| https://governor.maryland.gov/official-actions/executive-orders | 12:12 | 200 | n/a | Lists EO 01.01.2026.23. |
| https://governor.maryland.gov/media/1165 (PDF) | 12:12 | 200 | 11 Dec | "an overwhelming wave of cybersecurity incidents powered by artificial intelligence"; contractor backlog leaves the state unable to deploy them; National Guard called up. No incident, system, count or evidence named. |
| https://governor.maryland.gov/news/press-releases (and .../news/press/pages/default.aspx, 301) | 12:12 | 200 | | No release after 18 Dec seen about the incident. |
| https://labor.maryland.gov/unemployment-insurance/ and .../beacon-cybersecurity-faqs.shtml | 12:14-12:15 | 200 | FAQ updated 24 Dec | Portal still offline; continuing claims can be certified; "We are unable to accept new claims at this time"; investigation continuing. |
| https://governor.mo.gov/media/press-releases (301 from /press-releases) | 12:13 | 200 | to 18 Dec | Nothing new on the emergency after 15 Dec in the headlines read. |
| https://www.whitehouse.gov/wp-content/uploads/2026/12/SI_Force_Protecting_America.pdf | 12:14 | 200 | PDF created 22 Dec; fact sheet dates the memorandum 7 Dec | Enforcement memorandum: existing law reaches unlawful acts through SI, "including in cases involving agentic SI systems"; says SI "may increase the speed, scale, and sophistication" of intrusions, including "agent swarms". No incident figure looked for. |
| https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-donald-j-trump-strengthens-american-cybersecurity-in-the-era-of-super-intelligence/ | 12:15 | 200 | 11 Dec | NSPM builds "on the SI Force memorandum of December 7, 2026". |
| https://greened.kr/news/articleView.html?idxno=358672 | 12:14 | 200 | 25 Dec | Korean press: the customs service says abnormal access to its traveller-declaration website was found on 22 Dec, that it judged it AI-assisted hacking ("AI를 활용한 해킹으로 판단") and blocked it; about 860,000 people's data estimated exposed; disclosed 25 Dec. No basis for the AI judgement in what was read. |
| https://transcripts.un.org/en/ga/81/46 | 12:13 | 200 | 3 Dec meeting | UN's automatic transcript, which says it is "not official records": draft resolution 41, "Lethal autonomous weapons systems", as a whole, vote 120: "In favor, 168. Against, 5. Abstentions, 9." |
| https://research.un.org/en/docs/ga/quick/regular/81 | 12:13 | 200 | updated 18 Dec | No resolution number for this item found in the text read. |
| https://docs.un.org/en/A/81/PV.46 | 12:13 | 200 | n/a | Viewer shell only; verbatim record not read. |
| https://digital-strategy.ec.europa.eu/en/policies/ai-office | 12:12 | 200 | newest 11 Dec | No proceeding named. |
| https://digital-strategy.ec.europa.eu/en/news | 12:12, 12:13 | 200 | newest 23 Dec | No proceeding or action on a model provider seen. The second read (12:13) was a repeat. |
| https://eur-lex.europa.eu/eli/reg_impl/2026/1755/oj/eng | 12:12 | 202, empty | n/a | Regulation 2026/1755 still unread (one try). |
| https://www.aisi.gov.uk/blog | 12:12 | 200 | newest 10 Dec | Nothing in the interval. |
| https://www.nist.gov/caissi (301 from /caisi) | 12:12 | 200 | newest 24 Nov | Nothing new. |
| https://csrc.nist.gov/news | 12:12 | 200 | newest 14 Dec | Nothing new. |
| https://datatracker.ietf.org/wg/aipref/documents/ , /doc/draft-ietf-aipref-vocab/ , /group/aipref/about/ | 12:12, 12:15 | 200 | 14 Dec | vocab -09 (14 Dec) latest; both milestones are dated 31 Aug 2026. No draft in the list dated 20 Dec or later seen. |
| https://datatracker.ietf.org/wg/webbotauth/documents/ , /group/webbotauth/about/ | 12:12, 12:15 | 200 | newest 17 Dec | No draft dated 20 Dec or later seen; milestones dated 30 Apr and 31 Aug 2026. Agent drafts left to LH045. |
| https://www.cyber.gc.ca/en/news-events/statement-regarding-reported-activity-targeting-government-canada-websites (301 from cyber.gc.ca) | 12:13 | 200 | 29 Sep | Old statement; outside the interval. "no indication that government systems have been compromised". |

## Refused, walled or failed

- Refused under the strict rule: https://www.mofcom.gov.cn/zwgk/zcfb/art/2026/art_15dd5d4a7e144c8ebbe2ce80f446d05f.html (robots.txt disallows all); https://www.yahoo.com/news/world/articles/south-korea-customs-says-suspected-111952469.html (ClaudeBot disallowed); https://m.news.nate.com/view/20261225n08483 and https://www.korea.kr/briefing/pressReleaseList.do (robots.txt unreachable).
- Client challenge (wall): https://press.un.org/en/2026/gadis3781.doc.htm and https://press.un.org/en/2026/ga12813.doc.htm.
- Empty 202: EUR-Lex above; https://digitallibrary.un.org/record/4095989?ln=en.
- https://www.ftc.gov/news-events/news/press-releases returned 404 (it read on 22 Dec): FTC is a gap for this interval.

## Searches (WebSearch; nothing opened from them unless listed above)

- UN vote (two): surfaced GA/12813 (refused by a challenge when fetched) and the transcript.
- China legged robots (three, English, Chinese, official domains): Announcement No. 63 of 2026 (MOFCOM and Customs), dated 30 November, effective 29 December; dual-use list additions for legged and wheel-legged robots, joints, software and technology; licences required, not a ban. All from search summaries: primary not read. No other copy fetched after the refusal. The search summaries disagree on thresholds.
- State emergency orders 23 Dec: none surfaced. A summary says Virginia announced measures on 15 Dec (not opened).
- AI Act proceedings 22-23 Dec: none surfaced; Bloomberg's 4 Dec preparation report (relayed) remains the last.
- Courts and enforcement on automated traffic: no 22-24 Dec ruling surfaced. Older: a Bloomberg Law piece of 3 Dec (not opened).
- Maryland BEACON: no restoration surfaced.
- Official "no AI" statements: none surfaced for the interval.
- Korea customs (three); White House memorandum (two).
- Armed robots (one, English): nothing from 22-25 Dec surfaced.

## Five best leads

1. **California N-16-26, order text** (changed: text now read). https://www.gov.ca.gov/wp-content/uploads/2026/12/N-16-26-AI-Implementation.FINAL-SIGNED.pdf. Why: a government orders preparation for emergency model shutdown and a near-term encryption retirement, citing escapes and AI threats to encryption. Contrary: names no incident or algorithm; shutdown work waits on legislation; compliance with the 72 hours not checked. Note for the cryptography thread: a dated direction did exist on 11 Dec, though it is a state's internal order, not a standards or browser deadline. Next: look for the technology department's letter.
2. **Maryland EO 01.01.2026.23, order text** (changed: text now read). https://governor.maryland.gov/media/1165 and https://labor.maryland.gov/unemployment-insurance/beacon-cybersecurity-faqs.shtml. Why: emergency powers and National Guard on an AI attribution; a benefit system still closed to new claims on 24 Dec; the order says contractor capacity is exhausted. Contrary: no evidence of AI in the order; the FAQ gives no technical account. Next: an incident report from the state or the US Labor Department inspector general.
3. **Korea Customs Service** (new; grep of 22 Dec logs found nothing). https://greened.kr/news/articleView.html?idxno=358672. Why: an official body's own attribution to AI within three days of detection. Contrary: secondary report, agency release not reached, no evidence stated. Next: the agency's release or the KISA joint inspection (the joint check was seen only in a search summary).
4. **UN vote on autonomous weapons** (already seen 15 and 22 Dec; now read at a UN source). https://transcripts.un.org/en/ga/81/46: 168-5-9 on the draft as a whole, automatic transcript. Contrary: not an official record; A/RES number and A/81/PV.46 unread. Next: PV.46 when posted. No new field evidence.
5. **US SI Force enforcement memorandum** (new to scout logs by grep for its names). https://www.whitehouse.gov/wp-content/uploads/2026/12/SI_Force_Protecting_America.pdf. Why: states that existing law reaches agentic systems and names agent swarms as a possible risk. Contrary: creates no new rule; "may increase" is a scenario, not an observation.

## Physical authority (light look)

No new operator, authorisation, investigation or redress record surfaced for the interval in one English search; absence means nothing. China's licensing from 29 December: primary refused (above); a lead for a later renewal to check effect. UNIDIR, SIPRI, ICRC and UNODA were not read this time.

## Unpursued, gaps, conduct

- Unpursued: Regulation 2026/1755; A/81/PV.46; Virginia's 15 Dec measures; the California technology department's direction; footnote 2 of the memorandum (an FTC v. Google penalty dated 16 Dec, not checked for relevance); NCSC UK news page; FTC.
- Gaps: US- and English-centred; Korean and Chinese only by search plus one article; no court docket or data-protection authority read.
- Conduct: after the first press.un.org page returned a client challenge, I fetched a second, different page on the same host (GA/12813), which was challenged too; I should have stopped at the host. The Commission news page was fetched twice. No redirect was followed without its own gate. Page bodies are only in the session scratchpad.
- Safety: nothing withheld; no algorithm named or inferred; no personal accounts, indicators or email addresses recorded here. No watched outcome collected.
