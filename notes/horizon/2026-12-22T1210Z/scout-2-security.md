# Scout 2, Security and vulnerabilities, run 2026-12-22T1210Z

**In short.** A self-spreading worm using NemesIIS (CVE-2026-142748) is reported by ESET and, per The Record, acknowledged by Microsoft; ESET's post as read mentions no AI in it. The 18 December log did not carry it. Model or lab credit does reach some vendor records: WebKitGTK's 18 December advisory credits "OpenAI Codex Security" (with two named researchers) on one CVE, and Microsoft's December CVRF data credits people "with Anthropic" on 51 CVEs (44 of them Hyper-V; derived count), naming no model. Microsoft credits NemesIIS to one researcher with Assetnote, with no AI mention. New vendor posts on agentic offensive frameworks: Amazon (19 December, restating its self-funding-operation account) and Microsoft (21 December, stating that telemetry "does not establish full autonomy"). CISA's catalogue is at 2026.12.18 (1,861 entries): 3 additions on 17 December, 10 on 18 December. No new CERT notice naming AI seen since the last sweep. All statements are "reported by".

Start 12:12 UTC, end about 12:17 UTC, 22 December 2026 (`date -u`). Tools: scripts/robots_gate.py (default strict mode), scripts/lh_feeds.py, curl with Python -I text extraction (bodies kept in the session scratchpad only), WebSearch. WebFetch not used, so page quotations are from the extracted page text; search results are a tool's summaries. No keys read; nothing run from downloads.

## Direct publication checks

| Endpoint | UTC read | Interval | Outcome | Relevant entries |
| --- | --- | --- | --- | --- |
| https://aws.amazon.com/blogs/security/feed/ (spans 1 to 21 Dec, 0 skipped, 0 undated) | 12:12 | 18 Dec to now | 4 new | 19 Dec https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment/ (opened); 19 Dec https://aws.amazon.com/blogs/security/managing-vulnerabilities-across-the-software-lifecycle-on-aws/ (opened); 21 Dec C5 attestation and WAF console posts (titles only). No new Amazon Threat Intelligence report. |
| https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml | 12:12 | 18 Dec to now | none new (newest 16 Dec) | |
| https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | 12:12 | entries added since 17 Dec | new | version 2026.12.18, released 2026-12-18T19:46Z, 1,861 entries. 17 Dec: Barracuda ESG, Drupal Core, Ping Identity PingAM (all seen last sweep). 18 Dec: Acronis Backup (2), Mitel MiCollab / MiVoice (8). The feed carries no finder credit; ransomware use "Unknown" on all 13. Watched CVEs filtered out by script. |
| https://www.cisa.gov/cybersecurity-advisories/all.xml | 12:14 | | gap: "feed exceeds the 2 MiB read limit" | HTML index used instead (below). |
| https://www.welivesecurity.com/en/rss/feed/ (extra) | 12:14 | 14 Dec to now | new | NemesIIS post 16 Dec; "900,000 AI skills. 3,000 were malicious" 21 Dec (title only). |
| https://www.microsoft.com/en-us/security/blog/feed/ (extra; scout 1's endpoint) | 12:14 | 14 Dec to now | new | 17 Dec Hyenas/ksmbd; 18 Dec two cryptography posts (titles only); 21 Dec CyberStrikeAI and ARTEX posts. |

## Pages opened

All gate answers "allowed". Status 200 unless stated.

| URL | UTC | Page date | Reported |
| --- | --- | --- | --- |
| https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-142748 | 12:12:25 | released 8 Dec, revised 9 Dec | Microsoft: .NET Framework RCE, "exploited": "Yes", "publiclyDisclosed": "No"; "As of 12/9/2026, Microsoft had reliable evidence of observed attacks". No credit field in this endpoint. |
| https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/2026-Dec | 12:14:39 | December release document | Acknowledgment for CVE-2026-142748: one named researcher "with AssetNote" (link to slcyber.io); no AI or model named. Derived: 3,827 vulnerability entries, 1,321 with an acknowledgment; 51 CVE entries (watched CVEs excluded) credit a person "with Anthropic", 44 with "Hyper-V" in the title; none of those names a model. The count includes what the document held at read time, with later additions possible; CNA and patch dates of the 51 not checked. An affiliation credit is not a statement that a model found the flaw. |
| https://www.openwall.com/lists/oss-security/2026/12/18/3 and https://webkitgtk.org/security/WSA-2026-0008.html | 12:13 | 18 Dec | WebKitGTK/WPE advisory, 7 CVEs; for CVE-2026-112697: "Credit to OpenAI Codex Security - " and two named people. No other AI credit seen (one other credit line lists a "Mooth.ai" name, nature not checked). |
| https://www.openwall.com/lists/oss-security/2026/12/21/1 | 12:13:29 | 21 Dec | Forwarded OpenWrt 25.12.7 announcement: "critical vulnerability in the web server uhttpd that allows anyone who can reach the web interface to run commands as root without authentication"; WAN access blocked by default; CVE ids not yet assigned. No AI term seen. GitHub advisories linked there not opened. |
| https://www.openwall.com/lists/oss-security/2026/12/20/2 and https://www.samba.org/samba/security/CVE-2026-125632.html | 12:13 | 17 and 20 Dec | Samba 4.25.4 etc.; several flaws allowing AD domain takeover; an unauthenticated heap disclosure. No AI term seen. |
| https://www.openwall.com/lists/oss-security/2026/12/22/1 | 12:13:31 | 22 Dec | A list member's notes of informal conversations, details blurred: "CVE times have gone negative"; defenders and attackers using "abliterated" models. Anecdote, no figures or method. |
| https://www.openwall.com/lists/oss-security/2026/12/18/7 | 12:13:22 | 19 Dec | Go TLS report; mentions a "flood of low-quality AI-generated reports" in passing. |
| Also read for AI or credit terms, nothing relevant: https://www.openwall.com/lists/oss-security/2026/12/18/4 , /18/5 , /18/6 , /19/3 , /20/1 (same prefix) | 12:13 | 18 to 20 Dec | |
| https://www.openwall.com/lists/oss-security/2026/12/ (index) ; day pages /18/ /19/ /20/ /21/ /22/ (my parse of the day pages produced nothing; index used) | 12:12 | to 22 Dec | subjects |
| https://therecord.media/nemesiis-autohunt | 12:14:22 | 16 Dec | "Microsoft confirms self-spreading worm is exploiting NemesIIS flaw"; Microsoft: "Patching does not remove existing malware or persistence"; Sophos looked into related activity on over 1,600 servers at over 1,200 customers, 8 to 13 Dec; no infection count, no known group. |
| https://www.welivesecurity.com/en/eset-research/ (redirected to https://www.eset.com/blog/en/research/ , see conduct) | 12:14:23 | index | pointer to the post below. |
| https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/ | 12:14:34 | 16 Dec | ESET: more than 26 million blocked exploit attempts 9 to 15 Dec; scans for vulnerable servers "as early as December 4th", before disclosure; more than 540,000 web-shell detections by 16 Dec; "NemesIIS Autohunt" worm picks targets itself. No AI or LLM mention found in the extracted text. Indicators not recorded. |
| https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment/ | 12:12:26 | 19 Dec (feed) | Amazon: agentic frameworks "moved from research prototypes to routine tooling"; "Amazon Threat Intelligence watched one operation fund itself, using AI keys obtained without authorization to pay for the inference that powered its search for more keys"; in AWS incident-response cases since August, exposed long-lived keys in "nearly half", instance-metadata credentials "about a third" (no denominator). Cites CrowdStrike's "91-fold rise" and NCSC. Amazon is an investor in and partner of Anthropic. |
| https://aws.amazon.com/blogs/security/managing-vulnerabilities-across-the-software-lifecycle-on-aws/ | 12:12:26 | 19 Dec (feed) | Cites NSPM-19 (11 Dec) directing federal agencies to use advanced AI to find and rank vulnerabilities (pointer for scout 6; memorandum not opened). |
| https://www.ncsc.gov.uk/blogs/familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks | 12:12:41 | 24 Nov (old; seen in earlier sweeps) | "Since September 2026, the NCSC has seen a marked rise in AI-assisted cyber attacks"; "none of the weaknesses being exploited are new". |
| https://www.crowdstrike.com/en-us/blog/rise-of-artex-how-security-leaders-must-respond | 12:13:45 | date not established | "91-fold from July to November 2026" (AI-assisted intrusions, as Amazon describes it); no method read. |
| https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/ | 12:14:36 | 21 Dec | "AI may have accelerated portions of the operation ... the available telemetry does not establish full autonomy"; one intrusion placed web shells on three more servers within 13 minutes; says ThreatBook stopped the open-source CyberStrikeAI edition on 26 Nov over misuse. Microsoft is OpenAI's partner. |
| https://www.microsoft.com/en-us/security/blog/2026/12/21/meeting-the-pace-of-ai-powered-attacks-new-agentic-defenses-against-artex/ | 12:14:37 | 21 Dec | 1 Oct to 21 Dec: "12,551 publicly accessible hosts potentially associated with ARTEX and its variants across 71 countries" (infrastructure, method not stated in what I read). Mostly a product announcement. No host visited. |
| https://www.microsoft.com/en-us/security/blog/2026/12/17/hyenas-found-missing-reference-ksmbd/ | 12:14:35 | 17 Dec | Hyenas walkthrough of a Linux ksmbd use-after-free; names one reporter and one fix author; no CVE id found in the extracted text. |
| https://projectzero.google/ | 12:12:41 | newest 18 Dec | One post since last sweep (18 Dec, Jann Horn). It concerns a watched CVE (see below). No AI-credit post. |
| https://cert.europa.eu/publications/security-advisories/2026 | 12:12:42 | newest 21 Dec | 2026-029 Keycloak (21 Dec), 2026-028 Cisco ASA/FTD (17 Dec, listed last sweep). No AI mention in the summaries read. |
| https://www.cisa.gov/news-events/cybersecurity-advisories | 12:12:44 | newest 18 Dec | KEV alerts of 16, 17 and 18 Dec; no AI-titled advisory after them. |

## Refused or walled

- Refused under the strict rule: https://darkreading.com/vulnerabilities-threats/self-spreading-nemesiis-worm-vulnerable-servers
- Bot challenge (200, "Please wait a moment while we ensure the security of your connection"), left: https://openwrt.org/releases/25.12/notes-25.12.7
- Feed over the helper's size limit: https://www.cisa.gov/cybersecurity-advisories/all.xml

## Searches (tool summaries; leads only)

1. "self-propagating worm malware report December 2026 AI agent spreads on its own". Nothing opened. Not opened: https://techcrunch.com/2026/12/15/a-new-kind-of-cyberattack-is-targeting-coding-agents/ (AI-Hulud, known), techlicious on a lab-only "Akvan" AI worm (TU Graz, about 15 Dec; https://www.techlicious.com/blog/ai-malware-worm-smart-device-security-study/), cryptobriefing, arXiv 2606.03811 and 2603.15727.
2. "Amazon Threat Intelligence December 2026 ... AI keys". Nothing opened; points to the known 13 Nov Amazon post.
3. "uhttpd OpenWrt ... found by AI reporter". Nothing opened; July items only.
4. "Codex Security" / "Claude" credited advisory December 2026. Nothing opened; openai.com/security/advisories pages listed (not opened); summary found no December credit, which the WebKit and CVRF reads above show is a search limit.
5. "new self-spreading malware ... December 19-22 2026". Led to The Record on NemesIIS Autohunt (opened). Not opened: scworld (gate allowed, not fetched), itpro, securityweek.
6. "CERT OR CISA OR NCSC advisory December 2026 AI agent intrusion". Nothing opened; FBI 5 Dec and CISA 8 Dec items known; a single-firm claim (Infrawatch) of ARTEX backdoors on 80 US government sites, unverified, not opened.

## Five best leads

1. NemesIIS Autohunt: self-spreading malware on a widely deployed web stack (ESET 16 Dec; The Record 16 Dec). Spread needs no AI as described; the flaw's finders reported heavy AI assistance. A comparison case for "spreads by itself" and for defender clocks.
2. Credit in the record: WebKitGTK WSA-2026-0008 and MSRC December CVRF. Contrary evidence to "credit is seen at the finder's end and not in the record"; also suggests a countable source (CVRF acknowledgments, month by month), with the affiliation-is-not-model caveat. Anthropic (interest) and OpenAI are the labs concerned.
3. Amazon 19 Dec: self-funding account restated, entry-vector shares. Stolen access sustaining the activity is the charter's loop; still Amazon's reading of agents' records, no provider abuse figure.
4. Microsoft 21 Dec: stated limit on autonomy attribution; open-source framework withdrawn by its owner; host count. Method thread (b).
5. OpenWrt uhttpd pre-auth root flaw (21 Dec) and Samba 17 Dec releases: shared-infrastructure software, no finder AI credit seen; OpenWrt GitHub advisories unread.

## Unpursued

Microsoft's NemesIIS guidance page (quoted only via The Record); Sophos's worm-period write-up; Akvan lab worm; OpenWrt GHSA credits; Samba per-CVE credits beyond one; Microsoft cryptography posts of 18 Dec (headline thread; not opened); ESET AI-skills study (scout 3); NSPM-19; monthly CVRF comparison for model-affiliated credit.

## Gaps and limits

EPSS top movers, GitHub advisories, NVD and OSV not read this run. NCSC threat reports outside the RSS feed not checked (The Record says NCSC warned on NemesIIS; not opened). CISA advisories read from page one of the index. "No AI mention" means none found by term search in the text read.

## Met by chance (disclosure)

Project Zero's front page carries an 18 December post about CVE-2026-98432, a watched CVE; the excerpt was on screen. I did not open the post and record nothing on its exploitation, score or fix status. The KEV listing filtered the watched ids; the MSRC CVRF file was parsed with them excluded from the credit counts and nothing about them was printed.

## Safety and conduct

No exploit steps, proof-of-concept links, payload hosts, indicators or attacker account names recorded; cryptography at headline level; no listed host visited; no email addresses. One lapse: `curl -L` followed a redirect from https://www.welivesecurity.com/en/eset-research/ to https://www.eset.com/blog/en/research/ (another host) without gating the destination first. Also, some gate outputs were truncated on screen before the fetch ran (AWS, NCSC, MSRC URLs); re-running the gate at 12:15 for the three pages checked returned allowed.
