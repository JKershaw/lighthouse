#!/usr/bin/env python3
"""LH074 v0.1 reader review: checks on the baseline, offline. Post hoc throughout.
  python3 -I -B studies/LH074/review/reader_v01.py > studies/LH074/review/reader_v01.txt
For "Full 90" only report dates, vendors and products are used; no state or fix date is read or printed."""
import collections, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import analyse as A
log = [json.loads(x) for x in open(os.path.join(A.STUDY, "fetchlog.jsonl"))]
asof, rows, _ = A.load("read-01", log)
u = A.usable(A.in_group(rows.values(), "old_first"))
f = lambda rs, n: "%d/%d" % A.share(rs, n)
print("baseline", f(u, 60), f(u, 90), "median", A.median_days(u))
print("earliest report dates held:", sorted(str(r["reported"]) for r in rows.values() if r["reported"])[:8])
print("\nBy report period: day 60, day 90, median, vendors")
for name, lo, hi in (("Jun-Dec 2025", "2025-06-01", "2025-12-31"), ("Jan-Jul 2026", "2026-01-01", "2026-07-31"),
                     ("Aug-8 Sep 2026", "2026-08-01", "2026-09-08")):
    s = [r for r in u if lo <= str(r["reported"]) <= hi]
    print(" ", name, f(s, 60), f(s, 90), A.median_days(s), dict(collections.Counter(r["vendor"] for r in s)))
print("\nLeaving out each vendor of ten or more: day 60, day 90, median")
for v in ("Apple", "Samsung Mobile", "Adobe", "Google", "Microsoft"):
    s = [r for r in u if r["vendor"] != v]
    print("  without", v, f(s, 60), f(s, 90), A.median_days(s))
s = [r for r in u if str(r["fixed"]) != "2026-10-26" or r["vendor"] != "Apple"]
print("  without Apple's 26 October 2026 date", f(s, 60), f(s, 90), A.median_days(s))
print("\nVendor counts for the rule (three batches a window), Full 90 so far, report dates only")
full = [(r["vendor"], r["product"], r["reported"]) for r in A.in_group(rows.values(), "full90")]
rep, bat = collections.Counter(x[0] for x in full), collections.Counter(x[0] for x in set(full))
for v, n in rep.most_common():
    b = [r for r in u if r["vendor"] == v]
    print("  %-24s reports %3d batches %3d | baseline day 60 %s" % (v, n, bat[v], f(b, 60) if b else "none"))
print("  vendors with three or more batches:", sum(n >= 3 for n in bat.values()))
print("\nWithin vendor, baseline reports of 2025 against 2026: day 60, day 90, batches")
for v in ("Samsung Mobile", "Adobe", "Google", "Microsoft"):
    for y in (2025, 2026):
        s = [r for r in u if r["vendor"] == v and r["reported"].year == y]
        print("  %-16s %d day 60 %s day 90 %s batches %d" % (v, y, f(s, 60), f(s, 90), len(A.batches(s))))
s = [r for r in u if r["vendor"] == "Apple" and str(r["fixed"]) == "2026-10-26"]
print("\nApple's fixes dated 26 October 2026:", len(s), "reports in", len(A.batches(s)), "batches, days",
      dict(sorted(collections.Counter(A.days(r) for r in s).items())))
print("Full 90 so far, distinct report dates by vendor:", {v: len({x[2] for x in full if x[0] == v}) for v in rep})
