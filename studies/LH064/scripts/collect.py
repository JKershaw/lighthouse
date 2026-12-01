#!/usr/bin/env python3
"""LH064's fixed collector: EPSS's published daily score files for 1 to 30 November 2026, one source,
30 files (brief.md, protocol 0.1).

  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH064/scripts/collect.py --cache <dir outside the repo>
        the one collection run: 30 GETs (at most one retry each), bodies to <cache>, fetch log to
        studies/LH064/data/read-<UTC label>/fetch_log.json
  ... collect.py --dry-run --out <dir>      robots.txt decisions for the 30 URLs in the strict mode; no GET
                                            of any score file

What it never does: it never decompresses, parses or prints a score file (studies/LH064/scripts/count.py
does that, after this run); it never writes a body inside the repository; it reads no other host, no
API and no date outside 2026-11-01 to 2026-11-30; it follows no redirect; it sends no credential.
It refuses an outcome read unless brief.md, this script and count.py are committed and unchanged.
"""
import argparse
import datetime
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(STUDY))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from lh_fetch import UA, check, keep_decision  # noqa: E402

URL = "https://epss.empiricalsecurity.com/epss_scores-{d}.csv.gz"
DATES = [(datetime.date(2026, 11, 1) + datetime.timedelta(days=i)).isoformat() for i in range(30)]
MAX_GETS = 60          # 30 files, at most one retry each
RETRY_WAIT_S = 60      # a retry waits at least this long, and only after 5xx, 429, timeout or connection error
MAX_BYTES = 50_000_000  # a file over this is not kept and is classed missing (expected about 2.7 MB)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def brief_committed():
    rel = [os.path.relpath(os.path.join(STUDY, "brief.md"), ROOT),
           os.path.relpath(os.path.abspath(__file__), ROOT),
           os.path.relpath(os.path.join(HERE, "count.py"), ROOT)]
    try:
        for r in rel:
            if subprocess.run(["git", "-C", ROOT, "ls-files", "--error-unmatch", r], capture_output=True).returncode:
                return False
        return subprocess.run(["git", "-C", ROOT, "diff", "--quiet", "HEAD", "--"] + rel).returncode == 0
    except Exception:
        return False


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def get_once(url):
    """One GET, no redirect followed. Returns (status or error string, body bytes or None, headers dict)."""
    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        r = opener.open(req, timeout=120)
        body = r.read(MAX_BYTES + 1)
        return r.status, body, dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, None, dict(e.headers or {})
    except Exception as e:  # timeout, connection error
        return "error: %s" % type(e).__name__, None, {}


def retryable(status):
    return isinstance(status, str) or status == 429 or (isinstance(status, int) and status >= 500)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", help="directory outside the repository for the 30 bodies (outcome read)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", help="output directory for --dry-run, outside data/")
    a = ap.parse_args()
    if os.environ.get("LIGHTHOUSE_PROVIDER") not in ("anthropic", "openai"):
        print("set LIGHTHOUSE_PROVIDER to the provider running this read and run again")
        return 1
    label = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    if a.dry_run:
        if not a.out:
            print("--out is required for --dry-run")
            return 1
        os.makedirs(a.out, exist_ok=True)
        rows = []
        for d in DATES:
            ok, info = check(URL.format(d=d))
            rows.append({"date": d, "url": URL.format(d=d), "robots_strict_allowed": ok,
                         "reason": info.get("reason"), "robots_status": info.get("robots_status")})
        json.dump({"mode": "dry-run", "label": label, "robots": rows}, open(os.path.join(a.out, "dry_run.json"), "w"), indent=1)
        print("dry run: %d of %d URLs allowed in the strict mode; no score file requested" % (sum(r["robots_strict_allowed"] for r in rows), len(rows)))
        return 0
    if not a.cache:
        print("--cache <dir outside the repository> is required")
        return 1
    cache = os.path.abspath(a.cache)
    if cache == ROOT or cache.startswith(ROOT + os.sep):
        print("the cache must be outside the repository; nothing requested")
        return 1
    if not brief_committed():
        print("brief.md, collect.py and count.py must be committed and unchanged before an outcome read; nothing requested")
        return 1
    os.makedirs(cache, exist_ok=True)
    outdir = os.path.join(STUDY, "data", "read-" + label)
    os.makedirs(outdir, exist_ok=False)
    gets = 0
    log = []
    for d in DATES:
        url = URL.format(d=d)
        rec = {"date": d, "url": url, "attempts": []}
        ok, info = check(url)
        rec["robots_strict"] = {"allowed": ok, "reason": info.get("reason"), "decided_by": info.get("decided_by"),
                                "robots_status": info.get("robots_status"), "robots_sha256": info.get("robots_sha256")}
        if not ok:
            rec["class"] = "missing (robots refusal)"
            log.append(rec)
            print(d, "missing: robots refusal")
            continue
        for attempt in range(2):
            if gets >= MAX_GETS:
                break
            if attempt:
                time.sleep(RETRY_WAIT_S)
            t = now()
            status, body, hdr = get_once(url)
            gets += 1
            at = {"utc": t, "status": status, "content_length": hdr.get("Content-Length"),
                  "last_modified": hdr.get("Last-Modified"), "etag": hdr.get("ETag"), "location": hdr.get("Location")}
            if body is not None:
                at["bytes"] = len(body)
                at["sha256"] = hashlib.sha256(body).hexdigest()
            rec["attempts"].append(at)
            if status == 200 and body is not None and len(body) <= MAX_BYTES:
                kd = keep_decision(url, body[:65536], hdr)
                rec["keep_decision"] = str(kd)
                path = os.path.join(cache, "epss_scores-%s.csv.gz" % d)
                with open(path, "wb") as f:
                    f.write(body)
                rec["class"] = "received"
                rec["bytes"], rec["sha256"] = len(body), at["sha256"]
                break
            if not retryable(status):
                break
        if "class" not in rec:
            rec["class"] = "missing (%s)" % (rec["attempts"][-1]["status"] if rec["attempts"] else "GET ceiling reached")
        log.append(rec)
        print(d, rec["class"], rec.get("bytes", ""), (rec.get("sha256") or "")[:16])
    meta = {"study": "LH064", "label": label, "provider": os.environ.get("LIGHTHOUSE_PROVIDER"),
            "gets": gets, "max_gets": MAX_GETS, "cache_outside_repo": True,
            "replay": "re-run collect.py into an empty cache outside the repository, check every sha256 against this "
                      "log, then python3 -I studies/LH064/scripts/count.py --cache <dir> --log <this file>",
            "files": log}
    with open(os.path.join(outdir, "fetch_log.json"), "w") as f:
        json.dump(meta, f, indent=1)
    print("GETs %d of at most %d; received %d of %d files; log %s" % (
        gets, MAX_GETS, sum(r["class"] == "received" for r in log), len(DATES), os.path.relpath(outdir, ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
