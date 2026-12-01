# Scout 3, Software supply chain, run 2026-12-01T1211Z

**In short.** Discovery only; everything below is reported by the pages named. The StepSecurity feed gave one new entry (WFX Phantom, an update dated 30 November to a campaign first reported on 12 November, with figures that differ between analyses). Newly reached sources: Hugging Face is reported to host five malicious GGUF model repositories found by a scan of 26 and 27 November (not seen in earlier sweeps), RustSec lists crates removed for malicious code on 10 and 11 November, and GitHub's changelog still says the `pull_request_target` block starts 2 December. No refusals, no urgent items, nothing withheld.

Start 2026-12-01 12:13Z, end about 12:16Z by `date -u` (the container clock). Tools: `lh_feeds.py`, `robots_gate.py` (strict, provider anthropic) before every fetch, WebFetch (summariser relay, so all quotations came through a summariser), WebSearch. Nothing saved but this log.

## Direct publication checks

| Endpoint | UTC read | Interval | Result | Entries (publication date) |
| --- | --- | --- | --- | --- |
| https://www.stepsecurity.io/blog/rss.xml | 12:13Z | 2026-11-27 to 2026-12-01 | new entries | WFX Phantom update (1 Dec 2026, 08:33 GMT) https://www.stepsecurity.io/blog/wfx-phantom-the-github-actions-secret-stealer ; PolinRider (27 Nov 2026), already seen in the 27 November sweep |

## Pages opened

| # | URL | UTC | Gate | Status | Page's own date | Reported by the page | New? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | https://www.stepsecurity.io/blog/wfx-phantom-the-github-actions-secret-stealer | 12:14Z | allowed, keep body | fetched | first post 12 Nov, update 30 Nov (feed 1 Dec) | Compromised GitHub accounts and tokens used to push a secret stealer through Actions, then "the attacker reverts the commit and deletes the workflow run, usually within a minute"; roughly 4,800 accounts, payload ran in at least 1,806 repositories, more than 63,000 probe pull requests as of 12 Nov; a few npm, Packagist and Go versions carried it; "has not confirmed whether the campaign has ended"; figures conflict between analyses; no AI agent as attacker, though AI provider and coding-agent keys are targeted. | campaign seen 13 and 20 Nov; the 30 Nov update and these figures new |
| 2 | https://socket.dev/blog | 12:14Z | allowed, keep no body | fetched, no dates shown | undated listing | Newest titles include "Microsoft's agent-framework PyPI package Compromised with Credential Stealer", "13 Malicious NuGet Packages Target .NET Developers With Fake Job Assessments", "Socket Releases Free Patches for 100% of Critical CVEs in RubyGems", "Introducing Function-Level Reachability for Rust". | mostly seen; the RubyGems patches post new |
| 3 | https://github.blog/changelog/ | 12:14Z | allowed | fetched | 3 to 30 Nov entries | "npm batch approval releases for staged packages" (30 Nov); "pull_request_target blocked by default December 2" (2 Nov); "Secret scanning on demand for developers and agents" (17 Nov); "Security advisory permissions are now generally available" (20 Nov). | batch approval new |
| 4 | https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/ | 12:15Z | allowed | fetched | 2 Nov 2026 | Enforcement "starts December 2, 2026", a delay from 2 November; brownouts 9 and 16 November, 16:00 to 18:00 UTC; public repositories only; no further postponement mentioned. As of 1 Dec the block had not yet taken effect, so nothing to record on whether it did. | seen |
| 5 | https://github.blog/changelog/2026-11-30-npm-batch-approval-releases-for-staged-packages/ | 12:15Z | allowed | fetched | 30 Nov 2026 | Staged publishing plans let a maintainer release many packages "bound to the exact set of packages and versions shown at the time of approval" under one 2FA approval; presented as a step toward mandatory staged publishing for monorepo publishers using bypass-2FA tokens. | new |
| 6 | https://rustsec.org/advisories/ | 12:15Z | allowed (robots 404) | fetched, first 100,000 characters of 307,049 | 1 Dec 2026 | Malicious-code entries: 10 Nov nine crates removed (RUSTSEC-2026-0464 to 0472), 11 Nov RUSTSEC-2026-0483, 7 Sep two, 20 Aug eight; no malicious entry after 11 Nov in the part read. | new source |
| 7 | https://blog.rubygems.org/ | 12:14Z | allowed | fetched, titles only | 25 Nov latest | 19 Nov "Gemstash 2.9.0 security release, and the end of Gemstash"; 15 Oct "rubygems.org now shows security warnings for gems"; no 2026 title naming malware or takeover. | partly seen |
| 8 | https://openssf.org/blog/ | 12:14Z | allowed | fetched | 24 Nov latest | 17 Nov "Making Attestations Comprehensible for PyPI Users"; 9 Nov "The AI Security Gap Hiding in Routine Maintenance" (AI tools "adding external dependencies faster than teams can review them"); no attack report. | new source, low value |
| 9 | https://blog.pypi.org/ | 12:15Z | allowed | fetched | 18 Nov latest | "Stricter checks for uploaded distributions on PyPI" (18 Nov, parser differentials); nothing newer than 18 Nov. | seen |
| 10 | https://huggingface.co/blog | 12:15Z | allowed | fetched | 30 Nov latest | Product and research posts; no title on malware or provenance. | new source, nothing relevant |
| 11 | https://explainx.ai/blog/gguf-malware-hugging-face-chat-template-gguf-radar-november-2026 | 12:15Z | allowed | fetched | 27 Nov 2026 | Secondary: five malicious GGUF repos among 3,273,389 scanned, 2,428 downloads, "not necessarily unique people". | new |
| 12 | https://malspark.com/blog/malicious-gguf-models-hugging-face/ | 12:15Z | allowed | fetched | about 27 Nov 2026 | Primary: two Hub accounts; scan of all public model repositories on 26 Nov found five still online on 27 Nov, 2,428 downloads (1,502 the day before); one campaign aimed at users of AI coding agents with shell access, the other at people chatting with local models; found by static scan "without running the models"; Hugging Face's response not stated. | new |

Not fetched: blog.crates.io (gate: robots.txt unreachable, not fetched; observation of a wall, not got around); socket.dev/blog/claude-code-extension-compromise and the Ruby gem post (gate allowed but keep no body; read only via search summaries, and both already seen in earlier sweeps).

## Searches run

1. "Cursor removes malicious Claude Code 2.1.313 extension marketplace": not opened beyond results (Cursor, Socket, Register, CSO); already seen in earlier sweeps (29 Oct event).
2. "Hugging Face malicious models OR datasets OR spaces supply chain November 2026": opened none of the results directly except explainx.ai; led to Malspark. Not opened: scworld, ibl.ai, winzheng, nexgismo, runtimewire, wpnews. A search summary also mentioned a "ModelShield" report of a scanner VM compromise and disabled repositories on 28 Nov, from one secondary outlet only; unverified, not opened.
3. "npm malware compromised packages December 2026 OR 30 November 2026 worm": only older ChainDrop (August) results; nothing newer found.
4. "malicious Ruby gem Shai-Hulud descendant ... Socket": strutil-core 1.0.1, already seen in sweeps of 10, 17 and 18 November.
5. "PyPI OR npm malicious package AI coding agent MCP server credential stealer 28 to 30 Nov": nothing dated after 19 Nov; agent-framework already seen.

## Five best leads

1. **Malicious GGUF model repositories on Hugging Face (https://malspark.com/blog/malicious-gguf-models-hugging-face/, about 27 Nov).** Reported: chat-template content in model files steering AI coding agents or chat users into running commands; five repositories, 2,428 downloads, all still online on 27 Nov. Here an AI agent is the thing being steered, a new supply chain whose reach is a download counter. Touches the software-updates investigation's count-of-fetches method (LH040, LH049, LH053 style) and the ai-cost-and-spread page; no existing proposal found for Hugging Face. Time-sensitive: repositories may be removed and the download counter (1,502 to 2,428 in a day) is a daily history lost if nobody reads it, window days.
2. **WFX Phantom update of 30 Nov (https://www.stepsecurity.io/blog/wfx-phantom-the-github-actions-secret-stealer).** Reported: about 4,800 accounts, many probe pull requests, self-cleaning commits, targets AI provider keys; not confirmed ended; analyses disagree on counts. Charter: a build-credential theft spreading through shared infrastructure by people-run automation. Touches LH051 (GH Archive coverage of probe pull requests), PolinRider (L-0213), P-0012. Not time-critical beyond GitHub's own data.
3. **`pull_request_target` default block from 2 December (https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/).** Reported: enforcement starts 2 Dec after a delay from 2 Nov, brownouts on 9 and 16 Nov, no further postponement mentioned as of 1 Dec. A platform closing a door worms used; touches P-0012. Time-sensitive: before and after reads of 2 Dec, window 1 to 3 Dec.
4. **RustSec malicious-crate entries (https://rustsec.org/advisories/).** Reported: nine crates removed on 10 Nov, one on 11 Nov, earlier batches in August and September; a structured, dated list of registry takedowns not previously read, usable as a Rust-ecosystem counterpart to the npm and PyPI counts. Touches the software-updates investigation as an instrument candidate; no proposal. Not time-sensitive (list persists).
5. **npm batch approval for staged releases (https://github.blog/changelog/2026-11-30-npm-batch-approval-releases-for-staged-packages/, 30 Nov).** Reported: one 2FA approval bound to an exact package and version set, framed as a step toward mandatory staged publishing for tokens that bypass 2FA. Charter: a registry control aimed at the stolen-token path worms use; context for LH049 and LH053. Not time-sensitive.

## Gaps

crates.io's own blog (robots.txt unreachable under the gate), npm's own security notices beyond GitHub's changelog, Socket's tracker pages and posts (gate: keep no body; read only by listing), OpenSSF read at list level, RubyGems posts opened by title only, RustSec read to the first third of the page, Hugging Face's own security or abuse pages (not found), the ModelShield claim unverified. No new reports on bee-js, WPPConnect, LiteLLM or the agent-framework releases found.

## Withheld under research safety

None.
