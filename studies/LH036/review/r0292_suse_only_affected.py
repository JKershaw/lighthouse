"""R-0292 (reader-and-inference review of LH036 v0.4): list SUSE products
classed 'only Affected' and 'Released' for main kernel packages at the
14 December read, to see what the 44-of-121 denominator is made of.
Offline; reads studies/LH036/data/tables.json only.
Run: python3 -I studies/LH036/review/r0292_suse_only_affected.py
"""
import json, re, collections
MAIN = {"kernel-default", "kernel-source", "kernel-rt", "kernel-64kb"}
t = json.load(open("studies/LH036/data/tables.json"))
rows = t["per_read"]["2026-12-14T1412Z"]["suse"]["states"]
prod = collections.defaultdict(set)
for p, pkg, st in rows:
    if pkg in MAIN:
        prod[p].add(st)
released = sorted(p for p, s in prod.items() if "Released" in s)
only_aff = sorted(p for p, s in prod.items() if s == {"Affected"})
print("products with main kernel pkg", len(prod), "released", len(released), "only Affected", len(only_aff))
def fam(p):
    m = re.search(r"(1[256](\.\d)?)( SP(\d))?", p)
    return (m.group(1), m.group(4)) if m else ("?", None)
print("\n-- only Affected --")
for p in only_aff: print(p)
print("\n-- Released --")
for p in released: print(p)
