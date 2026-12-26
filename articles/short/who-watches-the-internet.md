published: 2026-11-07
revised:
- 2026-12-26: Version 1.3 adds a later-evidence notice on certificate logs in 2016 and on one instrument that said it would do less.
- 2026-12-24: Version 1.2 corrects the summary, which said no instrument saw the whole of its layer; what we can say is that none was shown to.
- 2026-12-23: Version 1.1 corrects the count of instruments that draw on another, from 11 to at least 14 of the 48.
summary: We read the public pages of 48 instruments that watch the internet itself and publish at least some data free, in November 2026. Every one of ten layers had at least one, by what we found, but we found none shown to see the whole of its layer, and at least 14 of the 48 draw on another.
status: released

# Who watches the internet?

> **Later evidence, 26 December 2026.** Two things bear on this map; its counts stand. A 2016 paper, which we couldn't open in November, found the public certificate logs lacked 9.5 per cent of the valid certificates its authors had gathered, from the logs and elsewhere. Logging was mostly voluntary then, and how many the logs miss now, if any, we still don't know. And Open Source Insights, Google's map of what software depends on, said it would stop working out the full web of dependencies for versions published from 14 December on four package registries. It'll still list what each version asks for directly.

> **Correction, 24 December 2026.** The full piece's title and both summaries said that none of the 48 instruments saw the whole of its layer. We hadn't shown that. We read what instruments say about themselves, and 17 of them, by our reading, don't say on the pages we read what they miss. What we can say is that we found none shown to see the whole of its layer. The difference matters most for certificates: the public logs' page states no limit, and Cloudflare's glossary, which we had kept, says the companies that issue certificates are required to log all of them. The logs' own page describes something looser: some browsers, such as Chrome and Safari, help enforce logging. How many the logs miss, if any, we don't know. The figures stand.

> **Correction, 23 December 2026.** We said that 11 of the 48 instruments draw on another one in the list. It is at least 14. We had missed three: ClickPy, which shows downloads of Python packages, loads them from the Python Package Index's public download table; the public list of numbered flaws (CVE) carries data from the US cybersecurity agency's catalogue of exploited ones; and Open Source Insights, which maps what software depends on, takes in advisories from OSV, a database of flaws in open-source software. We already held evidence for all three. The rest of the account stands.

If you wanted to know whether something was going wrong with the internet itself, whose records could you read without paying? In November 2026 we read the public pages of every instrument we could find, sorted across ten layers from cables to traffic, and kept 48.

By what we found, every layer has at least one. The gaps sit inside the layers: some come from where an instrument stands, some from what it counts, and some from who may read it. The two big public routing archives listen from inside about 1.3 per cent of some 74,000 networks, by a 2024 preprint's count. The one instrument we read that claims to cover the IPv6 address space broadly says in its own paper that it doesn't scan it comprehensively. Traffic is seen one network, link or sensor fleet at a time, or in aggregate. The data behind one daily set of exploit-prediction scores "cannot be released", its makers say. And at least 14 of the 48 draw on another of them, so there are fewer separate vantage points than instruments.

The main limit: we read documentation, not data. This is a first sketch from what the instruments say about themselves, not a census, and it measures nothing of the internet itself.

[The full piece](../who-watches-the-internet.md)
