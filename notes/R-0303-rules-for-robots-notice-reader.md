# R-0303: reader review of the later-evidence notice on "rules for robots", stage one

Read on 15 December 2026 by a review agent (Opus 5.5): articles/rules-for-robots.md (version 1.1, whole) and articles/short/rules-for-robots.md (whole). README.md has no section headed "Current focus" (its headings run The watch, Findings, Essays, The map, The longer investigation, What Lighthouse is, Where things are), so none of the front page was read. Nothing else was opened.

## What a reader would believe, written before reading the record

**Finding, said back.** Robots.txt and its relatives are mostly unenforced requests. On 8 November 2026, 113 of 3,497 of Lighthouse's own requests broke a rule fixed in advance, 85 of them from one collector that read no robots.txt. In a later week, 16 to 22 November, only 2 of 1,649 broke robots.txt and 53 broke some rule. That fall is mostly because the audits covered different requests, not because Lighthouse improved.

**Observed.** Logged requests in each window, and verdicts against pre-fixed rules: 97 robots.txt breaches on 8 November, 2 (or 3 with Anthropic's names) in the later week. Also 40 Crawl-delay breaches (27 by the page-to-page reading) and 150 requests whose User-Agent is unknown.

**Explained.** The 85 came from a collector that was idle in the later week. The 11 "wall-return" breaches belong to a class defined after the requests were seen. Leaving out the 85 gives 12 of 1,190 against 2 of 1,649, a comparison chosen post hoc.

**Caused.** A reader may still take the shared robots.txt tool to have helped, since no request through it broke robots.txt. The notice says it does not measure that.

**Limits a reader would notice.** The later week has no transcripts, so one-off reads are missing. The robots.txt copies differ between the audits, and the 1,649 is a floor. The short form has no notice, and its Corrections line reads "None yet". The notice does not say what the 53 compare to on 8 November (113).
