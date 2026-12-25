"""Evidence review R-0345: recompute, from retained counts only, the figures in the passages changed on
25 December 2026. Replay from the repository root: python3 studies/LH014/review/title_check.py"""
import csv, glob, datetime as dt, statistics as st
from collections import defaultdict
from packaging.version import Version, InvalidVersion
D = dt.timedelta(days=1)
def rows(p): return list(csv.DictReader(open(p, newline='')))
def newer_sets(study):
    out = defaultdict(list)
    for r in rows(f'studies/{study}/data/pypi_versions.csv'):
        try: v = Version(r['version'])
        except InvalidVersion: continue
        if not v.is_prerelease: out[r['project']].append((v, r['version']))
    return out
def counts(study, project):
    c = defaultdict(dict)
    for r in rows(f'studies/{study}/data/counts/{project}.csv'):
        c[r['date']][r['v']] = c[r['date']].get(r['v'], 0) + int(r['downloads'])
    return c
def share(c, vers, version, day):
    t = c.get(day)
    if not t: return None
    s = {n for v, n in vers if v >= Version(version)}
    return sum(k for n, k in t.items() if n in s), sum(t.values())
def outcome(study, rel):
    vs = newer_sets(study); cache = {}; per = defaultdict(list); keep = {}
    for r in rel:
        p = r['project']
        if p not in cache: cache[p] = counts(study, p)
        d0 = dt.date.fromisoformat(r['day0'])
        x = {d: share(cache[p], vs[p], r['version'], str(d0 + d*D)) for d in (1, 2, 30)}
        keep[p, r['version']] = x
        f = [None if not x[d] else x[d][0]/x[d][1] for d in (1, 2)]
        ok = any(v is not None and v >= .5 for v in f)
        per[p].append((None if not ok and None in f else ok, f[0]))
    return per, keep
def summarise(name, per):
    n = len(per); unk = sum(o is None for v in per.values() for o, _ in v)
    most = sum(sum(o is True for o, _ in v) > len(v)/2 for v in per.values())
    none = sum(not any(o for o, _ in v) for v in per.values())
    d1 = [st.median(f for _, f in v if f is not None) for v in per.values()]
    print(f'{name}: {n} libraries, {sum(map(len, per.values()))} releases, unknown {unk}; most reached half '
          f'{most} ({100*most/n:.1f}%); none {none}; median library day-1 share {100*st.median(d1):.1f}%; '
          f'median day-1 share over half in {sum(x > .5 for x in d1)}')
def show(p, v, x):
    for d, s in x.items():
        if s: print(f'  {p} {v} day {d}: {s[0]:,} of {s[1]:,} = {100*s[0]/s[1]:.1f}%')
r11 = rows('studies/LH011/data/releases.csv'); r14 = rows('studies/LH014/data/releases.csv')
print('ALL LOGGED REQUESTS')
top, k11 = outcome('LH011', r11); summarise('top fifty', top)
k14 = {}
for b, n in (('A', 'ranks 51 to 500'), ('B', 'ranks 501 to 5,000')):
    per, k = outcome('LH014', [r for r in r14 if r['band'] == b]); k14.update(k); summarise(n, per)
for p, v in (('pillow', '12.3.0'), ('sentry-sdk', '2.64.0')): show(p, v, k14[p, v])
for p, v in (('requests', '2.34.0'), ('pandas', '3.0.3')): show(p, v, k11[p, v])
for r in r14 + r11:
    if (r['project'], r['version']) in {('pillow','12.3.0'),('sentry-sdk','2.64.0'),('requests','2.34.0'),('pandas','3.0.3')}:
        print('  uploaded', r['project'], r['version'], r['first_upload_utc'])
print('  requests versions from 2.34.0 on:', [(r['version'], r['day0']) for r in r11 if r['project'] == 'requests'])
print('PACKAGE FILES ALONE (LH072 counts)')
kind = defaultdict(int)
for f in glob.glob('studies/LH072/data/counts/*.csv'):
    p = f.split('/')[-1].rsplit('_', 1)[0]; seen = set()
    for r in rows(f):
        kind[p, r['date'], r['v'], r['kind']] += int(r['n'])
c72 = defaultdict(lambda: defaultdict(dict)); all72 = defaultdict(lambda: defaultdict(int))
for (p, d, v, k), n in kind.items():
    all72[p][d] += n
    if k == 'package': c72[p][d][v] = n
vs = newer_sets('LH011'); per = defaultdict(list); diffs = defaultdict(list)
for r in r11:
    p = r['project']
    if p not in c72: continue
    d0 = dt.date.fromisoformat(r['day0']); f = []
    for d in (1, 2):
        s = share(c72[p], vs[p], r['version'], str(d0 + d*D)); f.append(s and s[0]/s[1])
        a = k11[p, r['version']][d]
        if s and a and str(d0 + d*D) < '2026-08-24': diffs[p].append(100*(s[0]/s[1] - a[0]/a[1]))
        if (p, r['version']) in {('requests','2.34.0'),('pandas','3.0.3')}: show(p, r['version'], {d: s})
    per[p].append((any(x is not None and x >= .5 for x in f), f[0]))
summarise('28 reread', per)
kept = [p for p in top if p not in per]
ok = lambda v: sum(o is True for o, _ in v) > len(v)/2
print('kept as published:', sorted(kept), 'of which pass', sum(ok(top[p]) for p in kept))
print('total passing:', sum(ok(v) for v in per.values()) + sum(ok(top[p]) for p in kept), 'of', len(top))
print('no longer pass:', [p for p in per if ok(top[p]) and not ok(per[p])])
o = [x for p, v in diffs.items() if p != 'litellm' for x in v]
print(f'share change before 24 August, litellm aside: median {st.median(o):.1f} points over {len(o)} release-days; '
      f'litellm median {st.median(diffs["litellm"]):.1f}, reached half {sum(x for x, _ in per["litellm"])} of {len(per["litellm"])}')
