#!/usr/bin/env python3
"""LH066 tabulator, written for record 0.1 on 18 December 2026 (brief.md, "Measures"). No network request;
reads only retained files under studies/LH066/data/ and writes studies/LH066/analysis/.

  python3 -I studies/LH066/scripts/tabulate.py

Inputs: data/read-*/status.json (11 status reads), data/count-*/counts.json, notices.json and count_log.json
(the one count), data/island-*/island_status.json (the one further read of Island's post the brief allows at
the record). Outputs: analysis/summary.txt, analysis/m1_status.csv, analysis/m2_daily.csv,
analysis/m3_before_after.csv, analysis/m4_after_bound.csv, analysis/m5_sum_by_day.csv.

Rules, from the brief:
- Status classes as collect.py wrote them. Removal is bounded after the last read classed served (or, if
  none, after Island's post on 2 December, Island's table status taken as Island's claim) and at or before
  the first read classed not served; with no read classed not served there is no upper bound.
- Day 0 is the UTC date of the earlier of Island's post (2026-12-02, no time of day) and the earliest OSV
  `published`; day 0' is 2026-12-01 (Island's report to PyPI, Island's claim).
- Series 2026-09-01 to 2026-12-16 (ClickPy's last day, 2026-12-17, is later). For a package with at least
  one row, a day in the window with no row is "none recorded" and counts 0, labelled; the count of such days
  is reported.
- Measure 3: before = first day with a row to day -1; from = day 0 to 2026-12-16; each total, days, mean
  per day; means over days -7..-1 and 0..+6, always seven days, a day with no row counting 0 (the brief's
  Missing evidence rule; record 0.2, after review R-0314, which found 0.1 had clipped these windows at the
  first row).
- Measure 4: fetches on days after the lower bound of removal (a description of what the logs hold).
- Measure 5: sum over the eight by day, on days every package's count is known.
"""
import csv
import datetime as dt
import glob
import json
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.dirname(HERE)
DATA = os.path.join(STUDY, "data")
OUT = os.path.join(STUDY, "analysis")
LABELS = ["P%d" % i for i in range(1, 9)]
START, END = dt.date(2026, 9, 1), dt.date(2026, 12, 16)
ISLAND_POST = dt.date(2026, 12, 2)
DAY0P = dt.date(2026, 12, 1)
D = dt.timedelta(days=1)


def d(s):
    return dt.date.fromisoformat(s[:10])


def days(a, b):
    x = a
    while x <= b:
        yield x
        x += D


def main():
    os.makedirs(OUT, exist_ok=True)
    lines = []
    p = lines.append

    # Measure 1: status per package per read
    reads = sorted(glob.glob(os.path.join(DATA, "read-*", "status.json")))
    status = []
    for f in reads:
        j = json.load(open(f))
        s1 = j["log"][0]
        for lab in LABELS:
            r = j["packages"][lab]
            status.append({"read": j["read_label"], "label": lab, "utc": r["utc"], "http": r["status"],
                           "bytes": r["bytes"], "sha256": r["sha256"], "class": r["class"],
                           "names_verified": s1.get("all_match_committed_hashes")})
    with open(os.path.join(OUT, "m1_status.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(status[0]))
        w.writeheader()
        w.writerows(status)
    p("LH066 tabulate.py output (no network request)")
    p("")
    p("Measure 1: status reads: %d reads, %s to %s" % (len(reads), status[0]["read"], status[-1]["read"]))
    for lab in LABELS:
        cl = [r["class"] for r in status if r["label"] == lab]
        tally = {c: cl.count(c) for c in sorted(set(cl))}
        served = [r["utc"] for r in status if r["label"] == lab and r["class"] == "served"]
        notserved = [r["utc"] for r in status if r["label"] == lab and r["class"].startswith("not served")]
        p("  %s: %s; last served read %s; first not-served read %s" % (
            lab, tally, served[-1] if served else "none", notserved[0] if notserved else "none"))
    wall_bytes = sorted({(r["bytes"], r["sha256"]) for r in status if r["class"].startswith("missing")})
    p("  missing reads' (bytes, sha256) distinct values: %s" % (wall_bytes,))
    p("  names verified at every read: %s" % all(r["names_verified"] for r in status))

    isl = sorted(glob.glob(os.path.join(DATA, "island-*", "island_status.json")))
    island = json.load(open(isl[-1])) if isl else {}
    ist = island.get("island_status_by_label", {})
    p("")
    p("Island's table status (Island's claim; read %s, page sha256 %s, dateModified %s): %s" % (
        island.get("utc"), island.get("sha256"), island.get("dateModified"), ist))
    p("  sentence stating the 1 December report found by the script's search: %s" % island.get("states_1_december_report"))

    # Notices and clocks
    cdir = sorted(glob.glob(os.path.join(DATA, "count-*")))[-1]
    notices = {n["label"]: n for n in json.load(open(os.path.join(cdir, "notices.json")))["notices"]}
    clog = json.load(open(os.path.join(cdir, "count_log.json")))
    day0 = {}
    p("")
    p("First public notice (day 0) per package: earlier of Island's post (2026-12-02) and OSV's earliest published")
    for lab in LABELS:
        n = notices[lab]
        osv = d(n["earliest_published"]) if n.get("earliest_published") else None
        day0[lab] = min(ISLAND_POST, osv) if osv else ISLAND_POST
        p("  %s: OSV records %s, earliest %s (%s); day 0 = %s (%s)" % (
            lab, n["records"], n.get("earliest_published"), n.get("earliest_id_prefix"), day0[lab],
            "OSV" if osv and osv < ISLAND_POST else "Island's post"))
    p("  ClickPy last day held (Q1): %s; window %s to %s" % (clog["clickpy_last_day"], START, END))

    # Measure 2: daily series
    raw = json.load(open(os.path.join(cdir, "counts.json")))["counts"]
    series = {lab: {} for lab in LABELS}
    for r in raw:
        series[r["label"]][d(r["date"])] = series[r["label"]].get(d(r["date"]), 0) + r["count"]
    with open(os.path.join(OUT, "m2_daily.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date"] + LABELS)
        for x in days(START, END):
            w.writerow([x] + [series[lab].get(x, "") for lab in LABELS])
    p("")
    p("Measure 2: daily series (blank in m2_daily.csv = none recorded, counted 0 in sums)")
    for lab in LABELS:
        s = series[lab]
        first, last = min(s), max(s)
        zero_after_first = sum(1 for x in days(first, END) if x not in s)
        top = sorted(s.items(), key=lambda kv: -kv[1])[:3]
        p("  %s: first row %s, last row %s, days with a row %d, days from first row to %s with none recorded %d, "
          "total %d, median of days from first row (0 for none) %s, top days %s" % (
              lab, first, last, len(s), END, zero_after_first, sum(s.values()),
              statistics.median([s.get(x, 0) for x in days(first, END)]),
              [(str(a), b) for a, b in top]))

    # Measure 3: before and after
    def block(lab, a, b, clip=True):
        if clip:
            a = max(a, min(series[lab]))
        if b < a:
            return 0, 0, None
        v = [series[lab].get(x, 0) for x in days(a, b)]
        return sum(v), len(v), round(sum(v) / len(v), 2)

    rows = []
    p("")
    p("Measure 3: before and from day 0, and around day 0' (2026-12-01); totals, days, mean per day")
    for clock, z in (("day0", day0), ("day0prime", {lab: DAY0P for lab in LABELS})):
        for lab in LABELS:
            z0 = z[lab]
            first = min(series[lab])
            bt, bn, bm = block(lab, first, z0 - D)
            at, an, am = block(lab, z0, END)
            w1 = block(lab, z0 - 7 * D, z0 - D, clip=False)
            w2 = block(lab, z0, z0 + 6 * D, clip=False)
            row = {"clock": clock, "label": lab, "day0": z0, "first_row": first,
                   "before_total": bt, "before_days": bn, "before_mean": bm,
                   "from_total": at, "from_days": an, "from_mean": am,
                   "m7_before_total": w1[0], "m7_before_days": w1[1], "m7_before_mean": w1[2],
                   "p7_from_total": w2[0], "p7_from_days": w2[1], "p7_from_mean": w2[2]}
            rows.append(row)
            p("  %s %s (day 0 %s): before %d over %d days (mean %s); from %d over %d days (mean %s); "
              "-7..-1 %d over %d days (mean %s); 0..+6 %d over %d days (mean %s)" % (
                  clock, lab, z0, bt, bn, bm, at, an, am, w1[0], w1[1], w1[2], w2[0], w2[1], w2[2]))
    p("  'before' without the first-row day (added at 0.2 after review R-0314, post hoc):")
    for lab in LABELS:
        first = min(series[lab])
        if first < day0[lab] - D:
            t, n, m = block(lab, first + D, day0[lab] - D)
            p("    %s: %d over %d days (mean %s)" % (lab, t, n, m))
    p("  from a week after the first row to %s (added at 0.2 after review R-0314):" % END)
    for lab in LABELS:
        v = [series[lab].get(x, 0) for x in days(min(series[lab]) + 7 * D, END)]
        p("    %s: %d days, median %s, mean %.1f, days at 5 or fewer %d" % (
            lab, len(v), statistics.median(v), sum(v) / len(v), sum(1 for x in v if x <= 5)))
    with open(os.path.join(OUT, "m3_before_after.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    # Measure 4: after the lower bound of removal (no upper bound for any package)
    p("")
    p("Removal: no read classed any package not served, so no interval has an upper bound.")
    lower = {}
    for lab in LABELS:
        served = [r for r in status if r["label"] == lab and r["class"] == "served"]
        if served:
            lower[lab] = (d(served[-1]["utc"]), "after the last read classed served (%s)" % served[-1]["utc"])
        elif ist.get(lab, "").lower().startswith("live"):
            lower[lab] = (ISLAND_POST, "after Island's post, Island's table says %r (Island's claim)" % ist[lab])
        else:
            lower[lab] = (None, "Island's table says %r (Island's claim: removed before or by its post)" % ist.get(lab))
    rows = []
    p("Measure 4: fetches ClickPy records on days after the lower bound (days after the bound's UTC date, to %s)" % END)
    for lab in LABELS:
        lb, why = lower[lab]
        if lb is None:
            # Island's claim of removal by its post: described from 2026-12-03, the first day after the post
            lb_desc = ISLAND_POST
            why += "; described for days after 2026-12-02"
        else:
            lb_desc = lb
        v = [series[lab].get(x, 0) for x in days(lb_desc + D, END)]
        rows.append({"label": lab, "lower_bound_basis": why, "from": lb_desc + D, "to": END,
                     "days": len(v), "total": sum(v), "days_with_row": sum(1 for x in v if x)})
        p("  %s: %s; %s to %s: %d fetches over %d days (%d with a row)" % (
            lab, why, lb_desc + D, END, sum(v), len(v), sum(1 for x in v if x)))
    p8 = [series["P8"].get(x, 0) for x in days(dt.date(2026, 10, 17), END)]
    p("  P8 after Island's 'Removed 16 Oct' (2026-10-17 to %s): %d fetches over %d days (%d with a row)" % (
        END, sum(p8), len(p8), sum(1 for x in p8 if x)))
    with open(os.path.join(OUT, "m4_after_bound.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    # Measure 5: sum over the eight by day (every package's day known in the window)
    with open(os.path.join(OUT, "m5_sum_by_day.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "sum_of_eight"])
        tot = {}
        for x in days(START, END):
            tot[x] = sum(series[lab].get(x, 0) for lab in LABELS)
            w.writerow([x, tot[x]])
    top = sorted(tot.items(), key=lambda kv: -kv[1])[:8]
    p("")
    p("Measure 5: sum over the eight, %s to %s: %d fetches; days with a positive sum %d of %d; top days %s" % (
        START, END, sum(tot.values()), sum(1 for v in tot.values() if v), len(tot), [(str(a), b) for a, b in top]))
    for a, b in ((dt.date(2026, 12, 1), dt.date(2026, 12, 7)), (dt.date(2026, 12, 8), END), (dt.date(2026, 11, 24), dt.date(2026, 11, 30))):
        v = [tot[x] for x in days(a, b)]
        p("  %s to %s: %d over %d days (mean %.2f)" % (a, b, sum(v), len(v), sum(v) / len(v)))

    with open(os.path.join(OUT, "summary.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
