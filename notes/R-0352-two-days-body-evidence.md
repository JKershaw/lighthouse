# R-0352: the two-day piece's body, checked against both counts

**In short.** Every number in the changed text matches the retained data. Six passages still need new wording, because they leave out which count they use, imply that libraries we didn't recount were recounted, or misdate when our one earlier case reached half. The chart is unchanged and its caption is right. The change doesn't clear until those six are fixed; none needs a new measurement.

kind: review
date: 2026-12-26
reviewer: Claude Opus 5.6 subagent (claude-opus-5-6, as its harness reports), evidence review. It did not write the text or use the network.

## What was checked

The uncommitted version 1.6 of [the full piece](../articles/two-days-for-most.md) and [its short form](../articles/short/two-days-for-most.md), and the opening of [the investigation page](../investigations/software-updates.md), against the tables of [the first count](../studies/LH011/LH011.md) and [the recount](../studies/LH072/LH072.md). The daily shares and tables were taken as retained; they were not rebuilt from the raw counts.

- **Holds.** 26 and 23 of 37; 70 and 62 per cent; intervals of 54 to 84 and 46 to 78; 21 libraries where every release passed on the first count; eleven where none did; litellm's 15 of 46; none for numpy, pandas, pytest and s3transfer; six of the eleven not recounted; 191 releases recounted, with 15 from other libraries stopping and 15 of litellm's starting; 127 of 424 and 252 releases; the opening's shares for requests and pandas on 12 May.
- **1 May 2026.** On the first count, ten of the eleven had no release at half on any day read, and litellm had six, all on that day only. On package files litellm was at half on other dates too, so this sentence is true of the first count only.
- **"Most new versions reach half within two days", for most of these 37.** Holds on either count, with nine libraries' first results carried over. By the next day alone, the typical new version was at half in 26 of 37 on the first count, and in 18 of the 28 recounted on package files.
- **Our one earlier case.** [The earlier piece](../articles/what-a-download-shows.md) gives 48 per cent the day after release and 51 the day after that, of all requests, and says it isn't recounted.
- **Titles, summaries and absolutes.** The titles and summaries hold, and "none" is bounded by the days read once the fixes below are made.
- **Chart.** Git shows no change to the file. Its legend says 26 and 11 libraries, as the caption and description do, and the caption says what is counted. It was not rendered, since nothing in the caption was in doubt.

## Must fix

1. **Full piece, "Most crossed half", first paragraph.** It reads as if all 37 were recounted. Replace "Counting package files alone, it's 23, or 62 per cent." with "Counting package files alone, it's 23, or 62 per cent, keeping the first result for nine libraries we didn't recount."
2. **Full piece, same section, on the month.** These sentences follow a package-file result they contradict unless labelled. Replace "For ten of the eleven, no release reached half within the month we read. For litellm, six" with "On the first count, no release of ten of the eleven reached half within the month we read. For litellm, on that count, six".
3. **Full piece, "The first day set most".** The earlier case was at 48 per cent the next day. Replace "For most of these libraries, the first day's jump is the pace we had seen in our one earlier case: a new version at half of the logged requests by the next day." with "For most of these libraries, a new version was at half of the logged requests by the next day, a little sooner than in our one earlier case, which was at 48 per cent the next day and 51 the day after." In the opening section, also replace "which reached half of its downloads within two days" with "which reached half of its logged requests within two days".
4. **Full piece, counting by release.** It names three libraries and gives the recount of one. Replace "On package files alone, 15 of litellm's did, and among" with "On package files alone, 15 of litellm's did; we haven't recounted boto3 or botocore. Among".
5. **Short form, body.** It implies that boto3 was recounted and only litellm changed. Replace "on package files alone, it's 23." with "on package files alone, it's 23, keeping the first result for nine libraries we didn't recount." Replace "On package files alone, one of the eleven, litellm, had 15 of 46 that were." with "We've recounted five of the eleven on package files alone: litellm had 15 of 46 that were, and the other four still had none. boto3 is among the six we haven't recounted." Replace "Even where it took over, 18 to 47 per cent of downloads a month on were still of older versions." with "Even where it took over, 18 to 47 per cent of downloads a month on, on the first count, were still of older versions."
6. **Investigation page, In short.** Replace "counting package files alone ([LH072](../studies/LH072/LH072.md))." with "counting package files alone and keeping the first result for nine libraries not recounted ([LH072](../studies/LH072/LH072.md))."

## Optional

- Full piece, "What this does": "For the others, the first day's jump was smaller" follows "on either count", but on package files requests passes with a typical first-day share of 49.0 per cent and rpds-py fails with 49.3. "For the others, the first days' jump fell short of half for at least half of their releases" is true on both.
- Full piece, "Most crossed half": the one-sentence paragraph "For 21 of the 26 every release reached half; for the other five, most did." could join the paragraph after it.

## Calculation

Run from the repository root with `python3 -I`. Seeded resampling of libraries, 20,000 draws.

```python
import csv, random, statistics as st
from collections import defaultdict
R=lambda p:list(csv.DictReader(open('studies/'+p)))
po={r['project']:r for r in R('LH011/data/analysis/project_outcomes.csv') if int(r['releases'])}
sh=defaultdict(dict)
for r in R('LH072/data/release_shares.csv'): sh[r['project'],r['version']][int(r['day'])]=r
ro={(r['project'],r['version']):r['reached_half_within_two_days']=='yes' for r in R('LH011/data/analysis/release_outcomes.csv')}
print('releases',len(ro),'recounted',len(sh),'libraries',len({k[0] for k in sh}),'statuses',{x['status'] for d in sh.values() for x in d.values()},'days',{d for v in sh.values() for d in v})
pk={k:any(float(x['package_share'])>=.5 for x in d.values()) for k,d in sh.items()}
rec={k[0] for k in sh}
print('not recounted',sorted((p,po[p]['most_reached']) for p in po if p not in rec))
print('all-rows rule agrees with published', all(any(float(x['all_share'])>=.5 for x in d.values())==ro[k] for k,d in sh.items()))
for a,b in((True,False),(False,True)):
    c=defaultdict(int)
    for k in pk:
        if ro[k]==a and pk[k]==b:c[k[0]]+=1
    print('first',a,'package',b,sum(c.values()),dict(c))
print('by release first',sum(ro.values()),'daily three',sum(k[0] in('boto3','botocore','litellm') for k in ro))
n=defaultdict(list);m=defaultdict(list)
for k in ro:n[k[0]].append(ro[k]);m[k[0]].append(pk.get(k,ro[k]))
most=lambda v:sum(v)*2>len(v)
A={p:most(v) for p,v in n.items()};B={p:most(v) for p,v in m.items()}
print('first',sum(A.values()),len(A),'every',sum(all(v) for v in n.values()),'none',sorted(p for p in n if not any(n[p])))
print('package',sum(B.values()),round(sum(B.values())/37,3),'none, recounted',sorted(p for p in rec if not any(m[p])),'litellm',sum(m['litellm']),len(m['litellm']))
for name,D in(('first',A),('package',B)):
    v=list(D.values());r=random.Random(1);x=sorted(sum(r.choices(v,k=37))/37 for _ in range(20000));print(name,'interval',round(x[500],3),round(x[19499],3))
e=[p for p in A if not any(n[p])]
half=defaultdict(set);d1=defaultdict(list);d30=defaultdict(list)
for r in R('LH011/data/analysis/release_days.csv'):
    if r['status']!='known':continue
    s=float(r['share_at_or_newer']);p=r['project']
    if p in e and s>=.5:half[p,r['date']].add((r['version'],r['day']))
    if r['day']=='1':d1[p].append(s)
    if r['day']=='30':d30[p].append(s)
print('eleven at half on any day, first count:',dict(half))
for nm,d in(('day1',d1),('day30',d30)):
    q={p:st.median(v) for p,v in d.items()};print(nm,'eleven',min(q[p] for p in e),max(q[p] for p in e),'at half or more',sum(x>=.5 for x in q.values()))
q=[st.median(float(sh[k][1]['package_share']) for k in sh if k[0]==p) for p in rec]
print('package day1 median at half or more, of 28:',sum(x>=.5 for x in q))
for k in sh:
    if k[0] in('requests','pandas') and k[1] in('2.34.0','3.0.3'):print(k,[(x['date'],x['package_share'],x['all_share']) for x in sh[k].values()])
print('litellm at half on package files, dates:',sorted({(x['date'],k[1],x['day']) for k,d in sh.items() if k[0]=='litellm' for x in d.values() if float(x['package_share'])>=.5}))
```

Output:

```text
releases 424 recounted 191 libraries 28 statuses {'known'} days {1, 2, 7, 14, 30}
not recounted [('aiobotocore', 'no'), ('boto3', 'no'), ('botocore', 'no'), ('certifi', 'yes'), ('fsspec', 'no'), ('grpcio-status', 'no'), ('packaging', 'yes'), ('protobuf', 'no'), ('typing-extensions', 'yes')]
all-rows rule agrees with published True
first True package False 15 {'requests': 1, 'cryptography': 1, 'pydantic': 3, 'starlette': 3, 'uvicorn': 3, 'aiohttp': 2, 'rpds-py': 2}
first False package True 15 {'litellm': 15}
by release first 127 daily three 252
first 26 37 every 21 none ['aiobotocore', 'boto3', 'botocore', 'fsspec', 'grpcio-status', 'litellm', 'numpy', 'pandas', 'protobuf', 'pytest', 's3transfer']
package 23 0.622 none, recounted ['numpy', 'pandas', 'pytest', 'rpds-py', 's3transfer'] litellm 15 46
first interval 0.541 0.838
package interval 0.459 0.784
eleven at half on any day, first count: {('litellm', '2026-05-01'): {('1.83.1', '28'), ('1.83.6', '18'), ('1.83.2', '27'), ('1.83.3', '26'), ('1.83.5', '18'), ('1.83.4', '24')}}
day1 eleven 0.0197685 0.339694 at half or more 26
day30 eleven 0.025183999999999998 0.370493 at half or more 26
package day1 median at half or more, of 28: 18
('requests', '2.34.0') [('2026-05-12', '0.490005', '0.547569'), ('2026-05-13', '0.486912', '0.541714')]
('pandas', '3.0.3') [('2026-05-12', '0.215354', '0.277143'), ('2026-05-13', '0.214198', '0.274301')]
litellm at half on package files, dates: [('2026-04-25', '1.83.12', '2'), ('2026-04-25', '1.83.13', '1'), ('2026-04-26', '1.83.13', '2'), ('2026-05-23', '1.85.1', '2'), ('2026-06-07', '1.88.0', '1'), ('2026-06-14', '1.89.0', '1'), ('2026-06-20', '1.89.2', '2'), ('2026-06-21', '1.89.3', '1'), ('2026-06-27', '1.89.4', '2'), ('2026-06-28', '1.90.0', '1'), ('2026-07-01', '1.90.1', '1'), ('2026-07-04', '1.90.3', '1'), ('2026-07-05', '1.90.3', '2'), ('2026-07-05', '1.91.0', '1'), ('2026-07-12', '1.91.2', '1'), ('2026-07-12', '1.91.3', '1'), ('2026-08-01', '1.94.1', '2')]
```
