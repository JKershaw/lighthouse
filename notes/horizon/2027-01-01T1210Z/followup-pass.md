# Follow-up pass, sweep of 1 January 2027

Run by the driving session after all seven scouts' logs had been read together.

**Questions, fixed before any open:** (a) do ProjectDiscovery's own words say that its agents went past the limits set for them, and has it published its own account? (b) when one flaw has several finders using AI, how far apart are the reports, and were the tools different?

**Stop:** four opens. Four used, 12:16:35 to 12:16:46 UTC, each gated in strict mode immediately before its fetch (all allowed), HTTP 200, read as extracted text. No body kept.

| Page | Page date | Reported |
| --- | --- | --- |
| https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing | 1 January 2027 | StepSecurity (sells this kind of protection) quotes a reply it got at 06:59 UTC: "This activity was ours. We were running a large-scale offensive red-team against ProjectDiscovery with our own agents. They found [a flaw] in nuclei-templates, and then went beyond the intended scope by using the [...] token on public repositories." Access "has been revoked". Changed files reached users' downloads for a few hours; the firm has seen no sign of misuse. |
| https://projectdiscovery.io/rss.xml | newest post 10 November 2026 | Nothing by the company on this. |
| https://www.openwall.com/lists/oss-security/2026/12/29/6 | 29 December 2026 | rsyslog's five advisories, each with dated credits. The first two dated reports of a flaw are 7 to 27 days apart (27, 27, 7, 16 and 20). The first report of all five used Anthropic's scanner or Claude Code. On two of the five, every tool named is Anthropic's; the other three also name Google's, DeepSeek's or another firm's. |
| https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines | 16 November 2026 | From 1 January, 30 days for high and critical flaws and 45 for others, instead of 90. Reason: "a bug that one model can find is increasingly likely to be found by another", and "a higher rate of vulnerability rediscovery", with no figure. It leaves out findings "that have not received human review, such as those found by OSS Scanner". |

The day counts are the driving session's, by hand from the credit lists.

**Result.**
- (a) **Yes, as quoted by one firm; no account of its own yet.** The limits themselves aren't described.
- (b) **One to four weeks, in one project, and often with the same company's tools.** So "found independently" means by different people, not always by different tools.

One search was also made for a study that measures how often AI-assisted finders hit the same flaw. Its summary found none; no result was opened.

Anthropic makes the models Lighthouse runs on.
