"""R-0330: offline checks for the 23 December 2026 correction (no network).
Replay from the repository root:
python3 -I studies/LH034/review/R-0330_checks.py > studies/LH034/review/R-0330_checks.txt
"""
import csv, datetime as dt, glob, gzip, json, re
from collections import defaultdict
from statistics import median

S = 'studies/'
CUT = '2026-08-24'
FIX = {'cryptography': '48.0.1', 'pyjwt': '2.13.0', 'starlette': '1.1.0', 'urllib3': '2.7.0'}
DAYS = (1, 14, 30)
rows = list(csv.DictReader(open(S + 'LH011/data/analysis/release_days.csv')))

print('A. Days counted for the four Python security fixes (LH011 release_days.csv), and at-or-newer shares recomputed from its version counts and daily totals')
tot = {}
for f in ('a', 'b'):
    for r in csv.DictReader(open(S + f'LH011/data/daily_totals_{f}.csv')):
        tot[r['project'], r['date']] = int(r['downloads'])
vt = lambda v: tuple(int(x) for x in v.split('.')) if re.fullmatch(r'\d+(\.\d+)*', v) else None
py = defaultdict(list)
for p, v in FIX.items():
    rr = {int(r['day']): r for r in rows if r['project'] == p and r['version'] == v}
    num = defaultdict(int)
    for r in csv.DictReader(open(S + f'LH011/data/counts/{p}.csv')):
        if vt(r['v']) and vt(r['v']) >= vt(v):
            num[r['date']] += int(r['downloads'])
    out = []
    for d in DAYS:
        x = rr[d]
        s = num[x['date']] / tot[p, x['date']]
        off = abs(s - float(x['share_at_or_newer']))
        assert off < 1e-4, (p, d, s, x)
        if off > 1e-6: print(f'  note: {p} day {d} differs from LH011 by {100*off:.4f} points (this check takes every plain version number, LH011 only those PyPI lists)')
        py[d].append(s)
        out.append(f"day {d} {x['date']} {100*s:.1f}%")
    last = max(r['date'] for r in rr.values())
    print(f"  {p} {v}: day 0 {rr[0]['date']}, last day used (30) {rr[30]['date']}; " + '; '.join(out))
    assert rr[30]['date'] < CUT

print('\nB. Days behind the other Python figures')
for d in (0, 1, 2, 7, 14, 30):
    x = [r for r in rows if int(r['day']) == d and r['share_at_or_newer']]
    late = [r for r in x if r['date'] >= CUT]
    print(f'  37-project medians, day {d}: {len(late)} of {len(x)} release-days on or after {CUT}, in {len({r["project"] for r in late})} projects; dates {min(r["date"] for r in x)} to {max(r["date"] for r in x)}')
ci = list(csv.DictReader(open(S + 'LH011/data/analysis/ci_releases.csv')))
n = late = part = 0
for r in ci:
    d0 = dt.date.fromisoformat(r['day0'])
    k = sum((d0 + dt.timedelta(i)).isoformat() >= CUT for i in range(3))
    late += k; part += k > 0; n += 3
print(f'  build-server comparison: {len(ci)} releases, day 0 from {min(r["day0"] for r in ci)} to {max(r["day0"] for r in ci)}; {late} of {n} release-days on or after {CUT}, in {part} releases')
g = defaultdict(lambda: ([], []))
for r in ci:
    g[r['project']][0].append(float(r['new_ci_share'])); g[r['project']][1].append(float(r['old_ci_share']))
print('  medians of project medians, new and old: ' + ' and '.join(f'{100*median(median(v[i]) for v in g.values()):.1f}%' for i in (0, 1)))

print('\nC. Node.js, read from the raw daily summaries (earliest read holding each day); shares are under E')
base = {22: (22, 23, 4), 24: (24, 22, 1), 26: (26, 12, 1)}
NEW = {(22, 23, 5), (24, 22, 3), (26, 13, 1)}
node = {}
for d in DAYS:
    day = (dt.date(2026, 10, 21) + dt.timedelta(d)).strftime('%Y%m%d')
    f = sorted(glob.glob(S + f'LH034/data/read-*/day-{day}.raw.gz'))[0]
    ver = json.loads(gzip.open(f).read())['version']
    for l, b in base.items():
        c = defaultdict(int)
        for k, q in ver.items():
            m = re.fullmatch(r'v(\d+)\.(\d+)\.(\d+)', k)
            if m and int(m[1]) == l:
                c[tuple(map(int, m.groups()))] += q
        a = sum(q for k, q in c.items() if k >= b) / sum(c.values())
        w = sum(q for k, q in c.items() if k >= b and k not in NEW) / sum(q for k, q in c.items() if k not in NEW)
        node[d, l] = (a, w)

print('\nD. PHP, Censys patched share by branch (day-30 read, raw branch_history)')
raw = json.loads(gzip.open(S + 'LH033/data/read-2026-11-21T1414Z/censys.raw.gz').read())
summ = json.load(open(S + 'LH033/data/record_v1.json'))['m1_summary']
php = defaultdict(list)
bh = raw.get('branch_history') or raw['snapshot'].get('branch_history')
flat = []
def walk(o, ctx):
    if isinstance(o, dict):
        if 'patched' in o and 'targets' in o: flat.append({**ctx, **o})
        else:
            for k, v in o.items(): walk(v, {**ctx, 'key': k})
    elif isinstance(o, list):
        for v in o: walk(v, ctx)
walk(bh, {})
for d in DAYS:
    day = (dt.date(2026, 10, 21) + dt.timedelta(d)).isoformat()
    for x in flat:
        br = str(x.get('branch') or x.get('key'))
        if day in str(x.values()) and br in summ:
            s = x['patched'] / x['targets']
            php[d].append(s)
            print(f'  day {d} {day} {br}: {100*s:.1f}% (record {summ[br]["day%d" % d]})')
    if not php[d]:
        print(f'  day {d}: raw rows not matched, record used'); php[d] = [summ[b]['day%d' % d] / 100 for b in summ]

print('\nE. Order statements, as the logs counted')
pos = lambda s, lo, hi: 'below' if s < lo else 'above' if s > hi else 'within'
for d in DAYS:
    lo, hi = min(py[d]), max(py[d])
    print(f'  day {d}: Python fixes {100*lo:.1f} to {100*hi:.1f}%; PHP {100*min(php[d]):.1f} to {100*max(php[d]):.1f}%, every branch below every fix: {max(php[d]) < lo}, above: {min(php[d]) > hi}')
    for l in base:
        a, w = node[d, l]
        print(f'    Node.js {l}: amended {100*a:.1f}% {pos(a, lo, hi)}; as written {100*w:.1f}% {pos(w, lo, hi)}')
