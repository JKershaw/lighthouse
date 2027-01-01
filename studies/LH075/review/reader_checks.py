#!/usr/bin/env python3
"""R-0382, reader-and-inference review of LH075. Offline, and post hoc: written after the results were seen.

  python3 studies/LH075/review/reader_checks.py > studies/LH075/review/reader_checks.txt

Shares are of package-file requests, at the named version or later. Intervals resample libraries, 4,000 times."""
import csv, glob, os, random, statistics as st, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'scripts'))
import frame as f
D = os.path.join(HERE, '..', 'data')
B = {'T': 'top 50', 'A': '51-500', 'B': '501-5,000'}
days = defaultdict(lambda: defaultdict(dict))
for x in sorted(glob.glob(os.path.join(D, 'counts', '*.csv'))):
    for r in csv.DictReader(open(x, newline='')):
        days[r['project']][r['date']][r['v']] = int(r['n'])
rows = [r for r in csv.DictReader(open(os.path.join(D, 'release_shares.csv'), newline='')) if not r['apart']]
memo = {}


def sh(p, d, base):
    k = (p, d, base)
    if k not in memo:
        day = days[p].get(d, {})
        t, b = sum(day.values()), f.ver(base)
        memo[k] = sum(n for v, n in day.items() if f.ver(v) and f.ver(v) >= b) / t if t else None
    return memo[k]


def num(s):
    return float(s) if s else None


for r in rows:
    r['eve'], r['day1'], r['day2'] = num(r['eve']), num(r['day1']), num(r['day2'])
chk = [abs(sh(r['project'], f.add(r['day0'], 1), r['version']) - r['day1']) for r in rows]
print('own day-1 share against the kept one, largest difference:', round(max(chk), 6))


def pct(x, q):
    x = sorted(x)
    return x[round((len(x) - 1) * q)]


def libs(rs, fn):
    o = {b: defaultdict(list) for b in B}
    for r in rs:
        v = fn(r)
        if v is not None:
            o[r['band']][r['project']].append(v)
    return {b: [st.median(v) for v in o[b].values()] for b in B}


def show(name, rs, fn, pairs=('AB',)):
    x, rng = libs(rs, fn), random.Random(382)
    s = f'  {name}: ' + '; '.join(f'{B[b]} {st.median(x[b]):.3f} (n={len(x[b])})' for b in B if x[b])
    for a, b in pairs:
        if x[a] and x[b]:
            z = [st.median(rng.choices(x[a], k=len(x[a]))) - st.median(rng.choices(x[b], k=len(x[b]))) for _ in range(4000)]
            s += f' | {B[a]} less {B[b]} {st.median(x[a]) - st.median(x[b]):.3f} ({pct(z, .025):.3f} to {pct(z, .975):.3f})'
    print(s)


E = [r for r in rows if r['eve'] is not None]
print('\n1. Eve share, all pairs of groups (the brief tested only the two lower ones)')
show('eve', E, lambda r: r['eve'], ('AB', 'TA', 'TB'))

print('\n2. Does the eve share still decide which releases reach half? (the article: 2 of 91 below half, 68 of 81 at or above)')
for b in B:
    for lab, t in (('below half', lambda e: e < .5), ('half or more', lambda e: e >= .5)):
        q = [r for r in E if r['band'] == b and t(r['eve'])]
        print(f'  {B[b]}, eve {lab}: {sum(max(r["day1"], r["day2"]) >= .5 for r in q)} of {len(q)} releases, {len({r["project"] for r in q})} libraries')

print('\n3. Slower, or less in the end? Share as a fraction of the eve share, eve at least half, same releases followed 28 days')
H = [r for r in E if r['eve'] >= .5]
L = [r for r in H if f.add(r['day0'], 28) <= '2026-11-30']
for k in (1, 2, 7, 14, 21, 28):
    show(f'day {k}', L, lambda r: (lambda s: None if s is None else s / r['eve'])(sh(r['project'], f.add(r['day0'], k), r['version'])))
print('  day-2 share as a fraction of the day-28 share, all releases followed 28 days (speed towards its own later level):')
show('day 2 / day 28', [r for r in rows if f.add(r['day0'], 28) <= '2026-11-30'],
     lambda r: (lambda s: r['day2'] / s if s else None)(sh(r['project'], f.add(r['day0'], 28), r['version'])))

print('\n4. Is the fraction lower because eve >= half picks high days? Chosen on one day, divided by another')
W = [r for r in rows if f.add(r['replaced_day'], 21) <= r['day0'] and f.add(r['day0'], -7) >= '2026-10-12']
def prior(r, k):
    return sh(r['project'], f.add(r['day0'], -k), r['replaced'])
show('as the brief, these releases', [r for r in W if (r['eve'] or 0) >= .5], lambda r: r['day2'] / r['eve'])
show('chosen on day -7, over the eve', [r for r in W if (prior(r, 7) or 0) >= .5 and r['eve']], lambda r: r['day2'] / r['eve'])
show('chosen on the eve, over day -5 (day 2\'s weekday)', [r for r in W if (r['eve'] or 0) >= .5 and prior(r, 5)], lambda r: r['day2'] / prior(r, 5))

print('\n5. Releases of any eve share')
show('day 2 / eve', [r for r in E if r['eve']], lambda r: r['day2'] / r['eve'])
show('eve less day 2', E, lambda r: r['eve'] - r['day2'])

print('\n6. Is the lower autumn pass rate only the log? Top-50 libraries with package-file shares kept by LH072 and releases here')
old = defaultdict(lambda: defaultdict(dict))
for r in csv.DictReader(open(os.path.join(HERE, '../../LH072/data/release_shares.csv'), newline='')):
    if r['status'] == 'known' and r['package_share'] and r['day'] in ('1', '2'):
        old[r['project'].lower().replace('_', '-')][r['version']][r['day']] = (float(r['package_share']), float(r['all_share']))
new = defaultdict(list)
for r in rows:
    if r['band'] == 'T':
        new[r['project'].lower().replace('_', '-')].append(r)
both, d = [], []
for p in sorted(set(old) & set(new)):
    o = [v for v in old[p].values() if len(v) == 2]
    if not o:
        continue
    pk, al = st.median(v['1'][0] for v in o), st.median(v['1'][1] for v in o)
    nw = st.median(r['day1'] for r in new[p])
    both.append((pk, al, nw, sum(max(v['1'][0], v['2'][0]) >= .5 for v in o) * 2 > len(o),
                 sum(max(r['day1'], r['day2']) >= .5 for r in new[p]) * 2 > len(new[p])))
n = len(both)
if n:
    print(f'  {n} libraries; passed on package files April to August {sum(x[3] for x in both)}, October to November {sum(x[4] for x in both)}')
    print(f'  median of library day-1 shares: all requests then {st.median(x[1] for x in both):.3f}, package files then {st.median(x[0] for x in both):.3f}, package files now {st.median(x[2] for x in both):.3f}')
    print(f'  now less then, both on package files: median {st.median(x[2] - x[0] for x in both):.3f}, lower in {sum(x[2] < x[0] for x in both)}')
    print(f'  package files less all requests, then: median {st.median(x[0] - x[1] for x in both):.3f}')
