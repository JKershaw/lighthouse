#!/usr/bin/env python3
"""R-0206, post hoc (one added measure, chosen after the counts were seen): rank of the target pair by the
number of CVEs whose printed score changed at all, from r0206_independent_check.out.
  python3 -I studies/LH064/review/r0206_changed_scores_rank.py studies/LH064/review/r0206_independent_check.out
Prints: target count, median of the other 28 pairs, the three largest others, others above the target."""
import re, statistics, sys
L = [l for l in open(sys.argv[1]) if " to 2026" in l and "|" in l]
v = {l.split(" |")[0]: int(re.search(r"scores changed (\d+)", l).group(1)) for l in L}
t = v.pop("2026-11-20 to 2026-11-21"); o = sorted(v.values())
print(t, statistics.median(o), o[-3:], sum(x > t for x in o))
