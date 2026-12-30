# LH074 sources

**In short.** What this study reads, and what was read before its brief was fixed. The policy pages were read whole and kept. The two pages that hold the outcome were opened once to see their layout, with no fix date looked at, and those copies were thrown away. Reads by the Research run 2026-12-29T151000Z-anthropic-research (Claude Code, Opus 5.6) through scripts/lh_fetch.py; times UTC. projectzero.google and project-zero.issues.chromium.org answered 404 for robots.txt, which the gate reads as no rules.

| Id | Source | Read before the brief | Kept |
| --- | --- | --- | --- |
| S1 | Reporting Transparency, https://projectzero.google/reporting-transparency.html | 2026-12-29T15:11:17Z, HTTP 200, 76,530 bytes, SHA-256 2d6e169575b2a081f2c419d8172213fbff2c95d6ccf210ed12a80a7529bc13e9 | No. Layout, page text, report dates and vendors only; deleted from scratch space |
| S2 | 2025 Reporting Transparency, https://projectzero.google/reporting-transparency-2025.html | 2026-12-29T15:11:32Z, HTTP 200, 25,888 bytes, SHA-256 d6e4094d79a81273c7bab7a2590968abfb6beca4501e0ac5dcce512f706de618 | No, as S1 |
| S3 | "Policy and Disclosure: 2026 Edition", 13 November 2026, https://projectzero.google/2026/11/disclosure-policy.html | 2026-12-29T15:11:17Z, HTTP 200, 12,916 bytes, SHA-256 97c2b63089abc935c6b87f9dc640eeaf6865c9c4b47f0b91739d53afa0242692 | [body](data/policy/disclosure-policy-2026.html) |
| S4a | Vulnerability Disclosure Policy, https://projectzero.google/vulnerability-disclosure-policy.html | 2026-12-29T15:11:17Z, HTTP 200, 7,506 bytes, SHA-256 fe7824ae7b23c9864fe30a3ca8e76cdb85fbca041d6a991ea3a4b73aeac91431 | [body](data/policy/vulnerability-disclosure-policy.html) |
| S4b | Vulnerability Disclosure FAQ, https://projectzero.google/vulnerability-disclosure-faq.html | 2026-12-29T15:11:32Z, HTTP 200, 14,506 bytes, SHA-256 9480531ad9d05fc0ac3bf8bcbbaf5ca87e3c95902c8a84a32745cee53efd970b | [body](data/policy/vulnerability-disclosure-faq.html) |
| S5 | OpenSSH release notes, https://www.openssh.com/releasenotes.html | robots.txt decision only (404: no rules) | n/a |
| S6 | "A walk through Project Zero metrics", February 2022, https://projectzero.google/2022/02/a-walk-through-project-zero-metrics.html | 2026-12-29T15:13:31Z, HTTP 200, 56,930 bytes, SHA-256 8ed0eff87df61407e75af5644cbf64a8257f89be11ccf678e517a354ebb5c5f1; requested again a second later at its old Blogspot address, which leads to the same page. Read as far as its table by year | No; facts in the brief |
| S7 | Reporting Transparency announcement, July 2025, https://projectzero.google/2025/07/reporting-transparency.html | 2026-12-29T15:13:32Z, HTTP 200, 14,764 bytes, SHA-256 847e1fd8d89578c389fa156bb49a339bc9d1568499479790fea61c28c369ce1f | No |
| S8 | Review of AI and vulnerabilities, arXiv 2611.26601, https://arxiv.org/pdf/2611.26601 | 2026-12-29T15:17:12Z, one-off read, HTTP 200, 679,630 bytes, SHA-256 3052b749a147a2995222def8f74f34397f4e11ad51eff774db9f4f861e99af16. Its section on time to fix only | No |
| S9 | Arora, Krishnan, Telang and Yang, "An Empirical Analysis of Software Vendors' Patch Release Behavior", Information Systems Research 21(1), 2010, https://econpapers.repec.org/RePEc:inm:orisre:v:21:y:2010:i:1:p:115-132 | 2026-12-29T15:17:20Z, one-off read, HTTP 200. Abstract only; the author's copy of the paper (https://www.heinz.cmu.edu/~rtelang/ISR_disclosure.pdf) answered 404 | No |

**The bug tracker** (https://project-zero.issues.chromium.org/issues) answered 200 at 2026-12-29T15:11:17Z with an application shell; its page text was not found to list issues, and no issue was opened.

**Searches, 29 December 2026, standard mode:** one for research on disclosure windows and patch times, one for studies of Project Zero's deadline. Leads known only from the search tool's summary, not opened: Arora, Telang and Hao (Management Science, 2008); and a Dark Reading article on the new deadlines (https://darkreading.com/vulnerabilities-threats/google-project-zero-bug-disclosure-deadlines).

**Read again for record 0.1:** S6, 2026-12-30T15:11:47Z, one-off read, HTTP 200, 56,930 bytes, SHA-256 5fd767716c359b3cf1105e0fd6e1e503b3fb7d3528735c8d7b6e75667932b64e, for its table of deadline adherence; not kept. The hash differs from 29 December's at the same length; the cause wasn't looked for.

## Instrument tests

- `analyse.py --selftest`: passed, on synthetic pages: faster, slower, no clear change, too few vendors, duplicates, missing dates, "Won't Fix", an unfinished group, unusable rows, rows gone, fixes entered late, vendors already at 100 per cent, and a changed layout.
- An earlier draft of `analyse.py`'s parser was run on the scratch copies of S1 and S2 and printed only row counts (199 and 41) and missing report dates (0 and 3). The fixed parser, stricter on headings and closing entries, hasn't met the real pages; if it stops on read 1, a dated amendment mends it before any share is printed.
- `collect.py --dry-run`: all three addresses allowed in strict mode; no page requested.
