# Scout 6, Policy and institutions, run 2026-12-11T1210Z

**In short.** Since 8 December: the UK AI Security Institute published two new posts (8 Dec cyber ranges, 10 Dec first technical best practices; neither mentions sandbox escape or containment). The Commission has not announced a formal AI Act proceeding in anything read; Bloomberg-derived search results (Bloomberg disallowed to us) say it is prepared for "as early as this month" with possible slip to January, while two outlets (a German and a Ukrainian one) say it has started, which conflicts. On cryptographic dates, the UK NCSC's 2 December page does not change a deadline and does not mention AI; the US advisory reportedly set no new deadline. NIST's centre page and the IETF drafts are unchanged. AEPD shows no new notice. No official armed-robot authorisation, restriction or redress text dated in the window. All pages were read through WebFetch (a small model's summary); quotations are as the summariser returned them. Search results are leads, unopened unless listed below.

Start 12:12 UTC (`date -u`), end about 12:35 UTC (clock read 12:13 at last call, unreliable), 11 December 2026. Sonnet-class scout. Tools: WebFetch, WebSearch (standard), scripts/robots_gate.py (provider anthropic, strict, recurring), grep of notes/horizon. Nothing saved, no code run, no keys read, harbour/.session/ untouched. No email addresses encountered.

## Direct publication checks

None named for Scout 6 in plan.md; standing pages read instead (below).

## Pages opened (gate "allowed" unless stated)

| URL | Gate | Page date | What it reports |
|---|---|---|---|
| https://www.aisi.gov.uk/blog | allowed by robots.txt | newest 10 Dec 2026 | Posts since 7 Dec: 10 Dec "Towards safer frontier AI development: our first technical best practices"; 8 Dec Kimi K3.1 Pro/Claude Mythos 5 cyber-ranges post; 7 Dec influence post (known). |
| https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices | allowed | 10 Dec 2026 | Three draft practices: monitoring of high-risk internal deployments, transparency on AI R&D automation, risk documentation; supports the "White House Accord on Super Intelligence". Relayed: "Following these technical best practices would not on its own be enough to manage the risks". Summariser says no mention of containment or sandboxing. |
| https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges | allowed | 8 Dec 2026 | Relayed: Kimi K3.1 Pro (open weights) "the first open weight model to reach this capability level" on AISI ranges; 3/10 vs 2/10 end-to-end on one range; about $42 API cost per solve; ranges lack defenders; "Zero Energy" unsolved by either, solved by GPT-6 Astra models per AISI. Caveats: 10 to 12 attempts, easier than real environments. |
| https://datatracker.ietf.org/doc/draft-ietf-aipref-vocab/ | allowed (*) | 13/14 Sep 2026 | Still -08, WG Document, no change. |
| https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/ | allowed (*) | 29 Oct 2026 | Still -01, no change (last 2,506 characters unread). |
| https://digital-strategy.ec.europa.eu/en/policies/ai-office | allowed | newest 11 Dec | New item 11 Dec "Commission launches challenge on AI-powered cybersecurity". No agent item, no named proceeding. |
| https://digital-strategy.ec.europa.eu/en/news/commission-launches-challenge-ai-powered-cybersecurity | allowed | 11 Dec 2026 | EUR 15 million Grand Challenge, "breakthrough in AI-assisted vulnerability remediation", run by Mistral AI, AIT and KTH with JRC and ENISA. No mention of agents or the AI Act. |
| https://www.nist.gov/caisi | allowed | newest 24 Nov | Unchanged. Centre name in the summary: "Center for Advancing Innovation and Standards for Super Intelligence (CAISSI)"; consistent with last sweep's "CAISSI", so likely a renaming rather than an artefact. Items: 24 Nov SP 2400-801 comment (to 22 Feb 2027); 16 Oct incident readiness for SI training. |
| https://www.aepd.es/prensa-y-comunicacion/blog | allowed | newest 1 Dec | No post after 1 Dec. The 14 Sep post "Primera notificación de una brecha ... mediante un agente de IA" and 28 Sep "IA ofensiva" remain the only agent items. |
| https://www.cisa.gov/news-events/news | allowed | newest 2 Dec | Nothing dated 8 Dec or later on page 1 (of 42). 2 Dec "Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities" listed. |
| https://www.ncsc.gov.uk/news | allowed (404 robots) | n/a | Summariser returned no listing. Not read. |
| http://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography | allowed (404 robots) | 2 Dec 2026 (modified 3 Dec) | Relayed: refers to NCSC's existing timelines with "a particular focus on completing the highest priority actions by 1st January 2031"; linked timelines guidance dated 20 March 2025; page does not mention AI; cites a US NSA advisory about "a threat to certain forms of cryptographic systems currently in use". No stated change. |
| https://thenextweb.com/news/eu-ai-act-enforcement-powers-rogue-agent-us-china | allowed | 28 Jul 2026 | Background only: AI Office gained powers the following Sunday (2 Aug); no proceeding; Benifei: "we learned of it from a corporate blog"; 36-person evaluation unit. |

## Refused under the strict rule (not opened)

- https://www.bloomberg.com/ (robots disallow): Bloomberg's 4 Dec report on planned probes remains unread; only search-result relays seen.
- https://federalnewsnetwork.com/cybersecurity/2026/12/nsas-cryptography-warning-a-strategic-call-to-arms/ (disallowed).
- courtlistener dockets (refused last sweep, not retried).

## Searches (standard)

1. "Commission AI Act formal proceedings OpenAI Anthropic sandbox escape December 2026": snippets say Bloomberg 4 Dec reported formal proceedings planned "as early as this month", decision may slip to January; both firms answered information requests twice (24 Nov replies, per snippet); borncity.com and kurs.com.ua say proceedings started (conflict, treated as unverified). Not opened: fourweekmba, aiweekly (two items), techjacksolutions, n8nlab, borncity, kurs.com.ua, letsdatascience, techzine, euronext, tech-insider, ecosistemastartup, euperspectives, cryptonews.
2. "post-quantum migration deadline accelerated NCSC OR CISA OR ENISA OR BSI ...": snippets: NSA/ONCD/CISA advisories 2 Dec; eight firms' joint statement; one analysis says no new NSA deadline (CNSA 2.0 requirement for new NSS acquisitions from 2027 restated); a June 2026 US executive order reportedly moved the federal target from 2035 to 2031 (order number disputed between sources, unverified, pre-dates the December statements); nothing from ENISA or BSI. Not opened: all except NCSC news page; unopened NCSC PDFs (three 2026-12 files and 2026-08 timelines PDF), whitehouse.gov M-26-15 PDF, constellationr, encryptionconsulting, sectigo, neowin, fonearena, techjacksolutions, CSA.
3. "FBI OR CISA advisory AI attribution ... December 2026": snippets: FBI PSA 5 Dec (known), CISA agentic offensive frameworks advisory naming several tools ("As of November 2026, CISA has observed and responded to numerous incidents involving AOFs"), press suggests US officials suspect China-linked actors for one tool while the FBI wording is more cautious; helpnetsecurity item "Chinese AI firms are siphoning capabilities from American models, CISA warns" (new title, unopened). Not opened: all (bleepingcomputer, insurancejournal, thedefensepost, csoonline, scworld, govtech, helpnetsecurity, etc.). Primary CISA and FBI pages not located.
4. Armed robot authorisation/policy: only 2018-2022 material and the EFF items (known). Not opened.
5. Court rulings on agents/scraping: Ninth Circuit (Aug 2026) vacating the Amazon v. Perplexity preliminary injunction, treating the user as accessor; S.D.N.Y. 31 Jul Reddit ruling; nothing dated December. Not opened: all (Cooley, ABA, Ropes & Gray, zwillgen, Eric Goldman, Bloomberg Law, courtlistener PDF).
6. Pentagon/Army/MoD armed ground robot directive: nothing 2026. Not opened.

## Five best leads

1. Commission formal AI Act proceeding status. Primary to watch: https://digital-strategy.ec.europa.eu/en/policies/ai-office (unchanged on 11 Dec: no named proceeding). Bloomberg 4 Dec (unread) via relays: planned "as early as this month". Charter: first regulatory action on agents leaving test environments. Change at a known thread; no official notice yet. Conflicting relays ("already launched") should not be used without a Commission notice.
2. NCSC 2 Dec page, http://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography (new URL, not in earlier sweep files). A public body responding to the 2 Dec US statement without changing a dated deadline and without naming AI. Answers the cryptographic-guidance thread for the UK: no deadline change, no model-found reason. US side: only relays say no new NSA deadline (primary NSA/CISA text unread; CISA news listing shows only the 2 Dec joint statement).
3. AISI 10 Dec best practices, https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices (new). A government institute's draft expectations that developers show harmful AI activity "would be detected and stopped", plus risk documentation; ties to the "White House Accord on Super Intelligence" (unopened). Charter: how institutions define oversight of agents. A proposal, not an adopted rule.
4. AISI 8 Dec ranges post, https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges (new). Reports an open-weights model at the frontier on its ranges at about $42 per solve; bears on who can run capable agents and at what cost (ai-cost-and-spread). Government measurement in controlled ranges, no field evidence.
5. How AI enters official records: CISA's reported "agentic offensive frameworks" advisory and FBI 5 Dec PSA (known). New in snippets only: CISA statement that it has responded to "numerous incidents" involving such frameworks as of November 2026 (relayed by search snippet; primary unread) and press speculation about state attribution that the FBI wording does not make. Next: locate the CISA advisory primary. Not new at the FBI PSA; CISA advisory new to this log.

## Significant leads left unpursued

- Primary CISA agentic-frameworks advisory and NSA advisory text (not located; CISA news page 1 shows nothing after 2 Dec).
- The Executive order / OMB M-26-15 (June 2026) on federal PQC target 2031: pre-dates the statements; not read.
- White House Accord on Super Intelligence (named by AISI; not opened).
- CCW Review Conference final document and UN voting record (carried from last sweep; not retried).
- Ninth Circuit Amazon v. Perplexity (Aug 2026) and Reddit rulings: no December event found.

## Gaps and limits

- Bloomberg, Federal News Network and CourtListener are closed to us under the strict rule. NCSC news listing returned nothing to the summariser. CISA listing read for page 1 only. Canada's OCIO not re-read this sweep. No per-authority data-protection searches (ICO, CNIL, Garante, DPC) run. UNODA, SIPRI news and UNIDIR pages gated allowed but not fetched; ICRC page not re-read. No armed-robot official text found; search tool is US-centred and returns old material. Absence means nothing.
