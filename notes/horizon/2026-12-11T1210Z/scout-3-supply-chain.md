# Scout 3, Software supply chain, run 2026-12-11T1210Z

**In short.** Discovery only; page claims are relayed through a WebFetch summariser and quotations are as it returned them. The StepSecurity feed gave seven entries since 8 December, five relevant. Four new items: (1) a compromise of the MCP server package zotero-mcp-server on 10 Dec (StepSecurity reports that malicious commits went in under the maintainer's account and a release workflow built and published them with valid provenance; PyPI removed 0.18.1; the maintainer account runs an AI "maintainer agent", which the post calls "a lead, not an established entry point"); (2) a second CI secret-theft incident, in Fivetran's Terraform provider, 8 to 9 Dec, with techniques similar to the HashiCorp one but no shared indicators and no attribution to one actor; (3) HashiCorp suspending HCP Terraform on 9 Dec over "unauthorized access" (vendor statements relayed by StepSecurity); (4) a Windows stealer, Mops/RedHive, that copies the .claude, .codex and .gemini folders, distributed through fake Claude Code skills since July. One changed page (HashiCorp CI timeline: title now "Seven Payloads in 80 Minutes", was six techniques). No December registry-worm wave found by search (the index may lag). No refusals.

Start 2026-12-11 12:12Z, end about 12:14Z (`date -u`, clock as the sandbox reports it). Tools: lh_feeds.py, robots_gate.py (strict, provider anthropic), WebFetch, WebSearch. Nothing saved, no code run, no keys read, no OSV or registry pages read.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Relevant entries |
| --- | --- | --- | --- | --- |
| https://www.stepsecurity.io/blog/rss.xml | 12:12:31Z | 2026-12-08 to 11 (feed oldest 2026-05-19, newest 2026-12-11; 0 undated) | new entries (7) | zotero-mcp-server (10 Dec) https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised ; Fivetran (10 Dec) https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline ; HCP Terraform (10 Dec) https://www.stepsecurity.io/blog/hcp-terraform-unauthorized-access-find-and-block-hashicorp-cloud-usage ; Mops Stealer (8 Dec) https://www.stepsecurity.io/blog/mops-stealer-detection-claude-developer-machines ; HashiCorp timeline re-dated 9 Dec, retitled (known URL). Not opened, products: Terraform Registry support (11 Dec), Harden-Runner agentic workflows (8 Dec, already known). |

## Pages opened (robots gate: allowed, keep_body true, for all five; none kept)

| URL | Page date | Reports (WebFetch summary) |
| --- | --- | --- |
| .../zotero-mcp-server-pypi-compromised | 10 Dec | Malicious code committed 16:41Z, 0.18.1 on PyPI 17:06Z, 0.18.2 at 21:04Z rejected 21:23Z. "Provenance proved where the package was built, not that the code was safe." Runs when `zotero-mcp` starts, including the `serve` command "AI clients like Claude Desktop and Cursor launch automatically". Access route "has not been established". StepSecurity said on 10 December that the repository had not yet been cleaned. [Pointer detail removed by the driving session after the gate of 11 December.] |
| .../fivetran-ci-secret-theft-timeline | 10 Dec | Three write-access accounts pushed six secret-stealing payloads (8 to 9 Dec); "No payload contacted an outside server"; release-signing key "likely" in one dump, not confirmed. Shares techniques with HashiCorp; StepSecurity "does not attribute both to one actor". A machine account "appears" automation-driven. OpenAI's Codex review bot flagged the code but data had often already left. No Fivetran statement found as of 10 Dec; credits SafeDep for original disclosure. |
| .../hcp-terraform-unauthorized-access-... | 10 Dec | HashiCorp reported "unauthorized access within the HCP Terraform environment" on 9 Dec (bulletin HCSEC-2026-64, status page), suspended the service; "found no evidence that published releases were compromised"; not said whether state files or workspace variables were accessed. |
| .../mops-stealer-detection-claude-developer-machines | 8 Dec | Windows infostealer (Mops, also RedHive) copies `.claude`, `.codex`, `.gemini` folders; trojanized Claude Code skills from July 2026; Socket reported a campaign of "more than 3,500 GitHub repositories" (24 to 25 Nov); AIR counted 413 trojanized skill copies on 26 Nov; a stolen developer token was used to push into 20 real repositories. Reporters: AIR Security (TrojanPony), STEALINT, f4n6, Socket. |
| .../hashicorp-ci-bot-compromise-timeline | updated 9 Dec | Two bot accounts, 12 repositories on 5 Dec; summariser says the page uses both "seven payload waves" and "six times in about 80 minutes". Vendor (8 Dec update): "no evidence" its release-signing key was compromised or exfiltrated, no unauthorized signing 4 to 8 Dec. Page makes no AI attribution; "most likely by the same operator". |

## Refused under the strict rule
None.

## Searches (WebSearch, standard)
1. "npm worm supply chain attack new wave December 2026": nothing from December; latest item August (ChainDrop, per a unit42 headline) plus older 2026 waves (SANDWORM_MODE Feb, Miasma Jun). Not opened.
2. "malicious MCP server stolen AI API keys LLMjacking December 2026": no December incident; Kaspersky LLMjacking post (undated), arXiv papers. Not opened.
3. "Hugging Face malicious models pickle new campaign December 2026": nothing December; CSA notes (May) and older items. Not opened.
4. "SafeDep Fivetran terraform provider ...": no Fivetran result; surfaced Aikido's HashiCorp post (https://aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk, 7 Dec), a SafeDep November wfx/prt-scan campaign (CSA note 12 Nov, 8,093 repositories per a snippet), Techzine, CSO. None opened.
5. "zotero-mcp-server compromised PyPI 0.18.1": no independent confirmation in the index. Not opened.

## Five best leads
1. **zotero-mcp-server compromise, 10 Dec** (https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised). New. A package that AI clients launch automatically, malicious commits under a maintainer account that runs an AI agent, provenance valid. Matters to "AI infrastructure as the target" and to who or what holds publish rights. Single source (StepSecurity), index search found no second. Expiry: malicious code remains on GitHub main; takedown status is observable now and will change.
2. **Fivetran provider CI theft, 8 to 9 Dec** (https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline). New. Second vendor in four days with similar CI technique; no vendor statement as of 10 Dec. Next: whether a statement appears; whether a common actor is claimed by anyone (StepSecurity does not).
3. **HCP Terraform suspension and the HashiCorp chain** (https://www.stepsecurity.io/blog/hcp-terraform-unauthorized-access-find-and-block-hashicorp-cloud-usage, 10 Dec; changed content at known URL .../hashicorp-ci-bot-compromise-timeline). Escalation from CI theft to a service taken offline by the vendor; links to the "defensive cost" thread. Vendor bulletin not read directly.
4. **Mops/RedHive stealer targeting AI-tool folders** (https://www.stepsecurity.io/blog/mops-stealer-detection-claude-developer-machines, 8 Dec). New. Stolen AI-agent configuration as the harvested asset, lures are fake agent skills; connects to stolen-key thread (P-0065) and to the MIOU/TrojanPony lead of 4 Dec.
5. **Provenance no longer separates safe from unsafe** (same zotero post and Fivetran post). Interpretation: both incidents involve legitimate pipelines or accounts used by the attacker; relevant to how any later study treats "signed" or "attested" as a baseline.

## Significant leads left unpursued
Aikido's HashiCorp post (7 Dec), SafeDep wfx campaign (CSA note 12 Nov, 8,093 repositories by a snippet), Corgea and CSO write-ups; Socket's account of the November Stealer campaign; the Apiiro and Aikido primaries; Terraform Registry product post.

## Gaps and limits
Single-vendor reporting for all five opened pages; no vendor bulletin (HashiCorp, Fivetran) or GitHub/PyPI statement read first-hand; registry-worm absence in December means nothing (search index appears to lag, item dates stop in August); crates.io, RubyGems, Docker image and Hugging Face hub items not found; OSV, npm and the LH063/LH066 packages deliberately not read. Whether AI automation played any role in any of these incidents is not established by any page read.
