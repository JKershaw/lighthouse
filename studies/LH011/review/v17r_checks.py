"""Reader review of version 1.7: does the early-share pattern lean on the count's change of 24 August 2026?
Offline, from retained tables. Run: python3 studies/LH011/review/v17r_checks.py
"""
import csv, collections, statistics as st, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
CHANGE = '2026-08-24'
d = collections.defaultdict(dict)
for r in csv.DictReader(open(R/'LH011/data/analysis/release_days.csv')):
    if r['share_at_or_newer']:
        d[r['project'], r['version']][int(r['day'])] = (r['date'], 100*float(r['share_at_or_newer']))
def rep(name, ks):
    diff = [d[k][30][1]-d[k][1][1] for k in ks]
    bp = collections.defaultdict(list)
    for k in ks: bp[k[0]].append(d[k][30][1]-d[k][1][1])
    print(f"{name}: {len(ks)} releases, {len(bp)} libraries, rose in {sum(x>0 for x in diff)}, "
          f"median {st.median(diff):+.1f} points; median of library medians {st.median(st.median(v) for v in bp.values()):+.1f}")
have = [k for k in d if 1 in d[k] and 30 in d[k]]
rep('1. all, day 1 to day 30, all logged requests', have)
rep('   both days before the change', [k for k in have if d[k][30][0] < CHANGE])
rep('   day 1 before, day 30 on or after', [k for k in have if d[k][1][0] < CHANGE <= d[k][30][0]])
rep('   both on or after (package files only)', [k for k in have if d[k][1][0] >= CHANGE])
print('2. package files, median of library medians by day (LH072 release_shares.csv), all rows then package files')
s = collections.defaultdict(lambda: collections.defaultdict(list))
fields = list(csv.DictReader(open(R/'LH072/data/release_shares.csv')))
for r in fields:
    if r['package_share']: s[r['day']][r['project']].append((100*float(r['all_share']), 100*float(r['package_share'])))
for day in sorted(s, key=int):
    print('   day', day, len(s[day]), 'libraries', *(round(st.median(st.median(x[i] for x in v) for v in s[day].values()), 1) for i in (0, 1)))
print('3. the four fixes, package files, day 1 and day 30 (LH072 table)')
for n, a, b in (('cryptography',51.0,56.8),('pyjwt',51.3,68.7),('starlette',50.7,55.1),('urllib3',52.9,59.5)):
    print(f'   {n}: {a} to {b}, {b-a:+.1f}, day 1 is {a/b:.2f} of day 30')
print('4. libraries whose typical release is at half on day 1, package files, nine carried over')
o = list(csv.DictReader(open(R/'LH011/data/analysis/project_outcomes.csv')))
lib = {r['project']: r for r in csv.DictReader(open(R/'LH072/data/library_outcomes.csv'))}
d1 = collections.defaultdict(list)
for k in d:
    if 1 in d[k]: d1[k[0]].append(d[k][1][1])
allr = {p: st.median(v) for p, v in d1.items()}
print('   all requests', sum(v >= 50 for v in allr.values()), '; package files', sum((100*float(lib[p]['day1_package']) if p in lib else allr[p]) >= 50 for p in allr), 'of', len(allr), '; read again', len(lib))
