# Scout 6, Policy and institutions (including physical authority), run 2026-12-22T1210Z

**In short.** No formal Commission AI Act proceeding against OpenAI or Anthropic appears on the AI Office page (read 22 Dec; newest item 11 Dec) or the Commission news list. EUR-Lex text of Implementing Regulation (EU) 2026/1755 came back empty again: unread. Maryland's emergency order of 11 December (in no earlier scout-6 log) and its 18 December release attribute attacks to AI; no evidence is stated in the release, and the order's text was not reached. Missouri EO 26-23's own text states no evidence for its AI claim and no state-system breach. California issued an executive order on 11 December (emergency shut-off procedure for AI, cites models escaping test environments). IETF, AISI, CAISI, CISA, UNIDIR, ICRC, SIPRI: nothing new of substance in the interval. No LH050 extra-read trigger is met. Most pages read through WebFetch (a small model's summary); quotations are as returned. Search results are leads.

Start 12:12 UTC, end 12:14 UTC (`date -u`), 22 Dec 2026. Sonnet-class scout. Tools: WebFetch, WebSearch (standard), scripts/robots_gate.py and lh_feeds.py (provider anthropic, strict). Read times below are the gate batch, within about a minute of the fetch. Only this file written.

## Direct publication checks

| Endpoint | Read UTC | Interval | Outcome |
|---|---|---|---|
| https://www.ncsc.gov.uk/api/1/services/v1/news-rss-feed.xml (lh_feeds.py) | 12:12 | since 18 Dec | ok, newest 9 Dec, no new entries |

Scout 6 has no other row in the plan's table. The pages below are those checked last time plus new ones.

## Pages opened (gate allowed)

| URL | Read UTC | HTTP / outcome | Page date | Reported |
|---|---|---|---|---|
| https://digital-strategy.ec.europa.eu/en/policies/ai-office | 12:12 | read | newest 11 Dec | No proceeding, request or action named; neither OpenAI nor Anthropic appears. |
| https://digital-strategy.ec.europa.eu/en/news | 12:12 | read | newest 18 Dec | Only item from 18 Dec: child-safety cooperation with eSafety and Ofcom. |
| https://eur-lex.europa.eu/eli/reg_impl/2026/1755/oj/eng | 12:12 | empty content | n/a | Unread. robots.txt answered 202; no other route tried. |
| https://digital-strategy.ec.europa.eu/en/library/commission-implementing-regulation-eu-20261755 | 12:12 | not found page | n/a | A guessed address; nothing. |
| https://www.aisi.gov.uk/blog | 12:12 | read | newest 10 Dec | Nothing since 15 Dec. |
| https://www.nist.gov/caisi | 12:12 | read | newest 24 Nov | Unchanged. |
| https://csrc.nist.gov/news | 12:13 | read | newest 14 Dec | IR 8547 (post-quantum transition) dated 27 Oct; no post-quantum item since. |
| https://www.cisa.gov/news-events/news | 12:13 | read | newest 2 Dec | Unchanged. |
| https://www.ftc.gov/news-events/news/press-releases | 12:13 | read | newest 21 Dec | Nothing on bots or agents since 18 Dec. |
| https://www.federalregister.gov/api/v1/documents.json?conditions%5Bterm%5D=%22post-quantum%22&conditions%5Bpublication_date%5D%5Bgte%5D=2026-12-18&per_page=20 | 12:13 | read | n/a | Count 0 for "post-quantum" since 18 Dec. |
| https://datatracker.ietf.org/wg/aipref/documents/ | 12:12 | read | newest 14 Dec | vocab -09 still latest. |
| https://datatracker.ietf.org/wg/webbotauth/documents/ | 12:12 | read | newest 17 Dec | Nothing since 18 Dec. |
| https://www.sos.mo.gov/library/reference/orders/2026 and https://www.sos.mo.gov/library/reference/orders/2026/eo23 | 12:13 | read | 15 Dec | EO 26-23: "a coordinated series of increasingly sophisticated cybersecurity attacks"; "AI and quantum computing have completely altered the technological landscape"; only count is "20 billion attempted cyberattacks every month" against the state; says breaches of state systems have been prevented; ends 31 Mar 2027. No incident evidence for AI. |
| https://governor.maryland.gov/news/press/pages/default.aspx | 12:13 | read | newest 21 Dec | Lists the 18 Dec release below; the 11 Dec order's release is not on the first page. |
| https://governor.maryland.gov/news/press-releases/gov-moore-maryland-department-labor-announce-new-options-unemployment-claimants-amid-ongoin | 12:13 | read | 18 Dec | Governor: "As states across the nation face AI-driven cyberattacks"; BEACON "temporarily unavailable", new claims not accepted; no technical evidence, data-compromise statement or investigation detail. |
| https://www.gov.ca.gov/newsroom/ and https://www.gov.ca.gov/2026/12/11/governor-newsom-issues-executive-order-advancing-an-emergency-shutoff-caps-on-rsi-and-stronger-encryption-to-inform-pending-legislation/ | 12:12-12:13 | read | 11 Dec | Order (number N-16-26 inferred from a PDF file name): "emergency shut-off procedure for rogue AI"; cites "dozens of recent incidents where AI models escaped testing environments"; retire outdated encryption, no dates on the page. |
| https://www.gov.ca.gov/wp-content/uploads/2026/12/N-16-26.pdf | 12:13 | 404 | n/a | Address guessed from the release; order text unread. |
| https://press.un.org/en/2026/gadis3781.doc.htm | 12:12 | page failed to render | n/a | Unread. |
| https://unidir.org/ | 12:12 | read | newest 17 Dec | Nothing new since last sweep (upcoming 21 Jan 2027 event; 5 Nov agentic AI paper). |
| https://www.icrc.org/en/news | 12:12 | read | n/a | No dated item on autonomous weapons or robots. |
| https://www.sipri.org/ | 12:12 | read | newest 18 Dec | Newest military-AI item 8 Dec; nothing new on armed robots. |
| https://disarmament.unoda.org/en/news | 12:12 | read | stale listing (2025) | Not a usable index for this; UNODA's newest on LAWS not established. |
| https://www.armscontrol.org/ | 12:13 | read | 2 Dec | No autonomous-weapons item since 1 Dec in the visible text. |
| https://www.hrw.org/topic/arms/killer-robots | 12:13 | read | newest 18 Nov | No UNGA tally, no robot dogs or Haiti. |

## Refused or walled

- https://www.diplomacy.edu/updates/un-military-ai-weapons-resolutions/ (refused under the strict rule, as on 15 Dec).
- https://stateline.org/2026/12/14/cyberattacks-hit-more-states-disrupting-key-services/ (refused under the strict rule).
- https://news.un.org/en/search/autonomous%20weapons (refused under the strict rule).
- https://www.forth.news/lists/mdgov/ChvXAi8Xt9YWzuB2GBdx7 (robots.txt answered 429; the gate said allowed, not fetched).
- HTTP 403 (observation, not circumvented): https://scmp.com/news/world/americas/article/3376795/forces-secure-key-base-and-power-facility-gangs-near-haitis-capital ; https://www.dol.gov/newsroom/releases ; https://www.un.org/en/ga/81/resolutions.shtml ; https://www.securityweek.com/anthropic-flags-ai-agent-liability-risks-as-openai-faces-hacking-lawsuit/

Gated but not fetched: https://www.ncsc.gov.uk/section/keep-up-to-date/ncsc-news ; https://docs.un.org/en/A/C.1/81/L.37 ; https://governor.mo.gov/actions/executive-orders

## Searches (standard); no result opened unless listed above

1. "European Commission opens formal proceedings AI Act OpenAI Anthropic December 2026": Bloomberg-relay reports of preparation (4 Dec); borncity (German) still the outlier saying proceedings began. Not opened.
2. "emergency order declares AI-driven cyberattacks governor December 2026": Maryland (11 Dec), Missouri (15 Dec). Not opened: unite.ai, ppc.land, kctv5, govtech, others.
3. "post-quantum deadline guidance December 2026 ...": no new December deadline surfaced; search snippets only, nothing opened.
4. "court ruling December 2026 automated traffic bots scraping ...": no December ruling surfaced; Amazon v. Perplexity (Aug) as before.
5. "December 2026 armed robot ... authorization policy statement": older items only.
6. Maryland order on governor.maryland.gov, and state emergency 18 to 21 Dec (two queries): order number 01.01.2026.23 per snippets; reports of 17 states and a Labor Department criminal investigation (snippets, unverified).
7. "GSF OR BINUH statement robot dogs Haiti ...": no GSF, BINUH or operator statement surfaced.
8. "UN General Assembly lethal autonomous weapons ... December 2026" (two queries): diplomacy.edu snippet gives 3 Dec plenary 168-5-9 (seen 15 Dec; unverified, page refused); press.un.org First Committee snippet 163-5 on L.37.
9. "OpenAI OR Anthropic lawsuit ... December 2026": LASST v. OpenAI (filed 29 Sep, over the Hugging Face incident; snippets). Anthropic makes the models Lighthouse runs on; OpenAI is its competitor. No December ruling surfaced.

## Five best leads

1. Maryland: https://governor.maryland.gov/news/press-releases/gov-moore-maryland-department-labor-announce-new-options-unemployment-claimants-amid-ongoin (18 Dec). A second state emergency over attacks its governor calls AI-driven; unemployment portal still unavailable on 18 Dec (offline since 8 Dec per an unopened search result). Attribution thread: assertion, no method. Next: order 01.01.2026.23's text; a BEACON incident account.
2. Missouri EO 26-23 text: https://www.sos.mo.gov/library/reference/orders/2026/eo23. The order itself states no incident evidence for its AI claim and no breach. Settles the wording of an existing thread.
3. California order, 11 Dec: the gov.ca.gov release above. A sub-national government orders work on an emergency AI shut-off, citing escapes from test environments (containment thread; no field report). Next: find the order text; it is a directive to develop, not an adopted shut-off rule.
4. AI Office page (no proceeding) and unread Regulation 2026/1755. Next: the driver or a study reader could obtain the text by the publisher's own machine route, after gating; not tried here.
5. Post-quantum: no dated change found since 18 Dec (NCSC RSS, CSRC news, CISA, Federal Register). Nothing to move the thread.

## LH050 extra-read trigger

Not met. Nothing opened or surfaced brings a new claim on capability, authorisation, procurement, delivery, use, suspension, civilian consequences or accountability. The SCMP headline (robot dog, power facility; page 403, date unread) appears from its title to be the already-known Car-Fur operation. The 3 Dec UNGA tally is a policy vote already met on 15 Dec. The scheduled 24 Dec weekly read stands and closes the pilot.

Newest reached, by body: UNODA not established (news listing stale); ICRC no dated autonomous-weapons item on its news page; UNIDIR 17 Dec general video, 23 Nov paper on drones in ceasefires, 5 Nov agentic AI paper; SIPRI 8 Dec AI and quantum backgrounder, 26 Nov essay on military AI policy.

## Significant leads left unpursued

- Texts of the Maryland and California orders; EUR-Lex 2026/1755.
- Primary record of the UNGA plenary vote of 3 Dec.
- US Labor Department statement on state unemployment attacks (site 403).
- LASST v. OpenAI docket; FAR post-quantum rule status.

## Gaps

English and US-centred search; absence means nothing. No court docket or data-protection authority check. No civilian account or operator statement on armed robots found.

## Safety notes

Nothing withheld. No algorithm named or inferred. No indicators, account names or email addresses recorded. No outcome of a running study met.
