#!/usr/bin/env python3
"""LH066's fixed status collector: whether each of eight PyPI packages reported as malicious by Island
is served at its project page, one gated GET per package per read (brief.md, protocol 0.1).

  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH066/scripts/collect.py
        an outcome read (refused unless brief.md, collect.py and names.py are committed and unchanged)
  ... collect.py --dry-run --out <dir>
        Island's page read and the names checked against the committed hashes; robots.txt asked for
        each project URL; no request to pypi.org
  ... collect.py --selftest --out <dir>
        the same GET and classification against two benign names only: pypi.org/project/requests/ and
        one made-up name that no project has; Island's page is not read and none of the eight is

What it never does (gate conditions 5, 6 and 12; brief, "Collection"): it never saves, prints or passes
a response body, a package name or a request URL for one of the eight; it never fetches
files.pythonhosted.org, /simple/, /pypi/<name>/json or any package file; it installs nothing; it follows
no redirect; it makes no retry. Per package it keeps only: label (P1 to P8), HTTP status, UTC time,
byte count, SHA-256 of the bytes received, and the class the brief defines, which needs two yes/no
facts taken from the bytes in memory (is this PyPI's client challenge page; is this a PyPI project page
by its title). It prints only labels, statuses, classes and counts.

Names are read at run time from Island's post (S1) by names.py and verified against the hashes below;
if they cannot be verified, the read stops with no request to pypi.org (exit 2) and is missing for all
eight. If anything other than the eight project pages would be requested, it stops (exit 3).
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(STUDY))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, HERE)
from lh_fetch import UA, check  # noqa: E402
import names as N  # noqa: E402

# SHA-256 of each package's PEP 503 normalised name (UTF-8), labels in the order of first appearance
# in Island's campaign table (names.py). Computed 4 December 2026 in a pipe that printed only hashes.
HASHES = {
    "P1": "8b4a07e59c240560b784177aca518c66bf605f7c861ad86e1ad1a8ee276bfbcb",
    "P2": "8617cc49fefd7ea0c1458d17f1bd3567decc2ea891cdb541aca0244fa9ab3d1b",
    "P3": "3c354dbb83bd2e4bf2cfdd84b366f94f55cb7aa7ad378bb545120d5fe17ddae9",
    "P4": "38a2da7cd093cd5c2f068b3c8191b04922d71c0a6ef1d2841d858dcc2f3ecce5",
    "P5": "c09c12fdcac099e5b2df553dca3b5598c64f9935fd20b1f8020e54feeff7d756",
    "P6": "36e3adce4706827e46cd5b4f34c0581992de10fab9f09088d889fbe0b2c892a7",
    "P7": "c992b48be315dea6f635a89e37cc7e94820e68a22001d81bd44ed896bcc82c6b",
    "P8": "9ce1599c7988ca67f0de98ccc58aed40a557c2645fe3aa3d1e026ffb8f0a05e4",
}
ISLAND_URL = "https://www.island.io/blog/devgating-the-pypi-malware-that-stays-silent-until-it-finds-a-developer"
PROJECT = "https://pypi.org/project/%s/"
SELFTEST = [("BENIGN", "requests"), ("NONEXISTENT", "lh066-selftest-no-such-project-4dec2026")]
MAX_PYPI_GETS = 8          # gate condition 9: one per package; Island's page is read once besides
MAX_READ = 4 * 1024 * 1024
TIMEOUT = 30
CHALLENGE = (b"<title>Client Challenge</title>", b"/_fs-ch-")
PROJECT_TITLE = re.compile(rb"<title>[^<]{1,300}\xc2\xb7 PyPI</title>")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # a 3xx is recorded as answered and classed "other", never followed


OPENER = urllib.request.build_opener(NoRedirect())


def robots(info, ok):
    return {"allowed": ok, "decided_by": info.get("decided_by"), "rule": info.get("rule"),
            "robots_status": info.get("robots_status"), "robots_sha256": info.get("robots_sha256")}


def get(url):
    """One gated GET in the strict (recurring) robots mode. Returns (status or error class, bytes held in
    memory only or None, robots summary, UTC start, location-is-same-host-project flag). Never raises with
    the URL in the message."""
    ok, info = check(url)
    t0 = now()
    if not ok:
        return "not fetched (robots)", None, robots(info, ok), t0, None
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        resp = OPENER.open(req, timeout=TIMEOUT)
    except urllib.error.HTTPError as e:
        resp = e
    except Exception as e:  # timeout or connection error: missing
        return "error: " + type(e).__name__, None, robots(info, ok), t0, None
    same = None
    try:
        status = resp.status if hasattr(resp, "status") else resp.code
        loc = resp.headers.get("Location") if resp.headers else None
        if loc is not None:
            p = urllib.parse.urlsplit(urllib.parse.urljoin(url, loc))
            same = p.hostname == "pypi.org" and p.path.startswith("/project/")
        body = resp.read(MAX_READ + 1)
    except Exception as e:
        return "error while reading: " + type(e).__name__, None, robots(info, ok), t0, None
    finally:
        try:
            resp.close()
        except Exception:
            pass
    return status, body, robots(info, ok), t0, same


def classify(status, body):
    """The brief's classes ("Classes of a package at a read")."""
    if status == 200:
        head = body[:65536] if body else b""
        if any(m in head for m in CHALLENGE):
            return "missing (wall: client challenge)"
        if PROJECT_TITLE.search(head):
            return "served"
        return "other (200, not a project page)"
    if status in (404, 410):
        return "not served (cause unknown)"
    if status == 429 or not isinstance(status, int) or status >= 500:
        return "missing"
    if 300 <= status < 400:
        return "other (redirect, not followed)"
    return "other"


def committed():
    rel = [os.path.relpath(os.path.join(STUDY, "brief.md"), ROOT)] + \
          [os.path.relpath(os.path.join(HERE, f), ROOT) for f in ("collect.py", "names.py")]
    try:
        for r in rel:
            if subprocess.run(["git", "-C", ROOT, "ls-files", "--error-unmatch", r], capture_output=True).returncode:
                return False
        return subprocess.run(["git", "-C", ROOT, "diff", "--quiet", "HEAD", "--"] + rel).returncode == 0
    except Exception:
        return False


def read_names(log):
    """Island's page once, strict mode, body in memory only. Returns labels -> spelling, or None."""
    st, body, rob, t0, _ = get(ISLAND_URL)
    n = len(body) if body else 0
    entry = {"source": "S1", "url": ISLAND_URL, "utc": t0, "status": st, "bytes": n,
             "sha256": hashlib.sha256(body).hexdigest() if body else "", "body_kept": "no", "robots": rob}
    names, report = (None, {})
    if st == 200 and body:
        names, report = N.names_from_island(body, HASHES)
    body = None
    entry.update(report)
    log.append(entry)
    print("S1 status %s; campaign names %s; methods agree %s; all eight match committed hashes %s" % (
        st, report.get("campaign_count"), report.get("methods_agree"), report.get("all_match_committed_hashes")))
    return names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--out", help="output directory for a test run (outside data/)")
    a = ap.parse_args()
    if not os.environ.get("LIGHTHOUSE_PROVIDER"):
        print("set LIGHTHOUSE_PROVIDER (anthropic under Claude Code) and run again")
        return 1
    label = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    mode = "dry-run" if a.dry_run else "selftest" if a.selftest else "outcome"
    if mode != "outcome":
        if not a.out:
            print("--out is required for a test run, outside data/")
            return 1
        outdir = os.path.join(os.path.abspath(a.out), "read-" + label)
    else:
        if not committed():
            print("brief.md, collect.py and names.py must be committed and unchanged; nothing requested")
            return 1
        outdir = os.path.join(STUDY, "data", "read-" + label)
    os.makedirs(outdir, exist_ok=False)
    log, packages = [], {}

    if a.selftest:
        targets = SELFTEST
    else:
        names = read_names(log)
        if names is None:
            json.dump({"mode": mode, "read_label": label, "aborted": "names unavailable or not verified; "
                       "no request made to pypi.org; missing for all eight", "log": log},
                      open(os.path.join(outdir, "status.json"), "w"), indent=1)
            return 2
        targets = [(k, names[k]) for k in sorted(names, key=lambda x: int(x[1:]))]
        names = None

    gets = 0
    for lab, name in targets:
        url = PROJECT % urllib.parse.quote(name, safe="")
        if not url.startswith("https://pypi.org/project/") or url.count("/") != 5:
            print("STOP: a request other than a project page would be made")
            return 3
        if a.dry_run:
            ok, info = check(url)
            packages[lab] = {"label": lab, "dry_run": True, "robots": robots(info, ok)}
            print("%s robots (strict) allowed: %s; no request made" % (lab, ok))
            continue
        if gets >= MAX_PYPI_GETS:
            print("STOP: ceiling of %d GETs to pypi.org reached" % MAX_PYPI_GETS)
            return 3
        gets += 1
        st, body, rob, t0, same = get(url)
        rec = {"label": lab, "status": st, "utc": t0, "bytes": len(body) if body else 0,
               "sha256": hashlib.sha256(body).hexdigest() if body else "", "class": classify(st, body),
               "robots": rob}
        if same is not None:
            rec["redirect_to_pypi_project_path"] = same
        body = None
        packages[lab] = rec
        print("%s status %s; %s" % (lab, st, rec["class"]))
    name = None
    meta = {"mode": mode, "read_label": label, "pypi_gets": gets, "provider": os.environ.get("LIGHTHOUSE_PROVIDER"),
            "user_agent": UA, "script_sha256": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(),
            "names_sha256": hashlib.sha256(open(os.path.join(HERE, "names.py"), "rb").read()).hexdigest()}
    json.dump(dict(meta, log=log, packages=packages), open(os.path.join(outdir, "status.json"), "w"), indent=1)
    classes = {}
    for r in packages.values():
        classes[r.get("class", "dry run")] = classes.get(r.get("class", "dry run"), 0) + 1
    print("pypi.org GETs: %d of at most %d; classes %s; written to %s" % (
        gets, MAX_PYPI_GETS, json.dumps(classes, sort_keys=True),
        os.path.relpath(outdir, ROOT) if outdir.startswith(ROOT) else outdir))
    return 0


if __name__ == "__main__":
    sys.exit(main())
