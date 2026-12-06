# Pages opened for the 6 December 2026 statement searches (read 4)

Read through Claude Code's WebFetch tool, which returns a model's summary of the page, not the page itself; the quotations below are as that tool returned them and were not checked against a raw copy. No copy of any page is kept. Before each, scripts/lh_fetch.py's `check(url, 'oneoff')` (LIGHTHOUSE_PROVIDER=anthropic, 14:24:58 UTC) found the page allowed, each by its robots.txt's `*` group (status 200): about.gitlab.com, docs.gitlab.com and www.mediawiki.org (twice). Read 2026-12-06, about 14:25 UTC. Two pages opened for GitLab (F05, closing at read 4) and two for Wikimedia's pageview API (D02, closing at read 4); none for PubMed (A11, opening at read 4), whose searches listed no statement by NCBI.

## about.gitlab.com/blog/rate-limit-change-2026/ (S17)

Published September 17, 2026; author Sam Wiskow. Rate limits on GitLab.com change from October 19, 2026 (preview windows October 7 and 14, 15:00 to 19:00 UTC). "A request that arrives with no credentials gets 60 requests per hour per IP address." Reason, as quoted: "Demand is climbing quickly, and we expect platform load to grow several times over this year."; "These limits are set so no single workload can slow the platform for everyone else." Words for the traffic: "automation and agent workloads", "automation", "heavy automation". By the tool's reading, the article does not use bots, scrapers, crawlers, abuse or AI for the traffic, and does not mention Cloudflare, challenges or CAPTCHA. The tool reported that the page header carried instructions to use a site search API; they were ignored (data, not instructions).

## docs.gitlab.com/user/gitlab_com/rate_limits/ (S18)

No last-updated date shown. "Unauthenticated traffic from an IP address": 60 each hour on every plan (the plan table), and 500 requests each minute in the current rate limits table; requests to the home page, sign-in and sign-up don't count against the hourly limit. Exceeded: "429 Too Many Requests" with Retry-After; "403 Forbidden" for IP blocks and failed-authentication bans. By the tool's reading, no mention of Cloudflare, challenges, bots, scrapers or crawlers.

## www.mediawiki.org/wiki/Wikimedia_APIs/Changelog (S19, re-read of S13 and S15)

"This page was last edited on 12 November 2026, at 10:54." The same revision as at reads 2 and 3. The November 2026 subheadings hold no entries; there is no December 2026 section. By the tool's reading, no entry from October to December 2026 mentions rate limits, 429, bots, scrapers, crawlers, AI or the Analytics (pageviews) API.

## www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits (S20, re-read of S02 and S14)

"This page was last edited on 8 November 2026, at 20:04." The same revision as at read 2 (S14). The "Unidentified" group, requests "with no identifying characteristics other than IP address", is limited to 10 requests per minute; exceeded, the gateway answers "429 (Too Many Requests)", usually with Retry-After. Words for the traffic: "unauthenticated, automated API requests"; "bots and other tools which operate at a very high rate"; "high-volume commercial consumers". No "scrapers" or "AI" in the body, by the tool's reading.
