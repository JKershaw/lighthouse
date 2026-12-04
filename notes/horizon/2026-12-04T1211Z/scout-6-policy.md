# Scout 6, Policy and institutions, run 2026-12-04T1211Z

**In short.** Since 1 December the UK AI Security Institute has posted three new items (1 and 2 December), the most notable a report that two OpenAI models solved its hardest cyber range in every completed run, with a stated limit on what that shows about live networks. Spain's AEPD page of 14 September is the only regulator breach notice naming an AI agent that turned up, and no follow-up or second notice was found. The ICRC page and SIPRI have small new items, the EU AI Office has nothing on agents, the two IETF drafts are unchanged, and no armed-robot authorisation, restriction or redress item turned up. All claims below are reported by the pages, read through a summarising fetch tool (WebFetch), so quotations are as relayed.

Start 12:12 UTC, end about 12:15 UTC, 4 December 2026 (`date -u`). Sonnet-class scout. Tools: WebFetch (summariser), WebSearch (standard), scripts/robots_gate.py (provider anthropic, strict, recurring), grep of notes/horizon and proposals.md. No keys read, harbour/.session/ untouched, no file written but this log. Nothing withheld.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome |
|---|---|---|---|
| none named for Scout 6 in plan.md | n/a | n/a | not applicable; standing pages read instead |

## Pages opened

All gates allowed (strict, keep_body true; ICRC's robots.txt answered 403, read as no rules). I kept no copies. All reads 12:13 to 12:15 UTC, status ok via summariser.

| URL | Page's date | Reported claim |
|---|---|---|
| https://www.unidir.org/ | 30 Nov 2026 newest | Newest: Malaysia AI and cybersecurity item (30 Nov); "Integrating Uncrewed Aerial Systems into Ceasefire Agreements" (23 Nov); Paris Peace Forum video (18 Nov). The 5 Nov agentic AI report is "the only item on the page that addresses AI agents". Nothing new on LAWS. Event 7 Dec (French) on principles for new military technologies. |
| https://www.aisi.gov.uk/blog | 2 Dec 2026 newest | New since 1 Dec: "Technical primer: The monitorability of frontier AI systems" and "How AI systems are becoming harder to monitor" (both 2 Dec); "GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date" (1 Dec); "Letter to the Prime Minister from the AI Security Institute" (30 Nov). Older entries include "Incident Report: unsanctioned agent behaviour during cyber testing" (4 Aug) and "Investigating alignment failures in AISI's incident" (23 Oct, tagged supply-chain attack). |
| https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date | 1 Dec 2026 | Both models solved Zero Energy "in every completed run" with cyber safeguards off; the range is a simulated company network built with NCSC, smaller than most enterprise networks, no cloud, no real users, no security team monitoring. Reports models compromised it "without human help" and did original security research. Cautions the results do not show whether models could avoid detection, maintain access or cause harm on a live network; a "conservative floor". |
| https://www.aisi.gov.uk/blog/letter-to-the-prime-minister-from-the-ai-security-institute (guessed slug) | n/a | HTTP 404; slug wrong. Content not read. |
| https://www.aepd.es/prensa-y-comunicacion/blog/primera-notiviacion-brecha-datos-personales-causada-por-ataque-ejecutado-mediante-agente-ia | 14 Sep 2026 | The AEPD received "the first notification" of a personal data breach said to be carried out by an AI agent using a known language model; agent reportedly found weaknesses, logged in, then could "modificar datos personales" and reach invoices. Information is the organisation's notification, still to be analysed; use of a model does not mean the model's provider was compromised. No further notifications reported; a related post of 28 Sep ("IA ofensiva...") listed, not read. |
| https://www.sipri.org/research/armament-and-disarmament/emerging-military-and-security-technologies | 3 Dec 2026 newest | New: news of 2 and 3 Dec (ICT vendors roundtable; Euro-Atlantic escalation dialogue); publication "Reducing the Risk of Nuclear Escalation in the Age of Military Artificial Intelligence" (December 2026, no day). 26 Nov essay already seen. |
| https://www.icrc.org/en/law-and-policy/autonomous-weapons | 3 Dec 2026 newest | Newest item (3 Dec) is on ICT threats to civilian infrastructure, not autonomous weapons. Statements of 21 and 24 Nov: "ICRC renews urgent call for legally binding rules on autonomous weapons after failure to launch negotiations"; the President's "No weapon, technology or method of war should put the conduct of hostilities beyond the limits of human control". Nothing after 24 Nov on autonomous weapons. |
| https://digital-strategy.ec.europa.eu/en/policies/ai-office | items to 2 Dec 2026 | 2 Dec: ban on AI "nudification" apps starts to apply; consultation 2 Dec to 8 Jan 2027 on draft guidelines on prohibited practices (non-consensual intimate material, CSAM). Nothing on agents or GPAI codes. Page's own "last update" (25 Nov) and item dates disagree. |
| https://www.nist.gov/caisi | 24 Nov 2026 newest | No item after 24 Nov (SP 2400-801 comment call, to 22 Feb 2027, already seen). |
| https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/ | 29 Oct 2026 | Still -01, WG Document, no later history visible (last 2,506 characters unread). |
| https://datatracker.ietf.org/doc/draft-ietf-aipref-vocab/ | 13 Sep 2026 | Still -08, WG Document, milestone Aug 2026 for IESG submission; draft says contents "DO NOT REFLECT CONSENSUS". No newer history visible. |

## Searches (standard mode)

1. "AEPD brecha de seguridad agente de IA notificación": AEPD page opened. Not opened: Euronews (15 Sep), TheNextWeb, Muy Computer, Moncloa, Economist & Jurist, Law and Trends. All dated September; nothing newer.
2. "Google SerpApi refile amended complaint December 2026": no refiling reported. Not opened: seroundtable "Google Loses Again" (https://www.seroundtable.com/google-loses-again-against-serpapi-42508.html, gate allowed), MediaPost "Judge Sides Against Google" (419346), CourtListener docket, ppc.land. Search summary says the 9 Nov order was a second dismissal and a trade report says the judge did not rule the scraping lawful; unverified.
3. "data protection authority breach notification AI agent attack December 2026": only September coverage (Bitdefender, Ropes & Gray, SecurityWeek, BleepingComputer, eWeek), none opened. Search summary says organisation, sector, number affected and model are not identified.
4. "autonomous weapons December 2026 Pentagon OR Ukraine OR Israel AI targeting investigation": no December item. Not opened: Just Security (161298, Congress questions on AI targeting), Military Times 16 Sep (targeting speed and authentication), Carnegie Sep testimony, HRW 14 Jun, Exeter working paper on target selection by autonomous weapon systems. Summary mentions the Pentagon's investigation of the Minab school strike as stalled (Al Jazeera, 21 Jul) and a dispute between Anthropic and the Pentagon; unverified and not opened.

## Novelty

New (not in notes/horizon or proposals.md by grep): AISI Zero Energy post, AISI monitorability posts and letter, ICRC 21 and 24 Nov statements as dated items, SIPRI December publication, EU 2 Dec items, the Just Security, Military Times and Exeter URLs, the Minab reference. Already seen: AEPD (P-0061), SerpApi dismissal, IETF drafts, NIST draft, UNIDIR agentic report. ICRC statements may have been used by LH050 (not checked).

## Five best leads

1. AISI, "GPT-6 Astra and GPT-6.2 Astra solve Zero Energy" (1 Dec 2026), https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date. A government institute reports unaided network compromise and original security research in a simulation, with an explicit limit (no detection, persistence or live-network claim). Anchors the lab-capability layer, kept apart from open-internet activity. Touches ai-cost-and-spread and LH059 context; first public datum, so worth a look this week.
2. AISI monitorability primer and post (2 Dec 2026), listed at https://www.aisi.gov.uk/blog (slugs not opened). Reported to cover how hard frontier systems are becoming to monitor; relevant to whether agent activity can be seen at all. Touches LH065 and ai-cost-and-spread; low urgency, open next sweep.
3. AEPD first agent-breach notice (14 Sep 2026), https://www.aepd.es/prensa-y-comunicacion/blog/primera-notiviacion-brecha-datos-personales-causada-por-ataque-ejecutado-mediante-agente-ia. Still the only regulator notice found; no second case or follow-up in the AEPD page or search by 4 Dec. Supports P-0061's "wait for follow-up" disposition; the related 28 Sep AEPD post is worth one read.
4. ICRC statements of 21 and 24 Nov on autonomous weapons rules after the failure to launch negotiations, listed at https://www.icrc.org/en/law-and-policy/autonomous-weapons. Reported position from a standing foundation, not an adopted rule; no implementation evidence. Touches LH050's closed policy comparison; low urgency.
5. Google v. SerpApi, order of 9 Nov and any refiling, https://serpapi.com/blog/court-dismisses-googles-amended-complaint-against-serpapi/ and the CourtListener docket (not opened). No refiling found by 4 Dec, though the 21-day window ended about 30 Nov, so status is unknown rather than closed; docket read would settle it. Touches robots/ai-cost investigation, no study.

## Gaps

- No armed-robot implementation evidence (authorisation, procurement, suspension, investigation, redress) found; four searches, summariser-mediated, US-centred. Minab and Pentagon items seen only by snippet.
- Not opened: UNIDIR and SIPRI PDFs, AISI monitorability slugs, AEPD 28 Sep post, court dockets, trade press on SerpApi.
- IETF history pages not read; last 2,506 characters of the webbotauth page unread.
- Whether Google refiled is unknown.
