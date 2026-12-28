#!/usr/bin/env python3
"""LH036 interim record 0.5: per-read summaries and the EPSS figures, from data/tables.json and the retained bodies.

Usage: python3 -I studies/LH036/analysis/v05_figures.py > studies/LH036/analysis/v05_figures.out
v04_figures.py (record 0.4) unchanged, except this header, the count of dates held after 0.3 (no upper bound was applied there,
so its label is corrected) and tolerance of NVD's ssvc entry, which has no type or score; the sections after "# v05 additions" are new in record 0.5.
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
p('percentile range 21 to 29 Nov', min(s[d]['percentile'] for d in dates if '2026-11-21' <= d <= '2026-11-29'),
  max(s[d]['percentile'] for d in dates if '2026-11-21' <= d <= '2026-11-29'))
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
    p(f'{a} -> {b} SUSE main-package class changes:', dict(sorted(ch.items())))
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

# ---------------------------------------------------------------------------------------------------------------
# v04 additions (record 0.4, to the read of 14 December 2026)
# ---------------------------------------------------------------------------------------------------------------
import re
from datetime import date
from hashlib import sha256
from html import unescape

p('\n# v04 additions')


def raw(r, name):
    rd = DATA / f'read-{r}'
    lg = {x['name']: x for x in json.loads((rd / 'read_log.json').read_text())}
    row = lg.get(name, {})
    if row.get('status') != 200 or not row.get('file') or not (rd / row['file']).exists():
        return None
    return gzip.decompress((rd / row['file']).read_bytes())


def text_of(html):  # copied from scripts/tabulate.py, unchanged
    html = re.sub(r'(?s)<(script|style).*?</\1>', '', html)
    s = unescape(re.sub(r'<[^>]+>', '\n', html))
    s = re.sub(r'[ \t\r]+', ' ', s)
    return [line.strip() for line in s.split('\n') if line.strip()]


D = date.fromisoformat
E = {'E0': '2026-10-15', 'E1': '2026-10-24', 'E2': '2026-10-27', 'E3': '2026-10-29'}

p('\n## Day counts')
p('read of 14 December is day', (D('2026-12-14') - D(E['E0'])).days, 'after E0 (2026-10-15), by calendar date')
p('read of 30 November was day', (D('2026-11-30') - D(E['E0'])).days, 'after E0')
p('scheduled stop (last read on or before 2027-01-13): 2027-01-11 is day', (D('2027-01-11') - D(E['E0'])).days)

p('\n## EPSS runs (consecutive dates with the same score), with percentile range')
runs = []
for d in dates:
    v = s[d]
    if runs and runs[-1]['epss'] == v['epss']:
        runs[-1]['to'] = d
        runs[-1]['pcts'].append(v['percentile'])
    else:
        runs.append({'from': d, 'to': d, 'epss': v['epss'], 'pcts': [v['percentile']]})
prev = None
for ru in runs:
    f = '' if prev is None else f"factor {ru['epss']/prev:.4f}"
    p(f"  {ru['from']} to {ru['to']}: {ru['epss']} pct {min(ru['pcts'])} to {max(ru['pcts'])} {f}")
    prev = ru['epss']

p('\n## EPSS daily values from 25 November')
for d in dates:
    if d >= '2026-11-25':
        p(' ', d, s[d]['epss'], s[d]['percentile'], 'first read', s[d]['first_read'])

pairs = list(zip(dates, dates[1:]))
ups = [(a, b) for a, b in pairs if s[b]['epss'] > s[a]['epss']]
downs = [(a, b) for a, b in pairs if s[b]['epss'] < s[a]['epss']]
flat = [(a, b) for a, b in pairs if s[b]['epss'] == s[a]['epss']]
p('\n## EPSS day-on-day pairs', len(pairs), 'up', len(ups), 'down', len(downs), 'unchanged', len(flat))
for a, b in downs:
    f = s[b]['epss'] / s[a]['epss']
    p(f"  fall {b}: {s[a]['epss']} -> {s[b]['epss']} factor {f:.4f} (inverse {1/f:.4f}; step needs >= 2)",
      f"in points {(s[a]['epss'] - s[b]['epss'])*100:.3f}",
      'days after', {e: (D(b) - D(v)).days for e, v in E.items()},
      'days after the 21 Nov step', (D(b) - D('2026-11-21')).days,
      'first read', s[b]['first_read'])
mx = max(s[d]['epss'] for d in dates)
p('max score', mx, 'first date', min(d for d in dates if s[d]['epss'] == mx),
  'last date', max(d for d in dates if s[d]['epss'] == mx))
p('max / first-date score', f"{mx / s[dates[0]]['epss']:.1f}")
p('last-date score', s[dates[-1]]['epss'], 'pct', s[dates[-1]]['percentile'],
  'last / first-date score', f"{s[dates[-1]]['epss'] / s[dates[0]]['epss']:.1f}",
  'last / 21 Nov value', f"{s[dates[-1]]['epss'] / s['2026-11-21']['epss']:.4f}",
  'last / max', f"{s[dates[-1]]['epss'] / mx:.4f}")
p('dates held after 0.3 (30 Nov on):', len([d for d in dates if d >= '2026-11-30']))
p('steps in tables.json:', [st['date'] for st in T['epss_steps']])

# The comparison flaw of record 0.3 (LH054's, CVE-2026-99288), read only, from LH054's tables.json (not edited).
L54 = Path(__file__).resolve().parents[2] / 'LH054' / 'data' / 'tables.json'
if L54.exists():
    s54 = json.loads(L54.read_text())['epss_series']
    p('\n## LH054 comparison flaw (CVE-2026-99288), 9 to 13 December (post hoc, one flaw, not a test)')
    for d in sorted(s54):
        if '2026-12-09' <= d <= '2026-12-13':
            p(' ', d, s54[d]['epss'], s54[d]['percentile'])

p('\n## KEV per read: version, released, entries, CVE id present in body')
for r in READS:
    b = raw(r, 'kev')
    if b is None:
        p(' ', r, 'no body')
        continue
    k = json.loads(b)
    p(' ', r, k.get('catalogVersion'), k.get('dateReleased'), len(k['vulnerabilities']),
      'id in body:', b'CVE-2026-98432' in b)

p('\n## CVE record ADP containers, from the raw body of each read from 30 November')
for r in READS[9:]:
    c = json.loads(raw(r, 'cve_org'))
    p(' ', r, 'dateUpdated', c['cveMetadata']['dateUpdated'])
    for a in c['containers'].get('adp', []):
        pm = a['providerMetadata']
        p('   ', pm['shortName'], 'type', a.get('x_adpType'), 'dateUpdated', pm['dateUpdated'],
          'metrics' if a.get('metrics') else 'no metrics',
          'affected', [(x['vendor'], x['product'], x['versions'], x.get('defaultStatus')) for x in a.get('affected', [])],
          'refs', [x['url'] for x in a.get('references', [])])
    refs = set(x['url'] for x in c['containers']['cna'].get('references', []))
    for a in c['containers'].get('adp', []):
        refs |= set(x['url'] for x in a.get('references', []))
    p('    distinct references', len(refs), 'CISA container:', any('CISA' in a['providerMetadata']['shortName'] for a in c['containers'].get('adp', [])))
first_seen = {}
for r in READS:
    for a in T['per_read'][r]['record']['adp']:
        first_seen.setdefault(a['provider'], r)
p('  first read showing each ADP provider:', first_seen)

p('\n## NVD from the raw body, reads from 30 November')
for r in READS[9:]:
    c = json.loads(raw(r, 'nvd'))['vulnerabilities'][0]['cve']
    cfg = sum(len(n['cpeMatch']) for cf in c.get('configurations', []) for n in cf['nodes'])
    p(' ', r, c['vulnStatus'], c['lastModified'], 'refs', len(c['references']), 'config entries', cfg,
      'metrics', {k: [(m.get('type'), (m.get('cvssData') or {}).get('baseScore')) for m in v] for k, v in c['metrics'].items()},
      'affected sources', [a['source'] for a in c.get('affected', [])])
    for x in c['references']:
        if 'sonicwall' in x['url'] or 'siemens' in x['url']:
            p('    ref', x['url'], 'source', x['source'], 'tags', x.get('tags'))

p('\n## changes between consecutive reads from 30 November (Debian, Ubuntu derivative packages, OSV related)')
def ub_states(r):
    u = json.loads(raw(r, 'ubuntu'))
    return {(pk['name'], st['release_codename']): (st['status'], st.get('description'))
            for pk in u['packages'] for st in pk['statuses']}
for a, b in zip(READS[9:], READS[10:]):
    da = [(x['package'], x['release'], x['status'], x['version']) for x in T['per_read'][a]['debian']]
    db = [(x['package'], x['release'], x['status'], x['version']) for x in T['per_read'][b]['debian']]
    p(f'{a} -> {b}')
    p('  Debian removed', sorted(set(da) - set(db)), 'added', sorted(set(db) - set(da)))
    A, B = ub_states(a), ub_states(b)
    p('  Ubuntu package entries changed', {k: (A.get(k), B.get(k)) for k in sorted(set(A) | set(B)) if A.get(k) != B.get(k)})
    oa, ob = T['per_read'][a]['record'], T['per_read'][b]['record']
    p('  OSV related removed', sorted(set(oa['osv_related']) - set(ob['osv_related'])))
last_ub = ub_states(READS[-1])
p('Ubuntu entries pending at the last read:', sorted(k for k, v in last_ub.items() if v[0] == 'pending'))
p('Ubuntu entries needed at the last read:', sorted(k for k, v in last_ub.items() if v[0] == 'needed'))

p('\n## SUSE: page stamp, advisory stamps, Liberty 9.6 EMS entry')
MON = {m: i for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(), 1)}
for r in READS[9:]:
    t = raw(r, 'suse').decode('utf-8', 'replace')
    lm = re.search(r'CVE page last modified:\s*([^<]+)<', t)
    pubs = re.findall(r'([A-Z][A-Za-z-]+-\d{4}:\d+(?:-\d+)?)\s*(?:</a>)?\s*,\s*published ([A-Z][a-z]{2} [A-Z][a-z]{2} +\d+ [\d:]+ [A-Z]+ \d{4})', unescape(re.sub(r'<[^>]+>', ' ', t)))
    stamps = re.findall(r'published ([A-Z][a-z]{2} [A-Z][a-z]{2} +\d+ [\d:]+ [A-Z]+ \d{4})', t)
    def key(st):
        _, mo, dd, hms, _z, yy = st.split()
        return (int(yy), MON[mo], int(dd), hms)
    p(' ', r, 'last modified', lm.group(1).strip() if lm else None, 'published stamps', len(stamps),
      'earliest', min(stamps, key=key) if stamps else None)
    if r == READS[-1]:
        for adv, st in pubs:
            if key(st) >= (2026, 11, 30, ''):
                p('    stamped on or after 30 Nov:', adv, st)
    txt = ' '.join(text_of(t))
    m = re.search(r'SUSE Liberty Linux 9\.6 EMS (.*?) Patchnames: (\S+)', txt)
    if m:
        pk = re.findall(r'(\S+) >= (\S+)', m.group(1))
        p('    Liberty 9.6 EMS: packages', len(pk), 'first', pk[0], 'versions', sorted({v for _, v in pk}), 'patchname', m.group(2))
    else:
        p('    Liberty 9.6 EMS: no entry')

p('\n## Pages: Anthropic extracted-text difference, 30 November -> 3 December')
ta = text_of(raw('2026-11-30T1416Z', 'anthropic').decode('utf-8', 'replace'))
tb = text_of(raw('2026-12-03T1414Z', 'anthropic').decode('utf-8', 'replace'))
p('  lines only in 30 Nov:', [x for x in ta if x not in tb])
p('  lines only in 3 Dec:', [x for x in tb if x not in ta])
p('  text hashes', sha256('\n'.join(ta).encode()).hexdigest()[:8], sha256('\n'.join(tb).encode()).hexdigest()[:8])
for name in ('anthropic', 'almalinux'):
    p(' ', name, 'text hash by read from 30 Nov:', [(r, (T['per_read'][r]['pages'][name].get('text_sha256') or '')[:8]) for r in READS[9:]])
    p(' ', name, 'body hash by read from 30 Nov:', [(r, (T['per_read'][r]['pages'][name].get('sha256') or '')[:8]) for r in READS[9:]])
ta = text_of(raw('2026-11-30T1416Z', 'almalinux').decode('utf-8', 'replace'))
tb = text_of(raw('2026-12-03T1414Z', 'almalinux').decode('utf-8', 'replace'))
p('  almalinux extracted-text lines only in 30 Nov:', [x for x in ta if x not in tb])
p('  almalinux extracted-text lines only in 3 Dec:', [x for x in tb if x not in ta])

p('\n## Ubuntu LSN-0123-1 and Debian advisory ids, last read')
u = json.loads(raw(READS[-1], 'ubuntu'))
for n in u['notices']:
    if n['id'].startswith('LSN-'):
        p(' ', n['id'], n['published'], n.get('title'), 'releases', sorted(n['release_packages']))
p('  Debian advisory ids on the page:', sorted(set(re.findall(r'D[SL]A-\d+-\d+', raw(READS[-1], 'debian').decode('utf-8', 'replace')))))


# ---------------------------------------------------------------------------------------------------------------
# v05 additions (record 0.5, to the read of 28 December 2026)
# ---------------------------------------------------------------------------------------------------------------
p('\n# v05 additions')
p('read of 28 December is day', (D('2026-12-28') - D(E['E0'])).days, 'after E0;', (D('2026-12-28') - D(E['E2'])).days, 'after E2')
p('CISA container dated 23 December: days after', {e: (D('2026-12-23') - D(v)).days for e, v in E.items()})

p('\n## EPSS day-on-day changes after 13 December')
for a, b in pairs:
    if b > '2026-12-13' and s[a]['epss'] != s[b]['epss']:
        p(f"  {b}: {s[a]['epss']} -> {s[b]['epss']} factor {s[b]['epss']/s[a]['epss']:.4f} points {(s[b]['epss']-s[a]['epss'])*100:.3f}",
          'first read', s[b]['first_read'])

p('\n## CISA container metrics as given, and NVD ssvc entries, reads from 14 December')
for r in READS[13:]:
    c = json.loads(raw(r, 'cve_org'))
    cisa = [a for a in c['containers'].get('adp', []) if 'CISA' in a['providerMetadata']['shortName']]
    p(' ', r, 'CISA containers', len(cisa))
    for a in cisa:
        p('   ', a.get('title'), a['providerMetadata']['dateUpdated'], json.dumps(a.get('metrics')), 'refs', len(a.get('references', [])))
    n = json.loads(raw(r, 'nvd'))['vulnerabilities'][0]['cve']
    p('    NVD ssvc:', json.dumps({k: v for k, v in n['metrics'].items() if 'ssvc' in k.lower()}))

p('\n## SUSE: rows added, removed or changed, and section moves are in the checkpoints; row sets between reads from 14 December')
for a, b in zip(READS[13:], READS[14:]):
    A = {tuple(x) for x in T['per_read'][a]['suse']['states']}
    B = {tuple(x) for x in T['per_read'][b]['suse']['states']}
    p(f'  {a} -> {b} added', sorted(B - A), 'removed', sorted(A - B))
for r in READS:
    p('  HA Extension 15 SP6 in body:', r, b'High Availability Extension 15 SP6' in raw(r, 'suse'))

p('\n## Ubuntu notices naming the xilinx kernels, last read')
for n in u['notices']:
    if n['id'] in ('USN-9905-1', 'USN-9912-1'):
        p(' ', n['id'], n['published'], n.get('title'), sorted(n['release_packages']))
