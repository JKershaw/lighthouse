#!/usr/bin/env python3
"""LH072 evidence review (R-0341): own recomputation from kept counts. No network; does not import analyse.py or plan.py.

    python3 studies/LH072/review/evidence_checks.py > studies/LH072/review/evidence_checks.txt

Needs `packaging`. Part 8 compares the review's own six ClickPy queries (results typed in below as QUERIES) with the kept counts. Each was
SELECT date, version, extract(lower(filename), '\\.(whl\\.metadata|metadata|whl|tar\\.gz|zip)$') AS ending, count() AS n FROM pypi.pypi
WHERE project = '<library>' AND date IN (<the days shown>) GROUP BY date, version, ending ORDER BY n DESC FORMAT CSVWithNames
sent through scripts/lh_fetch.py's urlopen, LIGHTHOUSE_PROVIDER=anthropic; versions were folded here with `packaging`."""
import csv, glob, pathlib, random, statistics as st
from collections import defaultdict, Counter
from datetime import date, timedelta
from packaging.version import Version

S = pathlib.Path(__file__).resolve().parents[2]
L, H = S / 'LH011/data', S / 'LH072'
def rd(p):
    with open(p, newline='') as f: return list(csv.DictReader(f))
plus = lambda d, k: (date.fromisoformat(d) + timedelta(k)).isoformat()
med = st.median

C = defaultdict(lambda: defaultdict(lambda: defaultdict(Counter)))       # lib, date, version -> kind counts
seen = Counter()
for f in sorted(glob.glob(str(H / 'data/counts/*.csv'))):
    p = pathlib.Path(f).stem.rsplit('_', 1)[0]
    for r in rd(f):
        C[p][r['date']][r['v']][r['kind']] += int(r['n']); seen[p, r['date'], r['v'], r['kind']] += 1
vers = defaultdict(dict)
for r in rd(L / 'pypi_versions.csv'):
    if r['is_prerelease'] == 'False': vers[r['project']][r['version']] = Version(r['version'])
rels = defaultdict(list)
for r in rd(L / 'releases.csv'): rels[r['project']].append((r['version'], r['day0']))
tot = Counter()
for h in 'ab':
    for r in rd(L / f'daily_totals_{h}.csv'): tot[r['project'], r['date']] += int(r['downloads'])
pub = {r['project']: r['most_reached'] == 'yes' for r in rd(L / 'analysis/project_outcomes.csv') if r['most_reached'] != 'no outcome'}
pubrel = defaultdict(list)
for r in rd(L / 'analysis/release_outcomes.csv'): pubrel[r['project']].append((r['version'], max(float(r['share_day1']), float(r['share_day2']))))

def share(p, v, d):
    a = Counter()
    for w, k in C[p][d].items():
        new = w != '~other' and vers[p][w] >= Version(v)
        for kind, n in k.items():
            a['al'] += n; a['nal'] += n * new
            if kind == 'package': a['pk'] += n; a['npk'] += n * new
    return a['npk'] / a['pk'], a['nal'] / a['al'], 1 - a['pk'] / a['al'], a

print('0. Kept files: libraries', len(C), 'releases', sum(len(rels[p]) for p in C), 'library-days', sum(len(x) for x in C.values()),
      'duplicate cells', sum(v > 1 for v in seen.values()), 'rows without a name', sum(k['empty'] for c in C.values() for d in c.values() for k in d.values()))
gap = sorted((sum(sum(k.values()) for k in C[p][d].values()) / tot[p, d] - 1, p, d) for p in C for d in C[p])
print('   rows against LH011 kept totals, lowest and highest:', gap[0], gap[-1])
R = [(p, v, k, plus(d0, k)) + share(p, v, plus(d0, k))[:3] for p in C for v, d0 in rels[p] for k in (1, 2)]
ok = lambda i: {p: Counter(max(r[i] for r in R if r[:2] == (p, v)) >= .5 for v, _ in rels[p])[True] for p in C}
pk, al = ok(4), ok(5)
final = {p: pk[p] * 2 > len(rels[p]) if p in C else pub[p] for p in pub}
print('\n1. N on package files', sum(final.values()), 'of', len(final), '; all rows reproduce published side:', all((al[p] * 2 > len(rels[p])) == pub[p] for p in C))
print('   changed side:', [p for p in pub if final[p] != pub[p]], '; carried over:', sorted(set(pub) - set(C)))
for name, fl in (('published', pub), ('package files', final)):
    order = [r['project'] for r in rd(L / 'project_order.csv') if r['project'] in fl]
    rng = random.Random(20260927); x = [int(fl[p]) for p in order]
    b = sorted(sum(rng.choice(x) for _ in x) / len(x) for _ in range(10000))
    print(f'   interval, {name}: {b[250]:.3f} to {b[9749]:.3f}')
print('   releases reaching half among those read: all rows', sum(al.values()), ', package files', sum(pk.values()), 'of', sum(len(rels[p]) for p in C))
print('   lost releases:', {p: (al[p], pk[p], len(rels[p])) for p in C if al[p] != pk[p]})

print('\n2. The four fixes, package files (all rows); PHP from LH033')
PHP = {1: (22.1, 36.1), 2: (41.2, 70.5), 7: (52.4, 78.8), 14: (70.4, 89.7), 30: (75.0, 92.2)}
for k, (lo, hi) in PHP.items():
    x = {}
    for p, v in (('cryptography', '48.0.1'), ('pyjwt', '2.13.0'), ('starlette', '1.1.0'), ('urllib3', '2.7.0')):
        x[p] = share(p, v, plus(dict(rels[p])[v], k))
    f = [100 * s[0] for s in x.values()]
    print(f'   day {k}:', ', '.join(f'{p} {100 * s[0]:.1f} ({100 * s[1]:.1f})' for p, s in x.items()), f'| PHP {lo} to {hi}:',
          'PHP below all' if hi < min(f) else 'PHP above all' if lo > max(f) else 'overlap')

print('\n3. Shifts, package share less all-rows share, days 1 and 2')
pre = [r for r in R if r[3] < '2026-08-24']
print('   release-days on or after 24 August:', len(R) - len(pre))
for lab, x in (('all', pre), ('without litellm', [r for r in pre if r[0] != 'litellm']), ('litellm', [r for r in pre if r[0] == 'litellm'])):
    d = [100 * (r[4] - r[5]) for r in x]
    print(f'   {lab}: n {len(d)}, down {sum(v < 0 for v in d)}, up {sum(v > 0 for v in d)}, median {med(d):+.1f}, {min(d):+.1f} to {max(d):+.1f}')
print('   releases whose day-1 share rose:', Counter(r[0] for r in pre if r[2] == 1 and r[4] > r[5]), 'of', sum(r[2] == 1 for r in pre))
m = {p: med(r[6] for r in pre if r[0] == p) for p in C}
print('   not package files, library medians without litellm:', sorted(round(v, 3) for p, v in m.items() if p != 'litellm')[::26], 'median', round(med(v for p, v in m.items() if p != 'litellm'), 3), 'litellm', round(m['litellm'], 3))
print('   highest library-day without litellm:', max((round(r[6], 3), r[0], r[3]) for r in pre if r[0] != 'litellm'))
nw, od = defaultdict(list), defaultdict(list)
for p, v, k, d, *_ in pre:
    a = share(p, v, d)[3]
    nw[p].append(1 - a['npk'] / a['nal']); od[p].append(1 - (a['pk'] - a['npk']) / (a['al'] - a['nal']))
print('   metadata fraction higher for new-or-later in', sum(med(nw[p]) > med(od[p]) for p in C), 'of', len(C), '; medians of library medians without litellm: new',
      round(med(med(nw[p]) for p in C if p != 'litellm'), 3), 'older', round(med(med(od[p]) for p in C if p != 'litellm'), 3), '; litellm', round(med(nw['litellm']), 3), round(med(od['litellm']), 3))

print('\n4. Libraries passing if the line moved; read libraries on package files, the nine on published shares')
def npass(line):
    n = 0
    for p in pub:
        s = [max(r[4] for r in R if r[:2] == (p, v)) for v, _ in rels[p]] if p in C else [x for _, x in pubrel[p]]
        n += sum(x >= line for x in s) * 2 > len(s)
    return n
print('  ', {i: npass(i / 100) for i in range(44, 57)})

print('\n5. The nine unread: fraction not package files needed (a) to turn the majority, (b) for any one release to turn')
for p in sorted(set(pub) - set(C)):
    s = sorted((x for _, x in pubrel[p]), reverse=True); t = s[len(s) // 2]
    fall = 1 - sum(tot[p, f'2026-08-{d}'] for d in (25, 26, 27)) / sum(tot[p, f'2026-08-{d}'] for d in (18, 19, 20))
    print(f"   {p}: {'yes' if pub[p] else 'no'}, (a) {abs(2 * t - 1):.3f}, (b) {(2 * s[-1] - 1) if pub[p] else 1 - 2 * s[0]:.3f}, own fall in late August {fall:.3f}, largest share {s[0]:.3f}, releases {len(s)}")

print('\n6. Stages 1 and 2')
t = defaultdict(Counter)
for r in rd(H / 'data/stage1_names.csv'): t[r['project'], r['date']][r['kind']] += int(r['n'])
print('   stage 1:', len(t), 'library-days, empty names', sum(k['empty'] for k in t.values()), ', urllib3 metadata on every day', all(k['metadata'] for (p, _), k in t.items() if p == 'urllib3'))
PY = {18: (47268787, 30209003), 19: (45808710, 28933841), 20: (45011207, 28484687), 21: (42467783, 27184526), 22: (30080582, 19584718), 23: (30344490, 20620989), 24: (44012651, 20228881), 25: (46619401, 0)}
u = defaultdict(Counter)
for r in rd(H / 'data/stage2_urllib3.csv'): u[int(r['date'][-2:])][r['kind']] += int(r['n'])
for d, (a, b) in PY.items():
    n = sum(u[d].values())
    print(f"   {d} Aug: rows {100 * (n / (a + b) - 1):+.3f}%, not-package fraction {100 * ((n - u[d]['package']) / n - b / (a + b)):+.3f} points, package rows less PyPI's {u[d]['package'] - a}")
g = rd(H / 'data/read_log.csv')
print('\n7. Query log:', len(g), 'queries, rows read', sum(int(r['read_rows']) for r in g), ', status', Counter(r['http_status'] for r in g), ',', g[0]['read_utc'], 'to', g[-1]['read_utc'])
o = []
for r in g:
    lab = r['label'].split()[0] + ' ' + (r['label'].split()[1] if r['label'].startswith('S3') else '')
    if lab not in o: o.append(lab)
print('   order:', ', '.join(x.replace('S3 ', '') for x in o))
print('   first charset-normalizer query:', next(r['read_utc'] for r in g if 'charset' in r['label']))
# read at (UTC), library, release, day, rows read by the query, all rows that day, package rows, package rows at the release or newer
QUERIES = [
    ('2026-12-25T15:22:34Z', 'aiohttp', '3.14.0', '2026-06-02', 47874048, 23973691, 14337408, 7155270),
    ('2026-12-25T15:22:34Z', 'aiohttp', '3.14.2', '2026-07-21', 47874048, 23368911, 14685634, 6380208),
    ('2026-12-25T15:22:37Z', 'pydantic', '2.13.1', '2026-04-16', 73908224, 36042712, 21333242, 9222225),
    ('2026-12-25T15:22:37Z', 'pydantic', '2.13.1', '2026-04-17', 73908224, 37426868, 22519542, 9934746),
    ('2026-12-25T15:22:39Z', 'rpds-py', '2026.5.1', '2026-05-29', 44998656, 20965428, 12185900, 5993388),
    ('2026-12-25T15:22:39Z', 'rpds-py', '2026.6.3', '2026-07-01', 44998656, 23559693, 13990867, 6911676),
    ('2026-12-25T15:22:41Z', 'litellm', '1.87.0', '2026-06-03', 43819008, 21939599, 3398808, 1235824),
    ('2026-12-25T15:22:41Z', 'litellm', '1.90.1', '2026-07-01', 43819008, 21418495, 2695654, 1376347),
    ('2026-12-25T15:22:43Z', 'starlette', '1.0.1', '2026-05-22', 42442752, 20314942, 11167076, 5159637),
    ('2026-12-25T15:22:43Z', 'starlette', '1.2.1', '2026-06-02', 42442752, 21671863, 12526528, 5613463),
    ('2026-12-25T15:22:45Z', 'pyjwt', '2.13.0', '2026-05-22', 38248448, 22616441, 13907227, 7129291),
    ('2026-12-25T15:22:45Z', 'pyjwt', '2.13.0', '2026-06-20', 38248448, 15160049, 9197815, 6315428)]
print("\n8. This review's six ClickPy queries,", sum(dict((x[0], x[4]) for x in QUERIES).values()), 'rows read; differences from the kept counts')
for t, p, v, d, rr, a, pkg, new in QUERIES:
    k = share(p, v, d)[3]
    print(f"   {t} {p} {v} on {d} (query read {rr}): share {new / pkg:.4f}; all rows {a - k['al']:+d}, package rows {pkg - k['pk']:+d}, at or newer {new - k['npk']:+d}")
