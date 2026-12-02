#!/usr/bin/env python3
"""R-0206: recompute from counts.json (the reproduced one is identical) the record's derived figures:
quartiles, median share of n, monthly totals, and the post hoc 'without 23 to 25 November' framing.
  python3 -I studies/LH064/review/r0206_derived_check.py studies/LH064/data/read-2026-12-02T141411Z/counts.json"""
import json, statistics, sys
c = json.load(open(sys.argv[1]))
P = c["pairs"]
T = "2026-11-20 to 2026-11-21"
for r in ("primary", "A_large", "B_bare"):
    o = [p for p in P if p["pair"] != T]
    v = [p[r]["steps"] if isinstance(p[r], dict) else p[r] for p in o]
    sh = [100 * x / p["n_both"] for x, p in zip(v, o)]
    q = statistics.quantiles(v, n=4, method="inclusive")
    big = {"2026-11-23 to 2026-11-24", "2026-11-24 to 2026-11-25"} | ({"2026-11-25 to 2026-11-26"} if r == "A_large" else set())
    rest = [x for x, p in zip(v, o) if p["pair"] not in big]
    tot = sum(p[r]["steps"] if isinstance(p[r], dict) else p[r] for p in P)
    print(r, "quartiles", q[0], q[2], "median share %.4f%%" % statistics.median(sh), "month total", tot,
          "| without the pairs above target: n", len(rest), "max", max(rest), "median", statistics.median(rest))
print("new", sum(p["newly_scored"] for p in P), "dropped", sum(p["dropped"] for p in P))
