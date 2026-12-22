#!/usr/bin/env python3
"""Issue #23's unchecked replay points, checked offline from files already retained (22 December 2026). No network.
Every reading is post hoc: the counts and the replays' own figures were known before this was written.
Run: python3 studies/LH016/review/replay-points-2026-12-22/points.py > studies/LH016/review/replay-points-2026-12-22/points.txt"""
import csv, datetime as dt, os, sys
from collections import defaultdict
from itertools import combinations
from packaging.specifiers import SpecifierSet
from packaging.version import Version

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4))
L11, L12 = (os.path.join(ROOT, 'studies', s, 'data') for s in ('LH011', 'LH012'))
rd = lambda *p: list(csv.DictReader(open(os.path.join(*p))))

print('1. LH011: 26 of 37 projects, with related projects counted once')
out = {r['project']: r['most_reached'] == 'yes' for r in rd(L11, 'analysis', 'project_outcomes.csv') if r['most_reached'] in ('yes', 'no')}
print(f'   brief\'s unit: {sum(out.values())} of {len(out)} = {100 * sum(out.values()) / len(out):.1f}%')
links = defaultdict(set)
for r in rd(L12, 'requirements.csv'):
    a, b = r['dependent'], r['name']
    if a in out and b in out and a != b and r['which'] == 'latest at read' and r['extra_only'] == 'False':
        ops = {s.operator for s in SpecifierSet(r['specifier'])}
        if '==' in ops and '*' not in r['specifier']:
            links['exact pin'].add((a, b))
        if ops & {'==', '<', '<=', '~='}:
            links['any upper limit'].add((a, b))
        links['any requirement'].add((a, b))
AWS = ['boto3', 'botocore', 's3transfer', 'aiobotocore']
rules = {'replay X2: four AWS libraries as one': list(combinations(AWS, 2)),
         'the same, and protobuf with grpcio-status': list(combinations(AWS, 2)) + [('protobuf', 'grpcio-status')]}
rules.update({'linked if the latest version declares ' + k: sorted(links[k]) for k in ('exact pin', 'any upper limit', 'any requirement')})
for name, prs in rules.items():
    parent = {p: p for p in out}
    def f(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for a, b in prs:
        parent[f(a)] = f(b)
    g = defaultdict(list)
    for p in out:
        g[f(p)].append(p)
    lo = sum(all(out[p] for p in m) for m in g.values()); hi = sum(any(out[p] for p in m) for m in g.values())
    print(f'   {name}: {len(g)} units; reaching, a mixed unit counted no / yes: {lo} / {hi} = {100 * lo / len(g):.1f}% / {100 * hi / len(g):.1f}%')
    for m in g.values():
        if len(m) > 1:
            print('      ' + ', '.join(f'{p} ({"yes" if out[p] else "no"})' for p in sorted(m)))

print('\n2. LH011: boto3\'s older downloads against botocore\'s, either side of PyPI\'s logging change of 24 August 2026')
print('   older = uploaded more than 30 days before the day of download, or outside the study\'s window')
up = {(r['project'], r['version']): r['first_upload_utc'][:10] for r in rd(L11, 'pypi_versions.csv')}
old = defaultdict(lambda: defaultdict(int)); fresh = defaultdict(lambda: defaultdict(int))
for p in ('boto3', 'botocore'):
    for r in rd(L11, 'counts', p + '.csv'):
        d, v = r['date'], r['v']
        n = int(r['downloads'])
        u = up.get((p, v))
        young = v != '~other' and u and 0 <= (dt.date.fromisoformat(d) - dt.date.fromisoformat(u)).days <= 30
        (fresh if young else old)[p][d] += n
for lab, a, b in (('27 July to 23 August', '2026-07-27', '2026-08-23'), ('24 August (day of the change, left out of both)', '2026-08-24', '2026-08-24'), ('25 August to 27 September', '2026-08-25', '2026-09-27')):
    days = [d for d in old['boto3'] if a <= d <= b and d in old['botocore']]
    s = {(k, p): sum(t[p][d] for d in days) / len(days) / 1e6 for k, t in (('old', old), ('new', fresh)) for p in ('boto3', 'botocore')}
    print(f'   {lab}: {len(days)} days; older {s["old","boto3"]:.1f} against {s["old","botocore"]:.1f} million a day, ratio {s["old","boto3"] / s["old","botocore"]:.2f}; '
          f'newer {s["new","boto3"]:.1f} against {s["new","botocore"]:.1f}, ratio {s["new","boto3"] / s["new","botocore"]:.2f}')

print('\n3. LH012: what awscli\'s older versions, missed by the dependents rule, could hold')
R = Version({r['project']: r['R'] for r in rd(L12, 'reference.csv')}['botocore'])
older = {r['project']: (int(r['older_fetches']), r['class']) for r in rd(L12, 'analysis', 'bounds.csv')}
pin = {r['dependent_version']: r['specifier'] for r in rd(L12, 'requirements_phase2.csv')
       if r['dependent'] == 'awscli' and r['name'] == 'botocore' and r['parse'] == 'ok'}
mix = defaultdict(int)
for r in rd(L12, 'deps', 'versions', 'awscli.csv'):
    mix[r['version']] += int(r['n'])
held = sum(n for v, n in mix.items() if v in pin and pin[v].startswith('==') and Version(pin[v][2:]) < R)
unread = sum(n for v, n in mix.items() if v not in pin and v != '1.46.1')
for p in ('botocore', 's3transfer'):
    o, c = older[p]
    print(f'   {p}: older downloads {o:,}; awscli versions read as holding it back {held:,} ({100 * held / o:.1f}%); '
          f'with every unread older awscli version added {100 * (held + unread) / o:.1f}%; class already in the record: {c}')
screen = {r['dependent'] for r in rd(L12, 'pairs.csv')} if 'dependent' in rd(L12, 'pairs.csv')[0] else set()
print(f'   dependents identified by the rule (data/pairs.csv): {len(screen)}; for the rest of the 500 only the latest version and those newest in the week were read,')
print('   so whether another project\'s older versions were missed in the same way can\'t be told from the retained files')
