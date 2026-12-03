#!/usr/bin/env python3
"""R-0221: independent reproduction of LH056 record 0.1's consequential calculations, by the evidence
reviewer of 3 December 2026 (Claude Code, Opus 5.5). Written without importing or copying
scripts/tabulate.py; reads only retained files under studies/LH056/data/ and makes no network request.

Run: python3 -I studies/LH056/review/r0221_reproduce.py > studies/LH056/review/r0221_output.txt
"""
import csv, hashlib, json, re, sys
from collections import defaultdict
from datetime import datetime, date, timedelta, timezone
from pathlib import Path
from statistics import median

S = Path(__file__).resolve().parents[1]
R2 = S / 'data' / 'read-2026-12-03T1415Z'
R1 = S / 'data' / 'read-2026-11-20T1415Z'
E5 = S / 'data' / 'prebrief-2026-11-18T1319Z' / 'pypi_project_page.raw'
E5C = S / 'data' / 'closure-2026-12-03T1514Z' / 'pypi_project_page.raw'
UTC = timezone.utc


def rows(p):
    with open(p, newline='') as f:
        return list(csv.DictReader(f))


def table(rd, q, keys):
    d = defaultdict(int)
    n = defaultdict(int)
    for r in rows(rd / f'{q}.attempt1.raw'):
        k = tuple(r[x] for x in keys)
        d[k] += int(r['count'])
        n[k] += 1
    return dict(d), sum(1 for v in n.values() if v > 1)


def P(*a):
    print(*a)


# --- 0. hashes ---------------------------------------------------------------------------------------
P('== 0. retained bodies against logged SHA-256')
for rd in (R1, R2):
    ok = []
    for r in rows(rd / 'fetchlog.csv'):
        if r.get('file'):
            h = hashlib.sha256((rd / r['file']).read_bytes()).hexdigest()
            ok.append((r['name'], h == r['sha256'], r['status'], r['attempt'], r['emails_withheld']))
    P(rd.name, ok)

# --- load read 2 ---------------------------------------------------------------------------------------
Q1, d1 = table(R2, 'Q1_daily_totals', ['date'])
Q2, d2 = table(R2, 'Q2_daily_by_version', ['date', 'version'])
Q3, d3 = table(R2, 'Q3_installer', ['date', 'version', 'installer'])
Q4, d4 = table(R2, 'Q4_file_type', ['date', 'version', 'type'])
Q5, d5 = table(R2, 'Q5_system', ['date', 'version', 'system'])
Q6, d6 = table(R2, 'Q6_ci', ['date', 'version', 'installer', 'ci'])
P('duplicate keys', d1, d2, d3, d4, d5, d6)
tot = {k[0]: v for k, v in Q1.items()}

# --- 1. release list and h values from E5 ---------------------------------------------------------------
P('\n== 1. releases from E5 (18 Nov) and h')
html = E5.read_text('utf-8', 'replace')
rel = {}
for m in re.finditer(r'<h3 class="release__version">\s*<a href="/project/agent-framework/([^/"]+)/">.*?'
                     r'<time datetime="([^"]+)"', html, flags=re.S):
    rel[m.group(1)] = datetime.strptime(m.group(2), '%Y-%m-%dT%H:%M:%S%z')
P('releases parsed', len(rel))


def final(v):
    return re.fullmatch(r'\d+(\.\d+)*', v) is not None


def vk(v):
    return tuple(int(x) for x in v.split('.'))


nonfinal_after_aug = sorted(v for v, t in rel.items() if not final(v) and t >= datetime(2026, 3, 1, tzinfo=UTC))
P('non-final releases since 1 March 2026:', nonfinal_after_aug)
finals = sorted(((t, v) for v, t in rel.items() if final(v)))
comp = []
best = None
for t, v in finals:
    if best is None or vk(v) > vk(best):
        if datetime(2026, 8, 1, tzinfo=UTC) <= t <= datetime(2026, 11, 12, 23, 59, 59, tzinfo=UTC):
            comp.append((v, t))
        best = v
    # finals that are not new highs are skipped
P('comparison set from E5 rule:', [v for v, _ in comp])
H = {}
for v, t in comp:
    eod = datetime(t.year, t.month, t.day, tzinfo=UTC) + timedelta(days=1)
    nxt = [t2 for t2, v2 in finals if t < t2 < eod and vk(v2) > vk(v)]
    end = min(nxt) if nxt else eod
    H[v] = (end - t).total_seconds() / 3600
    P(f'  {v} day0 {t.date()} up {t.time()} h {H[v]:.4f} higher-on-day0 {bool(nxt)}')
D0 = {v: t.date().isoformat() for v, t in comp}
P('E5 case times', rel.get('1.26.1'), rel.get('1.26.2'))


def hrs(a, b):
    return (b - a).total_seconds() / 3600


T = lambda h, m, s: datetime(2026, 11, 17, h, m, s, tzinfo=UTC)
HC = {
    'StepSecurity': {'1.26.1': hrs(T(20, 35, 20), T(21, 6, 16)), '1.26.2': hrs(T(21, 8, 39), T(21, 16, 44))},
    'Aikido': {'1.26.1': hrs(T(20, 35, 20), T(21, 8, 39)), '1.26.2': hrs(T(21, 8, 39), T(21, 20, 0))},
}
for c in HC:
    HC[c]['pair'] = HC[c]['1.26.1'] + HC[c]['1.26.2']
    P(c, {k: round(v, 4) for k, v in HC[c].items()})

# --- 2. gap rule ---------------------------------------------------------------------------------------
P('\n== 2. gap rule')
days = sorted(tot)
d0, dn = date.fromisoformat(days[0]), date.fromisoformat(days[-1])
gap = {}
x = d0
while x <= dn:
    s = x.isoformat()
    w = [tot[(x + timedelta(k)).isoformat()] for k in range(-3, 4) if (x + timedelta(k)).isoformat() in tot]
    gap[s] = (s not in tot) or tot[s] < median(w) / 2
    x += timedelta(1)
G = sorted(k for k, v in gap.items() if v)
P(len(days), 'days held;', len(G), 'gaps:', G)
P('weekdays:', sorted({date.fromisoformat(g).strftime('%a') for g in G}))
# variant: window excluding d itself (sensitivity only, not the brief's choice)
G2 = []
for s in days:
    x = date.fromisoformat(s)
    w = [tot[(x + timedelta(k)).isoformat()] for k in (-3, -2, -1, 1, 2, 3) if (x + timedelta(k)).isoformat() in tot]
    if tot[s] < median(w) / 2:
        G2.append(s)
P('sensitivity, window excluding d:', G2)
P('17 Nov gap?', gap['2026-11-17'], '; comparison day0 gaps:', [v for v in D0 if gap[D0[v]]])
P('level: mean total 1-24 Aug', round(sum(tot[d] for d in days if d <= '2026-08-24') / 24),
  '; mean total 25 Aug-1 Dec', round(sum(tot[d] for d in days if d >= '2026-08-25') / len([d for d in days if d >= '2026-08-25'])))
P('weekend totals before 25 Aug:', [(d, tot[d]) for d in days if d <= '2026-08-24' and date.fromisoformat(d).weekday() >= 5])

# --- 3. measure 1 --------------------------------------------------------------------------------------
P('\n== 3. measure 1')
DAY = '2026-11-17'
C0 = {v: Q2.get((DAY, v)) for v in ('1.26.1', '1.26.2')}
C0['pair'] = C0['1.26.1'] + C0['1.26.2']
for u, c in C0.items():
    P(u, c, f'{100 * c / tot[DAY]:.3f}%')
for v in ('1.26.1', '1.26.2'):
    P(v, 'by table:', sum(n for k, n in Q3.items() if k[:2] == (DAY, v)), sum(n for k, n in Q4.items() if k[:2] == (DAY, v)),
      sum(n for k, n in Q5.items() if k[:2] == (DAY, v)), sum(n for k, n in Q6.items() if k[:2] == (DAY, v)),
      {k[2]: n for k, n in Q4.items() if k[:2] == (DAY, v)})

# --- 4. measure 3 --------------------------------------------------------------------------------------
P('\n== 4. measure 3')
INST = {'pip', 'uv', 'poetry', 'pdm'}


def inst(day, v=None):
    return sum(n for k, n in Q3.items() if k[0] == day and k[2] in INST and (v is None or k[1] == v))


def S0(v, day, basis):
    vs = ['1.26.1', '1.26.2'] if v == 'pair' else [v]
    if basis == 'all':
        num = sum(Q2.get((day, x), 0) for x in vs)
        if any((day, x) not in Q2 for x in vs):
            return None
        return num / tot[day]
    return sum(inst(day, x) for x in vs) / inst(day)


res = {}
for basis in ('all', 'inst'):
    ci = {v: S0(v, D0[v], basis) / (H[v] / 24) for v in D0}
    vals = sorted(ci.values())
    lo, hi, md = vals[0], vals[-1], median(vals)
    P(f'[{basis}] known {len(vals)}; min {lo:.4f} median {md:.4f} max {hi:.4f}; band {lo / md:.2f} to {hi / md:.2f}')
    P('  ', {v: round(i, 4) for v, i in ci.items()})
    for u in ('1.26.1', '1.26.2', 'pair'):
        for c in ('StepSecurity', 'Aikido'):
            I = S0(u, DAY, basis) / (HC[c][u] / 24)
            rank = 1 + sum(1 for x in vals if x > I)
            pos = 'within' if lo <= I <= hi else ('above' if I > hi else 'below')
            res[(basis, u, c)] = pos
            P(f'   {u:6} {c:12} S0 {100 * S0(u, DAY, basis):.3f}% I {I:.4f} rank {rank}/14 x median {I / md:.2f} '
              f'x max {I / hi:.3f} {pos}')
P('installer counts 17 Nov:', inst(DAY, '1.26.1'), inst(DAY, '1.26.2'), inst(DAY))


def word(basis, u):
    a, b = res[(basis, u, 'StepSecurity')], res[(basis, u, 'Aikido')]
    if a == b == 'within':
        return 'ordinary'
    if a == b:
        return 'faster' if a == 'above' else 'slower'
    return 'depends on the clock'


for u in ('1.26.1', '1.26.2', 'pair'):
    wa, wi = word('all', u), word('inst', u)
    floor = C0[u] >= 100
    made = floor and wa == wi
    P(f'reading {u}: all={wa} inst={wi} floor(C0={C0[u]})={floor} -> {wa if made else "not made"}')

# robustness of 1.26.1's 'faster' to dropping the two pre-25-August comparison releases (sensitivity only)
ci_inst = {v: S0(v, D0[v], 'inst') / (H[v] / 24) for v in D0 if v not in ('1.14.0', '1.15.0')}
P('sensitivity (not the brief): installer-only comparison without 1.14.0, 1.15.0: max', round(max(ci_inst.values()), 4),
  'min', round(min(ci_inst.values()), 4))
# How many installer fetches would 1.26.1 need to fall to the comparison max (installer basis)?
for c in ('StepSecurity', 'Aikido'):
    hi = max(S0(v, D0[v], 'inst') / (H[v] / 24) for v in D0)
    need = hi * (HC[c]['1.26.1'] / 24) * inst(DAY)
    P(f'1.26.1 {c}: installer fetches at which I equals the comparison max: {need:.1f} (observed 42)')

# post hoc: non-installer day-0 counts
P('\n== 5. post hoc: non-installer day-0 counts')
non = {v: Q2[(D0[v], v)] - inst(D0[v], v) for v in D0}
ins = {v: inst(D0[v], v) for v in D0}
P('comparison non-installer', non, 'min', min(non.values()), 'median', median(non.values()), 'max', max(non.values()))
P('comparison installer min/median/max', min(ins.values()), median(ins.values()), max(ins.values()))
P('case non-installer', C0['1.26.1'] - inst(DAY, '1.26.1'), C0['1.26.2'] - inst(DAY, '1.26.2'))

# --- 6. measure 2 --------------------------------------------------------------------------------------
P('\n== 6. measure 2')
tail = [(date(2026, 11, 17) + timedelta(k)).isoformat() for k in range(1, 15)]
for v in ('1.26.1', '1.26.2'):
    cnt = [(d, 'gap' if gap[d] else Q2.get((d, v), 'no record')) for d in tail]
    s = sum(c for d, c in cnt if isinstance(c, int))
    P(v, cnt, 'sum non-gap', s)
by = defaultdict(int)
for k, n in Q3.items():
    if k[0] in tail and not gap[k[0]] and k[1] in ('1.26.1', '1.26.2'):
        by[k[2]] += n
P('tail by installer (non-gap)', dict(by), sum(by.values()))
byt = defaultdict(int)
for k, n in Q4.items():
    if k[0] in tail and not gap[k[0]] and k[1] in ('1.26.1', '1.26.2'):
        byt[k[2]] += n
P('tail by type (non-gap)', dict(byt))
P('gap-day rows', [(d, Q2.get((d, '1.26.1')), Q2.get((d, '1.26.2')), tot[d]) for d in tail if gap[d]])

# --- 7. measure 5 --------------------------------------------------------------------------------------
P('\n== 7. measure 5')
MIR = {'bandersnatch', 'devpi', 'Nexus', 'Artifactory', 'z3c.pypimirror', 'pep381client'}


def grp(i):
    if i == '':
        return 'none'
    if i in ('pip', 'uv', 'poetry', 'pdm', 'Browser', 'requests'):
        return i
    return 'mirror' if i in MIR else 'other'


def shares(day, vs, tbl, f):
    d = defaultdict(int)
    for k, n in tbl.items():
        if k[0] == day and k[1] in vs:
            d[f(k[2])] += n
    t = sum(d.values())
    return {k: n / t for k, n in d.items()}, dict(d)


names = defaultdict(int)
for v in D0:
    for k, n in Q3.items():
        if k[0] == D0[v] and k[1] == v:
            names[k[2]] += n
P('installer names on comparison day 0s:', dict(names))
units = {'1.26.1': ['1.26.1'], '1.26.2': ['1.26.2'], 'pair': ['1.26.1', '1.26.2']}
for label, tbl, f, cats in (('installer', Q3, grp, ['pip', 'uv', 'poetry', 'pdm', 'mirror', 'Browser', 'requests', 'other', 'none']),
                            ('system', Q5, lambda s: s or 'none', ['Linux', 'none', 'Windows', 'Darwin', 'HarmonyOS'])):
    cs = {v: shares(D0[v], [v], tbl, f)[0] for v in D0}
    for c in cats:
        vals = [cs[v].get(c, 0) for v in D0]
        lo, hi = min(vals), max(vals)
        line = []
        for u, vs in units.items():
            sh, cnt = shares(DAY, vs, tbl, f)
            x = sh.get(c, 0)
            line.append(f'{u} {cnt.get(c, 0)} ({100 * x:.2f}%, {"within" if lo <= x <= hi else ("above" if x > hi else "below")})')
        P(f'  {label} {c}: ' + '; '.join(line) + f'; comp median {100 * median(vals):.2f}% range {100 * lo:.2f}-{100 * hi:.2f}%')


def ci(day, vs):
    t = sum(n for k, n in Q6.items() if k[0] == day and k[1] in vs and k[2] in ('pip', 'uv'))
    c = sum(n for k, n in Q6.items() if k[0] == day and k[1] in vs and k[2] in ('pip', 'uv') and k[3] == 'true')
    return c, t


cv = [ci(D0[v], [v]) for v in D0]
cvs = [c / t for c, t in cv]
P('CI comp median', round(100 * median(cvs), 2), 'range', round(100 * min(cvs), 2), round(100 * max(cvs), 2))
for u, vs in units.items():
    c, t = ci(DAY, vs)
    P(f'  CI {u}: {c} of {t} = {100 * c / t:.2f}%')

# --- 8. measure 6 and cross-check -------------------------------------------------------------------------
P('\n== 8. measure 6')
for d in ('2026-11-16', '2026-11-17', '2026-11-18', '2026-11-19'):
    P(d, Q2.get((d, '1.26.0')), f'{100 * Q2.get((d, "1.26.0")) / tot[d]:.2f}%', Q2.get((d, '1.26.1')), Q2.get((d, '1.26.2')), tot[d])
P('\n== 9. pypistats cross-check')
ps = json.loads((R2 / 'pypistats_overall.attempt1.raw').read_text())
wm = {r['date']: r['downloads'] for r in ps['data'] if r['category'] == 'with_mirrors'}
wo = {r['date']: r['downloads'] for r in ps['data'] if r['category'] == 'without_mirrors'}
dd = [d for d in days if d >= '2026-11-03' and d in wm]
diffs = [(d, (tot[d] - wm[d]) / wm[d]) for d in dd]
P(len(dd), 'days; >5%:', sum(1 for _, x in diffs if abs(x) > 0.05), '; largest', min(diffs, key=lambda z: -abs(z[1])))
P('17 Nov', tot['2026-11-17'], wm['2026-11-17'], wo['2026-11-17'])
alld = [d for d in days if d in wm]
P('all days', len(alld), '>5%:', sum(1 for d in alld if abs(tot[d] - wm[d]) / wm[d] > 0.05))

# --- 10. re-read ---------------------------------------------------------------------------------------
P('\n== 10. re-read comparison (read 1 cells against read 2)')
for q, ks in (('Q1_daily_totals', ['date']), ('Q2_daily_by_version', ['date', 'version']),
              ('Q3_installer', ['date', 'version', 'installer']), ('Q4_file_type', ['date', 'version', 'type']),
              ('Q5_system', ['date', 'version', 'system']), ('Q6_ci', ['date', 'version', 'installer', 'ci'])):
    a, _ = table(R1, q, ks)
    b, _ = table(R2, q, ks)
    last = max(k[0] for k in a)
    diff = [k for k in a if a[k] != b.get(k)]
    missing_in_1 = [k for k in b if k[0] <= last and k not in a]
    P(q, 'cells', len(a), 'differ', len(diff), 'new cells in read 2 to', last, len(missing_in_1),
      '17 Nov cells', sum(1 for k in a if k[0] == DAY))

# --- 11. measure 7 -------------------------------------------------------------------------------------
P('\n== 11. measure 7 (closure files)')
c = E5C.read_text('utf-8', 'replace')
P('closure page bytes', len(E5C.read_bytes()), '; "Client Challenge" present', 'Client Challenge' in c,
  '; mentions 1.26.1', '1.26.1' in c)
P('prebrief page: "Release quarantined" count', html.count('Release quarantined on Nov 17, 2026'))
for tag, d in (('prebrief', 'prebrief-2026-11-18T1319Z'), ('closure', 'closure-2026-12-03T1514Z')):
    o = json.loads(re.sub(rb'^\s*', b'', (S / 'data' / d / 'osv_query_agent_framework.raw').read_bytes()))
    P(tag, [(v['id'], v.get('published'), v.get('modified'), v.get('withdrawn'),
             sorted({x for a in v.get('affected', []) for x in a.get('versions', [])})) for v in o.get('vulns', [])])
    for r in rows(S / 'data' / d / 'fetchlog.csv'):
        P('  ', r.get('name'), r.get('status'), r.get('utc_start'), r.get('bytes'), (r.get('last_modified') or r.get('Last-Modified') or ''),
          (r.get('body_kept') or '')[:80])

# --- 12. reviewer's added checks -------------------------------------------------------------------------
P('\n== 12. reviewer checks: table agreement on comparison day 0s; h against non-installer counts')
for v in D0:
    t = [sum(n for k, n in tb.items() if k[:2] == (D0[v], v)) for tb in (Q3, Q4, Q5, Q6)]
    if any(x != Q2[(D0[v], v)] for x in t):
        P('  table totals differ', v, 'Q2', Q2[(D0[v], v)], 'Q3..Q6', t)
nonq3 = {v: sum(n for k, n in Q3.items() if k[:2] == (D0[v], v) and k[2] not in INST) for v in D0}


def ranks(xs):
    s = sorted(xs)
    return [sum(i + 1 for i, y in enumerate(s) if y == x) / s.count(x) for x in xs]


vs = list(D0)
for lab, nn in (('Q2 minus installers', non), ('Q3 non-installer', nonq3)):
    a, b = ranks([H[v] for v in vs]), ranks([nn[v] for v in vs])
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    rho = sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    xs, ys = [H[v] for v in vs], [nn[v] for v in vs]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    P(f'  {lab}: Spearman rho (h, non-installer day-0 count) = {rho:.3f}; OLS count = {my - slope * mx:.1f} + {slope:.2f} per hour')
    P(f'    fitted at h=0.5156: {my - slope * mx + slope * 0.5156:.0f}; at h=0.1347: {my - slope * mx + slope * 0.1347:.0f}; observed 224, 153')
