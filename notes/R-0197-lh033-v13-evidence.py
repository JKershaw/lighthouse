"""R-0197: independent reproduction of LH033 v1.3 measure 6 and measure 4's 1 December point.
Written by the evidence reviewer from the amendment's text, not from scripts/measure6.py.
Run: python3 -I notes/R-0197-lh033-v13-evidence.py  (from the repository root)"""
import glob, gzip, json, os, statistics, datetime as dt
D = 'studies/LH033/data'
MON = {m: i for i, m in enumerate(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'], 1)}
def pdate(s):
    d, m, y = s.split(); return dt.date(int(y), MON[m[:3]], int(d))
def pct(s):
    s = s.strip()
    if not s: return None
    if s.startswith('<') or s.startswith('less'): return 0.0
    return float(s.rstrip('%'))
def phpnet(read):
    out = {}
    for b in ['8.2','8.3','8.4','8.5']:
        j = json.loads(gzip.open(f'{D}/{read}/phpnet-releases-{b}.raw.gz').read())
        out[b] = {v: (pdate(r['date']), r.get('tags')) for v, r in j.items()}
    return out
base, last = phpnet('read-2026-10-25T0857Z'), phpnet('read-2026-11-21T1414Z')
for b in base:
    diff = [v for v in base[b] if v in last[b] and base[b][v][0] != last[b][v][0]]
    print(b, 'date diffs base/last:', diff, 'new in last:', sorted(set(last[b]) - set(base[b])))
# history cells: earliest read holding each (version, month); record disagreements and row counts
cells, disagree, rowcounts, rowsets = {}, [], {}, {}
for rd in sorted(glob.glob(f'{D}/read-*')):
    for b in ['8.2','8.3','8.4','8.5']:
        f = f'{rd}/w3techs-history_details-{b}.derived.json'
        if not os.path.exists(f): continue
        h = json.load(open(f))['extracted']['history']
        rowcounts.setdefault(b, []).append((os.path.basename(rd)[5:], len(h['rows'])))
        rowsets.setdefault(b, []).append({r[0] for r in h['rows']})
        for name, vals in h['rows']:
            v = name.replace('version ', '')
            for col, s in vals.items():
                m = dt.datetime.strptime(col, '%d %b %Y').date()
                if m.day != 1: continue  # the page's last column is the read's own date, not a monthly point
                p = pct(s)
                key = (v, m)
                if key in cells:
                    if cells[key] != p: disagree.append((key, cells[key], p, rd))
                else:
                    cells[key] = p
print('disagreements:', disagree)
for b in rowcounts: print('rows per read', b, rowcounts[b])
months = sorted({k[1] for k in cells})
def first_after(d):
    return [m for m in months if m > d][:2]
for b in ['8.2','8.3','8.4','8.5']:
    emerg = {'8.2':'8.2.35','8.3':'8.3.36','8.4':'8.4.27','8.5':'8.5.12'}[b]
    rels = sorted([(d, v) for v, (d, t) in last[b].items()
                   if dt.date(2025,10,1) <= d <= dt.date(2026,9,30)], key=lambda x: x[0])
    a1, a2, miss = [], [], []
    print(f'\n{b}: {len(rels)} php.net releases dated in window')
    for d, v in rels:
        m1, m2 = first_after(d)
        listed = any(k[0] == v for k in cells)
        s1, s2 = cells.get((v, m1)), cells.get((v, m2))
        early = sorted(m for (vv, m), p in cells.items() if vv == v and m <= d and p is not None)
        print(f'  {v:8} {d} a1 {m1} +{(m1-d).days}d {s1}  a2 {m2} +{(m2-d).days}d {s2}  listed={listed} early_cells={early}')
        if v.endswith('.0'): continue
        if s1 is None or s2 is None: miss.append(v); continue
        a1.append(s1); a2.append(s2)
    e1 = cells[(emerg, dt.date(2026,11,1))]; e2 = cells[(emerg, dt.date(2026,12,1))]
    print(f'  missing {miss}; age1 n={len(a1)} median={statistics.median(a1)} range={min(a1)}-{max(a1)}; '
          f'age2 n={len(a2)} median={statistics.median(a2)} range={min(a2)}-{max(a2)}')
    print(f'  emergency {emerg}: a1 {e1} (above it: {sum(x>e1 for x in a1)}, equal {sum(x==e1 for x in a1)}); '
          f'a2 {e2} (above it: {sum(x>e2 for x in a2)}); a2 margin over max {round(e2-max(a2),1)}')
    fixed = int(emerg.split('.')[2])
    dec = {v: p for (v, m), p in cells.items() if m == dt.date(2026,12,1) and v.startswith(b+'.')
           and int(v.split('.')[2]) >= fixed and p is not None}
    print(f'  measure 4, 1 Dec 2026 at or above fix: {dec} sum={round(sum(dec.values()),1)}')
    print(f'  tags of releases of 19 Nov: {[(v,t) for v,(d,t) in last[b].items() if d==dt.date(2026,11,19)]}')

# Row selection: are each history page's rows the top 12 by the read's own (last) column, and do they
# match the top 12 of the same read's details page where one was kept?
print('\nrow selection check')
for rd in sorted(glob.glob(f'{D}/read-*')):
    for b in ['8.2','8.3','8.4','8.5']:
        f = f'{rd}/w3techs-history_details-{b}.derived.json'
        if not os.path.exists(f): continue
        h = json.load(open(f))['extracted']['history']
        lastcol = h["columns"][-1]
        vals = [pct(r[1][lastcol]) or 0.0 for r in h["rows"]]
        desc = all(vals[i] >= vals[i+1] for i in range(len(vals)-1))
        g = f'{rd}/w3techs-details-{b}.derived.json'
        match = None
        if os.path.exists(g):
            rows = json.load(open(g))['extracted']['diagrams'][1]['rows']
            top = [r[0].replace('Version ', '') for r in rows[:12]]
            hist = [r[0].replace('version ', '') for r in h['rows']]
            match = set(top) == set(hist)
            thirteenth = rows[12] if len(rows) > 12 else None
        print(f"  {os.path.basename(rd)[5:]} {b}: last column {lastcol};"
              f" rows descending by it: {desc}; "
              f'same set as details top 12: {match}' + (f'; 13th on details page {thirteenth}' if match is not None else ''))
present = {}
for rd in sorted(glob.glob(f'{D}/read-*')):
    f = f'{rd}/w3techs-history_details-8.4.derived.json'
    if os.path.exists(f):
        present[os.path.basename(rd)[5:]] = any(r[0] == 'version 8.4.12' for r in json.load(open(f))['extracted']['history']['rows'])
print('  8.4.12 in 8.4 history rows by read:', present)

# Every release, any branch, with a monthly cell (non-blank) on or before its php.net date
print('\nreleases with a monthly cell on or before their php.net date (all dates)')
n = 0
for b in ['8.2','8.3','8.4','8.5']:
    for v, (d, t) in sorted(last[b].items(), key=lambda x: x[1][0]):
        early = sorted((m.isoformat(), p) for (vv, m), p in cells.items() if vv == v and m <= d and p is not None)
        if early:
            n += 1; print(f'  {v} ({d}): {early}')
print('  count:', n)
