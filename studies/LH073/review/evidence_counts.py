#!/usr/bin/env python3
"""LH073 evidence review (R-0355): independent recount from the retained CSVs, plus sums the pages imply.

Written without reusing scripts/counts.py. No network. Replay from the repository root:
  python3 -I studies/LH073/review/evidence_counts.py > studies/LH073/review/evidence_counts.txt
Page figures in IMPLIED were read by the reviewer on 27 December 2026, 15:13 UTC (dealroom.co, cryptobriefing.com,
digitaltoday.co.kr); the implied sums are derived, not stated by any page.
"""
import collections
import csv
import pathlib

D = pathlib.Path(__file__).resolve().parent.parent / "data"


def load(n):
    with open(D / n, newline="") as f:
        return list(csv.DictReader(f))


C = collections.Counter
scr, log, A, B, K, S = map(load, ("screened.csv", "fetchlog.csv", "ledger-a.csv", "ledger-b.csv", "known.csv", "settled.csv"))
for arm in "AB":
    d = C(r["decision"].split(" of ")[0] if r["decision"].startswith("repeat") else r["decision"].split(":")[0]
          for r in scr if r["arm"] == arm)
    L = [r for r in log if r["arm"] == arm]
    asked = [r for r in L if r["read_utc"]]
    unread = [r for r in asked if "unread" in r["outcome"]]
    print("arm", arm, "results", sum(d.values()), dict(d))
    print("  requests", len(asked), "text read", len(asked) - len(unread), "unread", [r["status"] for r in unread],
          "included", sum(r["outcome"] == "included" for r in asked), "never opened", len(L) - len(asked))
print("known cases left out on title", sum(r["decision"].endswith("known case") for r in scr),
      "| known table", dict(C(r["row"] for r in K)))
print("arm A units", len(A), "origins", len({r["origin"] for r in A}))
for c, n in C(r["class"] for r in A).items():
    print(" ", c, n, [r["unit"] for r in A if r["class"] == c])
both = [r for r in A if r["class"].startswith("both sides")]
print("both sides: origins", len({r["origin"] for r in both}), "nested", [(r["unit"], r["nested_in"]) for r in both if r["nested_in"]],
      "cost marks", {r["wr_cost"].split(" (")[0] for r in both}, "income marks", {r["wr_income"].split(" (")[0] for r in both})
print("who paid", dict(C(r["who_paid"].split(" (")[0].split(";")[0] for r in A)))
print("person stepped in", dict(C("yes" if "yes" in r["person_stepped_in"] else "not stated" for r in A)))
print("units resting on one newsletter page", [r["unit"] for r in A if r["page_ids"] == "A-A2-01"])
print("units labelled as run by a Claude model", [r["unit"] for r in A if "Claude" in r["label"] or r["nested_in"] == "A12"])
print("arm B units", len(B), "origins", len({r["origin"] for r in B}))
for k in ("L1", "L2", "L3", "L4", "L5a", "L5b", "L6"):
    print(" ", k, dict(C(r[k] for r in B)))
print("arm B publishers marked as sellers", sorted({p for r in B for p, s in zip(r["publishers"].split(" | "),
      r["publisher_sells_ai_or_security"].split(" | ")) if s.startswith("yes")}))
print("settled", dict(C(r["kind"] for r in S)), dict(C(r["page"][0] for r in S if r["kind"] == "settled difference")))

print("\nIMPLIED (derived by the reviewer from stated figures; post hoc)")
print("A01 first post: cost", round(287.43 + 15.50, 2), "less income about 205 =", round(287.43 + 15.50 - 205, 2))
print("A11: 693 - 338 =", 693 - 338, "; stated loss 503; difference", 503 - (693 - 338))
a10 = round(825.91 - 697.91 - 0, 2)
print("A10 income: all fifteen 825.91 less A08 697.91 less A09 0 =", a10)
for u, inc, loss in (("A08", 697.91, 203), ("A09", 0, 89), ("A10", a10, 256)):
    print(f"{u}: income {inc:.2f} + 5 x average loss {loss} = implied spending about {inc + 5 * loss:.0f}")
print("if implied sums were allowed: both sides, short =", len(both) + 3, "; with A07 at both coders' class,", len(both) + 4, "; covered 0")
print("A12: 48 + 48 =", 48 + 48, "; 33648 / 7 =", round(33648 / 7, 1))
