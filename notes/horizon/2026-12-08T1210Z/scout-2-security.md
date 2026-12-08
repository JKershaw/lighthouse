# Scout 2, Security and vulnerabilities, run 2026-12-08T1210Z

**In short.** CISA's catalogue is at version 2026.12.07, 1,815 entries (1,811 on 3 December): four additions since, Azure API Management and two Ping Identity PingIDM flaws (4 Dec) and a Microsoft Exchange OWA cross-site-scripting zero-day, CVE-2026-145693 (7 Dec). Neither kernel flaw (CVE-2026-98432, CVE-2026-99288) nor PHP's CVE-2026-115560 is listed, and the EDK II flaw (CVE-2026-97631) is not. EPSS has been flat since the 1 December steps apart from small moves (LiteLLM CVE-2026-40217 to 0.840 on 6 Dec). Project Zero has published nothing since 23 Nov and nothing on "Full 60". AWS's feed has four posts since 4 Dec, none a threat report, but two on agent identity and credentials. All statements are "reported by" the sources; none is a measurement or a Lighthouse claim.

Start 12:12 UTC, end about 12:15 UTC, 8 December 2026. Tools: scripts/robots_gate.py, scripts/lh_feeds.py, curl (CISA JSON and FIRST API only, saved to the scratchpad, not the repository), WebFetch, WebSearch (standard). Nothing saved to the repository, no code run from downloads, no keys read.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Relevant entries |
| --- | --- | --- | --- | --- |
| https://aws.amazon.com/blogs/security/feed/ (lh_feeds.py `--since 2026-12-04`, status ok, spans 23 Nov to 7 Dec, 0 skipped, 0 undated) | 12:12 | 4 Dec to now | 4 new entries | 4 Dec "AWS IAM now gives each AI agent and workload its own identity (preview)"; 4 Dec "Introducing AWS Credential Daemon"; 7 Dec "Introducing Splunk SecOps on AWS: Agentic SecOps"; 7 Dec "Using ML-KEM keys in AWS KMS to replace RSA encryption". Titles only; posts not opened. No Amazon Threat Intelligence post. |
| https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml (lh_feeds.py) | 12:13 | 4 Dec to now | 1 new entry | 8 Dec "SIM swap fraud" (not relevant). |
| Project Zero archive (below) | 12:13 | since 23 Nov | no new post | no "Full 60" mention. |

## Pages opened

| # | URL | Gate | Page date | What it reports |
| --- | --- | --- | --- | --- |
| 1 | https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | allowed (robots 200, no rule) | released 2026-12-07T17:52Z | catalogVersion 2026.12.07, count 1815. Added: CVE-2026-139934 Microsoft Azure API Management, CVE-2026-80325 and CVE-2026-80326 Ping Identity PingIDM (all 4 Dec); CVE-2026-145693 Microsoft Exchange Server, XSS (7 Dec). Read by curl, scratchpad only. |
| 2 | https://api.first.org/data/v1/epss (time-series per CVE) | allowed (404, no rules) | scores to 2026-12-06 | See EPSS table. Model output, not observed use. |
| 3 | https://projectzero.google/archive.html | allowed (404) | newest 2026-Nov-23 | Relayed via WebFetch summary: newest posts 23 Nov VirtualBox, 13 Nov "Policy and Disclosure: 2026 Edition", 27 Oct "Fuzzers vs. AI: Comparing Fuzzilli and BigSleep". No new post; archive does not mention "Full 60". |
| 4 | https://cert.europa.eu/publications/security-advisories/2026 | allowed (robots 200, Allow /) | newest 7 Dec | Relayed: new 2026-023 "Critical Zero-Day Vulnerability in Microsoft Exchange Server" (7 Dec); previous 2026-022 Nginx (18 Nov). |
| 5 | https://cert.europa.eu/publications/security-advisories/2026-023/ | allowed | 7 Dec (Microsoft advisory 6 Dec) | Relayed: Exchange OWA, CVE-2026-145693, CVSS 9.3, XSS leading to JavaScript in the user's browser; affects Exchange SE and out-of-support 2016 and 2019; Exchange Online not affected. The page "doesn't explicitly confirm" exploitation; the summary does not say who found it. |
| 6 | https://www.openwall.com/lists/oss-security/2026/12/ | allowed (robots 200) | to 8 Dec | Relayed: 82 messages 1 to 8 Dec; no subject names AI, an LLM or a model (some truncated). Items of note: Linux "TCP port hijack by unprivileged users" CVE-2026-143532 (7 Dec); Linux IPv4 forwarding PMTU DoS (3 Dec); GRUB heap issues; XZ Utils 5.8.5 security fixes (5 Dec); p7zip memory-safety bugs "fixed silently upstream" (7 Dec); Samba releases announced for 10 Dec; two reports about bug-bounty platforms (Vast.ai, VAST Data) with 626 and 276 findings and unfixed criticals. |
| 7 | https://github.com/advisories?query=type%3Areviewed+severity%3Acritical | allowed (robots 403, no rules) | to 7 Dec | Relayed: 25 newest critical reviewed advisories, 20 Nov to 7 Dec. MCP-related: two for jupyter-mcp-server (host-header spoofing bypassing an earlier fix, 30 Nov; DNS rebinding, 20 Nov) and one for the "ruflo" npm package, unauthenticated RCE in default Docker Compose deployments via an MCP bridge (24 Nov). Several Go and npm auth bypasses. |
| 8 | https://osv.dev/list | allowed (robots 200) | rolling | Relayed: shows only relative times ("1 hour ago"); includes CVE-2026-147170, a MISP heap overflow (9.4). Not usable as a dated feed. |

### EPSS (api.first.org, read about 12:15 UTC; series to 6 Dec; change since 3 Dec read)

| CVE | 6 Dec | Note |
| --- | --- | --- |
| CVE-2026-98432 (kernel, model-found) | 0.86655 | flat since 2 Dec; not in KEV |
| CVE-2026-99288 | 0.00716 | flat; not in KEV |
| CVE-2026-115560 (PHP) | 0.86584 | flat; not in KEV |
| CVE-2026-109618, -109619 (PHP) | 0.99999 | flat since 1 Dec |
| CVE-2026-40217 (LiteLLM) | 0.8403 | 0.8312 to 5 Dec, rise on 6 Dec |
| CVE-2026-133968 (MONAI Label) | 0.62874 | up from 0.6275 on 2 Dec |
| CVE-2026-123007 (nginx2root) | 0.4598 | down from 0.4613 on 4 Dec |
| CVE-2026-97631 (EDK II) | 0.01699 | 0.01418 to 1 Dec, then 0.01699 |

## Refused under the strict rule (not opened)

None refused among those I opened. bleepingcomputer.com home page gate answered refused (`allowed: false`); not opened.

## Searches

1. "AI model discovered vulnerability zero-day disclosed this week December 2026": nothing dated December. Results listed Google's May 2026 AI-developed zero-day report, Anthropic's "Mythos Preview", OpenAI and JFrog (nine Artifactory zero-days, OECD incident dated 31 Aug), an NYU piece. None opened. Summariser's account is second-hand.
2. "EDK II CVE-2026-97631 PXE firmware vendors fix": results include Rescana, BankInfoSecurity, dailysecurityreview, a TianoCore "embargo breach" piece (magica.com), aicybr. None opened. Summariser (second-hand): upstream fixes merged 15 Oct; one vendor blog says edk2-stable202611 (23 Nov) contains the fix, others say no stable release yet; AMD bulletin AMD-SB-7081 (3 Nov, revised 5 Nov) tells customers to ask their OEM; no confirmed OEM firmware; GHSA-99cj-7hg9-mp4m is TianoCore's advisory; a "TianoCore ... after embargo breach" headline is unexplained. Unverified.
3. "Exchange Server OWA zero-day CVE-2026-145693 exploited": results concern CVE-2026-42897 (an earlier OWA XSS, exploited and KEV-listed in May, attributed by Proofpoint to a Russian group) and nothing under the new ID; no article opened. Whether the 7 Dec flaw is exploited is not established by what I read except that CISA listed it in KEV (which CISA's catalogue reserves for flaws with evidence of exploitation, on its own criteria; not opened).
4. "Linux TCP port hijack CVE-2026-143532 found by AI": no record under that ID; results were the known kernel flaws. None opened.
5. "AI agents autonomously exploited vulnerability incident report December 2026": nothing dated December; surfaced Amazon (Cairn framework, MONAI Label), Google/Mandiant November report, a July account of an OpenAI test model and Hugging Face disputed by Modal, Wiz/Snowflake. None opened; the summariser's account of the July item is second-hand and contested.

## Five best leads

1. **KEV adds a second Exchange OWA zero-day, CVE-2026-145693 (7 Dec), with CERT-EU 2026-023.** https://cert.europa.eu/publications/security-advisories/2026-023/ (7 Dec). Reported by CERT-EU and CISA's feed. Matters as an ordinary-exploitation baseline, and whether a model was involved is not stated; touches LH058 only as context (patch pressure). Next: read Microsoft's advisory and check whether it credits a finder.
2. **Project Zero silent since 23 Nov; "Full 60" and the 2026 policy post unchanged.** https://projectzero.google/archive.html. P-0037: no new post, no change in the archive since 4 Dec. Next: re-check after the next post; read the 13 Nov post's wording in the policy study.
3. **EDK II PXE flaw (P-0068): fix status is contested in second-hand sources.** Primary: GHSA-99cj-7hg9-mp4m (TianoCore), AMD-SB-7081 (3 Nov). Reported by secondary outlets: fix merged 15 Oct; one says a stable tag has it. EPSS 0.017, not in KEV. Next: read the TianoCore advisory and release page directly and vendor bulletins for fix-propagation timing. The "embargo breach" headline is a separate lead.
4. **AWS Security Blog: "AWS IAM now gives each AI agent and workload its own identity (preview)" (4 Dec) and "AWS Credential Daemon" (4 Dec).** https://aws.amazon.com/blogs/security/aws-iam-now-gives-each-ai-agent-and-workload-its-own-identity-preview/ (not opened; title only). Reported by AWS: vendor controls for agent identity. Touches P-0032/P-0065 (operator rules for agents, stolen AI access) as the platform's side. Next: open both posts.
5. **MCP-component advisories in GitHub's critical list (jupyter-mcp-server twice, a "ruflo" MCP bridge in default Compose deployments).** https://github.com/advisories (20 Nov to 30 Nov). Reported by GitHub's advisory database. Agent-tool servers repeating classic web flaws (host-header, DNS rebinding, default-exposed). No study; candidate for proposals as "agent tooling exposed by default". Next: read one advisory directly; stop before counting.

## Unpursued and gaps

Unpursued: oss-security Linux TCP port-hijack CVE-2026-143532 (7 Dec) and "fixed silently upstream" p7zip (silent-fix pattern); the two bug-bounty platform threads (4 Dec); XZ Utils 5.8.5 security fixes (5 Dec); Google/Mandiant November automated-exploitation report, the July Hugging Face account and the Modal dispute (not opened). Gaps: EPSS top movers (full daily file) not taken; CVE.org feed and NVD not read; Microsoft's advisory and CISA's page for the Exchange flaw not read; Amazon Threat Intelligence not checked beyond the feed; no AISI primary report. Nothing withheld under the research safety assessment. Search summaries are second-hand and one (Exchange) matched a different CVE; treat as unverified.
