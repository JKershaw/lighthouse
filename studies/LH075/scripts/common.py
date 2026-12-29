"""LH075: one logged, gated way to ask ClickPy's public SQL (user demo). Aggregates and release metadata only."""
import csv, datetime, io, json, os, sys, time, urllib.error, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(STUDY))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from lh_fetch import UA, urlopen, save_body  # noqa: E402

DATA = os.path.join(STUDY, 'data')
LOG = os.path.join(DATA, 'read_log.csv')
URL = 'https://sql-clickhouse.clickhouse.com/?user=demo'
FIELDS = ['read_utc', 'label', 'http_status', 'rows_returned', 'read_rows', 'read_bytes', 'output', 'query']
MAX_QUERIES, MAX_ROWS = 400, 20_000_000_000
NORM = "lower(replaceRegexpAll(name, '[-_.]+', '-'))"


def norm(s):
    import re
    return re.sub(r'[-_.]+', '-', s).lower()


def q(xs):
    xs = list(xs)
    if any("'" in x or '\\' in x for x in xs):
        raise SystemExit('unsafe name in a query')
    return ','.join("'%s'" % x for x in xs)


def rd(path):
    with open(os.path.join(DATA, path), newline='') as f:
        return list(csv.DictReader(f))


def spent():
    if not os.path.exists(LOG):
        return 0, 0
    r = rd('read_log.csv')
    return len(r), sum(int(x['read_rows'] or 0) for x in r)


def ask(label, sql, out):
    """One query, kept as data/<out> and never repeated once kept. A failure is retried once, then stops the run."""
    path = os.path.join(DATA, out)
    if os.path.exists(path):
        return rd(out)
    sql = ' '.join(sql.split()) + " SETTINGS read_overflow_mode = 'throw' FORMAT CSVWithNames"
    for attempt in (1, 2):
        n, r = spent()
        if n >= MAX_QUERIES or r >= MAX_ROWS:
            raise SystemExit(f'ceiling: {n} queries, {r} rows read')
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
        if len(rows) >= 10000:
            ok = False
        new = not os.path.exists(LOG)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(LOG, 'a', newline='') as f:
            w = csv.DictWriter(f, FIELDS, lineterminator='\n')
            if new:
                w.writeheader()
            w.writerow(dict(read_utc=t, label=label, http_status=status, rows_returned=len(rows), read_rows=s.get('read_rows', ''),
                            read_bytes=s.get('read_bytes', ''), output=out if ok else '', query=sql))
        time.sleep(1)
        if ok:
            kept, why = save_body(path, body, URL, heads)
            if not kept:
                raise SystemExit(f'{label}: may not be kept: {why}')
            return rows
        print(label, status, body[:300], file=sys.stderr)
        if len(rows) >= 10000:
            raise SystemExit(f'{label}: result at the row cap')
        time.sleep(20)
    raise SystemExit(f'{label}: failed twice')
