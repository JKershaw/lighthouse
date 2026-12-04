# Scout 3, Software supply chain, run 2026-12-04T1211Z

**In short.** Discovery only; everything below is reported by the pages named, through a summariser. The StepSecurity feed gave six entries since 1 December: TrojanPony (a 2 December follow-up on fake coding-agent skill forks), a Gemini CLI triage flaw (CVE-2026-85259, 3 December), and updates already seen. GitHub's changelog now says `pull_request_target` enforcement began on 2 December. Island reports a PyPI campaign (DevGating) still partly live on 2 December, and search results say Hugging Face disabled the five reported model repositories by 28 November (headline only, no repository or account names recorded). No refusals, nothing urgent beyond the Hugging Face counter, nothing withheld.

Start 2026-12-04 12:12Z, end about 12:15Z by `date -u`. Tools: `lh_feeds.py`, `robots_gate.py` (strict, provider anthropic) before every fetch, WebFetch (summariser relay; all quotations came through a summariser), WebSearch. Nothing saved but this log.

## Direct publication checks

| Endpoint | UTC read | Interval | Result | Entries (publication date) |
| --- | --- | --- | --- | --- |
| https://www.stepsecurity.io/blog/rss.xml | 12:12Z | 2026-12-01 to 2026-12-03 | 6 entries | CVE-2026-85259 Gemini CLI triage flaw (3 Dec) https://www.stepsecurity.io/blog/cve-2026-85259-gemini-cli-triage-flaw-lets-issue-authors-run-code-in-github-actions ; TrojanPony (2 Dec) https://www.stepsecurity.io/blog/trojanpony-fake-ai-agent-skill-forks-analysis ; "From Developer Access to Production: The GitHub Attack Path" (2 Dec, not opened); PolinRider PRs (2 Dec) https://www.stepsecurity.io/blog/polinrider-malware-open-source-pull-requests ; Fail2Install, Drupal CVE-2026-132165 (2 Dec, not opened); WFX Phantom (feed date 2 Dec, seen 1 Dec) |

## Pages opened

| # | URL | UTC | Gate | Status | Page's own date | Reported by the page | New? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | .../trojanpony-fake-ai-agent-skill-forks-analysis | 12:13Z | allowed, keep body | fetched | 2 Dec 2026 (original disclosure 26 Nov) | Fake "improved" versions of popular coding-agent skills and plugins install a Windows trojan; 500 forks live on 2 Dec across 339 accounts, 307 accounts registered in about 100 minutes on 8 July; stolen developer token used 12 to 18 Nov to push malicious workflows into 20 repositories; skills.sh listings with passing audits. "doesn't establish that AI wrote or operated the attack." | new (TrojanPony not in earlier sweep files) |
| 2 | .../polinrider-malware-open-source-pull-requests | 12:13Z | allowed, keep body | fetched | 26 Nov, updated 27 Nov | Account opened 217 PRs, 145 merged, none with the loader; 576 of 622 checked repositories carry it, 311 accounts; CircuitVerse release workflow published 40 installers, deleted 25 Nov; "An automated AI reviewer flagged it on the AsyncAPI pull request within four minutes." | PolinRider seen 27 Nov; this PR-specific post new |
| 3 | .../cve-2026-85259-gemini-cli-triage-flaw-lets-issue-authors-run-code-in-github-actions | 12:13Z | allowed, keep body | fetched | 3 Dec 2026 (Google disclosure 1 Dec) | CVSS 4.0 of 10.0 in legacy Gemini CLI issue-triage workflows; crafted issue content can lead to command execution on the runner; CISA enrichment lists exploitation "none" as of 2 Dec; no Dependabot alerts because no npm version mapping. | new |
| 4 | https://blog.github.com/changelog/ (301 from github.blog/changelog/) | 12:13Z | allowed, keep body | fetched first 100,000 of 246,339 chars | to 4 Dec | "pull_request_target enforcement begins December 2" (2 Dec); Dec 3 "Copilot code review: Dependency vulnerability and license compliance scans"; no npm entries 1 to 4 Dec in the part read. | enforcement entry new |
| 5 | https://blog.pypi.org/ | 12:13Z | allowed, keep body | fetched | 18 Nov latest | Nothing newer than "Stricter checks for uploaded distributions on PyPI" (18 Nov). | seen |
| 6 | https://www.island.io/blog/devgating-the-pypi-malware-that-stays-silent-until-it-finds-a-developer | 12:14Z | allowed, keep body | fetched | 2 Dec 2026 | Eight packages in four waves since 25 Sep, newest version 1 Dec; a hidden helper "stays dormant until" a developer environment matches a condition; some removed (one on 16 Oct), others live when written; advice to "Enforce package installation policies for AI agents". | new |

Gated but not opened: thehackernews.com DevGating post and transformernews.ai (both allowed, only read as search summaries); socket.dev/blog (allowed, keep no body, not opened this sweep); rustsec.org (allowed, not re-read); blog.github.com Dec 2 changelog entry (allowed, not opened, search summary only).

## Searches

1. "npm OR PyPI compromised package malware December 2026": results include Island (opened), The Hacker News, a GitHub malware advisory for an npm package "helper-agent" (2 Dec, from a search summary only), Aikido figures repeated. Not opened: others (mallory, zerohour, helix, bozokmedia).
2. "Hugging Face malware models removed December 2026": search summaries say the five repositories were disabled by 28 Nov, 2,428 downloads as of 27 Nov, and a copy of one model remained on another hub on 29 Nov. Account names appeared in result titles and are not recorded here. Not opened: i10x, maccus, pasqualepillitteri, urgent.news, others.
3. "GitHub pull_request_target default block December 2 2026 took effect": only pre-enforcement explainers; no report of how rollout went. Not opened.
4. "pull_request_target enforcement begins December 2 changelog": found the Dec 2 changelog URL; coverage says date moved on an 21 Oct editor's note; no rollout report.
5. "Aikido 4,837 compromised accounts probe pull requests 61,764 repositories": WFX campaign figures from Aikido (4,837 accounts, 61,764 repositories, 10,431 PRs into repositories not owned, 92 per cent still open); other outlets give different counts.
6. "malicious MCP server OR agent skill package ... 3 December 2026": no specific incident; OX Security "Plug and Pray" research (23 Nov, 542,207 components, vendor source) and an Adversa December roundup, from summaries only.

## Five best leads

1. **Hugging Face model repositories disabled (headline, search summaries only; primary page not identified).** Reported by several secondary outlets: the five reported repositories were disabled by 28 Nov, with a copy still on another hub on 29 Nov. Matters: whether a hub's takedown follows a public report within a day, and whether copies persist on other hubs. Touches LH063 (its daily counter read to 14 Dec) and the ai-cost-and-spread page. Time-sensitive for LH063 only as a check that its counter reads still resolve; no further action proposed by the scout.
2. **TrojanPony: fake coding-agent skill forks (https://www.stepsecurity.io/blog/trojanpony-fake-ai-agent-skill-forks-analysis, 2 Dec).** Reported: 500 forks live across 339 accounts, lures built for agents, skills.sh audits passing, stolen token used to push workflows. Matters: a spread path whose victims are agent users, run by people (no AI operator established). Touches LH041 (registry worm waves) and P-0012 style questions; no existing proposal found naming it. A countable object (live forks) that decays as accounts are removed.
3. **DevGating on PyPI (https://www.island.io/blog/devgating-the-pypi-malware-that-stays-silent-until-it-finds-a-developer, 2 Dec).** Reported: eight packages, four waves since 25 Sep, reported to PyPI on 1 Dec, some still live on 2 Dec. Matters: a registry takedown lag with dates on both sides, a candidate fetch-count case in the style of LH040, LH049 and LH053. Time-sensitive: packages may be removed within days, so any "still live" reading is lost if nobody looks soon.
4. **`pull_request_target` enforcement began 2 December (https://blog.github.com/changelog/ with its 2 Dec entry).** Reported: block by default in affected public repositories unless an event policy allows it. Matters: a platform closing a door that the WFX and PolinRider style campaigns lean on; touches LH051 and P-0012. I found no report of how rollout went; the before and after window is now open.
5. **CVE-2026-85259, Gemini CLI triage workflows (https://www.stepsecurity.io/blog/cve-2026-85259-gemini-cli-triage-flaw-lets-issue-authors-run-code-in-github-actions, 3 Dec).** Reported: critical flaw in an AI agent action where issue text can lead to command execution on runners; no exploitation per CISA enrichment on 2 Dec; copied workflows not updated by upgrading. Matters: an agent embedded in build infrastructure as an entry point, and a fix that does not reach copies (fits the software-updates investigation's uptake question). No proposal found.

## Gaps

socket.dev not read this sweep (keep no body); crates.io blog not tried (unreachable robots.txt last sweep); no primary Hugging Face statement found; the npm "helper-agent" advisory only seen in a search summary; pull_request_target rollout outcome not found; Fail2Install and the "GitHub Attack Path" posts not opened (not AI-specific by title); bee-js, WPPConnect, LiteLLM and agent-framework follow-ups not searched.

## Withheld under research safety

Repository and account names for the Hugging Face case, which appeared in search result titles, were not recorded. Nothing else withheld.

*Edited by the driving session, 4 December 2026, at the gate's request: the name of the other hub said to hold a copy of a reported model is generalised to "another hub", so the record keeps no pointer to where a copy persists.*
