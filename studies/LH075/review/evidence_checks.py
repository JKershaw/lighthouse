"""LH075 evidence review (R-0381), 1 January 2027: a recomputation that imports none of the study's scripts. Offline.
  python3 studies/LH075/review/evidence_checks.py > studies/LH075/review/evidence_checks.txt
Needs numpy and packaging. Intervals use numpy's generator, so they can differ from the record's by a few tenths."""
import csv, glob, hashlib, os, re
from collections import defaultdict
from datetime import date, timedelta
import numpy as np
from packaging.version import Version, InvalidVersion

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
S = os.path.join(HERE, '..', '..')
canon = lambda s: re.sub('[-_.]+', '-', s).lower()
plus = lambda d, k: str(date.fromisoformat(d) + timedelta(k))
med = lambda x: float(np.median(x)) if len(x) else float('nan')


def read(p):
    with open(p, newline='') as fh:
        return list(csv.DictReader(fh))


def final(s, memo={}):
    if s not in memo:
        try:
            v = Version(s)
            memo[s] = None if v.is_prerelease else v      # is_prerelease covers .dev too
        except InvalidVersion:
            memo[s] = None
    return memo[s]


# ---- bands
TOOLS = set('pip setuptools wheel uv virtualenv pipenv pipx poetry poetry-core pdm pdm-backend hatchling flit-core build '
            'setuptools-scm scikit-build-core maturin'.split())
HID = set(re.findall(r'\b[0-9a-f]{64}\b', open(os.path.join(S, 'LH066', 'brief.md')).read()))
aside = lambda p: canon(p) in ('litellm', 'agent-framework') or hashlib.sha256(canon(p).encode()).hexdigest() in HID
rank = [r['project'] for r in sorted(read(os.path.join(D, 'frame', 'ranking_2026_09.csv')), key=lambda r: (-int(r['n']), r['project']))]
rank = [p for p in rank if canon(p) not in TOOLS]
band = {'T': rank[:50], 'A': rank[50:500],
        'B': sorted(rank[500:5000], key=lambda p: hashlib.sha256(('LH075-20261229:' + p).encode()).hexdigest())[:900]}
LAB = {'T': 'top 50', 'A': '51-500', 'B': '501-5,000'}

# ---- dates, one per distinct version
first, began = defaultdict(dict), {}
for f in glob.glob(os.path.join(D, 'dates', '*.csv')):
    for r in read(f):
        p, d, v = r['project'], r['first_day'], final(r['version'])
        began[p] = min(began.get(p, d), d)
        if v is not None:
            first[p][v] = min(first[p].get(v, d), d)
table = defaultdict(dict)
for f in glob.glob(os.path.join(D, 'check', '*.csv')):
    for r in read(f):
        v = final(r['version'])
        if v is not None:
            table[r['project']][v] = min(table[r['project']].get(v, r['first_day']), r['first_day'])


def qualifying(p):
    """(version, day0, version replaced) by the brief's rule, written as a definition over the whole set."""
    out = []
    for v, d in first[p].items():
        if '2026-10-13' <= d <= '2026-11-25':
            before = [w for w, e in first[p].items() if e < d]
            same = [w for w, e in first[p].items() if e == d and w < v]
            if before and v > max(before):          # versions of one day all count, in version order
                out.append((v, d, max(before)))
    return out


# ---- counts
cnt = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
for f in glob.glob(os.path.join(D, 'counts', '*.csv')):
    for r in read(f):
        cnt[r['project']][r['date']]['~' if r['v'] == '~other' else final(r['v'])] += int(r['n'])


def sh(p, d, v):
    day = cnt[p].get(d)
    return sum(n for w, n in day.items() if w != '~' and w >= v) / sum(day.values()) if day else None


rows = []
for b in 'TAB':
    for p in band[b]:
        if aside(p):
            continue
        for v, d, old in qualifying(p):
            if p == 'boto3' and any(plus(d, k) == '2026-11-17' for k in (-1, 0, 1, 2)):
                continue
            rows.append(dict(b=b, p=p, v=v, d=d, old=old, eve=sh(p, plus(d, -1), old) if plus(first[p][old], 14) <= d else None,
                             s={k: sh(p, plus(d, k), v) for k in range(0, 15) if plus(d, k) <= '2026-11-30'}))
print('releases', {LAB[b]: sum(r['b'] == b for r in rows) for b in 'TAB'}, '| any day 1 or 2 missing:', sum(r['s'][k] is None for r in rows for k in (1, 2)))
days = [plus('2026-10-12', k) for k in range(50)]
tot = np.array([sum(sum(cnt[p].get(d, {}).values()) for p in cnt) for d in days], float)
print('gap days:', [days[i] for i in range(50) if tot[i] < .5 * np.median(tot[max(0, i - 3):i + 4])])
print('library-days with no rows:', sum(d not in cnt[p] for p in cnt for d in days))

# ---- the tests
rng = np.random.default_rng(381)
N = 10000


def outcome(keep=lambda r: True, ks=(1, 2), line=.5):
    by = {b: defaultdict(list) for b in 'TAB'}
    for r in rows:
        if keep(r):
            by[r['b']][r['p']].append(any(r['s'][k] is not None and r['s'][k] >= line for k in ks))
    return {b: np.array([sum(x) * 2 > len(x) for x in by[b].values()], float) for b in 'TAB'}


def resample(x, f):
    return f(x[rng.integers(0, len(x), (N, len(x)))], axis=1)


def show(title, o, pairs=(('A', 'B'),), shares=False):
    line = '; '.join(f'{LAB[b]} {o[b].sum():.0f}/{len(o[b])}' for b in 'TAB')
    if shares:
        line += ' | ' + ', '.join('%.1f (%.1f to %.1f)' % (100 * o[b].mean(), *np.percentile(100 * resample(o[b], np.mean), [2.5, 97.5])) for b in 'TAB')
    for x, y in pairs:
        lo, hi = np.percentile(100 * (resample(o[x], np.mean) - resample(o[y], np.mean)), [2.5, 97.5])
        line += f' | {LAB[x]} less {LAB[y]} {100 * (o[x].mean() - o[y].mean()):.1f} ({lo:.1f} to {hi:.1f})'
        if (x, y) == ('A', 'B'):
            line += ' ' + ('step' if lo > 0 else 'reverse' if hi < 0 else 'no step of 10+' if hi < 10 else 'not settled')
    print(f'{title}: {line}')


AB, ALL = (('A', 'B'),), (('A', 'B'), ('T', 'A'), ('T', 'B'))
old14 = {canon(r['project']) for r in read(os.path.join(S, 'LH014', 'data', 'drawn.csv'))}
old11 = {canon(r['project']) for r in read(os.path.join(S, 'LH011', 'data', 'project_order.csv'))}
bad = {r['p'] for r in rows if table[canon(r['p'])].get(r['v']) != r['d']}
show('primary', outcome(), ALL, True)
show('check 1', outcome(lambda r: canon(r['p']) not in old14))
show('check 2', outcome(lambda r: canon(r['p']) not in {'hatch', 'editables', 'identify', 'cfgv', 'nodeenv'} and began[r['p']] <= '2026-04-12'))
show('check 3', outcome(ks=(2,)))
show('check 4a', outcome(line=.45))
show('check 4b', outcome(line=.55))
show('check 5', outcome(lambda r: r['p'] not in bad), ALL, True)
show('not confirmed (post hoc)', outcome(lambda r: r['p'] in bad))

E, R = ({b: defaultdict(list) for b in 'TAB'} for _ in 'ER')
for r in rows:
    if r['eve'] is not None:
        E[r['b']][r['p']].append(r['eve'])
        if r['eve'] >= .5:
            R[r['b']][r['p']].append(r['s'][2] / r['eve'])
for t, m in (('second 1, eve share', E), ('second 2, day 2 over eve', R)):
    x = {b: np.array([med(v) for v in m[b].values()]) for b in 'TAB'}
    lo, hi = np.percentile(resample(x['A'], np.median) - resample(x['B'], np.median), [2.5, 97.5])
    print(t, {LAB[b]: (round(med(x[b]), 4), len(x[b])) for b in 'TAB'}, f'A less B {med(x["A"]) - med(x["B"]):.4f} ({lo:.4f} to {hi:.4f})')
for b in 'TAB':
    by = defaultdict(list)
    for r in rows:
        if r['b'] == b:
            by[r['p']].append(r)
    mine = {canon(p) for p in by}
    print(f'{LAB[b]}: {sum(map(len, by.values()))} releases, {sum(max(r["s"][1], r["s"][2]) >= .5 for v in by.values() for r in v)} reached half; '
          f'median day-1 share {100 * med([med([r["s"][1] for r in v]) for v in by.values()]):.1f}; one release {sum(len(v) == 1 for v in by.values())} of {len(by)}; '
          f'most releases by one library {max(map(len, by.values()))}; LH011 {len(mine & old11)}, LH014 {len(mine & old14)}')

# ---- looking for a fault (all post hoc)
print('\nFAULT SEARCH, all post hoc')
print('shares over the days after release, libraries (median of medians); same releases at each day are those with that day read')
for b in 'TAB':
    line = []
    for k in (0, 1, 2, 3, 5, 7, 10, 14):
        by = defaultdict(list)
        for r in rows:
            if r['b'] == b and r['d'] <= '2026-11-16' and r['s'].get(k) is not None:
                by[r['p']].append(r['s'][k])
        line.append(f'd{k} {100 * med([med(v) for v in by.values()]):.1f}')
    print(' ', LAB[b], *line, f'({len(by)} libraries)')

# the same libraries in the published counts (all logged requests, April to August) and here
pub, pubcnt = [], defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
for st in ('LH011', 'LH014'):
    for r in read(os.path.join(S, st, 'data', 'releases.csv')):
        pub.append(dict(b=r.get('band', 'T'), p=r['project'], v=final(r['version']), d=r['day0'], old=final(r['replaced_version']), up=r['replaced_first_upload_utc'][:10]))
    for f in glob.glob(os.path.join(S, st, 'data', 'counts', '*.csv')):
        for r in read(f):
            pubcnt[os.path.basename(f)[:-4]][r['date']]['~' if r['v'].startswith('~') else final(r['v'])] += int(r['downloads'])


def psh(p, d, v):
    day = pubcnt[p].get(d)
    return sum(n for w, n in day.items() if w not in ('~', None) and w >= v) / sum(day.values()) if day else None


def per_library(rs):
    by = defaultdict(list)
    for p, x in rs:
        by[p].append(x)
    return {p: med(v) for p, v in by.items()}


for r in pub:
    r['s'] = {k: psh(r['p'], plus(r['d'], k), r['v']) for k in (1, 2)}
    r['eve'] = psh(r['p'], plus(r['d'], -1), r['old']) if r['old'] is not None and plus(r['up'], 14) <= r['d'] and r['old'] in {w for d in pubcnt[r['p']].values() for w in d} else None
passes = lambda rs: {p: x > .5 for p, x in {p: float(np.mean([max(r['s'][1], r['s'][2]) >= .5 for r in rs if r['p'] == p])) for p in {r['p'] for r in rs}}.items()}
print('the published 26/37, 25/52 and 9/35 again:', [(sum(x.values()), len(x)) for x in (passes([r for r in pub if r['b'] == b]) for b in 'TAB')])
canonrows = [dict(r, p=canon(r['p'])) for r in rows]
both = {r['p'] for r in pub} & {r['p'] for r in canonrows}
for b in 'TAB':
    o, n = [r for r in pub if r['b'] == b and r['p'] in both], [r for r in canonrows if r['b'] == b and r['p'] in both]
    ps = {r['p'] for r in o} & {r['p'] for r in n}
    if not ps:
        continue
    o, n = [r for r in o if r['p'] in ps], [r for r in n if r['p'] in ps]
    a, c = per_library((r['p'], r['s'][1]) for r in o), per_library((r['p'], r['s'][1]) for r in n)
    diff = [c[p] - a[p] for p in ps]
    print(f'  {LAB[b]}, {len(ps)} libraries releasing in both: passed {sum(passes(o).values())} then, {sum(passes(n).values())} now; '
          f'median day-1 share {100 * med(list(a.values())):.1f} then, {100 * med(list(c.values())):.1f} now; median change {100 * med(diff):.1f} points, lower in {sum(x < 0 for x in diff)}')
print('shortfall: eve share, and eve less day-2 share, median library, points')
for name, rs in (('published', pub), ('LH075', canonrows)):
    for b in 'TAB':
        x = [r for r in rs if r['b'] == b and r['eve'] is not None and r['s'][2] is not None]
        e, g = per_library((r['p'], r['eve']) for r in x), per_library((r['p'], r['eve'] - r['s'][2]) for r in x)
        q = per_library((r['p'], r['s'][2] / r['eve']) for r in x if r['eve'] >= .5)
        print(f'  {name} {LAB[b]}: eve {100 * med(list(e.values())):.1f} ({len(e)}), shortfall {100 * med(list(g.values())):.1f}, ratio where eve at least half {med(list(q.values())):.2f} ({len(q)})')
print('published releases whose days 1 and 2 are both after 24 August, when the log already held package files alone')
for b in 'TAB':
    x = [r for r in pub if r['b'] == b and plus(r['d'], 1) > '2026-08-24']
    y = [r for r in pub if r['b'] == b and plus(r['d'], 2) < '2026-08-24' and r['p'] in {z['p'] for z in x}]
    a, c = per_library((r['p'], r['s'][1]) for r in y), per_library((r['p'], r['s'][1]) for r in x)
    k = [p for p in a if p in c]
    print(f'  {LAB[b]}: {len(x)} releases, {sum(max(r["s"][1], r["s"][2]) >= .5 for r in x)} reached half; {sum(passes(x).values())} of {len(c)} libraries; of the {len(a)} with earlier releases, {sum(passes(y).values())} passed on those and {sum(v for p, v in passes(x).items() if p in a)} on these; '
          f'in {len(k)} with earlier ones, median day-1 share {100 * med([a[p] for p in k]):.1f} before, {100 * med([c[p] for p in k]):.1f} after, median change {100 * med([c[p] - a[p] for p in k]):.1f}')
print('share of the newest version or later, Tuesday 18 August against Tuesday 25 August, published counts, libraries with no release 4 to 25 August')
for b in 'TAB':
    ch = []
    for p in {r['p'] for r in pub if r['b'] == b}:
        rs = [r for r in pub if r['p'] == p]
        if any('2026-08-04' <= r['d'] <= '2026-08-25' for r in rs) or not [r for r in rs if r['d'] < '2026-08-04']:
            continue
        v = max(r['v'] for r in rs if r['d'] < '2026-08-04')
        x, y = psh(p, '2026-08-18', v), psh(p, '2026-08-25', v)
        if x is not None and y is not None:
            ch.append((x, y))
    if ch:
        print(f'  {LAB[b]}: {len(ch)} libraries, median {100 * med([x for x, _ in ch]):.1f} then {100 * med([y for _, y in ch]):.1f}, median change {100 * med([y - x for x, y in ch]):.1f}, lower in {sum(y < x for x, y in ch)}')
print('volume: requests a day over the 50 days read, against the September ranking over 30, by library')
sept = {r['project']: int(r['n']) / 30 for r in read(os.path.join(D, 'frame', 'ranking_2026_09.csv'))}
for b in 'TAB':
    x = [sum(sum(d.values()) for d in cnt[p].values()) / 50 / sept[p] for p in cnt if p in band[b]]
    print(f'  {LAB[b]}: median {med(x):.2f}, 5th and 95th centile {np.percentile(x, 5):.2f} and {np.percentile(x, 95):.2f}')
print('largest single-day fall of the pooled total from the day a week before: %.2f' % min(tot[i] / tot[i - 7] for i in range(7, 50)))
print('pre-releases: releasing libraries with a pre-release first logged 1 September to 30 November, and the pass rate without them')
pre = defaultdict(int)
for f in glob.glob(os.path.join(D, 'dates', '*.csv')):
    for r in read(f):
        if final(r['version']) is None and r['first_day'] >= '2026-09-01':
            pre[r['project']] += 1
show('  without them', outcome(lambda r: not pre[r['p']]))
top = defaultdict(list)
for r in rows:
    top[r['b'], r['p']].append(r)
print('releases overtaken by a later one on day 1 or 2 count the later one too; first release only of each library:')
firsts = {id(min(v, key=lambda r: (r['d'], r['v']))) for v in top.values()}
show('  first release only', outcome(lambda r: id(r) in firsts))
show('  libraries with one release', outcome(lambda r: len(top[r['b'], r['p']]) == 1))
show('  libraries with two or more', outcome(lambda r: len(top[r['b'], r['p']]) > 1))
print('late dates: if every unconfirmed release, or every release, in 501-5,000 were dated one day late, its true days 1 and 2 would be the days read as 0 and 1')
base = outcome()
for name, hit in (('unconfirmed libraries only', lambda r: r['p'] in bad), ('every library', lambda r: True)):
    by = defaultdict(list)
    for r in rows:
        if r['b'] == 'B':
            by[r['p']].append(any(r['s'][k] >= .5 for k in ((0, 1) if hit(r) else (1, 2))))
    show('  ' + name, dict(base, B=np.array([sum(x) * 2 > len(x) for x in by.values()], float)))
d1 = {b: np.array(list(per_library((r['p'], r['s'][1]) for r in rows if r['b'] == b).values())) for b in 'AB'}
lo, hi = np.percentile(100 * (resample(d1['A'], np.median) - resample(d1['B'], np.median)), [2.5, 97.5])
print(f'median library day-1 share, 51-500 less 501-5,000: {100 * (med(d1["A"]) - med(d1["B"])):.1f} points ({lo:.1f} to {hi:.1f})')
