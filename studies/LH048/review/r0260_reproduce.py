"""R-0260: independent reproduction of LH048 interim (record 0.1) figures from raw retained bodies.

Reads only studies/LH048/data/read-*/ (gzipped raw bodies and read_log.json). Does not import
scripts/tabulate.py or review/interim_digest.py, and does not read tables.json. Offline.
Replay: python3 -I studies/LH048/review/r0260_reproduce.py > studies/LH048/review/r0260_reproduce.txt
"""
import gzip
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
READS = sorted(p for p in DATA.iterdir() if p.is_dir() and p.name.startswith("read-"))
CHAINS = {"CVE-2026-33096": "W", "CVE-2026-43715": "S1", "CVE-2026-98432": "L", "CVE-2026-113192": "C1/C2 cand"}
ALL = None  # filled from EPSS URL


def load(p):
    return json.loads(gzip.open(p).read())


def band(score):
    s = float(score)
    if s == 0:
        return "None"
    return "Low" if s < 4 else "Medium" if s < 7 else "High" if s < 9 else "Critical"


print("Reads:", [r.name for r in READS])

# ---------- EPSS ----------
merged = {}  # cve -> date -> (epss, pct, read)
diffs = []
newest = {}  # read -> cve -> (date, epss, pct)
for r in READS:
    newest[r.name] = {}
    for f in sorted(r.glob("epss_*.raw.gz")):
        body = load(f)
        for d in body["data"]:
            cve = d["cve"]
            pts = [(d["date"], d["epss"], d["percentile"])] + [
                (t["date"], t["epss"], t["percentile"]) for t in d.get("time-series", [])
            ]
            nd = max(pts)
            newest[r.name][cve] = (nd[0], float(nd[1]), float(nd[2]))
            for dt, e, p in pts:
                ser = merged.setdefault(cve, {})
                if dt in ser:
                    if float(ser[dt][0]) != float(e) or float(ser[dt][1]) != float(p):
                        diffs.append((cve, dt, ser[dt], (e, p, r.name)))
                else:
                    ser[dt] = (float(e), float(p), r.name)
ALL = sorted(merged)
print("\nEPSS: CVEs held:", len(ALL))
print("Later-read differences for a date already held (value compared numerically):", len(diffs))
for x in diffs[:10]:
    print("  ", x)

E2 = date(2026, 10, 27)
V = {"CVE-2026-98432": date(2026, 10, 15), "CVE-2026-43715": date(2026, 6, 29),
     "CVE-2026-33096": date(2026, 4, 14), "CVE-2026-113192": date(2026, 10, 20)}
print("\nPer-series summary and steps (day-on-day factor >= 2, consecutive dates only):")
steps_all = {}
for cve in ALL:
    ser = merged[cve]
    ds = sorted(ser)
    gaps = [(a, b) for a, b in zip(ds, ds[1:]) if date.fromisoformat(b) - date.fromisoformat(a) != timedelta(1)]
    st = []
    for a, b in zip(ds, ds[1:]):
        if date.fromisoformat(b) - date.fromisoformat(a) != timedelta(1):
            continue
        x, y = ser[a][0], ser[b][0]
        if x > 0 and y > 0 and (y / x >= 2 or x / y >= 2):
            st.append((b, x, y, round(max(y / x, x / y), 2), "up" if y > x else "down"))
    steps_all[cve] = st
    hi = max(ds, key=lambda d: (ser[d][0], -ds.index(d)))
    first_hi = min(d for d in ds if ser[d][0] == ser[hi][0])
    above = any(ser[d][1] > 0.5 for d in ds)
    tag = CHAINS.get(cve, "linked")
    print(f"{cve} [{tag}] dates {len(ds)} {ds[0]}..{ds[-1]} gaps={gaps} last={ser[ds[-1]][0]} pct={ser[ds[-1]][1]} "
          f"max={ser[hi][0]} first_on={first_hi} pct>0.5 ever={above}")
    for s in st:
        dd = date.fromisoformat(s[0])
        extra = f" fromE2={(dd - E2).days} fromV={(dd - V[cve]).days}" if cve in V else ""
        print(f"    STEP {s}{extra}")

print("\nNewest-date score at each read (chains):")
for cve in CHAINS:
    print(cve, [(newest[r][cve][0], newest[r][cve][1]) for r in newest])

# per-date change counts
dates = sorted({d for c in ALL for d in merged[c]})
print("\nDates with >4 of 18 series changed vs previous day (both days held):")
for a, b in zip(dates, dates[1:]):
    held = [c for c in ALL if a in merged[c] and b in merged[c]]
    ch = [c for c in held if merged[c][a][0] != merged[c][b][0]]
    if len(ch) > 4:
        print(f"  {b}: {len(ch)} of {len(held)} held both days")
same = [c for c in ALL if merged[c]["2026-12-01"][0] == merged[c]["2026-11-24"][0]]
notsame = [(c, merged[c]["2026-11-24"][0], merged[c]["2026-12-01"][0]) for c in ALL if c not in same]
print(f"Same score on 1 Dec as on 24 Nov: {len(same)} of {len(ALL)}; not: {notsame}")
for d in ["2026-11-24", "2026-11-25", "2026-11-30", "2026-12-01"]:
    print(" ", d, "CVE-2026-43715", merged["CVE-2026-43715"][d])

# ---------- KEV ----------
print("\nKEV per read:")
for r in READS:
    k = load(r / "kev.raw.gz")
    ids = {v["cveID"] for v in k["vulnerabilities"]}
    hits = sorted(ids & set(ALL))
    print(f"  {r.name}: version {k['catalogVersion']} released {k['dateReleased']} count {k['count']} "
          f"len {len(k['vulnerabilities'])} unique {len(ids)} hits {hits}")
    # also search raw text for any of the 18 numbers, in any field
    raw = gzip.open(r / "kev.raw.gz").read().decode("utf8", "replace")
    rawhits = [c for c in ALL if c in raw]
    print(f"      raw-text hits: {rawhits}")

# ---------- ratings ----------
def chrome_words(r):
    f = r / "chrome_release.raw.gz"
    raw = gzip.open(f).read()
    if len(raw) < 200:
        return None
    t = re.sub(r"<[^>]+>", "", raw.decode("utf8", "replace"))
    t = re.sub(r"\s+", " ", t)
    return {m.group(2): m.group(1) for m in re.finditer(r"\]\s*(Critical|High|Medium|Low)\s+(CVE-\d{4}-\d+)", t)}


def ratings(r, cve, cw):
    """List of (source, label, band) seen at read r. Band None for non-CVSS words."""
    out = []
    p = r / f"cve_org_{cve}.raw.gz"
    if p.exists():
        c = load(p)
        cont = c.get("containers", {})
        for name, ctr in [("cna", cont.get("cna", {}))] + [("adp:" + a.get("providerMetadata", {}).get("shortName", "?"), a) for a in cont.get("adp", [])]:
            for m in ctr.get("metrics", []):
                for key, v in m.items():
                    if key.startswith("cvssV"):
                        out.append((f"cve.{name}.{key}", v["baseScore"], band(v["baseScore"])))
                    elif key == "other":
                        cont_ = v.get("content", {})
                        opts = cont_.get("options")
                        if opts:
                            out.append((f"cve.{name}.ssvc", json.dumps(opts), None))
    p = r / f"nvd_{cve}.raw.gz"
    if p.exists():
        n = load(p)
        vs = n.get("vulnerabilities", [])
        if vs:
            c = vs[0]["cve"]
            out.append(("nvd.status", c.get("vulnStatus") + " " + c.get("lastModified"), None))
            for key, lst in c.get("metrics", {}).items():
                for m in lst:
                    if "cvssData" in m:
                        out.append((f"nvd.{key}.{m.get('type', 'NOTYPE')}.{m.get('source', '?')[:8]}", m["cvssData"]["baseScore"], band(m["cvssData"]["baseScore"])))
                    else:
                        out.append((f"nvd.{key}", json.dumps(m.get("ssvcData", {}).get("options")), None))
            ce = [k for k in c if k.startswith("cisa")]
            if ce:
                out.append(("nvd.cisaFields", ce, None))
    if cve == "CVE-2026-33096":
        p = r / f"msrc_{cve}.raw.gz"
        if p.exists():
            v = load(p)["value"][0]
            out.append(("msrc", (v["severity"], v["impact"], v["baseScore"], v["exploited"], v["publiclyDisclosed"], v["latestRevisionDate"]), None))
    if cw is not None and cve in cw:
        out.append(("chrome.word", cw[cve], cw[cve]))
    return out


print("\nRatings per read (raw CVE record, NVD, MSRC, Chrome note):")
prev = {}
m4 = {}
for r in READS:
    k = load(r / "kev.raw.gz")
    kev = {v["cveID"] for v in k["vulnerabilities"]}
    cw = chrome_words(r)
    print(f"  {r.name}: chrome note {'UNAVAILABLE' if cw is None else str(len(cw)) + ' entries with a word'}")
    for cve in ALL:
        rs = ratings(r, cve, cw)
        bands = {b for _, _, b in rs if b}
        if cve in CHAINS:
            key = [(s, str(l)) for s, l, _ in rs]
            if prev.get(cve) != key:
                print(f"    {cve}: {rs}")
            prev[cve] = key
        hc = "yes" if bands & {"High", "Critical"} else ("unknown" if not rs or cw is None and cve not in CHAINS and not bands & {"High", "Critical"} else "no")
        # unknown if no High/Critical seen and some source unavailable (chrome note) for a Chrome flaw
        if not bands & {"High", "Critical"}:
            hc = "unknown" if (cw is None and cve not in ("CVE-2026-33096", "CVE-2026-43715", "CVE-2026-98432")) else "no"
        pct = newest[r.name].get(cve)
        low = None if pct is None else pct[2] <= 0.5
        notk = cve not in kev
        m4.setdefault(r.name, {})[cve] = (hc, pct, notk, bands)

print("\nMeasure 4 per read (HighOrCritical, newest-date percentile <= 0.5, not in KEV):")
for rn, d in m4.items():
    row = []
    for cve in CHAINS:
        hc, pct, notk, _ = d[cve]
        allp = hc == "yes" and pct[2] <= 0.5 and notk
        row.append(f"{CHAINS[cve]}={'YES' if allp else 'no'}({pct[2]:.3f},{hc},{'notKEV' if notk else 'KEV'})")
    linked = [c for c in ALL if c not in CHAINS]
    yes = [c for c in linked if d[c][0] == "yes" and d[c][1][2] <= 0.5 and d[c][2]]
    unk = [c for c in linked if d[c][0] == "unknown"]
    row.append(f"linked yes {len(yes)}/14 unknown {unk} bands_of_unknown {[sorted(d[c][3]) for c in unk]}")
    print(" ", rn, "; ".join(row))
    lp = [d[c][1][2] for c in linked]
    print(f"     linked percentile range {min(lp)}..{max(lp)}")

print("\nLinked set ever above 0.5 percentile:", [c for c in ALL if c not in CHAINS and any(v[1] > 0.5 for v in merged[c].values())])
print("Linked set steps:", {c: steps_all[c] for c in ALL if c not in CHAINS and steps_all[c]})
sys.stdout.flush()
