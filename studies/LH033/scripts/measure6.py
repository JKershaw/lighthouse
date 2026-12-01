#!/usr/bin/env python3
"""LH033 measure 6 (brief amendment 1, post hoc) and measure 4's 1 December monthly point.

Measure 6, as amendment 1 fixes it: for each patch release of PHP 8.2 to 8.5 that php.net dates between
1 October 2025 and 30 September 2026 and that W3Techs's history lists, its share of websites within its minor
at the first and second monthly points after its release date, summarised by branch as median, range and count;
then the emergency releases' share (8.2.35, 8.3.36, 8.4.27, 8.5.12, 21 October 2026) at the same ages, on
1 November and 1 December 2026. A release never listed is missing, not zero; a listed release with a blank cell
at an age is missing at that age.

Inputs (all retained, offline, standard library only):
  release dates: php.net's release JSON, collector part phpnet, at baseline (read-2026-10-25T0857Z) and at the
    last read (read-2026-11-21T1414Z); the dates used are the last read's, and the two are compared.
  monthly points: every retained W3Techs history_details derived file (reads of 25 October to 1 December 2026).
    For each minor, version and monthly column ("1 Mon YYYY"; the page's current-day column is skipped) the value
    is taken from the earliest read holding a non-blank cell, as the brief does for Censys days; every
    disagreement between reads is listed.
Decisions made here (stated in the record):
  - "Patch release" excludes 8.5.0, the minor's first release (its share within its own minor is not comparable);
    it is reported separately, not in any summary.
  - "less than 0.1%" cells count as 0.0, as in measure 4.
  - "After its release date" is strictly after: the first column whose date is later than the release date.
Usage: python3 -I studies/LH033/scripts/measure6.py   (writes studies/LH033/analysis/measure6.json and prints a text report)
"""
import datetime as dt
import glob, gzip, json, os, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.normpath(os.path.join(HERE, '..'))
DATA = os.path.join(STUDY, 'data')
OUT = os.path.join(STUDY, 'analysis')
MINORS = ('8.2', '8.3', '8.4', '8.5')
EMERGENCY = {'8.2': '8.2.35', '8.3': '8.3.36', '8.4': '8.4.27', '8.5': '8.5.12'}
FIXED_PATCH = {'8.2': 35, '8.3': 36, '8.4': 27, '8.5': 12}
WINDOW = (dt.date(2025, 10, 1), dt.date(2026, 9, 30))
PHPNET = {'baseline': 'read-2026-10-25T0857Z', 'last': 'read-2026-11-21T1414Z'}


def pdate(s):
    return dt.datetime.strptime(s.strip(), '%d %b %Y').date()


def phpnet(read, minor):
    with gzip.open(os.path.join(DATA, read, f'phpnet-releases-{minor}.raw.gz')) as f:
        d = json.load(f)
    return {v: pdate(x['date']) for v, x in d.items()}


def pct(cell):
    cell = cell.strip()
    if not cell:
        return None
    if cell.startswith('<') or cell.lower().startswith('less'):
        return 0.0
    return float(cell.rstrip('%'))


def monthly_points():
    """{minor: {version: {date: (value, read)}}}, earliest read holding a non-blank cell; plus disagreements."""
    pts, disagree, reads_used = {}, [], {}
    for p in sorted(glob.glob(os.path.join(DATA, 'read-*', 'w3techs-history_details-8.*.derived.json'))):
        read = os.path.basename(os.path.dirname(p))
        minor = p.rsplit('-', 1)[1].replace('.derived.json', '')
        h = json.load(open(p))['extracted']['history']
        reads_used.setdefault(minor, []).append({'read': read, 'columns': [h['columns'][0], h['columns'][-1]],
                                                 'rows': len(h['rows'])})
        for label, vals in h['rows']:
            v = label.split()[-1]
            for col, cell in vals.items():
                if not col.startswith('1 '):
                    continue  # the page's current-day column, not a monthly point
                x = pct(cell)
                if x is None:
                    continue
                d = pdate(col)
                cur = pts.setdefault(minor, {}).setdefault(v, {})
                if d in cur:
                    if cur[d][0] != x:
                        disagree.append({'minor': minor, 'version': v, 'month': str(d),
                                         'first': list(cur[d]), 'later': [x, read]})
                else:
                    cur[d] = (x, read)
    return pts, disagree, reads_used


def columns_seen():
    cols = set()
    for p in glob.glob(os.path.join(DATA, 'read-*', 'w3techs-history_details-8.*.derived.json')):
        for c in json.load(open(p))['extracted']['history']['columns']:
            if c.startswith('1 '):
                cols.add(pdate(c))
    return sorted(cols)


def summary(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return {'n': 0, 'median': None, 'min': None, 'max': None}
    return {'n': len(xs), 'median': round(statistics.median(xs), 2), 'min': min(xs), 'max': max(xs)}


def main():
    out = {'note': 'LH033 measure 6 (amendment 1, post hoc; one comparison: ordinary releases against the '
                   'emergency release at the same ages, in monthly points). Written by scripts/measure6.py.'}
    # Release dates, and agreement between the two php.net reads
    dates, agree = {}, {}
    for m in MINORS:
        b, l = phpnet(PHPNET['baseline'], m), phpnet(PHPNET['last'], m)
        common = set(b) & set(l)
        agree[m] = {'versions_in_both': len(common), 'date_differs': sorted(v for v in common if b[v] != l[v]),
                    'only_in_last': sorted(set(l) - set(b)), 'only_in_baseline': sorted(set(b) - set(l))}
        dates[m] = l
    out['phpnet_agreement'] = agree
    cols = columns_seen()
    out['monthly_columns_seen'] = [str(c) for c in cols]
    pts, disagree, reads_used = monthly_points()
    out['w3techs_reads'] = reads_used
    out['w3techs_disagreements_between_reads'] = disagree

    def ages(minor, v, rel):
        after = [c for c in cols if c > rel]
        res = []
        for k in (0, 1):
            if k >= len(after):
                res.append({'month': None, 'days_after_release': None, 'share_pct': None, 'status': 'not yet published'})
                continue
            c = after[k]
            cell = pts.get(minor, {}).get(v, {}).get(c)
            res.append({'month': str(c), 'days_after_release': (c - rel).days,
                        'share_pct': cell[0] if cell else None,
                        'from_read': cell[1] if cell else None,
                        'status': 'listed' if cell else ('blank' if v in pts.get(minor, {}) else 'never listed')})
        return res

    per_release, by_branch, excluded = {}, {}, []
    for m in MINORS:
        rows = []
        for v, rel in sorted(dates[m].items(), key=lambda kv: kv[1]):
            if not (WINDOW[0] <= rel <= WINDOW[1]):
                continue
            if v.endswith('.0'):
                excluded.append({'version': v, 'date': str(rel), 'why': "the minor's first release, not a patch release",
                                 'ages': ages(m, v, rel)})
                continue
            a = ages(m, v, rel)
            rows.append({'version': v, 'date': str(rel), 'listed_ever': v in pts.get(m, {}), 'age1': a[0], 'age2': a[1]})
        per_release[m] = rows
        by_branch[m] = {
            'releases_in_window': len(rows),
            'never_listed': [r['version'] for r in rows if not r['listed_ever']],
            'age1': summary([r['age1']['share_pct'] for r in rows]),
            'age2': summary([r['age2']['share_pct'] for r in rows]),
            'age1_missing': [r['version'] for r in rows if r['age1']['share_pct'] is None],
            'age2_missing': [r['version'] for r in rows if r['age2']['share_pct'] is None],
            'age1_days_after_release_range': [min(r['age1']['days_after_release'] for r in rows),
                                              max(r['age1']['days_after_release'] for r in rows)] if rows else None,
        }
    out['per_release'] = per_release
    out['excluded'] = excluded
    out['by_branch'] = by_branch
    # The emergency releases at the same ages
    emer = {}
    for m, v in EMERGENCY.items():
        a = ages(m, v, dates[m][v])
        s = by_branch[m]
        emer[m] = {'version': v, 'date': str(dates[m][v]), 'age1': a[0], 'age2': a[1],
                   'age1_rank_among_ordinary': None, 'age2_rank_among_ordinary': None}
        for k in ('age1', 'age2'):
            xs = [r[k]['share_pct'] for r in per_release[m] if r[k]['share_pct'] is not None]
            e = a[0 if k == 'age1' else 1]['share_pct']
            if e is not None and xs:
                emer[m][k + '_ordinary_above'] = sum(x > e for x in xs)
                emer[m][k + '_ordinary_equal'] = sum(x == e for x in xs)
                emer[m][k + '_ordinary_n'] = len(xs)
        del emer[m]['age1_rank_among_ordinary'], emer[m]['age2_rank_among_ordinary']
    out['emergency'] = emer
    # Measure 4's 1 December monthly point: share at or above the fix within the minor
    m4 = {}
    for m in MINORS:
        listed = {}
        for v, cells in pts.get(m, {}).items():
            parts = v.split('.')
            if v.startswith(m + '.') and parts[2].isdigit() and int(parts[2]) >= FIXED_PATCH[m]:
                c = cells.get(dt.date(2026, 12, 1))
                if c:
                    listed[v] = c[0]
        m4[m] = {'listed_at_or_above_fixed': listed, 'sum_pct': round(sum(listed.values()), 1) if listed else None}
    out['m4_monthly_1_dec_2026'] = m4

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'measure6.json'), 'w') as f:
        f.write(json.dumps(out, indent=1, ensure_ascii=False) + '\n')

    # Text report
    print('LH033 measure 6 (amendment 1, post hoc). Release dates: php.net JSON, read', PHPNET['last'])
    for m in MINORS:
        a = agree[m]
        print(f"  php.net {m}: {a['versions_in_both']} versions in both reads, dates differing: {a['date_differs'] or 'none'};"
              f" only in last read: {a['only_in_last'] or 'none'}; only in baseline: {a['only_in_baseline'] or 'none'}")
    print('W3Techs monthly columns seen across reads:', ', '.join(out['monthly_columns_seen']))
    print('Disagreements between reads on a monthly cell:', len(disagree))
    for d in disagree:
        print('  ', d)
    for m in MINORS:
        print(f'\n{m}: release, php.net date, age 1 (month, days after, share), age 2 (month, days after, share)')
        for r in per_release[m]:
            f = lambda a: f"{a['month']} +{a['days_after_release']}d {a['share_pct'] if a['share_pct'] is not None else a['status']}"
            print(f"  {r['version']:8} {r['date']}  age1 {f(r['age1'])}  age2 {f(r['age2'])}")
        s = by_branch[m]
        print(f"  summary age 1: {s['age1']}  missing: {s['age1_missing']}")
        print(f"  summary age 2: {s['age2']}  missing: {s['age2_missing']}")
        e = emer[m]
        print(f"  emergency {e['version']} ({e['date']}): age 1 {e['age1']['month']} +{e['age1']['days_after_release']}d "
              f"{e['age1']['share_pct']}; age 2 {e['age2']['month']} +{e['age2']['days_after_release']}d {e['age2']['share_pct']}")
        for k in ('age1', 'age2'):
            if k + '_ordinary_n' in e:
                print(f"    {k}: ordinary releases above the emergency's share: {e[k + '_ordinary_above']} of {e[k + '_ordinary_n']}"
                      f" (equal: {e[k + '_ordinary_equal']})")
        print(f"  measure 4, 1 December 2026, at or above the fix: {m4[m]}")
    for x in excluded:
        print('\nExcluded:', x['version'], x['date'], x['why'], [(a['month'], a['share_pct']) for a in x['ages']])


if __name__ == '__main__':
    main()
