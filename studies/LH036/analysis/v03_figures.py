#!/usr/bin/env python3
"""LH036 interim record 0.3: per-read summaries and the EPSS step figures, from data/tables.json alone.

Usage: python3 -I studies/LH036/analysis/v03_figures.py > studies/LH036/analysis/v03_figures.out
Offline, standard library only. Summary rules as in record 0.2 (Method): Red Hat products are distinct product
names in affected_release; SUSE products are counted by their main kernel packages (kernel-default,
kernel-source, kernel-rt, kernel-64kb), live patches left out (post hoc, set at the baseline checkpoint).
"""
from pathlib import Path
import json

T = json.loads((Path(__file__).resolve().parents[1] / 'data' / 'tables.json').read_text())
READS = T['reads']
MAIN = {'kernel-default', 'kernel-source', 'kernel-rt', 'kernel-64kb'}


def p(*a):
    print(*a)


p('# EPSS')
s = T['epss_series']
dates = sorted(s)
p('first date', dates[0], 'last date', dates[-1], 'dates', len(dates))
prev = None
for d in dates:
    v = s[d]
    if prev is not None and v['epss'] != s[prev]['epss']:
        p(f"change {d}: {s[prev]['epss']} -> {v['epss']} factor {v['epss']/s[prev]['epss']:.4f} "
          f"pct {s[prev]['percentile']} -> {v['percentile']} (first read {v['first_read']})")
    prev = d
for st in T['epss_steps']:
    p('step', st['date'], st['from'], '->', st['to'], f"factor {st['to']/st['from']:.2f}", st['days_after_event'])
p('whole series factor', f"{s[dates[-1]]['epss']/s[dates[0]]['epss']:.1f}")
p('21 Nov step in percentage points', f"{(0.8213-0.00777)*100:.2f}")
p('percentile range 21 to 29 Nov', min(s[d]['percentile'] for d in dates if d >= '2026-11-21'),
  max(s[d]['percentile'] for d in dates if d >= '2026-11-21'))
p('percentile range 13 to 20 Nov', min(s[d]['percentile'] for d in dates if '2026-11-13' <= d <= '2026-11-20'),
  max(s[d]['percentile'] for d in dates if '2026-11-13' <= d <= '2026-11-20'))

for r in READS:
    pr = T['per_read'][r]
    p(f'\n# read {r}')
    k = pr['kev']
    p('KEV', k.get('state'), k.get('catalogVersion'), k.get('dateReleased'))
    rec = pr['record']
    p('CVE dateUpdated', rec['cve_dateUpdated'], 'ADP', [a['provider'] for a in rec['adp']],
      'CNA', rec['cna_cvss'], 'refs', len(rec['cve_refs']))
    p('NVD', rec['nvd_vulnStatus'], rec['nvd_lastModified'], 'metrics', rec['nvd_metrics'])
    p('OSV modified', rec['osv_modified'], 'refs', len(rec.get('osv_refs', [])), 'related', len(rec['osv_related']))
    p('Debian', [(x['package'], x['release'], x['status'], x['version']) for x in pr['debian']])
    u = pr['ubuntu']
    p('Ubuntu priority', u['priority'], {c: v[0] for c, v in u['linux'].items()}, 'notices', len(u['notices']))
    rh = pr['redhat']
    ar = rh['affected_release']
    uniq = {tuple(x) for x in ar}
    affected = [x for x in rh['package_state'] if x[2] == 'Affected']
    p('RedHat products', len({x[0] for x in ar}), 'advisories', len({x[2] for x in ar}),
      'rows', len(ar), 'distinct rows', len(uniq), 'affected rows', len(affected), affected,
      'states', sorted({x[2] for x in rh['package_state']}))
    prods = {}
    for prod, pkg, st in pr['suse']['states']:
        prods.setdefault(prod, []).append((pkg, st))
    cls = {'released': 0, 'only_affected': 0, 'only_inprogress': 0, 'not_affected': 0, 'other': 0}
    mixed = 0
    counted = 0
    for prod, rows in prods.items():
        m = [st for pkg, st in rows if pkg in MAIN]
        if not m:
            continue
        counted += 1
        ms = set(m)
        if 'Released' in ms:
            cls['released'] += 1
            if ms - {'Released'}:
                mixed += 1
        elif ms == {'Affected'}:
            cls['only_affected'] += 1
        elif ms == {'In progress'}:
            cls['only_inprogress'] += 1
        elif ms == {'Not affected'}:
            cls['not_affected'] += 1
        else:
            cls['other'] += 1
    states = [st for _, _, st in pr['suse']['states']]
    p('SUSE overall', pr['suse']['overall'], 'products named', len(prods), 'counted', counted, cls,
      'released-with-other', mixed, 'rows', len(states),
      {x: states.count(x) for x in sorted(set(states))})
    pg = pr['pages']
    p('pages', {n: (v.get('status'), (v.get('sha256') or '')[:8], (v.get('text_sha256') or '')[:8], v.get('dateModified'))
                for n, v in pg.items()})

# product-level changes in SUSE (main kernel packages) and Red Hat between consecutive reads from 16 Nov
p('\n# changes between reads from 16 November')
def suse_cls(r):
    prods = {}
    for prod, pkg, st in T['per_read'][r]['suse']['states']:
        if pkg in MAIN:
            prods.setdefault(prod, set()).add(st)
    return {k: ('Released' if 'Released' in v else '/'.join(sorted(v))) for k, v in prods.items()}
def rh_set(r):
    return {tuple(x) for x in T['per_read'][r]['redhat']['affected_release']}
for a, b in zip(READS[5:], READS[6:]):
    A, B = suse_cls(a), suse_cls(b)
    ch = {k: (A.get(k), B.get(k)) for k in set(A) | set(B) if A.get(k) != B.get(k)}
    p(f'{a} -> {b} SUSE main-package class changes:', ch)
    ra, rb = rh_set(a), rh_set(b)
    p('  RedHat new distinct rows:', sorted(rb - ra), 'removed:', sorted(ra - rb))
    pa = {tuple(x) for x in T['per_read'][a]['redhat']['package_state']}
    pb = {tuple(x) for x in T['per_read'][b]['redhat']['package_state']}
    p('  RedHat package_state removed:', sorted(pa - pb), 'added:', sorted(pb - pa))
    ua, ub = T['per_read'][a]['ubuntu'], T['per_read'][b]['ubuntu']
    p('  Ubuntu new notices:', sorted(set(ub['notices']) - set(ua['notices'])))
    oa, ob = T['per_read'][a]['record'], T['per_read'][b]['record']
    p('  OSV related added:', sorted(set(ob['osv_related']) - set(oa['osv_related'])),
      'refs added:', sorted(set(ob.get('osv_refs', [])) - set(oa.get('osv_refs', []))),
      'CVE refs added:', sorted(set(ob['cve_refs']) - set(oa['cve_refs'])))

# Ubuntu notices that carry the `linux` source package, from the retained raw body of the last read
import gzip
DATA = Path(__file__).resolve().parents[1] / 'data'
last = DATA / f'read-{READS[-1]}'
log = {x['name']: x for x in json.loads((last / 'read_log.json').read_text())}
u = json.loads(gzip.decompress((last / log['ubuntu']['file']).read_bytes()))
p(f'\n# Ubuntu notices naming the linux source package, read {READS[-1]} (published as Ubuntu gives it, no zone)')
p('page updated_at', u.get('updated_at'))
for n in sorted(u['notices'], key=lambda n: n['published']):
    for c, pkgs in n['release_packages'].items():
        for pk in pkgs:
            if pk.get('name') == 'linux':
                p(n['id'], n['published'], c, pk.get('version'))
p('updated_at by read:')
for r in READS:
    rd = DATA / f'read-{r}'
    lg = {x['name']: x for x in json.loads((rd / 'read_log.json').read_text())}
    if lg.get('ubuntu', {}).get('file'):
        p(' ', r, json.loads(gzip.decompress((rd / lg['ubuntu']['file']).read_bytes())).get('updated_at'))

# EPSS: do later reads ever return a different value for a date an earlier read held?
held, diffs = {}, 0
for r in READS:
    rd = DATA / f'read-{r}'
    lg = {x['name']: x for x in json.loads((rd / 'read_log.json').read_text())}
    d = json.loads(gzip.decompress((rd / lg['epss']['file']).read_bytes()))['data'][0]
    for x in [d] + d.get('time-series', []):
        v = (float(x['epss']), float(x['percentile']))
        if x['date'] in held and held[x['date']] != v:
            diffs += 1
        held.setdefault(x['date'], v)
p('\n# EPSS dates held', len(held), 'later-read disagreements', diffs)
