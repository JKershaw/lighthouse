"""R-0246 stage 2: recompute, from LH046's retained counts, each figure the
later-evidence notice in articles/what-we-can-see.md (v1.1) states.
Replay: python3 -I studies/LH003/review/check_notice.py studies/LH046/data/hours.csv
"""
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
CONTROL = ["PullRequestEvent", "IssuesEvent", "IssueCommentEvent", "WatchEvent"]
def ctrl(r): return sum(int(r[k]) for k in CONTROL)
by = {}
for r in rows: by.setdefault(r["label"], r)
for lab in ["2026-01-01-12", "2026-08-01-12", "2026-08-15-12"]:
    r = by[lab]; e = int(r["events"]); p = int(r["PushEvent"])
    print(f"{lab}: control types {ctrl(r)}, push share {100*p/e:.1f}%")
panel = [r for r in rows if r["set"] == "panel"]
def nopush(r): return int(r["PushEvent"]) == 0 and int(r["CreateEvent"]) == 0 and int(r["DeleteEvent"]) == 0
before = [r for r in panel if r["label"] < "2026-10-15"]
after = [r for r in panel if r["label"] >= "2026-10-15"]
for name, s in [("all", panel), ("1 Sep-14 Oct", before), ("15 Oct-7 Nov", after)]:
    n = sum(nopush(r) for r in s)
    print(f"panel {name}: {n}/{len(s)} files with no Push, Create or Delete ({100*n/len(s):.1f}%)")
print("panel dates:", min(r['label'] for r in panel), "to", max(r['label'] for r in panel))
