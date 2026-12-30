#!/usr/bin/env python3
"""LH076's fixed counts (studies/LH076/brief.md), offline.

  python3 -I studies/LH076/scripts/tally.py census            the gate: how many publish a monthly series
  python3 -I studies/LH076/scripts/tally.py series            part 2: autumn 2026 against autumn 2025
  python3 -I studies/LH076/scripts/tally.py --selftest

data/census.csv: n,class,months_held,address,note      data/series.csv: n,month (YYYY-MM),count,address
data/changed.csv: n,what          authorities that date a change in rules, form or counting (may be absent)
"""
import collections
import csv
import os
import sys

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
CLASSES = ("monthly", "part", "other counts", "none found", "unreadable", "not searched")
WINDOW = ["%d-%02d" % (y, m) for y in (2025, 2026) for m in range(1, 13)][:23]  # January 2025 to November 2026
NEED, STOP = 12, 4
PRIOR = {"1", "22", "29", "30"}  # Austria, the Netherlands, Spain, Sweden


def rows(name):
    with open(os.path.join(DATA, name), newline="") as f:
        return list(csv.DictReader(f))


def census(frame, cen):
    got = {r["n"]: r for r in cen}
    if len(got) != len(cen) or set(got) != {r["n"] for r in frame}:
        raise ValueError("the census must hold each authority once")
    for r in cen:
        held = int(r["months_held"] or 0)
        want = "monthly" if held >= NEED else "part" if held else None
        if r["class"] not in CLASSES or held > len(WINDOW) or (
                r["class"] if r["class"] in ("monthly", "part") else None) != want:
            raise ValueError("class and months disagree for %s" % r["n"])
    c = collections.Counter(r["class"] for r in cen)
    lo = c["monthly"]
    hi = lo + c["unreadable"] + c["not searched"]
    return {"counts": {k: c[k] for k in CLASSES}, "monthly_found": lo, "monthly_if_every_unread_one_did": hi,
            "monthly_found_prior_knowledge": sum(r["class"] == "monthly" and r["n"] in PRIOR for r in cen),
            "part_2": "goes ahead" if lo >= STOP else "stop: fewer than four found" + (
                ", but unread ones could change that" if hi >= STOP else "")}


def compare(series, changed=()):
    """Up to three latest months from September to November 2026 with the same month of 2025 also held."""
    by = collections.defaultdict(dict)
    for r in series:
        if r["month"] not in WINDOW or r["month"] in by[r["n"]]:
            raise ValueError("bad or repeated month: %r" % r)
        by[r["n"]][r["month"]] = int(r["count"])
    out = {}
    for n, s in by.items():
        ms = [m for m in ("09", "10", "11") if "2025-" + m in s and "2026-" + m in s]
        a, b = sum(s["2025-" + m] for m in ms), sum(s["2026-" + m] for m in ms)
        out[n] = {"months_held": len(s), "months_compared": ms, "autumn_2025": a, "autumn_2026": b,
                  "ratio": 100 * b // a / 100 if a >= 30 else None,  # cut, not rounded
                  "prior": n in PRIOR, "counting_changed": n in changed,
                  "word": "too few to compare" if len(ms) < 2 or a < 30 else "at least doubled" if b >= 2 * a
                  else "higher" if b > a else "not higher"}
    return out


def totals(res):
    """How many authorities fall in each class, prior-knowledge ones apart, changed counting left out."""
    use = [v for v in res.values() if v["word"] != "too few to compare" and not v["counting_changed"]]
    return {"prior knowledge": dict(collections.Counter(v["word"] for v in use if v["prior"])),
            "others": dict(collections.Counter(v["word"] for v in use if not v["prior"])),
            "compared": len(use), "reading": "inconclusive on the rise" if len(use) < STOP else "described"}


def selftest():
    frame = [{"n": str(i)} for i in range(1, 7)]
    cen = [{"n": str(i), "class": "monthly", "months_held": "12"} for i in range(1, 4)] + [
        {"n": "4", "class": "part", "months_held": "11"}, {"n": "5", "class": "unreadable", "months_held": ""},
        {"n": "6", "class": "none found", "months_held": "0"}]
    r = census(frame, cen)
    assert r["part_2"].startswith("stop") and (r["monthly_found"], r["monthly_if_every_unread_one_did"]) == (3, 4)
    assert r["part_2"].endswith("could change that") and r["monthly_found_prior_knowledge"] == 1
    cen[3].update({"class": "monthly", "months_held": "23"})
    assert census(frame, cen)["part_2"] == "goes ahead"
    for bad in (cen[:-1], cen[:-1] + [{"n": "6", "class": "part", "months_held": "12"}],
                cen[:-1] + [{"n": "6", "class": "none found", "months_held": "5"}]):
        try:
            census(frame, bad)
        except ValueError:
            continue
        raise SystemExit("a bad census passed")
    s = [{"n": n, "month": "%d-%s" % (y, m), "count": str(c)} for n, vals in {
        "1": (20, 40), "2": (20, 21), "3": (20, 20), "4": (2, 9)}.items()
        for y, c in zip((2025, 2026), vals) for m in ("09", "10")]
    w = {k: v["word"] for k, v in compare(s).items()}
    assert w == {"1": "at least doubled", "2": "higher", "3": "not higher", "4": "too few to compare"}
    assert totals(compare(s)) == {"prior knowledge": {"at least doubled": 1}, "others": {"higher": 1, "not higher": 1},
                                  "compared": 3, "reading": "inconclusive on the rise"}
    assert totals(compare(s, {"2"}))["others"] == {"not higher": 1}
    print("selftest passed")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        selftest()
    elif a == ["census"]:
        print(census(rows("frame.csv"), rows("census.csv")))
    elif a == ["series"]:
        changed = os.path.exists(os.path.join(DATA, "changed.csv")) and rows("changed.csv") or []
        res = compare(rows("series.csv"), {r["n"] for r in changed})
        for n, v in sorted(res.items(), key=lambda kv: int(kv[0])):
            print(n, v)
        print(totals(res))
    else:
        sys.exit(__doc__)
