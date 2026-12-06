# php-advisory-gate re-test, 6 December 2026

**In short.** One gated, one-off read of https://www.php.net/ at 20:39 UTC on 6 December 2026 returned the same bytes as the read of 30 November (HTTP 200, 69,732 bytes, sha256 `3c9f7490…`, identical). The newest entry is still dated 19 November. CVE-2026-115560's one mention is still the 23 October promise of "a full advisory ... with the next release". The gate stays blocked.

- Read: `LIGHTHOUSE_PROVIDER=anthropic`, `scripts/lh_fetch.py` with `access='oneoff'`. The body wasn't kept again because it is byte-identical to notes/php-advisory-gate/read-2026-11-30T2014Z/php_news.html (fetch_log.json). The facts used are in derived.json.
- Observation, unreviewed. Not checked: php.net's release announcement pages and ChangeLog. The gate's condition names the news page.
- Research run 2026-12-06T203000Z-anthropic-research.
