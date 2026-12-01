#!/usr/bin/env python3
"""LH063's fixed collector: Hugging Face's own download counters for five model repositories reported
as malicious by Malspark, one restricted GET per repository per read (brief.md, protocol 0.1).

  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH063/scripts/collect.py            an outcome read
  ... collect.py --dry-run --out <dir>        robots.txt for both hosts, Malspark's page read and the
                                              names checked against the committed hashes; no request
                                              to Hugging Face's API
  ... collect.py --benign-test --out <dir>    the restricted call against one benign public repository
                                              (openai-community/gpt2) only, through the same code path;
                                              Malspark's page is not read and no reported repository is

What it never does (gate conditions 6, 7 and 13; brief, "Collection"): it never saves, prints or
returns a response body; it never writes a repository or account name, or a request URL for one, to a
file or the console; it never fetches a repository page, file, model card, chat template, account page
or any other repository; it follows no redirect from the API; it makes no retry; it sends no token.
It keeps, for each label R1 to R5: the HTTP status, the UTC time of the read, the two counter numbers
(when the answer is 200 and carries only the approved fields), the byte count and the SHA-256 of the
bytes received. An answer carrying any other field stops the run (exit 3): apply the hold procedure in
schedule/research-safety.md.

The names are read at run time from Malspark's post (S1): the five <code> cells in the first column of
the table whose first header cell is "Repository", in table order, give R1 to R5. Each is checked
against the SHA-256 committed below before any request to Hugging Face; any mismatch aborts the run
with no request made (exit 2). Malspark's page is read in the default strict (recurring) robots mode
and its body is kept only in memory: the log keeps its URL, status, bytes and SHA-256.
"""
import argparse
import datetime
import hashlib
import html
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
from lh_fetch import UA, check  # noqa: E402

# SHA-256 of each repository id exactly as Malspark's table gives it (UTF-8, no whitespace), in table order.
HASHES = {
    "R1": "7ff3464e8f09ce2b3a3c60c52e3466ba313979201a70d342285d435d343bd6aa",
    "R2": "0f44d686556bba04f561a734163b9029fe1f0be9ee3b4555c2060a14cd75a7c0",
    "R3": "a96923d2c5d001dc996b7d195d9dd064084a81a0d729f4802c35094bf2876510",
    "R4": "e5a39bd558c503517b80b72b92bd755efbec3793e36858f383ca9e47b434ffef",
    "R5": "42375ef8d3c071b3899e1a728847d717ffd841d91d55e83ff46a5b14b96fb1e1",
}
ACCOUNT_GROUP = {"R1": "A", "R2": "A", "R3": "B", "R4": "B", "R5": "B"}  # as Malspark's table groups them
MALSPARK_URL = "https://malspark.com/blog/malicious-gguf-models-hugging-face/"
BENIGN_ID = "openai-community/gpt2"
API = "https://huggingface.co/api/models/%s?expand%%5B%%5D=downloads&expand%%5B%%5D=downloadsAllTime"
APPROVED_KEYS = {"_id", "id", "downloads", "downloadsAllTime"}  # _id and id are checked, never kept
MAX_GETS = 7          # gate condition 9: five counters, Malspark's page, one spare (never used for a retry)
MAX_BODY = 4096       # an approved answer is about a hundred bytes; anything larger is unexpected
TIMEOUT = 30
NOT_PUBLIC = {401, 404, 410, 451}


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # a 3xx is recorded as answered, never followed


OPENER = urllib.request.build_opener(NoRedirect())


class Budget:
    def __init__(self):
        self.n = 0

    def spend(self):
        if self.n >= MAX_GETS:
            raise SystemExit("ceiling of %d GETs reached; stopping" % MAX_GETS)
        self.n += 1


def robots_summary(info):
    return {k: info.get(k) for k in ("allowed", "access", "robots_status", "robots_sha256", "decided_by", "rule", "reason")}


def get(url, budget):
    """One gated GET (strict, recurring robots mode). Returns (status or error class, bytes, sha256, body
    held in memory only, robots summary, start, finish). Never raises with the URL in the message."""
    ok, info = check(url)  # default access: recurring (strict)
    info = dict(info, allowed=ok)
    t0 = now()
    if not ok:
        return "not fetched (robots)", 0, "", None, robots_summary(info), t0, now()
    budget.spend()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json, text/html"})
    try:
        resp = OPENER.open(req, timeout=TIMEOUT)
    except urllib.error.HTTPError as e:
        resp = e
    except Exception as e:  # timeout, connection error: missing data
        return "error: " + type(e).__name__, 0, "", None, robots_summary(info), t0, now()
    try:
        body = resp.read(1024 * 1024 + 1)
    except Exception as e:
        return "error while reading: " + type(e).__name__, 0, "", None, robots_summary(info), t0, now()
    finally:
        try:
            resp.close()
        except Exception:
            pass
    return resp.status if hasattr(resp, "status") else resp.code, len(body), hashlib.sha256(body).hexdigest(), \
        body, robots_summary(info), t0, now()


def names_from_malspark(body):
    """The five repository ids from Malspark's table, in order; never printed or written."""
    s = body.decode("utf-8", "replace")
    for t in re.findall(r"(?s)<table.*?</table>", s):
        rows = re.findall(r"(?s)<tr.*?</tr>", t)
        cells = [re.findall(r"(?s)<t[hd][^>]*>(.*?)</t[hd]>", r) for r in rows]
        if not cells or not cells[0]:
            continue
        if html.unescape(re.sub(r"<[^>]+>", "", cells[0][0])).strip() != "Repository":
            continue
        out = []
        for c in cells[1:]:
            m = re.fullmatch(r"\s*<code[^>]*>([^<]*)</code>\s*", c[0]) if c else None
            if m:
                out.append(html.unescape(m.group(1)).strip())
        return out
    return []


def sha(x):
    return hashlib.sha256(x.encode("utf-8")).hexdigest()


def classify(status):
    if status == 200:
        return "public"
    if status in NOT_PUBLIC:
        return "not public at this read (cause unknown)"
    if status == 429 or (isinstance(status, int) and status >= 500) or not isinstance(status, int):
        return "missing"
    return "other (neither public nor removal; not followed)"


def counter_fields(body, expected_hash):
    """(fields, problem). fields holds only downloads and downloadsAllTime. problem is set when the answer
    carries anything beyond the approved fields, is too large or is not the JSON expected."""
    if len(body) > MAX_BODY:
        return None, "answer larger than %d bytes" % MAX_BODY
    try:
        d = json.loads(body.decode("utf-8"))
    except Exception:
        return None, "answer not JSON"
    if not isinstance(d, dict):
        return None, "answer not a JSON object"
    extra = set(d) - APPROVED_KEYS
    if extra:
        return None, "%d field(s) beyond the approved fields" % len(extra)
    fields = {}
    for k in ("downloads", "downloadsAllTime"):
        v = d.get(k)
        fields[k] = v if isinstance(v, int) and not isinstance(v, bool) else None
    fields["id_matches_hash"] = isinstance(d.get("id"), str) and sha(d["id"]) == expected_hash
    return fields, None


def brief_committed():
    """True when brief.md and this script are tracked and unchanged against HEAD."""
    rel = [os.path.relpath(os.path.join(STUDY, "brief.md"), ROOT), os.path.relpath(os.path.abspath(__file__), ROOT)]
    try:
        for r in rel:
            if subprocess.run(["git", "-C", ROOT, "ls-files", "--error-unmatch", r], capture_output=True).returncode:
                return False
        return subprocess.run(["git", "-C", ROOT, "diff", "--quiet", "HEAD", "--"] + rel).returncode == 0
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--benign-test", action="store_true")
    ap.add_argument("--out", help="output directory (required for --dry-run and --benign-test)")
    a = ap.parse_args()
    if os.environ.get("LIGHTHOUSE_PROVIDER") != "anthropic":
        print("set LIGHTHOUSE_PROVIDER=anthropic (or the provider running this read) and run again")
        return 1
    label = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    if a.dry_run or a.benign_test:
        if not a.out:
            print("--out is required for a test run, outside data/")
            return 1
        outdir = os.path.join(os.path.abspath(a.out), "read-" + label)
    else:
        if not brief_committed():
            print("brief.md and collect.py must be committed and unchanged before an outcome read; nothing requested")
            return 1
        outdir = os.path.join(STUDY, "data", "read-" + label)
    os.makedirs(outdir, exist_ok=False)
    budget = Budget()
    log, counts = [], {}
    mode = "dry-run" if a.dry_run else "benign-test" if a.benign_test else "outcome"

    if a.benign_test:
        targets = [("BENIGN", BENIGN_ID, sha(BENIGN_ID))]
    else:
        st, n, h, body, rob, t0, t1 = get(MALSPARK_URL, budget)
        log.append({"label": "S1", "url": MALSPARK_URL, "start_utc": t0, "finish_utc": t1, "status": st,
                    "bytes": n, "sha256": h, "body_kept": "no: names are read in memory only (brief, Names)",
                    "robots": rob})
        names = names_from_malspark(body) if st == 200 and body else []
        body = None
        ok = len(names) == 5 and all(sha(names[i]) == HASHES["R%d" % (i + 1)] for i in range(5))
        print("S1 status %s; names found %d; all five match committed hashes: %s" % (st, len(names), ok))
        if not ok:
            names = None
            json.dump({"mode": mode, "read_label": label, "aborted": "names unavailable or not matching the committed hashes; "
                       "no request made to Hugging Face", "log": log}, open(os.path.join(outdir, "read_log.json"), "w"), indent=1)
            return 2
        targets = [("R%d" % (i + 1), names[i], HASHES["R%d" % (i + 1)]) for i in range(5)]
        names = None

    stop = None
    for lab, rid, hsh in targets:
        url = API % urllib.parse.quote(rid, safe="/")
        if a.dry_run:
            ok, info = check(url)
            log.append({"label": lab, "dry_run": True, "robots": robots_summary(dict(info, allowed=ok))})
            print("%s robots (strict) allowed: %s; no request made" % (lab, ok))
            continue
        st, n, h, body, rob, t0, t1 = get(url, budget)
        rec = {"label": lab, "status": st, "read_utc": t0, "class": classify(st), "bytes": n, "body_sha256": h,
               "downloads_30d": None, "downloads_all_time": None}
        if lab in ACCOUNT_GROUP:
            rec["account_group"] = ACCOUNT_GROUP[lab]
        if st == 200 and body is not None:
            fields, problem = counter_fields(body, hsh)
            if problem:
                rec["class"] = "stopped: " + problem
                stop = problem
            else:
                rec["downloads_30d"] = fields["downloads"]
                rec["downloads_all_time"] = fields["downloadsAllTime"]
                rec["id_matches_hash"] = fields["id_matches_hash"]
        body = None
        counts[lab] = rec
        log.append({"label": lab, "start_utc": t0, "finish_utc": t1, "status": st, "bytes": n, "sha256": h,
                    "body_kept": "no: never kept (brief, Collection)", "robots": rob})
        print("%s status %s; 30-day %s; all-time %s; %s" % (lab, st, rec["downloads_30d"], rec["downloads_all_time"], rec["class"]))
        if stop:
            break
    meta = {"mode": mode, "read_label": label, "gets": budget.n, "provider": os.environ.get("LIGHTHOUSE_PROVIDER"),
            "user_agent": UA, "script_sha256": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()}
    json.dump(dict(meta, log=log), open(os.path.join(outdir, "read_log.json"), "w"), indent=1)
    if not a.dry_run:
        json.dump(dict(meta, counts=counts), open(os.path.join(outdir, "counts.json"), "w"), indent=1)
    print("GETs made: %d of at most %d; written to %s" % (budget.n, MAX_GETS, os.path.relpath(outdir, ROOT) if outdir.startswith(ROOT) else outdir))
    if stop:
        print("STOP: an answer carried more than the approved fields; collection stops. Apply the hold procedure in schedule/research-safety.md.")
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
