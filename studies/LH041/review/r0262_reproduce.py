"""LH041 record 1.0, evidence review R-0262 (notes/R-0262-lh041-record-evidence.md).

    python3 -I studies/LH041/review/r0262_reproduce.py > studies/LH041/review/r0262_reproduce.txt

Independent of tabulate.py, groupings.py and groupings_b_unknown.py: reads only
the retained files of both reads and the protocol's indicator lists in
scripts/waves.py (data, imported for its literals only). Recomputes matching
from each record's raw JSON text, its own indicator joins, registry dating,
maintainer clusters (own graph search) and the b / b' alternatives for the
two big indicator-joined waves. Prints counts only: no hash, maintainer or
package name. Written 7 December 2026 by the reviewer, after reading the record.
"""
import collections, csv, gzip, hashlib, io, json, os, re, sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import waves  # protocol data only  # noqa: E402

R1, R2 = "2026-11-08T1910Z", "2026-12-07T1418Z"
W = {w["id"]: w for w in waves.WAVES}
csv.field_size_limit(10**9)


def d(read, *p):
    return os.path.join(ROOT, "data", read, *p)


def t(s):
    if not s:
        return None
    s = s.replace("Z", "")
    s = re.sub(r"(\.\d{1,6})\d*", r"\1", s)
    s = s.split("+")[0]
    return datetime.fromisoformat(s).replace(tzinfo=timezone.utc)


def win(wid, x):
    lo, hi = W[wid]["window"]
    lo = datetime.fromisoformat(lo).replace(tzinfo=timezone.utc)
    hi = datetime.fromisoformat(hi).replace(tzinfo=timezone.utc) + timedelta(days=1)
    return lo <= x < hi


def defang(s):
    s = s.lower()
    for a in ("[.]", "(.)", "[dot]"):
        s = s.replace(a, ".")
    return s.replace("hxxp", "http")


def selected(read):
    out = {}
    for line in gzip.open(d(read, "osv-selected.jsonl.gz"), "rt"):
        r = json.loads(line)
        rec = json.loads(r["raw"])
        out[rec["id"]] = (r, rec)
    return out


def npm_extract(read):
    return {json.loads(l)["package"]: json.loads(l) for l in gzip.open(d(read, "npm-extract.jsonl.gz"), "rt")}


def index(read):
    with gzip.open(d(read, "osv-mal-index.csv.gz"), "rt") as f:
        return {(r["ecosystem"], r["id"]): r for r in csv.DictReader(f)}


def section(s):
    print("\n## " + s)


# ---------------------------------------------------------------- 1 selection
section("1. Selection at both reads")
S1, S2 = selected(R1), selected(R2)
print("read1 selected", len(S1), "read2 selected", len(S2), "same ids:", set(S1) == set(S2))
for lab, S in (("read1", S1), ("read2", S2)):
    eco = collections.Counter(r["ecosystem"] for r, _ in S.values())
    wd = [i for i, (_, rec) in S.items() if rec.get("withdrawn")]
    print(lab, dict(eco), "withdrawn:", wd)
mod = [i for i in S1 if S1[i][1].get("modified") != S2[i][1].get("modified")]
print("selected records with a new `modified`:", len(mod), sorted(mod))

I1, I2 = index(R1), index(R2)
for eco in ("npm", "PyPI"):
    a = {k for k in I1 if k[0] == eco}
    b = {k for k in I2 if k[0] == eco}
    since = lambda I, ks: sum(1 for k in ks if (I[k]["published"] or "") >= "2025-09-01")
    print(f"index {eco}: read1 {len(a)} read2 {len(b)} added {len(b - a)} removed {len(a - b)}; "
          f"published since 2025-09-01: {since(I1, a)} -> {since(I2, b)}")
    if eco == "npm":
        months = collections.Counter(I2[k]["published"][:7] for k in b - a)
        print("  npm added by published month:", dict(sorted(months.items())))
new = {k for k in I2 if k not in I1}
print("added records that are selected at read 2:", sum(1 for k in new if k[1] in S2))
seedpat = [s for w in waves.WAVES for s in w["seeds"]]
hits = [k for k in new if any(I2[k]["package"] == s or (s.endswith("/") and I2[k]["package"].startswith(s))
                              for s in seedpat)]
print("added records whose package is a seed (by name, index only):", len(hits))
wd1 = {k for k, r in I1.items() if r["withdrawn"]}
wd2 = {k for k, r in I2.items() if r["withdrawn"]}
print("withdrawn newly:", len(wd2 - wd1), "lifted:", len(wd1 - wd2),
      "of which selected:", sum(1 for k in (wd2 ^ wd1) if k[1] in S2))

# ---------------------------------------------------------------- 2 own matching
section("2. Matching recomputed from raw text, read 2 (vs stored match)")
LIN = [re.compile(p) for p in waves.LINEAGE]
SPEC = {w["id"]: [re.compile(p) for p in w["specific"]] for w in waves.WAVES}
SHAR = {w["id"]: [re.compile(p) for p in w["shared"]] for w in waves.WAVES}
mine = {}
disagree = 0
for i, (r, rec) in S2.items():
    txt = defang(r["raw"])
    spec = sorted(w for w, ps in SPEC.items() if any(p.search(txt) for p in ps))
    shar = sorted(w for w, ps in SHAR.items() if any(p.search(txt) for p in ps))
    lin = any(p.search(txt) for p in LIN)
    mine[i] = (spec, shar, lin)
    if spec != sorted(r["match"]["specific"]) or shar != sorted(r["match"]["shared"]) or lin != bool(r["match"]["lineage"]):
        disagree += 1
print("records where my match differs from the stored match:", disagree, "of", len(S2))
ind = collections.Counter(s[0][0] for i, s in mine.items() if len(s[0]) == 1 and not S2[i][1].get("withdrawn"))
amb = collections.Counter("+".join(s[0]) for i, s in mine.items() if len(s[0]) > 1)
print("indicator joins by wave:", dict(sorted(ind.items())), "total", sum(ind.values()))
print("ambiguous:", dict(amb))

# ---------------------------------------------------------------- 3 tables byte-identical
section("3. Tables: read 1 vs read 2, byte comparison")
for sub in ("", "posthoc"):
    for fn in sorted(os.listdir(d(R2, "tables", sub))):
        p2 = d(R2, "tables", sub, fn)
        if os.path.isdir(p2):
            continue
        p1 = d(R1, "tables", sub, fn)
        if not os.path.exists(p1):
            print(f"  {sub or 'brief'}/{fn}: not in read 1")
            continue
        b1, b2 = open(p1, "rb").read(), open(p2, "rb").read()
        same = b1 == b2
        extra = ""
        if not same and fn == "records.csv":
            l1 = set(b1.decode().splitlines()); l2 = set(b2.decode().splitlines())
            extra = f" (rows only in read 2: {len(l2 - l1)})"
        print(f"  {sub or 'brief'}/{fn}: {'identical' if same else 'DIFFERS'} sha256 {hashlib.sha256(b2).hexdigest()[:12]}{extra}")
fig = open(os.path.join(ROOT, "figure-reach.svg"), "rb").read()
print("figure-reach.svg sha256", hashlib.sha256(fig).hexdigest()[:12])

# ---------------------------------------------------------------- 4 removed versions
section("4. Malicious versions removed from npm version lists between the reads")
N1, N2 = npm_extract(R1), npm_extract(R2)
rec_versions = collections.defaultdict(set)
pkg_wave = {}
with open(d(R2, "tables", "records.csv")) as f:
    rows_brief = {r["id"]: r for r in csv.DictReader(f)}
with open(d(R2, "tables", "posthoc", "records.csv")) as f:
    rows_post = {r["id"]: r for r in csv.DictReader(f)}
for i, (r, rec) in S2.items():
    if r["ecosystem"] != "npm" or rec.get("withdrawn"):
        continue
    for a in rec.get("affected") or []:
        p = a.get("package", {}).get("name", "")
        rec_versions[p] |= set(a.get("versions") or [])
        pkg_wave[p] = (rows_brief.get(i, {}).get("wave") or rows_brief.get(i, {}).get("join", ""),
                       rows_post.get(i, {}).get("wave") or rows_post.get(i, {}).get("join", ""))
both200 = [p for p in N1 if N1[p]["status"] == 200 and N2.get(p, {}).get("status") == 200]
print("packuments 200 at both reads:", len(both200),
      "| statuses read1", dict(collections.Counter(x["status"] for x in N1.values())),
      "read2", dict(collections.Counter(x["status"] for x in N2.values())))
rm_pk, rm_v, kept_t, lost_t, capped = 0, 0, 0, 0, 0
bywave = collections.defaultdict(lambda: [0, 0])
time_lost_any = 0
for p in both200:
    a, b = N1[p], N2[p]
    if set(a.get("time") or {}) - set(b.get("time") or {}):
        time_lost_any += 1
    if a.get("n_versions_listed", 0) > 400 or b.get("n_versions_listed", 0) > 400:
        capped += 1
        continue
    gone = (set(a.get("versions_listed") or []) - set(b.get("versions_listed") or [])) & rec_versions.get(p, set())
    if gone:
        rm_pk += 1
        rm_v += len(gone)
        for v in gone:
            if (b.get("time") or {}).get(v):
                kept_t += 1
            else:
                lost_t += 1
        k = pkg_wave.get(p, ("?", "?"))
        bywave[k][0] += 1
        bywave[k][1] += len(gone)
print(f"packages with malicious versions removed: {rm_pk}; versions: {rm_v}; publish time kept {kept_t}, lost {lost_t}")
print("packages losing any `time` key:", time_lost_any, "| packages over 400 listed (count-only):", capped)
cap_fell = sum(1 for p in both200 if (N1[p].get("n_versions_listed", 0) > 400 or N2[p].get("n_versions_listed", 0) > 400)
               and N2[p].get("n_versions_listed", 0) < N1[p].get("n_versions_listed", 0))
print("  of which count fell:", cap_fell)
for k, v in sorted(bywave.items()):
    print(f"  (brief wave/join, post hoc wave/join) {k}: {v[0]} packages, {v[1]} versions")
mchg = sum(1 for p in both200 if sorted(N1[p].get("maintainers_h") or []) != sorted(N2[p].get("maintainers_h") or []))
print("packages whose maintainer hash list changed:", mchg)

# ---------------------------------------------------------------- 5 PyPI requests
section("5. PyPI release reads at read 2 (requests.csv)")
with open(d(R2, "requests.csv")) as f:
    req = list(csv.DictReader(f))
py = [r for r in req if r["url"].startswith("https://pypi.org/")]
print("pypi.org rows:", len(py), "statuses:", dict(collections.Counter(r["status"] for r in py)))
print("notes:", dict(collections.Counter(re.sub(r"^PyPI release JSON; ", "", r["note"]) for r in py)))
print("all rows by host and status:")
for k, v in sorted(collections.Counter((r["url"].split("/")[2], r["status"]) for r in req).items()):
    print("  ", k, v)
with open(d(R1, "requests.csv")) as f:
    req1 = list(csv.DictReader(f))
py1 = [r for r in req1 if r["url"].startswith("https://pypi.org/")]
print("read 1 pypi.org rows:", len(py1), dict(collections.Counter(r["status"] for r in py1)),
      "same URLs as read 2:", {r["url"] for r in py1} == {r["url"] for r in py})

# ---------------------------------------------------------------- 6 b and b' on W02, W11 (own code)
section("6. Own clusters, (b) and b' for indicator joins of W02 and W11, both views, read 2")


def wave_ind(wid):
    out = []
    for i, (r, rec) in S2.items():
        if rec.get("withdrawn") or r["ecosystem"] != "npm":
            continue
        if mine[i][0] == [wid]:
            out.append(rec)
    return out


def comps(nodes, links):
    """nodes: {pkg: set(hashes)}; connected components over shared hashes (BFS)."""
    by_h = collections.defaultdict(set)
    for p, hs in nodes.items():
        for h in hs:
            by_h[h].add(p)
    seen, out = set(), []
    for p in nodes:
        if p in seen:
            continue
        stack, comp = [p], set()
        seen.add(p)
        while stack:
            q = stack.pop()
            comp.add(q)
            for h in nodes[q]:
                for r2 in by_h[h]:
                    if r2 not in seen:
                        seen.add(r2)
                        stack.append(r2)
        out.append(comp)
    return out


def analyse(wid, posthoc, N):
    recs = wave_ind(wid)
    vers = collections.defaultdict(set)
    for rec in recs:
        for a in rec.get("affected") or []:
            vers[a["package"]["name"]] |= set(a.get("versions") or [])
    pk = sorted(vers)
    first, known = {}, {}
    for p in pk:
        ex = N.get(p) or {}
        hs = set(h for h in ex.get("maintainers_h") or [] if h)
        lst = ex.get("versions_listed") or []
        ph = bool(lst) and all(v.endswith("-security") for v in lst)
        if hs and not ph:
            known[p] = hs
        tt = [t(ex["time"][v]) for v in vers[p] if (ex.get("time") or {}).get(v)]
        if posthoc:
            tt = [x for x in tt if win(wid, x)]
        if tt and p in known:
            first[p] = min(tt)
    res = {"npm_packages": len(pk), "known_maint": len(known), "known_both_brief": len(first)}
    cnt = collections.Counter(h for hs in known.values() for h in hs)
    drop = {h for h, c in cnt.items() if c > 0.10 * len(known)}
    res["hashes_dropped"] = len(drop)
    for name, nodes in (("brief", {p: known[p] for p in first}),
                        ("b", {p: (known[p] - drop) or {"self:" + p} for p in first}),
                        ("b_prime", {p: known[p] - drop for p in first if known[p] - drop})):
        cs = comps(nodes, None)
        starts = sorted(min(first[p] for p in c) for c in cs)
        reach = sum(1 for s in starts[1:] if s > starts[0]) if starts else None
        share = len(nodes) / len(pk) if pk else 0
        reading = ("unknown" if share < 0.5 else "spread across clusters" if reach and reach >= 2
                   else "one further cluster" if reach == 1 else "stayed in one cluster")
        res[name] = dict(known=len(nodes), share=round(share, 3), clusters=len(cs), reach=reach, reading=reading)
        if name == "brief" and posthoc:
            gaps = [(starts[k] - starts[k - 1]).total_seconds() for k in range(1, len(starts))]
            fl = [x.replace(microsecond=0) for x in starts]
            res["simultaneous"] = dict(later=len(starts) - 1, gap_under_1s=sum(1 for g in gaps if g < 1),
                                       same_clock_second=sum(1 for k in range(1, len(fl)) if fl[k] == fl[k - 1]),
                                       within_60s=sum(1 for g in gaps if g <= 60),
                                       within_60s_of_first=sum(1 for s in starts[1:] if (s - starts[0]).total_seconds() <= 60))
    return res


for wid in ("W02", "W11"):
    for posthoc in (False, True):
        print(wid, "post hoc" if posthoc else "brief", json.dumps(analyse(wid, posthoc, N2)))
print("(read 1 extracts, post hoc view, for comparison)")
for wid in ("W02", "W11"):
    print(wid, json.dumps(analyse(wid, True, N1)))

# ---------------------------------------------------------------- 7 hashes dropped per wave (groupings.csv)
section("7. Hashes dropped under (b), from groupings.csv (read 2)")
with open(d(R2, "tables", "amendment2", "groupings.csv")) as f:
    g = list(csv.DictReader(f))
print("rows:", len(g), "columns:", list(g[0].keys()))
for r in g:
    if r.get("view") == "brief" and r.get("scope") == "indicator+window" or (r.get("wave") == "W08" and r.get("view") == "posthoc"):
        print("  ", {k: r[k] for k in r if k in ("view", "wave", "scope", "b_hashes_dropped", "hashes_dropped",
                                                  "b_dropped_hashes", "brief_clusters", "b_clusters", "brief_reading")})

# ---------------------------------------------------------------- 8 b' later clusters, and comparisons
section("8. b' output (groupings_b_unknown-read2-output.txt): reach among packages kept, and comparison counts")
rows = [l.split(",") for l in open(os.path.join(HERE, "groupings_b_unknown-read2-output.txt")) if l.startswith(("brief,", "posthoc,"))]
print("b' rows:", len(rows), "| rows with >=1 cluster under (b):", sum(1 for r in rows if r[6] not in ("", "0")),
      "| rows whose reading changes:", sum(1 for r in rows if r[-1].strip() == "1"))
for r in rows:
    if r[2] == "indicator+window" and r[1] in ("W01", "W02", "W06", "W07", "W08", "W11"):
        print(f"  {r[0]} {r[1]}: npm {r[3]}, b' known {r[9]} ({r[10]}), b' clusters {r[11]}, later clusters {r[12]}, reading {r[13]}")
for view, sub in (("brief", ""), ("posthoc", "posthoc")):
    with open(d(R2, "tables", sub, "waves.csv")) as f:
        wv = list(csv.DictReader(f))
    ccol = [c for c in wv[0] if "cluster" in c][0]
    ws = sorted({r["wave"] for r in wv if r[ccol] not in ("", "0")})
    print(f"waves with >=1 cluster, {view} view ({ccol}):", ws, len(ws))
print("analysis 2 comparisons = 2 thresholds x (brief + post hoc waves with clusters)")
gr = list(csv.DictReader(open(d(R2, "tables", "amendment2", "groupings.csv"))))
print("analysis 3: rows", len(gr), "-> comparisons", 2 * len(gr), "; rows with >=1 brief cluster",
      sum(1 for r in gr if r["brief_clusters"] not in ("", "0")), "; a_holds all", all(r["a_holds"] in ("1", "True", "yes") for r in gr),
      "; b_holds all", all(r["b_holds"] in ("1", "True", "yes") for r in gr), set(r["a_holds"] for r in gr))
vl = list(csv.DictReader(open(d(R2, "tables", "amendment2", "vendor_lists.csv"))))
print("vendor_lists.csv columns:", list(vl[0].keys()))
for r in vl:
    print("  ", ",".join(r.values()))

# ---------------------------------------------------------------- 9 the 8 modified records, and the names file
section("9. The eight modified records (wave/join in each view; what changed), and vendor_lists_names.csv")
for i in sorted(mod):
    a, b = S1[i][1], S2[i][1]
    o = lambda rec: sorted({x.get("source", "") for x in (rec.get("database_specific") or {}).get("malicious-packages-origins") or []})
    v = lambda rec: sum(len(x.get("versions") or []) for x in rec.get("affected") or [])
    rg = lambda rec: any(x.get("ranges") for x in rec.get("affected") or [])
    print(f"  {i} {S2[i][0]['ecosystem']} brief={rows_brief.get(i, {}).get('wave') or rows_brief.get(i, {}).get('join')} "
          f"posthoc={rows_post.get(i, {}).get('wave') or rows_post.get(i, {}).get('join')} "
          f"origins+{sorted(set(o(b)) - set(o(a)))} versions {v(a)}->{v(b)} ranges {rg(a)}->{rg(b)}")
with open(d(R2, "tables", "amendment2", "vendor_lists_names.csv")) as f:
    nm = list(csv.DictReader(f))
print("vendor_lists_names.csv columns:", list(nm[0].keys()), "rows:", len(nm),
      "distinct (wave, package):", len({(r.get("wave"), r.get("package")) for r in nm}),
      "distinct packages:", len({r.get("package") for r in nm}))
