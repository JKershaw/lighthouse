#!/usr/bin/env python3
"""LH075: how many libraries to draw. Offline, from outcomes LH011 and LH014 already published (April to August 2026,
all logged requests). Nothing from autumn 2026 is read.   python3 -I studies/LH075/scripts/size.py"""
import csv, datetime as dt, math, os, statistics as st
from collections import defaultdict
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
day = dt.date.fromisoformat
g = {'top 50': {}, '51-500': {}, '501-5,000': {}}
for study, keyed in (('LH011', None), ('LH014', {'A': '51-500', 'B': '501-5,000'})):
    with open(os.path.join(ROOT, 'studies', study, 'data', 'analysis', 'release_outcomes.csv'), newline='') as f:
        for r in csv.DictReader(f):
            b = g[keyed[r['band']] if keyed else 'top 50']
            b.setdefault(r['project'], []).append((day(r['day0']), r['reached_half_within_two_days'] == 'yes'))
size = {'top 50': 50, '51-500': 80, '501-5,000': 80}
rate, share = {}, {}
print('Windows of 44 days starting each day from 1 April to 19 July 2026; means over windows, all logged requests')
for name, b in g.items():
    act, sh = [], []
    for k in range(110):
        lo = dt.date(2026, 4, 1) + dt.timedelta(k)
        hi = lo + dt.timedelta(43)
        out = []
        for rs in b.values():
            w = [x for d, x in rs if lo <= d <= hi]
            if w:
                out.append(sum(w) * 2 > len(w))
        act.append(len(out) / size[name]); sh.append(sum(out) / len(out))
    rate[name], share[name] = st.mean(act), st.mean(sh)
    print(f'  {name}: {rate[name]:.0%} of libraries release in a window; {share[name]:.0%} of those mostly reach half (whole period: '
          f'{sum(sum(x for _, x in r) * 2 > len(r) for r in b.values())} of {len(b)})')
print('Half-width of a 95% interval for the difference between two bands, in points, by libraries drawn')
hw = lambda p, n, q, m: 196 * math.sqrt(p * (1 - p) / n + q * (1 - q) / m)
a, b = '51-500', '501-5,000'
for da, db in ((80, 80), (200, 300), (450, 600), (450, 900), (450, 1500)):
    na, nb, nt = da * rate[a], db * rate[b], 50 * rate['top 50']
    print(f'  draw {da} and {db}: about {na:.0f} and {nb:.0f} release;  A less B +-{hw(share[a], na, share[b], nb):.0f};  '
          f'top (about {nt:.0f}) less A +-{hw(share["top 50"], nt, share[a], na):.0f};  top less B +-{hw(share["top 50"], nt, share[b], nb):.0f}')
