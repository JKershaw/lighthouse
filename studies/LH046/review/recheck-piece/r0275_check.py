"""R-0275 recheck of the GH Archive piece's resolution: recomputes the new figures.
Offline, from retained counts only. Run: python3 -I studies/LH046/review/recheck-piece/r0275_check.py"""
import csv, statistics as st, pathlib
D = pathlib.Path(__file__).resolve().parents[2] / "data"
CTRL = ["PullRequestEvent", "IssuesEvent", "IssueCommentEvent", "WatchEvent"]
rows = lambda p: list(csv.DictReader(open(p, newline="")))
first = rows(D / "hours.csv"); rec = rows(D / "recheck-2026-12-07T1414Z" / "hours.csv")
n = lambda r, k: int(r[k] or 0)
ctrl = lambda r: sum(n(r, k) for k in CTRL)

print("== A. December control per file (the piece's 2,896), by push status")
ok = [r for r in rec if r["http_status"] == "200"]
for name, s in [("all", ok), ("no pushes", [r for r in ok if n(r, "PushEvent") == 0]), ("with pushes", [r for r in ok if n(r, "PushEvent") > 0])]:
    c = sorted(ctrl(r) for r in s)
    print(f"  {name}: n={len(c)} median {st.median(c):,.1f} min {c[0]:,} max {c[-1]:,}")
print("  sets in recheck csv:", sorted({r['set'] for r in rec}), "rows", len(rec), "http200", len(ok))
dup = {}
for r in rec: dup[r["label"]] = dup.get(r["label"], 0) + 1
print("  labels read more than once:", {k: v for k, v in dup.items() if v > 1})
rc = [r for r in ok if r["set"] == "recheck"]
c = [ctrl(r) for r in rc]
print(f"  set=='recheck' only: n={len(c)} median {st.median(c):,.1f}; no pushes {st.median([ctrl(r) for r in rc if n(r,'PushEvent')==0]):,.1f}; with {st.median([ctrl(r) for r in rc if n(r,'PushEvent')>0]):,.1f}")

print("\n== B. August noon control (212 and 189)")
for r in first:
    if r["set"] == "reference" and r["label"].startswith("2026-08"):
        print(f"  {r['label']}: control {ctrl(r)}")

print("\n== C. January to August noon totals (153,453 to 170,586 in 15 of 16)")
ref = sorted([r for r in first if r["set"] == "reference" and r["label"].endswith("-12")], key=lambda r: r["label"])
t = [(r["label"], n(r, "events"), n(r, "PushEvent") / n(r, "events")) for r in ref]
inband = [x for x in t if 153453 <= x[1] <= 170586]
print(f"  n={len(t)}, in band {len(inband)}, outside {[x[:2] for x in t if x not in inband]}")
print("  push share by date:", ", ".join(f"{l[5:10]} {s:.3f}" for l, _, s in t))

print("\n== D. December within-hour: files with pushes from minute 0 that stop, start again")
M = rows(D / "recheck-2026-12-07T1414Z" / "minutes.csv")
print("  minutes.csv columns:", list(M[0].keys())[:8])
pm = {}
for m in M:
    if m["set"] == "recheck":
        pm.setdefault(m["label"], [0] * 60)[int(m["minute"])] = int(m["push_events"] or 0)
withp = [r["label"] for r in rc if n(r, "PushEvent") > 0]
from0, mid, full, resume = [], [], [], []
for l in withp:
    p = pm[l]; on = [i for i, v in enumerate(p) if v > 0]
    gaps, run = [], 0
    for v in p:
        run = run + 1 if v == 0 else 0
        gaps.append(run)
    partial = max(gaps) >= 5
    if not partial: full.append(l); continue
    if on[0] == 0:
        from0.append(l)
        if any(p[i] == 0 for i in range(on[0], on[-1] + 1) if max(gaps[i:on[-1]+1] or [0]) >= 5): resume.append(l)
    else: mid.append(l)
print(f"  with pushes {len(withp)}; all hour {len(full)}; partial {len(from0)+len(mid)}; from minute 0 {len(from0)}; mid-hour start {len(mid)}")
print(f"  from minute 0 with a gap of 5+ minutes before the last push (stop and resume): {resume}")

print("\n== E. Whole days, control per file: hours without pushes against hours with pushes (any) and with pushes all hour")
FW = {r["label"]: r for r in first if r["http_status"] == "200"}
for d in ["2026-10-14", "2026-10-26", "2026-11-05"]:
    fs = [FW[f"{d}-{h}"] for h in range(24) if f"{d}-{h}" in FW]
    off = [ctrl(r) for r in fs if n(r, "PushEvent") == 0]
    on = [ctrl(r) for r in fs if n(r, "PushEvent") > 0]
    full_ = [ctrl(r) for r in fs if n(r, "PushEvent") > 0 and int(r["longest_zero_push_run_min"] or 0) < 5]
    f = lambda x: f"n={len(x)} median {st.median(x):,.0f}" if x else "n=0"
    print(f"  {d} ({len(fs)} hours): no pushes {f(off)}; any pushes {f(on)}; pushes all hour {f(full_)}")

print("\n== F. All other kinds (events less PushEvent, CreateEvent, DeleteEvent): August noon files against December sample")
oth = lambda r: n(r, "events") - n(r, "PushEvent") - n(r, "CreateEvent") - n(r, "DeleteEvent")
for r in ref:
    if r["label"].startswith("2026-08") or r["label"] == "2026-01-01-12":
        print(f"  {r['label']}: other kinds {oth(r):,} (create {n(r,'CreateEvent'):,}, delete {n(r,'DeleteEvent'):,}); control {ctrl(r):,}")
for name, s in [("all 116", rc), ("no pushes", [r for r in rc if n(r,'PushEvent')==0]), ("with pushes", [r for r in rc if n(r,'PushEvent')>0])]:
    o = [oth(r) for r in s]
    print(f"  December {name}: other kinds median {st.median(o):,.1f} (min {min(o):,}, max {max(o):,})")
sep = [r for r in first if r["set"] == "panel" and r["label"].startswith("2026-09")]
print(f"  September panel (120): other kinds median {st.median([oth(r) for r in sep]):,.1f}")
