# Scout 3, Software supply chain, run 2026-12-25T1210Z

**In short.** Discovery only. The sharpest new item against the thread is Julia's own advisory (16 December, missed last sweep): it says secrets were taken by what "appears to be an AI-assisted" actor whose apparent goal was AI inference on stolen cloud keys, and that the calls failed. New in the interval: a PyPI hijack of AdalFlow (24 December) and a CI compromise at Adoptium (24 December), neither with an owner's account found. No project post-mortem for pymilvus was found. Nothing read shows an agent doing registry self-spread; no new self-spreading registry worm was met in what was read.

Start 2026-12-25 12:11Z, end about 12:16Z (`date -u`). Tools: lh_feeds.py, robots_gate.py (strict, provider anthropic) then curl with `-A 'Lighthouse-research'`, text extracted with `python3 -I`, WebSearch (summaries used as leads only). Quotations are from page text; no WebFetch used.

Interest: Lighthouse runs on Anthropic's models (OpenAI and Google compete). Claude Code is a named credential target in pymilvus; Julia says a Claude model did its primary investigation; the agent study tests Claude models.

## Direct publication checks (read 12:12Z, interval since 22 Dec)

| Endpoint | Outcome | Relevant entries (publication date) |
| --- | --- | --- |
| https://www.stepsecurity.io/blog/rss.xml (feed 2 Jun to 25 Dec, 0 skipped) | new (4) | AdalFlow https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack (25th in feed); Adoptium https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin (24th); skills https://www.stepsecurity.io/blog/fake-ai-agent-skills-topped-skills-sh-and-dropped-a-windows-infostealer (22nd); pymilvus (22nd, seen) |
| https://blog.pypi.org/feed_rss_created.xml | none (newest 18 Nov) | |
| https://blog.github.com/changelog/feed/ (reaches only 18 Dec) | new, no npm or Actions rule change | secret-scanning detectors, 22 and 23 Dec |
| https://blog.github.com/feed/ | new, none supply-chain | |
| https://blog.rust-lang.org/feed.xml | new, none on crates.io | |
| https://blog.rubygems.org/atom.xml | gap: no publication dates (20 undated) | only releases 4.1.3, 4.1.4, 4.0.26 by "updated" date |
| https://openssf.org/feed/ | none (newest 15 Dec) | |
| https://socket.dev/api/blog/feed.atom (oldest 14 Dec) | new (4) | pymilvus (22nd, seen); pyxcp https://socket.dev/blog/pyxcp-compromise ; agents study https://socket.dev/blog/ai-agents-exploit-vulnerabilities ; browser extensions (all 23rd except pymilvus) |
| https://huggingface.co/blog/feed.xml | none (newest 21 Dec) | |
| https://www.eset.com/blog/en/rss/feed/ (extra; welivesecurity feed resolves here) | new | AI skills post (21st) |

## Pages opened (gate allowed; status 200; keep_body true unless said)

| URL | UTC | Page date | Attributed claim |
| --- | --- | --- | --- |
| AdalFlow post (above) | 12:12 | 24 Dec, upd. 25 | Nine versions 1.1.5 to 1.1.13 in under two hours, uploaded straight to PyPI, absent from the repository; AI and cloud keys targeted; PyPI removed them about 00:00 on 25 Dec; "How the attacker obtained publishing access is not known." |
| Adoptium post (above) | 12:12 | 24 Dec | Two project bot accounts printed release secrets into public logs; a release-listing signing key used; commit messages claim a pentest, and "We found no public confirmation from Adoptium". No AI actor stated. |
| https://safedep.io/blog/adoptium-ci-secrets | 12:14 | 24 Dec | "Both accounts appear to be compromised." Same public logs, so one source family. |
| https://adoptium.net/news/ | 12:14 | to 16 Dec | No statement seen. |
| https://discourse.julialang.org/t/security-advisory-no-user-action-required-wide-scale-compromise-of-ci-secrets/143871 | 12:13 | 16 Dec | "compromised by what appears to be an AI-assisted malicious threat actor"; "154-205 attempted API calls for each AWS key"; "The apparent goal ... to perform AI inference using AWS bedrock"; the calls failed bar ones about the key itself. Scripts match "a previous, unsuccessful, AI-assisted campaign". |
| https://safedep.io/blog/julia-sciml-ci-compromise | 12:13 | 17 Dec | Branch naming and a workflow name resemble earlier ARTEX-linked and HashiCorp attacks; "the evidence fits ARTEX but does not prove it" (said of Redis too). |
| https://research.jfrog.com/post/the-agent-that-robbed-itself-an-ai-driven-hugging-face-malware-campaign-leaks-its-own-operator/ | 12:12 | 24 Nov (not new, not in our logs) | Malicious Hugging Face models made and tested from within an ARTEX agent task ("high confidence"), leaking the operator's own model key; "cannot show is how much of the work the LLM chose on its own". |
| https://research.jfrog.com/post/hf-commit-history-exposed-an-attackers-ai-infrastructure-testing-lab/ | 12:12 | 23 Dec | Two accounts, 20 Dec, dozens of probe model repositories against a model-ingestion service; who controls them not established. No agent claim found by term search. |
| https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/ (changed) | 12:13 | 21 Dec, updated | Title says "8,000+"; body "About 10,000": 3,778 listings on 33 free sites plus 6,247 in 488 repositories (helper file read in 4,628); "about 101 million installs" that "look artificial". Update: Vercel delisted the site-hosted ones; repositories gone. |
| StepSecurity skills post (above) | 12:13 | 22 Dec | Retrieved 3,777 of 3,778 from 32 sites; says published research puts the total "at about 9,100"; Vercel says audited copies were often not flagged. |
| https://www.eset.com/blog/en/business-topics/prevention-and-awareness/malicious-ai-skills-agent-security-risks/ | 12:13 | 21 Dec | "approximately 900,000 AI skills from popular repositories ... 25,000 suspicious ... more than 3,000 clearly malicious". No repositories named, no period, method or de-duplication; no primary research page linked that I found. A product-facing post. |
| https://www.eset.com/blog/en/business-topics/prevention-and-awareness/ai-supply-chain-security-risks/ | 12:14 | 4 Nov, mod. 30 Nov | Already gives the same figures, so they predate 21 December. |
| https://www.endorlabs.com/learn/pymilvus-3-0-6-a-credential-stealer-reached-pypi-through-the-projects-own-merge-bot-and-release-workflow | 12:13 | not checked | A working credential for the project's merge bot (rated "Moderate"); release environment had no approval; maintainers added a required reviewer at 08:49Z, 85 minutes after upload. Reporter issue #4037 cited. |
| https://snyk.io/blog/pymilvus-pypi-compromise-credential-stealer/ | 12:13 | not checked | Direct pushes to master with no review; "How its credentials were obtained has not been disclosed." No PyPI token to steal. (A search summary attributed a long-lived token to Snyk; that was another incident.) |
| https://redis.io/blog/security-incident-redis-development-systems-122026/ (owner) | 12:13 | 16 Dec, upd. 22 | Entry on 13 Dec through a test-results service, then a compromised access key to stored credentials, then GitHub Actions on 14 Dec. No software modified. 22 Dec: "We continue to see attempts to use credentials exposed in the incident". No AI attribution seen. |
| https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-17-2026/78844 (owner) | 12:13 | 7 Dec, upd. 17 | Signing keys: no evidence of compromise; releases verified; customer tokens "used within the scope of their existing permissions". No initial access or AI statement seen in the parts read. |
| https://trust.fivetran.com/ (owner) | 12:14 | posted 9, upd. 14 Dec | Accounts ran unauthorised code in test workflows 8 to 9 Dec; the release-signing key was among exposed credentials, now revoked; "still investigating how the accounts were accessed". **Changed:** last sweep recorded no vendor statement. |
| https://docs.npmjs.com/about-access-tokens/ (after a gated 301) | 12:14 | undated | Still "will be removed in January 2027", against the 14 Dec changelog's 28 February 2027. |
| https://socket.dev/blog/ai-agents-exploit-vulnerabilities (keep_body false) | 12:12 | 23 Dec | Reports the VerticalExploit paper: seven agent configurations exploited flaws on 20% to 64% of tasks built so they could not be done otherwise. Already seen (8 Dec sweep, proposals.md). |
| https://socket.dev/blog/pyxcp-compromise (keep_body false) | 12:12 | 23 Dec | 9 Dec compromise (seen 15 Dec): earlier CI secret harvesting; releases carried valid attestations. |
| https://www.air.security/blog-posts/ai-hulud | 12:13 | 10 Dec | Primary, new to this scout: 345 repositories in a 44-minute burst on 7 Dec; planted agent configuration files; an operator's campaign, not an agent's choice. |
| Indexes or skims at research.jfrog.com (index, two posts), aikido.dev/blog, safedep.io/blog, discuss.hashicorp.com/c/security/52, redis.io/blog/, blog.github.com/changelog/?label=npm | 12:12 to 12:14 | | Nothing retained. |

## Refused, walled or empty
- https://github.com/milvus-io/pymilvus/issues: gate allowed, 403 (the session has no GitHub access to that repository). Not retried or routed around.
- https://status.fivetran.com/incidents/0cbqslqx3j6r: 200, script-only page, no text.
- https://discourse.julialang.org/c/community/security/66: 301, not followed. Two guessed URLs returned 404 (a HashiCorp topic slug, a SafeDep slug); both then found through index pages.

## Searches (WebSearch)
pymilvus post-mortem and milvus.io advisory: no project statement (CSA, CSO Online, Corgea not opened). Redis/HashiCorp/Fivetran post-mortems (extended): led to SafeDep Julia; ScyllaDB and Phoenix items not opened. Agent doing the spreading (extended): none in results. Fivetran and Adoptium statements: nothing on Adoptium.

## Thread answers
- (a) Three units that cannot be compared. ESET: skills scanned across unnamed repositories, 3,000+ judged malicious (about 0.3%, derived), method not given. JFrog: listings of one campaign on one directory, about 10,000 (its own title says 8,000+), one loader. StepSecurity: 3,777 files actually retrieved. Overlap unknown.
- (b) No project post-mortem found. Route as reported in the table.
- (c) Owners: Redis gives an entry path; Fivetran and HashiCorp do not say how accounts were first accessed.
- (d) Closest: Julia and the ARTEX case (leads 1, 2). Contrary: AI Hulud, skills and PyPI cases read as operator or token driven.
- (e) No new dated rule in the feeds. npm date conflict (January on docs, 28 February on changelog) persists. crates.io 1 February 2027: nothing newer.

## Five best leads
1. **Julia: stolen cloud keys tried for AI inference** (new; advisory URL above). Victim's own log evidence of the step where stolen access would pay for more AI work. Contrary: "appears"; basis is script similarity; calls failed; one incident. Next: LH055 lead log and P-0065.
2. **ARTEX agent publishing its own malicious models** (JFrog, 24 Nov; new to us). Agent-run work placing artefacts on a shared hub. Contrary: operator's share unknown; one vendor's reading of leaked data; no victim count. Next: LH055 lead log (a text search of studies/ and notes/artex found no mention).
3. **Skill-directory counts** (changed). Agents as delivery path, ranking gamed. Contrary: installs look artificial; no victim count; quickly delisted. Next: keep in the thread, quoting units; no proposal.
4. **AdalFlow PyPI hijack** (new). A second AI-developer library in three days, AI keys targeted. Contrary: no spreading or AI actor; access unknown; one source. Next: watch for a maintainer account.
5. **Adoptium CI compromise** (new). Widely used Java builds, signing and repository credentials. Contrary: unconfirmed pentest claim in commits; no owner statement; no AI element. Next: re-read next sweep.

## Left unpursued; gaps; conduct
Unpursued: AdalFlow, Adoptium and Milvus issue threads; Upwind's and Aikido's pymilvus reports; the VerticalExploit paper (scout 5). Gaps: RubyGems (undated feed); no Hugging Face security-notice feed.

Conduct: each fetch had its own gate immediately before it (helper script, sequential). Two guessed URLs (above). The two keep_body-false bodies were held in the scratchpad briefly and deleted; nothing kept in the repository but this log. No emails, actor account names, indicators or payload detail recorded; no listed host visited; no code run, no credentials read, no study outcome looked up. Indicators from opened pages appeared on the console while searching; none retained.
