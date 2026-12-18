#!/usr/bin/env python3
"""R-0314: independent reproduction of LH066 record 0.1's figures, from brief.md and the raw retained files.

  python3 -I studies/LH066/review/r0314_reproduce.py > studies/LH066/review/r0314_output.txt

Written by the evidence reviewer on 18 December 2026. It does not import tabulate.py and makes no network
request. It prints only labels, dates, counts, classes, hashes and booleans: never a package name, an OSV id
or a URL of a package. The name-safety scan hashes candidate tokens and compares them with the brief's
committed hashes, reporting only counts and file paths, never a token.
"""
import datetime as dt
import glob
import hashlib
import json
import os
import re
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(STUDY))
DATA = os.path.join(STUDY, "data")
L = ["P%d" % i for i in range(1, 9)]
W0, W1 = dt.date(2026, 9, 1), dt.date(2026, 12, 16)
POST = dt.date(2026, 12, 2)
DAY0P = dt.date(2026, 12, 1)
ONE = dt.timedelta(days=1)

# The brief's table of hashes (brief.md, "Names"), read from the brief itself, not from collect.py.
brief = open(os.path.join(STUDY, "brief.md"), encoding="utf-8").read()
H = dict(re.findall(r"^\| (P[1-8]) \| ([0-9a-f]{64}) \|$", brief, re.M))
assert sorted(H) == L, "brief hash table not parsed"


def dr(a, b):
    x = a
    while x <= b:
        yield x
        x += ONE


def D(s):
    return dt.date.fromisoformat(s[:10])


out = []
p = out.append

# ---------------------------------------------------------------- measure 1
reads = sorted(glob.glob(os.path.join(DATA, "read-*", "status.json")))
p("== Measure 1: status reads")
p("reads: %d" % len(reads))
cls = {k: [] for k in L}
wall = set()
s1 = []
times = []
allver = True
gets = 0
for f in reads:
    j = json.load(open(f))
    lg = j["log"][0]
    s1.append((lg["bytes"], lg["sha256"][:12], lg["status"]))
    allver &= bool(lg.get("all_match_committed_hashes")) and bool(lg.get("methods_agree")) and lg.get("campaign_count") == 8
    gets += j["pypi_gets"]
    for k in L:
        r = j["packages"][k]
        # Re-derive the brief's class from the status where possible; the challenge flag is not retained,
        # so a 200 is checked by byte count and hash against the self-test's challenge page (sources.md).
        cls[k].append((r["utc"], r["status"], r["bytes"], r["sha256"], r["class"]))
        times.append(r["utc"])
        if r["class"].startswith("missing"):
            wall.add((r["status"], r["bytes"], r["sha256"]))
p("read times (package GETs): first %s, last %s" % (min(times), max(times)))
p("pypi.org GETs in all: %d (ceiling 8 per read: %s)" % (gets, gets <= 8 * len(reads)))
p("S1 at each read (bytes, sha256 prefix, status): %s" % sorted(set(s1)))
p("names verified (both methods, eight, hashes match) at every read: %s" % allver)
SELFTEST_CHALLENGE = "32ed63159c77e21ee19ca1b9aa3213ccf0218eb59539560b132a8e68ef0e18ea"
total = served = missing = notserved = other = 0
for k in L:
    c = {}
    for (u, st, b, h, cl) in cls[k]:
        c[cl] = c.get(cl, 0) + 1
        total += 1
        if cl == "served":
            served += 1
            assert st == 200 and h != SELFTEST_CHALLENGE
        elif cl.startswith("missing"):
            missing += 1
            assert st == 200 and h == SELFTEST_CHALLENGE and b == 3038
        elif cl.startswith("not served"):
            notserved += 1
        else:
            other += 1
    sv = [u for (u, st, b, h, cl) in cls[k] if cl == "served"]
    ns = [u for (u, st, b, h, cl) in cls[k] if cl.startswith("not served")]
    p("  %s: %s; last served %s; first not served %s" % (k, c, sv[-1] if sv else "none", ns[0] if ns else "none"))
p("package-reads %d: served %d, missing %d, not served %d, other %d" % (total, served, missing, notserved, other))
p("missing reads' distinct (status, bytes, sha256 prefix): %s; equals self-test challenge page: %s" % (
    [(a, b, c[:8]) for a, b, c in wall], all(c == SELFTEST_CHALLENGE for a, b, c in wall)))
p("removal upper bound for any package: %s" % ("none" if notserved == 0 else "some"))

isl = json.load(open(glob.glob(os.path.join(DATA, "island-*", "island_status.json"))[0]))
p("")
p("== Island further read: utc %s, status %s, bytes %d, sha256 %s, script sha %s" % (
    isl["utc"], isl["status"], isl["bytes"], isl["sha256"][:12], isl["script_sha256"][:12]))
p("  verified %s/%s/%s; Island status by label %s" % (isl["campaign_count"], isl["methods_agree"],
                                                     isl["all_match_committed_hashes"], isl["island_status_by_label"]))
p("  states 1 December report %s; sentences kept %d; dateModified %s" % (
    isl["states_1_december_report"], len(isl["sentences"]), isl["dateModified"]))
p("  island_status.py sha256 now %s" % hashlib.sha256(open(os.path.join(STUDY, "scripts", "island_status.py"), "rb").read()).hexdigest()[:12])

# ---------------------------------------------------------------- notices, day 0
cdir = glob.glob(os.path.join(DATA, "count-*"))
assert len(cdir) == 1
cdir = cdir[0]
nt = json.load(open(os.path.join(cdir, "notices.json")))
lgc = json.load(open(os.path.join(cdir, "count_log.json")))
p("")
p("== Count log: steps %s" % [(e.get("step", e.get("source")), e["status"]) for e in lgc["log"]])
p("  OSV posts %d, ClickPy queries %d, ClickPy last day %s" % (
    sum(1 for e in lgc["log"] if e.get("step") == "osv"), sum(1 for e in lgc["log"] if e.get("step") in ("Q1", "Q2")),
    lgc["clickpy_last_day"]))
p("  S1 at count: bytes %d, sha256 %s, verified %s" % (lgc["log"][0]["bytes"], lgc["log"][0]["sha256"][:12],
                                                      lgc["log"][0]["all_match_committed_hashes"]))
day0, src = {}, {}
p("== Day 0 by the brief's rule (earlier of Island's post 2026-12-02 and OSV's earliest published, UTC date)")
for n in nt["notices"]:
    k = n["label"]
    o = D(n["earliest_published"]) if n["earliest_published"] else None
    if o is not None and o < POST:
        day0[k], src[k] = o, "OSV"
    else:
        day0[k], src[k] = POST, "Island"
    p("  %s: OSV status %s, records %s, earliest %s, prefix %s -> day 0 %s (%s)" % (
        k, n["osv_status"], n["records"], n["earliest_published"], n["earliest_id_prefix"], day0[k], src[k]))

# ---------------------------------------------------------------- measure 2
cj = json.load(open(os.path.join(cdir, "counts.json")))
S = {k: {} for k in L}
dups = 0
for r in cj["counts"]:
    x = D(r["date"])
    assert W0 <= x <= W1
    if x in S[r["label"]]:
        dups += 1
    S[r["label"]][x] = S[r["label"]].get(x, 0) + r["count"]
p("")
p("== Measure 2: rows %d, duplicate (label, date) %d, zero-count rows %d" % (
    len(cj["counts"]), dups, sum(1 for r in cj["counts"] if r["count"] == 0)))
first = {}
for k in L:
    s = S[k]
    first[k] = min(s)
    span = list(dr(first[k], W1))
    none = sum(1 for x in span if x not in s)
    top = sorted(s.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    after_wk = [s.get(x, 0) for x in dr(first[k] + 7 * ONE, W1)]
    p("  %s: first %s, last %s, rows %d, none-recorded from first row %d of %d, total %d, top3 %s, first-row count %d" % (
        k, first[k], max(s), len(s), none, len(span), sum(s.values()),
        [(str(a), b) for a, b in top], s[first[k]]))
    p("      after the first week (first row +7 to 16 Dec, %d days): median %s, mean %.1f, days <=5: %d, days >=20: %d" % (
        len(after_wk), statistics.median(after_wk), sum(after_wk) / len(after_wk),
        sum(1 for v in after_wk if v <= 5), sum(1 for v in after_wk if v >= 20)))
    rank_first = sorted(s.values(), reverse=True).index(s[first[k]]) + 1
    p("      first-row day's rank among days: %d; 4 Dec in top 3: %s" % (rank_first, any(a == dt.date(2026, 12, 4) for a, _ in top)))
print_firsts = sorted(S[k][first[k]] for k in L)
p("  first-row counts range %d to %d" % (print_firsts[0], print_firsts[-1]))
p("  packages with 4 Dec among their three largest days: %d" % sum(
    1 for k in L if dt.date(2026, 12, 4) in [a for a, _ in sorted(S[k].items(), key=lambda kv: -kv[1])[:3]]))


# ---------------------------------------------------------------- measure 3
def blk(k, a, b, trunc=True):
    """Total, days, mean over a..b. trunc=True: days before the first row are outside the series (record's
    choice). trunc=False: the brief's Missing evidence rule, a day in the window with no row counts 0."""
    if trunc:
        a = max(a, first[k])
    if b < a:
        return 0, 0, None
    v = [S[k].get(x, 0) for x in dr(a, b)]
    return sum(v), len(v), round(sum(v) / len(v), 2)


p("")
p("== Measure 3 (before = first row to day -1; from = day 0 to 16 Dec; windows -7..-1 and 0..+6)")
for clock, z in (("day0", day0), ("day0'", {k: DAY0P for k in L})):
    for k in L:
        z0 = z[k]
        b = blk(k, first[k], z0 - ONE)
        f = blk(k, z0, W1)
        w1 = blk(k, z0 - 7 * ONE, z0 - ONE)
        w1b = blk(k, z0 - 7 * ONE, z0 - ONE, trunc=False)
        w2 = blk(k, z0, z0 + 6 * ONE)
        p("  %s %s (%s): before %s; from %s; -7..-1 %s [brief's zero rule: %s]; 0..+6 %s" % (
            clock, k, z0, b, f, w1, w1b, w2))
        if clock == "day0" and b[1] > 0:
            bx = blk(k, first[k] + ONE, z0 - ONE)
            p("      before without the first-row day: %s; still above 'from' mean: %s" % (
                bx, bx[2] is not None and f[2] is not None and bx[2] > f[2]))
for k in L:
    p("  %s: days from first row to day 0: %d" % (k, (day0[k] - first[k]).days))

# ---------------------------------------------------------------- measure 4
p("")
p("== Measure 4")
for k in L:
    sv = [u for (u, st, b, h, cl) in cls[k] if cl == "served"]
    lb = D(sv[-1]) if sv else POST
    v = [S[k].get(x, 0) for x in dr(lb + ONE, W1)]
    p("  %s: %s+1 to 16 Dec: %d fetches over %d days, %d with a row" % (k, lb, sum(v), len(v), sum(1 for x in v if x)))
v = [S["P8"].get(x, 0) for x in dr(dt.date(2026, 10, 17), W1)]
p("  P8 17 Oct to 16 Dec: %d fetches over %d days, %d with a row" % (sum(v), len(v), sum(1 for x in v if x)))

# ---------------------------------------------------------------- measure 5
p("")
p("== Measure 5")
T = {x: sum(S[k].get(x, 0) for k in L) for x in dr(W0, W1)}
p("  days %d, total %d, positive days %d" % (len(T), sum(T.values()), sum(1 for v in T.values() if v)))
p("  top 6 %s" % [(str(a), b) for a, b in sorted(T.items(), key=lambda kv: -kv[1])[:6]])
for a, b in ((dt.date(2026, 11, 24), dt.date(2026, 11, 30)), (dt.date(2026, 12, 1), dt.date(2026, 12, 7)),
             (dt.date(2026, 12, 8), W1)):
    v = [T[x] for x in dr(a, b)]
    p("  %s to %s: %d over %d days, mean %.1f" % (a, b, sum(v), len(v), sum(v) / len(v)))

# ---------------------------------------------------------------- replay check of committed analysis
p("")
p("== Committed analysis/m2_daily.csv equals reproduced series: ", )
import csv
rows = list(csv.DictReader(open(os.path.join(STUDY, "analysis", "m2_daily.csv"))))
ok = len(rows) == 107 and all(
    (int(r[k]) if r[k] else None) == S[k].get(D(r["date"])) for r in rows for k in L)
out[-1] += str(ok)
m5 = list(csv.DictReader(open(os.path.join(STUDY, "analysis", "m5_sum_by_day.csv"))))
p("== Committed analysis/m5_sum_by_day.csv equals reproduced sums: %s" % all(int(r["sum_of_eight"]) == T[D(r["date"])] for r in m5))

# ---------------------------------------------------------------- style checks
p("")
p("== Style: dash code points and American spellings (record and investigation line)")
rec = open(os.path.join(STUDY, "LH066.md"), encoding="utf-8").read()
inv = [l for l in open(os.path.join(ROOT, "investigations", "software-updates.md"), encoding="utf-8")
       if "studies/LH066/LH066.md)" in l]
for name, txt in (("LH066.md", rec), ("investigation line", "".join(inv))):
    dashes = {hex(ord(c)): txt.count(c) for c in "\u2012\u2013\u2014\u2015\u2212" if c in txt}
    am = re.findall(r"\b\w+(?:ize|izes|ized|izing|ization|yze|yzed|or|ors)\b", txt)
    am = sorted(set(w for w in am if w.lower() in {
        "color", "behavior", "favor", "honor", "labor", "neighbor", "analyze", "analyzed", "summarize", "summarized",
        "organize", "organized", "recognize", "recognized", "prioritize", "minimize", "maximize", "normalize",
        "normalized", "categorize", "generalize", "generalizes", "realize", "realized", "characterize"}))
    p("  %s: dash code points %s; American spellings found %s" % (name, dashes or "none", am or "none"))

# ---------------------------------------------------------------- name safety scan
p("")
p("== Name safety: hash scan (no token printed)")
HS = set(H.values())
osv_id = re.compile(r"\b(MAL|GHSA|PYSEC|OSV)-\d{4}-[0-9A-Za-z]+", re.I)
proj = re.compile(r"pypi\.org/project/([^/\s\"')]+)")
benign = {"requests", "Requests", "django", "Django", "flask", "pyjokes", "tinydb", "sampleproject", "%s", "<name>",
          "lh066-selftest-no-such-project-4dec2026", "*"}


def scan(path):
    b = open(path, "rb").read()
    t = b.decode("utf-8", "replace") if not path.endswith(".pyc") else b.decode("latin-1")
    hits = 0
    for tok in re.findall(r"[A-Za-z0-9][A-Za-z0-9._-]*", t):
        parts = [x for x in re.split(r"[._-]+", tok) if x]
        for i in range(len(parts)):
            for j in range(i + 1, min(len(parts), i + 8) + 1):
                if hashlib.sha256("-".join(parts[i:j]).lower().encode()).hexdigest() in HS:
                    hits += 1
    ids = len(osv_id.findall(t))
    pr = sum(1 for m in proj.findall(t) if m not in benign)
    return hits, ids, pr


files = [f for f in glob.glob(os.path.join(STUDY, "**", "*"), recursive=True) if os.path.isfile(f)]
files += [os.path.join(ROOT, "investigations", "software-updates.md"), os.path.join(ROOT, "schedule", "due.csv")]
files += glob.glob(os.path.join(ROOT, "notes", "R-0314-*.md"))
bad = 0
for f in sorted(files):
    if f.endswith("r0314_output.txt"):
        continue  # the output is scanned by a second pass after it is written (see the note)
    h, i, pr = scan(f)
    if h or i or pr:
        bad += 1
        p("  FLAG %s: name-hash matches %d, OSV-id-shaped strings %d, non-benign pypi.org/project paths %d" % (
            os.path.relpath(f, ROOT), h, i, pr))
p("  files scanned %d; files flagged %d" % (len(files), bad))

print("\n".join(out))
