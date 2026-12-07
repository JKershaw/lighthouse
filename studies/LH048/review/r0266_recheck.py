"""R-0266 recheck of LH048 interim: recompute, from the raw EPSS bodies (not tables.json),
the figures the resolution of R-0260/R-0264 wrote: the other 17 series' day-on-day score
ratios on 25 November and 1 December, the Safari flaw's (CVE-2026-43715) ratios, its
24 November percentile, and the count returning to the 24 November value. Also cross-checks
the same ratios against data/tables.json. Offline. Replay:
    python3 -I studies/LH048/review/r0266_recheck.py > studies/LH048/review/r0266_recheck.txt
"""
import gzip, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
SAFARI = "CVE-2026-43715"
merged, conflicts = {}, 0
for d in sorted(root.glob("data/read-*")):
    for f in sorted(d.glob("epss_*.raw.gz")):
        body = json.loads(gzip.decompress(f.read_bytes()))
        for item in body["data"]:
            rows = [item] + item.get("time-series", [])
            for r in rows:
                key = (item["cve"], r["date"])
                val = (float(r["epss"]), float(r["percentile"]))
                if key in merged and merged[key][0] != val[0]:
                    conflicts += 1
                merged.setdefault(key, val)
print("raw EPSS bodies merged; score conflicts between reads:", conflicts)
cves = sorted({c for c, _ in merged})
print("series:", len(cves))
def ratios(a, b):
    out = {}
    for c in cves:
        if (c, a) in merged and (c, b) in merged:
            out[c] = merged[(c, b)][0] / merged[(c, a)][0]
    return out
for a, b in [("2026-11-24", "2026-11-25"), ("2026-11-30", "2026-12-01")]:
    r = ratios(a, b)
    others = {c: v for c, v in r.items() if c != SAFARI}
    moved = sum(1 for v in r.values() if v != 1.0)
    print(f"{a} -> {b}: {len(r)} series with both dates, {moved} changed")
    print(f"  other {len(others)}: min {min(others.values()):.4f} max {max(others.values()):.4f}"
          f"  (2 dp {min(others.values()):.2f} to {max(others.values()):.2f})")
    print(f"  Safari {SAFARI}: {r[SAFARI]:.4f} (3 dp {r[SAFARI]:.3f}, 2 dp {r[SAFARI]:.2f})")
    print(f"  Safari score {merged[(SAFARI,a)][0]} -> {merged[(SAFARI,b)][0]}, percentile {merged[(SAFARI,a)][1]} -> {merged[(SAFARI,b)][1]}")
same = [c for c in cves if merged[(c, "2026-11-24")][0] == merged[(c, "2026-12-01")][0]]
diff = [c for c in cves if c not in same]
print("same score on 1 December as on 24 November:", len(same), "of", len(cves), "; differ:", diff)
print("Safari 22 November:", merged.get((SAFARI, "2026-11-22")), " 24 November:", merged.get((SAFARI, "2026-11-24")))
# Cross-check against tables.json
t = json.loads((root / "data" / "tables.json").read_text())
f = t["as_of"]["2026-12-07T1413Z"]["flaws"]
mism = 0
for g in ("named_identified", "ambiguous_candidates", "linked_set"):
    for c, v in f[g].items():
        for row in v["measure2_epss"]["series"]:
            if (c, row["date"]) in merged and abs(merged[(c, row["date"])][0] - row["epss"]) > 1e-12:
                mism += 1
print("tables.json score values differing from raw merge:", mism)
