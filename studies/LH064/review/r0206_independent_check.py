#!/usr/bin/env python3
"""R-0206 (evidence review of LH064 0.1): an independent recount, written by the reviewer without
reusing count.py's code, over the 30 re-downloaded EPSS files (kept outside the repository).
Prints aggregates only; names no CVE beyond CVE-2026-98432 and CVE-2026-99288.

  python3 -I studies/LH064/review/r0206_independent_check.py <cache dir>

For each consecutive pair: CVEs scored in both, how many scores changed at all, how many percentiles
changed, steps under the three rules of the brief, and whether the later file's scores are identical
to the earlier file's for every CVE in both. Then the target's rank, ties, median, ratio and share.
"""
import gzip, os, statistics, sys
from decimal import Decimal

cache = sys.argv[1]
dates = ["2026-11-%02d" % d for d in range(1, 31)]
RULES = {"primary": (Decimal("0.001"), Decimal("0.001")), "A_large": (Decimal("0.01"), Decimal("0.01")),
         "B_bare": (Decimal(0), Decimal(0))}

def load(d):
    sc, pc, hdr = {}, {}, None
    with gzip.open(os.path.join(cache, "epss_scores-%s.csv.gz" % d), "rt") as f:
        for line in f:
            line = line.strip()
            if line.startswith("#"):
                hdr = line[:80]; continue
            if line.startswith("cve,"):
                continue
            c, e, p = line.split(",")
            sc[c] = Decimal(e); pc[c] = p
    return hdr, sc, pc

prev = None
res = {}
for d in dates:
    hdr, sc, pc = load(d)
    if prev:
        pd, psc, ppc = prev
        both = psc.keys() & sc.keys()
        changed = sum(psc[c] != sc[c] for c in both)
        pchanged = sum(ppc[c] != pc[c] for c in both)
        steps = {}
        for name, (fl, mg) in RULES.items():
            n = 0
            for c in both:
                a, b = psc[c], sc[c]
                if a <= 0 or b <= 0: continue
                r = b / a
                if (r >= 2 or r <= Decimal("0.5")) and max(a, b) >= fl and abs(b - a) >= mg:
                    n += 1
            steps[name] = n
        res[(pd, d)] = (len(both), changed, pchanged, steps)
        print("%s to %s | n %d | scores changed %d | percentiles changed %d | identical scores %s | primary %d A %d B %d"
              % (pd, d, len(both), changed, pchanged, changed == 0, steps["primary"], steps["A_large"], steps["B_bare"]))
    if d in ("2026-11-20", "2026-11-21"):
        print("  %s header %s | CVE-2026-98432 %s | CVE-2026-99288 %s" % (d, hdr, sc.get("CVE-2026-98432"), sc.get("CVE-2026-99288")))
    prev = (d, sc, pc)

T = ("2026-11-20", "2026-11-21")
for name in RULES:
    t = res[T][3][name]
    others = [v[3][name] for k, v in res.items() if k != T]
    med = statistics.median(others)
    rank = 1 + sum(o > t for o in others)
    ties = sum(o == t for o in others)
    print("%s: target %d, share %.4f%%, rank %d of %d, ties %d, median %s, ratio %.2f, range %d to %d"
          % (name, t, 100 * t / res[T][0], rank, len(others) + 1, ties, med, t / med, min(others), max(others)))
