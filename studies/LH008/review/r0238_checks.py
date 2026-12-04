"""R-0238 reader review checks (4 December 2026). Reads studies/LH008/data only."""
import csv, statistics, sys
from datetime import datetime
D = sys.argv[1]
def t(s): return datetime.fromisoformat(s.replace('Z','+00:00'))
q = list(csv.DictReader(open(f'{D}/qualifying_advisories.csv')))
print('qualifying rows', len(q), 'qualifies values', {r['qualifies'] for r in q})
gaps = []
for r in q:
    if r['fixed_uploaded'] and r['published']:
        g = (t(r['published']).date() - t(r['fixed_uploaded']).date()).days
        gaps.append(g)
print('advisory minus fix release, calendar days: min', min(gaps), 'median', statistics.median(gaps), 'n', len(gaps))
print('same-day or earlier fixes among the 68:', sum(g <= 0 for g in gaps))
L = list(csv.DictReader(open(f'{D}/lags.csv')))
def share(rows, days):
    n = len(rows); m = sum(1 for r in rows if r['outcome']=='moved' and float(r['lag_release_days']) <= days)
    return m, n
print('\n30-day shares by library and kind (all kept; active-only = active_after_release yes or moved)')
for kind in ('fix','comparison'):
    for lib in ('urllib3','cryptography','pyjwt','starlette', None):
        rows = [r for r in L if r['kind']==kind and (lib is None or r['library']==lib)]
        act = [r for r in rows if r['active_after_release']=='yes' or r['outcome']=='moved']
        m,n = share(rows,30); ma,na = share(act,30)
        print(f'{kind:10} {lib or "ALL":12} all {m}/{n} = {m/n:.0%}   active {ma}/{na} = {ma/na:.0%}')
# comparison excluding moves after next advisory, and excluding starlette (major 1.0.0)
rows = [r for r in L if r['kind']=='comparison']
m = sum(1 for r in rows if r['outcome']=='moved' and float(r['lag_release_days'])<=30 and r['after_next_advisory']!='yes')
print('\ncomparison within 30 days, not after next advisory:', m, '/', len(rows))
ns = [r for r in rows if r['library']!='starlette']; m2,n2 = share(ns,30)
fs = [r for r in L if r['kind']=='fix' and r['library']!='starlette']; m3,n3 = share(fs,30)
print('excluding starlette: fix', m3,'/',n3, f'{m3/n3:.0%}', ' comparison', m2,'/',n2, f'{m2/n2:.0%}')
# security word by kind
for kind in ('fix','comparison'):
    rows=[r for r in L if r['kind']==kind and r['outcome']=='moved']
    print(kind,'moves with security word:', sum(1 for r in rows if r['security_word']), 'of', len(rows))
