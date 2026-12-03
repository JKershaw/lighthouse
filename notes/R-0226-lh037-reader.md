# R-0226: reader review of LH037, stage one

Reader-and-inference review of studies/LH037/LH037.md, version 0.2 (3 December 2026), lines 1 to 31 only (title, header, In short, Answer). Written by a Claude Code subagent on Claude Opus 5.5, 3 December 2026, before reading the rest of the record.

## What a reader would believe, written before reading the record

**Principal finding, said back.** Of the 20 vendors with the most exploited-flaw listings, only about a third (7) said anything we could find about October's two emergency PHP flaws by 3 December, or 4 of 17 if you drop the three that early reports had already named. Those that spoke mostly did so on PHP's release day, and almost none say which PHP version their products run; only Google did, and some of its products run PHP versions that will never get a fix.

**Observed.** Which vendors' channels carried a statement, which had none, and which couldn't be read (6) or have no channel (2); the dates vendors put on their own statements and fixes; Google's named branches, including a withdrawn release note; Palo Alto's advisory saying exploitation was seen.

**Explained.** Little. A reader would take it that unreadable channels are unknowns, not silence, and that the panel was picked by exploitation history, so 7 of 20 isn't a rate for vendors generally.

**Caused what.** No cause is claimed. A reader might still drift towards "most vendors stayed quiet" or "vendors don't disclose their PHP version" as behaviour, though the text says it can't say why anyone did or didn't publish.

**Limits a reader would notice.** Microsoft's empty answer could count either way; Fortinet's and Synacor's classes were set after outcomes were seen; fix dates are often ceilings or undated; the PAN-OS PHP 8.0.30 figure is a third party's, not the vendor's; nothing is said about exploitation, installs or device counts; the record isn't yet rechecked or reader-reviewed.

A point a reader may stumble on: the In short says "two emergency PHP flaws" while the title says "the PHP flaws", and "day 0" against a signature date of 20 October Pacific needs a second look.

## Stage two: against the record

Read: all of studies/LH037/LH037.md (0.2), brief.md and its amendments, the record's tables, the D-Link and Cisco retained bodies, the investigation page's mention of the study and programme.md's Next. Same model, same day. The calculation I kept is [r0226_dlink_headings.py](../studies/LH037/review/r0226_dlink_headings.py), with its [output](../studies/LH037/review/r0226_dlink_headings_output.txt). Stage one's question about Palo Alto is answered: 10:21 PM PT on 20 October is 05:21 UTC on 21 October, so day 0 holds.

**What the round establishes.** Most of what the reader takes away is supported: the counts per read, the panel and stratum split (7 of 20, 4 of 17), and unreadable channels treated as unknown. Five first-publication dates fall on day 0 by the vendors' own clocks. Google alone names branches in what was read, and some of them get no fix. The record claims no cause, so the measurements can't be right while a causal story is wrong. What can be wrong is how two summary passages classify and generalise. One caveat: "first published" is the date the document first went up, not the content we read. Cisco's 1.0 of day 0 was an "Interim" release, and the body's revision history records that, so a day-0 statement may have said only "investigating".

**Material claim problems.**

1. *D-Link counted as affected and fixed.* Passage: LH037.md Answer, "Cisco, Google, Fortinet, Oracle, D-Link and Palo Alto Networks, each in an *affected* class", and "D-Link reported remediation of its own portal on day 20"; Findings 1 and 3 class it *affected, fixed for all listed*. Evidence: data/read-*/d-link__SAP10524.raw.gz (same at all seven reads, r0226 output). D-Link's hardware and its applications are headed "Not Affected". The portal "previously utilized a PHP-based architecture" and sits under "Emergency Risk Mitigation Completed". The measures it names are WAF rules, while the PHP components are "progressively" being replaced "by the end of November 2026". The record calls Palo Alto's signature coverage "a mitigation, not a fix". By that same standard, D-Link's step is a mitigation, and only on a service D-Link runs, not on a product it sells. A reader leaves believing D-Link said its products carry the flaw and fixed it. Resolution: in the Answer, say that D-Link says its products are not affected and reports mitigation on its own portal, with the PHP being replaced. Either reclass D-Link (for instance, affected with mitigation only, or no fix), or keep the class but label it Lighthouse's reading in the Answer, and drop D-Link from "first fix" lists. The 7 and 4 counts don't change.
2. *"No other vendor... states one" is wider than the reads.* Passage: Answer, "no other vendor on the panel or in the named stratum states one for any product". The In short says "only Google said in words which PHP versions". Evidence: Findings 1 and Limits. Eight panel vendors were unreadable or had no route. Linked documents (Oracle's patch documents, Fortinet's patch pages, Cisco's CSAF and bug pages) were not opened. Resolution: "in the statements our routes reached (linked pages unopened; eight vendors unread)".
3. *Silence read as silence about exposure (borderline).* Passage: the In short sets "Many companies ship their own copy of PHP" beside "5 had none we could find". Evidence: brief, The panel: chosen by exploitation, "not vendors known to ship PHP". Android's route is a bulletin index only (Limits). The caveat is in the Answer but not the In short. Resolution: add one clause there, that a vendor with no statement may ship no PHP at all.

**Readability.** (a) "The 20 companies": Linux, Apache, Android and Roundcube aren't companies, so say "vendors". (b) "Most statements came on PHP's release day" should read "were first published on". (c) The Answer's 200-word "How fast" paragraph would read better as a short list per vendor.

**Next step.** The study measured statements, not explanations, and it is closed. More collection can't separate anything it raises. The right moves are to fix the three passages above and send them to the fresh recheck. After that, put the two candidate lines for the PHP account into its revision, with line 1 narrowed as in problem 2, and let the study rest. A run of LH037 alongside LH032 would set two instruments on different clocks side by side. It can't tell anyone why vendors published when they did, so it isn't worth a brief unless the PHP account's revision needs it. The November CVEs belong to that revision.

**Disclosure.** Version 0.2 clears the combined disclosure check. Everything in it comes from vendors' public advisory channels. It has no exploit mechanics, lists no exposed hosts and identifies no anonymised party, and the joins it makes add no uplift.
