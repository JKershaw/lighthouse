"""Reader review R-0342: how package-file shares fall near half. Offline, from data/release_shares.csv.
Post hoc, descriptive. Run: python3 -I studies/LH072/review/reader_checks.py"""
import csv, os, statistics as st
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
R = [r for r in csv.DictReader(open(os.path.join(d, 'release_shares.csv'))) if r['status'] == 'known' and r['date'] < '2026-08-24' and r['day'] in ('1', '2')]
for r in R: r['a'], r['p'] = float(r['all_share']), float(r['package_share'])
rest = [r for r in R if r['project'] != 'litellm']
print('release-days before 24 August, litellm aside:', len(rest))
for lo, hi in ((.46, .50), (.50, .52), (.52, .56), (.53, .55), (.56, .60)):
    x = [r for r in rest if lo <= r['a'] < hi]
    print(f'  all-rows share {lo:.2f} to {hi:.2f}: {len(x)} release-days in {len({r["project"] for r in x})} libraries;'
          f' at half on package files {sum(r["p"] >= .5 for r in x)}; median package share {st.median(r["p"] for r in x):.3f}')
L = list(csv.DictReader(open(os.path.join(d, 'library_outcomes.csv'))))
v = {r['project']: float(r['day1_package']) for r in L}
passed = {r['project']: float(r['day1_package']) for r in L if r['most_package'] == 'True'}
print('columns:', list(L[0])); print('libraries read:', len(v), 'passing', len(passed))
print('  passing, median day-1 package share 0.50 to 0.55:', sorted(k for k, x in passed.items() if .5 <= x < .55), '; below 0.50:', sorted(k for k, x in passed.items() if x < .5))
print('  range of median day-1 package share among passing:', min(passed.values()), max(passed.values()))
print('  published passers read, range all rows:', min(float(r['day1_all']) for r in L if r['most_published']=='True'), max(float(r['day1_all']) for r in L if r['most_published']=='True'))
le = [r for r in R if r['project'] == 'litellm']
for day in ('1', '2'):
    x = [r for r in le if r['day'] == day]
    print('litellm day', day, len(x), 'median all', round(st.median(r['a'] for r in x), 3), 'package', round(st.median(r['p'] for r in x), 3))
# mcp 1.27.0 (LH005) from its retained daily counts: is day 2 really 54 per cent?
M = os.path.join(d, '..', '..', 'LH005', 'data', 'clickpy_mcp_daily_by_version_window.csv')
rows = list(csv.reader(open(M)))
day = {}
for r in rows[1:]:
    r = [c.strip('"') for c in r]
    dt = next(c for c in r if c.startswith('2026-')); n = int(r[-1]); ver = [c for c in r if c != dt][0]
    t = day.setdefault(dt, [0, 0, 0]); t[0] += n
    if ver == '1.27.0': t[1] += n
for dt in ('2026-04-03', '2026-04-04', '2026-04-05', '2026-04-06', '2026-04-07', '2026-04-08'):
    print('mcp 1.27.0', dt, day[dt][0], day[dt][1], f'{day[dt][1] / day[dt][0]:.3f}')
like = [r for r in rest if .46 <= r['a'] < .52]
print('release-days at 46 to 52 per cent of all rows, litellm aside:', len(like), 'in', len({r['project'] for r in like}), 'libraries; at half on package files', sum(r['p'] >= .5 for r in like))
print('requests 2.34.0, the release that opens Two days for most:', [(r['day'], round(r['a'], 3), round(r['p'], 3)) for r in R if r['project'] == 'requests' and r['version'] == '2.34.0'])
