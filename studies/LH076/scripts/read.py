#!/usr/bin/env python3
"""LH076: one gated one-off read of a public page or document (studies/LH076/brief.md).

  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH076/scripts/read.py <url> <scratch file>

The robots gate is asked before the request and before each redirect. The body goes to <scratch file>, which
must lie outside the repository, with email addresses withheld from text; it is deleted when coding is done.
Prints one JSON line for data/fetchlog.jsonl.
"""
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from lh_fetch import UA, NotFetched, redacted, urlopen  # noqa: E402

LIMIT = 25_000_000


def main():
    url, out = sys.argv[1], os.path.realpath(sys.argv[2])
    if out.startswith(os.path.realpath(ROOT) + os.sep):
        sys.exit("the scratch file must lie outside the repository")
    rec = {"url": url, "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        with urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30,
                     check_redirects=True, access="oneoff") as r:
            body = r.read(LIMIT + 1)
            kind = r.headers.get("Content-Type", "")
            rec.update(status=r.status, final_url=r.geturl(), type=kind, bytes=len(body), truncated=len(body) > LIMIT,
                       sha256=hashlib.sha256(body).hexdigest())
        with open(out, "wb") as f:
            f.write(redacted(body) if "text" in kind or "json" in kind else body)
    except NotFetched as e:
        rec.update(status=None, note="robots: " + str(e)[:200])
    except urllib.error.HTTPError as e:
        rec.update(status=e.code, note="unread")
    except Exception as e:  # a failed read is recorded, never retried here
        rec.update(status=None, note="failed: " + type(e).__name__)
    print(json.dumps(rec))


if __name__ == "__main__":
    main()
