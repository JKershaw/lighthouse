#!/usr/bin/env python3
"""LH072: the offline analysis under the brief. No network.

    python3 studies/LH072/scripts/analyse.py              the study's tables, from data/counts/
    python3 studies/LH072/scripts/analyse.py --baseline   the same code on LH011's retained counts: must give 26 of 37

Writes data/release_shares.csv, data/library_outcomes.csv and data/fix_shares.csv. Needs `packaging`."""
import csv, glob, os, random, statistics as st, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from packaging.version import Version  # noqa: E402
import plan  # noqa: E402

DATA = os.path.join(os.path.dirname(HERE), 'data')
PHP = {1: (.221, .361), 7: (.524, .788), 14: (.704, .897), 30: (.750, .922)}   # LH033 1.4, published to a tenth of a point


def load(baseline=False):
    """library -> date -> version -> kind -> count."""
    out = {}
    pat = os.path.join(plan.L11, 'counts', '*.csv') if baseline else os.path.join(DATA, 'counts', '*.csv')
    for f in sorted(glob.glob(pat)):
        name = os.path.basename(f)[:-4]
        p = name if baseline else name.rsplit('_', 1)[0]
        c = out.setdefault(p, defaultdict(lambda: defaultdict(lambda: defaultdict(int))))
        with open(f, newline='') as fh:
            for r in csv.DictReader(fh):
                c[r['date']][r['v']][r.get('kind', 'package')] += int(r.get('n') or r['downloads'])
    return out


def day(c, newer, d, tot):
    """(share of package files, share of all rows, fraction not package files, status) for one library-day."""
    pk = al = npk = nal = empty = 0
    for v, ks in c.get(d, {}).items():
        a, k = sum(ks.values()), ks.get('package', 0)
        pk, al, empty = pk + k, al + a, empty + ks.get('empty', 0)
        if v in newer:
            npk, nal = npk + k, nal + a
    if not pk or empty > .01 * al:
        return None, None, None, 'unknown: no rows or no file names'
    if tot and abs(al / tot - 1) > .10:
        return None, nal / al, 1 - pk / al, f'unknown: rows {al / tot - 1:+.1%} against those kept in September'
    return npk / pk, nal / al, 1 - pk / al, 'known'


def table(counts, tot):
    ver = defaultdict(list)
    for v in plan.rd('pypi_versions.csv'):
        if v['is_prerelease'] == 'False':
            ver[v['project']].append(v['version'])
    rows = []
    for p, rs in plan.releases().items():
        if p not in counts:
            continue
        for r in rs:
            newer = {v for v in ver[p] if Version(v) >= Version(r['version'])}
            ks = plan.FIX_DAYS if plan.FIXES.get(p) == r['version'] else (1, 2)
            for k in ks:
                d = plan.add(r['day0'], k)
                s, a, m, status = day(counts[p], newer, d, tot.get((p, d)))
                rows.append(dict(project=p, version=r['version'], day=k, date=d, package_share=s, all_share=a, not_package=m, status=status))
    return rows


def outcomes(rows, key='package_share'):
    """library -> (releases known, passed, most) under LH011's rule."""
    by = defaultdict(dict)
    for r in rows:
        if r['day'] in (1, 2):
            by[r['project'], r['version']][r['day']] = r[key] if r['status'] == 'known' else None
    lib = defaultdict(list)
    for (p, _), s in by.items():
        got = [x for x in s.values() if x is not None]
        lib[p].append(True if any(x >= .5 for x in got) else None if len(got) < 2 else False)
    out = {}
    for p, xs in lib.items():
        known, yes, unk = sum(x is not None for x in xs), sum(x is True for x in xs), sum(x is None for x in xs)
        # unknown releases leave the library unknown when they could turn its majority
        low, high = yes * 2 > len(xs), (yes + unk) * 2 > len(xs)
        out[p] = (known, yes, low if low == high else None)
    return out


def widening():
    """Settled libraries not read whose flip point is no higher than their assumed fraction plus the largest
    overshoot measured (a library-day's fraction before 24 August less its library's assumed one)."""
    ms = {r['project']: r for r in plan.margins()}
    rows = table(load(), plan.totals())
    over = max(r['not_package'] - ms[r['project']]['assumed'] for r in rows if r['not_package'] is not None and r['date'] < '2026-08-24')
    print(f'largest overshoot of the assumed fraction: {over:+.3f}')
    return [p for p, r in ms.items() if p not in plan.UNDECIDED + plan.SETTLED and r['flip'] <= r['assumed'] + over]


def interval(flags):
    order = [r['project'] for r in plan.rd('project_order.csv') if r['project'] in flags]
    f, rng = [int(flags[p]) for p in order], random.Random(20260927)
    b = sorted(sum(rng.choice(f) for _ in f) / len(f) for _ in range(10000))
    def pct(q):
        k = (len(b) - 1) * q
        return b[int(k)] + (b[min(int(k) + 1, len(b) - 1)] - b[int(k)]) * (k - int(k))
    return pct(.025), pct(.975)


def reading(n, switched):
    if n >= 28 or n <= 18:
        return 'does not stand'
    return 'stands' if n >= 24 and switched <= 3 else 'stands in kind, not in number'


def wr(name, rows):
    with open(os.path.join(DATA, name), 'w', newline='') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: f'{v:.6f}' if isinstance(v, float) else '' if v is None else v for k, v in r.items()})


def main():
    base = '--baseline' in sys.argv
    counts, tot = load(base), {} if base else plan.totals()
    rows = table(counts, tot)
    pub = {r['project']: r['most_reached'] == 'yes' for r in plan.rd('analysis', 'project_outcomes.csv') if r['most_reached'] != 'no outcome'}
    out = outcomes(rows)
    final = {p: out[p][2] if p in out else pub[p] for p in pub}
    unk = [p for p in final if final[p] is None]
    n = sum(x is True for x in final.values())
    sw = [p for p in final if final[p] is not None and final[p] != pub[p]]
    print(f'read {len(out)} libraries; carried over as published {len(pub) - len(out)}')
    print(f'most releases past half within two days: {n} of {len(final)}; unknown {unk}; published 26; changed side: {sw}')
    if base:
        assert n == 26 and not sw and not unk
        return
    print('reading:', ' | '.join(sorted({reading(k, len(sw) + j) for j, k in enumerate(range(n, n + len(unk) + 1))})))
    if not unk:
        print('95 per cent interval, libraries resampled: %.1f to %.1f per cent' % tuple(100 * x for x in interval(final)))
    allr = outcomes(rows, 'all_share')
    print('check, all rows read today give the published side for every library read:', all(allr[p][2] == pub[p] for p in allr))
    print('library-days unknown:', [(r['project'], r['date'], r['status']) for r in rows if r['status'] != 'known'])
    off = {(p, d): sum(sum(k.values()) for k in v.values()) / tot[p, d] - 1 for p, c in counts.items() for d, v in c.items()}
    print('library-days whose rows differ by over 1 per cent from those kept in September:',
          [(p, d, f'{x:+.1%}') for (p, d), x in sorted(off.items()) if abs(x) > .01])
    pre = [r for r in rows if r['date'] < '2026-08-24' and r['status'] == 'known']
    ms = {r['project']: r for r in plan.margins()}
    libs = []
    print('\nlibrary: releases passing, published then package files; median day-1 share, all rows then package files; '
          'median fraction not package files before 24 August, and the assumed one')
    for p in out:
        mine = [r for r in rows if r['project'] == p and r['day'] == 1 and r['status'] == 'known']
        frac = [r['not_package'] for r in pre if r['project'] == p]
        libs.append(dict(project=p, releases=ms[p]['releases'], passed_published=ms[p]['passed'], passed_package=out[p][1],
                         most_published=pub[p], most_package=out[p][2],
                         day1_all=st.median(r['all_share'] for r in mine) if mine else None,
                         day1_package=st.median(r['package_share'] for r in mine) if mine else None,
                         not_package=st.median(frac) if frac else None, assumed=ms[p]['assumed']))
        x = libs[-1]
        f = lambda v: 'unknown' if v is None else f'{v:.3f}'
        print(f"  {p}: {x['passed_published']} then {x['passed_package']} of {x['releases']}; {f(x['day1_all'])} then "
              f"{f(x['day1_package'])}; {f(x['not_package'])}, {f(x['assumed'])}")
    d = [r['package_share'] - r['all_share'] for r in pre if r['day'] in (1, 2)]
    print(f'\npackage-file share less all-rows share, release-days before 24 August: n {len(d)}, up {sum(x > 0 for x in d)}, '
          f'median {st.median(d):+.3f}, range {min(d):+.3f} to {max(d):+.3f}')
    fx = [r for r in rows if plan.FIXES.get(r['project']) == r['version']]
    print('\nthe four security fixes, package files (all rows), beside PHP\'s branches')
    for k in plan.FIX_DAYS:
        g = [r for r in fx if r['day'] == k]
        print(f'  day {k}: ' + '; '.join(f"{r['project']} " + ('unknown' if r['package_share'] is None else f"{r['package_share']:.3f} ({r['all_share']:.3f})") for r in g))
        s = [r['package_share'] for r in g]
        if k in PHP and None not in s:
            lo, hi = PHP[k]
            where = 'every branch below every fix' if hi < min(s) else 'every branch above every fix' if lo > max(s) else 'ranges overlap'
            print(f'    fixes {min(s):.3f} to {max(s):.3f}, PHP {lo:.3f} to {hi:.3f}: {where}')
    wr('release_shares.csv', rows)
    wr('library_outcomes.csv', libs)
    wr('fix_shares.csv', fx)


if __name__ == '__main__':
    main()
