"""R-0264 reader-and-inference review: per-series EPSS score ratio and percentile change
on chosen days, for the 18 series in data/tables.json (as of the read of 7 December).
Offline; reads only data/tables.json. Replay:
    python3 -I studies/LH048/review/r0264_epss_days.py > studies/LH048/review/r0264_epss_days.txt
"""
import json, pathlib
here = pathlib.Path(__file__).resolve().parent.parent
t = json.loads((here / "data" / "tables.json").read_text())
f = t["as_of"]["2026-12-07T1413Z"]["flaws"]
series = {}
for group in ("named_identified", "ambiguous_candidates", "linked_set"):
    for cve, v in f[group].items():
        series[cve] = (group, {r["date"]: r for r in v["measure2_epss"]["series"]})
pairs = [("2026-11-20", "2026-11-21"), ("2026-11-24", "2026-11-25"), ("2026-11-30", "2026-12-01"), ("2026-11-24", "2026-12-01")]
for a, b in pairs:
    print(f"== {a} -> {b}: score ratio (b/a), percentile a -> b")
    moved = 0
    for cve, (g, s) in sorted(series.items()):
        if a in s and b in s:
            ra, rb = s[a], s[b]
            ratio = rb["epss"] / ra["epss"]
            moved += ra["epss"] != rb["epss"]
            print(f"  {cve:16} {g:20} {ra['epss']:.5f} -> {rb['epss']:.5f}  ratio {ratio:.3f}  pct {ra['percentile']:.3f} -> {rb['percentile']:.3f}")
        else:
            print(f"  {cve:16} {g:20} date missing")
    print(f"  series whose score changed: {moved}")
