#!/usr/bin/env python3
"""LH063 amendment 1 (15 December 2026, post hoc): one read of Hugging Face's `disabled` property for the
five reported repositories, and one counter read of the benign instrument repository (brief.md,
"Amendment 1"; the horizon gate of 15 December 2026, notes/horizon/2026-12-15T1210Z.md, P-0076).

  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH063/scripts/collect_disabled.py --read <UTC label>
        the one read; <UTC label> is the run's label, e.g. 2026-12-16T141000Z; writes
        studies/LH063/data/disabled-<label>/ (disabled.json, read_log.json)
  python3 -I studies/LH063/scripts/collect_disabled.py --self-test [--out <dir>]
        offline test of the whole path with stubbed robots and HTTP: no network request is made

The read makes at most 7 GETs, each through the robots gate (scripts/lh_fetch.py, strict mode, as
collect.py): one of Malspark's page (S1) to read the five ids in memory and check them against the
committed hashes; one per repository, R1 to R5, to the model-information call asking ONLY for
`expand[]=disabled`; one to the same call for openai-community/gpt2 asking for `downloads` and
`downloadsAllTime`, as sources.md's instrument test of 1 December. Never the download fields for any
reported repository: the URL for R1 to R5 is built from one fixed field and refused otherwise, so the
counter series stays closed at 14 December. No retry, no redirect followed, no token.

What it keeps: per label, the HTTP status, UTC time, the `disabled` value (true, false, or null when
missing), whether the answer's id matches the hash, the byte count and the SHA-256 of the bytes received;
for gpt2, the two counters. No response body is saved, printed or returned; no repository or account name
of a reported repository, nor a request URL for one, is written or printed (the log keeps the URL
template with the label in place of the id). An answer carrying any field beyond those approved stops
the run (exit 3): apply the hold procedure in schedule/research-safety.md.

Refusals before any request: brief.md and this script not committed and unchanged; a disabled-* read
already in data/ (one read only); the clock or the label past 18 December 2026 (the gate's deadline:
after it LH063 releases with the question unknown).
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
import tempfile
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(STUDY))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from lh_fetch import UA, check  # noqa: E402

# As collect.py: SHA-256 of each repository id exactly as Malspark's table gives it, in table order.
HASHES = {
    "R1": "7ff3464e8f09ce2b3a3c60c52e3466ba313979201a70d342285d435d343bd6aa",
    "R2": "0f44d686556bba04f561a734163b9029fe1f0be9ee3b4555c2060a14cd75a7c0",
    "R3": "a96923d2c5d001dc996b7d195d9dd064084a81a0d729f4802c35094bf2876510",
    "R4": "e5a39bd558c503517b80b72b92bd755efbec3793e36858f383ca9e47b434ffef",
    "R5": "42375ef8d3c071b3899e1a728847d717ffd841d91d55e83ff46a5b14b96fb1e1",
}
ACCOUNT_GROUP = {"R1": "A", "R2": "A", "R3": "B", "R4": "B", "R5": "B"}
MALSPARK_URL = "https://malspark.com/blog/malicious-gguf-models-hugging-face/"
BENIGN_ID = "openai-community/gpt2"
BENIGN_1DEC = {"downloads_30d": 30356318, "downloads_all_time": 992868528, "read_utc": "2026-12-01T12:32:34Z"}
API_BASE = "https://huggingface.co/api/models/%s?"
REPORTED_FIELDS = ("disabled",)                      # the only field ever requested for R1 to R5
BENIGN_FIELDS = ("downloads", "downloadsAllTime")    # the benign repository's counter read only
APPROVED_REPORTED = {"_id", "id", "disabled"}        # _id and id are checked, never kept
APPROVED_BENIGN = {"_id", "id", "downloads", "downloadsAllTime"}
MAX_GETS = 7          # S1, five `disabled` reads, one benign counter read; nothing spare, no retry
MAX_BODY = 4096
TIMEOUT = 30
DEADLINE = datetime.datetime(2026, 12, 18, 23, 59, 59, tzinfo=datetime.timezone.utc)
LABEL_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{6}Z")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # a 3xx is recorded as answered, never followed


OPENER = urllib.request.build_opener(NoRedirect())


def _open(req):
    return OPENER.open(req, timeout=TIMEOUT)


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
    """One gated GET (strict, recurring robots mode), as collect.py. Returns (status or error class, bytes,
    sha256, body held in memory only, robots summary, start, finish). Never raises with the URL."""
    ok, info = check(url)
    info = dict(info, allowed=ok)
    t0 = now()
    if not ok:
        return "not fetched (robots)", 0, "", None, robots_summary(info), t0, now()
    budget.spend()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json, text/html"})
    try:
        resp = _open(req)
    except urllib.error.HTTPError as e:
        resp = e
    except Exception as e:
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
    """As collect.py: the five repository ids from Malspark's table, in order; never printed or written."""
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


def api_url(rid, fields, reported):
    """The model-information URL. For a reported repository only ("disabled",) is accepted."""
    fields = tuple(fields)
    if reported and fields != REPORTED_FIELDS:
        raise ValueError("refused: a reported repository may be asked only for expand[]=disabled")
    if not reported and fields != BENIGN_FIELDS:
        raise ValueError("refused: the benign repository is asked only for its two counters")
    q = "&".join("expand%5B%5D=" + urllib.parse.quote(f, safe="") for f in fields)
    return API_BASE % urllib.parse.quote(rid, safe="/") + q


URL_TEMPLATE_REPORTED = "https://huggingface.co/api/models/<label>?expand%5B%5D=disabled"


def parse(body, approved):
    if len(body) > MAX_BODY:
        return None, "answer larger than %d bytes" % MAX_BODY
    try:
        d = json.loads(body.decode("utf-8"))
    except Exception:
        return None, "answer not JSON"
    if not isinstance(d, dict):
        return None, "answer not a JSON object"
    extra = set(d) - approved
    if extra:
        return None, "%d field(s) beyond the approved fields" % len(extra)
    return d, None


def int_or_none(v):
    return v if isinstance(v, int) and not isinstance(v, bool) else None


def disabled_class(status, value):
    if status != 200:
        return "missing (non-200 answer: not removal, not disabled)"
    if value is True:
        return "answered 200; disabled true"
    if value is False:
        return "answered 200; disabled false"
    return "missing (200 without a boolean disabled value)"


def run(label, outdir, hashes, malspark_url):
    """The read itself. Returns an exit code. Writes disabled.json and read_log.json to outdir."""
    os.makedirs(outdir, exist_ok=False)
    budget = Budget()
    log, results = [], {}
    meta = {"mode": "amendment-1 disabled read (post hoc)", "read_label": label,
            "provider": os.environ.get("LIGHTHOUSE_PROVIDER"), "user_agent": UA,
            "script_sha256": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(),
            "fields_requested": {"R1-R5": list(REPORTED_FIELDS), BENIGN_ID: list(BENIGN_FIELDS)}}

    st, n, h, body, rob, t0, t1 = get(malspark_url, budget)
    log.append({"label": "S1", "url": malspark_url, "start_utc": t0, "finish_utc": t1, "status": st,
                "bytes": n, "sha256": h, "body_kept": "no: names are read in memory only (brief, Names)",
                "robots": rob})
    names = names_from_malspark(body) if st == 200 and body else []
    body = None
    ok = len(names) == 5 and all(sha(names[i]) == hashes["R%d" % (i + 1)] for i in range(5))
    print("S1 status %s; names found %d; all five match committed hashes: %s" % (st, len(names), ok))
    targets = [("R%d" % (i + 1), names[i], hashes["R%d" % (i + 1)]) for i in range(5)] if ok else []
    names = None
    if not ok:
        for i in range(5):
            lab = "R%d" % (i + 1)
            results[lab] = {"label": lab, "account_group": ACCOUNT_GROUP[lab], "sha256_of_id": hashes[lab],
                            "status": None, "disabled": None,
                            "class": "missing (names unavailable or not matching; no request made)"}
        meta["names_aborted"] = True

    stop = None
    for lab, rid, hsh in targets:
        url = api_url(rid, REPORTED_FIELDS, reported=True)
        rid = None
        st, n, h, body, rob, t0, t1 = get(url, budget)
        url = None
        rec = {"label": lab, "account_group": ACCOUNT_GROUP[lab], "sha256_of_id": hsh, "status": st,
               "read_utc": t0, "bytes": n, "body_sha256": h, "disabled": None}
        if st == 200 and body is not None:
            d, problem = parse(body, APPROVED_REPORTED)
            if problem:
                rec["class"] = "stopped: " + problem
                stop = problem
            else:
                v = d.get("disabled")
                rec["disabled"] = v if isinstance(v, bool) else None
                rec["disabled_present"] = "disabled" in d
                rec["id_matches_hash"] = isinstance(d.get("id"), str) and sha(d["id"]) == hsh
        body = None
        rec.setdefault("class", disabled_class(st, rec["disabled"]))
        results[lab] = rec
        log.append({"label": lab, "url_template": URL_TEMPLATE_REPORTED.replace("<label>", "<" + lab + ">"),
                    "start_utc": t0, "finish_utc": t1, "status": st, "bytes": n, "sha256": h,
                    "body_kept": "no: never kept (brief, Collection; amendment 1)", "robots": rob})
        print("%s status %s; disabled %s; %s" % (lab, st, json.dumps(rec["disabled"]), rec["class"]))
        if stop:
            break

    benign = None
    if not stop:
        url = api_url(BENIGN_ID, BENIGN_FIELDS, reported=False)
        st, n, h, body, rob, t0, t1 = get(url, budget)
        benign = {"label": "BENIGN", "repository": BENIGN_ID, "status": st, "read_utc": t0, "bytes": n,
                  "body_sha256": h, "downloads_30d": None, "downloads_all_time": None, "baseline_1_december": BENIGN_1DEC}
        if st == 200 and body is not None:
            d, problem = parse(body, APPROVED_BENIGN)
            if problem:
                benign["class"] = "stopped: " + problem
                stop = problem
            else:
                benign["downloads_30d"] = int_or_none(d.get("downloads"))
                benign["downloads_all_time"] = int_or_none(d.get("downloadsAllTime"))
                benign["id_matches"] = d.get("id") == BENIGN_ID
        body = None
        at = benign["downloads_all_time"]
        if "class" not in benign:
            if at is None:
                benign["class"] = "missing (no all-time value)"
            else:
                benign["all_time_change_since_1_december"] = at - BENIGN_1DEC["downloads_all_time"]
                benign["class"] = "all-time moved" if at != BENIGN_1DEC["downloads_all_time"] else "all-time not moved"
        log.append({"label": "BENIGN", "url": url, "start_utc": t0, "finish_utc": t1, "status": st, "bytes": n,
                    "sha256": h, "body_kept": "no: derived counts only", "robots": rob})
        print("BENIGN status %s; 30-day %s; all-time %s; %s" % (st, benign["downloads_30d"], at, benign["class"]))

    meta["gets"] = budget.n
    json.dump(dict(meta, log=log), open(os.path.join(outdir, "read_log.json"), "w"), indent=1)
    json.dump(dict(meta, disabled=results, benign=benign), open(os.path.join(outdir, "disabled.json"), "w"), indent=1)
    print("GETs made: %d of at most %d; written to %s" % (budget.n, MAX_GETS,
          os.path.relpath(outdir, ROOT) if outdir.startswith(ROOT) else outdir))
    if stop:
        print("STOP: an answer carried more than the approved fields; collection stops. "
              "Apply the hold procedure in schedule/research-safety.md.")
        return 3
    return 2 if meta.get("names_aborted") else 0


def committed():
    rel = [os.path.relpath(os.path.join(STUDY, "brief.md"), ROOT), os.path.relpath(os.path.abspath(__file__), ROOT)]
    try:
        for r in rel:
            if subprocess.run(["git", "-C", ROOT, "ls-files", "--error-unmatch", r], capture_output=True).returncode:
                return False
        return subprocess.run(["git", "-C", ROOT, "diff", "--quiet", "HEAD", "--"] + rel).returncode == 0
    except Exception:
        return False


def preflight(label, data_dir, clock):
    """Reasons to refuse before any request, or None."""
    if not LABEL_RE.fullmatch(label or ""):
        return "label must look like 2026-12-16T141000Z"
    when = datetime.datetime.strptime(label, "%Y-%m-%dT%H%M%SZ").replace(tzinfo=datetime.timezone.utc)
    if when > DEADLINE or clock > DEADLINE:
        return "past the gate's deadline (18 December 2026): no read; LH063 releases with the question unknown"
    if abs((clock - when).total_seconds()) > 3600:
        return "the label must be this run's UTC time, within an hour of the clock"
    if os.path.isdir(data_dir) and any(x.startswith("disabled-") for x in os.listdir(data_dir)):
        return "a disabled-* read is already in data/: the amendment allows one read only"
    return None


def self_test(out):
    """Offline: robots check and HTTP replaced by stubs; any real network call fails the test."""
    global check, _open, OPENER
    fails = []

    def t(name, cond):
        print(("ok   " if cond else "FAIL ") + name)
        if not cond:
            fails.append(name)

    real = (check, _open, OPENER)

    class Blocked(urllib.request.OpenerDirector):
        def open(self, *a, **k):
            raise AssertionError("network used in self-test")
    OPENER = Blocked()
    fake = ["fake-acct-a/model-one", "fake-acct-a/model-two", "fake-acct-b/m3", "fake-acct-b/m4", "fake-acct-b/m5"]
    hashes = {"R%d" % (i + 1): sha(fake[i]) for i in range(5)}
    page = ("<html><table><tr><th>Repository</th><th>Downloads</th></tr>" +
            "".join("<tr><td><code>%s</code></td><td>1</td></tr>" % f for f in fake) + "</table></html>").encode()
    fake_ms = "https://malspark.test/post"
    seen = []

    class Resp:
        def __init__(self, status, body):
            self.status, self._b = status, body

        def read(self, n):
            return self._b

        def close(self):
            pass

    def make_open(answers):
        def o(req):
            u = req.full_url
            seen.append(u)
            if u == fake_ms:
                return Resp(200, page)
            for i, f in enumerate(fake):
                if "/" + f + "?" in u:
                    a = answers[i]
                    if isinstance(a, int):
                        raise urllib.error.HTTPError(u, a, "x", {}, None)
                    return Resp(200, json.dumps(dict({"_id": "x", "id": f}, **a)).encode())
            if BENIGN_ID in u:
                return Resp(200, json.dumps({"_id": "x", "id": BENIGN_ID, "downloads": 1, "downloadsAllTime": answers[5]}).encode())
            raise AssertionError("unexpected URL")
        return o

    check = lambda url, access=None: (True, {"access": "recurring", "decided_by": "*", "rule": "Allow: /"})  # noqa: E731
    try:
        # 1. mixed outcome, with 404, 401 and 429 as missing; gpt2 moved
        _open = make_open([{"disabled": True}, {"disabled": False}, 404, 401, 429, 992868600])
        d1 = os.path.join(out, "disabled-T1")
        rc = run("2026-12-16T000000Z", d1, hashes, fake_ms)
        res = json.load(open(os.path.join(d1, "disabled.json")))
        t("mixed run exits 0", rc == 0)
        t("at most 7 GETs, exactly 7 here", res["gets"] == 7 and len(seen) == 7)
        t("R1 true, R2 false", res["disabled"]["R1"]["disabled"] is True and res["disabled"]["R2"]["disabled"] is False)
        t("404/401/429 are missing, disabled null", all(res["disabled"][r]["disabled"] is None and
          res["disabled"][r]["class"].startswith("missing") for r in ("R3", "R4", "R5")))
        t("gpt2 moved by 72", res["benign"]["all_time_change_since_1_december"] == 72 and res["benign"]["class"] == "all-time moved")
        t("R URLs ask only for disabled", all(("downloads" not in u) for u in seen if any(f in u for f in fake)))
        t("benign URL asks only for its counters", any(BENIGN_ID in u and "downloadsAllTime" in u and "disabled" not in u for u in seen))
        blob = open(os.path.join(d1, "disabled.json")).read() + open(os.path.join(d1, "read_log.json")).read()
        t("no name written", not any(f in blob for f in fake + ["fake-acct"]))
        # 2. an extra field stops the run before the benign read
        seen.clear()
        _open = make_open([{"disabled": False, "downloads": 5}, {}, {}, {}, {}, 1])
        d2 = os.path.join(out, "disabled-T2")
        rc = run("2026-12-16T000000Z", d2, hashes, fake_ms)
        t("extra field (downloads) in an R answer stops, exit 3", rc == 3 and len(seen) == 2)
        # 3. names not matching: no request to Hugging Face for R1-R5
        seen.clear()
        _open = make_open([{"disabled": True}] * 5 + [992868528])
        d3 = os.path.join(out, "disabled-T3")
        bad = dict(hashes, R3="0" * 64)
        rc = run("2026-12-16T000000Z", d3, bad, fake_ms)
        res = json.load(open(os.path.join(d3, "disabled.json")))
        t("name mismatch: exit 2, no R request, benign read still made",
          rc == 2 and not any(any(f in u for f in fake) for u in seen) and res["benign"]["class"] == "all-time not moved")
        # 4. disabled absent from a 200 answer is missing, not false
        _open = make_open([{}] * 5 + [992868528])
        d4 = os.path.join(out, "disabled-T4")
        run("2026-12-16T000000Z", d4, hashes, fake_ms)
        res = json.load(open(os.path.join(d4, "disabled.json")))
        t("absent disabled is missing, not false", res["disabled"]["R1"]["disabled"] is None and
          res["disabled"]["R1"]["class"].startswith("missing"))
        # 5. robots refusal is missing and spends no GET
        check = lambda url, access=None: (False, {"reason": "stub refusal"})  # noqa: E731
        seen.clear()
        d5 = os.path.join(out, "disabled-T5")
        rc = run("2026-12-16T000000Z", d5, hashes, fake_ms)
        res = json.load(open(os.path.join(d5, "disabled.json")))
        t("robots refusal: nothing requested, all missing", not seen and res["gets"] == 0 and rc == 2)
        # 6. URL builder refuses any other field
        for flds, rep in ((("downloads",), True), (("disabled", "downloads"), True), (("disabled",), False)):
            try:
                api_url("x/y", flds, rep)
                t("refuses %s for %s" % (flds, "reported" if rep else "benign"), False)
            except ValueError:
                t("refuses %s for %s" % (flds, "reported" if rep else "benign"), True)
        # 7. preflight
        dd = os.path.join(out, "data")
        os.makedirs(dd)
        c = datetime.datetime(2026, 12, 16, 14, 12, tzinfo=datetime.timezone.utc)
        t("preflight passes in time", preflight("2026-12-16T141000Z", dd, c) is None)
        t("preflight refuses a bad label", preflight("today", dd, c) is not None)
        t("preflight refuses a label far from the clock", preflight("2026-12-01T141000Z", dd, c) is not None)
        t("preflight refuses after 18 December", preflight("2026-12-19T000100Z", dd, c) is not None and
          preflight("2026-12-18T235900Z", dd, datetime.datetime(2026, 12, 19, 0, 1, tzinfo=datetime.timezone.utc)) is not None)
        os.makedirs(os.path.join(dd, "disabled-2026-12-16T141000Z"))
        t("preflight refuses a second read", preflight("2026-12-16T141000Z", dd, c) is not None)
    finally:
        check, _open, OPENER = real
    print("self-test: %d failure(s); no network request made" % len(fails))
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description="LH063 amendment 1: one read of `disabled` (see module docstring)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--read", metavar="UTC_LABEL", help="make the one read, e.g. --read 2026-12-16T141000Z")
    g.add_argument("--self-test", action="store_true", help="offline test; no network request")
    ap.add_argument("--out", help="--self-test only: where its test output goes (default: a temporary directory)")
    a = ap.parse_args()
    if a.self_test:
        if a.out:
            out = os.path.join(os.path.abspath(a.out), "selftest-" + datetime.datetime.now(
                datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%f"))
            os.makedirs(out)
            return self_test(out)
        with tempfile.TemporaryDirectory() as out:
            return self_test(out)
    if os.environ.get("LIGHTHOUSE_PROVIDER") != "anthropic":
        print("set LIGHTHOUSE_PROVIDER=anthropic (or the provider running this read) and run again")
        return 1
    data_dir = os.path.join(STUDY, "data")
    why = preflight(a.read, data_dir, datetime.datetime.now(datetime.timezone.utc))
    if why:
        print(why + "; nothing requested")
        return 1
    if not committed():
        print("brief.md (with amendment 1) and collect_disabled.py must be committed and unchanged; nothing requested")
        return 1
    return run(a.read, os.path.join(data_dir, "disabled-" + a.read), HASHES, MALSPARK_URL)


if __name__ == "__main__":
    sys.exit(main())
