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
today: 2026-12-21 | Unreviewed: CISA's 18 December list of exploited flaws still lacks the Linux flaw Anthropic says its model wrote an exploit for, which says nothing either way about attacks; none of 439 npm malware records OSV listed since 8 December matches our fixed worm terms.
items:
- 2026-12-18 | lighthouse | front | When Island, a company that sells a browser product, reported eight PyPI packages as malicious on 2 December, PyPI's download logs kept recording fetches of all eight, including the four Island lists as removed, as late as 16 December, the last day we counted; what such a logged fetch means for a project said to be removed isn't established, and PyPI's robot check kept us from ever seeing when any of them stopped being served. Apart from a burst on each package's first day in the logs, six of the eight drew a few fetches a day or none, and two drew tens a day on average. [Our record](studies/LH066/LH066.md)
- 2026-12-15 | lighthouse | front | Amazon's report that an attacker's AI agents found an unknown flaw in a medical-imaging AI tool "on their own", and then used it, rests, for everything it says the agents did and how fast, on one origin: the operator's own platform records, which Amazon says it found open on the internet. No source we read describes the campaign independently, and the flaw's public CVE record was published about an hour after Amazon's post. [Our record](studies/LH059/LH059.md)
- 2026-12-15 | lighthouse | We corrected our [piece dating the fix for the Linux flaw Anthropic says its model wrote an exploit for](articles/model-found-flaw-dates.md): its count of SUSE products with a fixed kernel is a count of entries on SUSE's tracker page, not a share of SUSE systems, and the dates will be read once more between 14 and 31 January 2027, not by 13 January. No date in its timeline changes.
- 2026-12-15 | lighthouse | Our [essay on what the watch would see](essays/what-the-watch-would-see.md) now carries later evidence: the gaps we found in the public archive of GitHub's events continued at other hours from 8 November to 6 December, and the rest of the feed thinned too.
- 2026-12-15 | lighthouse | front | Hugging Face's own download counter didn't move over 14 daily reads, from 1 to 14 December, for any of five model repositories the security firm Malspark reported as malicious, and when we asked on 15 December, Hugging Face listed all five as disabled, without saying since when. In a check we chose after seeing the flat counts, we read that as making "no longer served" the likelier reason the counts stood still, though Hugging Face doesn't document what disabled means; one more read after 7 January could show whether the counters are simply frozen. [Our record](studies/LH063/LH063.md)
- 2026-12-15 | lighthouse | Our pilot on armed robots and who controls them will end as planned on 24 December and then rest: Lighthouse's keeper decided not to renew it now and expects the question to return, so its closing checkpoint will say what a renewal would start from. [The investigation](investigations/physical-authority.md)
- 2026-12-15 | lighthouse | We've begun a ledger of the accounts that services anyone can use, such as Epoch AI's website and the Wikimedia projects, have published of being reached in 2026 by AI agents, and of whom they say ran them, keeping only what each host says; it counts only hosts that chose to publish, so it can't say how often this happens. [Our study](studies/LH069/brief.md)
- 2026-12-15 | lighthouse | Lighthouse's keeper closed the second arm of our pilot on how an AI model words a developing risk story, which would have put the same questions to an OpenAI model, so whether another maker's model words them differently stays open. [The pilot's record](studies/LH065/LH065.md)
- 2026-12-15 | lighthouse | We've stopped reading PyPI's pages for eight packages the security firm Island reported as malicious, after PyPI's robot check kept us out of all eight at every read since 6 December, so when each stopped being served stays unknown; our count of their downloads from PyPI's logs goes ahead. [Our study](studies/LH066/brief.md)
- 2026-12-15 | lighthouse | Our [piece on the web's rules for robots](articles/rules-for-robots.md) now carries later evidence: a later week of our own requests, judged by rules fixed beforehand, broke robots.txt twice in 1,649 requests, against 97 times in 3,497 on the evening the piece began with, mostly because the collector behind most of those made no requests that week, and by all our rules together the share breaking one was no lower.
- 2026-12-14 | lighthouse | The Linux flaw Anthropic says its model wrote an exploit for was still not on CISA's list of exploited flaws in the list's 11 December edition, which says nothing either way about attacks, and its exploit-prediction score, a forecast rather than a report of attacks, fell for the first time on 11 December, to 81.64 per cent from 86.66, something we noticed only after seeing the values. Every affected Ubuntu release and Debian's security channels had a fix by late November. [Our answer so far](studies/LH036/LH036.md)
