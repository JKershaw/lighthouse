"""R-0229 reader-and-inference review checks on LH010's retained tables (no network).

1. Do the pooled and library-median views lean the same way? Ratio of medians
   beside the pooled ratio, by the brief's clock.
2. How much of the pooled lead's widening under the earliest-reviewed clock is
   nltk's (and pip's) removal? Pooled rates by the event-advisory clock with
   nltk and pip left out, beside the earliest-reviewed clock's figures.
3. Days two to seven: the silent median library, what unit it is in.
Run: python3 -I studies/LH010/review/r0229_lean_checks.py (from repo root).
"""
import csv, statistics, sys, os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
rows = list(csv.DictReader(open(os.path.join(root, 'reanalysis', 'library_rates.csv'))))
def sel(clock, window):
    return [r for r in rows if r['clock'] == clock and r['window'] == window and float(r['repo_days_at_risk']) > 0]
W = 'release to the advisory (all of it)'
def pooled(rs):
    m = sum(int(r['moves']) for r in rs); d = sum(float(r['repo_days_at_risk']) for r in rs)
    return m, d, 100 * m / d
for clock in ('event_advisory', 'earliest_reviewed', 'earliest_public'):
    rs = sel(clock, W)
    a = [r for r in rs if r['cls'] == 'announced']; s = [r for r in rs if r['cls'] == 'silent']
    ma = statistics.median(float(r['per100']) for r in a); ms = statistics.median(float(r['per100']) for r in s)
    pa, ps = pooled(a), pooled(s)
    print(f"{clock}: libs {len(a)},{len(s)}; medians {ma:.2f} vs {ms:.2f} (ratio {ma/ms:.2f}); "
          f"pooled {pa[2]:.2f} ({pa[0]}; {pa[1]:.1f}) vs {ps[2]:.2f} ({ps[0]}; {ps[1]:.1f}) (ratio {pa[2]/ps[2]:.2f})")
rs = sel('event_advisory', W)
drop = {'nltk', 'pip'}
a = [r for r in rs if r['cls'] == 'announced' and r['library'] not in drop]
s = [r for r in rs if r['cls'] == 'silent' and r['library'] not in drop]
pa, ps = pooled(a), pooled(s)
print(f"event clock, nltk and pip left out: pooled {pa[2]:.2f} ({pa[0]}; {pa[1]:.1f}) vs {ps[2]:.2f} ({ps[0]}; {ps[1]:.1f}) (ratio {pa[2]/ps[2]:.2f})")
nl = [r for r in rs if r['library'] == 'nltk'][0]
tot = pooled([r for r in rs if r['cls'] == 'announced'])
print(f"nltk share of announced repository-days, event clock: {float(nl['repo_days_at_risk']):.1f} of {tot[1]:.1f} = {100*float(nl['repo_days_at_risk'])/tot[1]:.0f}%")
