#!/usr/bin/env python3
"""LH069's read script (row LH069-reads, brief.md "Collection"), committed before its first read.

It does only what the brief says: fetch each listed first-party account document once, as a one-off,
targeted read through scripts/lh_fetch.py (the robots.txt gate with access='oneoff', the host's robots.txt
read through that same gate), one retry on a network error only, never a retry around a wall (any HTTP
error status, a challenge, a rate limit or a login is logged as seen and left there). Bodies are saved only
through save_body; where keep_decision says no, the log says body_kept "no: <reason>" and the facts used
are written with write_derived. Email addresses are withheld by the fetch path (save_body, write_derived).

Redirects are followed only within the same host (a leading "www." aside) and only where the gate allows
the destination; a redirect to any other host is refused and logged, so no host an account lists is
visited through a redirect.

Usage (LIGHTHOUSE_PROVIDER names the provider running the read; LH069 runs with anthropic):
  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH069/scripts/read.py <UTC label> <items.json>
      <items.json>: a JSON list of {"entry", "host", "url", "role"}; entry is the ledger entry id (E1 ...),
      role is "account" or "linked1"/"linked2" (a same-host document the host's own account links).
      Writes data/reads/<label>/bodies/<entry>-<role>.<html|pdf> where kept, else
      data/reads/<label>/bodies/<entry>-<role>.derived.json (and a redacted run copy
      <entry>-<role>.<ext>.withheld-local, which git ignores and which is not retained, for taking the
      facts and short quotes); data/reads/<label>/robots/<entry>-<role>.json (the gate's decision, no
      robots.txt body); and one line per document in data/reads/<label>/fetch_log.jsonl.
  python3 -I studies/LH069/scripts/read.py --derive <derived.json> <facts.json>
      Rewrites a derived file with the facts the study uses (a JSON object), keeping its metadata, through
      write_derived. Makes no request.
"""
import datetime
import hashlib
import json
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import lh_fetch  # noqa: E402
from lh_fetch import UA, NotFetched, save_body, write_derived  # noqa: E402
from redact_emails import redact_bytes  # noqa: E402

ACCESS = "oneoff"
LOCAL = ".withheld-local"  # git ignores it; held for this run only
MAX_BYTES = 20 * 1024 * 1024
ROLES = re.compile(r"^(account|linked[12])$")
ENTRY = re.compile(r"^E[0-9]{1,2}$")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _bare(host):
    host = (host or "").lower()
    return host[4:] if host.startswith("www.") else host


class SameHostRedirect(lh_fetch._RobotsCheckedRedirect):
    """lh_fetch's robots-checked redirect, refusing any destination off the starting host."""

    def __init__(self, start_url):
        super().__init__(ACCESS)
        self.host = _bare(urlsplit(start_url).hostname)

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        dest = _bare(urlsplit(newurl).hostname)
        if dest != self.host:
            fp.close()
            raise NotFetched("not fetched: redirect %s to another host, not followed" % code)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url):
    """One request through the gate (access='oneoff'), redirects same-host and gate-checked."""
    lh_fetch._require_allowed(url, ACCESS)
    opener = urllib.request.build_opener(SameHostRedirect(url))
    return opener.open(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60)


def title_of(body):
    m = re.search(rb"(?is)<title[^>]*>(.*?)</title>", body[:200000])
    return m.group(1).decode("utf-8", "replace").strip()[:300] if m else None


def read_all(label, items):
    if not re.match(r"^[0-9TZ:-]+$", label):
        sys.exit("label must be a UTC label such as 2026-12-17T1430Z")
    rel = "studies/LH069/data/reads/%s" % label
    base = os.path.join(REPO, rel)
    os.makedirs(base + "/bodies", exist_ok=True)
    os.makedirs(base + "/robots", exist_ok=True)
    provider = os.environ.get("LIGHTHOUSE_PROVIDER", "") or "all"
    with open(base + "/fetch_log.jsonl", "a") as log:
        for it in items:
            entry, host, url, role = it["entry"], it["host"], it["url"], it["role"]
            if not ENTRY.match(entry) or not ROLES.match(role) or urlsplit(url).scheme != "https":
                sys.exit("bad item: %r" % (it,))
            nm = "%s-%s" % (entry, role)
            ok, info = lh_fetch.check(url, ACCESS)
            info["checked_at"] = now()
            rref = "%s/robots/%s.json" % (rel, nm)
            with open(os.path.join(REPO, rref), "w") as f:
                json.dump(info, f, indent=1)
            rec = {"entry": entry, "host": host, "role": role, "url": url, "access": ACCESS,
                   "provider": provider, "robots_ref": rref, "robots_status": info.get("robots_status"),
                   "robots_sha256": info.get("robots_sha256", "")}
            if not ok:
                rec.update(read_utc=now(), outcome="unread", body_kept="no: not fetched",
                           note="robots: " + str(info.get("reason", "")))
                log.write(json.dumps(rec) + "\n")
                log.flush()
                print(json.dumps(rec))
                continue
            attempts = 0
            while True:
                attempts += 1
                rec["read_utc"] = now()
                try:
                    r = fetch(url)
                    body = r.read(MAX_BYTES + 1)
                    status, final, ctype = r.status, r.geturl(), r.headers.get("Content-Type", "")
                    red, n = redact_bytes(body)
                    ext = ".pdf" if ("pdf" in ctype or body[:5] == b"%PDF-") else ".html"
                    bp = "%s/bodies/%s%s" % (rel, nm, ext)
                    rec.update(status=status, final_url=final, content_type=ctype, received_bytes=len(body),
                               truncated=len(body) > MAX_BYTES,
                               received_sha256=hashlib.sha256(body).hexdigest(), emails_redacted=n,
                               title=title_of(red), outcome="read")
                    kept, why = save_body(os.path.join(REPO, bp), body, final or url, r.headers, access=ACCESS)
                    if kept:
                        rec.update(body_kept="yes: " + why, retained_path=bp,
                                   retained_sha256=hashlib.sha256(open(os.path.join(REPO, bp), "rb").read()).hexdigest())
                    else:
                        dp = "%s/bodies/%s.derived.json" % (rel, nm)
                        with open(os.path.join(REPO, bp + LOCAL), "wb") as f:
                            f.write(red)
                        write_derived(os.path.join(REPO, dp), url, why, {"title": rec["title"]}, final_url=final,
                                      read_utc=rec["read_utc"], http_status=status, content_type=ctype,
                                      bytes_received=len(body), sha256_received=rec["received_sha256"],
                                      used_for="LH069 ledger facts and short attributed quotes from this read.")
                        rec.update(body_kept="no: " + why, retained_sha256="", derived_path=dp,
                                   local_copy=bp + LOCAL + " (this run only; not retained)")
                    break
                except urllib.error.HTTPError as e:
                    rb = e.read() if hasattr(e, "read") else b""
                    rec.update(status=e.code, outcome="unread", body_kept="no: HTTP error, nothing kept",
                               received_bytes=len(rb), received_sha256=hashlib.sha256(rb).hexdigest() if rb else "",
                               note="HTTP %s: wall or error, recorded as seen, not retried" % e.code)
                    break
                except NotFetched as e:
                    rec.update(outcome="unread", body_kept="no: not fetched", note=str(e))
                    break
                except (urllib.error.URLError, socket.timeout, ConnectionError, TimeoutError) as e:
                    if attempts == 1:
                        rec["first_attempt_error"] = type(e).__name__ + ": " + str(e)[:200]
                        time.sleep(5)
                        continue
                    rec.update(outcome="unread", body_kept="no: not fetched",
                               note="network error after one retry: %s" % (type(e).__name__,))
                    break
            rec["attempts"] = attempts
            log.write(json.dumps(rec) + "\n")
            log.flush()
            print(json.dumps({k: rec.get(k) for k in ("entry", "role", "read_utc", "status", "outcome",
                                                      "received_bytes", "body_kept", "note")}))
            time.sleep(2)


def derive(derived_path, facts_path):
    with open(derived_path, encoding="utf-8") as f:
        rec = json.load(f)
    with open(facts_path, encoding="utf-8") as f:
        facts = json.load(f)
    reason = rec.pop("body_kept", "no: ")[4:]
    url = rec.pop("url")
    rec.pop("body_removed", None)
    old = rec.pop("extracted", {}) or {}
    write_derived(derived_path, url, reason, {**old, **facts}, **rec)


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--derive":
        derive(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 3:
        with open(sys.argv[2], encoding="utf-8") as f:
            read_all(sys.argv[1], json.load(f))
    else:
        sys.exit(__doc__)
