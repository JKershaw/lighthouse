#!/usr/bin/env python3
"""LH072: six descriptions chosen after the shares were read (25 December 2026). They test nothing. No network.

    python3 studies/LH072/scripts/post_hoc.py > studies/LH072/data/post_hoc.txt"""
import statistics as st
from collections import Counter, defaultdict
import analyse, plan

counts, tot = analyse.load(), plan.totals()
rows = analyse.table(counts, tot)
out = analyse.outcomes(rows)
ms = {r['project']: r for r in plan.margins()}
pre = [r for r in rows if r['date'] < '2026-08-24' and r['day'] in (1, 2)]

print('1. The libraries carried over unread: could they turn?')
hi = max((r['not_package'], r['project'], r['date']) for r in pre if r['project'] != 'litellm')
print(f'  highest fraction not package files on any library-day read, litellm aside: {hi}')
print('  ', {p: round(r['flip'], 3) for p, r in ms.items() if p not in out})
print('  the rule applied again to everything read (named and still unread):', end=' ')
print([p for p in analyse.widening() if p not in out])

print('\n2. How close to half? Libraries passing if the line were elsewhere, package files; unread ones by their published shares')
def passing(line):
    n = 0
    best = defaultdict(list)
    for r in rows:
        if r['day'] in (1, 2):
            best[r['project'], r['version']].append(r['package_share'])
    lib = defaultdict(list)
    for (p, _), s in best.items():
        lib[p].append(max(s) >= line)
    for r in plan.rd('analysis', 'release_outcomes.csv'):
        if r['project'] not in out:
            lib[r['project']].append(max(float(r['share_day1']), float(r['share_day2'])) >= line)
    return sum(sum(x) * 2 > len(x) for x in lib.values())
print('  ', {x / 100: passing(x / 100) for x in range(44, 57)})

print('\n3. Releases pooled, and how the 37 split')
unread = [r for p, r in ms.items() if p not in out]
print('  releases reaching half: published 127 of 424; now', sum(o[1] for o in out.values()) + sum(r['passed'] for r in unread))
split = Counter()
for p, r in ms.items():
    k = out[p][1] if p in out else r['passed']
    split['all' if k == r['releases'] else 'none' if k == 0 else 'mixed'] += 1
print('  libraries where all, none or some releases did: published 21, 11, 5; now', dict(split))

print('\n4. litellm by month of release: releases, passing on package files, median day-1 share all rows then package files')
rel = {(r['project'], r['version']): r['day0'][:7] for p in ('litellm',) for r in plan.releases()[p]}
for m in sorted(set(rel.values())):
    vs = [v for (_, v), x in rel.items() if x == m]
    mine = [r for r in rows if r['project'] == 'litellm' and r['version'] in vs]
    ok = {r['version'] for r in mine if r['day'] in (1, 2) and r['package_share'] >= .5}
    d1 = [r for r in mine if r['day'] == 1]
    print(f"  {m}: {len(vs)}, {len(ok)}, {st.median(r['all_share'] for r in d1):.3f} then {st.median(r['package_share'] for r in d1):.3f}, "
          f"not package files {st.median(r['not_package'] for r in d1):.3f}")

print('\n5. Were requests for the new version more often for metadata than requests for older ones? Release-days before 24 August')
by = defaultdict(list)
for r in pre:
    if r['all_share'] and r['package_share'] is not None:
        a, p, m = r['all_share'], r['package_share'], r['not_package']
        by[r['project']].append((1 - p * (1 - m) / a, 1 - (1 - p) * (1 - m) / (1 - a)))
up = 0
for p, x in by.items():
    n, o = st.median(a for a, _ in x), st.median(b for _, b in x)
    up += n > o
    print(f'  {p}: new {n:.3f}, older {o:.3f}')
print(f'  higher for the new version in {up} of {len(by)} libraries')

print('\n6. Which way did the shares and the releases move? Release-days before 24 August')
for lab, x in (('litellm', [r for r in pre if r['project'] == 'litellm']), ('the rest', [r for r in pre if r['project'] != 'litellm'])):
    d = [r['package_share'] - r['all_share'] for r in x]
    print(f'  {lab}: {len(d)} release-days, higher on package files {sum(v > 0 for v in d)}, median {st.median(d):+.3f}, range {min(d):+.3f} to {max(d):+.3f}')
rel = defaultdict(list)
for r in rows:
    if r['day'] in (1, 2):
        rel[r['project'], r['version']].append(r)
was = {k: any(r['all_share'] >= .5 for r in v) for k, v in rel.items()}
now = {k: any(r['package_share'] >= .5 for r in v) for k, v in rel.items()}
print('  releases no longer reaching half:', dict(Counter(k[0] for k in rel if was[k] and not now[k])))
print('  releases newly reaching half:', dict(Counter(k[0] for k in rel if now[k] and not was[k])))
