#!/usr/bin/env python3
"""LH066's fixed count, run once after 16 December 2026 (brief.md, "Counts" and "The first public notice").

  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH066/scripts/count.py
        the one outcome count (refused before 17 December 2026 or unless brief.md, count.py and names.py
        are committed and unchanged)
  ... count.py --selftest --out <dir>
        the same OSV query and ClickPy queries for one benign package (requests), with a seven-day window;
        Island's page is not read and none of the eight is named

Steps, in this order:
1. Island's page once (strict robots mode), names verified against the committed hashes by names.py; any
   failure stops the count with no other request (exit 2).
2. The bounded search for each package's first public notice (brief): one POST per package to OSV's
   query API (api.osv.dev/v1/query, ecosystem PyPI). From each answer it keeps only the number of records,
   the earliest `published` time and that record's id prefix (the part before the first hyphen, such as
   MAL or GHSA). No id, summary, details, reference or indicator is kept or printed.
3. ClickPy's public SQL (user demo): Q1 the last day the daily table holds; Q2 daily fetches by project for
   the eight, 1 September to 16 December 2026, versions summed (the daily table has no version column).
   The SQL that names the packages is logged with labels in place of names.

Written to data/count-<UTC label>/: notices.json, counts.json (label, date, count) and count_log.json (time,
status, bytes and SHA-256 of each answer, robots decision). It never prints or writes a name, an OSV id or a
body, and never fetches pypi.org, files.pythonhosted.org or any package file.
"""
import argparse
import csv
import datetime
import hashlib
import io
import json
import os
import ssl
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(STUDY))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, HERE)
from lh_fetch import UA, urlopen  # noqa: E402
import names as N  # noqa: E402
from collect import HASHES, read_names, committed as _committed_collect  # noqa: E402,F401

CA = "/root/.ccr/ca-bundle.crt"
CTX = ssl.create_default_context(cafile=CA) if os.path.exists(CA) else ssl.create_default_context()
CH = "https://sql-clickhouse.clickhouse.com/?user=demo&default_format=CSVWithNames"
OSV = "https://api.osv.dev/v1/query"
START, END = "2026-09-01", "2026-12-16"
NOT_BEFORE = "2026-12-17"
MAX_CLICKPY = 20   # gate condition 5; this script makes 2
MAX_OSV = 8
MAX_READ = 32 * 1024 * 1024


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def post(url, data, ctype):
    """One gated POST (strict mode, through lh_fetch.urlopen). Returns (status, body in memory, log entry)."""
    t0 = now()
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, "Content-Type": ctype})
    try:
        try:
            resp = urlopen(req, timeout=120, context=CTX)
        except urllib.error.HTTPError as e:
            resp = e
        with resp:
            body = resp.read(MAX_READ + 1)
            st = resp.status if hasattr(resp, "status") else resp.code
    except Exception as e:
        return None, None, {"utc": t0, "status": "error: " + type(e).__name__, "bytes": 0, "sha256": ""}
    return st, body, {"utc": t0, "status": st, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}


def osv_notice(name, log, lab):
    st, body, e = post(OSV, json.dumps({"package": {"name": name, "ecosystem": "PyPI"}}).encode(), "application/json")
    e.update(step="osv", label=lab)
    log.append(e)
    out = {"label": lab, "osv_status": st, "records": None, "earliest_published": None, "earliest_id_prefix": None}
    if st == 200 and body:
        try:
            vulns = json.loads(body.decode("utf-8")).get("vulns", []) or []
        except Exception:
            vulns = None
        if vulns is not None:
            dated = sorted((v.get("published") or "", (v.get("id") or "").split("-")[0]) for v in vulns if isinstance(v, dict))
            dated = [d for d in dated if d[0]]
            out.update(records=len(vulns), earliest_published=dated[0][0] if dated else None,
                       earliest_id_prefix=dated[0][1] if dated else None)
    body = None
    return out


def clickpy(sql, logged_sql, log, step):
    st, body, e = post(CH, sql.encode("utf-8"), "text/plain")
    e.update(step=step, sql=logged_sql)
    log.append(e)
    rows = list(csv.DictReader(io.StringIO(body.decode("utf-8")))) if st == 200 and body else None
    return st, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    if not os.environ.get("LIGHTHOUSE_PROVIDER"):
        print("set LIGHTHOUSE_PROVIDER (anthropic under Claude Code) and run again")
        return 1
    label = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    if a.selftest:
        if not a.out:
            print("--out is required for a self-test, outside data/")
            return 1
        outdir = os.path.join(os.path.abspath(a.out), "count-" + label)
        names, start, end = {"BENIGN": "requests"}, "2026-11-20", "2026-11-26"
    else:
        if now()[:10] < NOT_BEFORE:
            print("the count runs once, on or after %s; nothing requested" % NOT_BEFORE)
            return 1
        rel = [os.path.relpath(os.path.join(STUDY, "brief.md"), ROOT)] + \
              [os.path.relpath(os.path.join(HERE, f), ROOT) for f in ("count.py", "names.py", "collect.py")]
        import subprocess
        if any(subprocess.run(["git", "-C", ROOT, "ls-files", "--error-unmatch", r], capture_output=True).returncode for r in rel) \
                or subprocess.run(["git", "-C", ROOT, "diff", "--quiet", "HEAD", "--"] + rel).returncode:
            print("brief.md and the scripts must be committed and unchanged; nothing requested")
            return 1
        dd = os.path.join(STUDY, "data")
        if os.path.isdir(dd) and any(d.startswith("count-") for d in os.listdir(dd)):
            print("a count is already held; the count runs once (brief); nothing requested")
            return 1
        outdir = os.path.join(STUDY, "data", "count-" + label)
        start, end = START, END
        log0 = []
        names = read_names(log0)
        if names is None:
            os.makedirs(outdir)
            json.dump({"read_label": label, "aborted": "names not verified; nothing else requested", "log": log0},
                      open(os.path.join(outdir, "count_log.json"), "w"), indent=1)
            return 2
    os.makedirs(outdir, exist_ok=False)
    log = [] if a.selftest else log0

    labels = sorted(names, key=lambda x: (len(x), x))
    if len(labels) > MAX_OSV:
        return 3
    notices = [osv_notice(names[k], log, k) for k in labels]
    for n in notices:
        print("%s OSV status %s; records %s; earliest published %s (%s)" % (
            n["label"], n["osv_status"], n["records"], n["earliest_published"], n["earliest_id_prefix"]))

    forms, back = [], {}
    for k in labels:
        for f in {names[k], names[k].lower(), N.normalise(names[k])}:
            if not N.PKG.fullmatch(f):
                return 3
            forms.append(f)
            back[N.normalise(f)] = k
    q_in = ", ".join("'%s'" % f for f in forms)
    q_logged = ", ".join("<%s form>" % k for k in labels)
    st1, r1 = clickpy("SELECT max(date) AS last_day FROM pypi.pypi_downloads_per_day WHERE date >= '2026-12-01'",
                      "SELECT max(date) AS last_day FROM pypi.pypi_downloads_per_day WHERE date >= '2026-12-01'", log, "Q1")
    sql2 = ("SELECT project, date, sum(count) AS count FROM pypi.pypi_downloads_per_day WHERE project IN (%s) "
            "AND date BETWEEN '%s' AND '%s' GROUP BY project, date ORDER BY project, date")
    st2, r2 = clickpy(sql2 % (q_in, start, end), sql2 % (q_logged, start, end), log, "Q2")
    names = None
    forms = None
    daily = {}
    for row in r2 or []:
        k = back.get(N.normalise(row.get("project", "")))
        if k is None:
            continue
        key = (k, row["date"])
        daily[key] = daily.get(key, 0) + int(row["count"])
    counts = [{"label": k, "date": d, "count": c} for (k, d), c in sorted(daily.items())]
    out = {"read_label": label, "mode": "selftest" if a.selftest else "outcome", "window": [start, end],
           "clickpy_last_day": (r1[0].get("last_day") if r1 else None), "q1_status": st1, "q2_status": st2,
           "clickpy_queries": 2, "osv_posts": len(notices),
           "script_sha256": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()}
    json.dump(dict(out, notices=notices), open(os.path.join(outdir, "notices.json"), "w"), indent=1)
    json.dump(dict(out, counts=counts), open(os.path.join(outdir, "counts.json"), "w"), indent=1)
    json.dump(dict(out, log=log), open(os.path.join(outdir, "count_log.json"), "w"), indent=1)
    per = {}
    for c in counts:
        per[c["label"]] = per.get(c["label"], 0) + 1
    print("ClickPy last day %s; Q2 status %s; days with a row per label %s" % (out["clickpy_last_day"], st2, json.dumps(per, sort_keys=True)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
