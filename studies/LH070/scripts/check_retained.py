"""LH070 (amendment 1), offline: two descriptions from counts earlier studies already retained.

    python3 -I studies/LH070/scripts/check_retained.py > studies/LH070/data/check_retained_output.txt

No network request. A: does the step PyPI announced for 24 August 2026 show in ClickPy's daily totals
that LH011 kept? For each project: its total on Tuesday to Thursday 25-27 August over 18-20 August.
B: do LH056's comparison bounds rest on its two comparison releases from before that date?
"""
import csv
import os
import statistics as st

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
BEFORE = ["2026-08-18", "2026-08-19", "2026-08-20"]
AFTER = ["2026-08-25", "2026-08-26", "2026-08-27"]


def part_a():
    tot = {}
    for name in ("daily_totals_a.csv", "daily_totals_b.csv"):
        with open(os.path.join(ROOT, "LH011", "data", name), newline="") as f:
            r = csv.DictReader(f)
            day = next(c for c in r.fieldnames if c in ("date", "day"))
            proj = "project"
            cnt = next(c for c in r.fieldnames if c in ("downloads", "count", "c", "n"))
            for x in r:
                tot[(x[proj], x[day])] = int(x[cnt])
    ratios = {}
    for p in sorted({k[0] for k in tot}):
        if all((p, d) in tot for d in BEFORE + AFTER):
            ratios[p] = sum(tot[p, d] for d in AFTER) / sum(tot[p, d] for d in BEFORE)
    print("A. ClickPy daily totals kept by LH011: 25-27 August over 18-20 August 2026, by project")
    v = sorted(ratios.values())
    print(f"projects {len(v)}; below 1: {sum(x < 1 for x in v)}; median {st.median(v):.3f}; "
          f"min {v[0]:.3f}; max {v[-1]:.3f}")
    if "urllib3" in ratios:
        print(f"urllib3 {ratios['urllib3']:.3f}")
    days = [f"2026-08-{d:02d}" for d in range(17, 32)]
    ps = [p for p in ratios if all((p, d) in tot for d in days)]
    print(f"sum over the {len(ps)} projects holding every day 17-31 August, millions:")
    for d in days:
        print(" ", d, round(sum(tot[p, d] for p in ps) / 1e6, 1))
    if ("urllib3", "2026-08-18") in tot:
        print("urllib3 by day:", {d: tot.get(("urllib3", d)) for d in days[1:9]})


def part_b():
    with open(os.path.join(ROOT, "LH056", "analysis", "m3_index.csv"), newline="") as f:
        rows = [r for r in csv.DictReader(f) if not r["clock"]]
    print("\nB. LH056 comparison releases, all thirteen and without 1.14.0 and 1.15.0 (14 and 21 August)")
    for basis in ("all fetches", "installer fetches only"):
        a = [r for r in rows if r["basis"] == basis]
        b = [r for r in a if r["day0"] >= "2026-08-25"]
        for label, s in (("all", a), ("after", b)):
            i = [float(r["I"]) for r in s]
            print(f"{basis}; {label}: n {len(s)}; index min {min(i):.4f}, median {st.median(i):.4f}, max {max(i):.4f}")
    a = [r for r in rows if r["basis"] == "all fetches"]
    for label, s in (("all", a), ("after", [r for r in a if r["day0"] >= "2026-08-25"])):
        raw = [int(r["C0"]) - int(r["installer_C0"]) for r in s]
        print(f"day-0 fetches not by an installer; {label}: n {len(s)}; {min(raw)} to {max(raw)}")


part_a()
part_b()
