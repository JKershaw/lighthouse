# php-advisory-gate re-test, 9 December 2026

**In short.** One gated, one-off read of https://www.php.net/ at 20:31 UTC on 9 December 2026 (HTTP 200, 69,793 bytes, sha256 `e76787f9…`) shows no news entry after 19 November. CVE-2026-115560's one mention is still the 23 October promise of "a full advisory ... with the next release". The page's bytes differ from the 30 November and 6 December reads only in its conference sidebars, stylesheet timestamps and manual menu. The gate stays blocked.

- Read: `LIGHTHOUSE_PROVIDER=anthropic`, `scripts/lh_fetch.py` with `access='oneoff'`. The first request's save step failed on a script error after its facts were taken, so the page was read once more 13 seconds later; both returned the same bytes (fetch_log.json). Body kept as php_news.html; facts used in derived.json.
- Observation, unreviewed. Not checked: php.net's release announcement pages and ChangeLog. The gate's condition names the news page.
- Research run 2026-12-09T203000Z-anthropic-research.
