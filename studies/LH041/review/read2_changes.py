"""LH041 read 2: what changed in OSV's records and the registries between two reads.

    python3 -I studies/LH041/review/read2_changes.py <read 1 label> <read 2 label>

Written 7 December 2026 by the read-2 subagent (Claude Opus 5.5), during read 2's
collection, to answer the schedule row's question ("records OSV added or changed and
versions removed since read 1"); not part of the brief's measures. Reads only the
retained files of both reads (osv-mal-index.csv.gz, osv-selected.jsonl.gz,
npm-extract.jsonl.gz, pypi-extract.jsonl.gz, tables/records.csv and
tables/posthoc/records.csv, so tabulate.py must have run on both reads). Prints counts
and MAL- ids only: no package name of a private maintainer, and no maintainer hash
(maintainer-list changes are counted, never shown).

Definitions (fixed here before the comparison was run):
  added      a MAL- id in read 2's index and not in read 1's (per ecosystem);
  gone       a MAL- id in read 1's index and not in read 2's;
  changed    the same id with a different `modified`, `withdrawn`, version count or
             origin sources; newly withdrawn is reported apart;
  selected   as the collector selects (indicator, lineage marker or seed); a selected
             record's version list is compared as a set;
  version removed from the registry: a version of a selected npm record that was in
             the packument's version list at read 1 and is not at read 2 (only
             packages whose packument answered 200 both times; the extract keeps the
             last 400 sorted version keys, so a package with more than 400 listed
             versions is compared on its count only); a `time` entry removed is
             counted apart; a packument that answered 200 at read 1 and 404 at read 2
             is "packument gone".
  joins: each record's wave and join (records.csv) in both views, read 1 against read 2.
"""
import csv, gzip, json, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
R1, R2 = sys.argv[1], sys.argv[2]
D = lambda r, *p: os.path.join(HERE, "..", "data", r, *p)


def index(r):
    out = {}
    with gzip.open(D(r, "osv-mal-index.csv.gz"), "rt", newline="") as f:
        for row in csv.DictReader(f):
            out[(row["ecosystem"], row["id"])] = row
    return out


def selected(r):
    out = {}
    with gzip.open(D(r, "osv-selected.jsonl.gz"), "rt") as f:
        for ln in f:
            d = json.loads(ln)
            rec = json.loads(d["raw"]) if d.get("raw") else None
            vers = sorted({v for x in (rec or {}).get("affected", []) for v in x.get("versions", [])}) if rec else None
            out[d["file"][:-5]] = {"eco": d["ecosystem"], "versions": vers,
                                   "pkg": ((rec or {}).get("affected") or [{}])[0].get("package", {}).get("name"),
                                   "waves": sorted(d["match"]["specific"]), "seed": d.get("seed"),
                                   "modified": (rec or {}).get("modified"), "withdrawn": (rec or {}).get("withdrawn")}
    return out


def extract(r, name, key):
    out = {}
    with gzip.open(D(r, name), "rt") as f:
        for ln in f:
            d = json.loads(ln)
            out[key(d)] = d
    return out


def joins(r, posthoc):
    p = D(r, "tables", *(["posthoc"] if posthoc else []), "records.csv")
    return {row["id"]: (row["wave"], row["join"]) for row in csv.DictReader(open(p))}


print(f"LH041 read 2 changes: {R1} -> {R2}")
i1, i2 = index(R1), index(R2)
for eco in ("npm", "PyPI"):
    k1 = {k for k in i1 if k[0] == eco}; k2 = {k for k in i2 if k[0] == eco}
    ch = Counter()
    for k in k1 & k2:
        a, b = i1[k], i2[k]
        if a["modified"] != b["modified"]: ch["modified changed"] += 1
        if not a["withdrawn"] and b["withdrawn"]: ch["newly withdrawn"] += 1
        if a["withdrawn"] and not b["withdrawn"]: ch["withdrawal lifted"] += 1
        if a["n_versions"] != b["n_versions"]: ch["version count changed"] += 1
        if a["origin_sources"] != b["origin_sources"]: ch["origin sources changed"] += 1
    print(f"index {eco}: read1 {len(k1)}, read2 {len(k2)}, added {len(k2-k1)}, gone {len(k1-k2)}, "
          + ", ".join(f"{n} {c}" for c, n in sorted(ch.items())))

s1, s2 = selected(R1), selected(R2)
add, gone, both = sorted(set(s2) - set(s1)), sorted(set(s1) - set(s2)), set(s1) & set(s2)
print(f"selected: read1 {len(s1)}, read2 {len(s2)}, added {len(add)}, gone {len(gone)}")
for lab, ids, S in (("added", add, s2), ("gone", gone, s1)):
    c = Counter((S[i]["eco"], "+".join(S[i]["waves"]) or ("seed " + S[i]["seed"] if S[i]["seed"] else "lineage only")) for i in ids)
    for (e, w), n in sorted(c.items()):
        print(f"  {lab}: {e} {w}: {n}")
    if 0 < len(ids) <= 60:
        print(f"  {lab} ids: " + " ".join(ids))
vch = [i for i in both if s1[i]["versions"] is not None and s2[i]["versions"] is not None and s1[i]["versions"] != s2[i]["versions"]]
mch = [i for i in both if s1[i]["modified"] != s2[i]["modified"]]
wd = [i for i in both if not s1[i]["withdrawn"] and s2[i]["withdrawn"]]
mt = [i for i in both if s1[i]["waves"] != s2[i]["waves"]]
vadd = sum(len(set(s2[i]["versions"]) - set(s1[i]["versions"])) for i in vch)
vdrop = sum(len(set(s1[i]["versions"]) - set(s2[i]["versions"])) for i in vch)
print(f"selected in both: {len(both)}; modified changed {len(mch)}; version list changed {len(vch)} "
      f"(+{vadd} versions, -{vdrop}); newly withdrawn {len(wd)}; indicator waves matched changed {len(mt)}")
for lab, ids in (("modified changed", mch), ("version list changed", vch), ("newly withdrawn", wd), ("indicator match changed", mt)):
    if 0 < len(ids) <= 60:
        print(f"  {lab} ids: " + " ".join(sorted(ids)))

n1 = extract(R1, "npm-extract.jsonl.gz", lambda d: d["package"])
n2 = extract(R2, "npm-extract.jsonl.gz", lambda d: d["package"])
st = Counter((str(n1[p]["status"]), str(n2[p]["status"])) for p in set(n1) & set(n2))
print(f"npm packuments: read1 {len(n1)}, read2 {len(n2)}, only read1 {len(set(n1)-set(n2))}, only read2 {len(set(n2)-set(n1))}")
print("  status read1->read2: " + ", ".join(f"{a}->{b}: {n}" for (a, b), n in sorted(st.items())))
rv = {}  # package -> record versions (read 2's selected records, else read 1's)
for S in (s1, s2):
    for i, r in S.items():
        if r["eco"] == "npm" and r["pkg"] and r["versions"]:
            rv.setdefault(r["pkg"], set()).update(r["versions"])
c = Counter()
for p in set(n1) & set(n2):
    a, b = n1[p], n2[p]
    if a["status"] != 200 or b["status"] != 200:
        continue
    c["both 200"] += 1
    if a.get("n_versions_listed", 0) > 400 or b.get("n_versions_listed", 0) > 400:
        c["over 400 listed (count only)"] += 1
        if b.get("n_versions_listed", 0) < a.get("n_versions_listed", 0):
            c["over 400, listed count fell"] += 1
        continue
    l1, l2 = set(a.get("versions_listed", [])), set(b.get("versions_listed", []))
    rem = l1 - l2
    if rem:
        c["packages with a listed version removed"] += 1; c["listed versions removed"] += len(rem)
        rr = rem & rv.get(p, set())
        if rr:
            c["packages with a record (malicious) version removed"] += 1; c["record versions removed"] += len(rr)
    if l2 - l1:
        c["packages with a listed version added"] += 1; c["listed versions added"] += len(l2 - l1)
    t1, t2 = set(a.get("time", {})) - {"created", "modified"}, set(b.get("time", {})) - {"created", "modified"}
    if t1 - t2:
        c["packages with a time entry removed"] += 1; c["time entries removed"] += len(t1 - t2)
    if sorted(a.get("maintainers_h") or []) != sorted(b.get("maintainers_h") or []):
        c["packages whose maintainer list changed"] += 1
    if a.get("dist_tags") != b.get("dist_tags"):
        c["packages whose dist-tags changed"] += 1
    ph1 = bool(l1) and all(v.endswith("-security") for v in l1)
    ph2 = bool(l2) and all(v.endswith("-security") for v in l2)
    if ph2 and not ph1:
        c["newly a security placeholder"] += 1
for k in sorted(c):
    print(f"  npm {k}: {c[k]}")

p1 = extract(R1, "pypi-extract.jsonl.gz", lambda d: (d["package"], d["version"]))
p2 = extract(R2, "pypi-extract.jsonl.gz", lambda d: (d["package"], d["version"]))
pst = Counter((str(p1[k]["status"]), str(p2[k]["status"])) for k in set(p1) & set(p2))
print(f"PyPI releases: read1 {len(p1)}, read2 {len(p2)}, only read1 {len(set(p1)-set(p2))}, only read2 {len(set(p2)-set(p1))}; "
      + "status read1->read2: " + ", ".join(f"{a}->{b}: {n}" for (a, b), n in sorted(pst.items())))
print("  read2 statuses (all): " + ", ".join(f"{a}: {n}" for a, n in sorted(Counter(str(d['status']) for d in p2.values()).items())))

for posthoc in (False, True):
    j1, j2 = joins(R1, posthoc), joins(R2, posthoc)
    moved = Counter((j1[i], j2[i]) for i in set(j1) & set(j2) if j1[i] != j2[i])
    newj = Counter(j2[i] for i in set(j2) - set(j1))
    goneJ = Counter(j1[i] for i in set(j1) - set(j2))
    v = "post hoc view" if posthoc else "brief's view"
    print(f"joins, {v}: records read1 {len(j1)}, read2 {len(j2)}; moved {sum(moved.values())}")
    for (a, b), n in sorted(moved.items()):
        print(f"  moved {a[0] or '-'}/{a[1]} -> {b[0] or '-'}/{b[1]}: {n}")
    for (w, jn), n in sorted(newj.items()):
        print(f"  new record {w or '-'}/{jn}: {n}")
    for (w, jn), n in sorted(goneJ.items()):
        print(f"  record gone {w or '-'}/{jn}: {n}")
