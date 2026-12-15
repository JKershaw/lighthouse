"""R-0289: independent reproduction of LH036 v0.4's consequential figures.

Reads only the retained raw bodies under studies/LH036/data/read-*/ (gzipped),
and, for the one quoted comparison flaw, studies/LH054/data/tables.json.
Offline, standard library. Replay from the repository root:
    python3 -I notes/R-0289-lh036-v04-evidence/reproduce.py > notes/R-0289-lh036-v04-evidence/reproduce.out
Written by the reviewer without reusing tabulate.py or v04_figures.py.
"""
import datetime as dt
import gzip
import html
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA = os.path.join(ROOT, 'studies', 'LH036', 'data')
CVE = 'CVE-2026-98432'
READS = sorted(d for d in os.listdir(DATA) if d.startswith('read-'))


def raw(read, name):
    p = os.path.join(DATA, read, name + '.raw.gz')
    if not os.path.exists(p):
        return None
    with gzip.open(p, 'rb') as f:
        return f.read()


def js(read, name):
    b = raw(read, name)
    return None if b is None else json.loads(b)


def lab(read):
    return read[len('read-'):]


print('reads', len(READS), [lab(r) for r in READS])

# ---------------- EPSS ----------------
print('\n# EPSS: earliest read holding each date')
series = {}  # date -> (score, pct, read)
disagree = []
for r in READS:
    d = js(r, 'epss')
    if not d or not d.get('data'):
        print('  no EPSS body', lab(r))
        continue
    row = d['data'][0]
    pts = [(row['date'], row['epss'], row['percentile'])]
    pts += [(t['date'], t['epss'], t['percentile']) for t in row.get('time-series', [])]
    for date, s, p in pts:
        s, p = float(s), float(p)
        if date in series:
            if (series[date][0], series[date][1]) != (s, p):
                disagree.append((date, series[date], (s, p, lab(r))))
        else:
            series[date] = (s, p, lab(r))
dates = sorted(series)
print('first', dates[0], 'last', dates[-1], 'n dates', len(dates), 'later disagreements', len(disagree))
d0 = dt.date.fromisoformat(dates[0])
gaps = [d for i, d in enumerate(dates) if dt.date.fromisoformat(d) != d0 + dt.timedelta(days=i)]
print('missing calendar dates in range:', gaps)
up = down = same = 0
changes = []
for a, b in zip(dates, dates[1:]):
    sa, sb = series[a][0], series[b][0]
    f = sb / sa
    if sb > sa:
        up += 1
    elif sb < sa:
        down += 1
    else:
        same += 1
    if sb != sa:
        changes.append((b, sa, sb, f, series[a][1], series[b][1], series[b][2]))
print('day-on-day pairs', len(dates) - 1, 'up', up, 'down', down, 'unchanged', same)
for c in changes:
    tag = ' STEP' if (c[3] >= 2 or c[3] <= 0.5) else ''
    print('  %s %.5f -> %.5f factor %.4f pct %.5f -> %.5f first read %s%s' % (c[0], c[1], c[2], c[3], c[4], c[5], c[6], tag))
E = {'E0': dt.date(2026, 10, 15), 'E1': dt.date(2026, 10, 24), 'E2': dt.date(2026, 10, 27), 'E3': dt.date(2026, 10, 29)}
for c in changes:
    if c[0] in ('2026-10-25', '2026-11-21', '2026-12-11'):
        dd = dt.date.fromisoformat(c[0])
        print('  days from events for', c[0], {k: (dd - v).days for k, v in E.items()},
              'points %.3f' % ((c[2] - c[1]) * 100))
mx = max(series[d][0] for d in dates)
mxd = [d for d in dates if series[d][0] == mx]
first, last = series[dates[0]][0], series[dates[-1]][0]
print('max %.5f on %s..%s; max/first %.1f; last %.5f; last/first %.1f; last/0.8213 %.4f'
      % (mx, mxd[0], mxd[-1], mx / first, last, last / first, last / 0.8213))
print('days 21 Nov step -> 11 Dec fall', (dt.date(2026, 12, 11) - dt.date(2026, 11, 21)).days)
print('post hoc reading: one statement ("only fall") made over', len(dates) - 1, 'day pairs; falls found', down)
for d in dates:
    if d >= '2026-11-30':
        print('  ', d, series[d][0], series[d][1], series[d][2])

# ---------------- KEV ----------------
print('\n# KEV per read (all reads; those since 30 November marked *)')
versions = []
for r in READS:
    b = raw(r, 'kev')
    d = json.loads(b)
    ids = {v['cveID'] for v in d['vulnerabilities']}
    star = '*' if lab(r) >= '2026-11-30' else ' '
    versions.append(d['catalogVersion'])
    print(' %s %s version %s released %s count %s entries %d listed %s bytes-contain-id %s' % (
        star, lab(r), d['catalogVersion'], d['dateReleased'], d['count'], len(d['vulnerabilities']),
        CVE in ids, CVE.encode() in b))
print('distinct catalogue versions read', len(set(versions)))

# ---------------- CVE record ----------------
print('\n# CVE record per read: dateUpdated, containers, references')
prev = None
for r in READS:
    b = raw(r, 'cve_org')
    d = json.loads(b)
    c = d['containers']
    cna = c['cna']
    refs = [x['url'] for x in cna.get('references', [])]
    adps = c.get('adp', [])
    for a in adps:
        refs += [x['url'] for x in a.get('references', [])]
    vec = [m.get('cvssV3_1', {}).get('vectorString') for m in cna.get('metrics', [])]
    sc = [m.get('cvssV3_1', {}).get('baseScore') for m in cna.get('metrics', [])]
    print(' ', lab(r), d['cveMetadata']['dateUpdated'], 'CNA', vec, sc, cna['providerMetadata']['dateUpdated'],
          'ADP', [(a['providerMetadata']['shortName'], a.get('x_adpType'), a['providerMetadata']['dateUpdated']) for a in adps],
          'refs', len(refs), 'distinct', len(set(refs)), 'same bytes as previous' if b == prev else '')
    prev = b
last = js(READS[-1], 'cve_org')
for a in last['containers']['adp']:
    print('  last-read ADP', a['providerMetadata']['shortName'], 'type', a.get('x_adpType'),
          'metrics' in a and a['metrics'], 'affected', a.get('affected'), 'refs', [x['url'] for x in a.get('references', [])])
print('  any CISA provider in any read:', any('CISA' in json.dumps([a['providerMetadata'] for a in js(r, 'cve_org')['containers'].get('adp', [])]) for r in READS))
print('  SSVC string anywhere in last body:', b'ssvc' in raw(READS[-1], 'cve_org').lower())

# ---------------- NVD and OSV ----------------
print('\n# NVD and OSV per read from 30 November')
for r in READS:
    if lab(r) < '2026-11-30':
        continue
    n = js(r, 'nvd')['vulnerabilities'][0]['cve']
    met = {k: [(m['type'], m['source'], m['cvssData']['baseScore']) for m in v] for k, v in n.get('metrics', {}).items()}
    o = js(r, 'osv')
    print(' ', lab(r), 'NVD', n['vulnStatus'], n['lastModified'], 'refs', len(n['references']), met,
          '| OSV', o['modified'], 'refs', len(o.get('references', [])), 'related', len(o.get('related', [])))

# ---------------- Debian ----------------
print('\n# Debian status table (source package, release, version, status)')
def debian_rows(b):
    t = b.decode('utf-8', 'replace')
    t = t.split('<h2>Vulnerable and fixed packages</h2>')[1].split('</table>')[0]
    rows, pkg = [], None
    for tr in re.findall(r'<tr>(.*?)</tr>', t, re.S):
        tds = re.findall(r'<td>(.*?)</td>', tr, re.S)
        if len(tds) != 4:
            continue
        txt = [html.unescape(re.sub('<[^>]+>', '', x)).strip() for x in tds]
        if txt[0]:
            pkg = txt[0].split(' ')[0]
        rows.append((pkg, txt[1], txt[2], txt[3]))
    return rows
for r in READS:
    rows = debian_rows(raw(r, 'debian'))
    if lab(r) in (lab(READS[0]), '2026-11-30T1416Z') or lab(r) >= '2026-12-03':
        print(' ', lab(r), rows)
rows = debian_rows(raw(READS[-1], 'debian'))
suites = []
for p, rel, v, s in rows:
    if p == 'linux':
        for x in rel.split(','):
            suites.append((x.strip(), s))
print('  last read linux suites', suites, 'fixed', sum(s == 'fixed' for _, s in suites), 'of', len(suites))
print('  advisory ids on page', sorted(set(re.findall(rb'D[SL]A-\d+-\d+', raw(READS[-1], 'debian')))))

# ---------------- Ubuntu ----------------
print('\n# Ubuntu linux package per read')
for r in READS:
    d = js(r, 'ubuntu')
    st = {}
    for p in d['packages']:
        if p['name'] == 'linux':
            st = {s['release_codename']: s['status'] for s in p['statuses'] if s['release_codename'] != 'upstream'}
    aff = [k for k, v in st.items() if v != 'not-affected']
    print(' ', lab(r), d['priority'], 'affected releases', len(aff), 'released', len([k for k in aff if st[k] == 'released']), st, 'notices', len(d['notices']))
d = js(READS[-1], 'ubuntu')
needed = [(p['name'], s['release_codename']) for p in d['packages'] for s in p['statuses'] if s['status'] == 'needed']
pending = [(p['name'], s['release_codename']) for p in d['packages'] for s in p['statuses'] if s['status'] == 'pending']
print('  last read needed', needed, 'pending', pending)
for n in d['notices']:
    for cn, pk in n.get('release_packages', {}).items():
        for p in pk:
            if p.get('name') == 'linux' and p.get('is_source'):
                print('  notice', n['id'], cn, p['version'], n['published'])

# ---------------- Red Hat ----------------
print('\n# Red Hat per read')
prev_adv = None
for r in READS:
    d = js(r, 'redhat')
    ar = d.get('affected_release', []) or []
    ps = d.get('package_state', []) or []
    prods = {x['product_name'] for x in ar}
    advs = {x['advisory'] for x in ar}
    dist = {(x['product_name'], x['package'], x['advisory'], x['release_date']) for x in ar}
    affected = [(x['product_name'], x['package_name']) for x in ps if x['fix_state'] == 'Affected']
    print(' ', lab(r), 'products', len(prods), 'advisories', len(advs), 'rows', len(ar), 'distinct', len(dist), 'affected', affected,
          'RHEL AI in body', b'RHEL AI' in raw(r, 'redhat'))
    if prev_adv is not None and advs != prev_adv:
        print('    advisories added', sorted(advs - prev_adv), 'removed', sorted(prev_adv - advs))
    prev_adv = advs
d = js(READS[-1], 'redhat')
for x in d['affected_release']:
    if x['advisory'] in ('RHSA-2026:97873',):
        print('   ', x)
print('  earliest release_date', min(x['release_date'] for x in d['affected_release']))

# ---------------- SUSE ----------------
print('\n# SUSE products by main kernel packages per read')
MAIN = {'kernel-default', 'kernel-source', 'kernel-rt', 'kernel-64kb'}
def suse(b):
    t = b.decode('utf-8', 'replace')
    t = t.split('Status of this issue by product and package')[1].split('</table>')[0]
    rows = re.findall(r'<tr><td>(.*?)</td>\s*<td>(.*?)</td>\s*<td[^>]*>(.*?)</td></tr>', t, re.S)
    rows = [tuple(html.unescape(re.sub('<[^>]+>', '', x)).strip() for x in row) for row in rows]
    return rows
for r in READS:
    b = raw(r, 'suse')
    rows = suse(b)
    named = {p for p, _, _ in rows}
    byp = {}
    for p, pkg, s in rows:
        if pkg in MAIN:
            byp.setdefault(p, set()).add(s)
    cls = {'released': 0, 'only_affected': 0, 'only_inprogress': 0, 'not_affected': 0, 'other': 0}
    for p, ss in byp.items():
        if 'Released' in ss:
            cls['released'] += 1
        elif ss == {'Affected'}:
            cls['only_affected'] += 1
        elif ss == {'In progress'}:
            cls['only_inprogress'] += 1
        elif ss == {'Not affected'}:
            cls['not_affected'] += 1
        else:
            cls['other'] += 1
    states = {}
    for _, _, s in rows:
        states[s] = states.get(s, 0) + 1
    stamps = re.findall(r'published ([A-Z][a-z]{2} [A-Z][a-z]{2} +\d+ [\d:]+ [A-Z]+ \d{4})', b.decode('utf-8', 'replace'))
    def parse(s):
        p = s.split()
        tz = p[4]
        x = dt.datetime.strptime(' '.join(p[1:4] + [p[5]]), '%b %d %H:%M:%S %Y')
        off = {'CET': 1, 'CEST': 2, 'UTC': 0}[tz]
        return x - dt.timedelta(hours=off)
    utc = sorted(parse(s) for s in stamps)
    lm = re.search(r'CVE page last modified: ([^<]+)', b.decode('utf-8', 'replace'))
    print(' ', lab(r), 'named', len(named), 'counted', len(byp), cls, 'rows', len(rows), states,
          'stamps', len(stamps), 'earliest UTC', utc[0] if utc else None, 'last modified', lm.group(1).strip() if lm else None,
          'Liberty 9.6 EMS', b'SUSE Liberty Linux 9.6 EMS' in b)
b = raw(READS[-1], 'suse').decode('utf-8', 'replace')
m = re.search(r'ESSA-2026:0244</a>, published ([^<]+)<', b)
print('  ESSA-2026:0244 stamp', m.group(1) if m else None)
seg = b.split('<tr><td>SUSE Liberty Linux 9.6 EMS</td>')[1].split('</tr>')[0]
print('  Liberty 9.6 EMS packages', len(re.findall(r'<li>', seg)), 'first', html.unescape(re.findall(r'<code[^>]*>(.*?)</code>', seg)[0]))

# ---------------- day counts ----------------
print('\n# day counts (calendar days, E0 = 2026-10-15 per the brief)')
for name, d in [('read 14 Dec', dt.date(2026, 12, 14)), ('read 30 Nov', dt.date(2026, 11, 30)),
                ('stop read 11 Jan 2027', dt.date(2027, 1, 11)), ('90 days after E0', None)]:
    if d:
        print(' ', name, (d - E['E0']).days, d.strftime('%A'))
print('  E0 + 90 days', E['E0'] + dt.timedelta(days=90))
print('  E2 -> first read 1 Nov', (dt.date(2026, 11, 1) - E['E2']).days, '; E2 -> 1 Nov (Red Hat date)', (dt.date(2026, 11, 1) - E['E2']).days,
      '; E2 -> 19 Nov', (dt.date(2026, 11, 19) - E['E2']).days, '; E2 -> 29 Oct (SUSE stamp)', (dt.date(2026, 10, 29) - E['E2']).days)

# ---------------- LH054 comparison flaw ----------------
print('\n# LH054 comparison flaw values 9 to 13 December (as quoted)')
t = json.load(open(os.path.join(ROOT, 'studies', 'LH054', 'data', 'tables.json')))
for k in sorted(t['epss_series']):
    if '2026-12-09' <= k <= '2026-12-13':
        print(' ', k, t['epss_series'][k])
