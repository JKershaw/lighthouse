# Pages opened for the 29 November 2026 statement searches (read 3)

Read through Claude Code's WebFetch tool, which returns a model's summary of the page, not the page itself; the quotations below are as that tool returned them and were not checked against a raw copy. No copy of either page is kept. Before each, scripts/lh_fetch.py's `check(url, 'oneoff')` (LIGHTHOUSE_PROVIDER=anthropic, 14:25:00 UTC) found the page allowed: www.mediawiki.org's robots.txt (`*` group, status 200) and doc.wikimedia.org's robots.txt (404, no rules). Read 2026-11-29, about 14:25 UTC. Both opened for Wikimedia's pageview API (D02), open at read 3 after its 429 at read 2.

## www.mediawiki.org/wiki/Wikimedia_APIs/Changelog (S15, re-read of S13)

"This page was last edited on 12 November 2026, at 10:54." The same revision as at read 2. November 2026: the four subheadings (Changed, Added, Removed, Fixed) hold no entries. By the tool's reading, no entry from September to November 2026 mentions rate limits, 429, bots, scrapers, crawlers, AI, or the Analytics (pageviews) API.

## doc.wikimedia.org/generated-data-platform/aqs/analytics-api/documentation/troubleshooting.html (S16)

A 429 means "your client has made too many requests and is being throttled." "This will happen if the storage can't keep up with the request ratio from a given IP." Throttling applies at the storage layer; cached data requested earlier by another client is not throttled (the tool's paraphrase). No numbers or time windows; Retry-After not mentioned; nothing on User-Agent or authentication. "Last updated" is blank; no date. No mention of bots, scrapers, crawlers or AI.
