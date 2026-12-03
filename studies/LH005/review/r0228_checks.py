"""R-0228 reader review, stage two: three checks on LH005's retained data (offline).
1. Weekend/weekday ratio week by week for all mcp, 1.27.0 and 1.26.0 (6 to 26 April),
   and with each week's trend removed by comparing the weekend to the mean of the
   weekdays immediately around it (Thu-Fri before and Mon-Tue after).
2. CI-flag share by installer within each version class, 3 to 22 April, to see whether
   the 1.27.0 vs 1.26.0 gap holds within uv and within pip (composition check).
3. Neighbour cohort's window downloads as a share of mcp's (scale of the comparison).
Run: python3 -I studies/LH005/review/r0228_checks.py studies/LH005/data
"""
import csv, sys, os, statistics, datetime as dt
from collections import defaultdict
d = sys.argv[1]
rows = list(csv.DictReader(open(os.path.join(d, 'mcp_daily_by_version_share.csv'))))
by = {r['date']: r for r in rows}
def val(day, col): return int(by[day][col])
start = dt.date(2026, 4, 6)
print('1. weekend mean / weekday mean, by week (Mon-Sun)')
for col in ['all_versions', '1.27.0', '1.26.0']:
    out = []
    for w in range(3):
        days = [start + dt.timedelta(days=7*w+i) for i in range(7)]
        wd = [val(x.isoformat(), col) for x in days[:5]]
        we = [val(x.isoformat(), col) for x in days[5:]]
        out.append(round(statistics.mean(we)/statistics.mean(wd), 2))
    print(f'   {col}: weeks of 6, 13, 20 April: {out}')
print('   local comparison: weekend mean / mean of Thu, Fri before and Mon, Tue after')
for col in ['all_versions', '1.27.0', '1.26.0']:
    out = []
    for sat in [dt.date(2026,4,11), dt.date(2026,4,18), dt.date(2026,4,25)]:
        we = [val((sat+dt.timedelta(days=i)).isoformat(), col) for i in (0,1)]
        wd = [val((sat+dt.timedelta(days=i)).isoformat(), col) for i in (-2,-1,2,3)]
        out.append(round(statistics.mean(we)/statistics.mean(wd), 2))
    print(f'   {col}: weekends of 11, 18, 25 April: {out}')
print('2. CI-flagged share by installer and version class, 3 to 22 April')
agg = defaultdict(lambda: [0, 0])
for r in csv.DictReader(open(os.path.join(d, 'clickpy_mcp_daily_by_ci_window.csv'))):
    if not ('2026-04-03' <= r['date'] <= '2026-04-22'): continue
    k = (r['installer'], r['version_class'])
    agg[k][1] += int(r['downloads'])
    if r['ci'] == 'true': agg[k][0] += int(r['downloads'])
for inst in ['uv', 'pip']:
    for vc in sorted({k[1] for k in agg}):
        t, n = agg[(inst, vc)][0], agg[(inst, vc)][1]
        if n: print(f'   {inst:4} {vc:8} {t:>11,} of {n:>12,} = {100*t/n:5.1f}%')
print('3. neighbours (all cohort packages except mcp) as share of mcp window downloads')
c = list(csv.DictReader(open(os.path.join(d, 'cohort_window_totals.csv'))))
m = int([r for r in c if r['project']=='mcp'][0]['downloads_in_window'])
o = sum(int(r['downloads_in_window']) for r in c if r['project']!='mcp')
print(f'   {o:,} of {m:,} = {100*o/m:.2f}%')
