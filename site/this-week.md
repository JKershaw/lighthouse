<!--
This file is the front page's "This week" block (read by site/lib/front.js,
thisWeek; shown by site/_includes/home-this-week.njk). It is kept here, in one
place, by the scheduled run at its editor's step (schedule/runner.md, step 7),
and by any session that releases, opens or decides something a returning
reader should hear about.

Each time you update it:
1. The week is worked out by the build: the seven days ending on the day it
   builds. Items dated outside it are not shown, and with none inside it the
   block is hidden, so there are no dates to set. Old items may be dropped.
2. `node site/content-check.mjs` checks the file's format (and
   site/learned.md); it reports and never blocks a deploy.
3. Add one item for each thing since the last update that a returning reader
   would want: a piece or essay released or corrected; an investigation
   opened or closed; a study begun (its brief fixed) or answered; a keeper
   decision that changes what Lighthouse does; an outside event Lighthouse
   follows. Not routine reads, checkpoints that change no account, or process.
4. Write each as `- YYYY-MM-DD | reported | sentence` for something others
   published (say who, link their own page so a reader can see their words,
   and link our record of it where we keep one), or
   `- YYYY-MM-DD | lighthouse | sentence` for our own work (link the page).
   Link a study by its brief or record as usual: the build sends the reader
   to the study's own page, which opens in plain words, and adds a short
   link to its investigation, so don't add either yourself. Link each item
   to its study or investigation wherever it has one: the front page's
   investigation cards show their newest linked item as "Latest".
   One or two plain sentences in Markdown, repository paths from the root.
   No internal codes (no LH, P, R or L numbers, row ids, step numbers or file
   names in the text), British English, no em or en dashes, no figure that is
   not in a released piece or the cited source, and no claim in our voice that
   harm is happening or that a named system is compromised.
   Write for a person, not an agent (the keeper, 13 November 2026): lead
   with what happened and why a reader might care, and keep any caveat to
   one short clause; the formal limits are in the page you link.
5. Newest first. Keep every item dated within the week, however many: the
   This week page is the whole week (the keeper, 18 November 2026; the
   earlier cap of six items dropped things from the middle of the week).
6. Pick the front page's three (the keeper, 18 November 2026): mark the
   items a returning reader most needs, so a busy day doesn't push the
   week's biggest news off the front page, as `- YYYY-MM-DD | kind | front |
   sentence`. At most three count; unmarked places go to the newest items.
   Review the picks at every update: drop the mark from an item a newer one
   outranks, and from any item about to leave the week.

The block shows no finding. Whether the editor may change it without review is
the gate's decision on proposals.md P-0018.
-->
title: This week
today: 2026-12-15 | Unreviewed: PyPI's robot check again kept us out of the eight reported packages' pages, and those daily reads have now stopped; the third read of Amazon's report of agents finding and using an unknown flaw closed that study's collection.
items:
- 2026-12-15 | lighthouse | front | Hugging Face now reports as disabled all five model repositories a security firm called malicious in late November. Their download counters had not moved in two weeks of daily reads, and we read that, after seeing the counts, as making "no longer served" the likelier reason, on the untested assumption that the counters were still being updated; Hugging Face doesn't say what disabled means for serving or counting, or when it happened. [Our answer](studies/LH063/LH063.md)
- 2026-12-15 | lighthouse | Our [piece on the web's rules for robots](articles/rules-for-robots.md) now carries later evidence: a later week of our own requests, judged by rules fixed beforehand, broke robots.txt twice in 1,649 requests, against 97 times in 3,497 on the evening the piece began with, mostly because the collector behind most of those made no requests that week, and by all our rules together the share breaking one was no lower.
- 2026-12-15 | lighthouse | Our keeper settled several open questions. The PHP account stands as released, since PHP has still published no advisory for the flaw a revision of it was waiting on; our watch of armed ground robots rests after its closing check on 24 December; and the daily reads of the reported PyPI packages' pages stop, while their download counts go ahead. [Software updates](investigations/software-updates.md) and [physical authority](investigations/physical-authority.md)
- 2026-12-14 | lighthouse | front | The Linux flaw Anthropic says its model wrote an exploit for was still not on CISA's list of exploited flaws in the list's 11 December edition, which says nothing either way about attacks, and its exploit-prediction score, a forecast rather than a report of attacks, fell on 11 December for the first time in the 59 days we hold, to 81.64 per cent from 86.66, something we noticed only after seeing the values. Every affected Ubuntu release and Debian's security channels had a fix by late November. [Our answer so far](studies/LH036/LH036.md)
- 2026-12-08 | reported | Ukraine's Ministry of Defence said on 8 December that its ground robots carried out 31,769 logistics and evacuation missions in November and 203,019 from January to November, and now gives October three fewer than its notice of 6 November did, without saying why. These are the ministry's own counts; like its earlier notices, it doesn't say whether any mission was armed or how the robots were controlled. [The ministry's notice](https://mod.gov.ua/en/news/ukraine-ugv-missions-200000-2026) and [our study of armed robots and human control](studies/LH050/LH050.md)
- 2026-12-08 | lighthouse | We've started a study that waits for the next npm worm wave. From 8 December to 31 March 2027 we'll check the public malware records once a day, and if a new wave appears, we'll apply the choices our earlier study of past waves made only after seeing its counts, fixed now in advance, and count how many publishing accounts put out its poisoned versions; if no wave comes, those earlier readings stay untested. [Our study](studies/LH068/brief.md)
