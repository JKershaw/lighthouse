#!/usr/bin/env python3
"""LH074 record 0.1: the descriptions beyond analyse.py's own output, offline, from read 1's kept pages.

  python3 -I studies/LH074/scripts/describe_v01.py > studies/LH074/summary-v01.txt

Written after read 1's outcomes were seen (30 December 2026). It adds no rule and changes none. Lines marked
POST HOC were chosen after the outcomes were seen. No product with an unfixed flaw is printed.
"""
import collections
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse as A  # noqa: E402

log = [json.loads(x) for x in open(os.path.join(A.STUDY, "fetchlog.jsonl"))]
asof, rows, dup = A.load("read-01", log)
g = A.in_group(rows.values(), "old_first")
u = A.usable(g)
fixed = [r for r in u if r["state"] == "fixed"]
d = sorted(A.days(r) for r in fixed)
pct = lambda a, b: "%d of %d (%.1f%%)" % (a, b, 100 * a / b)
by = lambda rs, n: sum(A.days(r) is not None and A.days(r) <= n for r in rs)

print("page date", asof, "| group: reports dated 2025-06-01 to 2026-09-08 |", len(g), "reports,", len(u), "usable")
print("states:", dict(collections.Counter(r["state"] for r in g)))
print("by year page:", dict(collections.Counter(r["page"] for r in g)))
print("fixed by day 60:", pct(by(u, 60), len(u)), "| by day 90:", pct(by(u, 90), len(u)),
      "| median day:", A.median_days(g))
print("not fixed by day 90:", len(u) - by(u, 90), "| fixed later:", sum(x > 90 for x in d),
      "| never shown fixed:", len(u) - len(fixed))
print("later fixes, days:", [x for x in d if x > 90])
print("not fixed by day 90, by vendor:", dict(collections.Counter(
    r["vendor"] for r in u if A.days(r) is None or A.days(r) > 90)))
print("shown unfixed, by vendor and page:", dict(collections.Counter(
    (r["vendor"], r["page"]) for r in u if r["state"] != "fixed")))

print("\nUnusable rows: what they could change")
bad = len(g) - len(u)
print("  both in the group unfixed by day 60 / 90:", pct(by(u, 60), len(g)), "/", pct(by(u, 90), len(g)))
print("  both fixed by day 60 / 90:", pct(by(u, 60) + bad, len(g)), "/", pct(by(u, 90) + bad, len(g)))

print("\nPOST HOC 1: where the days fall")
for n in (57, 58, 59, 60, 61, 62, 63, 90, 95, 104):
    print("  fixed by day %3d: %s" % (n, pct(by(u, n), len(u))))
near = [r for r in fixed if 60 <= A.days(r) <= 62]
print("  fixed on day 60, 61 or 62:", len(near), dict(collections.Counter((r["vendor"], str(r["fixed"])) for r in near)))

print("\nPOST HOC 2: reports are not separate events")
bs = A.batches(u)
print("  batches (product and report date):", len(bs), "| largest:", max(map(len, bs)))
rel = collections.Counter((r["vendor"], str(r["fixed"])) for r in fixed)
print("  distinct vendor and fix dates:", len(rel), "for", len(fixed), "fixes | largest:", rel.most_common(3))
rng = random.Random(74)
for lim in (60, 90):
    s = []
    for _ in range(10000):
        x = [r for b in rng.choices(bs, k=len(bs)) for r in b]
        s.append(by(x, lim) / len(x))
    s.sort()
    print("  by day %d, pooled share %.3f, 95%% interval resampling batches %.3f to %.3f" % (
        lim, by(u, lim) / len(u), s[250], s[9749]))
v = collections.defaultdict(list)
for r in u:
    v[r["vendor"]].append(r)
for lim in (60, 90):
    print("  by day %d, vendors weighted equally (%d vendors): %.3f; vendors with 5 or more reports (%d): %.3f" % (
        lim, len(v), sum(by(x, lim) / len(x) for x in v.values()) / len(v),
        sum(len(x) >= 5 for x in v.values()),
        sum(by(x, lim) / len(x) for x in v.values() if len(x) >= 5) / sum(len(x) >= 5 for x in v.values())))

print("\nPOST HOC 3: beside Project Zero's own figures for 2019 to 2021 (fixed bugs only, as it counted)")
n = len(fixed)
print("  here, of fixed: by day 90 %s; day 91 to 104 %s; after day 104 %s; mean %.1f days" % (
    pct(by(fixed, 90), n), pct(by(fixed, 104) - by(fixed, 90), n), pct(n - by(fixed, 104), n), sum(d) / n))
print("  Project Zero: by day 90 294 of 346; in the grace period 34; later 18; mean 61")

print("\nVendors (reports, batches, by day 60, by day 90)")
for name, x in sorted(v.items(), key=lambda kv: -len(kv[1])):
    print("  %-22s %3d %3d %3d %3d" % (name, len(x), len(A.batches(x)), by(x, 60), by(x, 90)))
print("\nReports by month in the group:", dict(sorted(collections.Counter(
    r["reported"].strftime("%Y-%m") for r in g).items())))
