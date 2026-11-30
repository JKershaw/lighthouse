#!/usr/bin/env python3
"""R-0189: independent re-check of LH031 catalogue reads from retained bodies. No network.
Run: python3 -I notes/R-0189-lh031-v10-evidence/catalogue_check.py"""
import json, hashlib, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / 'studies/LH031/data'
THREE = ('CVE-2026-109618', 'CVE-2026-109619', 'CVE-2026-115560')
reads = sorted(p for p in D.glob('read-*'))
print('reads:', len(reads))
prev = None; listed = {c: [] for c in THREE}; first_entry = {}
mention_sets = []
for p in reads:
    log = json.loads((p / 'read_log.json').read_text())
    res = json.loads((p / 'result.json').read_text())
    raw = (p / 'feed.raw').read_bytes()
    assert len(log) == 1 and log[0]['source'] == 'feed'
    L = log[0]
    data = json.loads(raw)
    vulns = {v['cveID']: v for v in data['vulnerabilities']}
    hashok = hashlib.sha256(raw).hexdigest() == L['sha256']
    occurs = {c: (c.encode() in raw) for c in THREE}
    # stored extract vs fresh parse
    ext_ok = (res['catalogVersion'] == data['catalogVersion'] and res['dateReleased'] == data['dateReleased']
              and res['count'] == data['count'] and all(res['entries'][c] == vulns.get(c) for c in THREE))
    nlist = len(data['vulnerabilities'])
    row = [p.name[5:], L['start_utc'][:19], L['status'], data['catalogVersion'], data['dateReleased'], data['count'], nlist,
           'hash=' + ('match' if hashok else 'differs'), 'bytes %d/%d' % (len(raw), L['bytes']), 'extract=' + str(ext_ok)]
    for c in THREE:
        v = vulns.get(c)
        row.append(v['dateAdded'] if v else 'absent')
        if v:
            listed[c].append(p.name)
            first_entry.setdefault(c, v)
            if v != first_entry[c]:
                row.append('DIFFERS ' + c)
        if occurs[c] and not v:
            row.append('ID occurs in body but not as entry: ' + c)
    print(' | '.join(map(str, row)))
    # mentions recomputed
    if 'mentions' in res:
        mine = sorted(v['cveID'] for v in data['vulnerabilities'] if v['cveID'] not in THREE and any(t in json.dumps(v) for t in ('PHP',) + THREE))
        stored = sorted(m['cveID'] for m in res['mentions'])
        mention_sets.append((p.name, mine, stored, {v['cveID']: v for v in data['vulnerabilities']}))
    # changes vs previous
    if prev is not None:
        pv = prev[1]
        removed = sorted(set(pv) - set(vulns)); added = sorted(set(vulns) - set(pv))
        ws, real = [], []
        for k in set(pv) & set(vulns):
            a, b = pv[k], vulns[k]
            if a != b:
                norm = lambda x: json.dumps({kk: (re.sub(r'\s+', ' ', vv).strip() if isinstance(vv, str) else vv) for kk, vv in x.items()}, sort_keys=True)
                if norm(a) == norm(b):
                    ws.append(k)
                else:
                    fields = [f for f in set(a) | set(b) if a.get(f) != b.get(f)]
                    real.append((k, fields, {f: (a.get(f), b.get(f)) for f in fields if f not in ('notes', 'shortDescription', 'requiredAction')}))
        print('   vs prev: added', len(added), added if len(added) < 20 else '', 'removed', removed, 'ws-only', len(ws), 'real', real)
    prev = (p.name, vulns)
print()
for c in THREE:
    print(c, 'listed at', len(listed[c]), 'reads', (listed[c][0], listed[c][-1]) if listed[c] else '')
print('109618 entry:', json.dumps(first_entry.get('CVE-2026-109618'), ensure_ascii=False))
print('109619 entry:', json.dumps(first_entry.get('CVE-2026-109619'), ensure_ascii=False))
print()
print('mentions reads:', len(mention_sets))
base = mention_sets[0][1]
for name, mine, stored, vulns in mention_sets:
    print(name, 'recomputed', len(mine), 'stored', len(stored), 'equal' if mine == stored else 'DIFF', 'same-as-first' if mine == base else 'DIFF-FROM-FIRST')
last = mention_sets[-1][3]
print('mention list (stored order of last read):')
st = json.loads((reads[-1] / 'result.json').read_text())['mentions']
for m in st:
    v = last[m['cveID']]
    print(' ', m['cveID'], v['dateAdded'], v['vendorProject'], '|', v['product'], '| names a three-ID:', any(c in json.dumps(v) for c in THREE))
print('latest dateAdded among PHP-only:', max(last[m['cveID']]['dateAdded'] for m in st if m['cveID'] != 'CVE-2026-46300'))
# 48907 drift
for name, mine, stored, vulns in mention_sets:
    print(name, repr(vulns['CVE-2026-48907']['shortDescription'][-25:]))
# first appearance of 46300
for p in reads:
    data = json.loads((p / 'feed.raw').read_bytes())
    if any(v['cveID'] == 'CVE-2026-46300' for v in data['vulnerabilities']):
        print('46300 first at', p.name, data['catalogVersion']); break
# check items named in record
for p in reads:
    data = json.loads((p / 'feed.raw').read_bytes())
    ids = {v['cveID']: v for v in data['vulnerabilities']}
    for c in ('CVE-2026-119977', 'CVE-2026-132165', 'CVE-2026-110447', 'CVE-2026-126714'):
        if c in ids and (p == reads[-1]):
            v = ids[c]; print(c, v['dateAdded'], v['vendorProject'], v['product'], ('install.php' in json.dumps(v)), ('PHP' in json.dumps(v)))
print('126714 in any body:', any(b'CVE-2026-126714' in (p / 'feed.raw').read_bytes() for p in reads))
for p in reads:
    data = json.loads((p / 'feed.raw').read_bytes())
    if any(v['cveID'] == 'CVE-2026-110447' for v in data['vulnerabilities']):
        print('110447 first at', p.name, data['dateReleased']); break
