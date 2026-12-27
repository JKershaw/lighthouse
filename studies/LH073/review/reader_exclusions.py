#!/usr/bin/env python3
"""LH073 reader review (R-0356): what each search returned that the known-case rule kept out, and how each arm's units nest.

No network. Replay from the repository root:
  python3 -I studies/LH073/review/reader_exclusions.py > studies/LH073/review/reader_exclusions.txt
"""
import collections
import csv
import pathlib

D = pathlib.Path(__file__).resolve().parent.parent / "data"


def load(n):
    with open(D / n, newline="") as f:
        return list(csv.DictReader(f))


scr, log, A, B, K = map(load, ("screened.csv", "fetchlog.csv", "ledger-a.csv", "ledger-b.csv", "known.csv"))
C = collections.Counter
print("search: results by decision")
for s in sorted({r["search"] for r in scr}):
    print(" ", s, dict(C("known case" if r["decision"].endswith("known case") else r["decision"].split(":")[0].split(" of ")[0]
                        for r in scr if r["search"] == s)))
print("known cases screened out, by case and search:",
      dict(C((r["case"], r["search"]) for r in K if r["row"].startswith("screened"))))
print("known cases on the brief's list:", sum(r["row"] == "brief" for r in K))
for arm, L in (("A", A), ("B", B)):
    print("arm", arm, "searches", len({r["search"] for r in scr if r["arm"] == arm}),
          "page requests", sum(r["arm"] == arm and r["status"] != "not_opened" for r in log), "units", len(L),
          "origins", len({r["origin"] for r in L}), "nested", sum(bool(r.get("nested_in")) for r in L))
print("arm B, who bore it, as coded:")
for r in B:
    print(" ", r["unit"], r["who_bore"])
print("what became of each search's ten results (repeats stay under the search that returned them):")
out = {(r["arm"], r["search"], r["rank"]): r["outcome"] for r in log}
for s in sorted({r["search"] for r in scr}):
    t = C()
    for r in (r for r in scr if r["search"] == s):
        d, o = r["decision"], out.get((r["arm"], s, r["rank"]), "")
        t["repeat" if d.startswith("repeat") else "known case, left out" if d.endswith("known case") else "left out" if d != "kept"
          else "never opened" if o.startswith("not opened") else "opened, unread" if "unread" in o
          else "read, included" if o == "included" else "read, not included"] += 1
    print(" ", s, dict(t))
print("B6 repeats:", [(r["rank"], r["decision"]) for r in scr if r["search"] == "B6" and r["decision"].startswith("repeat")])
