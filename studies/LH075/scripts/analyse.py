#!/usr/bin/env python3
"""LH075: the offline analysis the brief fixes. No network. Needs `packaging`.

  python3 studies/LH075/scripts/analyse.py              the study
  python3 studies/LH075/scripts/analyse.py --baseline   the same share code on LH011's and LH014's kept counts:
                                                        must give 26 of 37, 25 of 52 and 9 of 35"""
import csv, glob, os, random, statistics as st, sys
from collections import defaultdict
import common as c
import frame as f

SEED, N = 75, 10000
NAMED_TOOLS = {'hatch', 'editables', 'identify', 'cfgv', 'nodeenv'}      # LH014's post hoc list, fixed here as a check
NAMES = {'T': 'top 50', 'A': '51 to 500', 'B': '501 to 5,000'}


def share(day, newer):
    t = sum(day.values())
    return sum(n for v, n in day.items() if v in newer) / t if t else None


def passed(shares, line=.5):
    """True, False or None: at the line on any of the days given."""
    if any(s is not None and s >= line for s in shares):
        return True
    return None if None in shares else False


def most(xs):
    """More than half of the releases with a known outcome; None when the unknown ones could turn it."""
    if not xs:
        return None
    lo, hi = sum(x is True for x in xs) * 2 > len(xs), sum(x is not False for x in xs) * 2 > len(xs)
    return lo if lo == hi else None


def pct(xs, q):
    xs = sorted(xs)
    k = (len(xs) - 1) * q
    i = int(k)
    return xs[i] + (xs[min(i + 1, len(xs) - 1)] - xs[i]) * (k - i)


def gap(a, b, stat, rng):
    """stat(a) - stat(b), with a percentile interval from resampling the libraries of each band."""
    draws = [stat(rng.choices(a, k=len(a))) - stat(rng.choices(b, k=len(b))) for _ in range(N)]
    return stat(a) - stat(b), pct(draws, .025), pct(draws, .975)


def confirmed(rows):
    """Amendment 2, point 4: libraries whose every release counted in the primary has the same day in data/check/."""
    table = {}
    for x in sorted(glob.glob(os.path.join(c.DATA, 'check', '*.csv'))):
        for r in csv.DictReader(open(x, newline='')):
            if f.ver(r['version']):
                k = (r['project'], f.ver(r['version']))
                table[k] = min(table.get(k, r['first_day']), r['first_day'])
    ok = {}
    for r in rows:
        if not r['apart']:
            ok[r['project']] = ok.get(r['project'], True) and table.get((c.norm(r['project']), f.ver(r['version']))) == r['day0']
    return {p for p, x in ok.items() if x}


def combined(a, b):
    """Amendment 2, point 5: the primary's reading stands only if check 5 gives the same one."""
    if 'inconclusive' in (a, b):
        return 'inconclusive'
    return a if a == b else "not settled: it depends on release dates we couldn't confirm"


def baseline():
    for study, band in (('LH011', None), ('LH014', 'A'), ('LH014', 'B')):
        d = os.path.join(c.ROOT, 'studies', study, 'data')
        rel, vers, lib = defaultdict(list), defaultdict(list), {}
        for r in csv.DictReader(open(os.path.join(d, 'releases.csv'), newline='')):
            if r.get('band') == band:
                rel[r['project']].append(r)
        for r in csv.DictReader(open(os.path.join(d, 'pypi_versions.csv'), newline='')):
            vers[r['project']].append(r['version'])
        for p, rs in rel.items():
            days = defaultdict(lambda: defaultdict(int))
            for r in csv.DictReader(open(os.path.join(d, 'counts', p + '.csv'), newline='')):
                days[r['date']][r['v']] += int(r['downloads'])
            newer = {r['version']: {v for v in vers[p] if f.ver(v) and f.ver(v) >= f.ver(r['version'])} for r in rs}
            lib[p] = most([passed([share(days[f.add(r['day0'], k)], newer[r['version']]) for k in (1, 2)]) for r in rs])
        print(study, band or '', sum(x is True for x in lib.values()), 'of', len(lib))


def study():
    from collect import first_days, gates
    if not gates().get('counts'):
        raise SystemExit('the counts are not complete')
    fd, days = first_days(), defaultdict(lambda: defaultdict(dict))
    for x in sorted(glob.glob(os.path.join(c.DATA, 'counts', '*.csv'))):
        for r in csv.DictReader(open(x, newline='')):
            days[r['project']][r['date']][r['v']] = int(r['n'])
    alld = [f.add(f.READ_FROM, k) for k in range(50)]
    tot = {d: sum(sum(days[p].get(d, {}).values()) for p in days) for d in alld}
    bad = {d for i, d in enumerate(alld) if tot[d] < .5 * st.median(tot[x] for x in alld[max(0, i - 3):i + 4])}
    print('days read as gaps:', sorted(bad) or 'none')
    rows, bands = [], f.bands()
    for b, ps in bands.items():
        for p in ps:
            if f.apart(p):
                continue
            finals = [v for v, _ in fd.get(p, []) if f.ver(v)]
            began = min((d for v, d in fd.get(p, [])), default='')
            for r in f.releases(fd.get(p, [])):
                def s(k, base):
                    d = f.add(r['day0'], k)
                    return None if d in bad else share(days[p].get(d, {}), {v for v in finals if f.ver(v) >= f.ver(base)})
                eve = s(-1, r['replaced']) if f.add(r['replaced_day'], 14) <= r['day0'] else None
                held = p == 'boto3' and f.add(r['day0'], -1) <= '2026-11-17' <= f.add(r['day0'], 2)
                rows.append(dict(band=b, project=p, version=r['version'], day0=r['day0'], replaced=r['replaced'], replaced_day=r['replaced_day'],
                                 began=began, eve=eve, day1=s(1, r['version']), day2=s(2, r['version']), apart='boto3 near 17 November' if held else ''))
    with open(os.path.join(c.DATA, 'release_shares.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, rows[0], lineterminator='\n')
        w.writeheader()
        w.writerows({k: f'{v:.6f}' if isinstance(v, float) else v for k, v in r.items()} for r in rows)
    old = {c.norm(r['project']) for r in csv.DictReader(open(os.path.join(c.ROOT, 'studies/LH014/data/drawn.csv'), newline=''))}

    def outcome(keep=lambda r: True, cols=('day1', 'day2'), line=.5):
        by = {b: defaultdict(list) for b in 'TAB'}
        for r in rows:
            if not r['apart'] and keep(r):
                by[r['band']][r['project']].append(passed([r[k] for k in cols], line))
        return {b: {p: most(x) for p, x in v.items()} for b, v in by.items()}

    def report(title, o, main=False):
        reading = 'inconclusive'
        rng = random.Random(SEED)
        known = {b: [float(x) for x in o[b].values() if x is not None] for b in 'TAB'}
        print(f'\n{title}')
        for b in 'TAB':
            k, u = known[b], sum(x is None for x in o[b].values())
            if main and k:
                sims = [st.mean(rng.choices(k, k=len(k))) for _ in range(N)]
                print(f'  {NAMES[b]}: {sum(k):.0f} of {len(k)} = {st.mean(k):.1%} ({pct(sims, .025):.1%} to {pct(sims, .975):.1%}); unknown {u}; '
                      f'libraries read {sum(not f.apart(p) for p in bands[b])}')
            else:
                print(f'  {NAMES[b]}: {sum(k):.0f} of {len(k)}; unknown {u}')
        for x, y in (('A', 'B'), ('T', 'A'), ('T', 'B')) if main else (('A', 'B'),):
            if not known[x] or not known[y]:
                print(f'  {NAMES[x]} less {NAMES[y]}: no known outcome in one band; inconclusive')
                continue
            d, lo, hi = gap(known[x], known[y], st.mean, rng)
            print(f'  {NAMES[x]} less {NAMES[y]}: {100 * d:.1f} points ({100 * lo:.1f} to {100 * hi:.1f})')
            if (x, y) == ('A', 'B'):
                few = min(len(known['A']), len(known['B'])) < 60 or any(
                    sum(v is None for v in o[b].values()) > .1 * len(o[b]) for b in 'AB')
                r = 'a step' if lo > 0 else 'the reverse' if hi < 0 else 'no step of 10 points or more' if hi < .10 else 'not settled'
                reading = 'inconclusive' if few else r
                print('  READING:', reading)
        return reading

    first = report('PRIMARY: libraries whose releases mostly reached half on day 1 or day 2', outcome(), True)
    report("CHECK 1: without LH014's 160 libraries", outcome(lambda r: c.norm(r['project']) not in old))
    report('CHECK 2: without five build tools and libraries first logged after 12 April 2026',
           outcome(lambda r: c.norm(r['project']) not in NAMED_TOOLS and r['began'] <= '2026-04-12'))
    report('CHECK 3: day 2 alone', outcome(cols=('day2',)))
    report('CHECK 4a: the line at 45 per cent', outcome(line=.45))
    report('CHECK 4b: the line at 55 per cent', outcome(line=.55))
    sure = confirmed(rows)
    fifth = report('CHECK 5 (amendment 2): libraries whose every counted release date is confirmed by pypi.projects',
                   outcome(lambda r: r['project'] in sure), True)
    for b in 'TAB':
        mine = {r['project'] for r in rows if r['band'] == b and not r['apart']}
        g = gates()['check_figures'][b]
        print(f'  {NAMES[b]}: {len(mine & sure)} of {len(mine)} releasing libraries confirmed; in the libraries stage 4 covered, '
              f'the table lacks {g["log_releases"] - g["also_in_log"]} of the log\'s {g["log_releases"]} releases')
    print('\nANSWER, primary and check 5 together (amendment 2, point 5):', combined(first, fifth))

    rng = random.Random(SEED)
    eve, ratio = {b: defaultdict(list) for b in 'TAB'}, {b: defaultdict(list) for b in 'TAB'}
    for r in rows:
        if not r['apart'] and r['eve'] is not None:
            eve[r['band']][r['project']].append(r['eve'])
            if r['eve'] >= .5 and r['day2'] is not None:
                ratio[r['band']][r['project']].append(r['day2'] / r['eve'])
    for title, m, unit in (('SECOND 1: median library, share held on the eve by the version replaced', eve, 100),
                           ('SECOND 2: median library, day-2 share as a fraction of that, where it was at least half', ratio, 1)):
        x = {b: [st.median(v) for v in m[b].values()] for b in 'TAB'}
        print(f'\n{title}')
        for b in 'TAB':
            print(f'  {NAMES[b]}: {unit * st.median(x[b]):.2f} ({len(x[b])} libraries)' if x[b] else f'  {NAMES[b]}: none')
        if min(len(x['A']), len(x['B'])) >= 20:
            d, lo, hi = gap(x['A'], x['B'], st.median, rng)
            print(f'  {NAMES["A"]} less {NAMES["B"]}: {unit * d:.2f} ({unit * lo:.2f} to {unit * hi:.2f})')
        else:
            print('  too few libraries for a comparison')
    print('\nDescription')
    for b in 'TAB':
        rs = [r for r in rows if r['band'] == b and not r['apart']]
        ok = [passed([r['day1'], r['day2']]) for r in rs]
        d1 = defaultdict(list)
        for r in rs:
            if r['day1'] is not None:
                d1[r['project']].append(r['day1'])
        n = defaultdict(int)
        for r in rs:
            n[r['project']] += 1
        print(f'  {NAMES[b]}: {len(rs)} releases, {sum(x is True for x in ok)} reached half, {sum(x is None for x in ok)} unknown; '
              f'median library day-1 share {st.median(st.median(v) for v in d1.values()):.1%}; one release only: {sum(v == 1 for v in n.values())} of {len(n)}')
    l11 = {c.norm(r['project']) for r in csv.DictReader(open(os.path.join(c.ROOT, 'studies/LH011/data/project_order.csv'), newline=''))}
    for b in 'TAB':
        mine = {c.norm(r['project']) for r in rows if r['band'] == b and not r['apart']}
        print(f'  overlap, {NAMES[b]}: of {len(mine)} releasing libraries, {len(mine & l11)} are LH011\'s and {len(mine & old)} LH014\'s')
    near = [r for r in rows if r['apart']]
    print(f'  apart: boto3 releases whose days touch 17 November: {len(near)}, reached half: {sum(passed([r["day1"], r["day2"]]) is True for r in near)}; '
          f'libraries left out by name: {sum(f.apart(p) for v in bands.values() for p in v)}')


if __name__ == '__main__':
    baseline() if '--baseline' in sys.argv else study()
