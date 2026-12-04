#!/usr/bin/env python3
"""LH067 analysis: the 19 November 2026 PHP releases at W3Techs's 1 January 2027 point, against the rule fixed in
studies/LH067/brief.md. Offline, standard library only; reuses LH033's measure6.py (pdate, pct, phpnet) and its
retained output analysis/measure6.json for the ordinary releases.

Usage:
  python3 -I studies/LH067/scripts/analyse.py              # writes studies/LH067/analysis/result.json and prints a report
  python3 -I studies/LH067/scripts/analyse.py --selftest   # synthetic cells only; reads no LH067 read; writes nothing
"""
import datetime as dt, glob, gzip, json, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.normpath(os.path.join(HERE, '..'))
ROOT = os.path.normpath(os.path.join(STUDY, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'studies', 'LH033', 'scripts'))
import measure6 as m6  # noqa: E402

MINORS = m6.MINORS
TARGET = {'8.2': '8.2.36', '8.3': '8.3.37', '8.4': '8.4.28', '8.5': '8.5.13'}
EMERGENCY = m6.EMERGENCY
TARGET_DATE = dt.date(2026, 11, 19)
POINT = dt.date(2027, 1, 1)
DEC = dt.date(2026, 12, 1)
# Fixed in the brief from LH033's analysis/measure6.json (version 1.3/1.4); asserted against it at run time.
ORDINARY_AGE2 = {'8.2': (8.9, 30.1, 5), '8.3': (10.6, 40.2, 7), '8.4': (17.4, 38.9, 9), '8.5': (22.3, 45.9, 10)}
EMERGENCY_DEC = {'8.2': 48.2, '8.3': 50.3, '8.4': 52.3, '8.5': 54.4}
TARGET_DEC = {'8.2': 28.6, '8.3': 29.0, '8.4': 30.1, '8.5': 34.8}
# Successor-matched ordinary sets (brief, "Sensitivity"): ordinary releases whose next release in the minor by
# php.net date came before their own second point, and those whose did not.
SUCC_SETS = {'8.2': {True: (15.2, 25.1, 2), False: (8.9, 30.1, 3)},
             '8.3': {True: (10.6, 32.5, 4), False: (12.4, 40.2, 3)},
             '8.4': {True: (17.4, 38.9, 9), False: None},
             '8.5': {True: (22.3, 45.9, 10), False: None}}
# R-0198's "at or above" ranges at age 2 (studies/LH033/review/R-0198/at_or_above_age2.txt), description only.
ORDINARY_AT_OR_ABOVE_AGE2 = {'8.2': (8.9, 35.2), '8.3': (12.4, 40.2), '8.4': (17.6, 54.5), '8.5': (22.7, 62.2)}


def patch(v):
    p = v.split('.')
    return int(p[2]) if len(p) == 3 and p[2].isdigit() else None


def classify(x, lo, hi):
    if x is None:
        return 'missing'
    return 'above' if x > hi else ('below' if x < lo else 'inside')


def reading(classes):
    above = sum(c == 'above' for c in classes)
    not_above = sum(c in ('inside', 'below') for c in classes)
    if above >= 3:
        return 'consistent with a lift to recent releases (three or four of four above)'
    if not_above >= 3:
        return "the emergency release's lead stands better (three or four of four inside or below)"
    return 'inconclusive'


def check_fixed_against_lh033():
    d = json.load(open(os.path.join(ROOT, 'studies', 'LH033', 'analysis', 'measure6.json')))
    dates = {m: m6.phpnet(m6.PHPNET['last'], m) for m in MINORS}
    for m in MINORS:
        s = d['by_branch'][m]['age2']
        assert (s['min'], s['max'], s['n']) == ORDINARY_AGE2[m], (m, s)
        assert d['emergency'][m]['age2']['share_pct'] == EMERGENCY_DEC[m]
        sets = {True: [], False: []}
        order = sorted(dates[m].items(), key=lambda kv: kv[1])
        for r in d['per_release'][m]:
            x = r['age2']['share_pct']
            if x is None:
                continue
            rel = dt.date.fromisoformat(r['date'])
            nxt = [dd for v, dd in order if dd > rel]
            has = bool(nxt) and nxt[0] < dt.date.fromisoformat(r['age2']['month'])
            sets[has].append(x)
        for k in (True, False):
            got = (min(sets[k]), max(sets[k]), len(sets[k])) if sets[k] else None
            assert got == SUCC_SETS[m][k], (m, k, got)


def cells(read_dir):
    """{minor: {version: {date: share}}} from one LH067 read's derived history files; None where the page failed."""
    out = {}
    for m in MINORS:
        p = os.path.join(read_dir, f'w3techs-history_details-{m}.derived.json')
        if not os.path.exists(p):
            out[m] = None; continue
        h = json.load(open(p)).get('extracted', {}).get('history')
        if not h:
            out[m] = None; continue
        t = {}
        for label, vals in h['rows']:
            v = label.split()[-1]
            for col, cell in vals.items():
                if col.startswith('1 '):
                    x = m6.pct(cell)
                    if x is not None:
                        t.setdefault(v, {})[m6.pdate(col)] = x
        out[m] = t
    return out


def release_dates(read_dir):
    out = {}
    for m in MINORS:
        raw = os.path.join(read_dir, f'phpnet-releases-{m}.raw.gz')
        der = os.path.join(read_dir, f'phpnet-releases-{m}.derived.json')
        if os.path.exists(raw):
            with gzip.open(raw) as f:
                out[m] = {v: m6.pdate(x['date']) for v, x in json.load(f).items()}
        elif os.path.exists(der):
            rd = json.load(open(der)).get('extracted', {}).get('release_dates') or {}
            out[m] = {v: m6.pdate(x) for v, x in rd.items() if x}
        else:
            out[m] = None
    return out


def analyse(reads):
    """reads: {'early': dir or None, 'late': dir or None}. Primary = late; early if late is missing (labelled)."""
    c = {k: (cells(v) if v else None) for k, v in reads.items()}
    primary = 'late' if reads.get('late') else ('early' if reads.get('early') else None)
    dates_from = reads.get('late') or reads.get('early')
    dates = release_dates(dates_from) if dates_from else {m: None for m in MINORS}
    res = {'primary_read': primary, 'reads': {k: (os.path.relpath(v, ROOT) if v else None) for k, v in reads.items()},
           'per_minor': {}}
    classes, classes_s = [], []
    for m in MINORS:
        t = TARGET[m]
        own = {}
        for k in ('early', 'late'):
            cm = c.get(k)
            own[k] = None if not cm or cm.get(m) is None else cm[m].get(t, {}).get(POINT)
        x = own[primary] if primary else None
        lo, hi, n = ORDINARY_AGE2[m]
        cls = classify(x, lo, hi)
        classes.append(cls)
        # successor sensitivity
        succ = None
        if dates.get(m):
            later = sorted(dd for v, dd in dates[m].items() if dd > TARGET_DATE)
            succ = bool(later) and later[0] < POINT
        sset = SUCC_SETS[m].get(succ) if succ is not None else None
        cls_s = classify(x, sset[0], sset[1]) if sset else ('no comparator' if succ is not None else 'missing')
        classes_s.append(cls_s)
        # descriptions beside
        pc = c.get(primary, {}) if primary else {}
        tab = pc.get(m) if pc else None
        at_or_above = None
        if tab:
            vals = [cl[POINT] for v, cl in tab.items() if v.startswith(m + '.') and patch(v) is not None
                    and patch(v) >= patch(t) and POINT in cl]
            at_or_above = round(sum(vals), 1) if vals else None
        dec_now = {}
        for k in ('early', 'late'):
            cm = c.get(k)
            if cm and cm.get(m) is not None:
                dec_now[k] = {t: cm[m].get(t, {}).get(DEC), EMERGENCY[m]: cm[m].get(EMERGENCY[m], {}).get(DEC)}
        res['per_minor'][m] = {
            'release': t, 'own_share_1_jan_2027': own, 'primary_value': x,
            'ordinary_age2_range': [lo, hi], 'ordinary_n': n, 'class': cls,
            'successor_before_1_jan': succ, 'successor_matched_range': list(sset[:2]) if sset else None,
            'successor_matched_n': sset[2] if sset else 0, 'class_successor_matched': cls_s,
            'emergency_own_share_1_dec_2026': EMERGENCY_DEC[m],
            'at_or_above_1_jan_2027': at_or_above, 'ordinary_at_or_above_age2_range': list(ORDINARY_AT_OR_ABOVE_AGE2[m]),
            '1_dec_2026_cells_as_read_in_january': dec_now,
            '1_dec_2026_cells_as_read_1_dec': {t: TARGET_DEC[m], EMERGENCY[m]: EMERGENCY_DEC[m]},
        }
    res['reading'] = reading(classes)
    res['reading_successor_matched'] = reading(classes_s)
    res['classes'] = classes
    res['classes_successor_matched'] = classes_s
    return res


def find_reads():
    d = os.path.join(STUDY, 'data')
    got = {'early': None, 'late': None}
    for k in got:
        hs = sorted(glob.glob(os.path.join(d, f'read-*-{k}')))
        got[k] = hs[0] if hs else None
    return got


def selftest():
    def mk(dirp, shares, succ):
        os.makedirs(dirp)
        for i, m in enumerate(MINORS):
            rows = [[f'version {TARGET[m]}', {'1 Dec 2026': '30.0%', '1 Jan 2027': shares[i]}],
                    [f'version {EMERGENCY[m]}', {'1 Dec 2026': '48.0%', '1 Jan 2027': '20.0%'}]]
            json.dump({'extracted': {'history': {'columns': ['1 Dec 2026', '1 Jan 2027'], 'rows': rows}}},
                      open(os.path.join(dirp, f'w3techs-history_details-{m}.derived.json'), 'w'))
            rd = {TARGET[m]: '19 Nov 2026'}
            if succ:
                v = m + '.' + str(patch(TARGET[m]) + 1)
                rd[v] = '17 Dec 2026'
            json.dump({'extracted': {'release_dates': rd}},
                      open(os.path.join(dirp, f'phpnet-releases-{m}.derived.json'), 'w'))
    with tempfile.TemporaryDirectory() as tmp:
        a = os.path.join(tmp, 'read-a-late'); mk(a, ['31.0%', '41.0%', '39.0%', '46.0%'], True)
        r = analyse({'early': None, 'late': a})
        assert r['classes'] == ['above'] * 4 and r['reading'].startswith('consistent'), r['classes']
        b = os.path.join(tmp, 'read-b-late'); mk(b, ['30.1%', '10.0%', '', '<0.1%'], False)
        r = analyse({'early': None, 'late': b})
        assert r['classes'] == ['inside', 'below', 'missing', 'below'], r['classes']
        assert r['reading'].startswith("the emergency"), r['reading']
        assert r['classes_successor_matched'] == ['inside', 'below', 'no comparator', 'no comparator'], r['classes_successor_matched']
        assert r['reading_successor_matched'] == 'inconclusive'
        c = os.path.join(tmp, 'read-c-early'); mk(c, ['35%', '45%', '20%', '20%'], True)
        r = analyse({'early': c, 'late': None})
        assert r['primary_read'] == 'early' and r['reading'] == 'inconclusive'
    check_fixed_against_lh033()
    print('selftest passed: rule, missing cells, successor sets and the fixed figures agree with LH033 measure6.json')


def main():
    if '--selftest' in sys.argv:
        selftest(); return
    check_fixed_against_lh033()
    reads = find_reads()
    res = analyse(reads)
    os.makedirs(os.path.join(STUDY, 'analysis'), exist_ok=True)
    with open(os.path.join(STUDY, 'analysis', 'result.json'), 'w') as f:
        f.write(json.dumps(res, indent=1, default=str) + '\n')
    print(json.dumps(res, indent=1, default=str))


if __name__ == '__main__':
    main()
