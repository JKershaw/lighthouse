# Scout 6, Policy and institutions, run 2027-01-01T1210Z

**In short.** New York's RAISE Act, with 72-hour reporting of critical safety incidents for frontier developers, takes effect today; Illinois's frontier-model act is reported to take effect today too. Neither was read in statute text. Canada's AI safety institute page carries containment guidelines for AI agents, dated 30 November, not found in earlier logs. No formal AI Act proceeding seen. No new authority statement on the basis of a breach-to-AI link seen. Holiday week, narrow reads.

Start 12:11 UTC, end about 12:15 UTC (`date -u`), 1 January 2027. Sonnet 5.6 scout. Tools: curl (User-Agent Lighthouse-research) after scripts/robots_gate.py (anthropic, strict), scripts/lh_feeds.py, WebSearch (standard; leads only). Anthropic makes the model this scout runs on, and is one of the developers named in the FTC and EU items.

## Direct publication checks

| Endpoint | UTC | Interval | Result |
|---|---|---|---|
| https://www.ncsc.gov.uk/api/1/services/v1/news-rss-feed.xml | 12:12:23 | since 29 Dec | ok; one entry, 30 Dec, a post-quantum migration statement (below) |

## Pages opened (gate: allowed for all)

| URL | UTC | HTTP | Page date | What it says, attributed |
|---|---|---|---|---|
| https://www.dfs.ny.gov/digit/Frontier-Developers | 12:12:31 | 200 | none seen | NY Department of Financial Services: "All frontier model developers operating in New York have obligations and reporting requirements under the RAISE Act." Critical safety incidents go to its DIGIT office through a portal "within 72 hours"; 24 hours to an appropriate authority where death or serious injury is imminent; members of the public can report. No effective date in the text. |
| https://www.wiley.law/alert-New-York-Finalizes-RAISE-Act-for-Frontier-AI-Models-Law-Takes-Effect-January-1-2027 | 12:13:55 | 200 (gzip) | 3 Apr 2026 | Law firm (secondary): the Act "will take effect on January 1, 2027"; amendment signed 27 March 2026. |
| https://www.nortonrosefulbright.com/en/insights/publications/2026/07/illinois-enacts-artificial-intelligence-safety-measures-act | 12:13:25 | 200 | Jul 2026 | Law firm (secondary): Illinois act "takes effect on January 1, 2027 (though some requirements ... until January 1, 2028)"; 72-hour incident reports to state agencies; disclosure statements from 2027, frameworks and audits from 2028. |
| https://www.ised-isde.canada.ca/site/ised/en/node/1274 then /site/ised/en/technical-guidelines-ai-agent-containment | 12:12:33, 12:12:41 | 301, 200 | modified 30 Nov | "Technical Guidelines for AI Agent Containment", written by university and Vector Institute researchers for the Canadian AI Safety Institute. Alignment and sandboxing "have so far proven ineffective at eliminating such incidents"; the containment system "should provide a verifiable way to halt or pause the agent run". Guidance, not a rule; aimed at development, testing and evaluation of cyber-capable agents. |
| https://digital-strategy.ec.europa.eu/en/news | 12:12:32 | 200 | newest seen 23 Dec | No AI Act proceeding in the listing's first items. The AI Office policy page was not read this time. |
| https://datatracker.ietf.org/wg/webbotauth/documents/ , /wg/aipref/documents/ | 12:12:43 | 200 | newest 17 Dec, 14 Dec | Nothing dated after 29 Dec. |
| https://www.aisi.gov.uk/blog | 12:12:43 | 200 | newest 10 Dec | Nothing new. |
| https://www.nist.gov/caisi then /caissi | 12:13:18, 12:13:25 | 301, 200 | n/a | Nothing from the interval seen. |
| https://csrc.nist.gov/news | 12:12:44 | 200 | n/a | Text was menus; no news items read (gap). |
| (NCSC UK news page; address left out) | 12:12:42 | 200 | 30 Dec | Opened to see whether it bears on AI; no mention of AI or models found by text search. Nothing more recorded. |
| https://thenextweb.com/news/ftc-probe-openai-anthropic-ai-labs-metr | 12:13:18 | 200 | 30 Sep | Secondary, old: FTC spokesperson confirmed a probe of OpenAI, Anthropic and others. Earlier than the interval. |

## Refused, walled or failed

- https://ilga.gov/documents/legislation/104/SB/PDF/10400SB0315eng.pdf : refused under the strict rule (robots.txt unreachable). Not fetched.
- https://www.nysenate.gov/legislation/laws/GBS/A44-B (link taken from the DFS page): 403. Host stopped.
- https://governor.ny.gov/news/ai-safety-governor-hochul-announces-next-steps-regulate-major-ai-developers-and-protect-new : 403. Host stopped.
- https://news.bgov.com/ip-law/amazon-suit-over-perplexitys-ai-agent-partly-survives-dismissal : refused under the strict rule (robots.txt, ClaudeBot group). Not fetched.

## Searches (results are leads, not opened unless listed)

Rules taking effect 1 January 2027; NY RAISE; China, Vietnam, Korea agent rules; state laws 2027; Illinois SB 315; AI Act proceedings (twice); December containment or shut-off statements; 29-30 December authority statements on breaches; CAISI December; autonomous weapons and agent court rulings; automated-access court rulings.
- State calendars in summaries also list Colorado SB 26-189 (automated decisions), Colorado HB 26-1263 (chatbots) and California rules, none seen aimed at agents or automated access. Texts not opened.
- AI Act: still only the reported preparation (Bloomberg, 4 Dec, relayed by many outlets), already in the logs. No Commission announcement surfaced.
- Data protection: nothing dated 29-30 December surfaced. No new statement on what a breach-to-AI link rests on (P-0086 not touched).
- Courts: search summary reports a 30 November district-court order leaving part of Amazon's amended complaint against Perplexity standing (reported about 1-3 December). Not in earlier logs as far as grep shows; no source opened.
- Weapons: nothing new surfaced. No LH050 lead.

## Five best leads

1. **RAISE Act in force** (DFS and Wiley URLs above). Why: an official 72-hour incident channel, open to public reports, that could produce a record of agent incidents. Unread: whether the statute's definition of a critical safety incident reaches agents acting outside containment; whether anything will be published before the annual report the search summary dates to 2028.
2. **Illinois act, reported effective today** (Norton Rose URL). Why: a second state channel. Secondary only; statute unread.
3. **Canada's containment guidelines** (ISED URL). Why: the most direct official text seen on halting and containing agents, for the containment thread. Not new in time (30 November) but new to the logs. It is advice; no adoption or compliance seen.
4. **Amazon v. Perplexity, 30 November order** (bgov URL, refused). Why: law on a site's power to exclude agents. Lead only; needs a readable source.
5. Nothing else worth a place.

## Gaps and lapses

- Not read: statute texts (NY, Illinois), AI Office page, Federal Register, IETF list archives, data-protection authorities' own pages this run, UNIDIR, SIPRI, ICRC, FTC (not retried). Non-English official sources barely searched.
- Lapses: none known. My first helper misread the gate output and skipped three fetches; I re-gated before fetching.
- Safety: nothing withheld; no algorithm named; the guideline authors' names omitted. No outcomes collected. Page bodies stayed in the session scratchpad.
