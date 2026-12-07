"""LH046 December re-check (brief amendment 2): classify each re-check file and make the amendment's four comparisons.

Offline, from retained counts only. From the repository root:
    python3 -I studies/LH046/review/recheck/december.py > studies/LH046/review/recheck/december-output.txt
Reads studies/LH046/data/hours.csv (first run: September baseline, first-run shares) and
studies/LH046/data/recheck-2026-12-07T1414Z/{hours,minutes}.csv (re-check, read 7 December 2026).
Writes studies/LH046/data/recheck-2026-12-07T1414Z/files.csv (one row per re-check file, derived classes).

Definitions are the brief's (protocol 0.1) as amendment 2 applies them: the baseline is the first run's
September panel median at the nearest panel hour (3 -> 6, 9 -> 12, 15 -> 18, 21 -> 0). No fixed-threshold
reading is applied. The "fit" classes for comparison 3 are defined here, by the record writer, on 7 December
2026, after the per-file aggregates in hours.csv were seen and before the minute profiles were tabulated:
  fits     = first PushEvent in minute 0, every minute from 0 to the last PushEvent holds one, none after it
  holed    = first PushEvent in minute 0, but some minute between 0 and the last PushEvent holds none
  mid      = first PushEvent after minute 0 (pushes start mid-hour)
"""
import csv, json, math, os, statistics as st
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
D1 = os.path.join(HERE, "..", "..", "data")
D2 = os.path.join(D1, "recheck-2026-12-07T1414Z")
TYPES = ["PushEvent", "CreateEvent", "DeleteEvent", "PullRequestEvent", "PullRequestReviewEvent",
         "PullRequestReviewCommentEvent", "IssuesEvent", "IssueCommentEvent", "WatchEvent", "ForkEvent",
         "ReleaseEvent", "MemberEvent", "PublicEvent", "GollumEvent", "CommitCommentEvent", "DiscussionEvent"]
CONTROL = ["PullRequestEvent", "IssuesEvent", "IssueCommentEvent", "WatchEvent"]
NEAR = {3: 6, 9: 12, 15: 18, 21: 0}


def rd(p): return list(csv.DictReader(open(p, newline="")))
def day(r): return r["label"].rsplit("-", 1)[0]
def hr(r): return int(r["label"].rsplit("-", 1)[1])
def n(r, k): return int(r[k] or 0)
def ok(r): return r["http_status"] == "200"


def wilson(k, m, z=1.96):
    if m == 0:
        return (float("nan"), float("nan"))
    p = k / m
    c = (p + z * z / (2 * m)) / (1 + z * z / m)
    h = z * math.sqrt(p * (1 - p) / m + z * z / (4 * m * m)) / (1 + z * z / m)
    return (max(0, c - h), min(1, c + h))


def pct(k, m):
    lo, hi = wilson(k, m)
    return f"{k}/{m} ({100*k/m:.0f}%; Wilson 95% {100*lo:.0f} to {100*hi:.0f}%, assumes independent files)"


first = rd(os.path.join(D1, "hours.csv"))
panel = sorted([r for r in first if r["set"] == "panel" and ok(r)], key=lambda r: (day(r), hr(r)))
sept = [r for r in panel if day(r) <= "2026-09-30"]
base = {h: {k: st.median(n(r, k) for r in sept if hr(r) == h) for k in TYPES + ["events"]} for h in (0, 6, 12, 18)}
refs16 = [r for r in first if r["set"] == "reference" and r["label"] != "2026-04-02-14" and ok(r)]
ref_ctl = sum(st.median(n(r, k) for r in refs16) for k in CONTROL)  # sum of per-type medians, as analyse.py and record 0.3 (6,397)

rows = rd(os.path.join(D2, "hours.csv"))
rc = sorted([r for r in rows if r["set"] == "recheck"], key=lambda r: (day(r), hr(r)))
rr = [r for r in rows if r["set"] == "reread2"]
mins = defaultdict(dict)
for m in rd(os.path.join(D2, "minutes.csv")):
    mins[(m["label"], m["set"])][int(m["minute"])] = (int(m["events"]), int(m["push_events"]), int(m["create_events"]))

print("== Baseline (first run's September panel, by panel hour; amendment 2 nearest-hour rule)")
print(f"September panel files: {len(sept)}; with no PushEvent {sum(n(r,'PushEvent')==0 for r in sept)} (clean-reference test failed in record 0.3)")
for h in (0, 6, 12, 18):
    b = base[h]
    print(f"  hour {h:2d}: events {b['events']}, push {b['PushEvent']}, create {b['CreateEvent']}, delete {b['DeleteEvent']}, "
          f"control {sum(b[k] for k in CONTROL)}; types with median >= 100: {[k for k in TYPES if b[k] >= 100]}")
print(f"January to August reference: sum of the four control types' medians (16 files, hour 12): {ref_ctl}")

# --- per-file classes ---------------------------------------------------------------
fcols = ["label", "set", "date", "hour", "base_hour", "http_status", "bytes", "events", "PushEvent", "CreateEvent",
         "DeleteEvent", "control", "control_ratio_sept", "control_ratio_ref", "events_ratio", "missing", "unread", "empty",
         "short_hour", "partial_hour", "partial_push_hour", "gap_types", "shortfall_types", "outside_hour",
         "first_push_min", "last_push_min", "push_shape"]
F = []
for r in rc:
    b = base[NEAR[hr(r)]]
    f = {"label": r["label"], "set": r["set"], "date": day(r), "hour": hr(r), "base_hour": NEAR[hr(r)],
         "http_status": r["http_status"], "bytes": r["bytes"],
         "missing": int(r["http_status"] == "404"), "unread": int(not ok(r) and r["http_status"] != "404")}
    if ok(r):
        ev = n(r, "events")
        ctl = sum(n(r, k) for k in CONTROL)
        bctl = sum(b[k] for k in CONTROL)
        f.update(events=ev, PushEvent=n(r, "PushEvent"), CreateEvent=n(r, "CreateEvent"), DeleteEvent=n(r, "DeleteEvent"),
                 control=ctl, control_ratio_sept=round(ctl / bctl, 3), control_ratio_ref=round(ctl / ref_ctl, 3),
                 events_ratio=round(ev / b["events"], 3), empty=int(ev == 0),
                 short_hour=int(ev < 0.5 * b["events"]),
                 partial_hour=int(ev > 0 and (n(r, "longest_zero_run_min") >= 5 or n(r, "minutes_with_events") < 55)),
                 partial_push_hour=int(n(r, "PushEvent") > 0 and n(r, "longest_zero_push_run_min") >= 5),
                 gap_types=" ".join(k for k in TYPES if b[k] >= 100 and n(r, k) == 0),
                 shortfall_types=" ".join(k for k in TYPES if b[k] >= 100 and 0 < n(r, k) < 0.25 * b[k]),
                 outside_hour=r["outside_hour"])
        pm = [m for m, v in sorted(mins[(r["label"], r["set"])].items()) if v[1] > 0]
        if pm:
            f["first_push_min"], f["last_push_min"] = pm[0], pm[-1]
            if pm[0] > 0:
                f["push_shape"] = "mid"
            elif len(pm) == pm[-1] + 1:
                f["push_shape"] = "fits" if pm[-1] < 59 else "whole"
            else:
                f["push_shape"] = "holed"
    F.append(f)
with open(os.path.join(D2, "files.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fcols)
    w.writeheader()
    w.writerows(F)
OK = [f for f in F if f.get("events") is not None]

print("\n== Coverage (116 re-check files)")
print(f"rows {len(rc)}; HTTP 200 {sum(ok(r) for r in rc)}; 404 {sum(r['http_status']=='404' for r in rc)}; "
      f"other {sum(not ok(r) and r['http_status']!='404' for r in rc)}")
print(f"gzip ok {sum(r['gzip_ok']=='1' for r in rc)}; json errors {sum(n(r,'json_errors') for r in rc)}; "
      f"empty {sum(f['empty'] for f in OK)}; events outside their hour {sum(int(f['outside_hour'] or 0) for f in OK)}")
print(f"bytes received, all 122 rows: {sum(int(r['bytes']) for r in rows):,}; reads {min(r['utc_read'] for r in rows)} to {max(r['utc_read'] for r in rows)}")
print(f"attempts > 1: {[r['label'] for r in rows if r['attempts'] != '1']}")
print(f"partial hours (any type, >= 5-minute hole or < 55 minutes): {sum(f['partial_hour'] for f in OK)}")
print(f"short hours (events < 50% of September nearest-hour median): {sum(f['short_hour'] for f in OK)} of {len(OK)}")
print(f"events per file: median {st.median(f['events'] for f in OK):,.0f}, range {min(f['events'] for f in OK):,} to {max(f['events'] for f in OK):,}")

print("\n== Comparison 1: type gaps, re-check against the first run's panel (hour of day NOT held fixed)")
for typ in ("PushEvent", "CreateEvent", "DeleteEvent"):
    for h in (None, 3, 9, 15, 21):
        s = [f for f in OK if h is None or f["hour"] == h]
        g = sum(typ in f["gap_types"].split() for f in s)
        print(f"  {typ:11s} hour {'all' if h is None else h:>3}: {pct(g, len(s))}")
together = all((f["PushEvent"] == 0) == (f["CreateEvent"] == 0) == (f["DeleteEvent"] == 0) for f in OK)
print(f"  Push, Create and Delete zero together in every re-check file: {together}")
print("  First run, panel (recomputed from data/hours.csv, zero PushEvent):")
for name, lo, hi in (("1 Sep-14 Oct", "2026-09-01", "2026-10-14"), ("15 Oct-7 Nov", "2026-10-15", "2026-11-07")):
    s = [r for r in panel if lo <= day(r) <= hi]
    print(f"    {name}: {pct(sum(n(r,'PushEvent')==0 for r in s), len(s))}")
    print("      by hour: " + ", ".join(f"{h}: {sum(n(r,'PushEvent')==0 for r in s if hr(r)==h)}/{sum(hr(r)==h for r in s)}" for h in (0, 6, 12, 18)))
print("  Re-check by 7-day block from 8 November (description; blocks chosen by the writer after the per-file table was seen):")
import datetime as dt
d0 = dt.date(2026, 11, 8)
blocks = defaultdict(list)
for f in OK:
    k = (dt.date.fromisoformat(f["date"]) - d0).days // 7
    blocks[k].append(f)
for k in sorted(blocks):
    s = blocks[k]
    a = d0 + dt.timedelta(days=7 * k); b_ = min(a + dt.timedelta(days=6), dt.date(2026, 12, 6))
    print(f"    {a} to {b_}: no PushEvent in {sum(f['PushEvent']==0 for f in s)}/{len(s)}")
print("  Runs of consecutive re-check files without PushEvents, in time order:")
run, runs = [], []
for f in OK + [None]:
    if f is not None and f["PushEvent"] == 0:
        run.append(f["label"]); continue
    if run:
        runs.append(run); run = []
for x in runs:
    print(f"    {x[0]} to {x[-1]}: {len(x)}")
print(f"  {len(runs)} runs; longest {max(len(x) for x in runs)}; files with pushes {sum(f['PushEvent']>0 for f in OK)}")
print("  Days on which all four sampled files held no PushEvent: " + str(sum(1 for d in sorted({f['date'] for f in OK})
      if all(f['PushEvent'] == 0 for f in OK if f['date'] == d))) + f" of {len({f['date'] for f in OK})}")
print("  Re-check files with pushes: " + ", ".join(f"{f['label']} ({f['PushEvent']:,})" for f in OK if f["PushEvent"] > 0))

print("\n== Comparison 2: control types (PR, issues, issue comments, stars) against baseline, push gap vs pushes present")
for g in (True, False):
    s = [f for f in OK if ("PushEvent" in f["gap_types"].split()) == g]
    cs = [f["control_ratio_sept"] for f in s]; cr = [f["control_ratio_ref"] for f in s]; er = [f["events_ratio"] for f in s]
    c = [f["control"] for f in s]; e = [f["events"] for f in s]
    print(f"  {'push gap' if g else 'pushes present'}: n={len(s)}; control median {st.median(c):,.0f} ({min(c):,}-{max(c):,}); "
          f"events median {st.median(e):,.0f} ({min(e):,}-{max(e):,})")
    print(f"     control ratio to September nearest-hour median: median {st.median(cs):.2f} ({min(cs):.2f}-{max(cs):.2f}); "
          f"to Jan-Aug reference ({ref_ctl:,.0f}): median {st.median(cr):.2f}; all-events ratio (Sept): median {st.median(er):.2f}")
for name, lo, hi in (("1 Sep-14 Oct", "2026-09-01", "2026-10-14"), ("15 Oct-7 Nov", "2026-10-15", "2026-11-07")):
    for g in (True, False):
        s = [r for r in panel if lo <= day(r) <= hi and (n(r, "PushEvent") == 0) == g]
        cs = [sum(n(r, k) for k in CONTROL) / sum(base[hr(r)][k] for k in CONTROL) for r in s]
        cr = [sum(n(r, k) for k in CONTROL) / ref_ctl for r in s]
        print(f"  first run {name}, {'push gap' if g else 'pushes present'}: n={len(s)}; control ratio to September same-hour median {st.median(cs):.2f}; "
              f"to Jan-Aug reference {st.median(cr):.2f}")
print("  Types present in push-free re-check files (files holding at least one): " + ", ".join(
    f"{k} {sum(1 for r in rc if n(r,'PushEvent')==0 and n(r,k)>0)}" for k in TYPES))
nf = [f for f in OK if f["PushEvent"] == 0]
print("  Shortfall types (below 25% of September median) in push-free files: " + str(dict(
    sorted(defaultdict(int, {k: sum(k in f['shortfall_types'].split() for f in nf) for k in TYPES}).items()))))

print("\n== Comparison 3: within-hour shape of files with a partial push hour")
pp = [f for f in OK if f["partial_push_hour"]]
pw = [f for f in OK if f["PushEvent"] > 0]
print(f"files with pushes {len(pw)}; partial push hours {len(pp)}; whole push hours {[f['label'] for f in pw if not f['partial_push_hour']]}")
for shape in ("fits", "holed", "mid", "whole"):
    s = [f for f in pp if f.get("push_shape") == shape]
    print(f"  {shape}: {len(s)}: " + ", ".join(f"{f['label']} [{f['first_push_min']}-{f['last_push_min']}]" for f in s))
st_ = [f["last_push_min"] for f in pp if f.get("push_shape") in ("fits", "holed")]
if st_:
    print(f"  last push minute where pushes start at minute 0: median {st.median(st_)}, range {min(st_)}-{max(st_)}")
print("  per-minute PushEvents in partial push hours that are not 'fits' (minutes 0-59):")
for f in pp:
    if f.get("push_shape") != "fits":
        m = mins[(f["label"], "recheck")]
        print(f"    {f['label']}: " + " ".join(str(m.get(i, (0, 0, 0))[1]) for i in range(60)))
print("  PushEvents in minute 0 of files with pushes: " + ", ".join(
    f"{f['label']}: {mins[(f['label'],'recheck')].get(0,(0,0,0))[1]}" for f in pw))
pv = [f["PushEvent"] for f in pw]
print(f"  PushEvents per file with pushes: median {st.median(pv):,.0f} ({min(pv):,}-{max(pv):,}); first run 15 Oct-7 Nov median "
      f"{st.median(n(r,'PushEvent') for r in panel if day(r)>='2026-10-15' and n(r,'PushEvent')>0):,.0f}")

print("\n== Comparison 4: stability of the six files re-read a second time")
fb = {}
for r in first:
    if r["set"] != "reread" and r["label"] not in fb:
        fb[r["label"]] = r
fre = {r["label"]: r for r in first if r["set"] == "reread"}
for r in rr:
    o, o2 = fb[r["label"]], fre.get(r["label"])
    same = o["sha256"] == r["sha256"] and o["bytes"] == r["bytes"]
    print(f"  {r['label']}: 8 Nov {o['utc_read']} {o['bytes']} {o['sha256'][:16]} events {o['events']} push {o['PushEvent']}; "
          f"8 Nov re-read {o2['sha256'][:16] if o2 else '-'}; 7 Dec {r['utc_read']} {r['bytes']} {r['sha256'][:16]} "
          f"events {r['events']} push {r['PushEvent']}; {'same' if same else 'DIFFERENT'}; LM {r['last_modified']} (was {o['last_modified']})")

print("\n== Payload shape and Last-Modified (measures kept from protocol 0.1)")
ks = defaultdict(int); refts = defaultdict(int)
for r in rc:
    pk = json.loads(r["push_payload_keys"] or "{}")
    if pk:
        ks[(tuple(sorted(pk)), all(v == n(r, "PushEvent") for v in pk.values()))] += 1
    for k, v in json.loads(r["create_ref_types"] or "{}").items():
        refts[k] += v
print(f"  push payload key sets: {dict(ks)}; push with commits: {sum(n(r,'push_with_commits') for r in rc)}; CreateEvent ref_type: {dict(refts)}")
from email.utils import parsedate_to_datetime
lat = []
for r in rows:
    t = parsedate_to_datetime(r["last_modified"]).astimezone(dt.timezone.utc)
    end = dt.datetime.fromisoformat(day(r)).replace(tzinfo=dt.timezone.utc) + dt.timedelta(hours=hr(r) + 1)
    lat.append((t - end).total_seconds() / 60)
print(f"  minutes from end of hour to Last-Modified, all 122 rows: min {min(lat):.1f}, median {st.median(lat):.1f}, max {max(lat):.1f}")

print("\n== Type gaps and shortfalls of every type over the 116 re-check files (brief's definitions, September nearest-hour baseline)")
gc = defaultdict(int); sc = defaultdict(int)
for f in OK:
    for t in f["gap_types"].split():
        gc[t] += 1
    for t in f["shortfall_types"].split():
        sc[t] += 1
print(f"  gaps: {dict(gc)}")
print(f"  shortfalls (above zero, under 25% of baseline): {dict(sc)}")
pr = [f for f in OK if "PullRequestReviewCommentEvent" in f["gap_types"].split()]
print(f"  PullRequestReviewCommentEvent gap: {len(pr)} files, {sum(f['PushEvent']==0 for f in pr)} of them without pushes; "
      f"median PRRC per re-check file {st.median(n(r,'PullRequestReviewCommentEvent') for r in rc)}")
for name, lo, hi in (("Sep", "2026-09-01", "2026-09-30"), ("1 Sep-14 Oct", "2026-09-01", "2026-10-14"), ("15 Oct-7 Nov", "2026-10-15", "2026-11-07")):
    v = [n(r, "PullRequestReviewCommentEvent") for r in panel if lo <= day(r) <= hi]
    print(f"  first run panel {name}: PRRC zero in {sum(x==0 for x in v)}/{len(v)}, median {st.median(v)}")
