#!/usr/bin/env python3
"""LH075: why stage 4 missed its line in ranks 501 to 5,000. Offline, from the kept dates; post hoc, written after
the failure was seen. No count of requests is read.   python3 studies/LH075/scripts/why.py"""
import os
from collections import Counter, defaultdict
import common as c, frame as f
from collect import first_days

fd, have = first_days(), defaultdict(list)
for x in sorted(os.listdir(os.path.join(c.DATA, 'check'))):
    for r in c.rd('check/' + x):
        have[r['project']].append((r['version'], r['first_day']))
for b, ps in f.bands().items():
    kinds, by, clean = Counter(), defaultdict(list), [0, 0]
    for p in ps:
        old = [f.ver(v) for v, d in fd.get(p, []) if d < f.FIRST and f.ver(v)]
        t = {f.ver(v): d for v, d in have[c.norm(p)] if f.ver(v)}
        if not old or max(old) not in t:
            continue
        rel = f.releases(fd[p])
        miss = []
        for r in rel:
            v = f.ver(r['version'])
            if v not in t:
                miss.append(r); kinds['version not in the table'] += 1
            elif t[v] != r['day0']:
                miss.append(r); kinds['in the table, other day'] += 1
        # does the table hold anything of this library uploaded after its first missing release?
        if miss:
            later = any(d > min(r['day0'] for r in miss) for d in t.values())
            by['table goes on' if later else 'table holds nothing later'].append((p, len(miss), len(rel)))
        else:
            clean = [clean[0] + 1, clean[1] + len(rel)]
    n = sum(len(f.releases(fd[p])) for p in ps if p in fd and c.norm(p) in have)
    print(f'{b}: {dict(kinds)}; libraries with no miss {clean[0]}')
    for k, v in by.items():
        print(f'   {k}: {len(v)} libraries, {sum(x[1] for x in v)} releases missed; largest {sorted(v, key=lambda x: -x[1])[:6]}')
