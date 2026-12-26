# R-0353: a reader's review of "New releases arrive quickly. Older versions keep getting downloaded.", version 1.6

**In short.** The two counts, 26 and 23 of 37 libraries, match the records and are told apart almost everywhere. One passage should be fixed before release: it makes litellm the exception to the pattern on a count the recount has since shown to be badly distorted for that library. The month-long part of the finding has been recounted for only four releases, and those four agree with it. The next study is worth running as planned, provided its likely empty result is read as a fact about what people publish.

## What a reader would believe, written before reading the record

**The finding, said back.** When a very popular Python library releases a version, its share of downloads jumps by the next day, then rises only a few points over the month, while older versions go on being downloaded. In most of these libraries (26 of 37 counting every request, 23 counting package files) most new versions pass half within two days. In the rest, such as pandas and numpy, they do not.

**Observed.** Daily shares for 424 releases, April to August 2026, and new versions being flagged as build servers less often than the versions they replaced. The early jump was noticed after the counts, then largely held on earlier releases.

**Explained.** Little. Dependency limits, old Pythons and written-down version lists are offered as guesses. A reader may still leave thinking builds hold on to old versions, which the piece says it only thinks.

**Caused.** Release appears to cause the jump. "It seems to have reached, within a day, the software that takes whatever is newest" reads as a mechanism, though hedged.

**Limits a reader would notice.** Downloads are fetches, not installs, people or machines. Most figures mix in metadata requests, and only 28 libraries were recounted, so 23 is part recount, part first count. Many libraries sit near half, so the total moves with the line. The month-on and build-server shares are not recounted. A different set of libraries might not show a majority. By release, only 30 per cent reached half. Nothing here concerns AI. Two counts and five notices before the first section make it hard to tell which number is current.

*Stage 2, 26 December 2026, by a Lighthouse review agent on Opus 5.6 (claude-opus-5-6, as reported by its harness). It read the two study records and their briefs, and the data files used below, not every data file. It made no query to the download log.*

## What the round establishes

- **Within two days:** most new versions reached half for 26 of 37 libraries on all requests, and for 23 on package files, with nine libraries carried over unread. The pieces' figures for this agree with studies/LH072/data/output.txt and post_hoc.txt.
- **Over the month:** the early jump and slow rise are measured on all requests. On package files only four security fixes were followed to day 30. They show the same shape, rising 4.4 to 17.4 points (output C below).
- **The change in the log on 24 August did not make the slow rise.** It appears in 300 of the 319 releases followed wholly before it, and in all 17 followed wholly after (output B, post hoc).
- **Not established:** why older versions stay, or why new versions carry the build-server flag less. The pieces say so.

## Material claim problems

One, and it is narrow.

**litellm as the exception.** articles/two-days-for-most.md: "In every library but litellm, whatever share the typical new version held on the day after its release was most of what it held a month later", and "For boto3 and litellm the first day brought less of it, 61 and 45 per cent."

- **What a reader would believe:** litellm's new versions really do arrive more slowly than the others'.
- **Evidence:** the 45 per cent is 9.5 over 21.0, both on all requests (studies/LH011/LH011.md). On package files litellm's typical first-day share is 35.9 per cent, not 9.5 (studies/LH072/data/library_outcomes.csv), because 92 per cent of requests for its older versions weren't for package files, against 53 for new ones (post_hoc.txt, 5). Its day-30 share on package files hasn't been read, so whether it is an exception is unknown. The general sentence that figures are the first count doesn't tell a reader that this one conclusion may come from the count itself.
- **Proposed resolution:** after the second passage, add: "litellm's figure may come from the count: on package files its new versions typically held 36 per cent on the first full day, not 9.5, and we haven't recounted its month, so we can't say it is an exception." The first passage can then stand as a first-count statement.

The short form and the front page don't make this claim.

## Readability

Three optional suggestions.

1. "by the next day" (opening, and "The first day set most of the month's share") is true of the first count for 26 libraries. On package files, the typical release was at half on the first full day in 21, with nine carried over (output A). A clause giving 21 would stop a reader joining "next day" to 23.
2. The front page's "Counting package files alone, it is within two days for most new versions of 23 of 37 libraries" could add that nine keep their first result, as both pieces do.
3. "our next reading will measure it on releases we have not read" and "That is the next thing to find out" describe work since done. Pointing to the later-evidence notices would help.

## Next step

**Go on to the next study (who pays to keep an AI agent running) as fixed.** Another pass over these two-day figures would change little, and the new question is closer to why the watch is kept.

- **Can it tell explanations apart?** No, and its brief says it tests none. It is a small inventory of what published accounts state. Its expected answer, that no account gives both cost and income, can't separate "agents don't pay their way" from "nobody publishes it". The brief says this; any summary must too.
- **Is the evidence available?** Probably, now: public pages, in one run due by 6 January 2027. How many usable accounts the searches return is unknown, and under five separate origins an arm is inconclusive.
- **What would help afterwards?** If accounts with both sides turn up, look for ones with records someone else could check, not more searches of the same kind.
- **One small repair to keep as a lead:** day-30 shares on package files, for litellm first and then a few ordinary libraries. The title's claim about the month rests on them, and the leads now kept (libraries further down, and mcp's one release) don't cover it.

## Combined disclosure

Clears. Checked: both pieces, the chart as rendered in light and dark with its caption, the linked study records, the front page passage, the investigation summary and the next brief.

## Calculation

Offline, from files kept in studies/LH011/data and studies/LH072/data. Post hoc: three readings chosen by this reviewer. Run from the repository root.

```python
import csv
from collections import defaultdict
from statistics import median
R=lambda p:list(csv.DictReader(open('studies/'+p)))
po={r['project']:float(r['median_day1_share']) for r in R('LH011/data/analysis/project_outcomes.csv') if r['median_day1_share']}
pk={r['project']:float(r['day1_package']) for r in R('LH072/data/library_outcomes.csv') if r['day1_package'] and r['assumed']}
print('read',len(pk),'of',len(po))
print('A. median day-1 share at half or more: all requests',sum(v>=.5 for v in po.values()),
 '; package files, unread carried over',sum(pk.get(k,v)>=.5 for k,v in po.items()))
d=defaultdict(dict)
for r in R('LH011/data/analysis/release_days.csv'):
    if r['status']=='known' and r['share_at_or_newer']: d[r['project'],r['version']][int(r['day'])]=(r['date'],float(r['share_at_or_newer']))
def show(n,f):
    x=[v[30][1]-v[1][1] for v in d.values() if 1 in v and 30 in v and f(v)]
    print(n,len(x),'releases; higher on day 30:',sum(i>0 for i in x),'; median change %.1f points'%(100*median(x)))
C='2026-08-24'
print('B. day 1 to day 30, by whether the log changed between them')
show('  all',lambda v:1); show('  both before',lambda v:v[30][0]<C); show('  across',lambda v:v[1][0]<C<=v[30][0]); show('  both from 24 Aug',lambda v:v[1][0]>=C)
f=defaultdict(dict)
for r in R('LH072/data/fix_shares.csv'): f[r['project']][int(r['day'])]=(float(r['all_share']),float(r['package_share']))
print('C. four fixes, day 1 to day 30, all requests then package files')
for k,v in f.items(): print('  %s %+.1f %+.1f'%(k,100*(v[30][0]-v[1][0]),100*(v[30][1]-v[1][1])))
```

```
read 28 of 37
A. median day-1 share at half or more: all requests 26 ; package files, unread carried over 21
B. day 1 to day 30, by whether the log changed between them
  all 418 releases; higher on day 30: 378 ; median change 4.1 points
  both before 319 releases; higher on day 30: 300 ; median change 4.8 points
  across 82 releases; higher on day 30: 61 ; median change 2.0 points
  both from 24 Aug 17 releases; higher on day 30: 17 ; median change 3.6 points
C. four fixes, day 1 to day 30, all requests then package files
  urllib3 +5.6 +6.7
  cryptography +5.4 +5.8
  pyjwt +14.7 +17.4
  starlette +3.4 +4.4
```

## Resolution, by the driving session

26 December 2026. The litellm problem is taken in the proposed wording. Of the readability suggestions, the first is taken and the third in part (the sentence about the next reading); the front page is left to the Editor. The day-30 shares on package files go to proposals.md with L-0351. The reviewer's list of files opened is its own statement; its transcript was not inspected.
