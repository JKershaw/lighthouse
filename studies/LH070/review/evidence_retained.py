"""LH070 evidence review (R-0322): own recomputation from counts already kept, no network, no import of check_retained.py.

    python3 -I studies/LH070/review/evidence_retained.py > studies/LH070/review/evidence_retained.txt
"""
import csv, glob, datetime as dt, pathlib, statistics as st
from collections import defaultdict
S = pathlib.Path(__file__).resolve().parents[2]
D = dt.date.fromisoformat
def rows(p):
    with open(p, newline="") as f:
        return list(csv.DictReader(f))
tot = defaultdict(dict)
for n in "ab":
    for r in rows(S / f"LH011/data/daily_totals_{n}.csv"):
        tot[r["project"]][D(r["date"])] = tot[r["project"]].get(D(r["date"]), 0) + int(r["downloads"])

def weekpair(tue):
    out = {}
    for p, t in tot.items():
        a = [t.get(tue + dt.timedelta(i)) for i in range(3)]
        b = [t.get(tue + dt.timedelta(i - 7)) for i in range(3)]
        if None not in a + b:
            out[p] = sum(a) / sum(b)
    return out
print("1. Tuesday to Thursday over the same days a week earlier, all pairs held (the pair ending 25-27 August is the record's)")
for tue in [D("2026-07-07") + dt.timedelta(7 * i) for i in range(12)]:
    r = weekpair(tue)
    if r:
        v = sorted(r.values())
        print(f"  {tue}: projects {len(v)}, below 1 {sum(x < 1 for x in v)}, median {st.median(v):.3f}, min {v[0]:.3f}, max {v[-1]:.3f}")
r = weekpair(D("2026-08-25"))
print("  lowest and highest on 25-27 August:", sorted((round(x, 3), p) for p, x in r.items())[:2], sorted((round(x, 3), p) for p, x in r.items())[-2:])

print("\n2. urllib3: PyPI's published table (post of 31 August) against ClickPy as kept on 28 September")
pub = {18: (77477790, 47268787, 30209003), 19: (74742551, 45808710, 28933841), 20: (73495894, 45011207, 28484687), 21: (69652309, 42467783, 27184526),
       22: (49665300, 30080582, 19584718), 23: (50965479, 30344490, 20620989), 24: (64241532, 44012651, 20228881), 25: (46619401, 46619401, 0)}
for d, (a, k, o) in pub.items():
    c = tot["urllib3"][dt.date(2026, 8, d)]
    print(f"  {d} Aug: PyPI {a}, ClickPy {c}, ClickPy less PyPI {c - a} ({100 * (c - a) / a:.2f}%); others {100 * o / a:.1f}%; parts sum {k + o == a}")
print("\n3. pypistats 'with mirrors' as LH011 kept it, against ClickPy, 17-31 August")
for f in sorted(glob.glob(str(S / "LH011/data/pypistats/*.csv"))):
    p = pathlib.Path(f).name.replace("_overall.csv", "")
    m = {D(x["date"]): int(x["downloads"]) for x in rows(f) if x["category"] == "with_mirrors"}
    print(" ", p, " ".join(f"{d}:{100 * (tot[p][dt.date(2026, 8, d)] / m[dt.date(2026, 8, d)] - 1):+.1f}%" for d in range(17, 32) if dt.date(2026, 8, d) in m))
    a = [m.get(dt.date(2026, 8, d)) for d in (25, 26, 27)]; b = [m.get(dt.date(2026, 8, d)) for d in (18, 19, 20)]
    if None not in a + b: print(f"    25-27 over 18-20 August: pypistats {sum(a) / sum(b):.3f}, ClickPy {r[p]:.3f}")

print("\n4. How the pace studies' releases sit against 24 August 2026")
C = D("2026-08-24")
for s in ("LH011", "LH014"):
    day0 = [D(x["day0"]) for x in rows(S / s / "data/analysis/release_outcomes.csv")]
    n = len(day0)
    print(f"  {s}: releases {n}; days 0 to 2 all before 24 August {sum(d + dt.timedelta(2) < C for d in day0)}; "
          f"days 1 and 2 both after it {sum(d + dt.timedelta(1) > C for d in day0)}; "
          f"day 2 before it and day 30 after it {sum(d + dt.timedelta(2) < C < d + dt.timedelta(30) for d in day0)}")

print("\n5. LH056 comparison releases with and without the two of 14 and 21 August")
m3 = rows(S / "LH056/analysis/m3_index.csv")
case = {}
for basis in ("all fetches", "installer fetches only"):
    cmp_ = {x["release"]: float(x["I"]) for x in m3 if x["basis"] == basis and not x["clock"]}
    cut = {k: v for k, v in cmp_.items() if k not in ("1.14.0", "1.15.0")}
    for lab, c in (("13", cmp_), ("11", cut)):
        v = list(c.values())
        print(f"  {basis}, {lab}: {len(v)} releases, {min(v):.3f} / {st.median(v):.3f} / {max(v):.3f}")
        for x in m3:
            if x["basis"] == basis and x["clock"]:
                i = float(x["I"])
                print(f"    {x['release']} ({x['clock']}): {i:.3f}, {i / st.median(v):.2f} times median, {'above' if i > max(v) else 'below' if i < min(v) else 'within'}, rank {1 + sum(y > i for y in v)} of {len(v) + 1}")
u = {x["release"]: int(x["C0"]) - int(x["installer_C0"]) for x in m3 if x["basis"] == "all fetches" and not x["clock"]}
print("  fetches without one of the four installers, day 0:", u)
