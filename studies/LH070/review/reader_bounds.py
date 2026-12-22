"""LH070 reader review: arithmetic bounds only, offline, from published or retained figures.

    python3 -I studies/LH070/review/reader_bounds.py > studies/LH070/review/reader_bounds.txt

If a fraction m of a day's rows were metadata requests and the new version had share S of all rows,
its share p of package files lies in [max(0,(S-m)/(1-m)), min(1,S/(1-m))], whatever the metadata
requests were for. m is ASSUMED to be each project's own fall, 1 minus the ratio of 25-27 to 18-20
August (LH011's daily totals), and applied to earlier months. That assumption is untested, the fall
mixes ordinary movement, and ClickPy ran 5 to 7 per cent low for urllib3 on 18-20 August. No share on
either side of 24 August was compared (P-0081 leaves that to its brief). Post hoc.
"""
import csv, os, statistics as st
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
def rd(*p):
    with open(os.path.join(R, *p), newline="") as f:
        return list(csv.DictReader(f))
tot = {}
for n in ("daily_totals_a.csv", "daily_totals_b.csv"):
    for x in rd("LH011", "data", n):
        d = x.get("date") or x.get("day")
        c = next(x[k] for k in ("downloads", "count", "c", "n") if k in x)
        tot[x["project"], d] = int(c)
def m(p):
    return 1 - sum(tot[p, f"2026-08-{d}"] for d in (25, 26, 27)) / sum(tot[p, f"2026-08-{d}"] for d in (18, 19, 20))
def b(S, k):
    return max(0, (S - k) / (1 - k)), min(1, S / (1 - k))
days = rd("LH011", "data", "analysis", "release_days.csv")
print("A. The four Python security fixes set beside PHP and Node.js (LH033, LH034)")
for p, v in (("cryptography", "48.0.1"), ("pyjwt", "2.13.0"), ("starlette", "1.1.0"), ("urllib3", "2.7.0")):
    for x in days:
        if x["project"] == p and x["version"] == v and x["day"] in ("1", "14", "30"):
            S = float(x["share_at_or_newer"]); lo, hi = b(S, m(p))
            print(f"  {p} {v} day {x['day']} ({x['date']}): share {S:.3f}, m {m(p):.3f}, package-file share {lo:.3f} to {hi:.3f}")
print("  PHP branches: day 1 22.1 to 36.1, day 14 70.4 to 89.7, day 30 75.0 to 92.2 per cent (LH033)")
print("B. LH011 by project: median over releases of the larger of the day-1 and day-2 shares")
out = {}
for r in rd("LH011", "data", "analysis", "release_outcomes.csv"):
    s = [float(r[k]) for k in ("share_day1", "share_day2") if r[k]]
    if s:
        out.setdefault(r["project"], []).append(max(s))
c = {}
for p in sorted(out):
    S = st.median(out[p]); lo, hi = b(S, m(p))
    k = "above half whatever the metadata requests were for" if lo >= .5 else "below half whatever they were for" if hi < .5 else "either side possible"
    c.setdefault((S >= .5, k), []).append(p)
    print(f"  {p}: {S:.3f}, m {m(p):.3f}, {lo:.3f} to {hi:.3f}: {k}")
for (h, k), v in sorted(c.items()):
    print(("published at half or more" if h else "published below half"), "|", k, "|", len(v), v)
