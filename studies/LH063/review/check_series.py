"""LH063 evidence review R-0288: independent recomputation from the retained files.

Written by the reviewer without reusing scripts/tabulate.py. Reads only
studies/LH063/data/read-*/counts.json and read_log.json. No network request.
Replay from the repository root:
  python3 -I studies/LH063/review/check_series.py > studies/LH063/review/check_series.out
"""
import glob, json, os, re
from datetime import datetime

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
REPOS = ["R1", "R2", "R3", "R4", "R5"]
GROUPS = {"A": ["R1", "R2"], "B": ["R3", "R4", "R5"], "five": REPOS}
MALSPARK_27 = {"R1": 1488, "R2": 458, "R3": 271, "R4": 136, "R5": 75}
MALSPARK_26_TOTAL = 1502
APPROVED_COUNT_KEYS = {"label", "status", "read_utc", "class", "bytes", "body_sha256",
                       "downloads_30d", "downloads_all_time", "account_group", "id_matches_hash"}

def cls(status):
    if status == 200: return "public"
    if status in (401, 404, 410, 451): return "not public"
    if status is None or status == 429 or 500 <= status <= 599: return "missing"
    return "other"

def t(s): return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")

dirs = sorted(glob.glob(os.path.join(ROOT, "data", "read-*")))
reads = []
for d in dirs:
    c = json.load(open(os.path.join(d, "counts.json")))
    l = json.load(open(os.path.join(d, "read_log.json")))
    reads.append((os.path.basename(d), c, l))
print("reads:", len(reads))

# structure and field checks
top_keys = set()
extra = []
for name, c, l in reads:
    top_keys |= set(c.keys())
    for r in REPOS:
        k = set(c["counts"][r].keys())
        if not k <= APPROVED_COUNT_KEYS: extra.append((name, r, k - APPROVED_COUNT_KEYS))
    for e in l["log"]:
        if e["label"] != "S1" and "url" in e: extra.append((name, e["label"], "url in log"))
print("counts.json top-level keys:", sorted(top_keys))
print("per-repository keys beyond approved set:", extra or "none")
print("log entry key sets:", sorted({tuple(sorted(e.keys())) for _, _, l in reads for e in l["log"]}))

# series
series = {r: [] for r in REPOS}
print("\nread label               " + "  ".join(f"{r:>16}" for r in REPOS))
first_start, starts = None, []
for i, (name, c, l) in enumerate(reads, 1):
    starts.append(t(l["log"][0]["start_utc"]))
    row = []
    for r in REPOS:
        x = c["counts"][r]
        k = cls(x["status"])
        assert k == x["class"], (name, r, k, x["class"])
        logent = [e for e in l["log"] if e["label"] == r][0]
        assert logent["status"] == x["status"] and logent["bytes"] == x["bytes"] and logent["sha256"] == x["body_sha256"], (name, r)
        series[r].append((i, k, x["downloads_30d"], x["downloads_all_time"], x["read_utc"], x.get("id_matches_hash"), x["body_sha256"]))
        row.append(f"{x['status']} {x['downloads_30d']}/{x['downloads_all_time']}")
    print(f"{i:2d} {name:22s}" + "  ".join(f"{s:>16}" for s in row))
gaps = [(starts[i+1]-starts[i]).total_seconds()/3600 for i in range(len(starts)-1)]
print("hours between read starts: min %.2f max %.2f" % (min(gaps), max(gaps)))
print("first start", starts[0], "last start", starts[-1])
print("latest repository request time:", max(x[4] for r in REPOS for x in series[r]))
print("GETs per read:", sorted({c["gets"] for _, c, _ in reads}), "log entries per read:", sorted({len(l["log"]) for _, _, l in reads}))
print("collector hashes:", sorted({c["script_sha256"] for _, c, _ in reads}))
print("robots all allowed, recurring:", all(e["robots"]["allowed"] and e["robots"]["access"] == "recurring" for _, _, l in reads for e in l["log"]))
print("S1 (bytes, hash prefix) per read:", [(e["bytes"], e["sha256"][:8]) for _, _, l in reads for e in l["log"] if e["label"] == "S1"])

print("\nclasses per repository:")
for r in REPOS:
    from collections import Counter
    print(" ", r, dict(Counter(x[1] for x in series[r])),
          "missing at reads", [x[0] for x in series[r] if x[1] == "missing"],
          "id_matches_hash at all 200:", all(x[5] is True for x in series[r] if x[1] == "public"),
          "distinct 200 body hashes:", len({x[6] for x in series[r] if x[1] == "public"}),
          "30d==all-time at all 200:", all(x[2] == x[3] for x in series[r] if x[1] == "public"))

# removal intervals
print("\nremoval intervals:")
for r in REPOS:
    np_reads = [x for x in series[r] if x[1] == "not public"]
    if not np_reads:
        print(" ", r, "never not public; no removal observed; last read", series[r][-1][4])
    else:
        first = np_reads[0]
        before = [x for x in series[r] if x[0] < first[0] and x[1] == "public"]
        print(" ", r, "after", before[-1][4] if before else "day 0", "at or before", first[4])

# measure 3: delta all-time between consecutive 200 answers
print("\ndelta all-time between consecutive 200 answers:")
for r in REPOS:
    pub = [x for x in series[r] if x[1] == "public"]
    ds = [(a[0], b[0], b[3]-a[3], (t(b[4])-t(a[4])).total_seconds()/3600) for a, b in zip(pub, pub[1:])]
    spans = [f"{a}->{b} ({h:.2f} h)" for a, b, _, h in ds if b - a > 1]
    print(f"  {r}: {len(ds)} changes, values {sorted({d for _,_,d,_ in ds})}, spans over gaps {spans}")

def at(r, i):
    x = series[r][i-1]
    return x[3] if x[1] == "public" else None

print("\ngroup sums of delta over consecutive read pairs:")
for i in range(1, len(reads)):
    out = []
    for g, members in GROUPS.items():
        a = [at(m, i) for m in members]; b = [at(m, i+1) for m in members]
        out.append(f"{g} " + ("not formed" if None in a + b else str(sum(b) - sum(a))))
    print(f"  {i:2d}->{i+1:2d}: " + "; ".join(out))
for (i, j) in [(7, 9), (1, 14)]:
    out = []
    for g, members in GROUPS.items():
        a = [at(m, i) for m in members]; b = [at(m, j) for m in members]
        out.append(f"{g} " + ("not formed" if None in a + b else str(sum(b) - sum(a))))
    print(f"  span {i}->{j}: " + "; ".join(out))
formed = sum(1 for i in range(1, len(reads)) if all(at(m, k) is not None for m in REPOS for k in (i, i+1)))
print("  pairs where all five formed:", formed)

# measure 4
print("\nmeasure 4 (read 1 all-time minus Malspark 27 Nov):")
tot_m = tot_h = 0
for r in REPOS:
    h = at(r, 1); tot_m += MALSPARK_27[r]; tot_h += h
    print(f"  {r}: Malspark {MALSPARK_27[r]}, HF {h}, diff {h - MALSPARK_27[r]}")
for g, members in GROUPS.items():
    m = sum(MALSPARK_27[x] for x in members); h = sum(at(x, 1) for x in members)
    print(f"  {g}: Malspark {m}, HF {h}, diff {h - m}")
print(f"  five vs 26 Nov {MALSPARK_26_TOTAL}: diff {tot_h - MALSPARK_26_TOTAL}")

# measure 5
print("\nlast counts at last 200:")
for r in REPOS:
    pub = [x for x in series[r] if x[1] == "public"]
    print(f"  {r}: read {pub[-1][0]} at {pub[-1][4]}: all-time {pub[-1][3]}, 30-day {pub[-1][2]}")
for g, members in GROUPS.items():
    print(f"  {g}: {sum(at(x, 14) for x in members)}")

# names scan: any string value in data that is not a known label, hash, time or fixed text
print("\nstring values in data files (to screen for names):")
vals = set()
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, str): vals.add(o)
for _, c, l in reads: walk(c); walk(l)
hexre = re.compile(r"^[0-9a-f]{64}$"); timere = re.compile(r"^\d{4}-\d\d-\d\dT[\dZ:]+$")
for v in sorted(vals):
    if not hexre.match(v) and not timere.match(v): print("  ", repr(v))
