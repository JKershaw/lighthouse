"""R-0378: recount, offline, the figures used in the 31 December 2026 wording patch.
Run from the repository root: python3 -I studies/LH047/review/r0378-recount.py
Reads retained tables only: LH046 hourly counts, LH047 week-47 judged requests, LH073 ledger A."""
import collections, csv
csv.field_size_limit(10**8)
rows = lambda p: list(csv.DictReader(open(p, encoding="utf-8", newline="")))
KINDS = ("PushEvent", "CreateEvent", "DeleteEvent")

h = rows("studies/LH046/data/hours.csv")
gone = lambda r: all(int(r[k] or 0) == 0 for k in KINDS)
partly = lambda r: any(int(r[k] or 0) == 0 for k in KINDS) and not gone(r)
print("LH046, files by set: total, with all three kinds absent, with only some absent")
for s in sorted({r["set"] for r in h}):
    x = [r for r in h if r["set"] == s]
    print(f"  {s}: {len(x)}, {sum(map(gone, x))}, {sum(map(partly, x))}")
p = [r for r in h if r["set"] == "panel"]
late = [r for r in p if r["label"][:10] >= "2026-10-15"]
early = [r for r in p if r["label"][:10] < "2026-10-15"]
print(f"  panel to 14 Oct: {sum(map(gone, early))} of {len(early)}; from 15 Oct: {sum(map(gone, late))} of {len(late)}")
d = rows("studies/LH046/data/recheck-2026-12-07T1414Z/hours.csv")
for s in sorted({r["set"] for r in d}):
    x = [r for r in d if r["set"] == s]
    print(f"  December re-check, {s}: {len(x)}, {sum(map(gone, x))}")

q = rows("studies/LH047/data/reaudit-2026-W47/requests-judged.csv")
print("LH047 week 47, 'counted' column:", dict(collections.Counter(r["counted"] for r in q)))
a = [r for r in q if r["overall_A"]]
no = lambda r, k: r[k].startswith("does not comply")
print(f"  judged: {len(a)}; dates {min(r['utc'] for r in a)} to {max(r['utc'] for r in a)}")
for k in ("R1", "R2", "R4", "R5", "R5_excl_robots", "R6", "R7", "R8", "overall_A", "overall_B"):
    print(f"  {k} does not comply: {sum(no(r, k) for r in a)}")
print("  any of R1, R4, R5, R6, R7, R8 (rebuilt from the rule columns):",
      sum(any(no(r, k) for k in ("R1", "R4", "R5", "R6", "R7", "R8")) for r in a))

print("LH073 ledger A, units classed 'both sides':")
for r in rows("studies/LH073/data/ledger-a.csv"):
    if "both sides" in " ".join(str(v) for k, v in r.items() if k == "class"):
        print(f"  {r['unit']} | nested in: {r['nested_in'] or '-'} | {r['origin']} | {r['label'][:90]} | {r['cost_other'][:60]} | {r['income_outside'][:40]}")
