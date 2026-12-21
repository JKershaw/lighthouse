#!/usr/bin/env python3
"""LH054 checkpoint of 21 December 2026: the brief's day-28 matched point against LH036.

A copy of comparison_2026_11_30.py with three changes: DAYS is 28 (7 and 14 are rerun as a check), Red Hat's
kpatch-patch entries are left out of its product counts (rule of 17 December 2026, post hoc; the count with them is
printed beside), and Red Hat's products are also counted by Red Hat's own dates at days 7, 14 and 28.

For each case, the first retained read on or after day 7, 14 and 28 after the matched event (LH054's D, the
oss-security post of 2026-11-15; LH036's E2, Anthropic's post of 2026-10-27, the event LH054's brief matches
to D), and at each such read: the fix state per tracker (Debian, Ubuntu, Red Hat, SUSE), EPSS and KEV.

Reads only retained files: studies/LH054/data/tables.json and studies/LH036/data/tables.json (each regenerated
byte-identical by its own tabulate.py on a scratch copy before this ran), and the retained EPSS bodies of the
chosen reads. No network request. Usage: python3 -I studies/LH054/analysis/comparison_day28.py

Counting rules, as LH036's interim record (version 0.2) used them:
- Debian: each suite row as the tracker names it; a row naming two suites ("forky, sid") counts as two.
  Debian's page gives no dates, so a fixed state is "fixed by" the read, never "fixed on".
- Ubuntu: the `linux` package per codename, leaving out "upstream" and codenames listed not-affected.
- Red Hat: a product is a distinct product name in `affected_release` (fixed releases, dated by Red Hat as days);
  package_state rows still "Affected" are counted beside it.
- SUSE: a product is counted by the states of its main kernel packages (kernel-default, kernel-source,
  kernel-rt, kernel-64kb), live patches left out (LH054's brief, measure 4; LH036's post hoc baseline rule).
"""
from datetime import date
from pathlib import Path
import gzip
import json

STUDIES = Path(__file__).resolve().parents[2]
MAIN_KERNEL = ('kernel-default', 'kernel-source', 'kernel-rt', 'kernel-64kb')
CASES = {
    'LH054 (CVE-2026-99288, person-found)': ('LH054', 'D', date(2026, 11, 15)),
    'LH036 (CVE-2026-98432, model-written exploit)': ('LH036', 'E2', date(2026, 10, 27)),
}
DAYS = (7, 14, 28)


def day_of(label):
    return date.fromisoformat(label[:10])


def debian(rows):
    out = []
    for r in rows:
        for rel in r['release'].split(', '):
            out.append((r['package'], rel, r['status'], r['version']))
    return out


def ubuntu(u):
    return {c: s for c, (s, v) in u['linux'].items() if c != 'upstream' and s != 'not-affected'}


def redhat(r, event):
    fixed = {}
    for product, package, advisory, released in r['affected_release']:
        if (package or '').startswith('kpatch-patch'):
            continue
        d = date.fromisoformat(released[:10])
        prev = fixed.get(product)
        if prev is None or d < prev[1]:
            fixed[product] = (advisory, d)
    affected = [(p, pkg) for p, pkg, st in r['package_state'] if st == 'Affected']
    earliest = min((v[1] for v in fixed.values()), default=None)
    return fixed, affected, earliest


def suse(s):
    prods = {}
    for product, package, state in s['states']:
        if package in MAIN_KERNEL:
            prods.setdefault(product, set()).add(state)
    n = len(prods)
    released = sum(1 for v in prods.values() if 'Released' in v)
    only_aff = sum(1 for v in prods.values() if v == {'Affected'})
    only_ip = sum(1 for v in prods.values() if v == {'In progress'})
    aff_ip = sum(1 for v in prods.values() if v == {'Affected', 'In progress'})
    na = sum(1 for v in prods.values() if v == {'Not affected'})
    return {'products_with_main_kernel_package': n, 'with_released': released, 'only_affected': only_aff,
            'only_in_progress': only_ip, 'affected_and_in_progress': aff_ip, 'not_affected': na,
            'page_rows': len(s['states'])}


def epss_at(study, label):
    """Latest daily score the read's own EPSS body returned, and its date."""
    p = STUDIES / study / 'data' / ('read-' + label) / 'epss.raw.gz'
    d = json.loads(gzip.decompress(p.read_bytes()))['data'][0]
    return d['date'], float(d['epss']), float(d['percentile'])


result = {}
for name, (study, ev, evdate) in CASES.items():
    t = json.loads((STUDIES / study / 'data' / 'tables.json').read_text())
    reads = t['reads']
    print('=' * 100)
    print(name, '| event', ev, evdate, '| reads:', ', '.join(f'{r} (day {(day_of(r) - evdate).days})' for r in reads))
    first = reads[0]
    for n in DAYS:
        target = evdate.toordinal() + n
        chosen = next((r for r in reads if day_of(r).toordinal() >= target), None)
        key = f'{name} | day >= {n}'
        if chosen is None:
            print(f'\n-- day {n}: no read on or after day {n} yet (blank)')
            result[key] = None
            continue
        off = (day_of(chosen) - evdate).days
        pr = t['per_read'][chosen]
        print(f'\n-- first read on or after day {n} after {ev}: {chosen}, day {off}' + (' (the first read)' if chosen == first else ''))
        cell = {'read': chosen, 'day': off}
        deb = debian(pr['debian'])
        fixed = [f'{p}:{r}' for p, r, s, v in deb if s == 'fixed']
        notfixed = [f'{p}:{r} ({s})' for p, r, s, v in deb if s != 'fixed']
        # left-censoring: was each fixed row already fixed at the study's first read?
        first_deb = {(p, r): s for p, r, s, v in debian(t['per_read'][first]['debian'])}
        cens = [f'{p}:{r}' for p, r, s, v in deb if s == 'fixed' and first_deb.get((p, r)) == 'fixed']
        print(f'Debian: {len(fixed)} of {len(deb)} suite rows fixed by this read; not fixed: {notfixed}')
        print(f'  fixed already at the first read ({first}, left-censored, no date on the page): {cens}')
        cell['debian'] = (len(fixed), len(deb), notfixed, cens)
        ub = ubuntu(pr['ubuntu'])
        rel = sorted(c for c, s in ub.items() if s == 'released')
        print(f'Ubuntu: {len(rel)} of {len(ub)} affected codenames released {rel}; states {dict(sorted(ub.items()))}; notices listed: {len(pr["ubuntu"]["notices"])}')
        cell['ubuntu'] = (len(rel), len(ub), dict(sorted(ub.items())))
        fx, aff, earliest = redhat(pr['redhat'], evdate)
        print(f'Red Hat: {len(fx)} products with a fixed release; {len(aff)} package_state rows Affected {aff}')
        allp = {x[0] for x in pr['redhat']['affected_release']}
        print(f'  products with kpatch-patch entries counted too: {len(allp)}')
        print('  by Red Hat\'s own dates, products dated on or before day N: '
              + ', '.join(f'day {k}: {sum(1 for v in fx.values() if (v[1] - evdate).days <= k)}' for k in (7, 14, 28)))
        print(f'  products: {sorted((p, (v[1] - evdate).days) for p, v in fx.items())}')
        print(f'  earliest Red Hat fix date {earliest} = day {(earliest - evdate).days if earliest else None} after {ev}')
        for p in ('Red Hat Enterprise Linux 8', 'Red Hat Enterprise Linux 9', 'Red Hat Enterprise Linux 10'):
            st = fx.get(p)
            print(f'  {p}: ' + (f'fixed, {st[0]}, dated {st[1]} (day {(st[1] - evdate).days})' if st else 'no fixed release'))
        cell['redhat'] = (len(fx), len(aff), str(earliest), (earliest - evdate).days if earliest else None)
        su = suse(pr['suse'])
        first_su = suse(t['per_read'][first]['suse'])
        print('SUSE by read to here (day, released, of):', [((day_of(x) - evdate).days, suse(t['per_read'][x]['suse'])['with_released'],
              suse(t['per_read'][x]['suse'])['products_with_main_kernel_package']) for x in reads if x <= chosen])
        print(f'SUSE: {su}; with a released main kernel at the first read: {first_su["with_released"]} (left-censored, no dates)')
        cell['suse'] = su
        ed, ev_score, pct = epss_at(study, chosen)
        print(f'EPSS: {ev_score} (percentile {pct}) for {ed}, the latest date this read returned (day {(date.fromisoformat(ed) - evdate).days})')
        cell['epss'] = (ed, ev_score, pct)
        k = pr['kev']
        print(f'KEV: {k["state"]}, catalogue {k.get("catalogVersion")} released {k.get("dateReleased")}')
        cell['kev'] = (k['state'], k.get('catalogVersion'))
        result[key] = cell
    print(f'\nEPSS first date scored: {t["epss_first_date"]} (day {(date.fromisoformat(t["epss_first_date"]) - evdate).days} after {ev});'
          f' steps: {[(s["date"], s["from"], s["to"], s["days_after_event"]) for s in t["epss_steps"]]}')
    print(f'EPSS score on {ev} itself ({evdate}): {t["epss_series"].get(str(evdate), {}).get("epss")}')

# Check: SUSE counts reproduce LH036's interim record (version 0.2, Measure 4 table) at its reads.
t36 = json.loads((STUDIES / 'LH036' / 'data' / 'tables.json').read_text())
print('\nCheck against LH036 record 0.2 SUSE table (products, released, only Affected, only In progress, not affected):')
for r in t36['reads'][:6]:
    s = suse(t36['per_read'][r]['suse'])
    print(' ', r, s['products_with_main_kernel_package'], s['with_released'], s['only_affected'], s['only_in_progress'], s['not_affected'], s['page_rows'])
print('Check: LH054 SUSE by read:')
t54 = json.loads((STUDIES / 'LH054' / 'data' / 'tables.json').read_text())
for r in t54['reads']:
    s = suse(t54['per_read'][r]['suse'])
    print(' ', r, s)

# Per shared release: the first read showing a fixed (Debian) or released (Ubuntu) state, as an observation
# interval in days after the matched event; "by day N" alone where it was already fixed at the study's first read.
print('\nFirst fixed state per Debian suite row and Ubuntu codename, in days after the matched event (all reads held):')
for name, (study, ev, evdate) in CASES.items():
    t = json.loads((STUDIES / study / 'data' / 'tables.json').read_text())
    reads = t['reads']
    print(' ', name)
    keys = []
    for r in reads:
        for p, rel, s, v in debian(t['per_read'][r]['debian']):
            if ('Debian', p + ':' + rel) not in keys:
                keys.append(('Debian', p + ':' + rel))
        for c in ubuntu(t['per_read'][r]['ubuntu']):
            if ('Ubuntu', c) not in keys:
                keys.append(('Ubuntu', c))
    for tracker, k in keys:
        prev = None
        found = None
        for r in reads:
            if tracker == 'Debian':
                st = {p + ':' + rel: s for p, rel, s, v in debian(t['per_read'][r]['debian'])}.get(k)
                ok = st == 'fixed'
            else:
                st = ubuntu(t['per_read'][r]['ubuntu']).get(k)
                ok = st == 'released'
            if ok:
                found = r
                break
            prev = (r, st)
        d = lambda r: (day_of(r) - evdate).days
        if found is None:
            print(f'    {tracker} {k}: not fixed at any read to {reads[-1]} (day {d(reads[-1])}); last state {prev[1]}')
        elif found == reads[0]:
            print(f'    {tracker} {k}: fixed by day {d(found)} (first read, left-censored)')
        elif prev and prev[1] is None:
            print(f'    {tracker} {k}: not named before {found}; fixed by day {d(found)} (named fixed at its first appearance; last read without it day {d(prev[0])})')
        else:
            print(f'    {tracker} {k}: after day {d(prev[0])} ({prev[1]}), by day {d(found)}')

# Added for day 28: which products the live-patch rule drops, and the brief's per-release comparison for the
# products both cases name, on both clocks (D or E2, and E0, the CVE record's publication).
E0 = {'LH054': date(2026, 11, 10), 'LH036': date(2026, 10, 15)}
EV = {s: d for s, _, d in CASES.values()}
T = {s: json.loads((STUDIES / s / 'data' / 'tables.json').read_text()) for s in EV}
MATCHED = {s: next(r for r in T[s]['reads'] if (day_of(r) - EV[s]).days >= 28) for s in EV}
print('\nRed Hat products whose only fixed entries are kpatch-patch, at each matched day-28 read and the latest read:')
for s in EV:
    for r in (MATCHED[s], T[s]['reads'][-1]):
        rows = T[s]['per_read'][r]['redhat']['affected_release']
        kept = redhat(T[s]['per_read'][r]['redhat'], EV[s])[0]
        print(' ', s, r, len(kept), 'without,', len({x[0] for x in rows}), 'with:', sorted({(x[0], x[1], x[3][:10]) for x in rows if x[0] not in kept}))


def suse_first(s):
    """Per product: day (after the event) of the last read without, and first read with, a Released main kernel."""
    first, prev, named = {}, {}, set()
    for r in T[s]['reads']:
        prods = {}
        for product, package, state in T[s]['per_read'][r]['suse']['states']:
            if package in MAIN_KERNEL:
                prods.setdefault(product, set()).add(state)
        for p, v in prods.items():
            named.add(p)
            if p not in first:
                if 'Released' in v:
                    first[p] = (prev.get(p), (day_of(r) - EV[s]).days)
                else:
                    prev[p] = (day_of(r) - EV[s]).days
    return named, first


print('\nSUSE at the matched reads, every main kernel row Released (strict) beside any Released (the rule used):')
for s in EV:
    for n in DAYS:
        r = next(x for x in T[s]['reads'] if (day_of(x) - EV[s]).days >= n)
        prods = {}
        for product, package, state in T[s]['per_read'][r]['suse']['states']:
            if package in MAIN_KERNEL:
                prods.setdefault(product, set()).add(state)
        print(' ', s, r, 'any', sum('Released' in v for v in prods.values()), 'strict', sum(v == {'Released'} for v in prods.values()), 'of', len(prods))

n1, f1 = suse_first('LH054')
n2, f2 = suse_first('LH036')
b1 = {p for p, v in f1.items() if v[1] <= (day_of(MATCHED['LH054']) - EV['LH054']).days}
b2 = {p for p, v in f2.items() if v[1] <= (day_of(MATCHED['LH036']) - EV['LH036']).days}
both = n1 & n2
print(f'\nSUSE products named with a main kernel package at any read in both cases: {len(both)}; released by the day-28 read: '
      f'NoisyTCP {len(b1 & both)}, CVE-2026-98432 {len(b2 & both)}, both {len(b1 & b2)}, only NoisyTCP {len((b1 - b2) & both)}, only CVE-2026-98432 {len((b2 - b1) & both)}')
print('  only NoisyTCP:', sorted((b1 - b2) & both), '\n  only CVE-2026-98432:', sorted((b2 - b1) & both))

print('\nRed Hat products with a fixed kernel release (no kpatch) in both, at the latest reads: days by Red Hat\'s dates')
r1 = redhat(T['LH054']['per_read'][T['LH054']['reads'][-1]]['redhat'], None)[0]
r2 = redhat(T['LH036']['per_read'][T['LH036']['reads'][-1]]['redhat'], None)[0]
print('  product | NoisyTCP after D, after E0 | CVE-2026-98432 after E2, after E0')
tally = {'event': [0, 0, 0], 'E0': [0, 0, 0]}
for p in sorted(set(r1) & set(r2)):
    a, b = r1[p][1], r2[p][1]
    v = ((a - EV['LH054']).days, (a - E0['LH054']).days, (b - EV['LH036']).days, (b - E0['LH036']).days)
    print('  ', p, '|', v[0], v[1], '|', v[2], v[3])
    for k, x, y in (('event', v[0], v[2]), ('E0', v[1], v[3])):
        tally[k][0 if x < y else 1 if x == y else 2] += 1
print('  fewer days for NoisyTCP, equal, more:', tally)
print('  fixed only in NoisyTCP:', sorted(set(r1) - set(r2)), '\n  fixed only in CVE-2026-98432:', sorted(set(r2) - set(r1)))
print('\nTo turn days after D into days after E0 add', (EV['LH054'] - E0['LH054']).days, '; days after E2 into days after E0 add', (EV['LH036'] - E0['LH036']).days)
