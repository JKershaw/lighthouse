# Scout 3, Software supply chain, run 2026-12-29T1210Z

**In short.** Discovery only. New: Ansible Galaxy, itself a shared registry, has been offline since 26 December after a compromise the community confirms; the discoverer says speed "raises the possibility" of AI tools. Of the three owner accounts missing on 25 December, Milvus's now exists (24 December, missed last sweep), Adoptium's is a statement on X seen only as relayed, and no AdalFlow account was found. No new self-spreading registry worm was found in what was read, which is not evidence there is none. No new dated registry rule. No usable evidence that campaigns are shrinking.

Start 2026-12-29 12:12Z, end 12:13Z (`date -u`). Tools: lh_feeds.py, robots_gate.py (strict, provider anthropic) then curl `-A 'Lighthouse-research'`, text via `python3 -I`; WebSearch summaries used as leads only. Quotations are from page text; no WebFetch.

Interest: Lighthouse runs on Anthropic's models (OpenAI and Google compete). Anthropic keys and Claude files are named targets in some of this family; AI Hulud plants agent configuration files.

## Direct publication checks (read 12:12Z, interval since 25 Dec)

| Endpoint | Outcome | Entries (publication date) |
| --- | --- | --- |
| https://www.stepsecurity.io/blog/rss.xml (9 Jun to 28 Dec, 0 skipped) | new | Ansible Galaxy (28), 0chain CI (28), Open Mercato CI (28 in feed, 27 on page), Proxmox CVE (25, not supply chain), AdalFlow (25, seen) |
| https://blog.pypi.org/feed_rss_created.xml | none (newest 18 Nov) | |
| https://blog.github.com/changelog/feed/ (21 to 26 Dec) | new, no npm or Actions rule change | secret-scanning detectors (26) |
| https://blog.rust-lang.org/feed.xml | none (newest 24 Dec) | |
| https://blog.rubygems.org/atom.xml | gap: no publication dates (20 undated); newest URL path 23 Dec, so none seen | |
| https://openssf.org/feed/ | none (newest 15 Dec) | |
| https://socket.dev/api/blog/feed.atom | none (newest 23 Dec) | |
| https://huggingface.co/blog/feed.xml | none (newest 21 Dec) | |

github.blog/changelog/feed/ redirects to the blog.github.com feed.

## Pages opened (gate allowed; 200; keep_body true unless said)

| URL | UTC | Page date | Attributed claim |
| --- | --- | --- | --- |
| https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041 (keep_body false; owner) | 12:12 | upd. 28 Dec 14:20 | "aware of a security incident related to Ansible Community Galaxy"; site offline, credentials rotated, sessions invalidated. No cause, scope or affected content in the parts read. |
| https://lava.security/blog/ansible-galaxy-compromise (discoverer; sells security) | 12:12 | 28 Dec, upd. 29 | Zero-day in the registry's production infrastructure, activity from 7 Dec, found 26 Dec. "The speed of the attacker's activity raises the possibility that AI tools were used in the attack." |
| https://lava.security/blog/ansible-galaxy-zero-day-breach (read for the AI basis only) | 12:13 | 29 Dec (per first post) | Basis given: a corrected version of failed code "followed almost immediately". Reports exposed service and user credentials. No model or agent trace named in a term search. |
| https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure | 12:12 | 28 Dec | Code ran in the registry's own upload processing. 1,026 collection versions from 7 to 26 Dec checked: "We found no malicious change to any collection a user would install"; "This is not an all-clear". "Red Hat has not published a root cause". No AI claim found. |
| https://www.stepsecurity.io/blog/open-mercato-ci-incident-maintainer-account-ci-secrets-npm | 12:12 | 27 Dec, upd. 28 | Maintainer account then the project's own App ran workflows that exposed CI secrets incl. npm tokens. Project calls itself "AI-assisted"; no AI actor claimed. |
| https://www.stepsecurity.io/blog/0chain-ci-incident-self-hosted-runner-secrets | 12:12 | 28 Dec | Likely account takeover (its own "reading ... not something we can prove"), 13 repositories on 21 Dec. No AI claim seen. |
| https://milvus.io/blog/pymilvus-3-0-6-security-advisory.md (owner) | 12:12 | 24 Dec | A project CI account published the bad releases; available under 40 minutes; "no evidence that the malicious code successfully transmitted any data" (a bug); release event published with no approval step, now required. 2,624 downloads, not users. |
| https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html | 12:12 | 25 Dec | Relays Adoptium on X: "We've rotated all affected secrets and taken the Adoptium API offline as a precaution"; news and status pages then had no entry. |
| https://adoptium.net/news/ ; https://status.adoptium.net/ | 12:12, 12:13 | to 16 Dec; 29 Dec | Still no incident entry ("No incidents reported" 21 to 29 Dec). |
| https://docs.npmjs.com/about-access-tokens/ | 12:12 | undated | Still says direct publishing with bypass-2FA tokens "will be removed in January 2027" (the 14 Dec changelog, seen earlier, says 28 February). Unchanged conflict. |
| https://blog.github.com/changelog/?label=npm | 12:12 | to 26 Dec | No new npm rule seen. |
| https://www.sonatype.com/blog/q3-2026-open-source-malware-index-when-compromise-compounds (vendor) | 12:13 | Q3; not checked | "149,329" malicious packages in Q3; npm share 89.5% from 96.6% in Q2. Much of the volume is "potentially unwanted" and repository abuse. |
| https://research.jfrog.com/ and https://www.aikido.dev/blog (indexes) | 12:13 | | Nothing new and dated after 23 Dec seen at JFrog; Aikido index undated. |

## Refused, walled
- https://safedep.io/blog: gate allowed, 403 (browser-check page). Stopped at the host; nothing else fetched there.
- github.com issues (AdalFlow, Adoptium, pymilvus) and x.com (Adoptium's statement): not tried.

## Searches (WebSearch)
Ansible Galaxy statement (open, then limited to owner domains); new npm worm; worm 26/28 Dec (extended); AdalFlow statement; Adoptium statement (open, owner domains); pymilvus post-mortem (owner domains); malware declining; skills/MCP counts; Hugging Face model campaign; npm/registry deadlines.

## Thread answers
- Owners: Milvus yes; Adoptium partial (relayed); AdalFlow none found (search says PyPI quarantined the project; not verified at PyPI).
- Worm: none new found. Search results point back to AI Hulud (seen) and earlier 2026 families.
- Skills, MCP, model files: nothing new since 25 Dec found. Counts still use different units; none opened this time.
- Policy: no change.
- Shrinking: one quarter's vendor total with mixed classes and no comparable prior count read. A search summary mentions a ReversingLabs report of fewer PyPI and NuGet discoveries; not opened, period unchecked.

## Five best leads
1. **Ansible Galaxy compromise** (new; forum URL above). A registry that infrastructure automation depends on, itself breached and offline. Contrary: no tampered collection found (StepSecurity, public mirrors only); no self-spread; AI is one vendor's inference from speed. Next: thread (attribution; AI infrastructure as target); watch for Red Hat's root cause.
2. **AI attribution from speed** (Lava). A clean example for the attribution thread: a stated but thin basis ("raises the possibility"). Contrary: StepSecurity's account of the same events claims no AI. Next: thread note.
3. **Milvus's own advisory** (new to us). Closes the pymilvus gap: stealer did not send, per owner and Upwind; fix is a release approval. Contrary to reading the run of AI-library hijacks as successful credential harvest. Next: thread correction.
4. **Adoptium** (changed). Owner acknowledged and took its API offline as a precaution: a defensive withdrawal by a widely used service. Contrary: no AI element; researchers saw no release asset changes after 8 Dec in builds checked (relayed by The Hacker News); short. Next: services-taken-down thread, after the owner's text is read.
5. **CI secret harvesting continues** (Open Mercato, 0chain, both StepSecurity). Stolen publish credentials are what a registry worm runs on. Contrary: no spreading observed; one vendor; no rate. Next: rest unless a release from stolen tokens appears.

## Left unpursued; gaps; conduct
Unpursued: Adoptium's API status after 25 Dec; Red Hat CVE pages; PyPI's AdalFlow page; ReversingLabs and Sonatype annual reports; pymilvus 3.0.7 release notes; Proxmox CVE (scout 2). Gaps: RubyGems undated; SafeDep walled; no Ansible root cause; holiday week.

Conduct: each fetch gated immediately before it. The forum body (keep_body false) was held briefly in the scratchpad and deleted. Opened pages printed an indicator, hashes and collection names to the console; none retained here. No listed host visited, no code run, no credentials read, no study outcome looked up.
