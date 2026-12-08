"""LH068 collector (protocol 0.1). One poll per scheduled run, with python3 -I.

    LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH068/scripts/collect.py --read <UTC label> [--work <dir>]

Steps (brief, "Sources, reads and clocks"):
 1. One GET of OSV's npm export (npm/all.zip) through the robots gate, into a work
    directory outside the repository (default $TMPDIR/lh068-<label>), deleted at the end.
    Its status, size, sha256 and generation headers are logged. The export body is never kept.
 2. Every npm MAL- record is counted. A record *qualifies* if it is not withdrawn, its OSV
    `published` falls in [CUT, END], and its text, normalised as LH041's was, matches a term in
    TERMS (LH041's lineage markers plus two generic worm terms). Only derived fields of
    qualifying records are kept, one row per (record, npm package) (id, package as OSV prints it,
    that package's versions, clocks, origin sources, which term labels matched); no record text.
 3. *Active* packages: those with a qualifying record published within ACTIVE_DAYS before the
    poll began, newest first, at most PACKUMENT_CEILING.
 4. For each active package, one GET of its npm packument (registry.npmjs.org) through the
    robots gate. Parsed in memory only. Kept per package: status, read time, size, sha256 of the
    bytes; for each version in its qualifying records: registry time, whether still listed,
    whether its version document survives, its publisher (`_npmUser`) as a read-local code, and
    whether it carries an attestation, whether its document names a trusted publisher (a boolean
    only), and whether its publisher is a current maintainer of the package (a boolean computed in
    memory); the package's current maintainers as read-local codes; whether it is a registry
    placeholder (every listed version ends "-security"). At the first wall (401, 403 or 429) from
    the registry, the poll's remaining packument reads stop and are logged unread.
 5. Read-local codes: every maintainer and publisher name met in this poll is hashed with SHA-256
    and a random salt drawn for this poll and held only in memory (never written, printed or
    passed on); the hashes are sorted and numbered, maintainers as m0001, m0002, ... and
    publishers separately as p0001, p0002, ..., and only the numbers are kept. The two numberings
    are independent. The tabulator links publisher codes across polls only through the same
    (package, version) seen in both.
No tarball, script or package code is fetched, installed or run. No key, token or account is used.
Writes data/<label>/: meta.json, requests.csv, qualifying.csv, npm-extract.jsonl.gz.
"""
import argparse, csv, gzip, hashlib, json, os, re, shutil, sys, time, urllib.error, urllib.parse, urllib.request, zipfile
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "studies", "LH041", "scripts"))
import waves as lh041_waves  # noqa: E402  LH041's lineage markers, reused unchanged (brief, overlap)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from lh_fetch import check as robots_check, urlopen as gated_urlopen, NotFetched, UA  # noqa: E402

EXPORT = "https://osv-vulnerabilities.storage.googleapis.com/npm/all.zip"
CUT = "2026-12-08T15:00:00Z"   # records published before this instant never qualify (brief, population)
END = "2027-03-31T23:59:59Z"
ACTIVE_DAYS = 21
PACKUMENT_CEILING = 3000
PACE = 0.3
GENERIC = [r"\bworm(s|able|like)?\b", r"self[- ]?(propagat|replicat|spread)"]
TERMS = [("lineage:" + m, m) for m in lh041_waves.LINEAGE] + [("generic:" + m, m) for m in GENERIC]


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_t(s):
    if not s:
        return None
    s = s.strip().replace("Z", "+00:00")
    if "." in s:  # trim fractional seconds of any length
        head, tail = s.split(".", 1)
        tz = ""
        for sep in ("+", "-"):
            if sep in tail:
                i = tail.index(sep)
                tz = tail[i:]
                break
        s = head + tz
    try:
        t = datetime.fromisoformat(s)
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def norm(text):  # as LH041's collect.norm
    t = text.lower()
    for a, b in (("[.]", "."), ("(.)", "."), ("[dot]", "."), ("(dot)", "."), ("hxxp", "http"), ("[:]", ":")):
        t = t.replace(a, b)
    return t


def matched_terms(text):
    t = norm(text)
    return [label for label, rx in TERMS if re.search(rx, t)]


class Log:
    def __init__(self, path):
        self.f = open(path, "a", newline="")
        self.w = csv.writer(self.f)
        if self.f.tell() == 0:
            self.w.writerow(["url", "read_utc", "status", "bytes", "sha256", "note"])

    def row(self, *r):
        self.w.writerow(r)
        self.f.flush()


def get(url, log, retries=1, note=""):
    hdr = {"User-Agent": UA, "Accept-Encoding": "gzip"}
    ok, info = robots_check(url)
    if not ok:  # not requested: a missing reading, never a negative
        log.row(url, now(), "not fetched", 0, "", (note + "; " if note else "") + "%s (robots %s, status %s, group %s, rule %s)" % (
            info.get("reason"), info.get("robots_url"), info.get("robots_status"), info.get("decided_by", ""), info.get("rule", "")))
        return "not fetched", b"", {}
    for attempt in range(retries + 1):
        t = now()
        try:
            with gated_urlopen(urllib.request.Request(url, headers=hdr), timeout=120, check_redirects=True) as r:
                body = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    body = gzip.decompress(body)
                log.row(url, t, r.status, len(body), hashlib.sha256(body).hexdigest(), note)
                return r.status, body, dict(r.headers)
        except NotFetched as e:  # a redirect refused by robots.txt
            log.row(url, t, "not fetched", 0, "", note + "; redirect: " + str(e)[:200])
            return "not fetched", b"", {}
        except urllib.error.HTTPError as e:
            log.row(url, t, e.code, 0, "", note + ("; wall" if e.code in (401, 403, 429) else ""))
            if e.code in (404, 410, 401, 403, 429):  # a wall is seen, not worked around
                return e.code, b"", {}
        except Exception as e:
            log.row(url, t, "error:" + type(e).__name__, 0, "", note)
        time.sleep(2)
    return "unavailable", b"", {}


def select(zpath, cut, end):
    """Counts and the qualifying records' derived fields, from the export zip."""
    counts = {"mal_npm": 0, "mal_npm_published_in_window": 0, "qualifying": 0, "withdrawn_in_window": 0}
    q = []
    with zipfile.ZipFile(zpath) as z:
        for nm in z.namelist():
            if not os.path.basename(nm).startswith("MAL-"):
                continue
            raw = z.read(nm).decode("utf-8", "replace")
            try:
                rec = json.loads(raw)
            except ValueError:
                continue
            counts["mal_npm"] += 1
            pub = parse_t(rec.get("published"))
            if not pub or pub < cut or pub > end:
                continue
            counts["mal_npm_published_in_window"] += 1
            if rec.get("withdrawn"):
                counts["withdrawn_in_window"] += 1
                continue
            terms = matched_terms(raw)
            if not terms:
                continue
            aff = [a for a in (rec.get("affected") or []) if isinstance(a, dict)
                   and (a.get("package") or {}).get("ecosystem", "npm") == "npm"]
            byp = {}
            for a in aff:
                name = (a.get("package") or {}).get("name", "")
                name = name if isinstance(name, str) else ""
                e = byp.setdefault(name, {"versions": set(), "ranges": 0})
                e["versions"].update(v for v in (a.get("versions") or []) if isinstance(v, str))
                e["ranges"] |= int(bool(a.get("ranges")))
            if not byp:
                byp[""] = {"versions": set(), "ranges": 0}
            origins = (rec.get("database_specific") or {}).get("malicious-packages-origins") or []
            imps = sorted(o.get("import_time", "") for o in origins if isinstance(o, dict) and o.get("import_time"))
            for pkg, e in sorted(byp.items()):
                vers = sorted(e["versions"])
                q.append({"id": rec.get("id", ""), "package": pkg, "published": rec.get("published", ""),
                          "modified": rec.get("modified", ""), "n_versions": len(vers), "versions": vers,
                          "has_ranges": e["ranges"],
                          "origin_sources": ";".join(sorted({o.get("source", "") for o in origins if isinstance(o, dict)})),
                          "first_import": imps[0] if imps else "", "terms": ";".join(terms)})
            counts["qualifying"] += 1
    return counts, q


def code_names(names, salt, prefix):
    """Read-local codes: salted SHA-256 (salt in memory only), sorted, numbered with a prefix."""
    hs = {n: hashlib.sha256(salt + n.lower().encode("utf-8")).hexdigest() for n in names if isinstance(n, str) and n}
    order = sorted(set(hs.values()))
    num = {h: "%s%04d" % (prefix, i + 1) for i, h in enumerate(order)}
    return {n: num[h] for n, h in hs.items()}


def sname(x):
    return x if isinstance(x, str) and x else None


def extract(pkg, body, record_versions):
    """Parse a packument in memory; names are returned separately for coding, never kept."""
    d = json.loads(body)
    tm = d.get("time") or {}
    vs = d.get("versions") or {}
    listed = list(vs.keys())
    maint = sorted({sname(m.get("name")) for m in (d.get("maintainers") or []) if isinstance(m, dict)} - {None})
    mlow = {m.lower() for m in maint}
    rv = {}
    for v in record_versions:
        doc = vs.get(v)
        doc = doc if isinstance(doc, dict) else None
        nu = (doc or {}).get("_npmUser")
        nu = nu if isinstance(nu, dict) else {}
        pub = sname(nu.get("name"))
        dist = (doc or {}).get("dist")
        dist = dist if isinstance(dist, dict) else {}
        rv[v] = {"time": tm.get(v) if isinstance(tm.get(v), str) else None, "listed": v in vs, "doc": bool(doc),
                 "publisher": pub,
                 "publisher_is_maintainer": (pub.lower() in mlow) if pub else None,
                 "trusted_publisher": (bool(nu.get("trustedPublisher") or doc.get("trustedPublisher")) if doc else None),
                 "attestation": bool(dist.get("attestations")) if doc else None}
    return {"maintainers": maint, "record_versions": rv, "n_versions_listed": len(listed),
            "placeholder": bool(listed) and all(v.endswith("-security") for v in listed),
            "created": tm.get("created")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--read", required=True, help="UTC label, e.g. 2026-12-09T1410Z")
    ap.add_argument("--work", default=None)
    a = ap.parse_args()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{4}Z", a.read):
        sys.exit("label must look like 2026-12-09T1410Z")
    out = os.path.join(HERE, "..", "data", a.read)
    if os.path.exists(os.path.join(out, "meta.json")):
        sys.exit("read already retained: " + out)
    os.makedirs(out, exist_ok=True)
    work = a.work or os.path.join(os.environ.get("TMPDIR", "/tmp"), "lh068-" + a.read)
    os.makedirs(work, exist_ok=True)
    started = datetime.now(timezone.utc)
    log = Log(os.path.join(out, "requests.csv"))
    meta = {"read": a.read, "started": now(), "protocol": "0.1", "provider": os.environ.get("LIGHTHOUSE_PROVIDER", ""),
            "cut": CUT, "end": END, "active_days": ACTIVE_DAYS, "terms": [t for t, _ in TERMS],
            "salt": "random per poll, held in memory only; never written"}

    st, body, hd = get(EXPORT, log, note="OSV npm export")
    meta["export"] = {"url": EXPORT, "status": st, "bytes": len(body),
                      "sha256": hashlib.sha256(body).hexdigest() if body else "",
                      "last_modified": hd.get("Last-Modified"), "generation": hd.get("x-goog-generation")}
    if st != 200:
        meta["outcome"] = "export unavailable (%s): poll missing; no packument read" % st
        meta["finished"] = now()
        json.dump(meta, open(os.path.join(out, "meta.json"), "w"), indent=1)
        shutil.rmtree(work, ignore_errors=True)
        print(meta["outcome"])
        return
    zp = os.path.join(work, "npm-all.zip")
    try:
        with open(zp, "wb") as f:
            f.write(body)
        del body
        counts, q = select(zp, parse_t(CUT), parse_t(END))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    meta["counts"] = counts

    with open(os.path.join(out, "qualifying.csv"), "w", newline="") as f:
        w = csv.writer(f)
        cols = ["id", "package", "published", "modified", "n_versions", "versions", "has_ranges", "origin_sources", "first_import", "terms"]
        w.writerow(cols)
        for r in sorted(q, key=lambda r: (r["published"], r["id"])):
            w.writerow([";".join(r[c]) if c == "versions" else r[c] for c in cols])

    since = started - timedelta(days=ACTIVE_DAYS)
    want = {}
    newest = {}
    for r in q:
        if not r["package"]:
            continue
        p = parse_t(r["published"])
        if p and p >= since:
            want.setdefault(r["package"], set()).update(r["versions"])
            newest[r["package"]] = max(newest.get(r["package"], p), p)
    active = sorted(want, key=lambda k: (-newest[k].timestamp(), k))
    meta["active_packages"] = len(active)
    if len(active) > PACKUMENT_CEILING:
        meta["not_read_over_ceiling"] = len(active) - PACKUMENT_CEILING
        active = active[:PACKUMENT_CEILING]

    salt = os.urandom(32)
    parsed, mnames, pnames = {}, set(), set()
    walled = None
    for pkg in active:
        url = "https://registry.npmjs.org/" + urllib.parse.quote(pkg, safe="@")
        if walled:
            log.row(url, now(), "unread", 0, "", "npm packument; not requested after a wall (%s) at this poll" % walled)
            parsed[pkg] = {"package": pkg, "status": "unread after wall", "read_utc": now(), "bytes": 0, "sha256": ""}
            continue
        st, body, _ = get(url, log, note="npm packument")
        if st in (401, 403, 429):
            walled = st
        rec = {"package": pkg, "status": st, "read_utc": now(), "bytes": len(body),
               "sha256": hashlib.sha256(body).hexdigest() if body else ""}
        if st == 200:
            try:
                ex = extract(pkg, body, sorted(want[pkg]))
                mnames.update(ex["maintainers"])
                pnames.update(v["publisher"] for v in ex["record_versions"].values() if v["publisher"])
                rec["_ex"] = ex
            except Exception as e:
                rec["parse_error"] = type(e).__name__
        del body
        parsed[pkg] = rec
        time.sleep(PACE)
    mcodes = code_names(mnames, salt, "m")
    pcodes = code_names(pnames, salt, "p")
    del salt, mnames, pnames
    n_with_doc = 0
    with gzip.open(os.path.join(out, "npm-extract.jsonl.gz"), "wt") as f:
        for pkg in active:
            rec = parsed[pkg]
            ex = rec.pop("_ex", None)
            if ex:
                rec["maintainers"] = sorted(mcodes[m] for m in ex["maintainers"])
                rec["placeholder"] = ex["placeholder"]
                rec["n_versions_listed"] = ex["n_versions_listed"]
                rec["created"] = ex["created"]
                rv = {}
                for v, x in ex["record_versions"].items():
                    pc = pcodes.get(x["publisher"]) if x["publisher"] else None
                    rv[v] = {"time": x["time"], "listed": x["listed"], "doc": x["doc"], "publisher": pc,
                             "publisher_is_maintainer": x["publisher_is_maintainer"],
                             "trusted_publisher": x["trusted_publisher"], "attestation": x["attestation"]}
                    n_with_doc += int(bool(pc))
                rec["record_versions"] = rv
            f.write(json.dumps(rec, sort_keys=True) + "\n")
    del mcodes, pcodes, parsed
    meta["packuments"] = {"active_read_or_attempted": len(active), "versions_with_publisher": n_with_doc,
                          "stopped_at_wall": walled}
    meta["finished"] = now()
    meta["outcome"] = "poll retained"
    json.dump(meta, open(os.path.join(out, "meta.json"), "w"), indent=1)
    print("poll retained: %d npm MAL- records, %d published in window, %d qualifying, %d active packages read" % (
        counts["mal_npm"], counts["mal_npm_published_in_window"], counts["qualifying"], len(active)))


if __name__ == "__main__":
    main()
