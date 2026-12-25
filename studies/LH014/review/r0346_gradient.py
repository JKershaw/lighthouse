"""R-0346, post hoc, offline: can metadata requests alone produce LH014's step down?
Run from the repository root: python3 -I studies/LH014/review/r0346_gradient.py"""
import csv, statistics as st
from collections import defaultdict
def rows(p): return list(csv.DictReader(open(p)))
A14='studies/LH014/data/analysis/'; A11='studies/LH011/data/analysis/'
rel=defaultdict(lambda: defaultdict(list))
for r in rows(A11+'release_outcomes.csv'): rel['top'][r['project']].append(r)
for r in rows(A14+'release_outcomes.csv'): rel[r['band']][r['project']].append(r)
f=lambda x: float(x) if x else 0.0
best=lambda r: max(f(r['share_day1']),f(r['share_day2']))
def passed(rs,line,shift=0): return 2*sum(best(r)-shift>=line for r in rs)>len(rs)
pk={r['project']:r for r in rows('studies/LH072/data/library_outcomes.csv')}
print('1. Libraries passing if every share fell by the same number of points')
for s in (0,.03,.06,.062,.08,.096,.12): print(f'  -{100*s:4.1f}',{g:f"{sum(passed(rs,.5,s) for rs in rel[g].values())}/{len(rel[g])}" for g in rel})
print('   LH072 measured for the top group: 23/37')
print('2. Reach needed: lower-band libraries not passing, by shortfall of the median best share from half')
for g in 'AB':
  d=sorted(.5-st.median(best(r) for r in rs) for rs in rel[g].values() if not passed(rs,.5))
  print('  ',g,len(d),'not passing; shortfall over 10 points:',sum(x>.10 for x in d),'; over 26 (litellm\'s move):',sum(x>.26 for x in d))
print('3. Releases uploaded from 24 August on, so days 1 and 2 both fall after the change (package files only by PyPI\'s change)')
for g in rel:
  sub={p:[r for r in rs if r['day0']>='2026-08-24'] for p,rs in rel[g].items()}; sub={p:v for p,v in sub.items() if v}
  print('  ',g,'libraries',len(sub),'releases',sum(map(len,sub.values())),'mostly reached half',sum(passed(v,.5) for v in sub.values()),
        'median library best share',round(100*st.median(st.median(best(r) for r in v) for v in sub.values()),1))
  e={p:[r for r in rs if r['day0']<'2026-08-22'] for p,rs in rel[g].items() if p in sub}; e={p:v for p,v in e.items() if v}
  print('      same libraries, releases before 22 August:',len(e),'libraries, mostly reached half',sum(passed(v,.5) for v in e.values()))
print('4. Rows on LH014\'s days 1 and 2 (distinct project-days), the size of L-0351\'s read')
for g in 'AB':
  t={}
  for r in csv.DictReader(open(A14+'release_days.csv')):
    if r['band']==g and r['day'] in '12' and r['total']: t[r['project'],r['date']]=int(r['total'])
  print('  ',g,len(t),'project-days',f'{sum(t.values()):,}','rows')
print('5. Top fifty: libraries whose typical (median) new version held half on day 1 alone, and most of whose releases did')
al={p:[f(r['share_day1']) for r in rs] for p,rs in rel['top'].items()}
pr=defaultdict(list)
for r in rows('studies/LH072/data/release_shares.csv'):
  if r['day']=='1' and r['package_share']: pr[r['project']].append(float(r['package_share']))
for n,d in (('all requests',al),('package files, 28 reread and the rest carried over',{p:pr.get(p,v) for p,v in al.items()})):
  print('  ',n,':',sum(st.median(v)>=.5 for v in d.values()),'by median;',sum(2*sum(x>=.5 for x in v)>len(v) for v in d.values()),'by most releases; of',len(d))
