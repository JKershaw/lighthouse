"""R-0234 stage two: reproduce the piece's key figures from LH002's retained tables.
Run: python3 -I studies/LH002/review/r0234_check.py (from the repository root)."""
import csv, statistics, sys
from datetime import datetime, timezone
from pathlib import Path
D = Path(sys.argv[0]).resolve().parent.parent / "data"
rel = datetime(2026, 4, 2, 14, 48, 7, tzinfo=timezone.utc)
end = datetime(2026, 4, 22, 23, 59, 59, tzinfo=timezone.utc)
print("days from release to window end: %.2f" % ((end - rel).total_seconds() / 86400))
rows = list(csv.DictReader(open(D / "R03_mcp_pin_history.csv")))
lags = [float(r["lag_days_from_publication"]) for r in rows if r["lag_days_from_publication"]]
print("R03 exact-pin moves with a lag:", len(lags))
print("  min %.1f max %.1f median %.2f" % (min(lags), max(lags), statistics.median(lags)))
print("  within 3.0 days:", sum(l <= 3.0 for l in lags), " within 3.5 days:", sum(l <= 3.5 for l in lags))
w = [r for r in rows if r["committed_utc"].startswith("2026-04")]
print("  window move(s):", [(r["committed_utc"], r["lag_days_from_publication"]) for r in w])
print("  rank of window lag among", len(lags), ":", sorted(lags).index(float(w[0]["lag_days_from_publication"])) + 1)
c = [r for r in csv.DictReader(open(D / "propagation_candidates.csv")) if r["after"] in ("1.27.0", "==1.27.0") or r["candidate_link"].startswith("uptake")]
seen = {}
for r in c:
    seen.setdefault((r["repo"], r["commit"]), r)
print("distinct commits taking up 1.27.0:", len(seen))
for (repo, com), r in sorted(seen.items(), key=lambda x: x[1]["committed_utc"]):
    print("  %s %s lag %s h = %.1f d, author_class %s" % (repo, r["committed_utc"], r["lag_hours_from_release"], float(r["lag_hours_from_release"]) / 24, r["author_class"]))
pr = list(csv.DictReader(open(D / "pypi_releases_in_window.csv")))
for r in pr:
    if "lean" in "".join(r.values()) and "0.26.0" in "".join(r.values()):
        print("R03 release row:", r)

# Second pass: the record counts 18 moves "to the newest release"; one exact-pin row is a step back
# (==1.17.0 while the newest was 1.18.0). Exclude rows whose pin is not the newest stable at commit.
new = [r for r in rows if r["lag_days_from_publication"] and r["mcp_spec"] == "==" + r["latest_stable_mcp_at_commit"]]
nl = [float(r["lag_days_from_publication"]) for r in new]
print("exact pins to the newest stable at commit:", len(nl))
print("  min %.1f max %.1f median %.2f" % (min(nl), max(nl), statistics.median(nl)))
print("  within 3.0 days:", sum(l <= 3.0 for l in nl), " within 3.3 days:", sum(l <= 3.3 for l in nl))
print("  window lag 6.2 rank:", sorted(nl).index(6.2) + 1, "of", len(nl))
print("  first such pin:", new[0]["committed_utc"])
