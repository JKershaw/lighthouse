#!/usr/bin/env python3
"""LH056 tabulator: the brief's measures 1 to 7 (studies/LH056/brief.md, protocol 0.1 of 18 November 2026,
no amendment), computed from retained files only. No network request is made; nothing is fetched or run.

Written on 3 December 2026 for the record, version 0.1 (schedule row LH056-record), by a research subagent
of the Research run 2026-12-03T151136Z-anthropic-research, after both outcome reads had been collected. The
writer had seen, before writing it, the schedule notes for reads 1 and 2 (which quote the case versions'
day-0 and tail counts) and the raw rows of Q6 while learning the files' shape. Every choice marked CHOICE
below was therefore made after some outcomes were seen. None changes the brief's question, case,
comparison releases, clocks, measures, pre-set reading, floor, robustness check or missing-evidence rules.

Inputs (all retained in the repository):
  data/prebrief-2026-11-18T1319Z/pypi_project_page.raw   E5, release times (to check the brief's h values)
  data/read-<label>/Q1..Q6 *.attempt1.raw, pypistats_overall.attempt1.raw, fetchlog.csv
  data/closure-2026-12-03T1514Z/ and data/prebrief-2026-11-18T1319Z/   measure 7 (event-record state)

Outputs (analysis/, overwritten on each run): daily_totals.csv, m1_day0.csv, m2_tail.csv,
  m2_tail_by_installer.csv, m2_tail_by_file_type.csv, m3_index.csv, m3_reading.csv, m5_installer.csv,
  m5_installer_by_name.csv, m5_system.csv, m5_ci.csv, m6_displaced.csv, m7_event_records.json,
  reread_comparison.csv, summary.txt (the same text this script prints).

Replay (the record's figures):
  python3 -I studies/LH056/scripts/tabulate.py --read 2026-12-03T1415Z --compare 2026-11-20T1415Z
  git diff --exit-code studies/LH056/analysis/
"""
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from statistics import median
import argparse
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
OUT = ROOT / 'analysis'
PAGE = DATA / 'prebrief-2026-11-18T1319Z' / 'pypi_project_page.raw'

PROJECT = 'agent-framework'
CASE = ['1.26.1', '1.26.2']
CASE_UNITS = ['1.26.1', '1.26.2', 'case']
DAY0 = '2026-11-17'
DISPLACED = '1.26.0'
# Brief, "Population and unit": the thirteen comparison releases and their day 0, fixed before any count.
COMPARISON = {
    '1.14.0': '2026-08-14', '1.15.0': '2026-08-21', '1.16.0': '2026-08-28', '1.17.0': '2026-09-03',
    '1.18.0': '2026-09-10', '1.19.0': '2026-09-18', '1.20.0': '2026-10-02', '1.21.0': '2026-10-08',
    '1.22.0': '2026-10-15', '1.23.0': '2026-10-22', '1.24.0': '2026-10-30', '1.25.0': '2026-11-07',
    '1.26.0': '2026-11-12',
}
# Brief, "Clocks": comparison h values (hours), as the brief states them, checked below against E5.
H_BRIEF = {'1.14.0': 21.35, '1.15.0': 0.6256, '1.16.0': 22.8267, '1.17.0': 14.1086, '1.18.0': 14.5217,
           '1.19.0': 13.0422, '1.20.0': 9.3622, '1.21.0': 13.3489, '1.22.0': 14.0836, '1.23.0': 6.9728,
           '1.24.0': 2.3697, '1.25.0': 8.3097, '1.26.0': 5.5842}
UTC = timezone.utc
T = lambda hh, mm, ss: datetime(2026, 11, 17, hh, mm, ss, tzinfo=UTC)
UP_1261, UP_1262 = T(20, 35, 20), T(21, 8, 39)       # E5, to the second; StepSecurity (E1) agrees
CLOCKS = {
    # StepSecurity (E1), primary: quarantines at 21:06:16 and 21:16:44.
    'StepSecurity': {'1.26.1': (UP_1261, T(21, 6, 16)), '1.26.2': (UP_1262, T(21, 16, 44))},
    # Aikido (E3), approximate by its own wording: 1.26.1 pulled "around the same time" as 1.26.2's upload
    # (taken as 21:08:39, brief), both gone "By 21:20".
    'Aikido': {'1.26.1': (UP_1261, UP_1262), '1.26.2': (UP_1262, T(21, 20, 0))},
}
H_CASE_BRIEF = {('StepSecurity', '1.26.1'): 0.5156, ('StepSecurity', '1.26.2'): 0.1347,
                ('StepSecurity', 'case'): 0.6503, ('Aikido', '1.26.1'): 0.5553,
                ('Aikido', '1.26.2'): 0.1892, ('Aikido', 'case'): 0.7444}
FLOOR = 100                                          # brief, measure 3 (a)
INSTALLERS = ['pip', 'uv', 'poetry', 'pdm']          # brief, measure 3 (b): installer fetches only
# Brief, measure 5: mirror tools named by ClickPy, adopting LH040's list.
MIRRORS = {'bandersnatch', 'devpi', 'Nexus', 'Artifactory', 'z3c.pypimirror', 'pep381client'}
CI_KNOWN = {'pip', 'uv'}                             # LH011's rule
INST_GROUPS = ['pip', 'uv', 'poetry', 'pdm', 'mirror tools', 'Browser', 'requests', 'other names',
               'no installer name']
TAIL = [(date(2026, 11, 17) + timedelta(days=k)).isoformat() for k in range(1, 15)]   # days 1 to 14


def group_installer(name):
    if name == '':
        return 'no installer name'
    if name in INSTALLERS or name in ('Browser', 'requests'):
        return name
    if name in MIRRORS:
        return 'mirror tools'
    return 'other names'


def read_csv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))


def write_csv(name, rows, fields):
    with open(OUT / name, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, '') for k in fields})


def r6(x):
    return '' if x is None else round(x, 6)


def pct(x, d=2):
    return 'unknown' if x is None else ('%.' + str(d) + 'f%%') % (100 * x)


def check_hashes(rd):
    """Every kept body of a read matches the SHA-256 its fetch log gives for the bytes received."""
    out = {}
    for r in read_csv(rd / 'fetchlog.csv'):
        if r.get('file'):
            ok = hashlib.sha256((rd / r['file']).read_bytes()).hexdigest() == r['sha256']
            out[r['name']] = ok if r.get('emails_withheld') in ('0', '') else 'redacted (%s)' % r['emails_withheld']
    return out


def load(rd):
    """Every cell of Q1 to Q6 as {query: {key tuple: count}}, duplicate rows for one key summed (the brief's
    duplicate-row rule; Q1 already sums by date in SQL)."""
    keys = {'Q1_daily_totals': ['date'], 'Q2_daily_by_version': ['date', 'version'],
            'Q3_installer': ['date', 'version', 'installer'], 'Q4_file_type': ['date', 'version', 'type'],
            'Q5_system': ['date', 'version', 'system'], 'Q6_ci': ['date', 'version', 'installer', 'ci']}
    cells, dupes = {}, {}
    for q, ks in keys.items():
        c, seen = defaultdict(int), defaultdict(int)
        for r in read_csv(rd / (q + '.attempt1.raw')):
            k = tuple(r[x] for x in ks)
            c[k] += int(r['count'])
            seen[k] += 1
        cells[q] = dict(c)
        dupes[q] = sorted(k for k, n in seen.items() if n > 1)
    return cells, dupes


def release_times():
    """Version and upload time of every release in E5's release history (first upload, as PyPI shows it)."""
    t = PAGE.read_text('utf-8', 'replace')
    out = {}
    for v, ts in re.findall(r'class="release__version">\s*<a href="/project/agent-framework/([^/]+)/">[^<]*</a>'
                            r'.*?<time datetime="([^"]+)"', t, flags=re.S):
        out[v] = datetime.strptime(ts, '%Y-%m-%dT%H:%M:%S%z')
    return out


def is_final(v):
    return all(p.isdigit() for p in v.split('.'))


def key(v):
    return tuple(int(x) for x in v.split('.'))


def h_comparison(rel, up):
    """h(R) for a comparison release: hours of its day 0 during which it was the highest final release, from
    the final releases' upload times on E5 (case versions excluded: none falls on a comparison day 0)."""
    finals = {v: u for v, u in up.items() if is_final(v) and v not in CASE}
    d0 = finals[rel].replace(hour=0, minute=0, second=0)
    d1 = d0 + timedelta(days=1)
    ev = sorted({d0, d1} | {u for u in finals.values() if d0 < u < d1})
    tot = 0.0
    for a, b in zip(ev, ev[1:]):
        live = [v for v, u in finals.items() if u <= a]
        if live and max(live, key=key) == rel:
            tot += (b - a).total_seconds()
    return tot / 3600


def gaps(totals):
    """Brief, missing evidence: a day is a gap if ClickPy holds no total, or the total is below half the median
    of d-3 to d+3. CHOICE (LH040's choice 2, adopted): d is included in the seven, and at the ends of the series
    the days held in that span are used."""
    days = sorted(totals)
    first, last = date.fromisoformat(days[0]), date.fromisoformat(days[-1])
    out = {}
    d = first
    while d <= last:
        s = d.isoformat()
        win = [totals[x] for x in ((d + timedelta(days=k)).isoformat() for k in range(-3, 4)) if x in totals]
        out[s] = s not in totals or totals[s] < 0.5 * median(win)
        d += timedelta(days=1)
    return out


def reading(i, lo, hi):
    if i is None:
        return None
    return 'within' if lo <= i <= hi else ('above' if i > hi else 'below')


def word(r_by_clock):
    """Brief, measure 3: the pre-set reading for one case unit from its position under both clocks."""
    rs = set(r_by_clock.values())
    if None in rs:
        return 'unknown'
    if rs == {'within'}:
        return 'was fetched as an ordinary newest release was in its first hours'
    if rs == {'above'}:
        return 'faster'
    if rs == {'below'}:
        return 'slower'
    return 'depends on the clock'


def main():
    ap = argparse.ArgumentParser(description='LH056 tabulator (offline).')
    ap.add_argument('--read', required=True)
    ap.add_argument('--compare', help='earlier read label, for the re-read comparison')
    a = ap.parse_args()
    rd = DATA / ('read-' + a.read)
    OUT.mkdir(exist_ok=True)
    L = []
    P = L.append

    hashes = check_hashes(rd)
    assert all(v is True for v in hashes.values()), hashes
    cells, dupes = load(rd)
    Q1, Q2, Q3, Q4, Q5, Q6 = (cells[q] for q in ['Q1_daily_totals', 'Q2_daily_by_version', 'Q3_installer',
                                                  'Q4_file_type', 'Q5_system', 'Q6_ci'])
    totals = {k[0]: v for k, v in Q1.items()}
    gap = gaps(totals)
    last_held = max(totals)
    P('LH056 tabulator output, read %s%s' % (a.read, (', compared with ' + a.compare) if a.compare else ''))
    P('Retained bodies match their logged SHA-256: %s (%d checked)' % (all(v is True for v in hashes.values()),
                                                                      len(hashes)))
    P('Fetch log statuses: ' + '; '.join('%s %s attempt %s' % (r['name'], r['status'], r['attempt'])
                                         for r in read_csv(rd / 'fetchlog.csv')))
    P('Daily totals held: %s to %s, %d days; duplicate keys after the SQL sum: %s'
      % (min(totals), last_held, len(totals), {q: len(v) for q, v in dupes.items()}))
    P('Gap days (brief rule): %s' % ([d for d, g in sorted(gap.items()) if g] or 'none'))
    write_csv('daily_totals.csv', [{'date': d, 'count': totals.get(d, ''), 'gap': gap[d]} for d in sorted(gap)],
              ['date', 'count', 'gap'])

    def total(d):
        return None if gap.get(d, True) else totals.get(d)

    def count(v, d):
        """A version's fetches on a day; None is 'no record' (brief: never zero, for case and comparison)."""
        return Q2.get((d, v))

    # ---------------- Measure 1 ----------------
    P('')
    P('Measure 1: day-0 count, 17 November 2026 (every C0 includes any fetch logged after that version\'s '
      'quarantine the same day)')
    tot0 = total(DAY0)
    P('  agent-framework daily total, 17 November: %s (gap: %s)' % (totals.get(DAY0), gap.get(DAY0)))
    m1 = []
    c0 = {}
    for v in CASE:
        c0[v] = count(v, DAY0)
    c0['case'] = None if None in (c0['1.26.1'], c0['1.26.2']) else c0['1.26.1'] + c0['1.26.2']
    for u in CASE_UNITS:
        vs = CASE if u == 'case' else [u]
        ft = defaultdict(int)
        for (d, v, t), n in Q4.items():
            if d == DAY0 and v in vs:
                ft[t] += n
        s0 = None if c0[u] is None or tot0 is None else c0[u] / tot0
        m1.append({'unit': u, 'C0': c0[u] if c0[u] is not None else 'no record', 'S0': r6(s0),
                   'bdist_wheel': ft.get('bdist_wheel', 0), 'sdist': ft.get('sdist', 'no row'),
                   'file_type_sum': sum(ft.values())})
        P('  %s: C0 %s; S0 %s; by file type %s' % (u, c0[u], pct(s0, 3), dict(ft) or 'no row'))
    write_csv('m1_day0.csv', m1, ['unit', 'C0', 'S0', 'bdist_wheel', 'sdist', 'file_type_sum'])
    # Consistency of the day-0 count across the five tables.
    for v in CASE:
        sums = {q: sum(n for k, n in cells[q].items() if k[0] == DAY0 and k[1] == v)
                for q in ['Q2_daily_by_version', 'Q3_installer', 'Q4_file_type', 'Q5_system', 'Q6_ci']}
        P('  %s day-0 total by table: %s' % (v, sums))

    # ---------------- Measure 2 ----------------
    P('')
    P('Measure 2: fetches on days 1 to 14 (18 November to 1 December); a day with no row is "no record"')
    m2 = []
    for d in TAIL:
        row = {'date': d, 'day': (date.fromisoformat(d) - date(2026, 11, 17)).days,
               'package_total': totals.get(d, 'not held'), 'gap': gap.get(d, True)}
        for v in CASE:
            n = count(v, d) if d in totals else None
            row[v] = ('unknown (gap)' if gap.get(d, True) else (n if n is not None else 'no record'))
        m2.append(row)
    write_csv('m2_tail.csv', m2, ['date', 'day', '1.26.1', '1.26.2', 'package_total', 'gap'])
    for v in CASE:
        held = [r[v] for r in m2 if isinstance(r[v], int)]
        norec = [r['date'] for r in m2 if r[v] == 'no record']
        unk = [r['date'] for r in m2 if isinstance(r[v], str) and r[v].startswith('unknown')]
        P('  %s: sum over %d days with a row = %d; days with no record: %d %s; gap days: %d'
          % (v, len(held), sum(held), len(norec), norec, len(unk)))
        P('    by day: ' + ', '.join('%s %s' % (r['date'][5:], r[v]) for r in m2))
    # Not a measure: the brief makes every measure on a gap day unknown. Described only, so a reader can see what
    # ClickPy held on those days (CHOICE, made after the gap days and the tail were seen).
    gd = [d for d in TAIL if gap.get(d, True)]
    raw = {v: [(d[5:], Q2.get((d, v), 'no row')) for d in gd] for v in CASE}
    gi = defaultdict(int)
    for (d, v, i), n in Q3.items():
        if d in gd and v in CASE:
            gi[i or '(none)'] += n
    P('  NOT A MEASURE (gap days are unknown under the brief): rows ClickPy holds on the %d gap days %s: %s; package '
      'totals %s; by installer, both versions: %s' % (len(gd), [d[5:] for d in gd], raw,
                                                      [(d[5:], totals.get(d)) for d in gd], dict(gi)))
    for d in gd:
        win = [totals[x] for x in ((date.fromisoformat(d) + timedelta(days=k)).isoformat() for k in range(-3, 4))
               if x in totals]
        P('    gap test %s: total %s, half the median of d-3 to d+3 %.1f, weekday %s' % (
            d, totals.get(d), 0.5 * median(win), date.fromisoformat(d).strftime('%A')))
    allgaps = [d for d, g in sorted(gap.items()) if g]
    wk = defaultdict(int)
    for d in allgaps:
        wk[date.fromisoformat(d).strftime('%A')] += 1
    P('  weekdays of all %d gap days, 1 August to 1 December: %s' % (len(allgaps), dict(sorted(wk.items()))))
    both = [r['1.26.1'] + r['1.26.2'] for r in m2 if isinstance(r['1.26.1'], int) and isinstance(r['1.26.2'], int)]
    P('  both versions, days with a row for both: %d days, %d fetches' % (len(both), sum(both)))
    for q, col, fname in [('Q3_installer', 'installer', 'm2_tail_by_installer.csv'),
                          ('Q4_file_type', 'type', 'm2_tail_by_file_type.csv')]:
        agg = defaultdict(lambda: defaultdict(int))
        for k, n in cells[q].items():
            if k[0] in TAIL and k[1] in CASE and not gap.get(k[0], True):
                agg[k[2]][k[1]] += n
        rows = [{col: c or '(none)', '1.26.1': agg[c]['1.26.1'], '1.26.2': agg[c]['1.26.2'],
                 'both': agg[c]['1.26.1'] + agg[c]['1.26.2']} for c in sorted(agg, key=lambda c: -sum(agg[c].values()))]
        write_csv(fname, rows, [col, '1.26.1', '1.26.2', 'both'])
        tb = sum(r['both'] for r in rows)
        P('  tail by %s (days 1 to 14, both versions %d): ' % (col, tb) +
          '; '.join('%s %d+%d=%d (%s)' % (r[col], r['1.26.1'], r['1.26.2'], r['both'], pct(r['both'] / tb, 1))
                    for r in rows))
    by_day_inst = defaultdict(lambda: defaultdict(int))
    for (d, v, i), n in Q3.items():
        if d in TAIL and v in CASE and i in INSTALLERS:
            by_day_inst[d][i] += n
    P('  tail installer fetches (pip, uv, poetry, pdm) by day, both versions: ' +
      ', '.join('%s %s' % (d[5:], dict(by_day_inst[d])) for d in TAIL if by_day_inst[d]))

    # ---------------- Measure 3 ----------------
    P('')
    P('Measure 3: per-hour share index I = S0 / (h/24)')
    up = release_times()
    h_cmp = {}
    for v in COMPARISON:
        assert up[v].date().isoformat() == COMPARISON[v], v
        h_cmp[v] = h_comparison(v, up)
        assert abs(h_cmp[v] - H_BRIEF[v]) < 0.00006, (v, h_cmp[v], H_BRIEF[v])
    assert up['1.26.1'] == UP_1261 and up['1.26.2'] == UP_1262
    P('  comparison h from E5 agree with the brief\'s to 4 decimals: True (13 checked); case upload times on E5 '
      'agree with the brief: True')
    h_case = {}
    for c, spans in CLOCKS.items():
        for v in CASE:
            h_case[(c, v)] = (spans[v][1] - spans[v][0]).total_seconds() / 3600
        h_case[(c, 'case')] = h_case[(c, '1.26.1')] + h_case[(c, '1.26.2')]
    for k, hv in h_case.items():
        assert abs(hv - H_CASE_BRIEF[k]) < 0.00006, (k, hv)
    P('  case h (hours): ' + '; '.join('%s %s %.4f' % (c, u, h_case[(c, u)]) for c, u in sorted(h_case)))

    def inst_fetches(v, d):
        return sum(n for (dd, vv, i), n in Q3.items() if dd == d and vv == v and i in INSTALLERS)

    def inst_total(d):
        return None if gap.get(d, True) else sum(n for (dd, vv, i), n in Q3.items() if dd == d and i in INSTALLERS)

    def s0_all(v, d):
        n, t = count(v, d), total(d)
        return None if n is None or t is None else n / t

    def s0_inst(v, d):
        if count(v, d) is None or inst_total(d) is None:
            return None
        return inst_fetches(v, d) / inst_total(d)

    idx_rows, read_rows = [], []
    results = {}
    for basis, sfun in [('all fetches', s0_all), ('installer fetches only', s0_inst)]:
        cmp_i = {}
        for v, d in COMPARISON.items():
            s = sfun(v, d)
            cmp_i[v] = None if s is None else s / (h_cmp[v] / 24)
            idx_rows.append({'basis': basis, 'release': v, 'day0': d, 'C0': count(v, d) if count(v, d) is not None
                             else 'no record', 'installer_C0': inst_fetches(v, d), 'S0': r6(s), 'h': r6(h_cmp[v]),
                             'clock': '', 'I': r6(cmp_i[v])})
        known = [x for x in cmp_i.values() if x is not None]
        lo, med, hi = min(known), median(known), max(known)
        P('  [%s] comparison releases with a known share: %d of 13; I min %.4f, median %.4f, max %.4f; band %.2f to '
          '%.2f times the median' % (basis, len(known), lo, med, hi, lo / med, hi / med))
        P('    comparison I: ' + ', '.join('%s %.4f' % (v, cmp_i[v]) for v in COMPARISON if cmp_i[v] is not None))
        for u in CASE_UNITS:
            vs = CASE if u == 'case' else [u]
            ss = [sfun(v, DAY0) for v in vs]
            s = None if None in ss else sum(ss)
            pos = {}
            for c in CLOCKS:
                i = None if s is None else s / (h_case[(c, u)] / 24)
                rank = None if i is None else 1 + sum(1 for x in known if x > i)
                pos[c] = reading(i, lo, hi)
                results[(basis, u, c)] = (i, rank, pos[c])
                idx_rows.append({'basis': basis, 'release': u, 'day0': DAY0, 'C0': c0[u],
                                 'installer_C0': sum(inst_fetches(v, DAY0) for v in vs), 'S0': r6(s),
                                 'h': r6(h_case[(c, u)]), 'clock': c, 'I': r6(i)})
                P('    %s under %s: S0 %s, h %.4f, I %.4f, rank %d of %d (1 = highest), %.2f times the median, %s '
                  'the range (%.2f times the comparison maximum; described, not part of the rule)'
                  % (u, c, pct(s, 3), h_case[(c, u)], i, rank, len(known) + 1, i / med, pos[c], i / hi))
            results[(basis, u, 'word')] = word(pos)
    for u in CASE_UNITS:
        w_all, w_inst = results[('all fetches', u, 'word')], results[('installer fetches only', u, 'word')]
        known_n = sum(1 for v in COMPARISON if s0_all(v, COMPARISON[v]) is not None)
        reasons = []
        if c0[u] is None or c0[u] < FLOOR:
            reasons.append('(a) day-0 count %s below the floor of %d' % (c0[u], FLOOR))
        if w_all != w_inst:
            reasons.append('(b) reading differs on installer fetches only ("%s" against "%s")' % (w_inst, w_all))
        if known_n < 10:
            reasons.append('(c) only %d comparison releases have a known day-0 share' % known_n)
        final = 'not made' if reasons else w_all
        read_rows.append({'unit': u, 'C0': c0[u], 'floor_met': c0[u] is not None and c0[u] >= FLOOR,
                          'reading_all': w_all, 'reading_installer_only': w_inst,
                          'comparison_known': known_n, 'pre_set_reading': final, 'why_not_made': '; '.join(reasons)})
        P('  %s: reading on all fetches "%s"; on installer fetches only "%s"; floor met %s; comparison known %d; '
          'PRE-SET READING: %s%s' % (u, w_all, w_inst, c0[u] >= FLOOR, known_n, final,
                                     (' [' + '; '.join(reasons) + ']') if reasons else ''))
    write_csv('m3_index.csv', idx_rows, ['basis', 'release', 'day0', 'C0', 'installer_C0', 'S0', 'h', 'clock', 'I'])
    write_csv('m3_reading.csv', read_rows, ['unit', 'C0', 'floor_met', 'reading_all', 'reading_installer_only',
                                            'comparison_known', 'pre_set_reading', 'why_not_made'])
    P('  installer fetches (pip, uv, poetry, pdm) on 17 November: 1.26.1 %d, 1.26.2 %d, package %s'
      % (inst_fetches('1.26.1', DAY0), inst_fetches('1.26.2', DAY0), inst_total(DAY0)))

    # POST HOC (CHOICE made on 3 December 2026 after every count above had been seen; one comparison, not in the
    # brief, untested): day-0 fetches outside the four installers, in absolute numbers per release, without the
    # per-hour scaling, to see whether the all-fetch index is driven by a per-release rather than per-hour volume.
    oth = {}
    for v, d in list(COMPARISON.items()) + [(v, DAY0) for v in CASE]:
        oth[v] = count(v, d) - inst_fetches(v, d)
    co = [oth[v] for v in COMPARISON]
    P('  POST HOC (one comparison, chosen after the counts were seen): day-0 fetches outside pip, uv, poetry and pdm, '
      'per release, not scaled by hours: comparison min %d, median %d, max %d (%s); 1.26.1 %d, 1.26.2 %d; installer '
      'fetches on day 0: comparison min %d, median %d, max %d; 1.26.1 %d, 1.26.2 %d' % (
          min(co), median(co), max(co), ', '.join('%s %d' % (v, oth[v]) for v in COMPARISON), oth['1.26.1'],
          oth['1.26.2'], min(inst_fetches(v, d) for v, d in COMPARISON.items()),
          median([inst_fetches(v, d) for v, d in COMPARISON.items()]),
          max(inst_fetches(v, d) for v, d in COMPARISON.items()), inst_fetches('1.26.1', DAY0),
          inst_fetches('1.26.2', DAY0)))

    # ---------------- Measure 4 ----------------
    P('')
    P('Measure 4: 1.26.1 beside 1.26.2 (description): see measures 1 and 3; C0 %s and %s; S0 %s and %s'
      % (c0['1.26.1'], c0['1.26.2'], pct(s0_all('1.26.1', DAY0), 3), pct(s0_all('1.26.2', DAY0), 3)))
    for c in CLOCKS:
        P('  %s clock: I %.4f and %.4f (ratio 1.26.2 / 1.26.1 = %.2f)' % (
            c, results[('all fetches', '1.26.1', c)][0], results[('all fetches', '1.26.2', c)][0],
            results[('all fetches', '1.26.2', c)][0] / results[('all fetches', '1.26.1', c)][0]))

    # ---------------- Measure 5 ----------------
    P('')
    P('Measure 5: who fetched on day 0 (shares of each unit\'s day-0 fetches; comparison median and range over the '
      '13 releases). Categories with no fetch for any of the 15 releases are listed, not compared.')
    units = {u: (CASE if u == 'case' else [u], DAY0) for u in CASE_UNITS}
    units.update({v: ([v], d) for v, d in COMPARISON.items()})

    def shares(q, grp):
        out = {}
        for u, (vs, d) in units.items():
            c = defaultdict(int)
            for k, n in cells[q].items():
                if k[0] == d and k[1] in vs:
                    c[grp(k[2])] += n
            out[u] = c
        return out

    inst = shares('Q3_installer', group_installer)
    syst = shares('Q5_system', lambda s: s or 'no system')
    by_name = shares('Q3_installer', lambda i: i or '(none)')
    n_cmp, outside = 0, defaultdict(list)
    m5 = {}
    sys_cats = sorted({c for u in syst for c in syst[u]})
    for label, sh, cats in [('installer', inst, INST_GROUPS), ('system', syst, sys_cats)]:
        rows = []
        for cat in cats:
            if not any(sh[u].get(cat) for u in units):
                P('  %s %s: none recorded for any of the 15 releases' % (label, cat))
                continue
            cs = [sh[v].get(cat, 0) / sum(sh[v].values()) for v in COMPARISON]
            lo, med, hi = min(cs), median(cs), max(cs)
            n_cmp += 1
            row = {'category': cat, 'comparison_median': r6(med), 'comparison_min': r6(lo), 'comparison_max': r6(hi)}
            txt = []
            for u in CASE_UNITS:
                n = sh[u].get(cat, 0)
                s = n / sum(sh[u].values())
                row[u + '_n'] = n
                row[u + '_share'] = r6(s)
                pos = reading(s, lo, hi)
                if pos != 'within':
                    outside[u].append('%s %s (%s)' % (label, cat, pos))
                txt.append('%s %d (%s, %s)' % (u, n, pct(s), pos))
            rows.append(row)
            P('  %s %s: %s; comparison median %s, range %s to %s' % (label, cat, '; '.join(txt), pct(med), pct(lo),
                                                                    pct(hi)))
        m5[label] = rows
        write_csv('m5_%s.csv' % label, rows, ['category'] + [u + x for u in CASE_UNITS for x in ('_n', '_share')] +
                  ['comparison_median', 'comparison_min', 'comparison_max'])
    names = sorted({n for u in by_name for n in by_name[u]})
    write_csv('m5_installer_by_name.csv', [dict({'installer': n}, **{u: by_name[u].get(n, 0) for u in units})
                                           for n in names], ['installer'] + list(units))
    # CI share under LH011's rule (pip and uv only), from Q6 (pypi.pypi).
    ci_rows = []
    cis = {}
    for u, (vs, d) in units.items():
        t = f = allr = 0
        for (dd, v, i, ci), n in Q6.items():
            if dd == d and v in vs:
                allr += n
                if i in CI_KNOWN:
                    t += n
                    f += n if ci == 'true' else 0
        cis[u] = (f / t if t else None, f, t, allr - t, allr)
        ci_rows.append({'unit': u, 'ci_true': f, 'pip_uv': t, 'ci_share': r6(cis[u][0]), 'not_known': allr - t,
                        'all': allr})
    write_csv('m5_ci.csv', ci_rows, ['unit', 'ci_true', 'pip_uv', 'ci_share', 'not_known', 'all'])
    cs = [cis[v][0] for v in COMPARISON]
    lo, med, hi = min(cs), median(cs), max(cs)
    n_cmp += 1
    for u in CASE_UNITS:
        pos = reading(cis[u][0], lo, hi)
        if pos != 'within':
            outside[u].append('CI share (%s)' % pos)
        P('  CI share (pip and uv): %s %d of %d = %s, %s; not known %d of %d' % (
            u, cis[u][1], cis[u][2], pct(cis[u][0]), pos, cis[u][3], cis[u][4]))
    P('  CI share comparison median %s, range %s to %s' % (pct(med), pct(lo), pct(hi)))
    P('  categories compared per unit: %d; outside the comparison range: ' % n_cmp +
      '; '.join('%s %d %s' % (u, len(outside[u]), outside[u]) for u in CASE_UNITS))
    P('  installers by own name on day 0: ' + '; '.join('%s %s' % (u, dict(by_name[u])) for u in CASE_UNITS))

    # ---------------- Measure 6 ----------------
    P('')
    P('Measure 6: the displaced version, 16 to 19 November (description; no rate attributed to the quarantine)')
    m6 = []
    for d in ['2026-11-16', '2026-11-17', '2026-11-18', '2026-11-19']:
        row = {'date': d, 'package_total': totals.get(d), 'gap': gap.get(d)}
        for v in [DISPLACED] + CASE:
            n = count(v, d)
            row[v] = n if n is not None else ('not yet uploaded' if d < DAY0 else 'no record')
        row['1.26.0_share'] = r6(count(DISPLACED, d) / totals[d]) if count(DISPLACED, d) is not None else ''
        m6.append(row)
        P('  %s: 1.26.0 %s (%s of package), 1.26.1 %s, 1.26.2 %s, package %s' % (
            d, row[DISPLACED], pct(row['1.26.0_share'] or None), row['1.26.1'], row['1.26.2'], row['package_total']))
    write_csv('m6_displaced.csv', m6, ['date', '1.26.0', '1.26.0_share', '1.26.1', '1.26.2', 'package_total', 'gap'])

    # ---------------- Cross-check with pypistats.org ----------------
    P('')
    ps = json.loads((rd / 'pypistats_overall.attempt1.raw').read_text())
    wm = {x['date']: x['downloads'] for x in ps['data'] if x['category'] == 'with_mirrors'}
    wo = {x['date']: x['downloads'] for x in ps['data'] if x['category'] == 'without_mirrors'}
    days = [d for d in sorted(totals) if d >= '2026-11-03' and d in wm]
    diffs = [(d, totals[d], wm[d], (totals[d] - wm[d]) / wm[d]) for d in days]
    over = [x for x in diffs if abs(x[3]) > 0.05]
    big = max(diffs, key=lambda x: abs(x[3]))
    P('pypistats.org cross-check ("with mirrors"), 3 November to %s: %d days, %d differ by more than 5%% (rule: '
      'inconclusive if more than a fifth, i.e. more than %.1f); largest %+.2f%% on %s (ClickPy %d, pypistats %d)'
      % (days[-1], len(days), len(over), len(days) / 5, 100 * big[3], big[0], big[1], big[2]))
    P('  17 November: ClickPy %d, pypistats with mirrors %s, without mirrors %s' % (totals[DAY0], wm.get(DAY0),
                                                                                    wo.get(DAY0)))
    allm = [(d, (totals[d] - wm[d]) / wm[d]) for d in sorted(totals) if d in wm]
    P('  described, not a rule: all %d days both hold (%s to %s): %d differ by more than 5%%' % (
        len(allm), allm[0][0], allm[-1][0], sum(1 for _, x in allm if abs(x) > 0.05)))

    # ---------------- Re-read comparison ----------------
    if a.compare:
        P('')
        od = DATA / ('read-' + a.compare)
        oh = check_hashes(od)
        assert all(v is True for v in oh.values()), oh
        old, _ = load(od)
        old_last = max(k[0] for k in old['Q1_daily_totals'])
        P('Re-read comparison against %s (dates to %s, its last day held); its bodies match their logged SHA-256: '
          '%s (%d checked)' % (a.compare, old_last, all(v is True for v in oh.values()), len(oh)))
        rr = []
        for q in cells:
            ks = sorted({k for k in list(cells[q]) + list(old[q]) if k[0] <= old_last})
            ch = [k for k in ks if cells[q].get(k) != old[q].get(k)]
            d0 = [k for k in ks if k[0] == DAY0]
            rr.append({'query': q, 'cells': len(ks), 'differ': len(ch), 'day0_cells': len(d0),
                       'day0_differ': len([k for k in ch if k[0] == DAY0])})
            P('  %s: %d cells compared, %d differ; on 17 November %d cells, %d differ' % (
                q, len(ks), len(ch), len(d0), rr[-1]['day0_differ']))
            for k in ch[:20]:
                P('    %s: earlier %s, later %s' % ('/'.join(k), old[q].get(k), cells[q].get(k)))
        write_csv('reread_comparison.csv', rr, ['query', 'cells', 'differ', 'day0_cells', 'day0_differ'])

    # ---------------- Measure 7 ----------------
    P('')
    P('Measure 7: event-record state (pre-brief read 18 November against closure read 3 December)')
    m7 = {}
    for lab, dd in [('prebrief', 'prebrief-2026-11-18T1319Z'), ('closure', 'closure-2026-12-03T1514Z')]:
        dpath = DATA / dd
        log = {r['name']: r for r in read_csv(dpath / 'fetchlog.csv')}
        e = {'read_utc': {n: r['utc_start'] for n, r in log.items()},
             'status': {n: r['status'] for n, r in log.items()},
             'bytes': {n: r['bytes'] for n, r in log.items()},
             'last_modified': {n: r['last_modified'] for n, r in log.items() if r['last_modified']},
             'body_kept': {n: (r.get('body_kept') or ('derived file' if (dpath / (n + '.derived.json')).exists()
                                                         else ('yes' if r.get('file') else 'no')))
                           for n, r in log.items()}}
        page = (dpath / 'pypi_project_page.raw').read_text('utf-8', 'replace')
        e['pypi_page_is_challenge'] = 'Client Challenge' in page
        ch = e['pypi_page_is_challenge']
        e['pypi_page_lists'] = ('unavailable (challenge)' if ch else
                                {v: ('/project/agent-framework/%s/' % v) in page for v in CASE})
        e['pypi_page_quarantined_badges'] = ('unavailable (challenge)' if ch else
                                             page.count('Release quarantined on Nov 17, 2026'))
        osv = json.loads((dpath / 'osv_query_agent_framework.raw').read_text())
        e['osv'] = [{'id': x['id'], 'published': x.get('published'), 'modified': x.get('modified'),
                     'withdrawn': x.get('withdrawn'),
                     'versions': sorted(sum([af.get('versions', []) for af in x.get('affected', [])], []))}
                    for x in osv.get('vulns', [])]
        ak = (dpath / 'aikido_post.raw').read_text('utf-8', 'replace')
        mm = re.search(r'Last updated:?\s*(?:<[^>]+>\s*)*([A-Z][a-z]+ \d{1,2}, \d{4})', ak)
        e['aikido_last_updated'] = mm.group(1) if mm else None
        akt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', ' ', ak)))
        mm = re.search(r'([A-Z][a-z]+ \d{1,2}, \d{4}) Two malicious agent-framework releases', akt)
        e['aikido_date_before_title'] = mm.group(1) if mm else None
        e['aikido_by_2120_phrase_present'] = 'By 21:20 UTC both versions had been removed' in akt
        # Number of maintainers listed (never their names: brief, measure 7).
        e['pypi_page_maintainers_listed'] = (len(set(re.findall(r'class="sidebar-section__maintainer"\s+href="([^"]+)"',
                                                                page))) if not e['pypi_page_is_challenge']
                                             else 'unavailable (challenge)')
        m7[lab] = e
        P('  %s: PyPI page challenge %s, lists 1.26.1/1.26.2 %s, quarantine labels %s; OSV %s; posts Last-Modified %s; '
          'Aikido "Last updated" %s, date shown before its title %s, "By 21:20 UTC both versions had been removed" present %s; '
          'maintainers listed %s; Socket body kept: %s' % (
              lab, e['pypi_page_is_challenge'], e['pypi_page_lists'], e['pypi_page_quarantined_badges'],
              [(o['id'], o['published'], o['modified'], o['withdrawn'], o['versions']) for o in e['osv']],
              e['last_modified'], e['aikido_last_updated'], e['aikido_date_before_title'],
              e['aikido_by_2120_phrase_present'], e['pypi_page_maintainers_listed'], e['body_kept'].get('socket_post')))
    (OUT / 'm7_event_records.json').write_text(json.dumps(m7, indent=1, sort_keys=True) + '\n')

    text = '\n'.join(L) + '\n'
    (OUT / 'summary.txt').write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
