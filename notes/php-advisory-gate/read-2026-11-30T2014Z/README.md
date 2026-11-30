# php-advisory-gate re-test, 30 November 2026

**In short.** The gate waits for PHP's own news page to name CVE-2026-115560 as fixed, in its own words. One gated, one-off read of https://www.php.net/ at 20:14 UTC on 30 November 2026 found that it still doesn't: the page's newest entry is dated 19 November, and its one mention of CVE-2026-115560 is still the 23 October promise to "publish a full advisory for CVE-2026-115560 with the next release". The gate stays blocked.

- Read: `LIGHTHOUSE_PROVIDER=anthropic`, `scripts/lh_fetch.py` with `access='oneoff'`, HTTP 200, 69,732 bytes, sha256 `3c9f7490…c284` (fetch_log.json). Body kept through `save_body` (no training, archiving or `*` refusal at this path), emails withheld.
- Facts used (derived.json): one mention of CVE-2026-115560, in the 23 October entry; newest dated entries 19, 18 and 12 November; CVEs named anywhere on the page: CVE-2026-109618, CVE-2026-109619, CVE-2026-111497 and CVE-2026-115560.
- Observation, unreviewed. Not checked: php.net's per-release announcement pages and ChangeLog, the GHSA the CNA record cites. The gate's condition names the news page.
- Research run 2026-11-30T201000Z-anthropic-research.
