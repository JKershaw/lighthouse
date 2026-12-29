#!/usr/bin/env python3
"""LH074: one read of Project Zero's two Reporting Transparency pages (studies/LH074/brief.md).

  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH074/scripts/collect.py --read <n>     n from 1 to 15
  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH074/scripts/collect.py --repeat-last  once, if read 15 failed
  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH074/scripts/collect.py --openssh      once, in read 15's window
  python3 -I studies/LH074/scripts/collect.py --dry-run                                    robots.txt only

A read is the current page, the 2025 page and any other year's page the current one links (at most four
GETs; one for --openssh), strict robots mode, no retry. It refuses a read outside its window,
a read already logged, and any read unless the brief and both scripts are committed and unchanged. It never
opens an issue page. Bodies go through save_body to data/read-<nn>/; every attempt is a line in fetchlog.jsonl.
It prints access facts only, no dates of fixes.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(STUDY))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from lh_fetch import NotFetched, UA, check, save_body, urlopen  # noqa: E402

PAGES = {"current": "https://projectzero.google/reporting-transparency.html",
         "2025": "https://projectzero.google/reporting-transparency-2025.html"}
OPENSSH = {"openssh": "https://www.openssh.com/releasenotes.html"}
YEAR = re.compile(rb'href="(?:https://projectzero\.google)?/reporting-transparency-(20\d\d)\.html"')
LOG = os.path.join(STUDY, "fetchlog.jsonl")


def window(n):
    """Read 1: 29 December 2026 to 8 January 2027. Read n: 6 January + 14(n-1) days, and two days after."""
    if n == 1:
        return date(2026, 12, 29), date(2027, 1, 8)
    start = date(2027, 1, 6) + timedelta(days=14 * (n - 1))
    return start, start + timedelta(days=2)


def committed():
    paths = ["studies/LH074/brief.md", "studies/LH074/scripts/collect.py", "studies/LH074/scripts/analyse.py"]
    git = lambda *a: subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True)
    return (git("ls-files", "--error-unmatch", *paths).returncode == 0
            and git("diff", "--quiet", "HEAD", "--", *paths).returncode == 0)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--read", type=int, choices=range(1, 16))
    g.add_argument("--repeat-last", action="store_true")
    g.add_argument("--openssh", action="store_true")
    g.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.dry_run:
        for url in [*PAGES.values(), *OPENSSH.values()]:
            ok, info = check(url)
            print(json.dumps({"url": url, "allowed": ok, "reason": info.get("reason")}))
        return
    n = a.read or 15
    label = "openssh" if a.openssh else "read-15-repeat" if a.repeat_last else "read-%02d" % n
    lo, hi = window(n)
    if a.repeat_last:
        lo, hi = hi, date(2027, 7, 28)
    today = datetime.now(timezone.utc).date()
    if not lo <= today <= hi:
        sys.exit("refused: %s is outside %s to %s" % (today, lo, hi))
    if not committed():
        sys.exit("refused: the brief and both scripts must be committed and unchanged")
    if os.path.exists(LOG) and any(json.loads(line)["read"] == label for line in open(LOG)):
        sys.exit("refused: %s is already logged" % label)
    if a.repeat_last:
        last = [x for x in map(json.loads, open(LOG)) if x["read"] == "read-15"] if os.path.exists(LOG) else []
        if last and all(x.get("body_kept") == "yes" for x in last):
            sys.exit("refused: read 15 did not fail")
    out = os.path.join(STUDY, "data", label)
    os.makedirs(out, exist_ok=True)
    queue = list((OPENSSH if a.openssh else PAGES).items())
    seen = {name for name, _ in queue}
    while queue:
        name, url = queue.pop(0)
        rec = {"read": label, "page": name, "url": url,
               "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urlopen(req, timeout=60, check_redirects=True) as r:
                body = r.read()
                if name == "current":
                    for y in sorted({m.decode() for m in YEAR.findall(body)} - seen)[:2]:
                        seen.add(y)
                        queue.append((y, PAGES["current"].replace(".html", "-%s.html" % y)))
                kept, why = save_body(os.path.join(out, name + ".html.gz"), body, r.geturl(), r.headers)
                rec.update(status=r.status, final_url=r.geturl(), bytes=len(body),
                           sha256=hashlib.sha256(body).hexdigest(),
                           body_kept="yes" if kept else "no: " + why)
        except NotFetched as e:
            rec.update(status="not_fetched", note=str(e))
        except urllib.error.HTTPError as e:
            rec.update(status=e.code, note="HTTP error")
        except Exception as e:  # a network failure is a missing reading
            rec.update(status="error", note="%s: %s" % (type(e).__name__, e))
        with open(LOG, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print(json.dumps(rec))


if __name__ == "__main__":
    main()
