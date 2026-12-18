# Scout 3, Software supply chain, run 2026-12-18T1210Z

**In short.** Discovery only; page claims relayed through a WebFetch summariser, quotations as returned. The StepSecurity feed gave three entries since 15 Dec. Main new lead: a Redis CI compromise (13 to 14 Dec; two engineer GitHub accounts pushed secret-dumping workflows to nine repositories, a tag push on a Terraform provider repository started a release, a package-signing key environment targeted), the third vendor in about two weeks after HashiCorp (5 Dec) and Fivetran (8 to 9 Dec). A second: bex-co/bex (15 Dec), a maintainer push credential used to edit scripts that workflows run, described by StepSecurity as "automated", with an agent-feature identity mentioned only as a possible explanation, not a finding. No source found claims an AI agent's own action spread a compromise. Third: Vite dev-server CVE-2026-140097 (in KEV 11 Dec per StepSecurity) with campaigns reported to target AI coding tool logins. No new registry-worm wave dated December found (search only; no package records or OSV read). One 404. Search index lags.

Start 2026-12-18 12:12Z, end about 12:15Z (`date -u`). Tools: lh_feeds.py, robots_gate.py (strict, provider anthropic), WebFetch, WebSearch. Nothing saved, no code run, no keys read.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Relevant entries |
| --- | --- | --- | --- | --- |
| https://www.stepsecurity.io/blog/rss.xml | 12:12:04Z | 2026-12-15 to 18 (feed oldest 2026-05-20, newest 2026-12-18; 0 undated, 0 skipped) | new entries (3) | Redis CI compromise, 18 Dec; bex-co/bex, 15 Dec; Vite CVE-2026-140097, 15 Dec (all opened) |

## Pages opened

| URL | Gate | Page date | Reported |
| --- | --- | --- | --- |
| https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline | allowed, keep_body true | 16 Dec, updated 18 Dec | Reported: 14 Dec 18:45 to 19:00Z, two engineer accounts, 27 commits to nine repositories (one probe, 26 secret-dumping workflows, branch deleted after each push); initial access 13 Dec via a test-results service (per Redis); most payloads printed secrets hex-encoded to logs, 17 committed base64 secrets back; two jobs targeted environments without protection, one guarding a package-signing key, since replaced; second account made and deleted branches in a Terraform provider repository and a tag push from it started a release, "Redis says the released version is clean"; public-repo workflows held for approval and never ran, internal ones ran. "None of the sources claim an AI agent"; timing "points to a script" (inference). A shared workflow template with another organisation's attack is "a shared template, not proof of a shared operator." |
| https://www.stepsecurity.io/blog/bex-co-bex-compromise | allowed, keep_body true | 15 Dec | Reported: direct pushes to main with a maintainer's push credential, about 2.5 h from about 09:26Z; stage 1 sent runner environment and a production kubeconfig out; stage 2 printed encoded secrets to public logs and altered the project's log redactor; stage 3 workflows under the organisation's GitHub App identity requested up to 268 secret names, probably failed. About 264,000 characters leaked over four runs. "Nothing recovered identifies who or what was driving it"; the platform's own agent feature "already pushes branches as the App", offered as a possible explanation, not a finding. Activity reached a sibling repository. |
| https://www.stepsecurity.io/blog/vite-cve-2026-140097-dev-server-rce | allowed, keep_body true | 15 Dec | Reported: critical dev-server flaw (CVSS v4 9.1), exploitation confirmed, CISA KEV 11 Dec, Unit 42 and Lupovis documented attacks; campaigns "target AI coding tool credentials, including Claude Code, Codex and Antigravity logins" (summariser's wording). |
| https://aikido.dev/blog/redis-github-accounts-compromised | allowed, keep_body true | 16 Dec, updated 17 Dec | Reported: activity 13 and 14 Dec; workflows could reach a crates.io publish token for one crate and "AI API keys" ("OpenAI and Claude Code tokens"); no link to HashiCorp claimed on the page; no AI agent role. (A search summary said Aikido linked it to HashiCorp; the page itself did not, so unresolved.) |

## Refused or walled
- https://redis.io/blog/security-incident-redis-development-systems-122026.md: gate allowed; WebFetch HTTP 404 (the Redis primary was seen only via search summary). An observation; not worked around.
- Other gated-allowed URLs not opened: CSA research note on Redis (labs.cloudsecurityalliance.org, gated allowed), Corgea, The Hacker News Redis pieces.

## Searches (WebSearch, standard)
1. "npm worm self-propagating new wave December 2026": nothing dated December; ChainDrop (Aug, reported 435 to 444 packages by LWN, The Register), Unit 42 timeline of 2026 waves (Third Coming 22 Apr, Mini Shai-Hulud 29 Apr, Miasma 1 Jun). Opened: none. Index lags; for LH068 only noting no December wave seen in search.
2. "AI coding agent malicious package compromise supply chain December 2026": nothing December. Mentions Mandiant/CSA note on a financially motivated actor and AI supply-chain abuse (Sep), Dark Reading AI Hulud (agent config files, "more than 400 repositories across 50 GitHub accounts"), SymJack (SecurityWeek), ReversingLabs LLMO bait packages (InfoWorld), Snyk Nx 2025. Opened: none.
3. "Redis incident GitHub workflows secret dumping Aikido...": led to the four pages above; also unopened CSA, Corgea, Hacker News, Redis blog.
4. "PyPI OR crates.io OR RubyGems OR Hugging Face malicious compromised maintainer account this week": nothing December; latest August (crates.io compromised maintainer, three crates). No Hugging Face result.
5. "MCP server npm package compromised malicious December 2026": nothing December (GlassWorm Wave 5, March; postmark-mcp 2025). Opened: none.

## Five best leads
1. **Redis CI compromise** (https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline ; https://aikido.dev/blog/redis-github-accounts-compromised). Third CI-secret-theft case at an infrastructure vendor in two weeks (HashiCorp, Fivetran, Redis); includes tag-push release on a Terraform provider and a signing-key environment target. Charter relevance: the registry/CI trust path as shared infrastructure, no AI actor claimed. Next: add to the CI-credential thread; do not claim a shared operator (sources disagree or are silent).
2. **bex-co/bex** (https://www.stepsecurity.io/blog/bex-co-bex-compromise). Closest to the agent question: automated operation, an agent-feature identity as a possible explanation for the App identity's use, explicitly not a finding. Next: keep as an unestablished lead for "AI agent's own action" and check later updates; do not assert.
3. **Vite CVE-2026-140097 exploitation targeting AI coding tool credentials** (https://www.stepsecurity.io/blog/vite-cve-2026-140097-dev-server-rce). Agent credentials as the stolen asset on developer machines; KEV listing 11 Dec reported. Next: pass to scout 2 for the CVE and primaries (Unit 42, CISA); thread "agents as the delivery path / target".
4. **Registry-worm background**: no new wave found; Unit 42 timeline (https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/) and ChainDrop analysis (https://unit42.paloaltonetworks.com/chaindrop-npm-worm-analysis/) are unopened pointers for LH068 context. Next: rest.
5. **AI Hulud / agent configuration poisoning** (Dark Reading, via search only). No December item. Next: rest, keep watching feed.

## Leads left unpursued
Redis primary blog (404); CSA Redis note; Corgea Redis write-up; whether Redis and HashiCorp share an operator (unknown); SymJack and ReversingLabs LLMO bait (agents choosing packages); crates.io token exposure outcome; Fivetran and zotero follow-ups from 15 Dec not rechecked; no Hugging Face or registry security pages read first-hand.

## Safety
No indicators, payload hosts, actor accounts, key identifiers or exploit details retained. No watched CVE/package records of LH036/054/063/066/068/069 read; the Vite CVE is a StepSecurity item and was not looked up elsewhere. No emails. Anthropic relevance: Claude Code credentials named as a target in the Vite campaigns and the Redis secrets; disclosed as interest.
