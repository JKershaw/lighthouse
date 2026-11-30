#!/usr/bin/env python3
"""LH054 checkpoint of 30 November 2026: first matched-clock comparison with LH036.

For each case, the first retained read on or after day 7 and day 14 after the matched event (LH054's D, the
oss-security post of 2026-11-15; LH036's E2, Anthropic's post of 2026-10-27, the event LH054's brief matches
to D), and at each such read: the fix state per tracker (Debian, Ubuntu, Red Hat, SUSE), EPSS and KEV.

Reads only retained files: studies/LH054/data/tables.json and studies/LH036/data/tables.json (each regenerated
byte-identical by its own tabulate.py on a scratch copy before this ran), and the retained EPSS bodies of the
chosen reads. No network request. Usage: python3 -I studies/LH054/analysis/comparison_2026_11_30.py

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
DAYS = (7, 14)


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
        print(f'  earliest Red Hat fix date {earliest} = day {(earliest - evdate).days if earliest else None} after {ev}')
        for p in ('Red Hat Enterprise Linux 8', 'Red Hat Enterprise Linux 9', 'Red Hat Enterprise Linux 10'):
            st = fx.get(p)
            print(f'  {p}: ' + (f'fixed, {st[0]}, dated {st[1]} (day {(st[1] - evdate).days})' if st else 'no fixed release'))
        cell['redhat'] = (len(fx), len(aff), str(earliest), (earliest - evdate).days if earliest else None)
        su = suse(pr['suse'])
        first_su = suse(t['per_read'][first]['suse'])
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
