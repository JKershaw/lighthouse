"""R-0362: reproduction of LH036 v0.5's figures from the retained raw bodies.

Offline, standard library. Replay from the repository root:
    python3 -I notes/R-0362-lh036-v05-evidence/reproduce.py > notes/R-0362-lh036-v05-evidence/reproduce.out
Reads studies/LH036/data/read-*/ and context-ssvc-*/ as data only. tables.json is used only
for its hash and a cross-check of the EPSS series; LH054's tables.json for one quoted flaw.
"""
import datetime as dt
import gzip
import hashlib
import json
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'studies/LH036/data'
CVE = 'CVE-2026-98432'
READS = sorted(p.name[5:] for p in DATA.glob('read-*'))
D = dt.date
EV = {'E0': D(2026, 10, 15), 'E1': D(2026, 10, 24), 'E2': D(2026, 10, 27), 'E3': D(2026, 10, 29)}


def body(r, n):
    return gzip.decompress((DATA / f'read-{r}' / f'{n}.raw.gz').read_bytes())


def js(r, n):
    return json.loads(body(r, n))


def since(d):
    return {k: (d - v).days for k, v in EV.items()}


class Cells(HTMLParser):
    """Every table row of a page, as a list of cell texts, with the last heading text seen."""
    def __init__(self):
        super().__init__()
        self.rows, self.cur, self.buf = [], None, None

    def handle_starttag(self, t, a):
        if t == 'tr':
            self.cur = []
        elif t in ('td', 'th'):
            self.buf = []

    def handle_endtag(self, t):
        if t in ('td', 'th') and self.buf is not None:
            if self.cur is not None:
                self.cur.append(' '.join(''.join(self.buf).split()))
            self.buf = None
        elif t == 'tr' and self.cur is not None:
            self.rows.append(self.cur)
            self.cur = None

    def handle_data(self, d):
        if self.buf is not None:
            self.buf.append(d)


def rows_of(text):
    p = Cells()
    p.feed(text)
    return p.rows


print('## reads', len(READS), READS[0], READS[-1])
print('tables.json sha256', hashlib.sha256((DATA / 'tables.json').read_bytes()).hexdigest())

print('\n## EPSS')
ser, first, clash, held = {}, {}, 0, {}
for r in READS:
    x = js(r, 'epss')['data'][0]
    pts = {p['date']: (float(p['epss']), float(p['percentile'])) for p in [x] + x.get('time-series', [])}
    held[r] = max(pts)
    for d, v in pts.items():
        if d in ser and ser[d] != v:
            clash += 1
        if d not in ser:
            ser[d], first[d] = v, r
ds = sorted(ser)
span = (D.fromisoformat(ds[-1]) - D.fromisoformat(ds[0])).days + 1
print('dates', len(ds), ds[0], ds[-1], 'calendar span', span, 'disagreements', clash)
run = [ds[0]]
runs = []
for a, b in zip(ds, ds[1:]):
    if ser[a][0] != ser[b][0]:
        runs.append(run)
        run = []
    run.append(b)
runs.append(run)
prev = None
for g in runs:
    s = ser[g[0]][0]
    ps = [ser[d][1] for d in g]
    f = s / prev if prev else None
    tag = '' if f is None else ' STEP' if f >= 2 or f <= .5 else ' fall' if f < 1 else ''
    print(f'  {g[0]}..{g[-1]} n={len(g)} score {s} pct {min(ps)}..{max(ps)}',
          '' if f is None else f'factor {f:.4f} points {100 * (s - prev):+.3f}', tag,
          'first held', first[g[0]], since(D.fromisoformat(g[0])))
    prev = s
c = Counter('up' if ser[b][0] > ser[a][0] else 'down' if ser[b][0] < ser[a][0] else 'same' for a, b in zip(ds, ds[1:]))
print('pairs', len(ds) - 1, dict(c))
post = [ser[d][0] for d in ds if d >= '2026-11-21']
print('since 21 Nov min', min(post), 'max', max(post), 'last', ser[ds[-1]])
print('max/first', max(post) / ser[ds[0]][0], 'last/first', ser[ds[-1]][0] / ser[ds[0]][0])
t = json.loads((DATA / 'tables.json').read_text())
print('tables.json keys', sorted(t))
c54 = json.loads((ROOT / 'studies/LH054/data/tables.json').read_text())['epss_series']
v54 = {k: c54[k] for k in c54 if '2026-12-09' <= k <= '2026-12-27'}
print('LH054 flaw 9-27 Dec: dates', len(v54), 'values', {json.dumps(v if not isinstance(v, dict) else v.get('epss', v.get('score'))) for v in v54.values()})

print('\n## KEV')
vers = []
for r in READS:
    b = body(r, 'kev')
    k = json.loads(b)
    vers.append(k['catalogVersion'])
    print(' ', r, k['catalogVersion'], k['dateReleased'], len(k['vulnerabilities']), 'id anywhere in body:', CVE.encode() in b)
print('distinct versions', len(set(vers)))

print('\n## CVE record and NVD, OSV')
for r in READS:
    c = js(r, 'cve_org')
    adp = c['containers'].get('adp', [])
    n = js(r, 'nvd')['vulnerabilities'][0]['cve']
    o = js(r, 'osv')
    refs = {x['url'] for k in [c['containers']['cna']] + adp for x in k.get('references', [])}
    print(' ', r, c['cveMetadata']['dateUpdated'], [a['providerMetadata'].get('shortName') for a in adp], 'refs', len(refs),
          '| NVD', n['vulnStatus'], n['lastModified'], {k: [m.get('type') for m in v] for k, v in n['metrics'].items()}, len(n['references']),
          'configs', sum(len(q['cpeMatch']) for w in n.get('configurations', []) for q in w['nodes']),
          '| OSV', o['modified'], len(o['references']), len(o.get('related', [])))
for r in READS:
    for a in js(r, 'cve_org')['containers'].get('adp', []):
        if a['providerMetadata'].get('shortName') == 'CISA-ADP':
            print('  CISA container', r, 'keys', sorted(a), json.dumps(a))
            u = dt.date.fromisoformat(a['providerMetadata']['dateUpdated'][:10])
            print('   container date', since(u), 'SSVC timestamp date', since(D(2026, 12, 22)))
print('  NVD ssvc', json.dumps(js(READS[-1], 'nvd')['vulnerabilities'][0]['cve']['metrics']['ssvcV203']))
o1, o2 = js('2026-12-14T1412Z', 'osv'), js(READS[-1], 'osv')
print('  OSV keys differing 14 -> 28 Dec', [k for k in set(o1) | set(o2) if o1.get(k) != o2.get(k)])

print('\n## "exploit" wording on other panel sources at the last read (short contexts)')
for n in ('ubuntu', 'redhat', 'suse', 'almalinux', 'debian', 'osv'):
    x = re.sub(r'(?s)<(script|style).*?</\1>', ' ', body(READS[-1], n).decode('utf8', 'replace'))
    x = ' '.join(re.sub(r'<[^>]+>', ' ', x).split())
    print(' ', n, sorted({x[max(0, m.start() - 70):m.end() + 60] for m in re.finditer(r'(?i)exploit', x)})[:8])

print('\n## Debian')
for r in READS:
    st, pkg = [], None
    for w in rows_of(body(r, 'debian').decode('utf8', 'replace')):
        if len(w) == 4 and w[3] in ('fixed', 'vulnerable'):
            pkg = w[0].split(' ')[0] or pkg
            st.append((pkg, w[1], w[2], w[3]))
    if r in (READS[0], '2026-11-19T1420Z', '2026-11-23T1427Z') or r >= '2026-11-30':
        print(' ', r, st)
last = body(READS[-1], 'debian').decode()
print('  advisories', sorted(set(re.findall(r'D[LS]A-\d+-\d+', last))),
      'projectzero link first at', next(r for r in READS if b'projectzero' in body(r, 'debian')),
      'in CVE record or OSV:', any(b'projectzero' in body(r, n) for r in READS for n in ('cve_org', 'osv')))

print('\n## Ubuntu')
prev = {}
for r in READS:
    u = js(r, 'ubuntu')
    st = {(p['name'], s['release_codename']): (s['status'], s['description']) for p in u['packages'] for s in p['statuses']}
    lin = {k[1]: v[0] for k, v in st.items() if k[0] == 'linux' and k[1] != 'upstream'}
    print(' ', r, u['priority'], dict(Counter(lin.values())), 'notices', len(u['notices']), 'packages', len(u['packages']), 'updated', u['updated_at'],
          'needed', [k for k, v in st.items() if v[0] == 'needed'] if r > '2026-12' else '', 'pending', [k for k, v in st.items() if v[0] == 'pending'] if r > '2026-12' else '')
    if r > '2026-12-01':
        for k in st:
            if st[k][0] == 'released' and prev.get(k, ('absent',))[0] != 'released':
                print('     newly released', k, prev.get(k), '->', st[k])
    prev = st
u = js(READS[-1], 'ubuntu')
for n in u['notices']:
    src = [(cn, p['name'], p['version']) for cn, pk in n.get('release_packages', {}).items() for p in pk if p.get('is_source')]
    if n['published'] >= '2026-12' or any(x[1] == 'linux' for x in src):
        print('  notice', n['id'], n['published'], src)
print('  tags at last read', u.get('tags'))

print('\n## Red Hat')
pp = None
for r in READS:
    h = js(r, 'redhat')
    a = h.get('affected_release') or []
    prods = {x['product_name'] for x in a}
    aff = sorted((x['product_name'], x['package_name']) for x in h.get('package_state', []) if x['fix_state'] == 'Affected')
    print(' ', r, 'products', len(prods), 'advisories', len({x['advisory'] for x in a}), 'rows', len(a), 'distinct',
          len({(x['product_name'], x.get('package'), x['advisory'], x['release_date']) for x in a}), 'Affected', len(aff), aff if len(aff) < 6 else '',
          'new products', len(prods - pp) if pp is not None else '', 'lost', len(pp - prods) if pp is not None else '')
    pp = prods
print('  earliest release_date', min(x['release_date'] for x in js(READS[-1], 'redhat')['affected_release']))

print('\n## SUSE')
MAIN = {'kernel-default', 'kernel-source', 'kernel-rt', 'kernel-64kb'}
STATES = {'Released', 'Affected', 'In progress', 'Not affected'}
prev = None
for r in READS:
    x = body(r, 'suse').decode('utf8', 'replace')
    rows = [tuple(w) for w in rows_of(x) if len(w) == 3 and w[2] in STATES]
    by = defaultdict(set)
    for p, k, s in rows:
        if k in MAIN:
            by[p].add(s)
    rel = {p for p, s in by.items() if 'Released' in s}
    only = lambda s: sum(v == {s} for v in by.values())
    print(' ', r, 'products named', len({w[0] for w in rows}), 'with main', len(by), 'Released', len(rel), 'only Affected', only('Affected'),
          'only In progress', only('In progress'), 'Not affected', only('Not affected'), 'rows', len(rows), dict(Counter(w[2] for w in rows)),
          'advisory stamps', len(re.findall(r'</a>, published ', x)))
    if prev is not None and r > '2026-11-19T1420Z':
        a, b = Counter(prev), Counter(rows)
        print('     rows gone', list((a - b).elements()), 'rows new', list((b - a).elements()))
    prev = rows
x = body(READS[-1], 'suse').decode('utf8', 'replace')
hits = {r: b'High Availability Extension 15 SP6' in body(r, 'suse') for r in READS}
print('  HA Extension 15 SP6 string present at', [r for r, v in hits.items() if v])
i = x.find('High Availability Extension 15 SP6')
heads = [h for h in re.findall(r'Products (?:under|past|in|at)[^<]{10,120}', x[:i])]
print('  last heading before it:', heads[-1:] or None)

print('\n## Pages: SHA-256 of bytes received, from the read logs')
for n in ('anthropic', 'almalinux'):
    prevh = None
    out = []
    for r in READS:
        log = json.loads((DATA / f'read-{r}/read_log.json').read_text())
        ent = log if isinstance(log, list) else log.get('results') or log.get('reads') or log.get('entries') or next(v for v in log.values() if isinstance(v, list))
        e = next(q for q in ent if n in json.dumps([q.get('id'), q.get('name'), q.get('key')]))
        h = e.get('sha256')
        out.append(r[5:10] + (' same' if h == prevh else ' changed'))
        prevh = h
    print(' ', n, out)

print('\n## SSVC page')
c = next(DATA.glob('context-ssvc-*'))
for e in json.loads((c / 'log.json').read_text()):
    b = gzip.decompress((c / (e['name'] + '.html.gz')).read_bytes())
    print(' ', e['name'], e['started'], 'stored sha matches log', hashlib.sha256(b).hexdigest() == e['sha256'])
import html
g = lambda n: ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', gzip.decompress((c / (n + '.html.gz')).read_bytes()).decode('utf8', 'replace'))).split())
q = g('certcc_exploitation')
for s in ('The present state of exploitation of the vulnerability.',
          'There is no evidence of active exploitation and no public proof of concept (PoC) of how to exploit the vulnerability.',
          'The intent is not to predict future exploitation but only to acknowledge the current state of affairs.',
          'Predictive systems, such as EPSS, could be used to augment this decision',
          'if adequate searches are made for exploit code and none is found, the answer is',
          'private evidence of exploitation is attested but not shared',
          'well-known method of exploitation'):
    print('  count', q.count(s), '|', s)
print('  position: 1.1.0 at', q.find('ssvc:E:1.1.0'), '1.0.0 at', q.find('ssvc:E:1.0.0'), 'private evidence at', q.find('private evidence of exploitation'))
k = g('cisa_ssvc')
for s in ('its own customized SSVC decision tree', 'CISA uses its own SSVC decision tree model', 'proof of concept', 'no evidence of active'):
    print('  cisa.gov page count', k.count(s), '|', s)

print('\n## Days')
for n, d in [('28 Dec read', D(2026, 12, 28)), ('last read', D(2027, 1, 11)), ('19 Nov', D(2026, 11, 19)), ('1 Nov', D(2026, 11, 1)), ('next read', D(2026, 12, 31))]:
    print(' ', n, d.strftime('%A'), since(d))
print('  E0+90', EV['E0'] + dt.timedelta(90))
