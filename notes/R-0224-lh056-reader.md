# R-0224: reader review of LH056 (stage one)

Reader: a reviewer subagent in Claude Code, Opus 5.5 (claude-opus-5-5), 3 December 2026. Read only lines 1 to 24 of studies/LH056/LH056.md (header, In short, Answer).

## What a reader would believe, written before reading the record

**Principal finding, said back.** Two releases of a Python package called agent-framework, which three security firms say carried a stealer for AI keys, were each the newest version for only minutes on 17 November. PyPI's logs count a few hundred fetches of each that day (266 and 161) and a couple of hundred more over the next fortnight. Per hour of being newest they look far busier than ordinary releases, but most of that comes from fetches that aren't by package installers. Counted by installers only, the first release still edges past every ordinary one, on 42 fetches; the second doesn't. Nothing later was fetched by an installer.

**Observed.** Fetch counts in ClickPy's copy of the logs, by day and by client type; the same counts on two reading dates.

**Explained.** The big all-fetch excess is put down to a roughly fixed per-release volume of non-installer fetches (browsers, scripts, unnamed) being divided by very short windows, which inflates a per-hour rate. The reader sees this is labelled post hoc and untested.

**Caused.** Nothing causal is claimed. A reader would not conclude anyone was infected or that the attack spread; "faster" is a label from a pre-set rule, not evidence of uptake by victims.

**Limits a reader would notice.** A fetch isn't an install or a victim. The "faster" reading rests on 42 fetches and would flip with three fewer. Post-quarantine fetches can't be separated. Four days are unknown. The maliciousness is the firms' account, untested. The jargon ("clocks", "gap rule", "the pair", "band") is hard to follow without the brief, and "faster" may read as stronger than it is.

## Stage two: against the record (version 0.2), its brief, data and analysis

Read on 3 December 2026: all of studies/LH056/ (record, brief, sources, closure checkpoint, scripts, analysis, data listing, review/), investigations/software-updates.md (its LH056 line), programme.md's Next (its LH056 mentions) and studies/LH040/LH040.md (header and Answer). No network fetch. Calculation: studies/LH056/review/r0224_check.py, output in studies/LH056/review/r0224_output.txt (reads only analysis/m3_index.csv).

### What the round establishes

The counts are sound and reproduce: 266 and 161 day-0 fetches, 237 on the ten counted later days, none by an installer after 17 November, unchanged between both reads. The pre-set rule gives "faster" for 1.26.1 and makes no reading for 1.26.2 or the pair. So the measurements are right, but the record's reading only partly holds. The very large all-fetch excess is mostly a method artefact, because a roughly per-release volume of non-installer fetches is divided by minutes. The record says this, but only post hoc. "Faster" for 1.26.1 rests on a margin of a few fetches. My stage-one reader got the hedges, but would still come away thinking the case versions were really fetched faster per hour.

### Material claim problems

1. **The opening presents the all-fetch excess as a fact about speed.** LH056.md line 14: "far more per hour as the newest release than any of thirteen ordinary releases, but most carried no installer name or a browser's or a scripting library's". Evidence: summary.txt, post hoc block. Non-installer day-0 fetches were 224 and 153 for the case versions, against 221 to 450 for ordinary releases whatever their hours as newest (221 for 1.15.0 at 0.63 h). That is about one release's ordinary volume, not a high rate. The "but" reads as a caveat about who fetched, not as a sign that the index overstates. Resolution: say that the per-hour index was far higher, and that this came mostly from clients outside installers, whose counts were about what any release draws on its first day, so the index overstates the excess. Keep the post hoc label.

2. **The margin behind "faster" is missing from the opening, and so is one alternative.** LH056.md line 14: "the first still sits above every ordinary release, on 42 fetches ... the rule fixed in advance calls the first 'faster'". Evidence: r0224_output.txt. To exceed the comparison maximum, 1.26.1 needs more than 39.19 installer fetches on Aikido's clock and more than 36.39 on StepSecurity's. It had 42, a margin of 2.8 and 5.6 fetches. The record (line 22, Limits) gives this margin and names time of day as an alternative. It does not name one actor's handful of pip fetches as an alternative. That could be the uploader checking the upload or an analyst using pip by direct address before the logs' day ended. Such fetches can't be separated (brief, Clocks), and a few would close the margin. Against this, and post hoc: no installer fetch appears on any counted later day. Also, the two comparison releases that were also newest only late in the evening scored low on the installer basis (1.15.0 at 0.0611, 1.24.0 at 0.1457). So the alternatives are not shown, only not excluded. Resolution: in the opening, say that "faster" clears the highest ordinary release by three to six fetches, which a single tester or analyst could make. Say it is the rule's word, not evidence that users took the release up faster. Add the single-actor alternative to Limits.

3. **The closure checkpoint's opening says in Lighthouse's own voice what the brief only attributes.** checkpoints/2026-12-03-closure.md, In short: "the two poisoned releases of Microsoft's agent-framework package". The brief ("The event", "Whose project") says maliciousness is the firms' and OSV's account, and that "Microsoft's" is declared metadata, "not Lighthouse's finding". The site leads each study page with these openings. Resolution: change it to "the two agent-framework releases that three security firms report as malicious".

The investigation page's line and programme.md describe only the brief, which is consistent. The record's side-by-side with LH040 matches LH040 version 1.1 (0.68 times the median, 17th of 18).

### Readability

- In the opening, "237 more fetches" may read as the files still being served after quarantine. Add the record's own qualifier: these are log lines, and whether a file was served wasn't checked.
- Say "PyPI's two reported quarantine times" or "the two reported clocks" once, in place of "under both clocks" (line 20), for a reader who hasn't seen the brief.
- In line 20, the pre-set rule's reasoning (bases, condition (b), the floor) is dense. One plain sentence would help: "the rule makes no reading where counting all fetches and counting installer fetches disagree".

### Next step

Stop collecting for this case, and finish the recheck after these changes. Then put the case on the investigation page as a line, with the series description beside LH040, LH049 and LH053. That description should give each case's rank, ratio and band, as LH040's record asks, and the margin in fetches. No more reading of this case can tell in-window installer fetches from post-quarantine or single-actor ones. That needs a time per download. ClickPy's tables as read give only a date, and the brief excludes BigQuery. So waiting adds nothing.

The question worth carrying forward is about the instrument, and I'm challenging the brief here. The per-hour index scales every fetch linearly by hours as newest. The evidence suggests part of a release's day-0 volume is per-release, not per-hour, and that bias grows as the window shrinks to minutes. It affects LH040's reading too. A new brief should test this on releases of packages it hasn't read, before any per-hour index is used on a window of minutes again. It could also consider a fixed-window or installer-only count in its place. The record already proposes this but files nothing. File it as a proposal.

### Disclosure check

Version 0.2 clears the combined disclosure check, read with what is already public. It gives aggregate fetch counts and client categories only, and the payload's behaviour at a reader's level, attributed. No indicator, endpoint, account or reconstruction detail is retained in the record or in this note.

## Resolution, by the driving session (3 December 2026)

Record taken to 0.3. Problem 1 accepted: the In short now says the per-hour index overstates the all-fetch excess and that the non-installer fetches were about one ordinary release's first-day volume. Problem 2 accepted: the In short gives the margin (three to six installer fetches) and says "faster" is the rule's label, not evidence of faster uptake; Limits adds the single-actor alternative with the evidence against it, labelled post hoc (two comparisons). Problem 3 accepted: the closure checkpoint's opening now attributes "poisoned" to the security firms and "Microsoft's" to the package's metadata. Readability suggestions not applied in this round (the record's opening is already long; "both clocks" is defined in the Answer). Next step: collection stays closed; the method challenge is filed as proposal P-0066 for the horizon sweep to gate. A line on the investigation page follows the recheck.
