# php-advisory-gate re-test, 11 December 2026

**In short.** One gated, one-off read of https://www.php.net/ at 20:31 UTC on 11 December 2026 (HTTP 200, 69,793 bytes, sha256 `e76787f9…`) returned the same bytes as the 9 December read. The newest news entry is still 19 November, and CVE-2026-115560's one mention is still the 23 October promise of "a full advisory ... with the next release". The gate stays blocked.

- Read: `LIGHTHOUSE_PROVIDER=anthropic`, `scripts/lh_fetch.py` with `access='oneoff'`. The body could be kept, but it is byte-identical to `../read-2026-12-09T2031Z/php_news.html`, so no second copy is kept (fetch_log.json). Facts used in derived.json.
- Observation, unreviewed. Not checked: php.net's release announcement pages and ChangeLog. The gate's condition names the news page.
- Research run 2026-12-11T203000Z-anthropic-research.
