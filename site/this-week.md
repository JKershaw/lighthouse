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
today: 2026-12-24 | Unreviewed: CISA, the US cybersecurity agency, has added an assessment to the public record of a Linux flaw that Anthropic says its model wrote an exploit for. It marks exploitation "none", not proof nobody has tried, and says attacks could be automated.
items:
- 2026-12-24 | lighthouse | front | decision | Our six-week look at [who controls armed robots](investigations/physical-authority.md) has ended as planned, and the question now rests. In November, none of the public sources we could read said who decides, in practice, when a robot may use force. The final record hasn't finished its reviews, so what we published then stands unchanged.
- 2026-12-23 | lighthouse | front | We corrected [our account of how two security fixes spread](articles/a-week-after-two-fixes.md), one for PHP and one for Node.js, two widely used tools for running websites. About three in ten of the requests that Node.js's download site counts are for header files, which tools use to build add-ons, not for copies of Node.js, and it was wrong to say Python's downloads were counted in the same way. No published figure changes, but how far those files move Node.js's shares isn't known.
- 2026-12-23 | lighthouse | We corrected our [map of who watches the internet](articles/who-watches-the-internet.md): at least 14 of its 48 public instruments, such as archives, scanners and catalogues, draw on another one in the list, not 11, so it holds fewer separate views of the internet than we first thought. The rest of the map stands.
- 2026-12-22 | lighthouse | front | PyPI, the public registry where Python's libraries are published, says that until 24 August 2026 its download log also counted requests for small files that only describe a package, so our counts of PyPI downloads from before that date are too high, and we've put dated notices on the pieces that use them. How far that moves the shares we published, and so our findings on how soon a new version makes up most downloads, isn't yet measured. [What the log counts](studies/LH070/LH070.md)
- 2026-12-18 | lighthouse | PyPI's download logs recorded fetches of all eight packages that Island, a company that sells a browser product, reported as malicious on 2 December, including the four Island lists as removed, as late as 16 December, the last day we counted. From PyPI's public code and configuration, read on 22 December, we take each fetch to mean, most likely, that at least part of a file was sent, not that anyone installed it, which fits with the four having been removed, since in the code we read removal takes a package out of PyPI's index but doesn't delete its files. [Our record](studies/LH066/LH066.md)
