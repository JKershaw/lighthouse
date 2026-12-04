#!/usr/bin/env python3
"""R-0240 reviewer check (4 December 2026). Reads studies/LH009/data/lags.csv only; no network.
1. Recomputes, per event, moves and repository-days at risk in the windows the piece uses, with the
   same rule as scripts/analyse.py's hazard() (risk ends at the move, removal or clone time).
2. Exact permutation of the class labels over the 14 events with pairs (3432 splits of 7 and 7):
   how often a random split of libraries gives a pooled announced/silent rate ratio at least as large
   as the observed one. This asks whether the pooled lead is larger than library-to-library spread.
3. Event-level medians of the per-event rates (the per-unit view)."""
import csv, datetime, itertools, os, statistics
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'lags.csv')
ts = lambda s: datetime.datetime.fromisoformat(s.replace('Z', '+00:00'))
td = datetime.timedelta
rows = list(csv.DictReader(open(D)))
DEFAULT_END = ts('2026-09-27T09:00:00Z')
W = {
 'release to advisory (pre-set)': (lambda r: ts(r['release_time']), lambda r: ts(r['advisory_time'])),
 'release +2d to advisory (pre-set)': (lambda r: ts(r['release_time']) + td(days=2), lambda r: ts(r['advisory_time'])),
 'release +2 to +7d, to advisory (not in brief)': (lambda r: ts(r['release_time']) + td(days=2),
                                     lambda r: min(ts(r['release_time']) + td(days=7), ts(r['advisory_time']))),
}
def haz(rs, lo_of, hi_of):
    at = n = 0
    for r in rs:
        end = ts(r['end_of_observation']) if r['end_of_observation'] else DEFAULT_END
        lo, hi = lo_of(r), min(hi_of(r), end)
        t = ts(r['committer_time']) if r['committer_time'] else end
        if t <= lo or hi <= lo: continue
        at += (min(t, hi) - lo).total_seconds() / 86400
        n += r['outcome'] == 'moved' and lo <= t < hi
    return n, at
libs = sorted({r['library'] for r in rows})
cls = {r['library']: r['cls'] for r in rows}
for wname, (lo, hi) in W.items():
    per = {l: haz([r for r in rows if r['library'] == l], lo, hi) for l in libs}
    print(f'\n== {wname}')
    for l in libs:
        n, at = per[l]
        print(f'  {l:18s} {cls[l]:9s} moves {n:3d}  days {at:8.1f}  per100 {100*n/at if at else float("nan"):6.2f}')
    def pooled(group):
        n = sum(per[l][0] for l in group); at = sum(per[l][1] for l in group)
        return 100 * n / at if at else float('nan')
    A = [l for l in libs if cls[l] == 'announced']; S = [l for l in libs if cls[l] == 'silent']
    obs = pooled(A) / pooled(S)
    print(f'  pooled: announced {pooled(A):.2f}, silent {pooled(S):.2f}, ratio {obs:.2f}')
    ev = lambda g: [100 * per[l][0] / per[l][1] for l in g if per[l][1] > 0]
    print(f'  event-level median rate: announced {statistics.median(ev(A)):.2f} (n={len(ev(A))}), silent {statistics.median(ev(S)):.2f} (n={len(ev(S))})')
    usable = [l for l in libs if per[l][1] > 0]
    k = sum(1 for l in usable if cls[l] == 'announced')
    ge = tot = 0
    for combo in itertools.combinations(usable, k):
        rest = [l for l in usable if l not in combo]
        ps = pooled(rest)
        r_ = pooled(combo) / ps if ps > 0 else float('inf')
        tot += 1; ge += r_ >= obs - 1e-9
    print(f'  permutation of labels over {len(usable)} events ({k} announced): {ge}/{tot} splits give ratio >= observed (one-sided p = {ge/tot:.3f})')
