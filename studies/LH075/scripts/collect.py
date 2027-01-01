#!/usr/bin/env python3
"""LH075: every read after the brief was fixed, from ClickPy's public SQL (user demo). Counts and dates only.

  LIGHTHOUSE_PROVIDER=anthropic python3 studies/LH075/scripts/collect.py frame      1: the September 2026 ranking
  ... collect.py names      2: are package files all the log holds? (stops the study if not)
  ... collect.py dates      3: first logged day of every version of the libraries read
  ... collect.py check      4: those days against pypi.projects (stops the study if they disagree)
  ... collect.py counts     5: requests by day and version, for libraries with a qualifying release

Each stage is refused until the one before has passed, except that stage 4 failed and stage 5 needs amendment 2's
`dates_accepted` in gates.json instead (`check` stays false). Needs `packaging`, so it is run without -I."""
import json, os, sys
from collections import defaultdict
import common as c
import frame as f

GATES = os.path.join(c.DATA, 'gates.json')
CAP = 9999
KIND = ("multiIf(filename = '', 'empty', endsWith(lower(filename), '.whl') OR endsWith(lower(filename), '.tar.gz') "
        "OR endsWith(lower(filename), '.zip'), 'package', 'other')")
NAME_DAYS = ['2026-09-15', '2026-09-29', '2026-10-15', '2026-10-29', '2026-11-12', '2026-11-26']


def gates(**kw):
    g = json.load(open(GATES)) if os.path.exists(GATES) else {}
    if kw:
        g.update(kw)
        with open(GATES, 'w') as fh:
            json.dump(g, fh, indent=1, sort_keys=True)
            fh.write('\n')
    return g


def need(stage):
    if not gates().get(stage):
        raise SystemExit(f'stage "{stage}" has not passed')


def split(label, items, sql, out):
    """Ask for a batch; a result that reaches the row limit is set aside and the batch halved, or, for one library,
    read in pages (amendment 1). The queries are ordered, so pages don't overlap."""
    capped = os.path.join(c.DATA, f'{out}.capped')
    if not os.path.exists(capped):
        rows = c.ask(label, sql(items) + f' LIMIT {CAP}', f'{out}.csv')
        if len(rows) < CAP:
            return rows
        os.replace(os.path.join(c.DATA, f'{out}.csv'), capped)
    if len(items) == 1:
        rows = []
        for n in range(10):
            page = c.ask(f'{label} page {n + 1}', sql(items) + f' LIMIT {CAP} OFFSET {n * CAP}', f'{out}_p{n + 1}.csv')
            rows += page
            if len(page) < CAP:
                return rows
        raise SystemExit(f'{label}: more than ten pages')
    h = len(items) // 2
    return split(label + 'a', items[:h], sql, out + 'a') + split(label + 'b', items[h:], sql, out + 'b')


def batches(xs, n):
    return [xs[i:i + n] for i in range(0, len(xs), n)]


def frame():
    c.ask('R1 September ranking', """SELECT project, sum(count) AS n FROM pypi.pypi_downloads_per_month
        WHERE month = '2026-09-01' GROUP BY project ORDER BY n DESC, project LIMIT 5100""", 'frame/ranking_2026_09.csv')
    b = f.bands()
    print({k: len(v) for k, v in b.items()}, 'apart:', sum(f.apart(p) for v in b.values() for p in v))
    gates(frame=True)


def names():
    need('frame')
    b = f.bands()
    ps = ['urllib3', 'six'] + [next(p for p in b[x] if not f.apart(p)) for x in 'AB']
    rows = [r for i, p in enumerate(ps, 1) for r in c.ask(f'N{i} names', f"""SELECT project, date, {KIND} AS kind, count() AS n
        FROM pypi.pypi WHERE project = {c.q([p])} AND date IN ({c.q(NAME_DAYS)}) GROUP BY project, date, kind
        ORDER BY date, kind""", f'names/{i}.csv')]
    ok = True
    for p in ps:
        for d in NAME_DAYS:
            k = {r['kind']: int(r['n']) for r in rows if (r['project'], r['date']) == (p, d)}
            if not k:
                raise SystemExit(f'{p} {d}: no rows, so unknown; stage left incomplete')
            good = k.get('package', 0) >= .99 * sum(k.values())
            ok &= good
            print(p, d, 'ok' if good else 'FAILS', '' if good else k)
    gates(names=ok)


def dates():
    need('names')
    for b, ps in f.bands().items():
        for i, xs in enumerate(batches([p for p in ps if not f.apart(p)], 25), 1):
            split(f'D {b}{i}', xs, lambda ys: f"""SELECT project, version, min(date) AS first_day
                FROM pypi.pypi_downloads_per_day_by_version WHERE project IN ({c.q(ys)}) AND date <= '{f.READ_TO}' AND count > 0
                GROUP BY project, version ORDER BY project, version""", f'dates/{b}{i:02d}')
    gates(dates=True)


def first_days():
    out = defaultdict(list)
    d = os.path.join(c.DATA, 'dates')
    for x in sorted(os.listdir(d)):
        if x.endswith('.csv'):
            for r in c.rd('dates/' + x):
                out[r['project']].append((r['version'], r['first_day']))
    return out


def check():
    """Libraries pypi.projects holds up to the eve of the window, both ways round."""
    need('dates')
    fd = first_days()
    newest = {}
    for p, vs in fd.items():
        old = [f.ver(v) for v, d in vs if d < f.FIRST and f.ver(v)]
        if old:
            newest[p] = max(old)
    have = defaultdict(list)
    for i, xs in enumerate(batches(sorted(newest), 200), 1):
        for r in split(f'P {i}', xs, lambda ys: f"""SELECT {c.NORM} AS project, version, toDate(min(upload_time)) AS first_day
                FROM pypi.projects WHERE {c.NORM} IN ({c.q(map(c.norm, ys))}) GROUP BY project, version
                HAVING first_day >= '2026-04-01' AND first_day <= '{f.LAST}' ORDER BY project, version""", f'check/{i:02d}'):
            have[r['project']].append((r['version'], r['first_day']))
    held = {c.norm(p) for p, v in newest.items() if any(f.ver(x) == v for x, _ in have[c.norm(p)])}
    ok, fig = True, {}
    for b, ps in list(f.bands().items()) + [('all', [p for v in f.bands().values() for p in v])]:
        ps = [p for p in ps if c.norm(p) in held]
        log = {(p, f.ver(r['version'])): r['day0'] for p in ps for r in f.releases(fd[p])}
        table = {(p, f.ver(r['version'])): r['day0'] for p in ps for r in f.releases(have[c.norm(p)])}
        same, back = sum(table.get(k) == d for k, d in log.items()), sum(k in log for k in table)
        late = sum(k in table and d > table[k] for k, d in log.items())
        good = len(ps) >= 30 and same >= .95 * len(log) and back >= .95 * len(table)
        if b != 'T':
            ok &= good
        fig[b] = dict(libraries_held=len(ps), log_releases=len(log), same_day=same, log_later=late, table_releases=len(table), also_in_log=back)
        print(b, fig[b], 'ok' if good else 'below the threshold')
    gates(check=ok and fig['all']['libraries_held'] >= 100, check_figures=fig)


def counts():
    need('dates_accepted')        # amendment 2, point 7; stage 4 itself stays recorded as failed
    fd = first_days()
    for b, ps in f.bands().items():
        todo = []
        for p in ps:
            rel = f.releases(fd.get(p, []))
            if rel:
                lo = min(f.ver(r['replaced']) for r in rel)
                todo.append((p, sorted(v for v, d in fd[p] if f.ver(v) and f.ver(v) >= lo)))
        for i, xs in enumerate(batches(todo, 8), 1):
            split(f'C {b}{i}', xs, lambda ys: f"""SELECT date, project, multiIf({', '.join(f"project = '{p}' AND version IN ({c.q(vs)}), version" for p, vs in ys)},
                '~other') AS v, sum(count) AS n FROM pypi.pypi_downloads_per_day_by_version WHERE project IN ({c.q(p for p, _ in ys)})
                AND date BETWEEN '{f.READ_FROM}' AND '{f.READ_TO}' GROUP BY date, project, v ORDER BY project, date, v""", f'counts/{b}{i:02d}')
    gates(counts=True)


if __name__ == '__main__':
    {'frame': frame, 'names': names, 'dates': dates, 'check': check, 'counts': counts}[sys.argv[1]]()
    print('queries, rows read:', c.spent())
