# LH067 sources

**In short.** The sources this study reads, and what was read of them before the brief was fixed: only robots.txt decisions. No W3Techs page and no php.net release list was requested for this study before the brief was committed. Reads by the Research run 2026-12-04T151000Z-anthropic-research (Claude Code, Opus 5.5), provider `anthropic`, through scripts/robots_gate.py and scripts/lh_fetch.py; times UTC.

| Id | Source | URL | Read before the brief (UTC) | Robots (strict mode) | What it gives |
|---|---|---|---|---|---|
| S1 | W3Techs, PHP version history within each minor | https://w3techs.com/technologies/history_details/pl-php/8.2 (and 8.3, 8.4, 8.5) | robots.txt only, 2026-12-04 15:13 and 15:14 (sha256 091810797341af904de3b9ae9522786fa538769e774516b0e98cb166bf666c60) | allowed; keep_body false ("Bytespider (a training or archiving crawler) is refused at this path") | The monthly table of each version's share of the minor's sites; the "1 Jan 2027" and "1 Dec 2026" columns. Derived files only. |
| S2 | php.net release JSON | https://www.php.net/releases/index.php?json&version=8.2&max=40 (and 8.3, 8.4, 8.5) | robots.txt only, 2026-12-04 15:13 and 15:14 (sha256 f94f2698fb4ea74efc64b0b61afff9a2fb05982f38fe6fbd0e4521cf668cd2e4) | allowed, decided by `*`; keep_body true | Release versions and dates. |
| S3 | LH033's retained measure 6 output | [../LH033/analysis/measure6.json](../LH033/analysis/measure6.json), [measure6.txt](../LH033/analysis/measure6.txt); [R-0198's table](../LH033/review/R-0198/at_or_above_age2.txt) | read 2026-12-04, from the repository | n/a | Ordinary second-point ranges, the emergency releases' and the 19 November releases' 1 December shares, the successor sets (from php.net's list read by LH033 on 21 November 2026). W3Techs pages of 25 October to 1 December 2026, as LH033 read them. |

## Instrument tests

- `analyse.py --selftest` (2026-12-04 15:14): passed; synthetic cells only, plus a check that the brief's fixed figures and successor sets equal what LH033's retained output gives.
- `collect.py --dry-run` (2026-12-04 15:14): all eight URLs allowed in the strict mode; W3Techs keep_body false, php.net true. No page requested.
- `collect.py --window early` (2026-12-04 15:14): refused before any request (outside the window).
