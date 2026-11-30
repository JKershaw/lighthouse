# R-0194: recheck of what was written into LH031 version 1.0 to resolve the reader review R-0193

**In short.** A fresh agent reread every change the driving session made to studies/LH031/LH031.md in answer to the reader review R-0193, against the retained files those changes cite. The figures, quotations and hour arithmetic hold, both time-zone readings and the inference label remain, and nothing implies a fixed build did or didn't exist when Dream Research says devices were rooted. Three small wording corrections were made; verdict: cleared.

Rechecker: a Claude Code subagent (Opus 5.5), 30 November 2026, one reading as AGENTS.md step 4 asks. No network request, no commit, schedule/due.csv not edited.

## What was read

- `git diff 24dd16b 97bc78e3 -- studies/LH031/LH031.md` (the resolution's changes) and R-0193 in full, including its "Resolution, by the driving session".
- studies/LH031/review/r0193_csaf_bounds.py, rerun as `python3 -I studies/LH031/review/r0193_csaf_bounds.py studies/LH031/data/vendor-2026-11-30T1418Z`: output identical to the retained r0193_csaf_bounds.txt (diff empty). Note: the script needs the directory argument its docstring gives; run without it, it fails.
- data/vendor-2026-11-30T1418Z/advisory.raw and csaf.raw; the Threat ID 543004 sentence was also counted in all nine vendor reads' advisory.raw (one occurrence each).
- data/criteria-2026-10-30T1148Z/webfetch.md and checkpoints/criteria-2026-10-30.md.
- CVE-2026-46300's entry in data/read-2026-11-30T1418Z/feed.raw (and its first appearance at read-2026-10-29T0634Z).
- notes/R-0044-php-compromise-reader.md and notes/php-leads-2026-10-30/leads.md.

## Checks

1. **Hour arithmetic, independently.** Revision 9 stamp 2026-10-24T22:25Z minus Dream's last dated step 24 October 11:35 UTC: 10.83 h as UTC, 17.83 h with seven hours added (PDT). Dream's first dated step 23 October 18:14 UTC minus revision 6 stamp 2026-10-22T20:45Z: 21.48 h as UTC, 14.48 h as PDT. The record's 10.8, 17.8, 21.5 and 14.5 hours are right.
2. **Revision summaries.** Revision 6: "Added estimated availability dates (ETAs) for hotfix releases across supported PAN-OS versions." Revision 9: "removed the ETA for 10.2.18-h13, 11.1.16-h4 and 11.2.10-h16 as these versions are released". 20 builds in total have estimates removed, the last at revision 16 (29 October 16:54). No ETA values appear in the retained advisory or CSAF, so "their values weren't kept" holds.
3. **Workarounds and Mitigations quotation.** Exact against the page text: "Customers with Frontier Virtual Patching (ATP Plus) on PAN-OS 12.2.4 and later versions received advance coverage, released via Threat ID 543004, which was released at 10:21 PM PT on Oct 20." 22:21 PDT on 20 October is 05:21 UTC on 21 October (daylight time ran until 1 November), before Dream's first dated step. The Threat Prevention sentence gives Threat IDs and content versions 9162, 9163, 9164 and no dates, as the record says. "Will be fixed in the upcoming releases of PAN-OS" is present.
4. **Time zones and labels.** Both readings of the stamps, and "that the stamps are Pacific daylight time is our inference, which the vendor doesn't state", remain in Findings 4; the Answer says "25 October if the stamps are Pacific time, as we infer". The 23 and 24 October date set for Dream and "late October at the latest" in the In short fit both readings.
5. **No implied existence or absence of a fix.** Findings 4, the Answer and the In short all say ceiling only, no earliest time, and that the readings don't settle whether a fix or mitigation was available. The old "records no build as released before Dream's last dated step" is gone from the body; it survives only as quoted history in Corrections. "A gap that short can't rule out" is true, though any ceiling, however long the gap, gives no floor; left as written.
6. **Guidance quotations.** "honeypot detections and malware activity" and "internally tracks unconfirmed reports until more evidence emerges" are exactly as in the model's rendering (webfetch.md line 60), and the record keeps "as rendered". The honeypot clause of the criteria stays marked as paraphrase.
7. **CVE-2026-46300.** dateAdded 2026-10-28; the quoted sentence matches the shortDescription exactly.
8. **Dream.** Report dated 26 October (leads.md), "three of them were in a US government-affiliated environment" (leads.md), dated steps 23 October 18:14 to 24 October 11:35 UTC on one network's devices (R-0044 M2 and its resolution). Attributed throughout, its evidence unpublished and unseen.
9. **No Lighthouse claim of compromise.** Every compromise statement is attributed to Dream Research, Palo Alto Networks or Unit 42; the Palo Alto paragraph still ends that Lighthouse makes no claim of compromise.
10. **In short.** Plain, no internal codes; its absolutes ("at any read", "by a single byte", "the only new statement") carry the 31 reads from 23 October to 30 November or the nine reads from 2 November.
11. **Forensic-triage gloss.** "An instruction to the agencies CISA directs, not a finding" agrees with the entry's requiredAction and the record's Limits; the guidance as rendered doesn't define the flag, which Findings 3 already says.
12. **Style.** British English; no em or en dashes in the added text (the two in the file are a hash ellipsis and older text, neither prose dashes in the changed passages).

## Changes made (all in the Answer's "What a listing is")

1. "the commercial intelligence and unconfirmed reports CISA's guidance mentions, as rendered" became "the commercial threat intelligence CISA's guidance mentions, as rendered, or reports it tracked as unconfirmed until more evidence emerged". As rendered, the guidance says CISA tracks unconfirmed reports *until more evidence emerges* and "only adds verifiable information"; listing unconfirmed reports as a basis in their own right misread it.
2. "rooted Palo Alto firewalls" became "rooted Palo Alto firewalls and management servers": Dream's 25 servers were PAN-OS firewalls and management servers (leads.md), and "three of them" refers to the servers.
3. CVE-2026-46300's statement "cites no source" became "cites no source for it (the entry's links are to kernel fixes, CISA's directive pages and NVD's record)": the entry does carry links, none of them for the chaining statement.

On clearing: the header's version line, the In short's last sentence, the Answer's status line and a new Corrections entry now say the record has been checked against the data, read for how it reads, and rechecked.

## Verdict

**Cleared.** The three corrections are wording; no figure or conclusion changed. The text before the recheck is at commit 97bc78e3.
