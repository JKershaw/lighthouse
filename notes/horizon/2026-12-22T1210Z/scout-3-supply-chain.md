# Scout 3, Software supply chain, run 2026-12-22T1210Z

**In short.** Discovery only; page claims relayed through a WebFetch summariser, quotations as returned. No new self-spreading registry wave since 18 December found (feeds and searches; absence means nothing). Nothing opened claims an AI agent's own action spread a compromise. New: the official pymilvus package on PyPI was reported hijacked today (22 Dec, 07:24Z) through its own release workflow; a one-account pull-request run against CI in 11 projects (18 to 19 Dec), with planted instructions for an AI code reviewer and an "AI assistance" attribution from pace and tailoring; JFrog reports on an agent-skill directory flood (21 Dec) and a Hugging Face model aimed at tool-using agents (15 Dec); npm's end of direct publishing with bypass-2FA tokens, 28 February 2027.

Start 2026-12-22 12:12Z, end about 12:15Z (`date -u`). Tools: lh_feeds.py, robots_gate.py (strict, provider anthropic), WebSearch, WebFetch. No body saved, no code run, no keys read, no OSV or npm registry query.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Relevant entries |
| --- | --- | --- | --- | --- |
| https://www.stepsecurity.io/blog/rss.xml | 12:12:09Z | since 18 Dec (feed 22 May to 22 Dec, 0 undated, 0 skipped) | new (3) | pymilvus (22 Dec); PR/CI attack (20 Dec); Redis (18 Dec, seen last time) |
| https://blog.pypi.org/feed_rss_created.xml | 12:12:10Z | since 18 Dec | none (newest 18 Nov) | |
| https://github.blog/security/feed/ (resolves to blog.github.com/feed/) | 12:12:10Z | since 18 Dec | new, none supply-chain | |
| https://github.blog/changelog/feed/ | 12:12:10Z | since 18 Dec (feed reaches only to 18 Dec) | new | GitHub Apps workload federation (18 Dec) |
| https://blog.rust-lang.org/feed.xml | 12:12:10Z | since 18 Dec | new | crates.io API changes (18 Dec) |
| https://blog.rubygems.org/atom.xml | 12:12:11Z | since 18 Dec | gap: no publication dates (20 undated) | only "4.1.3 Released" (updated 22 Dec) in interval |
| https://openssf.org/feed/ | 12:12:11Z | since 18 Dec | none (newest 15 Dec) | |
| https://socket.dev/api/blog/feed.atom | 12:12:12Z | since 18 Dec (feed oldest 10 Dec) | new | pymilvus (22 Dec) |
| https://huggingface.co/blog/feed.xml | 12:12:12Z | since 18 Dec | new, no security notice | |

## Pages opened

| URL | Gate | Status | Page date | Reported |
| --- | --- | --- | --- | --- |
| https://www.stepsecurity.io/blog/pymilvus-compromised-pypi-3-0-6-credential-stealer (12:12Z) | allowed, keep_body true | read | 22 Dec | TestPyPI build 07:06, release 07:24, removed from PyPI between 07:50 and 07:59. Trial PR, then direct push by the project's automation account; trusted publishing, so "An account that can create a release can therefore ship to PyPI without holding any PyPI secret." Targets include AI coding tool credentials; "as shipped, it never sends data" (two bugs; summariser's wording). No self-propagation described; no AI actor; how the account was taken unknown. |
| https://socket.dev/blog/pymilvus-compromise (12:12Z) | allowed, keep_body false | read | 22 Dec | Upload 07:24:24Z; detected about 3.5 min later by Socket's scanner; "Socket has not confirmed any successful credential exfiltration associated with this release." |
| https://research.jfrog.com/post/pymilvus-pypi-compromise/ (12:13Z) | allowed, keep_body true | read | 22 Dec | "This attack did not need a typosquat or a stolen PyPI token." No propagation, no worm-family link stated. |
| StepSecurity 20 Dec entry in the feed above (slug holds the account name, so not repeated here; `https://www.stepsecurity.io/blog/<account>-pull-request-ci-attack`) (12:12Z) | allowed, keep_body true | read | 20 Dec | One account, 20 PRs to 11 repositories, 18 and 19 Dec; code ran in secret-holding CI jobs in two projects (gemini-cli, genesis-world); seven preview builds failed in a way the authors infer fits execution; instructions planted for one project's AI code reviewer, execution unknown. "The pace and the way each attack is tailored to its target suggest the attacker was using AI assistance." Exfiltrated content unknown; account deleted; more targets possible. |
| https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/ (12:13Z) | allowed, keep_body true | read | 21 Dec, updated 22 Dec | Campaign on the skills.sh agent-skill directory: 3,778 skills on free sites plus 6,247 in 488 repositories (JFrog: counts are a floor); about 101 million installs shown, which JFrog says look artificial; each skill tells the agent to run an install script (Windows stealer); no victim count; no self-propagation; directory removed many after report; some scanners had rated confirmed ones "Safe". |
| https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/ (12:13Z) | allowed, keep_body true | read | 15 Dec | Hugging Face model whose template targets tool-using agents; "2,226 downloads" at check; several preconditions; no agent observed executing it in the wild (JFrog's sandbox only); no Hugging Face response or current status stated. Not in the 18 Dec log. |
| https://research.jfrog.com/post/ (index, 12:13Z) | allowed, keep_body true | read | to 22 Dec | Five posts 15 to 22 Dec; also a PyPI scanner-evasion post (16 Dec) and a Node.js V8 CVE (17 Dec), not opened. |
| https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline (12:12Z) | allowed, keep_body true | read | updated 18 Dec | Redis: attacker "didn't modify, replace or publish any Redis software"; no key misuse found; signing keys replaced 16 Dec; backup data of 26 entry-level databases retrieved; initial access to the test-results service unknown; no attribution, no AI agent. |
| https://www.stepsecurity.io/blog/bex-co-bex-compromise (12:13Z) | allowed, keep_body true | read | 15 Dec | No update since: "Nothing recovered identifies who or what was driving it." |
| https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline (12:13Z) | allowed, keep_body true | read | as of 10 Dec | No later update; no vendor statement found by StepSecurity; key rotation unconfirmed. |
| https://thehackernews.com/2026/12/ai-agents-at-fortune-500-firms-download.html (12:12Z) | allowed, keep_body true | read | 17 Dec | Bloom Security published harmless placeholders under unregistered names that agent skills reference; "Over 200,000 downloads" in 48 h, agents at several enterprises among them; how agent initiation was established is not explained. A download count of the researchers' own placeholders, not of any watched package. |
| https://blog.rust-lang.org/2026/12/18/crates-io-api-crate-versions/ (12:12Z) | allowed, keep_body true | read | 18 Dec | From 1 Feb 2027 the crate endpoint stops returning versions by default and the versions endpoint is paginated; unpaginated clients "will silently miss versions". Download fields said unchanged. Instrument note for any crates.io collector. |
| https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/ (12:12Z) | allowed, keep_body true | read | 18 Dec | Public preview: workflows exchange OIDC tokens for short-lived app tokens. |
| https://blog.github.com/changelog/?label=npm (12:13Z) | allowed, keep_body true | first 100,000 of 263,159 characters | to 21 Dec | Index; the label filter did not narrow it. |
| https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/ (12:14Z) | allowed, keep_body true | read | 14 Dec | "npm is targeting February 28, 2027, to end direct publishing with granular access tokens" that bypass 2FA, expiring them then. |
| https://docs.npmjs.com/about-access-tokens (12:12Z) | allowed (robots.txt 404) | read | undated | Still says January 2027; differs from the 14 Dec changelog. |
| https://github.blog/changelog/label/npm/ | allowed | 301 to blog.github.com (re-gated above) | | |

## Refused under the strict rule (not opened)
- https://thecybersecguru.com/advisory/skills-sh-malware-leaderboardcoup/
- https://darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents
- https://bleepingcomputer.com/news/security/redis-suffers-security-breach-exposing-customer-database-backups
- https://techcrunch.com/2026/12/15/a-new-kind-of-cyberattack-is-targeting-coding-agents/

## Gated allowed, not opened
https://cybersecuritynews.com/openai-agent-swarm/ (the May RubyGems campaign, already in earlier logs); https://securityonline.info/ai-hulud-malware-ai-agent-poisoning/ (keep_body false; mid-December); https://www.stepsecurity.io/blog; https://securelist.com/; https://socket.dev/blog/bex-supply-chain-attack (a guessed slug, not fetched).

## Searches (WebSearch)
1. "npm OR PyPI worm self-propagating new wave December 19-22 2026" (extended): nothing dated 19 to 22 Dec. Opened: none.
2. "AI agent itself published malicious package ..." (extended): Bloom (opened), LeaderboardCoup (opened at JFrog), AI Hulud, arXiv items not opened (scout 5's: arxiv.org/pdf/2612.11607, 2611.31110).
3. "Redis OR HashiCorp OR Fivetran ... December 21": nothing newer than 17 to 18 Dec.
4. Registry policy: npm tokens (followed to the changelog).
5. Hugging Face, December: leads only, not opened: Kaspersky 16 Dec on malicious model files (securelist.com home gated, post not located); poisoned GGUF models (Nov to Dec); Pluto Security cryptomining repositories.
6. "AI Hulud" update: coverage to mid-December only; no newer scale figure or containment found; AIR's own post not located.
7. JFrog skills.sh; npm token date; pymilvus / agent PRs; RubyGems/crates.io takedowns 20 Dec (none found; a 3 Dec report of a malicious gem, not opened); HashiCorp root cause (none found; newest 8 to 10 Dec, not opened).

## Five best leads
1. Agent-skill directory flood (JFrog, 21 Dec): a registry whose consumers are agents told to execute on install, with ranking gamed at scale. No self-spread. Next: developing thread "agents as delivery path".
2. PR/CI run against 11 projects (StepSecurity, 20 Dec): text aimed at an AI reviewer; a stated but weak basis (pace, tailoring) for AI attribution, a case for "method for AI-driven claims".
3. pymilvus hijack (22 Dec): trusted publishing does not protect when the release account is taken; AI tool credentials targeted; broken exfiltration.
4. Hugging Face agent-only model (JFrog, 15 Dec): payload conditional on an agent with tools; no in-the-wild execution observed. P-0060's neighbour.
5. npm bypass-2FA direct publishing ends 28 Feb 2027: falls inside LH068's window (to 31 March 2027), so waves before and after face different publishing rules. Next: note in LH068's record, by amendment only if its brief calls for it.

## Left unpursued
RubyGems interval (undated feed); Kaspersky post; AI Hulud primary; bex Socket page; the JFrog PyPI scanner-evasion post; GitHub's platform-limits entry of 1 Dec (not read); LeaderboardCoup's earlier linked campaign. Vite CVE-2026-140097 follow-up not checked (handed to scout 2 last time).

## Safety notes
No indicators, hosts, attacker account names, contract identifiers or recipes recorded; one StepSecurity URL redacted for that reason (the driver can re-gate it from the feed). No package, repository or listed host visited. No outcome of a running study looked up or met; pymilvus appears by name in LH014's frame files (local filename match only, not read). No emails. Interest: Lighthouse runs on Anthropic models; Claude Code is named among targets in the pymilvus, AI Hulud and related reports.
