#!/usr/bin/env python3
"""LH073 record 0.1: recompute every count and derived sum in the record from the retained CSVs.

Reads studies/LH073/data/*.csv only; no network. Replay from the repository root:
  python3 -I studies/LH073/scripts/counts.py > studies/LH073/data/counts_output.txt
"""
import csv, os
from collections import Counter

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


def rows(name):
    with open(os.path.join(D, name), newline="") as f:
        return list(csv.DictReader(f))


scr, log, a, b, known, agree, settled = (rows(n + ".csv") for n in (
    "screened", "fetchlog", "ledger-a", "ledger-b", "known", "agreement", "settled"))

print("columns of screened.csv:", ", ".join(scr[0]))
for arm in "AB":
    s = [r for r in scr if r["arm"] == arm]
    l = [r for r in log if r["arm"] == arm]
    print(f"\n== arm {arm}")
    print("screened rows", len(s), dict(Counter(list(r.values())[-1] for r in s)))
    print("kept rows in the fetch log", len(l), "requests", sum(r["status"] != "not_opened" for r in l))
    for k, n in Counter(r["outcome"] for r in l).most_common():
        print(f"  {n:3d}  {k}")

print("\n== arm A units", len(a), "origins", len({r["origin"] for r in a}))
for c, n in Counter(r["class"] for r in a).most_common():
    hit = [r for r in a if r["class"] == c]
    print(f"  {c}: {n} units, {len({r['origin'] for r in hit})} origins: "
          + " ".join(r["unit"] for r in hit))
print("nested units", [(r["unit"], r["nested_in"]) for r in a if r["nested_in"]])
print("units by page", dict(Counter(p for r in a for p in r["page_ids"].split(" | "))))
print("person stepped in", dict(Counter(r["person_stepped_in"].split(" (")[0] for r in a)))
print("income stated as zero", [r["unit"] for r in a if r["income_outside"].startswith(("0", "EUR 0"))])
print("whose record, cost", dict(Counter(r["wr_cost"].split(" (")[0] for r in a if r["wr_cost"])))
print("whose record, income", dict(Counter(r["wr_income"].split(" (")[0] for r in a if r["wr_income"])))
print("who paid", dict(Counter(r["who_paid"].split(" (")[0] for r in a)))

print("\n== arm B units", len(b), "origins", len({r["origin"] for r in b}),
      "pooled", sum(r["pooled"].startswith("yes") for r in b))
for k in ("L1", "L2", "L3", "L4", "L5a", "L5b", "L6"):
    print(" ", k, dict(Counter(r[k] for r in b)))
for r in b:
    print(f"  {r['unit']} bore: {r['who_bore']} | {r['wr_cost']}")

print("\n== coding")
for r in agree:
    print(" ", r["arm"], "|", r["measure"], "|", r["raw_agreement"] or r["note"])
print("settled rows by kind", dict(Counter(r["kind"] for r in settled)))
print("settled differences by arm", dict(Counter(r["page"][0] for r in settled if r["kind"] == "settled difference")))
print("known table rows by kind", dict(Counter(r["row"] for r in known)))

print("\n== sums made for the record (derived from the stated figures)")
print("A01 page 1 cost", round(287.43 + 15.50, 2), "income about 205, short by about", round(287.43 + 15.50 - 205))
print("A11 stated cost part 693, income 338: short by", 693 - 338, "; the page states a loss of 503")
print("A12 cost 33648, income 96: income is", round(96 / 33648 * 100, 2), "per cent of cost; per company", round(33648 / 7))
print("A08 income 697.91 plus five average losses of 203: implied spending about", round(697.91 + 5 * 203),
      "(implied, not stated, so not coded)")
