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
7. Mark a decision about Lighthouse's own work (a pilot rested, a study
   agreed) as `- YYYY-MM-DD | lighthouse | decision | sentence`, so an
   investigation card's Latest line shows it only when nothing else is new.

The block shows no finding. Whether the editor may change it without review is
the gate's decision on proposals.md P-0018.
-->
title: This week
today: 2026-12-22 | Unreviewed: none of the 485 malware records for npm, the JavaScript package registry, that OSV has listed since 8 December matches our fixed worm terms; a worm whose record doesn't call it one would be missed.
items:
- 2026-12-22 | lighthouse | front | PyPI, the public registry where Python's libraries are published, says that until 24 August 2026 its download log also counted requests for small files that only describe a package, so our counts of PyPI downloads from before that date are too high, and we've put dated notices on the pieces that use them. How far that moves the shares we published, and so our findings on how soon a new version makes up most downloads, isn't yet measured. [What the log counts](studies/LH070/LH070.md)
- 2026-12-18 | lighthouse | front | PyPI's download logs recorded fetches of all eight packages that Island, a company that sells a browser product, reported as malicious on 2 December, including the four Island lists as removed, as late as 16 December, the last day we counted. From PyPI's public code and configuration, read on 22 December, we take each fetch to mean, most likely, that at least part of a file was sent, not that anyone installed it, which fits with the four having been removed, since in the code we read removal takes a package out of PyPI's index but doesn't delete its files. [Our record](studies/LH066/LH066.md)
- 2026-12-15 | lighthouse | Amazon's report that an attacker's AI agents found an unknown flaw in a medical-imaging AI tool "on their own", and then used it, rests, for everything it says the agents did and how fast, on one origin: the operator's own platform records, which Amazon says it found open on the internet. No source we read describes the campaign independently, and the flaw's public CVE record was published about an hour after Amazon's post. [Our record](studies/LH059/LH059.md)
- 2026-12-15 | lighthouse | We corrected our [piece dating the fix for the Linux flaw Anthropic says its model wrote an exploit for](articles/model-found-flaw-dates.md): its count of SUSE products with a fixed kernel is a count of entries on SUSE's tracker page, not a share of SUSE systems, and the dates will be read once more between 14 and 31 January 2027, not by 13 January. No date in its timeline changes.
- 2026-12-15 | lighthouse | Our [essay on what the watch would see](essays/what-the-watch-would-see.md) now carries later evidence: the gaps we found in the public archive of GitHub's events continued at other hours from 8 November to 6 December, and the rest of the feed thinned too.
- 2026-12-15 | lighthouse | Hugging Face's own download counter didn't move over 14 daily reads, from 1 to 14 December, for any of five model repositories the security firm Malspark reported as malicious, and when we asked on 15 December, Hugging Face listed all five as disabled, without saying since when. In a check we chose after seeing the flat counts, we read that as making "no longer served" the likelier reason the counts stood still, though Hugging Face doesn't document what disabled means; one more read after 7 January could show whether the counters are simply frozen. [Our record](studies/LH063/LH063.md)
- 2026-12-15 | lighthouse | decision | Our pilot on armed robots and who controls them will end as planned on 24 December and then rest: Lighthouse's keeper decided not to renew it now and expects the question to return, so its closing checkpoint will say what a renewal would start from. [The investigation](investigations/physical-authority.md)
- 2026-12-15 | lighthouse | We've begun a ledger of the accounts that services anyone can use, such as Epoch AI's website and the Wikimedia projects, have published of being reached in 2026 by AI agents, and of whom they say ran them, keeping only what each host says; it counts only hosts that chose to publish, so it can't say how often this happens. [Our study](studies/LH069/brief.md)
- 2026-12-15 | lighthouse | decision | Lighthouse's keeper closed the second arm of our pilot on how an AI model words a developing risk story, which would have put the same questions to an OpenAI model, so whether another maker's model words them differently stays open. [The pilot's record](studies/LH065/LH065.md)
- 2026-12-15 | lighthouse | decision | We've stopped reading PyPI's pages for eight packages the security firm Island reported as malicious, after PyPI's robot check kept us out of all eight at every read since 6 December, so when each stopped being served stays unknown; our count of their downloads from PyPI's logs goes ahead. [Our study](studies/LH066/brief.md)
- 2026-12-15 | lighthouse | Our [piece on the web's rules for robots](articles/rules-for-robots.md) now carries later evidence: a later week of our own requests, judged by rules fixed beforehand, broke robots.txt twice in 1,649 requests, against 97 times in 3,497 on the evening the piece began with, mostly because the collector behind most of those made no requests that week, and by all our rules together the share breaking one was no lower.
