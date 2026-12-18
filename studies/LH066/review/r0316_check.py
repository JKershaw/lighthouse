"""R-0316 recheck of LH066 record 0.3: checks on the figures in the passages changed after R-0314 and R-0315.
Reads only retained files under studies/LH066 and the investigation page; no network request; prints no name,
only labels, dates, counts, hash prefixes and booleans.
Replay: python3 -I studies/LH066/review/r0316_check.py
"""
import csv, datetime as dt, glob, hashlib, json, os, re, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(STUDY))
DATA = os.path.join(STUDY, "data")
L = ["P%d" % i for i in range(1, 9)]
D = dt.date.fromisoformat

print("1. Island's post (S1): bytes and SHA-256 prefix at every retained read, in order")
seq = []
for f in sorted(glob.glob(os.path.join(DATA, "read-*", "status.json"))):
    lg = json.load(open(f))["log"][0]
    seq.append((os.path.basename(os.path.dirname(f))[5:15], lg["bytes"], lg["sha256"][:12], lg["robots"]["robots_sha256"][:12]))
cl = json.load(open(glob.glob(os.path.join(DATA, "count-*", "count_log.json"))[0]))
lg = cl["log"][0] if isinstance(cl, dict) and "log" in cl else cl[0]
seq.append(("count 18 Dec", lg["bytes"], lg["sha256"][:12], (lg.get("robots") or {}).get("robots_sha256", "?")[:12]))
isl = json.load(open(glob.glob(os.path.join(DATA, "island-*", "island_status.json"))[0]))
ih = isl.get("sha256") or isl.get("page_sha256") or "?"
seq.append(("island 18 Dec", isl.get("bytes"), str(ih)[:12], str((isl.get("robots") or {}).get("robots_sha256", "?"))[:12]))
for s in seq:
    print("   %-14s S1 %s bytes, sha %s; robots sha %s" % s)
status_hashes = [s[2] for s in seq[:11]]
all_hashes = [s[2] for s in seq if s[2] != "?"]
changes = sum(1 for a, b in zip(all_hashes, all_hashes[1:]) if a != b)
print("   distinct at the eleven status reads: %d; distinct over all reads: %d; changes between successive reads: %d"
      % (len(set(status_hashes)), len(set(all_hashes)), changes))

print("2. Medians and means from a week after the first row to 16 Dec (analysis/m2_daily.csv)")
rows = list(csv.DictReader(open(os.path.join(STUDY, "analysis", "m2_daily.csv"))))
v = {r["date"]: {p: int(r[p]) if r[p] else 0 for p in L} for r in rows}
dates = sorted(v)
first = {p: min(d for d in dates if v[d][p] > 0) for p in L}
for p in L:
    xs = [v[d][p] for d in dates if D(d) >= D(first[p]) + dt.timedelta(7) and D(d) <= D("2026-12-16")]
    print("   %s: %d days, median %s, mean %.1f, days >= 10: %d" % (p, len(xs), statistics.median(xs), sum(xs) / len(xs),
                                                                    sum(1 for x in xs if x >= 10)))

print("3. 'Before' without the first-row day against 'from' (Island's post, day 0 = 2 Dec)")
for p in L[:4]:
    b = [v[d][p] for d in dates if D(first[p]) < D(d) <= D("2026-12-01")]
    f = [v[d][p] for d in dates if D("2026-12-02") <= D(d) <= D("2026-12-16")]
    print("   %s: before w/o first day %.1f over %d; from %.1f over %d; before > from: %s"
          % (p, sum(b) / len(b), len(b), sum(f) / len(f), len(f), sum(b) / len(b) > sum(f) / len(f)))

print("4. Seven-day windows (zero rule) and 4 December's share of each 'from' week")
for name, z in (("post 2 Dec", "2026-12-02"), ("report 1 Dec", "2026-12-01")):
    z = D(z)
    for p in L:
        w1 = sum(v.get(str(z - dt.timedelta(k)), {p: 0})[p] for k in range(1, 8))
        w2 = sum(v.get(str(z + dt.timedelta(k)), {p: 0})[p] for k in range(0, 7))
        print("   %s %s: -7..-1 %.1f/day, 0..+6 %.1f/day, 4 Dec share of 0..+6 %.0f%%"
              % (name, p, w1 / 7, w2 / 7, 100 * v["2026-12-04"][p] / w2 if w2 else float("nan")))
for p in ("P5", "P6", "P7"):
    z = {"P5": D("2026-10-20"), "P6": D("2026-10-20"), "P7": D("2026-10-10")}[p]
    w1 = sum(v.get(str(z - dt.timedelta(k)), {p: 0})[p] for k in range(1, 8))
    print("   OSV clock %s: -7..-1 total %d, mean %.1f" % (p, w1, w1 / 7))
print("   shared days of the two 'from' weeks:", len(set(str(D("2026-12-02") + dt.timedelta(k)) for k in range(7))
                                                   & set(str(D("2026-12-01") + dt.timedelta(k)) for k in range(7))))

print("5. Measure 4: P5 to P8 days with a row, 3 to 16 Dec")
for p in L[4:]:
    print("   %s: %d of 14" % (p, sum(1 for d in dates if D("2026-12-03") <= D(d) <= D("2026-12-16") and v[d][p] > 0)))

print("6. Names: tokens of LH066.md, the investigation page and the R-0316 note against the brief's eight hashes")
brief = open(os.path.join(STUDY, "brief.md"), encoding="utf-8").read()
hs = set(re.findall(r"\b[0-9a-f]{64}\b", brief))
def norm(x):
    return re.sub(r"[-_.]+", "-", x).lower()
hits = 0
for f in (os.path.join(STUDY, "LH066.md"), os.path.join(ROOT, "investigations", "software-updates.md"),
          os.path.join(ROOT, "notes", "R-0316-lh066-recheck.md")):
    if not os.path.exists(f):
        print("   %s: not present" % os.path.relpath(f, ROOT)); continue
    toks = set(re.findall(r"[A-Za-z0-9][A-Za-z0-9._-]*", open(f, encoding="utf-8").read()))
    cand = set()
    for t in toks:
        parts = re.split(r"[-_.]+", t)
        for i in range(len(parts)):
            for j in range(i + 1, len(parts) + 1):
                cand.add("-".join(parts[i:j]))
        cand.add(t)
    n = sum(1 for c in cand if hashlib.sha256(norm(c).encode()).hexdigest() in hs)
    hits += n
    print("   %s: %d hash matches" % (os.path.relpath(f, ROOT), n))
print("   brief hashes found: %d; total matches: %d" % (len(hs), hits))
