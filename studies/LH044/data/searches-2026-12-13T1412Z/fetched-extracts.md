# Pages opened for the 13 December 2026 statement searches (read 5)

Read through Claude Code's WebFetch tool, which returns a model's summary of the page, not the page itself; the quotations below are as that tool returned them and were not checked against a raw copy. No copy of any page is kept. Before each, scripts/lh_fetch.py's `check(url, 'oneoff')` (LIGHTHOUSE_PROVIDER=anthropic, 14:25:08 UTC) found the page allowed, each by its robots.txt's `*` group: docs.gitlab.com and www.mediawiki.org. Read 2026-12-13, about 14:25 UTC. One page opened for GitLab (F05, opening at read 5) and one for Wikimedia's pageview API (D02, opening at read 5), both re-reads of pages coded at read 4; none for api.stackexchange.com (D10) or www.msjonline.org (P40), closings at read 5, whose searches listed no statement by the operator.

## docs.gitlab.com/user/gitlab_com/rate_limits/ (re-read of S18)

No last-updated date shown. Unauthenticated traffic from an IP address: 60 requests each hour ("Rate limits by plan") and 500 each minute ("Current rate limits" table); exceeded, `429 Too Many Requests`. By the tool's reading, no mention of Cloudflare, challenges, CAPTCHA, bots, scrapers or crawlers; the only AI terms are a footer link ("Use of generative AI") and a GitLab Duo limit (`aiAction`). The same figures as at read 4.

## www.mediawiki.org/wiki/Wikimedia_APIs/Changelog (re-read of S13, S15 and S19)

"This page was last edited on 12 November 2026, at 10:55." (Read 4's fetch reported 10:54 for the same date; whether that is another revision or the tool's misreading was not checked.) The November 2026 subheadings hold no entries; there is no December 2026 section. By the tool's reading, no entry from October to December 2026 mentions rate limits, 429, bots, scrapers, crawlers, AI or the Analytics (pageviews) API.
