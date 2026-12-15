#!/usr/bin/env python3
"""LH063 amendment 2 (fixed 15 December 2026, post hoc): one read of Hugging Face's two download-counter
fields for the five reported repositories, on or after 7 January 2027, and one read of the same two fields
for the benign instrument repository (brief.md, "Amendment 2"; proposals.md P-0078, agreed by the keeper
on 15 December 2026).

  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH063/scripts/collect_window.py --read <UTC label>
        the one read; <UTC label> is the run's label, e.g. 2027-01-07T141000Z; writes
        studies/LH063/data/window-<label>/ (window.json, read_log.json)
  python3 -I studies/LH063/scripts/collect_window.py --self-test [--out <dir>]
        offline test of the whole path with stubbed robots and HTTP: no network request is made

The read makes at most 7 GETs, each through the robots gate (scripts/lh_fetch.py, strict mode, as
collect.py): one of Malspark's page (S1) to read the five ids in memory and check them against the
committed hashes; one per repository, R1 to R5, to the model-information call asking ONLY for
`downloads` and `downloadsAllTime`, exactly as the 14 daily reads did; one to the same call, same two
fields, for openai-community/gpt2. Never any other field: the URL is built from the two fixed fields and
refused otherwise. No retry, no redirect followed, no token.

What it keeps: per label, the HTTP status, UTC time, the two counters (null when missing), whether the
answer's id matches the hash, the byte count and the SHA-256 of the bytes received; the comparison of
each with its value at read 14 (14 December 2026), and for gpt2 with its read of 15 December. No response
body is saved, printed or returned; no repository or account name of a reported repository, nor a request
URL for one, is written or printed (the log keeps the URL template with the label in place of the id). An
answer carrying any field beyond those approved stops the run (exit 3): apply the hold procedure in
schedule/research-safety.md.

Refusals before any request: brief.md and this script not committed and unchanged; a window-* read already
in data/ (one read only); the label or clock before 7 January 2027 00:00 UTC or after 14 January 2027
23:59:59 UTC (amendment 2's window).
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
# Each repository's two fields at read 14, 14 December 2026 (tables/tabulate.out; equal at every 200 answer).
READ14 = {"R1": 2236, "R2": 1257, "R3": 389, "R4": 191, "R5": 148}
READ14_UTC = "2026-12-14T14:11:24Z"
MALSPARK_URL = "https://malspark.com/blog/malicious-gguf-models-hugging-face/"
BENIGN_ID = "openai-community/gpt2"
BENIGN_15DEC = {"downloads_30d": 30770515, "downloads_all_time": 1007337786, "read_utc": "2026-12-15T14:12:26Z"}
API_BASE = "https://huggingface.co/api/models/%s?"
FIELDS = ("downloads", "downloadsAllTime")           # the only fields ever requested, for any repository
APPROVED = {"_id", "id", "downloads", "downloadsAllTime"}   # _id and id are checked, never kept
MAX_GETS = 7          # S1, five counter reads, one benign counter read; nothing spare, no retry
MAX_BODY = 4096
TIMEOUT = 30
WINDOW_OPEN = datetime.datetime(2027, 1, 7, 0, 0, 0, tzinfo=datetime.timezone.utc)
WINDOW_CLOSE = datetime.datetime(2027, 1, 14, 23, 59, 59, tzinfo=datetime.timezone.utc)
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


def api_url(rid, fields):
    """The model-information URL. Only the two counter fields are ever accepted, for any repository."""
    if tuple(fields) != FIELDS:
        raise ValueError("refused: only expand[]=downloads&expand[]=downloadsAllTime may be requested")
    q = "&".join("expand%5B%5D=" + urllib.parse.quote(f, safe="") for f in fields)
    return API_BASE % urllib.parse.quote(rid, safe="/") + q


URL_TEMPLATE_REPORTED = "https://huggingface.co/api/models/<label>?expand%5B%5D=downloads&expand%5B%5D=downloadsAllTime"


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


def counter_class(status, d30, at, before):
    """Amendment 2's classes for a reported repository at this read, fixed before the read."""
    if status != 200:
        return "missing (non-200 answer: not removal, not zero)"
    if d30 is None or at is None:
        return "missing (200 without both counter values as integers)"
    if at > before:
        return "all-time rose"
    if at == before and d30 == before:
        return "unchanged (both fields as at read 14)"
    if at == before and d30 == 0:
        return "30-day fell to 0 (all-time unchanged)"
    if at == before and 0 < d30 < before:
        return "30-day fell, not to 0 (all-time unchanged)"
    return "other (reported as answered, not interpreted)"


def run(label, outdir, hashes, malspark_url):
    """The read itself. Returns an exit code. Writes window.json and read_log.json to outdir."""
    os.makedirs(outdir, exist_ok=False)
    budget = Budget()
    log, results = [], {}
    meta = {"mode": "amendment-2 counter-window read (post hoc)", "read_label": label,
            "provider": os.environ.get("LIGHTHOUSE_PROVIDER"), "user_agent": UA,
            "script_sha256": hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(),
            "fields_requested": {"R1-R5": list(FIELDS), BENIGN_ID: list(FIELDS)},
            "read_14": {"utc": READ14_UTC, "value_both_fields": READ14}}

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
                            "status": None, "downloads_30d": None, "downloads_all_time": None,
                            "class": "missing (names unavailable or not matching; no request made)"}
        meta["names_aborted"] = True

    stop = None
    for lab, rid, hsh in targets:
        url = api_url(rid, FIELDS)
        rid = None
        st, n, h, body, rob, t0, t1 = get(url, budget)
        url = None
        rec = {"label": lab, "account_group": ACCOUNT_GROUP[lab], "sha256_of_id": hsh, "status": st,
               "read_utc": t0, "bytes": n, "body_sha256": h, "downloads_30d": None, "downloads_all_time": None,
               "read_14_value": READ14[lab]}
        if st == 200 and body is not None:
            d, problem = parse(body, APPROVED)
            if problem:
                rec["class"] = "stopped: " + problem
                stop = problem
            else:
                rec["downloads_30d"] = int_or_none(d.get("downloads"))
                rec["downloads_all_time"] = int_or_none(d.get("downloadsAllTime"))
                rec["id_matches_hash"] = isinstance(d.get("id"), str) and sha(d["id"]) == hsh
        body = None
        rec.setdefault("class", counter_class(st, rec["downloads_30d"], rec["downloads_all_time"], READ14[lab]))
        if rec["downloads_all_time"] is not None:
            rec["all_time_change_since_read_14"] = rec["downloads_all_time"] - READ14[lab]
        if rec["downloads_30d"] is not None:
            rec["thirty_day_minus_read_14"] = rec["downloads_30d"] - READ14[lab]
        results[lab] = rec
        log.append({"label": lab, "url_template": URL_TEMPLATE_REPORTED.replace("<label>", "<" + lab + ">"),
                    "start_utc": t0, "finish_utc": t1, "status": st, "bytes": n, "sha256": h,
                    "body_kept": "no: never kept (brief, Collection; amendment 2)", "robots": rob})
        print("%s status %s; 30-day %s; all-time %s; %s" % (lab, st, json.dumps(rec["downloads_30d"]),
              json.dumps(rec["downloads_all_time"]), rec["class"]))
        if stop:
            break

    sums = None
    if not stop and len(results) == 5 and all(r["downloads_30d"] is not None and r["downloads_all_time"] is not None
                                              for r in results.values()):
        sums = {"five_30d": sum(r["downloads_30d"] for r in results.values()),
                "five_all_time": sum(r["downloads_all_time"] for r in results.values()),
                "read_14_five": sum(READ14.values())}
    else:
        sums = "not formed: a repository is missing a value at this read"

    benign = None
    if not stop:
        url = api_url(BENIGN_ID, FIELDS)
        st, n, h, body, rob, t0, t1 = get(url, budget)
        benign = {"label": "BENIGN", "repository": BENIGN_ID, "status": st, "read_utc": t0, "bytes": n,
                  "body_sha256": h, "downloads_30d": None, "downloads_all_time": None,
                  "baseline_15_december": BENIGN_15DEC}
        if st == 200 and body is not None:
            d, problem = parse(body, APPROVED)
            if problem:
                benign["class"] = "stopped: " + problem
                stop = problem
            else:
                benign["downloads_30d"] = int_or_none(d.get("downloads"))
                benign["downloads_all_time"] = int_or_none(d.get("downloadsAllTime"))
                benign["id_matches"] = d.get("id") == BENIGN_ID
        body = None
        d30 = benign["downloads_30d"]
        if "class" not in benign:
            if d30 is None:
                benign["class"] = "missing (no 30-day value)"
            else:
                benign["thirty_day_change_since_15_december"] = d30 - BENIGN_15DEC["downloads_30d"]
                benign["class"] = "30-day changed" if d30 != BENIGN_15DEC["downloads_30d"] else "30-day unchanged"
            if benign["downloads_all_time"] is not None:
                benign["all_time_change_since_15_december"] = benign["downloads_all_time"] - BENIGN_15DEC["downloads_all_time"]
        log.append({"label": "BENIGN", "url": url, "start_utc": t0, "finish_utc": t1, "status": st, "bytes": n,
                    "sha256": h, "body_kept": "no: derived counts only", "robots": rob})
        print("BENIGN status %s; 30-day %s; all-time %s; %s" % (st, d30, benign["downloads_all_time"], benign["class"]))

    meta["gets"] = budget.n
    json.dump(dict(meta, log=log), open(os.path.join(outdir, "read_log.json"), "w"), indent=1)
    json.dump(dict(meta, counters=results, five_sums=sums, benign=benign),
              open(os.path.join(outdir, "window.json"), "w"), indent=1)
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
        return "label must look like 2027-01-07T141000Z"
    when = datetime.datetime.strptime(label, "%Y-%m-%dT%H%M%SZ").replace(tzinfo=datetime.timezone.utc)
    if when < WINDOW_OPEN or clock < WINDOW_OPEN:
        return "before 7 January 2027 00:00 UTC (amendment 2's window opens then)"
    if when > WINDOW_CLOSE or clock > WINDOW_CLOSE:
        return "past 14 January 2027 (amendment 2's window): no read; the question stays unknown"
    if abs((clock - when).total_seconds()) > 3600:
        return "the label must be this run's UTC time, within an hour of the clock"
    if os.path.isdir(data_dir) and any(x.startswith("window-") for x in os.listdir(data_dir)):
        return "a window-* read is already in data/: the amendment allows one read only"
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
                return Resp(200, json.dumps({"_id": "x", "id": BENIGN_ID, "downloads": answers[5],
                                             "downloadsAllTime": 1007337786 + 5}).encode())
            raise AssertionError("unexpected URL")
        return o

    def c(d30, at):
        return {"downloads": d30, "downloadsAllTime": at}

    check = lambda url, access=None: (True, {"access": "recurring", "decided_by": "*", "rule": "Allow: /"})  # noqa: E731
    try:
        # 1. one of each class; gpt2 30-day changed
        _open = make_open([c(2236, 2236), c(0, 1257), c(100, 389), c(5, 200), 401, 30000000])
        d1 = os.path.join(out, "window-T1")
        rc = run("2027-01-07T000000Z", d1, hashes, fake_ms)
        res = json.load(open(os.path.join(d1, "window.json")))
        k = {r: res["counters"][r]["class"] for r in res["counters"]}
        t("run exits 0", rc == 0)
        t("at most 7 GETs, exactly 7 here", res["gets"] == 7 and len(seen) == 7)
        t("R1 unchanged", k["R1"].startswith("unchanged"))
        t("R2 30-day fell to 0", k["R2"].startswith("30-day fell to 0"))
        t("R3 30-day fell, not to 0", k["R3"].startswith("30-day fell, not to 0"))
        t("R4 all-time rose, +9", k["R4"] == "all-time rose" and res["counters"]["R4"]["all_time_change_since_read_14"] == 9)
        t("R5 401 is missing, values null", k["R5"].startswith("missing") and res["counters"]["R5"]["downloads_30d"] is None)
        t("five sums not formed with one missing", isinstance(res["five_sums"], str))
        t("gpt2 30-day changed", res["benign"]["class"] == "30-day changed" and
          res["benign"]["thirty_day_change_since_15_december"] == 30000000 - 30770515)
        t("every URL asks only for the two counters",
          all(("downloads" in u and "downloadsAllTime" in u and "disabled" not in u) for u in seen if "api/models" in u))
        blob = open(os.path.join(d1, "window.json")).read() + open(os.path.join(d1, "read_log.json")).read()
        t("no name written", not any(f in blob for f in fake + ["fake-acct"]))
        # 2. all unchanged; sums formed; gpt2 30-day unchanged
        seen.clear()
        _open = make_open([c(v, v) for v in READ14.values()] + [30770515])
        d2 = os.path.join(out, "window-T2")
        rc = run("2027-01-07T000000Z", d2, hashes, fake_ms)
        res = json.load(open(os.path.join(d2, "window.json")))
        t("five sums formed, 4221 both", res["five_sums"] == {"five_30d": 4221, "five_all_time": 4221, "read_14_five": 4221})
        t("gpt2 30-day unchanged", res["benign"]["class"] == "30-day unchanged")
        # 3. an extra field stops the run
        seen.clear()
        _open = make_open([dict(c(1, 2236), disabled=True), {}, {}, {}, {}, 1])
        d3 = os.path.join(out, "window-T3")
        rc = run("2027-01-07T000000Z", d3, hashes, fake_ms)
        t("extra field (disabled) in an answer stops, exit 3", rc == 3 and len(seen) == 2)
        # 4. names not matching: no request for R1-R5
        seen.clear()
        _open = make_open([c(0, 1)] * 5 + [1])
        d4 = os.path.join(out, "window-T4")
        rc = run("2027-01-07T000000Z", d4, dict(hashes, R3="0" * 64), fake_ms)
        res = json.load(open(os.path.join(d4, "window.json")))
        t("name mismatch: exit 2, no R request, benign read made",
          rc == 2 and not any(any(f in u for f in fake) for u in seen) and res["benign"]["status"] == 200)
        # 5. a 200 without integer fields is missing, not zero; a smaller all-time is 'other'
        _open = make_open([{}, c("7", 1257), c(389, 300), c(500, 191), c(0, 148), 1])
        d5 = os.path.join(out, "window-T5")
        run("2027-01-07T000000Z", d5, hashes, fake_ms)
        res = json.load(open(os.path.join(d5, "window.json")))
        k = {r: res["counters"][r]["class"] for r in res["counters"]}
        t("absent fields missing", k["R1"].startswith("missing") and k["R2"].startswith("missing"))
        t("all-time fell is other", k["R3"].startswith("other"))
        t("30-day above all-time is other", k["R4"].startswith("other"))
        # 6. robots refusal spends no GET
        check = lambda url, access=None: (False, {"reason": "stub refusal"})  # noqa: E731
        seen.clear()
        d6 = os.path.join(out, "window-T6")
        rc = run("2027-01-07T000000Z", d6, hashes, fake_ms)
        res = json.load(open(os.path.join(d6, "window.json")))
        t("robots refusal: nothing requested, all missing", not seen and res["gets"] == 0 and rc == 2)
        # 7. URL builder refuses any other field set
        for flds in (("downloads",), ("disabled",), ("downloads", "downloadsAllTime", "disabled")):
            try:
                api_url("x/y", flds)
                t("refuses %s" % (flds,), False)
            except ValueError:
                t("refuses %s" % (flds,), True)
        # 8. preflight
        dd = os.path.join(out, "data")
        os.makedirs(dd)
        ck = datetime.datetime(2027, 1, 7, 14, 12, tzinfo=datetime.timezone.utc)
        t("preflight passes in the window", preflight("2027-01-07T141000Z", dd, ck) is None)
        t("preflight refuses a bad label", preflight("today", dd, ck) is not None)
        t("preflight refuses before 7 January", preflight("2027-01-06T235900Z", dd,
          datetime.datetime(2027, 1, 6, 23, 59, tzinfo=datetime.timezone.utc)) is not None)
        t("preflight refuses after 14 January", preflight("2027-01-15T000100Z", dd,
          datetime.datetime(2027, 1, 15, 0, 1, tzinfo=datetime.timezone.utc)) is not None)
        t("preflight refuses a label far from the clock", preflight("2027-01-08T141000Z", dd, ck) is not None)
        os.makedirs(os.path.join(dd, "window-2027-01-07T141000Z"))
        t("preflight refuses a second read", preflight("2027-01-07T141000Z", dd, ck) is not None)
    finally:
        check, _open, OPENER = real
    print("self-test: %d failure(s); no network request made" % len(fails))
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description="LH063 amendment 2: one counter-window read (see module docstring)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--read", metavar="UTC_LABEL", help="make the one read, e.g. --read 2027-01-07T141000Z")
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
        print("brief.md (with amendment 2) and collect_window.py must be committed and unchanged; nothing requested")
        return 1
    return run(a.read, os.path.join(data_dir, "window-" + a.read), HASHES, MALSPARK_URL)


if __name__ == "__main__":
    sys.exit(main())
