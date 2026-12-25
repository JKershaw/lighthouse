#!/usr/bin/env python3
"""LH072: every read, from ClickPy's public SQL (user demo), counts only.

  LIGHTHOUSE_PROVIDER=anthropic python3 studies/LH072/scripts/collect.py names    stage 1: are file names filled?
  ... collect.py urllib3    stage 2: PyPI's published split of 18 to 25 August 2026 (refused unless stage 1 passed)
  ... collect.py shares     stage 3: the twenty libraries (refused unless stage 2 passed)
  ... collect.py widen      stage 4: settled libraries the brief's rule adds (refused unless stage 3 is complete)
  ... collect.py amend1     amendment 1: that rule again, until it names nothing new

Stages 1 and 2 never select a version. Every query is logged in data/read_log.csv with its text and the rows
ClickHouse says it read. A failed query is retried once; a file already kept is never read again. Needs the
`packaging` library, so it is run without -I; it is not run from a directory holding downloaded files."""
import csv, datetime, io, json, os, sys, time, urllib.error, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(STUDY))
sys.path[:0] = [HERE, os.path.join(ROOT, 'scripts')]
from packaging.version import Version  # noqa: E402
from lh_fetch import UA, urlopen, save_body  # noqa: E402
import plan  # noqa: E402

DATA = os.path.join(STUDY, 'data')
LOG = os.path.join(DATA, 'read_log.csv')
GATES = os.path.join(DATA, 'gates.json')
URL = 'https://sql-clickhouse.clickhouse.com/?user=demo'
FIELDS = ['read_utc', 'label', 'http_status', 'rows_returned', 'read_rows', 'read_bytes', 'output', 'query']
MAX_QUERIES, MAX_ROWS = 200, 20_000_000_000
KIND = ("multiIf(filename = '', 'empty', endsWith(lower(filename), '.metadata'), 'metadata', "
        "endsWith(lower(filename), '.whl') OR endsWith(lower(filename), '.tar.gz') OR endsWith(lower(filename), '.zip'), "
        "'package', 'other')")
PROBE_DAYS = ['2026-04-15', '2026-05-15', '2026-06-15', '2026-07-15', '2026-08-15']
PUBLISHED = {18: (47268787, 30209003), 19: (45808710, 28933841), 20: (45011207, 28484687), 21: (42467783, 27184526),
             22: (30080582, 19584718), 23: (30344490, 20620989), 24: (44012651, 20228881), 25: (46619401, 0)}


def spent():
    if not os.path.exists(LOG):
        return 0, 0
    with open(LOG, newline='') as f:
        r = list(csv.DictReader(f))
    return len(r), sum(int(x['read_rows'] or 0) for x in r)


def ask(label, sql, out, expect):
    """One aggregate query, kept as data/<out>; `expect` is the rows it should read, checked against the ceiling."""
    path = os.path.join(DATA, out)
    if os.path.exists(path):
        with open(path, newline='') as f:
            return list(csv.DictReader(f))
    sql = ' '.join(sql.split()) + ' FORMAT CSVWithNames'
    for attempt in (1, 2):
        q, r = spent()
        if q >= MAX_QUERIES or r + expect > MAX_ROWS:
            raise SystemExit(f'ceiling: {q} queries, {r} rows read, {expect} more wanted')
        t = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        try:
            try:
                resp = urlopen(urllib.request.Request(URL, data=sql.encode(), headers={'User-Agent': UA}), timeout=120)
            except urllib.error.HTTPError as e:
                resp = e
            with resp:
                body, status, heads = resp.read(), resp.status, resp.headers
        except Exception as e:
            body, status, heads = str(e).encode(), 'error: ' + type(e).__name__, {}
        s = json.loads(heads.get('X-ClickHouse-Summary') or '{}')
        ok = status == 200 and b'DB::Exception' not in body
        rows = list(csv.DictReader(io.StringIO(body.decode()))) if ok else []
        new = not os.path.exists(LOG)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(LOG, 'a', newline='') as f:
            w = csv.DictWriter(f, FIELDS, lineterminator='\n')
            if new:
                w.writeheader()
            w.writerow(dict(read_utc=t, label=label, http_status=status, rows_returned=len(rows),
                            read_rows=s.get('read_rows', ''), read_bytes=s.get('read_bytes', ''), output=out if ok else '', query=sql))
        time.sleep(1)
        if ok:
            if len(rows) >= 10000:
                raise SystemExit(f'{label}: result at the row cap')
            kept, why = save_body(path, body, URL, heads)
            if not kept:
                raise SystemExit(f'{label}: may not be kept: {why}')
            return rows
        print(label, status, body[:300], file=sys.stderr)
        time.sleep(20)
    raise SystemExit(f'{label}: failed twice; stage left incomplete')


def gates(**kw):
    g = json.load(open(GATES)) if os.path.exists(GATES) else {}
    if kw:
        g.update(kw)
        with open(GATES, 'w') as f:
            json.dump(g, f, indent=1, sort_keys=True)
            f.write('\n')
    return g


def names():
    rows = ask('S1 names', f"""SELECT project, date, {KIND} AS kind, count() AS n FROM pypi.pypi
        WHERE project IN ('urllib3', 'six') AND date IN ({q(PROBE_DAYS)}) GROUP BY project, date, kind
        ORDER BY project, date, kind""", 'stage1_names.csv', 700_000_000)
    ok = True
    for p in ('urllib3', 'six'):
        for d in PROBE_DAYS:
            k = {r['kind']: int(r['n']) for r in rows if (r['project'], r['date']) == (p, d)}
            t = sum(k.values())
            good = t > 0 and k.get('empty', 0) <= .01 * t and (p != 'urllib3' or k.get('metadata', 0) > 0)
            ok &= good
            print(p, d, k, 'ok' if good else 'FAILS')
    gates(names=ok)


def urllib3():
    if not gates().get('names'):
        raise SystemExit('stage 1 has not passed')
    rows = ask('S2 urllib3', f"""SELECT date, {KIND} AS kind, count() AS n FROM pypi.pypi WHERE project = 'urllib3'
        AND date BETWEEN '2026-08-18' AND '2026-08-25' GROUP BY date, kind ORDER BY date, kind""", 'stage2_urllib3.csv', 600_000_000)
    ok = True
    for d, (pk, oth) in PUBLISHED.items():
        k = {r['kind']: int(r['n']) for r in rows if r['date'] == f'2026-08-{d}'}
        t = sum(k.values())
        mine, theirs = (t - k.get('package', 0)) / t if t else -1, oth / (pk + oth)
        gap, diff = t / (pk + oth) - 1, mine - theirs
        good = abs(gap) <= (.001 if d >= 21 else .08) and abs(diff) <= (.005 if d >= 21 else .02)
        ok &= good
        print(f'{d} Aug: rows {t} ({gap:+.2%} of PyPI\'s), not package files {mine:.4f} against {theirs:.4f}, {k}', 'ok' if good else 'FAILS')
    gates(urllib3=ok)


def q(xs):
    return ','.join("'%s'" % x for x in xs)


def read_libraries(ps):
    rel, tot = plan.releases(), plan.totals()
    ups = plan.rd('pypi_versions.csv')
    for p in ps:
        lo = min(Version(r['version']) for r in rel[p])
        vs = [(v['version'], v['first_upload_utc'][:10]) for v in ups
              if v['project'] == p and v['is_prerelease'] == 'False' and Version(v['version']) >= lo]
        batch, est, big, n = [], 0, 0, 0
        todo = []
        for d in plan.days_for(p, rel):
            e, b = 3 * (1 + sum(u <= d for _, u in vs)), tot[p, d]
            if batch and (est + e > 7000 or big + b > 250_000_000):
                todo.append((batch, big))
                batch, est, big = [], 0, 0
            batch, est, big = batch + [d], est + e, big + b
        todo.append((batch, big))
        for n, (ds, big) in enumerate(todo, 1):
            ask(f'S3 {p} {n}/{len(todo)}', f"""SELECT date, if(version IN ({q(v for v, _ in vs)}), version, '~other') AS v,
                {KIND} AS kind, count() AS n FROM pypi.pypi WHERE project = '{p}' AND date IN ({q(ds)})
                GROUP BY date, v, kind ORDER BY date, v, kind""", f'counts/{p}_{n}.csv', int(big * 1.3))


def shares():
    if not gates().get('urllib3'):
        raise SystemExit('stage 2 has not passed')
    read_libraries(plan.UNDECIDED + plan.SETTLED)
    gates(shares=True)


def amend1():
    """Amendment 1: the rule applied again until it names nothing unread but boto3."""
    import analyse
    while True:
        add = [p for p in analyse.widening() if p != 'boto3' and p not in analyse.load()]
        print('named again:', add)
        if not add:
            break
        read_libraries(add)
        gates(amendment1=gates().get('amendment1', []) + add)


def widen():
    if not gates().get('shares'):
        raise SystemExit('stage 3 is not complete')
    import analyse
    add = analyse.widening()
    print('added by the rule:', add)
    read_libraries([p for p in add if p != 'boto3'])
    gates(widened=add)


if __name__ == '__main__':
    os.makedirs(DATA, exist_ok=True)
    {'names': names, 'urllib3': urllib3, 'shares': shares, 'widen': widen, 'amend1': amend1}[sys.argv[1]]()
