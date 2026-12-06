# Week-4 capture: HTTP Archive context read and statement searches (6 December 2026)

Collection only, for the formal week-4 checkpoint (schedule row LH044-checkpoint-w04, Research's). Queue row LH044-checkpoint-w04-capture, run 2026-12-06T141000Z-anthropic-watch, by a research subagent in Claude Code (Claude Opus 5.5), under the [brief](../../brief.md) (measures 6 and 7(b), amendment 5's robots.txt rule, the keeper's no-copy rule of 21 November 2026). The weekly panel was not widened and no panel host was requested. Nothing here is analysed.

## HTTP Archive (measure 6)

`LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH044/scripts/collect.py --httparchive 2026-12-06T1430Z`, run once at 14:30:21 to 14:30:23 UTC, kept in [../httparchive-2026-12-06T1430Z/](../httparchive-2026-12-06T1430Z/) in the baseline's layout. robots.txt at cdn.httparchive.org answered 200 (`User-agent: *`, `Allow: /`, the same bytes as at the baseline). The adoption request for the brief's eleven technologies answered 200, 35,201 bytes of JSON (baseline: 34,163). Its monthly dates run from 2024-01-01 to 2026-10-01 (34 months; the baseline's ended 2026-09-01). No retry.

## Statement searches (measure 7(b))

The 15 services walled at read 4 ([checkpoint](../../checkpoints/2026-12-06.md)): 12 named, F05, D02, F11, D13, R02, A08, A09, A15, A16, O07, F13, D09; 3 drawn, P04, P34, P31.

- **F05 (gitlab.com) and D02 (wikimedia.org): reused, not repeated.** Their two searches each, and the two pages each, were done for read 4's changes at about 14:24 to 14:25 UTC today and are kept in [../searches-2026-12-06T1413Z/](../searches-2026-12-06T1413Z/) (S17 to S20). That fills the brief's bound for both, so the formal checkpoint reuses them.
- **The other 13: 24 searches**, two per service, with the HathiTrust hosts A08 and A09 (one operator) sharing one pair, counted against each. All with Claude Code's WebSearch tool (standard), between 14:30:38 and 14:31:40 UTC. Every query, the results listed and what was and was not opened are in [searches.csv](searches.csv). The search tool's own prose summaries are not cited; a result is a lead, not a source.
- **Pages opened: five**, each through `scripts/lh_fetch.py` (`access='oneoff'`, `LIGHTHOUSE_PROVIDER=anthropic`, gate checked 14:31:40 UTC and again at the fetch), between 14:32:08 and 14:32:15 UTC, logged in [readlog.csv](readlog.csv) (sha256 of the bytes received). Bodies went only through `save_body`.
  - centre.humdata.org, two HDX posts for O07 (robots.txt 404, no rules): kept as 0001.b and 0002.b. Coded S21 and S22.
  - mail.kde.org, a KDE sysadmin's 2022 kde-devel post for F13 (robots.txt 404): kept as 0005.b. Coded S23.
  - stackoverflow.blog, Stack Overflow's pay-per-crawl post for D09: robots.txt refuses GPTBot at that path, so under the keeper's rule of 21 November **no copy is kept**; headers (0004.h), hash and size are, with the facts and short quotations in [0004.derived.json](0004.derived.json). Coded S24. The local copy used for coding was deleted after coding.
  - lists.debian.org, a debian-www message for D13 that the search tool said the wiki admins signed (not verified): its request was redirected to lists.debian.org's own proof-of-work page, "I Challenge Thee", whose visible text is "AI scrapers break the web, to use this page you'll need JavaScript enabled." (14:32:11 UTC, 0003.b/0003.h). The challenge wasn't answered or retried, so the message wasn't read and nothing is coded. This is an observation of one request to a host outside the panel, not a panel reading.
- **Not opened because of a wall.** hathitrust.org's acceptable-use page and its Data API retirement post (both HathiTrust's own) weren't requested. hathitrust.org's robots.txt answered 403 to the gate, which reads that as no rules, and the panel sees a Cloudflare challenge on HathiTrust's robots.txt. A wall isn't gone around.
- **None found** (not the same as none made) for F11 (Salsa), R02 (npm), A15 (Europeana), A16 (bioRxiv), P04, P34 and P31. None was read for A08, A09 or D13, for the reasons above.
- statements/coded.csv gains S21 to S24.

## Gaps and edits after receipt

- Searches were in English, apart from one Indonesian query for P34. P31's operator is Russian-language and was searched in English only. Meta Stack Exchange and Debian's mailing lists weren't searched directly.
- 0003.h: the challenge cookie's value is replaced with a placeholder (a session value is never kept). 0005.b: the poster's address, written with " at ", is replaced with the email placeholder by hand, since the script matches only the usual form. readlog hashes are of the bytes as received, before these edits. `scripts/redact_emails.py` was run on both new directories.
- No search or fetch was retried. Nobody was contacted. No exposed host was visited.

## Model disclosure

Lighthouse runs on Anthropic models. Anthropic's crawler and agent tokens (ClaudeBot, Claude-User and others) are among those measure 4 counts and amendment 5 obeys. The panel's proxied requests, and these fetches through the same egress proxy, leave from an address block registered to Anthropic, PBC. S21 names Anthropic's Claude among the models whose crawlers it says drove traffic growth (the operator's attribution, as reported). A wall or a challenge to this container, lists.debian.org's included, can't be told apart from one set for everyone.
- Driver's correction, 6 December 2026: the readlog's statement column was relabelled to match coded.csv (row 3, D13, not coded; row 5, KDE, S23); no hash or other field changed.
