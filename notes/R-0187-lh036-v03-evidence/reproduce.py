"""R-0187: independent reproduction of LH036 v0.3 figures from the retained raw bodies.
Offline; standard library only. Run: python3 -I notes/R-0187-lh036-v03-evidence/reproduce.py
Does not import or read tabulate.py, tables.json or v03_figures.py (tables.json is compared at the end only)."""
import gzip, json, os, re, sys, html
from datetime import date, datetime
from collections import Counter, defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'studies', 'LH036', 'data')
ROOT = os.path.normpath(ROOT)
READS = sorted(d for d in os.listdir(ROOT) if d.startswith('read-'))

def body(rd, name):
    p = os.path.join(ROOT, rd, name + '.raw.gz')
    if not os.path.exists(p):
        return None
    return gzip.open(p).read().decode('utf-8', 'replace')

def lab(rd): return rd[5:]

print('Reads:', [lab(r) for r in READS])

# ---------- EPSS ----------
print('\n== EPSS')
first_held = {}   # date -> (read, epss, pct)
disagree = []
for rd in READS:
    b = body(rd, 'epss')
    d = json.loads(b)['data'][0]
    pts = [(d['date'], d['epss'], d['percentile'])] + [(x['date'], x['epss'], x['percentile']) for x in d.get('time-series', [])]
    for dt, e, p in pts:
        e, p = float(e), float(p)
        if dt not in first_held:
            first_held[dt] = (lab(rd), e, p)
        else:
            if abs(first_held[dt][1] - e) > 1e-12 or abs(first_held[dt][2] - p) > 1e-12:
                disagree.append((dt, first_held[dt], lab(rd), e, p))
    print(lab(rd), 'latest date', d['date'], 'n points', len(pts))
dates = sorted(first_held)
print('dates', dates[0], 'to', dates[-1], 'count', len(dates))
# contiguity
d0 = date.fromisoformat(dates[0]); dn = date.fromisoformat(dates[-1])
print('contiguous:', (dn - d0).days + 1 == len(dates))
print('disagreements across reads (score or percentile):', len(disagree))
for x in disagree[:10]: print('  ', x)
E = {'E0': date(2026,10,15), 'E1': date(2026,10,24), 'E2': date(2026,10,27), 'E3': date(2026,10,29)}
prev = None
runs = []
for dt in dates:
    r, e, p = first_held[dt]
    if prev is None or e != prev[1]:
        runs.append([dt, dt, e, p, p, r])
    else:
        runs[-1][1] = dt; runs[-1][3] = e
        runs[-1][4] = min(runs[-1][4], p) if False else runs[-1][4]
    prev = (dt, e)
# percentiles range per run
for run in runs:
    ps = [first_held[x][2] for x in dates if run[0] <= x <= run[1]]
    run[3] = min(ps); run[4] = max(ps)
print('runs (start, end, score, pct min, pct max, first read holding start):')
for i, run in enumerate(runs):
    f = '' if i == 0 else ' factor %.4f' % (run[2] / runs[i-1][2])
    print('  %s..%s %.5f %.5f-%.5f %s%s' % (run[0], run[1], run[2], run[3], run[4], run[5], f))
print('steps (factor >= 2 up or down):')
for i in range(1, len(dates)):
    a = first_held[dates[i-1]][1]; b = first_held[dates[i]][1]
    if b / a >= 2 or a / b >= 2:
        dd = date.fromisoformat(dates[i])
        print('  %s %.5f -> %.5f factor %.4f pct %.5f -> %.5f first held by %s; offsets %s' % (
            dates[i], a, b, b / a, first_held[dates[i-1]][2], first_held[dates[i]][2], first_held[dates[i]][0],
            {k: (dd - v).days for k, v in E.items()}))
print('whole series factor %.2f (%.5f -> %.5f)' % (first_held[dates[-1]][1] / first_held[dates[0]][1], first_held[dates[0]][1], first_held[dates[-1]][1]))
print('21 Nov in points: 0.00777->0.8213 = %.2f percentage points' % ((0.8213 - 0.00777) * 100))
# what did the 19 Nov read and 23 Nov read hold for 19-20 Nov
for rd in READS:
    if lab(rd) in ('2026-11-19T1420Z', '2026-11-23T1427Z'):
        d = json.loads(body(rd, 'epss'))['data'][0]
        pts = {d['date']: d['epss']} ; pts.update({x['date']: x['epss'] for x in d['time-series']})
        print(lab(rd), 'latest', d['date'], '19 Nov', pts.get('2026-11-19'), '20 Nov', pts.get('2026-11-20'), '21 Nov', pts.get('2026-11-21'))
        print('  keys in data[0]:', sorted(d.keys()), 'top keys:', sorted(json.loads(body(rd, 'epss')).keys()))

# ---------- KEV ----------
print('\n== KEV')
for rd in READS:
    k = json.loads(body(rd, 'kev'))
    listed = any(v.get('cveID') == 'CVE-2026-98432' for v in k['vulnerabilities'])
    print(lab(rd), k['catalogVersion'], k['dateReleased'], 'count', k['count'], 'listed', listed)

# ---------- CVE record ----------
print('\n== CVE record')
def urls_in(obj):
    out = set()
    if isinstance(obj, dict):
        for kk, vv in obj.items():
            if kk == 'references' and isinstance(vv, list):
                for r in vv:
                    if isinstance(r, dict) and 'url' in r: out.add(r['url'])
            else:
                out |= urls_in(vv)
    elif isinstance(obj, list):
        for x in obj: out |= urls_in(x)
    return out
prev_refs = None
for rd in READS:
    c = json.loads(body(rd, 'cve_org'))
    cna = c['containers']['cna']
    vec = [m.get('cvssV3_1', {}).get('vectorString') for m in cna.get('metrics', []) if 'cvssV3_1' in m]
    sc = [m.get('cvssV3_1', {}).get('baseScore') for m in cna.get('metrics', []) if 'cvssV3_1' in m]
    adp = [(a['providerMetadata'].get('shortName'), a['providerMetadata'].get('dateUpdated')) for a in c['containers'].get('adp', [])]
    refs = urls_in(c['containers'])
    print(lab(rd), c['cveMetadata']['dateUpdated'], 'cna', cna['providerMetadata']['dateUpdated'], vec, sc, 'adp', adp, 'refs', len(refs))
    if prev_refs is not None and refs != prev_refs:
        print('   +', sorted(refs - prev_refs), '-', sorted(prev_refs - refs))
    prev_refs = refs

# ---------- NVD ----------
print('\n== NVD')
for rd in READS:
    n = json.loads(body(rd, 'nvd'))['vulnerabilities'][0]['cve']
    mets = [(k2, m.get('source'), m.get('type'), m.get('cvssData', {}).get('baseScore')) for k2, v in n.get('metrics', {}).items() for m in v]
    w = [(x.get('type'), [y['value'] for y in x['description']]) for x in n.get('weaknesses', [])]
    cfg = []
    for c in n.get('configurations', []):
        for node in c['nodes']:
            for m in node['cpeMatch']:
                cfg.append((m['criteria'], m.get('versionStartIncluding'), m.get('versionEndExcluding')))
    print(lab(rd), n['vulnStatus'], n['lastModified'], mets, w, 'config entries', len(cfg))
    last_cfg = cfg
for x in last_cfg: print('   ', x)

# ---------- OSV ----------
print('\n== OSV')
prev_rel = None
for rd in READS:
    o = json.loads(body(rd, 'osv'))
    rel = set(o.get('related', []))
    refs = [r['url'] for r in o.get('references', [])]
    alma = sorted(x for x in rel if x.startswith('ALSA'))
    print(lab(rd), 'modified', o['modified'], 'refs', len(refs), 'related', len(rel), 'ALSA', alma)
    if prev_rel is not None and rel != prev_rel:
        print('   + related', sorted(rel - prev_rel)[:12], ('...%d' % len(rel - prev_rel)) if len(rel - prev_rel) > 12 else '', '- related', sorted(prev_rel - rel))
    prev_rel = rel

# ---------- Debian ----------
print('\n== Debian')
def strip(x): return html.unescape(re.sub(r'<[^>]+>', '', x)).strip()
for rd in READS:
    b = body(rd, 'debian')
    if b is None or 'Source Package' not in b:
        print(lab(rd), 'unavailable'); continue
    i = b.find('<th>Source Package</th>'); j = b.find('</table>', i)
    rows = re.findall(r'<tr>(.*?)</tr>', b[i:j], re.S)  # i sits inside the header row, so every match is a data row
    out = []; pkg = None
    for r in rows:
        cells = [strip(x) for x in re.findall(r'<td>(.*?)</td>', r, re.S)]
        if cells[0]: pkg = cells[0].split(' ')[0]
        out.append('%s|%s|%s|%s' % (pkg, cells[1], cells[2], cells[3]))
    advs = sorted(set(re.findall(r'(D[SL]A-\d+-\d+)', b)))
    print(lab(rd), '; '.join(out), 'advs', advs)

# ---------- Ubuntu ----------
print('\n== Ubuntu')
for rd in READS:
    u = json.loads(body(rd, 'ubuntu'))
    lin = [p for p in u['packages'] if p['name'] == 'linux'][0]
    st = {s['release_codename']: (s['status'], s['description']) for s in lin['statuses']}
    print(lab(rd), 'priority', u['priority'], 'updated_at', u['updated_at'], 'notices', len(u.get('notices', [])), 'notice_ids', len(u.get('notices_ids', [])))
    print('    ', {k: v for k, v in st.items() if k != 'upstream'})
    if lab(rd) in ('2026-11-19T1420Z', '2026-11-30T1416Z'):
        for n in u['notices']:
            rel = n.get('release_packages', {})
            hits = []
            for codename, pk in rel.items():
                for p in pk:
                    if p.get('name') == 'linux' and p.get('is_source'):
                        hits.append((codename, p.get('version')))
            if hits:
                print('      ', n.get('id'), n.get('published'), hits)
    if lab(rd) == '2026-11-30T1416Z':
        print('    headline_cvss', repr(u.get('headline_cvss')))

# ---------- Red Hat ----------
print('\n== Red Hat')
for rd in READS:
    r = json.loads(body(rd, 'redhat'))
    ar = r.get('affected_release', []) or []
    ps = r.get('package_state', []) or []
    prods = {a['product_name'] for a in ar}
    advs = {a.get('advisory') for a in ar}
    distinct = {(a['product_name'], a.get('package'), a.get('advisory'), a.get('release_date')) for a in ar}
    aff = [(p['product_name'], p.get('package_name')) for p in ps if p.get('fix_state') == 'Affected']
    dates_ = sorted({a.get('release_date', '')[:10] for a in ar})
    print(lab(rd), 'products', len(prods), 'advisories', len(advs), 'rows', len(ar), 'distinct', len(distinct), 'affected', len(aff), aff, 'dates', dates_[:1], dates_[-1:], 'RHEL AI in body', 'RHEL AI' in body(rd, 'redhat'))
# changes 26->30 Nov rows
def rows(rd):
    return Counter((a['product_name'], a.get('package'), a.get('advisory'), a.get('release_date')) for a in json.loads(body(rd, 'redhat'))['affected_release'])
r26 = rows('read-2026-11-26T1414Z'); r30 = rows('read-2026-11-30T1416Z')
print('26->30 added rows:', sorted((k[2], v - r26.get(k, 0)) for k, v in r30.items() if v > r26.get(k, 0)), 'new keys', [k for k in r30 if k not in r26])
r19 = rows('read-2026-11-19T1420Z'); r23 = rows('read-2026-11-23T1427Z'); r16 = rows('read-2026-11-16T1419Z')
print('16->19 new distinct:', sorted(k for k in r19 if k not in r16))
print('19->23 new distinct:', sorted(k for k in r23 if k not in r19))

# ---------- SUSE ----------
print('\n== SUSE')
MAIN = {'kernel-default', 'kernel-source', 'kernel-rt', 'kernel-64kb'}
def suse_rows(b):
    i = b.find('<th>Source package</th>'); j = b.find('</table>', i)
    out = []
    for r in re.findall(r'<tr>(.*?)</tr>', b[i:j], re.S):
        cells = [strip(x) for x in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
        if len(cells) == 3: out.append(tuple(cells))
    return out
prevcls = None
for rd in READS:
    b = body(rd, 'suse')
    rs = suse_rows(b)
    prod_all = {p for p, _, _ in rs}
    by = defaultdict(list)
    for p, pk, s in rs:
        if pk in MAIN: by[p].append(s)
    cls = {}
    for p, ss in by.items():
        S = set(ss)
        if 'Released' in S: cls[p] = 'Released'
        elif S == {'Affected'}: cls[p] = 'OnlyAffected'
        elif S == {'In progress'}: cls[p] = 'OnlyInProgress'
        elif S == {'Not affected'}: cls[p] = 'NotAffected'
        else: cls[p] = 'Mixed:' + '+'.join(sorted(S))
    c = Counter(v if not v.startswith('Mixed') else 'Mixed' for v in cls.values())
    relmixed = sum(1 for p, ss in by.items() if 'Released' in ss and set(ss) != {'Released'})
    overall = re.search(r'Overall state of this security issue: (\w+)', b).group(1)
    states = Counter(s for _, _, s in rs)
    print(lab(rd), 'overall', overall, 'products named', len(prod_all), 'with main', len(by), dict(c), 'released-but-also-other', relmixed, 'rows', len(rs), dict(states))
    if prevcls is not None:
        ch = {p: (prevcls.get(p), v) for p, v in cls.items() if prevcls.get(p) != v}
        if ch: print('    class changes:', ch)
    prevcls = cls
    last_by, last_all = by, prod_all
print('30 Nov products without main packages:', sorted(last_all - set(last_by)))
print('30 Nov released-but-also-other:', [(p, ss) for p, ss in last_by.items() if 'Released' in ss and set(ss) != {'Released'}])
# advisory stamps
for rd in READS:
    b = body(rd, 'suse')
    i = b.find('SUSE Security Advisories'); j = b.find('</ul>', i)
    items = re.findall(r'>([A-Za-z0-9:\-]+)</a>, published ([^<]+)</li>', b[i:j])
    def utc(p):
        p = ' '.join(p.split()); parts = p.split()
        dt = datetime.strptime(' '.join(parts[1:4]) + ' ' + parts[5], '%b %d %H:%M:%S %Y')
        off = {'CET': 1, 'CEST': 2, 'UTC': 0}[parts[4]]
        from datetime import timedelta
        return dt - timedelta(hours=off)
    stamps = sorted((utc(p), a) for a, p in items)
    su = [s for s in stamps if s[1].startswith('SUSE-SU')]
    print(lab(rd), 'advisory items', len(items), 'SUSE-SU', len(su), 'earliest (UTC)', stamps[0][0].isoformat(), stamps[0][1], 'any before 2026-10-28T00:00Z:', any(s[0] < datetime(2026,10,28) for s in stamps))

# SUSE row-level changes between consecutive reads from 16 November
print('\n== SUSE row changes')
prev=None
for rd in READS:
    rs=set(suse_rows(body(rd,'suse')))
    if prev is not None and lab(rd)>='2026-11-19':
        print(lab(rd),'added',sorted(rs-prev),'removed',sorted(prev-rs))
    prev=rs
# pages: byte hashes and Anthropic dateModified
import hashlib
print('\n== pages')
for rd in READS:
    a=body(rd,'anthropic'); al=body(rd,'almalinux')
    dm=re.findall(r'"dateModified"\s*:\s*"([^"]+)"',a or '')
    print(lab(rd),'anthropic',hashlib.sha256(a.encode()).hexdigest()[:10] if a else None,'dateModified',sorted(set(dm)),'alma',hashlib.sha256(al.encode()).hexdigest()[:10] if al else None, 'alma title released' , ('Patched kernels released' in (al or '')))

# ---------- compare with tables.json (after independent computation) ----------
print('\n== tables.json comparison (EPSS steps)')
t = json.load(open(os.path.join(ROOT, 'tables.json')))
print(t['epss_steps'])
print('events', t['events'])
