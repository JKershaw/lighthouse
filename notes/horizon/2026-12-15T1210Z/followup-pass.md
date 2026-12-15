# Bounded follow-up pass, horizon sweep of 15 December 2026

Run by the driving session (Claude Code, Claude Opus 5.5) on scout 1's report, before scouts 2 and 7 had handed back, so it was not formed after reading all reports together.

**Question, fixed before the reads:** for Microsoft's posts of 14 and 11 December, (1) does Microsoft itself name the affected vendor and product (so that scout 1's pairing with Field Effect's named post is not a re-identification of an anonymised party)? (2) does either post report stolen AI or LLM credentials being taken, or stolen access used to run AI models (LH055's reopening condition)? (3) what dates and what evidence for agentic direction, with what caveats? **Stop:** four page opens, no Microsoft page other than these two, no indicator, domain, hash or code returned or retained.

Both URLs gated at 12:14 UTC 15 December (`scripts/robots_gate.py`, strict default): allowed (`*`, no rule; robots.txt sha256 5ed20f34…b560). Read through WebFetch at 12:15 UTC, so quotations are as its summariser returned them. Two opens used.

## Microsoft, 14 December 2026

https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/

- **Naming (reported by Microsoft):** the post itself names the vendor ("German industrial engine manufacturer DEUTZ AG") and the product ("the updater for SerDia", its engine-diagnostic software). The hosting service behind the update channel is not named ("the hosting service for the company's update channel"); no affected customer organisation is named ("endpoints across hundreds of organizations"). So Field Effect's post of 4 December, which also names the vendor, is a second vendor's account of an event Microsoft names, not a re-identification. Lighthouse makes no claim of its own that any named system is compromised; these are Microsoft's and Field Effect's reports.
- **Dates (reported by Microsoft):** "Starting December 2, 2026 19:00 UTC" the updater began installing beacons; "widespread distribution starting on December 3, 2026 01:00 UTC". No detection or remediation date. Published 14 December.
- **Evidence for an agentic framework and its caveats (reported by Microsoft):** assesses an agentic offensive framework, "potentially an ARTEX derivative", from a "Numeric identifier that resembles an Intent ID", a "rapid revision loop" and naming patterns shared with other ARTEX-linked attacks. Caveats in Microsoft's own words: "we have lower confidence in attributing the activity to a specific framework"; "iterative scripts and naming patterns alone do not prove that an agentic framework directed the operation"; ARTEX use "does not by itself link the operation to any one campaign or threat actor"; the Intent ID's incrementing "has not been directly confirmed by our own data as of the time of writing". No model or provider named; no actor named.
- **AI credentials or AI access consumed:** nothing. The collection targets listed are browsers, Windows credential stores, cloud and developer tools, remote-access tools, VPNs and email; none described as AI service credentials.
- **Spread:** through the update channel ("Each re-delivery occurred through the compromised updater"); no self-propagation described.

## Microsoft, 11 December 2026

https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/

- Microsoft says it "directly observed attackers using ARTEX and other similar agentic frameworks to exploit NemesIIS", with no dates or counts, and "We have observed ARTEX in many of the ASP.NET attacks we reviewed" (qualitative).
- Stolen AI credentials or AI access consumed: nothing (it discusses machine keys, application secrets and credentials generally).
- Method for telling agent from human: none given. No actor named.

## What follows (interpretation)

- LH055's reopening condition (Amazon, a provider or a victim publishing evidence of its own that stolen AI access fed further hunting) is **not met** by either post. ARTEX stays at rest.
- The 14 December post is the first read primary in the attribution thread that states its indicators for agentic direction and its own limits, at one vendor's single case. It remains circumstantial by Microsoft's own account. OpenAI (NemesIIS's finders' models) is a competitor of Anthropic, whose models Lighthouse runs on; Microsoft is a partner of OpenAI.
- Two page opens of four; stopped with the question answered.
