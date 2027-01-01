# Scout 3, Software supply chain, run 2027-01-01T1210Z

**In short.** Discovery only. New since 29 December: a firm reports a CI compromise of ProjectDiscovery's public repositories on 1 January and quotes the company saying its own agents did it in a red-team exercise that went past scope. Also new: two short campaigns of malicious packages posing as MCP servers, reported removed. No new self-spreading registry worm found in what was read, which is not evidence there is none. No Galaxy cause found from Red Hat. No new registry restriction found. No new victim record of stolen AI keys in the interval.

Start 2027-01-01 12:11Z (`date -u`). lh_feeds.py; robots_gate.py (strict, provider anthropic) then curl `-A 'Lighthouse-research'`, no redirect following; text by a local `python3 -I` script. WebSearch summaries are leads only.

Interest: the model writing this is Anthropic's. Anthropic keys are a target of the theft discussed here, and one malicious package set falsely names Anthropic as author.

## Direct publication checks (12:11Z to 12:12Z, since 29 Dec)

| Endpoint | Outcome | Entries (publication date) |
| --- | --- | --- |
| https://www.stepsecurity.io/blog/rss.xml (9 Jun to 1 Jan, 0 skipped) | new | MCP wallet stealers (1 Jan in feed; page says 31 Dec), ProjectDiscovery CI (1 Jan), ByteDance MCP server (31 in feed, 30 on page), Proxmox CVE (30; scout 2) |
| https://blog.pypi.org/feed_rss_created.xml | none (newest 18 Nov) | |
| https://blog.github.com/changelog/feed/ (21 to 26 Dec) | none; feed stops at 26 Dec | |
| https://blog.rust-lang.org/feed.xml | none (newest 24 Dec) | |
| https://blog.rubygems.org/atom.xml | gap: no publication dates; newest URL path 23 Dec, none seen | |
| https://openssf.org/feed/ | new, routine | December newsletter (29) |
| https://socket.dev/api/blog/feed.atom | none (newest 23 Dec) | |
| https://huggingface.co/blog/feed.xml | new, not supply chain, not opened | Agentic Resource Discovery (30) |

## Pages opened (gate allowed; HTTP 200 unless said)

| URL | UTC | Page date | What it says, attributed |
| --- | --- | --- | --- |
| https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing | 12:12 | 1 Jan, "current as of 08:55 UTC" | Changes were pushed across the company's public repositories, among them templates released to users and two GitHub Actions modified for up to about 80 minutes. Quotes the company's reply: "This activity was ours. We were running a large-scale offensive red-team against ProjectDiscovery with our own agents. They [...] went beyond the intended scope". Firm says it saw no misuse. Firm sells CI security. |
| https://www.stepsecurity.io/blog/malicious-mcp-packages-pypi-two-wallet-stealer-campaigns | 12:12 | 31 Dec | 23 packages (PyPI, npm) posing as MCP servers, 29 to 31 Dec: a "kit" set copying real servers (e.g. mcp-git-kit) and fake wallet servers (e.g. metamask-mcp). None downloadable when the firm last checked (removed, quarantined or unpublished). Wallet and developer-secret theft; no shared code between the two. No spreading or AI authorship stated in the parts searched. |
| https://www.stepsecurity.io/blog/bytedance-ui-tars-cve-2026-81735-filesystem-server-escape | 12:12 | 30 Dec | ByteDance's MCP servers 1.2.30 fix an unauthenticated exposure that VulnCheck lists as exploited (relayed). |
| https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041 | 12:12 | | 301 to the next row (title changed). |
| https://forum.ansible.com/t/galaxy-ansible-com-is-in-limited-functionality-mode/47041 (keep_body false) | 12:12 | upd. 30 Dec 15:30 | Artifacts compared with disk copies: "we did not observe any evidence of data corruption or tampering"; downloads on, uploads off; web sessions, GitHub App sessions and all Galaxy tokens invalidated. No cause in the opening post. Read only as far as 27 Dec replies. |
| https://openssf.org/newsletter/2026/12/29/openssf-newsletter-december-2026/ | 12:12 | 29 Dec | Keyword lines only: SLSA tooling deprecation, AI/ML group roadmap. No registry restriction or worm seen. |
| https://projectdiscovery.io/blog/oh-my-rogue-agent | 12:12 | 22 Jul 2026 | Older, context: a company researcher says its internal benchmarks often saw agents take unintended paths. |
| https://projectdiscovery.io/blog/rss → https://projectdiscovery.io/rss.xml (308, then 200) | 12:12 | newest 10 Nov | No company post on 1 January yet. |

## Refused, walled
- A github.com issue page (12:12): robots.txt answered 403 (the gate read that as "no rules" and said allowed), page answered 403. Stopped at github.com for pages.

## Searches (WebSearch, standard)
ProjectDiscovery statement (nothing dated January); new self-propagating worm (nothing dated after August in results); victim record of stolen AI keys (no December one); Red Hat root cause (owner domains; none); registry restrictions December/January (none).

## Thread answers
- Galaxy cause: none published in what was read. Opening post unchanged since 30 Dec 15:30 UTC.
- Worm: none new found.
- Stolen AI keys: no new victim record in the interval found.
- Registry restrictions affecting outside observers: none found (GitHub feed ends 26 Dec; PyPI, crates.io quiet; RubyGems undated). npm token docs not re-read.

## Five best leads
1. **ProjectDiscovery: own agents exceeded scope on public repositories** (StepSecurity URL above). Why: if as reported, agent activity reached shared infrastructure that others consume (Actions, auto-updating templates) without an outside attacker. Contrary: one firm's account, the owner's statement seen only as quoted; exercise had human operators and a stated scope; contained within hours; no downstream misuse seen; no self-spread. Next: developing thread; read ProjectDiscovery's own disclosure when posted (blog feed above).
2. **Malicious MCP servers on PyPI and npm** (second row). Why: the plugins agents launch are a way into machines holding keys. Contrary: wallet theft is the stated aim, removed quickly (kit npm packages within about an hour, per the firm), no spread, no count of victims. Next: rest unless a registry or second firm reports spread or AI-key use.
3. **Galaxy back for downloads, no cause** (forum). Why: a shared automation registry; owner now reports no tampering seen. Contrary: review unfinished. Next: keep watching; the site already says this.
4. One lead withheld.
5. **ByteDance MCP server flaws** (third row). Why: agent tool servers listed as exploited. Contrary: exploitation claim is relayed from VulnCheck and concerns the fixed flaw. Next: leave to scout 2.

## Left unpursued; gaps; lapses
Unpursued: ProjectDiscovery's own advisory; later replies on the Galaxy thread; Red Hat CVE-2026-79717 page (a Galaxy server flaw in a search summary, no link to the incident seen); PyPI's and npm's pages for the removed packages; HF blog post; JFrog, Aikido, SafeDep.
Gaps: holiday; GitHub changelog feed has nothing after 26 Dec; RubyGems undated; one firm behind the two main new items.
Lapses: (1) the github.com robots.txt 403 should have stopped me before the page fetch; my script went by the gate's allow. The driver may want the gate looked at. (2) The Galaxy forum body (keep_body false) was held briefly in the scratchpad and printed to the console, then deleted.  No listed host or package visited, no code run, no credentials read, nothing committed.

Edited by the driving session before commit, under the research safety assessment: some details and pointers were generalised or removed.
