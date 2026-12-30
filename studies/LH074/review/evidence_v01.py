#!/usr/bin/env python3
"""Evidence review of LH074 record 0.1: an independent recount from read 1's kept pages, offline.

  python3 -I studies/LH074/review/evidence_v01.py > studies/LH074/review/evidence_v01.txt

Written from the pages and the brief, using html.parser; imports neither analyse.py nor describe_v01.py.
It prints no product or reference of a row shown as unfixed or without a fix date.
"""
import collections
import datetime as dt
import gzip
import hashlib
import html.parser
import json
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent.parent
LO, HI = dt.date(2025, 6, 1), dt.date(2026, 9, 8)


class Tables(html.parser.HTMLParser):
    """Every table as (heading cells, body rows), and the text outside tables."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables, self.row, self.cell, self.inside, self.text = [], None, None, False, []

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tables.append([]); self.inside = True
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th"):
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self.row.append(" ".join("".join(self.cell).split())); self.cell = None
        elif tag == "tr":
            self.tables[-1].append(self.row); self.row = None
        elif tag == "table":
            self.inside = False

    def handle_data(self, s):
        if self.cell is not None:
            self.cell.append(s)
        elif not self.inside:
            self.text.append(s)


MONTH = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}


def date(s):
    m = re.fullmatch(r"(\d{4})-([A-Za-z]{3}|\d{1,2})-(\d{1,2})", s.strip())
    if not m:
        return None
    mon = MONTH.get(m[2].lower()) if m[2].isalpha() else int(m[2])
    return dt.date(int(m[1]), mon, int(m[3]))


def pc(a, b):
    return "%d/%d = %.2f%%" % (a, b, 100 * a / b)


log = {x["page"]: x for x in map(json.loads, open(HERE / "fetchlog.jsonl")) if x["read"] == "read-01"}
ASOF = {"current": dt.date(2026, 12, 22), "2025": dt.date(2026, 3, 17)}
rows = []
print("PAGES")
for page in ("current", "2025"):
    raw = gzip.open(HERE / "data/read-01" / (page + ".html.gz")).read()
    p = Tables(); p.feed(raw.decode())
    stamp = re.search(r"Most recent update:\s*([\w ,-]{10,18}\d)", " ".join(" ".join(p.text).split()))
    print(" ", page, "hash matches log:", hashlib.sha256(raw).hexdigest() == log[page]["sha256"],
          "| update date printed:", stamp and stamp[1], "| rows per table:", [len(t) - 1 for t in p.tables])
    for t in p.tables:
        for c in t[1:]:
            r = dict(zip(t[0], c))
            kind = "closed" if "Date Fixed" in r else "open" if len(t[0]) > 4 else "past deadline"
            rows.append({"page": page, "kind": kind, "id": r["Project Zero Reference"], "vendor": r["Reported to"],
                         "product": r["Product"], "rep_txt": r["Date Reported"], "rep": date(r["Date Reported"]),
                         "fix_txt": r.get("Date Fixed", ""), "fix": date(r.get("Date Fixed", "")),
                         "ft": r.get("Fix time (Days)", ""), "prot_txt": r.get("First Known User Device Protected", "")})

print("\nIRREGULAR ROWS, whole pages")
n = collections.Counter(r["id"] for r in rows if r["id"])
for k, c in n.items():
    if c > 1:
        print("  one reference on", c, "rows:", [(r["page"], r["kind"], r["vendor"], r["rep_txt"]) for r in rows if r["id"] == k])
for r in rows:
    if not r["id"] or not r["rep"]:
        print("  no reference or no readable report date:", r["page"], r["kind"], "| ref given:", bool(r["id"]),
              "| vendor:", repr(r["vendor"]), "| report date text:", repr(r["rep_txt"]), "| fix time:", repr(r["ft"]))
    elif r["kind"] == "closed":
        if not r["fix"]:
            print("  closed, no date:", r["page"], r["vendor"], r["rep_txt"], repr(r["fix_txt"]), "| fix time:", repr(r["ft"]),
                  "| in group:", LO <= r["rep"] <= HI)
        else:
            d = (r["fix"] - r["rep"]).days
            if str(d) != r["ft"]:
                print("  fix time disagrees:", r["page"], r["vendor"], r["rep_txt"], r["fix_txt"], "dates", d, "page", repr(r["ft"]),
                      "| in group:", LO <= r["rep"] <= HI)
            if d < 0 or r["fix"] > ASOF[r["page"]]:
                print("  fix date before the report or after the page's update date:", r["page"], r["vendor"], r["rep_txt"], r["fix_txt"])
print("  report dates outside their page's year:", collections.Counter(
    (r["page"], r["rep"].year) for r in rows if r["rep"]))

g = [r for r in {r["id"]: r for r in rows if r["rep"] and r["id"]}.values() if LO <= r["rep"] <= HI]
u = [r for r in g if r["kind"] != "closed" or r["fix"]]
f = [r for r in u if r["fix"]]
D = {r["id"]: (r["fix"] - r["rep"]).days for r in f}
by = lambda rs, k: sum(D.get(r["id"], 9999) <= k for r in rs)
print("\nGROUP: reports dated", LO, "to", HI)
print("  in group", len(g), "| usable", len(u), "| fixed", len(f), "| kinds", dict(collections.Counter(r["kind"] for r in u)),
      "| pages", dict(collections.Counter(r["page"] for r in g)))
print("  earliest and latest report:", min(r["rep"] for r in g), max(r["rep"] for r in g))
print("  day 60:", pc(by(u, 60), len(u)), "| day 90:", pc(by(u, 90), len(u)))
every = sorted(D.get(r["id"], 9999) for r in u)
print("  55th and 56th of 110:", every[54], every[55], "| late fixes:", [x for x in every if 90 < x < 9999],
      "| unfixed:", dict(collections.Counter(r["vendor"] for r in u if not r["fix"])))
print("  not fixed by day 90, by vendor:", dict(collections.Counter(r["vendor"] for r in u if D.get(r["id"], 9999) > 90)))
print("  Microsoft's late days:", sorted(D[r["id"]] for r in f if r["vendor"] == "Microsoft" and D[r["id"]] > 90))
bat = collections.defaultdict(list)
for r in u:
    bat[r["product"], r["rep"]].append(r)
for v, c in collections.Counter(r["vendor"] for r in u).most_common():
    x = [r for r in u if r["vendor"] == v]
    print("   %-22s reports %3d batches %3d by60 %3d by90 %3d" % (v, c, len({(r["product"], r["rep"]) for r in x}), by(x, 60), by(x, 90)))
print("  batches", len(bat), "largest", max(map(len, bat.values())), "| batches mixing vendors:",
      sum(len({r["vendor"] for r in b}) > 1 for b in bat.values()))

print("\nAGE RULE, by each page's own update date")
for page in ASOF:
    a = [(ASOF[page] - r["rep"]).days for r in u if r["page"] == page]
    print("  %s: youngest %d days; younger than 74 days: %d; than 104 days: %d" % (page, min(a), sum(x < 74 for x in a), sum(x < 104 for x in a)))
young = [r for r in g if r["page"] == "2025" and (ASOF["2025"] - r["rep"]).days < 104]
print("  2025-page reports younger than 104 days then:", len(young), "| fixed:", sum(bool(r["fix"]) for r in young),
      "| fixed by day 90:", by(young, 90), "| their fix days:", sorted(D.get(r["id"], -1) for r in young))
print("  unfixed rows' ages at their page's date:", sorted(((ASOF[r["page"]] - r["rep"]).days, r["page"]) for r in u if not r["fix"]))
o = [r for r in u if r["page"] == "current" or (ASOF["2025"] - r["rep"]).days >= 104]
print("  shares without those reports:", pc(by(o, 60), len(o)), "|", pc(by(o, 90), len(o)))

print("\nLIMITS")
b = len(g) - len(u)
for name, k in (("neither unusable row in time", 0), ("both in time", b)):
    print("  ", name, pc(by(u, 60) + k, len(g)), "|", pc(by(u, 90) + k, len(g)))
print("   with the misprinted Microsoft report (75 days):", pc(by(u, 60), len(u) + 1), "|", pc(by(u, 90) + 1, len(u) + 1))
P = {r["id"]: int(r["ft"]) for r in f}
print("   by the page's own fix time:", pc(sum(x <= 60 for x in P.values()), len(u)), "|", pc(sum(x <= 90 for x in P.values()), len(u)))
print("   reports by month:", dict(sorted(collections.Counter(str(r["rep"])[:7] for r in g).items())))
print("   whole pages, later months:", dict(sorted(collections.Counter(str(r["rep"])[:7] for r in rows if r["rep"] and r["rep"] > HI).items())))

print("\nFIRST DEVICE PROTECTED")
print("  dated:", sum(bool(date(r["prot_txt"])) for r in f), "of", len(f), "| days from fix:",
      dict(collections.Counter((date(r["prot_txt"]) - r["fix"]).days for r in f if date(r["prot_txt"]))))
print("  other text in the column:", dict(collections.Counter(r["prot_txt"] for r in f if not date(r["prot_txt"]))))
print("  dated, by vendor:", dict(collections.Counter(r["vendor"] for r in f if date(r["prot_txt"]))))

print("\nPOST HOC READINGS")
for k in (57, 58, 59, 60, 61, 62, 63):
    print("  by day", k, pc(by(u, k), len(u)))
print("  on day 60 to 62:", dict(collections.Counter((r["vendor"], str(r["fix"]), D[r["id"]]) for r in f if 60 <= D[r["id"]] <= 62)))
big = [r for r in f if r["vendor"] == "Apple" and r["fix"] == dt.date(2026, 10, 26)]
print("  Apple, 26 October 2026:", len(big), "fixes; days", dict(collections.Counter(D[r["id"]] for r in big)))
moved = by(u, 60) + sum(60 < D[r["id"]] <= 62 for r in big)
print("  that date two days earlier:", pc(moved, len(u)))
print("  vendor and fix date pairs:", len({(r["vendor"], r["fix"]) for r in f}), "| vendor weighted:",
      ["%.1f" % (100 * statistics.mean(by(x, k) / len(x) for x in [[r for r in u if r["vendor"] == v] for v in {r["vendor"] for r in u}])) for k in (60, 90)])
for seed in (1, 2):
    rng = random.Random(seed); bs = list(bat.values())
    for k in (60, 90):
        s = sorted(by(x, k) / len(x) for x in ([r for b in rng.choices(bs, k=len(bs)) for r in b] for _ in range(10000)))
        print("  batch resampling, own seed %d, day %d: %.3f to %.3f" % (seed, k, s[250], s[9749]))
print("  of fixed: by 90", pc(by(f, 90), len(f)), "| 91 to 104", by(f, 104) - by(f, 90), "| 91 to 120", by(f, 120) - by(f, 90),
      "| later than 104", len(f) - by(f, 104), "| mean %.2f" % statistics.mean(D.values()))
print("  Project Zero's 294/346: %.2f%%" % (100 * 294 / 346))

print("\nFOLLOW-UP CHECKS")
odd = [r for r in f if r["prot_txt"].startswith("2") and not date(r["prot_txt"])]
for r in odd:
    x = date(r["prot_txt"].split()[0])
    print("  device date with a note:", r["page"], r["vendor"], "reported", r["rep_txt"], "fixed", r["fix_txt"],
          "column:", repr(r["prot_txt"]), "| days from fix:", (x - r["fix"]).days)
for v in ("Google", "Meta", "Samsung Mobile", "Samsung Semiconductor", "Imagination"):
    print("  late fixes,", v, sorted(D[r["id"]] for r in f if r["vendor"] == v and D[r["id"]] > 90))
print("  Apple's 26 October fixes come from", len({(r["product"], r["rep"]) for r in big}), "batches")
dup = [r for r in rows if r["id"] and n[r["id"]] > 1]
print("  the repeated reference's rows are identical:", all(r == dup[0] for r in dup))
print("  vendor weighted, vendors with 5 or more:", ["%.1f" % (100 * statistics.mean(by(x, k) / len(x) for x in
      [[r for r in u if r["vendor"] == v] for v in {r["vendor"] for r in u}] if len(x) >= 5)) for k in (60, 90)])
print("  reports by month, whole pages, from August 2026:", dict(sorted(collections.Counter(
    str(r["rep"])[:7] for r in {r["id"]: r for r in rows if r["rep"]}.values() if r["rep"] >= dt.date(2026, 8, 1)).items())),
    "| latest report:", max(r["rep"] for r in rows if r["rep"]))
