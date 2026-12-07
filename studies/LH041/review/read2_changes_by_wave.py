"""LH041 read 2: the registry and OSV changes of review/read2_changes.py, counted by
wave (brief's view, indicator+window joins; post hoc view alike). Counts only; no
package name or hash printed. Written 7 December 2026 by the read-2 subagent.
    python3 -I studies/LH041/review/read2_changes_by_wave.py <read 1> <read 2>
"""
import csv, gzip, json, os, sys
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
R1, R2 = sys.argv[1], sys.argv[2]
D = lambda r, *p: os.path.join(HERE, "..", "data", r, *p)
def ext(r):
    return {json.loads(l)["package"]: json.loads(l) for l in gzip.open(D(r, "npm-extract.jsonl.gz"), "rt")}
n1, n2 = ext(R1), ext(R2)
rv = defaultdict(set)
for l in gzip.open(D(R2, "osv-selected.jsonl.gz"), "rt"):
    d = json.loads(l); rec = json.loads(d["raw"])
    if d["ecosystem"] == "npm":
        a = rec.get("affected") or [{}]
        rv[a[0].get("package", {}).get("name")].update(v for x in a for v in x.get("versions", []))
idx1 = {r["id"]: r for r in csv.DictReader(gzip.open(D(R1, "osv-mal-index.csv.gz"), "rt"))}
idx2 = {r["id"]: r for r in csv.DictReader(gzip.open(D(R2, "osv-mal-index.csv.gz"), "rt"))}
for view in ("", "posthoc"):
    c = defaultdict(Counter)
    for r in csv.DictReader(open(D(R2, "tables", *([view] if view else []), "records.csv"))):
        w = r["wave"] or "none (" + r["join"].split(":")[0] + ")"
        if r["ecosystem"] != "npm":
            continue
        p = r["package"]; a, b = n1.get(p), n2.get(p)
        c[w]["npm records"] += 1
        if idx1[r["id"]]["modified"] != idx2[r["id"]]["modified"]:
            c[w]["OSV modified changed"] += 1
        if not a or a["status"] != 200 or b["status"] != 200:
            continue
        if sorted(a.get("maintainers_h") or []) != sorted(b.get("maintainers_h") or []):
            c[w]["maintainer list changed"] += 1
            if not b.get("maintainers_h"):
                c[w]["maintainer list now empty"] += 1
        if a.get("n_versions_listed", 0) <= 400 and b.get("n_versions_listed", 0) <= 400:
            rem = (set(a.get("versions_listed", [])) - set(b.get("versions_listed", []))) & rv[p]
            if rem:
                c[w]["packages with a malicious version removed"] += 1
                c[w]["malicious versions removed"] += len(rem)
                kept_t = sum(1 for v in rem if v in b.get("time", {}))
                c[w]["of those, time entry kept"] += kept_t
    print("view:", view or "brief")
    for w in sorted(c):
        print(" ", w, dict(sorted(c[w].items())))
