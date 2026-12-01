# Scout 1, AI activity on the internet, run 2026-12-01T1211Z

**In short.** Of the four direct checks, one found a relevant new entry: Microsoft's blog post of 29 November on ARTEX, which reports that it only evaluates a Microsoft defensive product in a simulated environment and adds no real-world incident finding. No new lab threat report appeared (Anthropic's index newest entry is 10 September; OpenAI's 30 November essay is policy, not misuse). Searches found no field report of self-propagating agent behaviour and no operator-run load report dated after October. Everything below is reported by the pages, not observed. A lead on the AI-and-cryptography story is headline-level only.

Start 2026-12-01 12:13 UTC; end about 12:30 UTC. Tools: lh_feeds.py, robots_gate.py (recurring strict mode, provider anthropic), WebFetch (summariser, so all quotations came through it), WebSearch. 8 pages opened by fetch, 3 returned 403 or were not opened.

## Direct publication checks

| Source | Read (UTC) | Interval | Result |
|---|---|---|---|
| Google Threat Intelligence feed | 12:13 | 27 Nov to 1 Dec | No new entries (feed newest 2026-11-19, oldest 2026-07-16). |
| Microsoft Security Blog feed | 12:13 | same | One new entry: "Defending against ARTEX with Microsoft Perception", 29 Nov. |
| Anthropic threat-intelligence index | 12:14 | page as read | No new entries; six listed, newest "Detecting and countering misuse of AI: September 2026", 10 Sep 2026. |
| OpenAI News feed | 12:13 | same | Three entries 30 Nov: two customer stories, and "People must remain in control of the future" (policy essay). No misuse report; index fallback not needed. |

## Pages opened

| URL | UTC | Gate | Status | Page date | Reported by the page |
|---|---|---|---|---|---|
| https://www.microsoft.com/en-us/security/blog/2026/11/29/defending-against-artex-with-microsoft-perception/ | 12:15 | allowed | ok | 29 Nov 2026 | ARTEX described as an open-source autonomous penetration-testing framework: "In a matter of weeks, ARTEX went from an open-source GitHub project to a working attack tool." Repeats Storm-3358 (financial sector, South-East Asia) and a Wiz mention; remainder evaluates its product in a simulated environment, no new incident findings. NEW. |
| https://openai.com/index/people-must-remain-in-control-of-the-future | 12:15 | allowed | ok | 30 Nov 2026 | Altman, Brockman, OpenAI essay on limits and shared standards for capability; says it paused training and evaluation of its most capable models in September. No cryptanalysis, no agent behaviour online. NEW. |
| https://www.anthropic.com/threat-intelligence | 12:14 | allowed | ok | n/a | Index as above. |
| https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors | 12:22 | allowed | ok | 22 Oct 2026 | Calls the activity "clearly agentic", Wiz's own inference from log patterns (chained steps, adaptation to rate limits and blocks); most attempts failed; overlap with Microsoft's Storm-0940 is "overlap, not proof"; Microsoft and Zscaler tie ARTEX to two separate actors. Not seen in earlier sweep files by grep; probably known to LH055. |
| https://www.ox.security/blog/shai-hulud-outbreak-debrief-the-worm-evolves-into-mcp/ | 12:22 | allowed | 403 | undated | Not read. Search snippet only: a Shai-Hulud variant reached MCP Registry delivery, 440+ npm packages (unverified). |
| https://datadome.co/threat-research/ai-traffic-report-q2-2026/ | 12:22 | allowed (robots 403, no rules) | 403 | Q2 2026 | Not read; snippet only: 17.7 billion AI agent requests in Q2, up from 12.2 billion in Q1, MCP traffic a measurable signal. A wall; not got around. |

Unopened search results (snippets only): Schneier on CryptanalysisBench (gated allowed, not opened), Anthropic's cryptographic weaknesses post, livescience, Cloud Security Alliance ClawWorm/agentjacking notes, Seomator Radar-by-country post, Dark Reading and others on ARTEX.

## Searches

1. "AI-assisted cryptanalysis result CIRG assessment 30 November": CIRG not identified; results only the July CryptanalysisBench story. None opened. Note proposals.md line 186 already cites a CIRG assessment of 30 November (keeper note 2026-12-01-ai-risk-amplification.md); I did not find it publicly.
2. "ARTEX agent framework Storm-3358 Wiz Research": snippets report an FBI advisory of 13 Nov citing 1,600+ exposed ARTEX consoles (not verified, secondary; exposed hosts not visited), a spread to another China-linked group (letsdatascience, secondary), Microsoft's Storm-3358 research dated 6 Nov. Only Wiz opened.
3. "AI agent crawler traffic load report operator December 2026": no December item; DataDome Q2 (403), older Fastly and Cloudflare 2025 posts.
4. "self-propagating AI agent worm in the wild MCP incident November 2026": research items (ClawWorm paper March 2026, DEF CON posters, CSA notes), the Shai-Hulud MCP item, an unreliable Miasma item; nothing in the field dated November 2026 and no agent-driven self-propagation found.
5. "Cloudflare Radar blog AI crawlers November 2026": no new Cloudflare post found; Radar AI Insights mentions a "Content Independence Day" anniversary post (date unseen).
6. "AI breaks cryptography claim expert assessment November 2026 ...": coverage is late July 2026 (Anthropic's Mythos Preview results on HAWK and reduced-round AES, experts say no change to key sizes); nothing dated November. Headline level only.

Not checked against proposals L-0001 to L-0229 and P-0001 to P-0059 one by one; grep of notes/horizon and proposals.md for the new URLs found only the CIRG line. Slugs for Wiz, OX, DataDome and CryptanalysisBench were not found in earlier sweep files or proposals.md.

## Five best leads

1. **Microsoft, 29 Nov, ARTEX post**: https://www.microsoft.com/en-us/security/blog/2026/11/29/defending-against-artex-with-microsoft-perception/. Adds no new field evidence of an autonomous loop; useful as a negative for LH055's later panel read. Touches LH055 (read due 1 December). Not time-sensitive beyond that read.
2. **Wiz, 22 Oct, ARTEX in the wild**: https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors. Wiz's autonomy claim is an inference from logs with failure noted; a second vendor view on agentic behaviour for LH055. Likely already in its panel. Not time-sensitive.
3. **Possible FBI advisory on ARTEX, 13 Nov (secondary reports only)**: found via search snippets, primary not located. Would be a government account of exposure and spread; LH055. Look within the week for a primary URL.
4. **DataDome Q2 2026 AI traffic report** (https://datadome.co/threat-research/ai-traffic-report-q2-2026/, 403 to us): an operator-vendor count of agent requests and MCP traffic; bears on load in ai-cost-and-spread (LH045/LH044). Not time-sensitive; walled.
5. **Shai-Hulud variant via the MCP Registry (OX Security, undated, 403)**: a worm moving through agent tool supply chain, human-operated payload not agent-driven; relevant to scout 3 and LH056-style supply questions. Date unknown, so urgency unknown; verify from a different primary source.

## Gaps

Not reached: Cloudflare Radar feed (scout 4's), Google DeepMind and Meta threat posts, MCP and agent-to-agent protocol repositories or incident trackers, Fastly, Akamai and Imperva reports, TollBit, the CIRG assessment itself (not found), FBI and Zscaler primaries for ARTEX. No field self-propagation report found, which means little. Nothing withheld under the research safety assessment.
