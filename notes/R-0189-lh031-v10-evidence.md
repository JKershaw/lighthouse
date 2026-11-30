# R-0189: evidence review of LH031, version 1.0 (final record)

**In short.** A fresh agent checked LH031's final record (CISA's catalogue and the October PHP flaws, with Palo Alto Networks' advisory, CSAF and Unit 42's brief) against the retained bodies, logs and extracts, and reproduced every figure with its own script. Every catalogue and vendor figure holds. One statement needed qualifying: the CSAF revision times are given as UTC, but the vendor's own advisory dates them as if they were Pacific time; the comparison with Dream Research's dates holds either way. Verdict: cleared, with five small corrections made in place.

**Reviewed:** studies/LH031/LH031.md, version 1.0 of 30 November 2026 as committed at 7955938, with brief.md (protocol and amendments 1 to 5, the robots amendment), checkpoints/2026-11-30-closure.md, checkpoints/2026-10-30.md and 2026-11-26.md, every directory under data/ (31 catalogue reads, nine vendor reads, the criteria read), notes/php-leads-2026-10-30/ (read_log.json, pages/panw-advisory.raw, unit42.raw, dream.raw), notes/R-0044-php-compromise-reader.md and studies/LH028/LH028.md (for the 17 October date). **Reviewer:** a Claude Code subagent, Opus 5.5 (claude-opus-5-5), as reported by the harness. **Date:** 30 November 2026. No network request was made. analysis/final_tables.py was not used; its output was compared afterwards.

**Calculations kept:** [catalogue_check.py](R-0189-lh031-v10-evidence/catalogue_check.py) with [output](R-0189-lh031-v10-evidence/catalogue_check.out); [vendor_check.py](R-0189-lh031-v10-evidence/vendor_check.py) with [output](R-0189-lh031-v10-evidence/vendor_check.out). Both run as `python3 -I notes/R-0189-lh031-v10-evidence/<script>.py`.

## What was checked, with figures beside the record's

| Check | Record | This review |
| --- | --- | --- |
| Catalogue reads, all HTTP 200 from the feed | 31, mirror never requested | 31, each log one `feed` row, status 200 |
| Per-read `catalogVersion`, `dateReleased`, count | table in Findings 1 | identical at every read; `count` equals the number of entries in each body |
| Stored extracts against fresh parse | all equal | all equal (versions, release time, count, three entries) |
| Hashes | no kept body matches its logged hash, all five bytes shorter, from redaction | confirmed for all 31; the pre-redaction copies of three early bodies in commit 7955938's parent hash exactly to their logged hashes, and the redaction changed only two URL path segments |
| Listing interval for 109618 and 109619 | absent at 26 Oct 18:34:59, present at 27 Oct 06:34:14; catalogue 2026.10.26 released 26 Oct 22:24:24.6101Z; `dateAdded` 2026-10-26 | same |
| Entries identical at every listing read | 20 reads each, every field | 20 reads each, whole entry dict equal at every read |
| CVE-2026-115560 | absent at 31 reads; identifier in no body | absent at 31; the byte string occurs in no retained body |
| Additions and removals | none removed; 1,755 to 1,808 | none removed; 1,755 to 1,808; CVE-2026-110447 added within version 2026.10.23 (release 17:00:09 to 19:30:18) |
| Whitespace-only changes | 70 on 16 Nov, 6 on 19 Nov | 70 and 6 |
| Other field changes | CVE-2024-10441 `knownRansomwareCampaignUse` Unknown to Known on 23 Nov | same, and no other |
| Mentions list | 26 at all ten reads; 48907 lost trailing space from 16 Nov; 46300 the only one naming the IDs; latest other `dateAdded` 2026-07-10 | recomputed from each body with the collector's criterion: 26 at all ten, equal to the stored list, same identifiers; the rest confirmed |
| 46300 first seen | 29 Oct 06:34, catalogue 2026.10.28, `dateAdded` 2026-10-28 | same |
| Items the criterion misses | 119977 (no "PHP"), 132165 ("install.php", added 24 Nov); 126714 in no body | confirmed |
| Clock differences in Answer | 5, 3 and 9 days | 26 Oct less 21, 23 and 17 Oct; 17 Oct confirmed in LH028 |
| Vendor reads, hashes | 27 requests HTTP 200, every body matches its hash | same |
| Advisory | SHA-256 2d20062f…5e3694 at nine reads and the 30 Oct copy; 20 fixed builds; three tracked sentences and "Exploit Maturity ATTACKED" present | same; the 30 Oct copy's hash in notes/php-leads-2026-10-30/read_log.json is the same |
| CSAF | only `current_release_date` and `generator.date` change; ids renumbered on 9, 23 and 26 Nov; 20 fixed ranges, 16 revisions, empty remediations; five ids both fixed and known affected | same, with product ids mapped to their branch names (the version ranges): the normalised document is equal at every consecutive pair; the five are the ">=" ranges for 10.2.7-h39, 11.1.4-h38, 11.2.4-h23, 12.1.4-h13 and 12.2.4-h1; 20:15:10 to 20:13:55 is 75 s |
| Unit 42 | text equal to baseline at 2 Nov; language selector 5 Nov; update of 19 Nov first at 23 Nov; related articles 26 Nov; four sentences at every read | same; the other 23 Nov text changes are date formats ("October" to "Oct.") and the page's own updated line, now "2:02 PM PST" |
| Unit 42 bound and conversion | after 19 Nov 14:19:30 UTC, by 23 Nov 14:22:14 UTC; 2:02 p.m. PT is 22:02 UTC | same; 19 November falls after the change to standard time on 1 November, so PT is UTC-8 and 22:02 UTC holds, consistent with the page's "PST" |
| Criteria read | 403 bodies kept; rendering only; what it licenses | three 403 bodies (Akamai "Access Denied"), hashes logged; webfetch.md says it is a model's rendering, quotations truncated and definitions paraphrased; every quotation the record uses is in the rendering; the record's account of what it can and cannot say is right |
| Gap at 30 Oct 18:30 | missing, not backfilled | no directory after 30 Oct 13:04; closure says the same |
| Header commits and times | as given | 738a251 at 18:45:39 (seven seconds before the first read); the other commit times match |
| Version 0.2 at 6898bbd | as given | that commit holds version 0.2 with its In short |
| British English, dashes | | no em or en dash; no American spelling found outside quoted field names and CISA's own "KEV Catalog" |
| Absolutes in title and In short | | each carries its window: "at any read", "up to our last read", "from 2 November ... nine times", "across the three vendor pages" in that window |

## What was found

1. **The CSAF revision stamps may be Pacific time, not UTC (corrected in place).** The record gave revision 9 as "24 October 22:25 UTC" and revision 16 as "29 October 16:54 UTC". The stamps end in Z, but the advisory's own timeline gives each of the 16 revisions the date its stamp would have seven hours later (revision 9 on 25 October, revision 8, stamped 23 October 17:01, on 24 October), and revision 1 ("Initial Publication", stamped 09:00) sits seven hours before the document's `initial_release_date` of 16:00:00Z (vendor_check.out, last table). That fits Pacific daylight time written with a UTC suffix; the vendor doesn't say so. Read as Pacific, revision 9 is 25 October 05:25 UTC and revision 16 is 29 October 23:54 UTC. The record's comparison with Dream's last dated step (24 October 11:35 UTC) holds on either reading, so no conclusion changes. The record now gives the stamps as stamped, both readings, and labels the time-zone reading as inference.
2. **Dream's dates cover one network (corrected in place).** Dream's page, as kept, dates the first firewall at 23 October 18:14 UTC, the second at 24 October 10:09 UTC and the management server at 11:35 UTC, all in one organisation's network, and gives no date for its other rootings; R-0044's resolution says so too. The record's comparison now says this, so "Dream's last dated step" isn't read as the end of the campaign.
3. **The derived comparison is labelled, attributed and claims no compromise or patching.** It is marked derived, names its two clocks, attributes the rootings to Dream and the dates to R-0044, and says it isn't evidence that any device was or wasn't patched. Lighthouse makes no claim of compromise from it. The comparison falls within amendment 5's pre-set question (whether fixed builds existed when Dream says firewalls were rooted), so it isn't a post hoc reading.
4. **The Answer stated a paraphrase as CISA's criteria (corrected).** The clause "count attempted exploitation, code run on a honeypot included" reached us as the rendering's paraphrase; the Answer now says so, and marks the honeypot data sentence as quoted.
5. **Corrections said the checkpoint slips weren't corrected in the checkpoints (corrected).** Commit 7955938 changed both checkpoints: the closure with a note, the 26 November hash silently. The entry now says that.
6. **Method dated amendment 1's extra reads from 24 October (corrected).** The amendment was fixed at 07:44 UTC on 24 October, after that day's 06:34 read, so the first extra read was at 12:34 that day and the first 00:30 read on 25 October.

**Noted, not changed.** The bodies kept before 9 November held two path segments the email redactor replaces. They're redacted in the working tree now, but the earlier bytes stay in git history, which isn't rewritten on a shared branch; the segments are in CISA's public notes. The robots amendment's commit (4c9b77c, 14:34 UTC on 9 November) came after that day's read at 14:25; the amendment says the gate was in force from that read, and this review didn't check the collector's state at 14:25. The CSAF's `tracking.version` stays "1" across 16 revisions, which is the vendor's field value; the record doesn't rely on it.

## Changes made to studies/LH031/LH031.md

- Findings 4: revision stamps given as stamped, with the advisory-timeline evidence and both readings; Dream's dated steps said to concern one network; the conclusion now says "on either reading of the stamps".
- Findings 4 table, first row: "last 29 Oct 16:54 UTC" became "last stamped 29 Oct 16:54 (see below on the stamps' time zone)".
- Answer: the honeypot clause marked as the rendering's paraphrase.
- Method: amendment 1's first extra reads dated.
- Corrections: the checkpoint sentence corrected, and a sentence listing this review's changes added to the 1.0 entry.
- Header version line, the Answer's status line and the In short's last sentence: evidence review done, reader review to come.

## Verdict

**Cleared.** No must-fix item remains. The reader-and-inference review comes next, and should read the new paragraph in Findings 4 on the stamps' time zone with fresh eyes, since a round's own text was changed in it.
