"""R-0268 recheck: recompute the figures the R-0261/R-0265 resolution cites.
Reads only the retained CSVs. Replay from the repository root:
python3 -I studies/LH046/review/recheck/r0268_check.py > studies/LH046/review/recheck/r0268_check.txt
"""
import csv, statistics as st
from collections import defaultdict
from datetime import date

CTRL = ["PullRequestEvent", "IssuesEvent", "IssueCommentEvent", "WatchEvent"]
NEAR = {3: 6, 9: 12, 15: 18, 21: 0}

def rows(p):
    with open(p, newline="") as f:
        return list(csv.DictReader(f))

def parse(label):
    y, m, d, h = label.split("-")
    return date(int(y), int(m), int(d)), int(h)

first = rows("studies/LH046/data/hours.csv")
rc = [r for r in rows("studies/LH046/data/recheck-2026-12-07T1414Z/hours.csv") if r["set"] == "recheck"]
panel = [r for r in first if r["set"] == "panel"]
ctrl = lambda r: sum(int(r[t]) for t in CTRL)
nopush = lambda r: int(r["PushEvent"]) == 0

# September nearest-hour baselines, two ways
base_sum, base_med = {}, {}
for h in (0, 6, 12, 18):
    sep = [r for r in panel if parse(r["label"])[0].month == 9 and parse(r["label"])[1] == h]
    base_sum[h] = sum(st.median(int(r[t]) for r in sep) for t in CTRL)
    base_med[h] = st.median(ctrl(r) for r in sep)
    print(f"Sept hour {h:2d}: n={len(sep)} sum of type medians {base_sum[h]} median of sums {base_med[h]}")

def ratios(files, hourmap, base):
    g = {True: [], False: []}
    for r in files:
        d, h = parse(r["label"])
        g[nopush(r)].append(ctrl(r) / base[hourmap(h)])
    return g

print("\nControl ratio medians (no pushes / with pushes):")
for name, base in (("sum of type medians", base_sum), ("median of sums", base_med)):
    g = ratios(rc, lambda h: NEAR[h], base)
    print(f"  re-check [{name}]: {st.median(g[True]):.3f} (n={len(g[True])}) / {st.median(g[False]):.3f} (n={len(g[False])})")
    oct15 = [r for r in panel if parse(r["label"])[0] >= date(2026, 10, 15)]
    early = [r for r in panel if parse(r["label"])[0] < date(2026, 10, 15)]
    for lab, fs in (("first run from 15 Oct", oct15), ("first run 1 Sep-14 Oct", early)):
        g = ratios(fs, lambda h: h, base)
        print(f"  {lab} [{name}]: {st.median(g[True]):.3f} (n={len(g[True])}) / {st.median(g[False]):.3f} (n={len(g[False])})")

print("\nRe-check without pushes:", sum(nopush(r) for r in rc), "of", len(rc))
print("PushEvent/CreateEvent/DeleteEvent absent together:",
      sum(all(int(r[t]) == 0 for t in ("PushEvent", "CreateEvent", "DeleteEvent")) for r in rc),
      "; any one absent:", sum(any(int(r[t]) == 0 for t in ("PushEvent", "CreateEvent", "DeleteEvent")) for r in rc))

print("\nSeven-day blocks from 8 November (files without pushes / files):")
blk = defaultdict(lambda: [0, 0])
for r in rc:
    k = (parse(r["label"])[0] - date(2026, 11, 8)).days // 7
    blk[k][0] += nopush(r); blk[k][1] += 1
for k in sorted(blk):
    s = date.fromordinal(date(2026, 11, 8).toordinal() + 7 * k)
    print(f"  block {k} from {s}: {blk[k][0]} of {blk[k][1]}")
print("  sum:", sum(v[0] for v in blk.values()))

print("\nPullRequestReviewCommentEvent absent:")
print("  re-check:", sum(int(r["PullRequestReviewCommentEvent"]) == 0 for r in rc), "of", len(rc),
      "; of which without pushes:", sum(int(r["PullRequestReviewCommentEvent"]) == 0 and nopush(r) for r in rc))
oct15 = [r for r in panel if parse(r["label"])[0] >= date(2026, 10, 15)]
print("  first run panel from 15 Oct:", sum(int(r["PullRequestReviewCommentEvent"]) == 0 for r in oct15), "of", len(oct15))
