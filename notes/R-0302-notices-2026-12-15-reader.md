title: Reader-and-inference review of the 15 December 2026 notices (synthesis short form, model-found flaw dates, what the watch would see)
kind: review note
date: 2026-12-15
authors: a fresh reader-and-inference reviewer in Claude Code on Opus 5.5

# Reader-and-inference review of three 15 December notices

Reviewer: a fresh Claude Code subagent on Opus 5.5, dispatched by the driving session; it read nothing of the three texts' earlier reviews. Stage 1 read only articles/where-software-updates-go.md and its short form, articles/model-found-flaw-dates.md and its short form, essays/what-the-watch-would-see.md, and README.md. README.md has no section headed "Current focus"; I read its opening and "The watch" (the section in that place, on the PHP emergency, which touches none of the three texts) and the front-page entries under "Findings", "Essays" and "The longer investigation", which are what a front-page reader meets of these texts. No study, brief, note, programme or investigation page was opened in stage 1, and no network read was made. Nothing in stage 1 raised a disclosure concern under the research safety assessment: the texts describe dates, counts and an invented scenario by its traces only.

## What a reader would believe, written before reading the record

### Synthesis short form (articles/short/where-software-updates-go.md, Correction of 15 December)

Principal finding as a reader would say it back: when a big Python library releases, the new version is about half the downloads within a day or two, which the writers attribute ("we think") to software that asks for a version range; software that pins an exact version waits, and on four libraries pinned projects took security fixes over weeks (typical about nineteen days), with neither the release nor the advisory drawing most moves. Whether a fix whose notes announce a security flaw draws pinned software sooner is unsettled.

Observed: download shares, pin moves and their dates. Explained: the fast pace by open ranges (labelled as belief). Caused: nothing is claimed as demonstrated cause; advisories are said not to drive most moves.

Limits a reader notices: records stop at the download, image or project history, never a run; ordinary software, nothing about AI spreading itself; "by our own rule" is not explained in the brief.

What the notice leads me to believe changed: only the description of the thirty-library comparison. Before, the brief said the added-up count leaned towards announced fixes and the library-by-library count could not tell; now both counts lean the same way (towards announced fixes), the pooled one by more, and neither lean is distinguishable from chance. No figure changed, and the brief now matches the full account's 3 December correction. A reader would take it that, library by library, the typical announced-fix library also moved faster, by a small amount, and that "unsettled" means a possible effect of unknown size and direction-confidence, not an absence.

### Model-found flaw dates (articles/model-found-flaw-dates.md, Correction of 15 December; short form unchanged)

Principal finding: Anthropic's exploit post of 27 October came 12 to 16 days after the kernel's stable releases carrying the fix and before every distribution announcement the writers could date; no public source read says when the flaw was reported, and that date stays unknown. Against Anthropic's 45-day policy the post is within 45 days of the kernel fix but before any datable distribution fix, and the policy does not say which patch counts; the piece gives no verdict.

Observed: dated public records (commit author date, stable release commits, CVE record, SUSE, Red Hat, Ubuntu, oss-security dates; tracker states at 16 November). Explained: nothing about why dates fell where they did. Caused: nothing.

Limits: one flaw; private exchanges invisible; SUSE's 24 October date unexplained; Debian undated; conflict of interest disclosed.

What the notice leads me to believe changed: two things, and no timeline date. (1) SUSE's "42 of 121" is a count of entries on SUSE's tracker page, several of them old service packs or plain editions whose long-term-support sibling is fixed; it is not a third of SUSE's products or systems, and which entries SUSE still maintains was not read. The count was 42 at 16 November and 44 from 19 November to 14 December, so a reader learns the watch kept reading to 14 December and SUSE's count moved little. (2) The one further reading of the dates is not "by 13 January" but scheduled for 14 to 31 January 2027, after the twice-weekly watch stops. The short form, which mentions neither passage, needs no notice, and I would believe that too.

### Essay: what the watch would see (essays/what-the-watch-would-see.md, Later evidence of 15 December)

Principal finding (an argument, labelled as such): copies of a self-copying pattern on public registries would leave public traces within hours, but the deciding and the agent-reads-agent link would leave no public trace; the watch would see residue, little activity, and propagation only by inference, and would probably learn late from someone else's report. One supporting point: GH Archive's hourly files, though present, lack pushes, new branches and deletions in runs of hours (26 of 176 sampled files 1 September to 14 October; 64 of 96 from 15 October to 7 November), cause unknown.

Observed: the archive gap counts and the OSV record's dates. Explained/caused: nothing about the gaps; the pin-and-lockfile point is labelled post hoc.

Limits: the scenario is invented; counts of what files hold, not of GitHub's activity; one forge.

What the notice leads me to believe changed: the archive study's reader review happened (9 November) and its re-check, on four other hours a day from 8 November to 6 December, found the same three event types missing together from 79 of 116 files, in runs, so the gaps went on at about the rate of late October and early November; cause still unknown; a second sample at other hours, not a replication. I would also assume, since the notice says nothing else and the header says text and figures are unchanged, that the reader review left the earlier counts (26 of 176, 64 of 96) and the essay's claims about the archive standing.

## Stage 2: against the record

Read after stage 1 was written: studies/LH010/ (LH010.md, with its data tables as the record quotes them), articles/the-lead-was-a-few-libraries.md, studies/LH036/LH036.md and data/tables.json, studies/LH038/LH038.md and brief.md, studies/LH046/LH046.md, the three investigation pages, schedule/due.csv rows for LH036 and LH038, and the "Combined disclosure" section of notes/reader-review.md. No other note, releases.md or commit message was read, so whether each notice describes its version 1.0 correctly ("it had said only the added-up count leaned"; "by 13 January") was checked against the notices' own quotations and the current texts, not against the history.

**Combined disclosure.** The bundle (three notices, revised headers and colophons, unchanged figures and captions, the linked records LH010, LH036 0.4, LH038 0.4 and LH046 0.4) adds dates, tracker-entry counts and archive file counts to material already released. Nothing in the combination adds mechanism, an exploitation path or an identifier. Clears; no scope review needed.

### What the round establishes

- **Synthesis short form.** The corrected sentence and notice match LH010 and the full account. By the brief's clock, pooled rates are 2.30 against 1.57 (ratio 1.46, bootstrap 0.52 to 3.96), and library medians are 3.21 against 2.74 (permutation p = 0.89) (LH010.md, lines 21 to 22 and the table at line 200). Both lean towards announced fixes, the pooled count by more, and neither excludes chance. So "the added-up count by more" holds by ratio and by difference (calculation below). "No figure changes" holds.
- **Model-found piece.** The SUSE count is 42 of 121 at the 16 November read and 44 of 121 at every read from 19 November to 14 December (LH036.md, table at lines 174 to 182; reproduced from tables.json below). LH036 0.4's In short uses the same unit wording ("entries on SUSE's tracker ... not a share of SUSE systems"). The notice's "several of them older service packs or plain editions beside a long-term-support entry that is fixed" holds: 17 of the 73 Only-Affected entries share a service pack with a Released LTSS entry, among them SLES 12 SP5 beside SLES 12 SP5-LTSS and SLES 15 SP4 to SP6 beside their LTSS entries. Other unfixed entries are older still (15 SP1 to SP3, including their own LTSS entries), which "which of them SUSE still maintains wasn't read" covers. Schedule row LH038-revise is windowed 2027-01-14 to 2027-01-31 and depends on LH036-stop (latest 2027-01-13), and LH038.md line 94 records the same correction, so "scheduled for 14 to 31 January 2027, after the stop" is right. The short form names neither passage and needs no notice. No timeline date moves.
- **Essay.** The notice's figures and dates match LH046 0.4. The reader review was 9 November (version 0.3, no count changed). The re-check was read 7 December between 14:14 and 14:19 UTC and reviewed the same day (R-0261, R-0265, R-0268 as the record names them). It found 79 of 116 files at 03, 09, 15 and 21 UTC, every day 8 November to 6 December, in sixteen runs (findings 12 and 13). It is a second sample at other hours, not a replication, and the cause is unknown. The 26 of 176 and 64 of 96 the essay carries are unchanged (Corrections, 0.3 and 0.4), so "text and figures are unchanged" is safe.

The central question: could the measurements be right while the texts' explanation, as the notices leave it, is wrong? For the synthesis short form and the model-found piece, the notices narrow claims rather than explain anything, and what they leave matches the records. For the essay, one omission leaves a reader with a picture of the archive that is cleaner than the record allows (below).

### Material claim problems

1. **Essay: the notice says the gaps continued but not that the rest of the feed thinned too.**
   - Passage (essays/what-the-watch-would-see.md, notice of 15 December): "The gaps continued. In files at four other hours a day from 8 November to 6 December, pushes, new branches and deletions were missing together from 79 of 116, in runs." The body it updates also says the gaps were "while pull requests, issues and other kinds of event kept arriving".
   - What a reader believes (stage 1): the archive's problem is confined to those three event types, and everything else in the files is whole.
   - Evidence:
     - LH046.md finding 15: the control types stood at medians of 0.64 and 0.53 of September's counts in the re-check files without and with pushes (0.67 and 0.52 from 15 October in the first run), and "are not shown complete".
     - Finding 14: files that still had pushes held a median of 7,770 PushEvents, against 35,700 from 15 October.
     - Finding 16: pull request review comments were absent from 26 of 116 files.
     - The record's own reader review of 7 December (Corrections, 0.4) judged this same omission material in the record's opening. investigations/ai-cost-and-spread.md line 62 carries it.
   - Why it matters: the notice says less than the record and the investigation page. For an essay whose point is what the public archive would and wouldn't show, the reader comes away with an archive more complete than the evidence supports.
   - Proposed resolution: after "in runs", add a clause such as "and the other kinds of event, which kept arriving, were themselves at about half to two thirds of their September counts, and files with pushes held far fewer than before, so the rest of the feed isn't shown complete either". No figure in the essay changes.

Synthesis short form: none. Model-found piece: none.

### Readability

1. Synthesis short form: "by our own rule" is undefined there, and a reader can take it as a statistical criterion. "Counted to the advisory our rule fixed in advance" would say what it is. This matters because, under clocks chosen afterwards, LH010 has groupings that do part (LH010.md line 217: p = 0.035 and 0.024 under the strict class and the earliest GHSA or NVD clock). The brief's "not settled" stands because those were chosen after the outcomes, as the full account says.
2. Model-found piece: the notice gives SUSE's count to 14 December, while the body's "Where things stood in mid November" still has Ubuntu's three oldest releases waiting. They turned released between 19 and 23 November (LH036.md line 29). The body is dated and the point does not touch the timeline. Either end the SUSE clause at "44 from 19 November" or add "the body's other tracker states are as of 16 November".
3. Essay: the notice could link the released piece on the archive (articles/gh-archive-missing-pushes.md) beside the record, for a reader who wants the account rather than the record.

### Next step

- The synthesis short form's Correction and the model-found piece's Correction can be released as they stand.
- The essay's Later evidence notice should take the one clause in problem 1 before release. It is a wording fix to text written this round, with no figure change. Under the review procedure it then needs the one fresh reading of what the resolution wrote.

### Calculations

`/tmp/claude-0/s/351688548392/scratchpad/checks.py` (copied here; run with `python3 -I`):

```python
from datetime import date
pooled_a, pooled_s = 35/1522.4*100, 20/1273.4*100
med_a, med_s = 3.21, 2.74
print(f"LH010 pooled rates {pooled_a:.2f} vs {pooled_s:.2f}: ratio {pooled_a/pooled_s:.2f}, difference {pooled_a-pooled_s:.2f}")
print(f"LH010 library medians {med_a} vs {med_s}: ratio {med_a/med_s:.2f}, difference {med_a-med_s:.2f}")
print("pooled leans by more (ratio):", pooled_a/pooled_s > med_a/med_s, "; (difference):", pooled_a-pooled_s > med_a-med_s)
days = (date(2026,12,6)-date(2026,11,8)).days + 1
print(f"LH046 re-check: {days} days x 4 hours = {days*4} files; 79/116 = {79/116:.1%}; first run 64/96 = {64/96:.1%}, 26/176 = {26/176:.1%}")
print("LH036-stop latest 2027-01-13; LH038-revise window 2027-01-14 to 2027-01-31 ->", date(2027,1,14) > date(2027,1,13))
```

Output:

```
LH010 pooled rates 2.30 vs 1.57: ratio 1.46, difference 0.73
LH010 library medians 3.21 vs 2.74: ratio 1.17, difference 0.47
pooled leans by more (ratio): True ; (difference): True
LH046 re-check: 29 days x 4 hours = 116 files; 79/116 = 68.1%; first run 64/96 = 66.7%, 26/176 = 14.8%
LH036-stop latest 2027-01-13; LH038-revise window 2027-01-14 to 2027-01-31 -> True
```

`/tmp/claude-0/s/351688548392/scratchpad/suse_entries.py`, run as `python3 -I suse_entries.py studies/LH036/data/tables.json`. It counts an entry by its kernel-default, kernel-source, kernel-rt and kernel-64kb states, and reproduces the record's counts:

```python
import json, re, sys
t = json.load(open(sys.argv[1]))
pr = t['per_read']
for key in ['2026-11-16T1419Z', '2026-12-14T1412Z']:
    k = [x for x in pr if x.startswith(key[:10])][0]
    prod = {}
    for p, pkg, s in pr[k]['suse']['states']:
        if pkg in ('kernel-default', 'kernel-source', 'kernel-rt', 'kernel-64kb'):
            prod.setdefault(p, set()).add(s)
    rel = sorted(p for p, s in prod.items() if 'Released' in s)
    onlyaff = sorted(p for p, s in prod.items() if s == {'Affected'})
    print(k, 'entries', len(prod), 'with Released', len(rel), 'only Affected', len(onlyaff))
    if key.startswith('2026-12-14'):
        ltss_rel = [p for p in rel if 'LTSS' in p]
        print('Released entries naming LTSS:', ltss_rel)
        for p in onlyaff:
            sp = re.search(r'(\d+ SP\d+)', p)
            sib = [q for q in ltss_rel if sp and sp.group(1) in q]
            print('  ', p, '| LTSS sibling released:' if sib else '', sib if sib else '')
```

Output, summary lines (the per-entry list has 73 lines; 17 carry "LTSS sibling released"):

```
2026-11-16T1419Z entries 121 with Released 42 only Affected 73
2026-12-14T1412Z entries 121 with Released 44 only Affected 73
Released entries naming LTSS: ['SUSE Linux Enterprise High Performance Computing 15 SP4-LTSS', 'SUSE Linux Enterprise High Performance Computing 15 SP5-LTSS', 'SUSE Linux Enterprise Server 12 SP5-LTSS', 'SUSE Linux Enterprise Server 15 SP4-LTSS', 'SUSE Linux Enterprise Server 15 SP5-LTSS', 'SUSE Linux Enterprise Server 15 SP6-LTSS', 'SUSE Linux Enterprise Server LTSS Extended Security 12 SP5']
   SUSE Linux Enterprise Server 12 SP5 | LTSS sibling released: ['SUSE Linux Enterprise Server 12 SP5-LTSS', 'SUSE Linux Enterprise Server LTSS Extended Security 12 SP5']
   SUSE Linux Enterprise Server 15 SP1-LTSS
   SUSE Linux Enterprise Server 15 SP4 | LTSS sibling released: ['SUSE Linux Enterprise High Performance Computing 15 SP4-LTSS', 'SUSE Linux Enterprise Server 15 SP4-LTSS']
```

(The sibling match is by service-pack string, so it is a rough check of "several", not a mapping SUSE states.)
