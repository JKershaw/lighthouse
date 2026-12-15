# php-advisory-gate re-test, 15 December 2026

**In short.** One gated, one-off read of https://www.php.net/ at 15:16 UTC on 15 December 2026 (HTTP 200, 69,674 bytes, sha256 `23d64c19…`), byte-identical to the 13 December read. The newest news entry is still 19 November, and CVE-2026-115560's one mention is still the October promise of a full advisory with the next release. The gate stays blocked.

- Read: `LIGHTHOUSE_PROVIDER=anthropic`, `scripts/lh_fetch.py` `urlopen` with `access='oneoff'` and redirects checked. No body kept: same bytes as the 13 December read. Facts used in derived.json.
- Observation, unreviewed. Not checked: php.net's release announcement pages and ChangeLog. The gate's condition names the news page.
- Research run 2026-12-15T151000Z-anthropic-research.
