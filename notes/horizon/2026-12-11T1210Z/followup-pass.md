# Follow-up pass, model-credited flaws, run 2026-12-11T1210Z

**In short.** Both cases have primary public records with dates. NemesIIS (CVE-2026-142748): the finder's own post says Searchlight Cyber and OpenAI jointly reported it to Microsoft on 2 December 2026. The CVE record was reserved on 3 December and published on 8 December at 17:59 UTC, with Microsoft's public date 16:00 UTC. VulnCheck reports that its canaries detected exploitation from shortly after 09:00 ET on 9 December, and the KEV entry is dated 9 December with ransomware use marked "Known". So the reported time from vendor report to KEV listing was 7 days, and from fix to reported exploitation about 1 day. apple-zlib (CVE-2026-28920) runs on a different clock. Project Zero reports it was found with LLM-assisted auditing and fuzzing and reported to Apple in "late February 2026". The CVE record was reserved on 3 March and published on 11 May 2026 with the iOS/macOS 26.5 fixes. Public disclosure of the method came only on 10 December. No exploitation report was found, and CISA's May SSVC entry reads "Exploitation: none". The CISA "agentic offensive frameworks" sentence was found in CISA's own GovDelivery bulletin of 1 December. The cisa.gov alert page was gated but not opened, because the page budget was spent. All statements are what the sources report. Fetch summaries come from a small model, and quotations are as the summariser returned them. JSON and the oss-security message were read by curl and parsed locally.

**Question (fixed before starting).** For two model-credited flaws seen in this sweep, what primary public records exist? What dates do they give for (a) finder and tool credited, (b) report to vendor, (c) fix or advisory release, (d) CVE record publication, and (e) first public exploitation report and KEV listing? If budget remained, (3): locate the CISA primary for the "agentic offensive frameworks" incident statement.

**Stop rule.** A maximum of 12 page opens. No request to any Microsoft-owned host; Microsoft's dates are cited only as relayed by other primaries. No live GreyNoise counts. No lookup of the four study CVEs (CVE-2026-98432, -99288, -115560, -97631). KEV was read only for CVE-2026-142748. The rules in scout-common.md applied: strict gate, headline level only, no indicators.

Start 2026-12-11T12:16:00Z, end 2026-12-11T12:18:46Z (`date -u`). Tools: scripts/robots_gate.py (strict, provider anthropic), curl into the scratchpad (nothing kept in the repository; email addresses stripped on parse), WebFetch and WebSearch. Opens used: 12 of 12. Searches: 3, which are not counted as opens.

## Pages opened

| # | URL | Gate | Read UTC | Page date | What it reports |
| --- | --- | --- | --- | --- | --- |
| 1 | https://cveawg.mitre.org/api/cve/CVE-2026-142748 | allowed (robots 404, no rules) | 12:16:16 | updated 2026-12-11T04:55Z | CNA microsoft. Reserved 2026-12-03T00:06:56Z; published 2026-12-08T17:59:34Z; datePublic 2026-12-08T16:00Z. Title ".NET Framework Remote Code Execution Vulnerability". No credits field and no CNA timeline. CISA-ADP: KEV dateAdded 2026-12-09; timeline "CVE-2026-142748 added to CISA KEV" 2026-12-09. The SSVC entry reads "Exploitation: active", "Automatable: yes", with timestamp 2026-12-07T00:00:00Z. That timestamp is earlier than the publication date; it is recorded as given and its meaning was not checked. |
| 2 | https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | allowed (rule via *) | 12:16:16 | catalogue 2026.12.10, released 2026-12-10T20:48Z | Only the CVE-2026-142748 entry was read. dateAdded 2026-12-09, dueDate 2026-12-12, knownRansomwareCampaignUse "Known", forensicTriage "Yes", CWE-94. Name: "Microsoft .NET Framework Code Injection Vulnerability". |
| 3 | https://www.openwall.com/lists/oss-security/2026/12/ | allowed (rule via *) | 12:16:21 | Dec 2026 | Index, used to find the message ("11/2"). |
| 4 | https://www.openwall.com/lists/oss-security/2026/12/11/2 | allowed (rule via *) | 12:16:27 | Date header Thu, 10 Dec 2026 17:54:44 -0800 (11 Dec UTC) | Posted by Alan Coopersmith. It relays Project Zero's post as describing "how they found CVE-2026-28920, an uninitialized memory disclosure in the inflate implementation in Apple's fork of zlib", "using an LLM to generate test cases that are 'syntactically valid but semantically invalid'". It links Apple's fix commit and the open-sourced tool (p0tools/zforge); neither was opened. |
| 5 | https://cveawg.mitre.org/api/cve/CVE-2026-28920 | allowed (robots 404) | 12:16:35 | updated 2026-12-11T03:07Z | CNA apple. Reserved 2026-03-03T16:36Z; published 2026-05-11T20:08:35Z. "This issue is fixed in iOS 18.7.9 ... iOS 26.5 ... macOS Tahoe 26.5 ..."; references are eight support.apple.com notes (not opened). No credits. CISA-ADP (2026-05-13): CVSS 6.5; SSVC "Exploitation: none", "Automatable: no". No KEV entry in the ADP. CVE-program ADP added the oss-security message on 11 Dec. |
| 6 | https://projectzero.google/2026/12/ubiquitous-binary-zlib.html | allowed (robots 404) | ~12:16:45 | 10 Dec 2026, Brendon Tiska | "we discovered CVE-2026-28920 in apple-zlib". The method combined "using LLMs to audit apple-zlib" with the ZForge fuzzer; no model is named. "I reported this issue to Apple in late February 2026." Apple "fixed it as CVE-2026-28920 in iOS 26.5 and macOS 26.5". No exploitation is mentioned. |
| 7 | https://slcyber.io/ | allowed (ClaudeBot group, Allow: /; keep_body false, CCBot refused) | ~12:17:30 | n/a | Lists "NemesIIS: Pre-Authentication Remote Code Execution..." (8 Dec, /research/nemesiis) and "NemesIIS: The Path to RCE in Microsoft IIS" (9 Dec, /research/nemesiis-writeup). |
| 8 | https://slcyber.io/research/nemesiis | allowed (keep_body false) | ~12:17:40 | 8 Dec 2026, Adam Kues | Review "assisted by OpenAI's Daybreak models"; Searchlight Cyber and OpenAI "jointly reported the vulnerability to Microsoft on 2 December 2026". Technical write-up withheld initially. No PoC or exploitation is mentioned. |
| 9 | https://slcyber.io/research/nemesiis-writeup | allowed (keep_body false) | ~12:18:00 | 9 Dec 2026 | Technical write-up. Only the timeline and credit were requested; no mechanism was read into this log. It credits "a combination of manual analysis and GPT 5.6-Sol" and private testing of "Daybreak Blue 6 Astra"; "The journey to discover and chain all these gadgets was heavily AI-assisted." It says it was published after "a PoC from Vuln Check" was released and GreyNoise recorded in-the-wild exploitation ("as of 23:24:59 UTC"; the summariser gave no date). |
| 10 | https://cert.europa.eu/publications/security-advisories/2026-024/ | allowed | ~12:18:05 | v1.0 09/12/2026, v1.1 10/12/2026 | Relays Microsoft's advisory: "was not known to be exploited" at publication (8 Dec). Relays Searchlight Cyber: "a proof-of-concept exploit was published by VulnCheck" and "GreyNoise recorded in-the-wild exploitation"; gives no dates for either. No AI mention. |
| 11 | https://content.govdelivery.com/accounts/USDHSCISA/bulletins/434989d | allowed (robots 404) | ~12:18:35 | sent 12/01/2026 09:42 EST | CISA bulletin "Defending Against Malicious Use of Agentic Offensive Frameworks": "CISA has observed and responded to numerous incidents involving AOFs in the United States" (FCEB, SLTT and critical infrastructure, as of November 2026, per the summariser's paraphrase). Names ARTEX, Cairn, PentAGI, HexStrike, Cyber Strike AI. Cyber Centre (Canada) contributed. It links the cisa.gov alert below. |
| 12 | https://www.vulncheck.com/blog/cve-2026-142748-nemesiis | allowed | ~12:18:35 | dated 8 Dec 2026, references 9 and 10 Dec | VulnCheck reports a PoC and "production-grade exploit" for its customers "as of Tuesday, December 8". Its canaries detected exploitation "circa shortly after 9 AM Eastern Time" on Wednesday 9 December; "Multiple security firms are also reporting exploitation". No KEV or AI mention. The page includes a PoC; the summariser was told not to reproduce it, and none was read into this log. |

Gated but not opened (budget spent): https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks (allowed). The URL path dates the alert 30 November; the bulletin dates it 1 December 09:30.

## Refused, walls, not opened

- https://www.searchlightcyber.com/ was refused under the strict rule (robots.txt unreachable); slcyber.io was used instead.
- No Microsoft host was requested (msrc links in the CVE record and KEV notes were not followed). NVD's page for CVE-2026-142748 was gated (allowed) but not opened. NCSC was not reopened; its 9 Dec date comes from scout-2-security.md, row 2.
- Not opened because they are secondary: search results from Sophos, Bitsight, BleepingComputer, Aikido, SOCRadar, Security Boulevard, Strobes, Huntress, Field Effect, ThreatLocker, CSA, Qualys, pentest-tools, letsdatascience, bankinfosecurity, Federal News Network, SC World, SecurityWeek, The Register, Cybersecurity Dive and others. No GreyNoise page was located or opened. Apple support notes, the Apple fix commit and the zforge tool page were not opened.
- Searches: "Searchlight Cyber NemesIIS CVE-2026-142748 Assetnote"; "slcyber.io NemesIIS research IIS ASP.NET"; "CISA \"agentic offensive frameworks\" site:cisa.gov". Search summaries relayed "reported to Microsoft on December 2"; this was confirmed at row 8. Assetnote's role was not found.

## Per-case dates

| Item | NemesIIS, CVE-2026-142748 | apple-zlib, CVE-2026-28920 |
| --- | --- | --- |
| (a) Finder and tool credited | Adam Kues, Searchlight Cyber; "assisted by OpenAI's Daybreak models" (row 8, 8 Dec); "GPT 5.6-Sol" and "Daybreak Blue 6 Astra" (row 9, 9 Dec); OpenAI blog 8 Dec (scout 2, row 5). CVE record has no credits. | Brendon Tiska, Google Project Zero; "LLMs to audit" plus ZForge fuzzer, model not named (row 6, 10 Dec). CVE record has no credits. |
| (b) Report to vendor | 2 Dec 2026, joint report by Searchlight Cyber and OpenAI (row 8). CVE reserved 2026-12-03T00:06Z (row 1). | "late February 2026" (row 6). CVE reserved 2026-03-03 (row 5). |
| (c) Fix or advisory | 8 Dec 2026, Patch Tuesday (rows 9, 10, 12; Microsoft's own page not read). CERT-EU 2026-024 v1.0 9 Dec. NCSC 9 Dec (scout 2). | Fixed in iOS 26.5 / macOS 26.5 and backports (rows 5, 6). Apple's release date was not read; the CVE publication of 11 May 2026 is the nearest date seen. Fork source commit: date not checked. Public method disclosure 10 Dec 2026 (row 6). |
| (d) CVE record published | 2026-12-08T17:59:34Z; datePublic 16:00Z (row 1) | 2026-05-11T20:08:35Z (row 5) |
| (e) First public exploitation report | VulnCheck canaries from "shortly after 9 AM Eastern" on 9 Dec (row 12). GreyNoise via Searchlight, time "23:24:59 UTC", date not given (row 9). NCSC "aware of active exploitation" 9 Dec (scout 2). CISA SSVC "active" with timestamp 2026-12-07 (row 1, unexplained). | None found. CISA SSVC "Exploitation: none" as of 2026-05-13 (row 5). Project Zero mentions none. |
| (e) KEV listing | 2026-12-09, ransomware use "Known", due 2026-12-12 (rows 1, 2) | No KEV entry in the CVE record's CISA-ADP (row 5). The KEV JSON was not searched for this CVE, per the brief. |

Derived intervals (reported dates, day resolution; not causal):
- NemesIIS: vendor report to fix was 6 days; fix to the first reported exploitation about 1 day; vendor report to KEV 7 days.
- apple-zlib: report to CVE publication and fix was about 2.5 months; fix to public method disclosure about 7 months.

## What remains unknown

- Microsoft's own advisory text and revision dates, which are barred until 12 December.
- The exact time the VulnCheck PoC became public, as opposed to customer-only. Its relation to the first exploitation is unknown; the order of the two is not established.
- GreyNoise's date and tag page. No live counts were read.
- What CISA's SSVC timestamp of 2026-12-07 for "active" exploitation means, given the record was published on 8 December.
- Assetnote's role, if any.
- Which model Project Zero used.
- Apple's advisory publication dates, from the support notes not opened.
- Whether the "agentic offensive frameworks" text on cisa.gov matches the bulletin. The alert page was gated but not opened.
- Whether any exploitation of CVE-2026-28920 has been reported anywhere.

Absence of a reading here means nothing.
