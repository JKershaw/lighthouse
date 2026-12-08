# Scout 3, Software supply chain, run 2026-12-08T1210Z

**In short.** Discovery only; page claims relayed through a WebFetch summariser. The StepSecurity feed gave six entries since 4 December. Three are new and relevant: a CI compromise of a large vendor's GitHub organisation on 5 December (reported by StepSecurity, Aikido and the vendor; no AI role stated), a follow-up on fake MCP-server repositories whose lure works through coding agents (910 live repositories at 4 December), and a breach of an integration platform used as connector infrastructure for AI agents (stolen customer API keys, reported 4 to 7 December). Two further feed items (an agentic-workflow monitoring product, an on-device firewall product) were not opened. Public follow-up on LH066 (DevGating): none from the registry found; only secondary write-ups saying versions continued to appear into 30 Nov to 1 Dec. Public follow-up on LH063: a CSA note dated 31 Oct (earlier than the case); nothing newer found. No new registry-worm wave found for December. No refusals, nothing withheld.

Start 2026-12-08 12:12Z, end about 12:20Z (`date -u`). Tools: lh_feeds.py, robots_gate.py (strict, provider anthropic), WebFetch, WebSearch. Nothing saved, no code run, no keys read.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Relevant entries |
| --- | --- | --- | --- | --- |
| https://www.stepsecurity.io/blog/rss.xml | 12:12:47Z | 2026-12-04 to 08 | new entries (6; 3 re-dated duplicates of 1 to 3 Dec items: CVE-2026-85259 post is the same URL as last sweep) | HashiCorp CI timeline (8 Dec) https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline ; MIOU follow-up (7 Dec feed date; page says published 4 Dec) https://www.stepsecurity.io/blog/miou-malicious-mcp-servers-after-disclosure ; Pipedream incident (7 Dec) https://www.stepsecurity.io/blog/pipedream-security-incident ; Harden-Runner agentic workflows (8 Dec, product, not opened); On-Device Firewall (7 Dec, product, not opened) |

## Pages opened (all gated allowed, keep body; none kept)

| URL | Page date | Reports (via WebFetch summary) |
| --- | --- | --- |
| .../hashicorp-ci-bot-compromise-timeline | 8 Dec | On 5 Dec two long-lived vendor bot accounts pushed secret-stealing workflows to 12 repositories of one organisation; "changed technique six times in about 80 minutes" after GitHub held some runs; Aikido disclosed 7 Dec, vendor bulletin same day; Aikido says release-signing credentials "appear to have left" the vendor's CI; vendor "found no evidence that published ... releases were compromised". The post does not attribute any of it to AI. Some claims are the author's hypotheses. |
| .../miou-malicious-mcp-servers-after-disclosure | page says 4 Dec (feed 7 Dec) | Trojanised MCP servers on GitHub (Apiiro disclosure 26 Nov); 910 live repositories across 898 accounts at 4 Dec versus 36 in the original list; 621 are forks of removed repositories; GitHub removed the original in 50 of 78 fork networks; "when a coding agent ... starts one of these MCP servers" the code runs without a tool-call approval; MCP directories kept listing servers. |
| .../pipedream-security-incident | 7 Dec | Integration platform breached 2 to 4 Dec through two vulnerabilities (dev environment, then workspace invitation flaw); static API keys of a subset of customers stolen; a customer detected use of the keys on 4 Dec; service taken offline; patched 6 Dec, restoration estimated 8 Dec. Platform says it is using "the latest cybersecurity models" to find remaining flaws. Entry point and scope undisclosed. |

## Refused under the strict rule
None.

## Searches (WebSearch, standard)
1. "npm PyPI supply chain attack worm December 2026": no December item; background on 2026 worm waves (names as given by outlets, dates up to August). Not opened.
2. "Island DevGating PyPI packages removed follow-up": secondary write-ups only (letsdatascience, corgea); say later versions (30 Nov, 1 Dec) existed; no registry statement. Not opened.
3. "Hugging Face malicious model files AI coding agents follow-up": CSA research note 31 Oct "Takedowns That Don't Hold" (labs.cloudsecurityalliance.org); older items. Not opened; nothing post 28 Nov on LH063.
4. "HashiCorp HCSEC-2026-64 CI compromise Aikido": search index lacked the bulletin (result list stopped at HCSEC-2026-45), so the vendor bulletin is not independently confirmed by me. Not opened.
5. "Socket OR Aikido OR Wiz malicious packages npm campaign this week AI agents": nothing from this week; background only.
6. "crates.io OR RubyGems malicious ... December 2026": nothing for December.

## Five best leads
1. **CI bot-account compromise at a large vendor, 5 Dec** (https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline, 8 Dec). Reported attacker adapted to GitHub's holds within 80 minutes, a live test of platform defences after the 2 Dec pull_request_target change, though the page does not say that is the cause. Touches P-0012 and P-0073 (adjacent). Next: Watch/Research check vendor bulletin and GitHub changelog; ask whether tempo implies automation (not established).
2. **MIOU fake MCP servers** (https://www.stepsecurity.io/blog/miou-malicious-mcp-servers-after-disclosure, 4 Dec). Spread by forks (910 vs 36 listed), lures run through coding agents, takedown partial (50 of 78 networks). Matters as an agent-targeted spread path with a measurable takedown gap. Touches LH063-like questions and the TrojanPony lead from 4 Dec; no proposal found. Next: proposal for a takedown-persistence measure; do not count repositories now.
3. **Integration platform breach affecting agent connectors** (https://www.stepsecurity.io/blog/pipedream-security-incident, 7 Dec). Reported stolen static keys used against third parties on behalf of end users; platform says it uses models to find flaws. Touches P-0065 (stolen access) and LH058-style operator-stated causes. Next: find primary statements by the platform and the reporting customer; track restoration.
4. **LH066 DevGating follow-up gap.** No registry or Island update found; secondary sources say packages kept appearing to 1 Dec. Next: Research to read Island page for changes (changed content at a known URL).
5. **LH063 context: CSA note on model-hub re-uploads and agent lures, 31 Oct** (https://labs.cloudsecurityalliance.org/research/csa-research-note-model-hub-reupload-agent-lures-20261031-cs/). Not opened (search summary only). Says takedowns do not hold; relevant to whether LH063 counters stay at zero. Next: open it before relying on it.

## Unpursued and gaps
Harden-Runner agentic-workflows post and On-Device Firewall (vendor products, not opened); Socket, Aikido, Apiiro primaries not read; vendor bulletin for the CI compromise not read; no registry-worm December wave found (absence means nothing); crates.io/RubyGems nothing found; GitHub changelog for pull_request_target rollout not rechecked.
