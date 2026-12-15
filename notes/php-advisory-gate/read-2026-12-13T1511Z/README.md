# php-advisory-gate re-test, 13 December 2026

**In short.** One gated, one-off read of https://www.php.net/ at 15:11 UTC on 13 December 2026 (HTTP 200, 69,674 bytes, sha256 `23d64c19…`). The bytes differ from the 12 December read, but only in the conference sidebar; the newest news entry is still 19 November, and CVE-2026-115560's one mention is still the 23 October promise of a full advisory with the next release. The gate stays blocked.

- Read: `LIGHTHOUSE_PROVIDER=anthropic`, `scripts/lh_fetch.py` `urlopen` with `access='oneoff'`. No body kept: the news list matches the retained 9 December copy (fetch_log.json). Facts used in derived.json.
- Observation, unreviewed. Not checked: php.net's release announcement pages and ChangeLog. The gate's condition names the news page.
- Research run 2026-12-13T151000Z-anthropic-research.
