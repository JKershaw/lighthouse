# R-0354: a recheck of the two-day piece, version 1.6

**In short.** Version 1.6 clears. Every fix the two reviews required is in the text, and the changed figures match the counts we keep. I made six small corrections: the main one is that the revision history now says the pace of our one earlier case was corrected, which it had left out.

kind: review
date: 2026-12-26
reviewer: Claude Opus 5.6 subagent (claude-opus-5-6, as its harness reports), a fresh reader of the resolution. It did not write the text or use the network. This is one reading; its own changes are listed below and go to no other reader.

## What was checked

The uncommitted changes to [the full piece](../articles/two-days-for-most.md), [its short form](../articles/short/two-days-for-most.md) and the In short of [the investigation page](../investigations/software-updates.md), against [the evidence review](R-0352-two-days-body-evidence.md), [the reader's review](R-0353-two-days-body-reader.md) and the files they cite in studies/LH011/data and studies/LH072/data.

- **Must-fix items.** All six in R-0352 and the one in R-0353 are resolved.
- **Figures.** I ran the code printed in both notes again, and its figures came out the same. The typical new version was at half by the next day in 26 of 37 libraries on the first count. On package files it was in 18 of the 28 recounted, and three of the nine carried over (certifi, packaging and typing-extensions) make 21.
- **litellm.** On the first count its typical share was 9.5 per cent on the first full day and 21.0 on day 30, so the first day brought 45 per cent of the month's share. On package files the first-day share is 35.9 per cent, given as 36. For boto3 the first day brought 61 per cent.
- **Ten libraries, not eleven.** On the first count, only litellm of the eleven had any release at half on a day read: six releases, all on 1 May 2026.
- **The earlier case.** [The earlier piece](../articles/what-a-download-shows.md) gives 48 per cent the day after release and 51 the day after that.
- **Notices.** Nothing in either body contradicts the dated notices, once the first change below is made.
- **"No new figure was measured."** True of the log, which wasn't read again. But the text gained shares that the piece hadn't given, among them 21 of 37, which a reviewer worked out from the kept recount. The wording now says that.
- **Combined disclosure.** Clears. The chart is unchanged and was not rendered again.

## What was changed

1. Full piece, on the first day's share. Before: "so it describes these releases and is not yet a tested result; a later reading, in the notices above, tested it". After: "so it described these releases and wasn't yet a tested result; a later reading, in the notices above, tested it". The old sentence said both that it was untested and that it was tested.
2. Full piece, the 26 and 21. Before: "a new version was at half". After: "the typical new version was at half". Both counts are of each library's median release.
3. Full piece, litellm. Before: "typically held 36 per cent on the first full day, not 9.5". After: "typically held 36 per cent of downloads on the first full day, not the first count's 9.5". The sentence before it gives shares of the month's share, a different unit.
4. Full piece, the revision line and the Corrections entry. Before: "No new figure was measured." After: "It also corrects the pace of our one earlier case, which was at 48 per cent the day after release, not half, and at 51 the day after that. The log was not read again; the shares added come from the two counts already kept."
5. Short form, the Corrections entry. Before: "six of litellm's touched half on one day, 1 May 2026, as the full piece says, so it holds for ten." After: "on the first count, six of litellm's touched half on one day, 1 May 2026, as the full piece says, so it holds for ten. The log was not read again."
6. Both colophons. Before: one link, "its review", to R-0353. After: links to the evidence review, the reader's review and this recheck.

The investigation page was not changed.

## Verdict

Clears for release. litellm's month on package files is still unread; L-0351 in [proposals.md](../proposals.md) holds it.

## Calculation

R-0352 and R-0353 keep the code and output for the other figures. The litellm and boto3 fractions were worked out here, from the repository root with `python3 -I`:

```python
import csv
from statistics import median
from collections import defaultdict
d=defaultdict(list)
for r in csv.DictReader(open('studies/LH011/data/analysis/release_days.csv')):
    if r['status']=='known' and r['day'] in('1','30'): d[r['project'],r['day']].append(float(r['share_at_or_newer']))
for p in('litellm','boto3'):
    a,b=median(d[p,'1']),median(d[p,'30']);print(p,round(a,3),round(b,3),round(a/b,3))
```

```text
litellm 0.095 0.21 0.452
boto3 0.075 0.122 0.61
```
