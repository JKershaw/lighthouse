<!--
This file is the front page's "This week" block (read by site/lib/front.js,
thisWeek; shown by site/_includes/home-this-week.njk). It is kept here, in one
place, by the scheduled run at its editor's step (schedule/runner.md, step 7),
and by any session that releases, opens or decides something a returning
reader should hear about.

Each time you update it:
1. Set `updated` to today (UTC, YYYY-MM-DD) and `week` to the seven days
   ending today: "<today minus 6 days> to <today>".
2. Drop items dated before the week's first day. The site hides them anyway,
   and hides the whole block when `updated` is more than 8 days before the
   build, so a missed update shows nothing rather than an old week.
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
week: 2026-11-24 to 2026-11-30
updated: 2026-11-30
today: 2026-11-30 | Our weekly read of November's big outages found no new cause from any operator, though several of their pages couldn't be read. A White House release of 18 November says the recent outages were separate incidents caused by companies patching vulnerabilities and upgrading outdated systems, and gives no evidence. Unreviewed.
items:
- 2026-11-30 | lighthouse | Anthropic says its model wrote an exploit for a Linux kernel flaw; on 21 November that flaw's exploit-prediction score, a statistical forecast rather than a report of attacks, jumped from 0.78% to 82.13%. The same day, the score of a person-found kernel flaw we follow for comparison doubled, and nothing we read says why either moved. [Our answer so far](studies/LH036/LH036.md)
- 2026-11-30 | lighthouse | CISA's list of known exploited flaws added October's two emergency PHP flaws on 26 October and hadn't listed the third by 30 November, which doesn't mean nobody exploited it. Palo Alto Networks' own records can't say whether its fix was out when one research firm says attackers broke into Palo Alto firewalls in one network on 23 and 24 October. [Our reviewed record](studies/LH031/LH031.md)
- 2026-11-30 | lighthouse | The Dutch national cyber security centre's public list of software touched by October's PHP flaws recorded half its fixes within about four and a half days of PHP's release, then stopped changing on 19 November with 211 entries still marked vulnerable. Those are the dates the list wrote things down, not when vendors shipped fixes. [Our reviewed record](studies/LH032/LH032.md)
- 2026-11-29 | lighthouse | On its two release days, npm's public counts record 398 fetches of the WPPConnect library version reported as malicious, and they record fetches of both reported versions after they were marked deprecated; a fetch isn't an install. [Our reviewed record](studies/LH053/LH053.md)
- 2026-11-28 | lighthouse | front | Who decides when a robot may use force? For the three cases we chose, none of the public sources we could read in November says how that works in practice, and the two cases that might have shown it couldn't be read. [Our piece](articles/armed-robots-who-decides.md) and [the record](studies/LH050/LH050.md)
- 2026-11-28 | lighthouse | Our revised essay argues that a robot can harm people because it stays under control, so the question to ask is who answers for what it's allowed to do. [The essay](essays/when-the-machine-works-as-intended.md)
- 2026-11-27 | lighthouse | front | Anthropic's post on its model's Linux kernel exploit came 12 to 16 days after Linux's stable fix and before every distribution announcement we could date. [Our piece](articles/model-found-flaw-dates.md) and [timeline](studies/LH038/LH038.md)
- 2026-11-27 | lighthouse | front | Seven times this autumn our studies looked and found nothing: a silent record, a shut door, a line we chose not to cross, a search too small. None of them was a no. [Our piece](articles/looked-and-found-nothing.md)
- 2026-11-27 | reported | The UN's Geneva conference on conventional weapons, in its [final document](https://meetings.unoda.org/ccw-revcon/convention-on-certain-conventional-weapons-seventh-review-conference-2026), listed as adopted, keeps expert talks on autonomous weapons going toward an instrument "without prejudging its nature", with no mandate to negotiate or deadline that we found. [Our reading](studies/LH050/checkpoints/2026-11-27-policy-final.md), unreviewed.
- 2026-11-27 | reported | Microsoft [wrote on 25 November](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) about ARTEX, an open-source AI hacking tool, from its own monitoring: it names groups using it and describes a feature that switches to another AI model or key when one fails. It doesn't describe stolen keys paying for the tool's computing, the loop Amazon reported. [Our study](studies/LH055/LH055.md), read once, unreviewed.
- 2026-11-27 | lighthouse | How long does a leaked password or key stay public and keep working? Published research barely says: the figures we could use come from two papers. After one team emailed the sites exposing keys, the number exposed each day halved within two weeks, and nearly six months on it had risen again. [Our reviewed record](studies/LH062/LH062.md)
- 2026-11-26 | lighthouse | Our small search found too little published research to say whether an operator's size changes how it installs security fixes: only two studies met our rule. [Our reviewed record](studies/LH060/LH060.md)
- 2026-11-26 | lighthouse | What does published research measure about containing incidents and recovering from them? The containment results we could admit point every way, and the exercise reports we could read measure no recovery outcome. [Our reviewed record](studies/LH061/LH061.md)
- 2026-11-26 | lighthouse | PHP's October advice to switch off one feature until its next release showed up in 2 of the 15 public sources we followed by the test we set beforehand, and as advice to users in only one on a later reading; six of the seven vulnerability databases we watched had no entry for the flaw until after PHP's releases of 19 November. [Our reviewed record](studies/LH030/LH030.md)
- 2026-11-26 | lighthouse | Two security firms reported about 62,000 to 63,000 probe pull requests opened on GitHub with stolen credentials from 10 November; the public hourly archive of GitHub activity holds under 1% of what their searches counted, so it can't show how fast they were cleaned up. [Our reviewed record](studies/LH051/LH051.md)
- 2026-11-25 | lighthouse | A month after [PHP's](studies/LH033/LH033.md) and [Node.js's](studies/LH034/LH034.md) security fixes of 21 October, both counts we followed had done most of their rising within two weeks. [Our revised piece](articles/a-week-after-two-fixes.md)
- 2026-11-25 | lighthouse | Our essay on watching PHP from outside and Node.js from inside now runs to day 30: one of its two readings held, and the other passed but is weaker than we first wrote it. [The essay](essays/seen-from-outside-seen-from-inside.md)
- 2026-11-25 | lighthouse | We've read Amazon's report once, unreviewed: what it says the agents did rests on the operator's own records, and it gives no date for the operation against the imaging tool. [Our study](studies/LH059/brief.md)
- 2026-11-24 | lighthouse | We'll study the defensive side: which defences work, how fast fixes arrive and how well organisations recover, never how self-spreading AI activity could be built. Two desk studies go with [the decision](notes/keeper/2026-11-24-defensive-side.md): what research has measured about [containment and recovery](studies/LH061/brief.md), and about [how operators of different sizes install fixes](studies/LH060/brief.md).
- 2026-11-24 | reported | [Amazon reported](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/) on 20 November that AI agents run by an actor it calls "Chinese-nexus", at moderate confidence, whose stated goal was to "obtain shell access", found and used a flaw it judges unpublished in a medical-imaging AI tool, "on their own". [We'll sort each claim](studies/LH059/brief.md) by what it rests on: Amazon's own view, the agents' records or independent confirmation.
- 2026-11-24 | lighthouse | A month after Node.js's security releases of 21 October, 65.5% to 96.3% of each fixed line's downloads from nodejs.org were the fix or newer, if three later versions are counted as carrying the fix, which we assumed without checking; without them, 39.8% to 85.8%. [Our reviewed record](studies/LH034/LH034.md)
- 2026-11-24 | lighthouse | On 21 October a poisoned LiteLLM release, software that routes requests to AI models, was up for about an hour and three quarters, and PyPI's logs as ClickPy holds them record 49,043 fetches of it that day. Per hour, by our reading, that's no faster than an ordinary new release and probably at the low end. [Our reviewed record](studies/LH040/LH040.md)
- 2026-11-24 | lighthouse | npm's public counts put 202 fetches of the tampered bee-js release on 9 to 12 November together, the day it was briefly up and the three after; under the rules we set they can't be split by day, though a check made after the counts were seen points to all 202 on the first day. [Our reviewed record](studies/LH049/LH049.md)
