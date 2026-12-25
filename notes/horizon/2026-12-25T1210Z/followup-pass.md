# Follow-up pass, sweep of 25 December 2026

Run by the driving session after all seven scouts had handed back, having read their reports together.

**Questions, fixed before any open:** (a) do the new accounts of what it costs to run an agent, and of agents that earn, say who paid and in units that can be set side by side? (b) had the anacron versions reported as backdoored reached a stable Debian release?

**Stop:** four opens. Four used, 12:20:10 to 12:20:13 UTC, each gated in strict mode immediately before its fetch (all allowed), HTTP 200, no redirect, read as page text. No body kept in the repository.

| URL | Page date | Reported |
| --- | --- | --- |
| https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/ | 23 December 2026 (URL) | One CyberStrikeAI installation, from the tool's own usage statistics: "more than 17,000 model calls" in "just under five days, for an estimated inference cost of about $30", nearly 1.6 billion tokens. A term search for paid, stolen key, API key and relay found nothing on who paid. |
| https://arxiv.org/abs/2606.31046 | v1, 30 June 2026 | OpenLife (abstract only): six agents "for about twelve weeks and counting" with "a budget-based metabolism" and "a first self-earned external income". The abstract gives no amount for either. |
| https://arxiv.org/abs/2612.38765 | v1, 23 December 2026 | Abstract only: an agent that "paid for its own operation", with "eleven or twelve days of operating balance left", sold a story for "about forty cents". The platform that charges it also posted the bounty. |
| https://tracker.debian.org/pkg/anacron | read 25 December | Debian lists 2.3-43 in stable, 2.3-36 in oldstable, and 2.3-53.1 in testing and unstable. |

**Result.**
- (a) **No.** Cost is given without a payer (Microsoft), income without a cost (the two papers' abstracts), and Amazon's November account says stolen keys paid, resting on agents' records whose outcomes it can't verify. No account opened gives both sides for one agent. Drawn up as P-0082.
- (b) **Not by the tracker's list.** The versions scout 2 logged as affected, 2.3-46 to 2.3-53, are later than the one in stable, and testing and unstable already carry a later version (whether that version is clean wasn't read). This is a derived reading of two pages; past releases and derivatives other than Ubuntu were not checked. Drawn up as P-0084.
