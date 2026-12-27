#!/usr/bin/env python3
"""R-0359: recompute the figures in the short notices of Two days for most 1.7 from retained data, and compare
its full-text section with version 1.6 (commit ef2b14e). Offline. Needs `packaging`.

    python3 studies/LH011/review/v17_notices.py > studies/LH011/review/v17_notices.txt"""
import csv, glob, os, re, statistics as st, subprocess
from collections import defaultdict
from datetime import date, timedelta
from packaging.version import Version
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
S = os.path.join(R, 'studies')
rd = lambda *p: list(csv.DictReader(open(os.path.join(S, *p), newline='')))
half = lambda xs: sum(xs) * 2 > len(xs)

ver = defaultdict(list)
for v in rd('LH011', 'data', 'pypi_versions.csv'):
    if v['is_prerelease'] == 'False':
        ver[v['project']].append(v['version'])
rel = defaultdict(dict)
for r in rd('LH011', 'data', 'analysis', 'release_outcomes.csv'):
    rel[r['project']][r['version']] = r['day0']


def load(folder, strip):
    out = defaultdict(lambda: defaultdict(list))
    for f in glob.glob(os.path.join(S, folder, 'data', 'counts', '*.csv')):
        p = os.path.basename(f)[:-4]
        p = p.rsplit('_', 1)[0] if strip else p
        for r in csv.DictReader(open(f, newline='')):
            out[p][r['date']].append((r['v'], r.get('kind', 'package'), int(r.get('n') or r['downloads'])))
    return out


def share(c, p, v, k):
    d = str(date.fromisoformat(rel[p][v]) + timedelta(k))
    newer = {x for x in ver[p] if Version(x) >= Version(v)}
    rows = [(x, n) for x, kind, n in c[p].get(d, []) if kind == 'package']
    t = sum(n for _, n in rows)
    return sum(n for x, n in rows if x in newer) / t if t else None


a, b = load('LH011', False), load('LH072', True)
hit = lambda c, p, v: any((share(c, p, v, k) or 0) >= .5 for k in (1, 2))
first = {p: [hit(a, p, v) for v in rel[p]] for p in rel}
pack = {p: [hit(b, p, v) for v in rel[p]] for p in rel if p in b}
print('releases', sum(map(len, rel.values())), 'libraries', len(rel))
print('first count, most reached half in two days:', sum(map(half, first.values())), 'of', len(first))
final = {p: half(pack[p]) if p in pack else half(first[p]) for p in first}
print('package files:', sum(final.values()), 'of', len(final), '| read', len(pack), '| carried over', len(first) - len(pack))
print('changed side:', sorted(p for p in final if final[p] != half(first[p])))
print('litellm package files, reached:', sum(pack['litellm']), 'of', len(pack['litellm']))

at = defaultdict(list)
for v in rel['litellm']:
    for k in range(1, 31):
        s = share(a, 'litellm', v, k)
        if s is not None and s >= .5:
            at[v].append(str(date.fromisoformat(rel['litellm'][v]) + timedelta(k)))
print('litellm, first count, releases at half on any of days 1 to 30:', dict(at))
at = defaultdict(set)
for v in rel['litellm']:
    for k in (1, 2):
        s = share(b, 'litellm', v, k)
        if s is not None and s >= .5:
            at[str(date.fromisoformat(rel['litellm'][v]) + timedelta(k))].add(v)
print('litellm, package files, dates at half within two days:', {d: sorted(x) for d, x in sorted(at.items())})

diff = defaultdict(list)
for p in rel:
    for v in rel[p]:
        x, y = share(a, p, v, 1), share(a, p, v, 30)
        if x is not None and y is not None:
            diff[p].append(100 * (y - x))
al = [x for xs in diff.values() for x in xs]
print('day 1 to 30: known', len(al), 'up', sum(x > 0 for x in al), 'median over releases %.2f' % st.median(al),
      'median over libraries %.2f' % st.median(st.median(x) for x in diff.values()))

f = rd('LH012', 'data', 'analysis', 'firstday_releases.csv')
by = defaultdict(list)
for r in f:
    by[r['project']].append(abs(float(r['s30']) - float(r['s2'])) <= .10)
print('LH012: releases', len(f), 'rose', sum(float(r['s30']) > float(r['s2']) for r in f), '| libraries', len(by), 'mostly within ten points', sum(map(half, by.values())))
py = rd('LH012', 'data', 'analysis', 'python.csv')
print('LH012 old Pythons: libraries', len(py), 'most even at the lower bound', [r['project'] for r in py if float(r['P_lower']) >= .5],
      'below half even at the upper', sum(float(r['P_upper']) < .5 for r in py), 'undetermined', [r['project'] for r in py if float(r['P_lower']) < .5 <= float(r['P_upper'])])
o = defaultdict(lambda: defaultdict(list))
for r in rd('LH014', 'data', 'analysis', 'release_outcomes.csv'):
    o[r['band']][r['project']].append(max(float(r['share_day1'] or 0), float(r['share_day2'] or 0)) >= .5)
dr = rd('LH014', 'data', 'drawn.csv')
for k in 'AB':
    print('LH014 band', k, 'drawn', sum(r['band'] == k for r in dr), 'released', len(o[k]), 'most reached half', sum(map(half, o[k].values())))

show = lambda ref, p: subprocess.run(['git', '-C', R, 'show', f'{ref}:{p}'], capture_output=True, text=True, check=True).stdout
P = 'articles/two-days-for-most.md'
new, old = open(os.path.join(R, P)).read(), show('ef2b14e', P)
print('ef2b14e equals HEAD for the piece:', old == show('HEAD', P))
o6 = [l[2:] for l in old.splitlines() if re.match(r'> \*\*(Correction|Later evidence)', l)]
n7 = [l for l in new.split('## Full text of the corrections')[1].split('\n---\n')[0].splitlines() if re.match(r'\*\*(Correction|Later evidence)', l)]
print('full-text entries', len(n7), 'old notices', len(o6))
for i, (x, y) in enumerate(zip(o6, n7), 1):
    xw, yw = x.split(' '), y.split(' ')
    import difflib
    print(i, 'identical' if x == y else [(' '.join(xw[i1:i2]), '->', ' '.join(yw[j1:j2])) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, xw, yw, False).get_opcodes() if t != 'equal'])
strip = lambda t: re.split(r'\n---\n', re.sub(r'(?m)^> .*\n', '', re.sub(r'(?s)## Full text of the corrections.*?(?=\n---\n)', '', t)))[0]
strip_h = lambda t: '\n'.join(l for l in strip(t).splitlines() if not l.startswith('- 2026-12-27')).strip()
print('body outside notices, header line and full-text section unchanged:', strip_h(new) == strip_h(old))
Q = 'articles/short/two-days-for-most.md'
print('short form, the same:', strip_h(open(os.path.join(R, Q)).read()) == strip_h(show('ef2b14e', Q)))
