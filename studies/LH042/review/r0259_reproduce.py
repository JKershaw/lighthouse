"""R-0259: independent reproduction of LH042 record 0.4's consequential calculations.

Reads the retained index bodies (HTML) directly, not data/index_reads.csv or scripts/build.py,
and data/counts.csv for the count, publisher and series tallies. Offline; no network.
Run: python3 -I studies/LH042/review/r0259_reproduce.py  (from the repository root)
"""
import csv, html, os, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "data")

def text(path):
    b = open(path, encoding="utf-8", errors="replace").read()
    b = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", b, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", " ", b))
    return re.sub(r"\s+", " ", t)

N = r"([\d,]+)"
ROW = re.compile(r"(20\d\d-\d\d-\d\d)\s+(?:(\d) sweeps · latest plotted\s+)?" + N +
                 r"\s+(?:" + N + r" to " + N + r"\s+)?" + N + r"\s+" + N + r"\s+" + N + r"\s+(\d+)\b")

def rows(path):
    t = text(path)
    seg = t[t.index("Recent sweeps"):t.index("Top countries")]
    out = []
    for m in ROW.finditer(seg):
        d, n, tot, lo, hi, mcp, llm, oc, a2a = m.groups()
        f = lambda s: int(s.replace(",", "")) if s else None
        out.append(dict(date=d, sweeps=int(n) if n else 1, total=f(tot), lo=f(lo), hi=f(hi),
                        mcp=f(mcp), llm=f(llm), openclaw=f(oc), a2a=int(a2a)))
    return sorted(out, key=lambda r: r["date"])

nov = rows(os.path.join(D, "round4-2026-11-08", "001.body"))
dec = rows(os.path.join(D, "index-2026-12-03T1414Z", "001.body"))
print("rows parsed: November read", len(nov), "; December read", len(dec))
same = sum(1 for r in nov if r in dec)
print("November rows restated identically in December:", same, "of", len(nov))
new = [r for r in dec if r["date"] not in {x["date"] for x in nov}]
print("new rows in December read:", new)
print()

def rng(r):
    return None if r["sweeps"] == 1 else r["hi"] - r["lo"]

def describe(step, r):
    R = rng(r)
    if R is None:
        return "not assessable"
    return "larger" if abs(step) >= R else "not distinguishable"

tally = {}
for cat, sid in (("openclaw", "S42"), ("llm", "S43"), ("mcp", "S44")):
    c = Counter(); ups = downs = 0
    print(f"{sid} ({cat})")
    for a, b in zip(dec, dec[1:]):
        s = b[cat] - a[cat]
        ups += s > 0; downs += s < 0
        desc = describe(s, b)
        c[desc] += 1
        print(f"  {a['date']} -> {b['date']}  step {s:+,}  end-month sweeps {b['sweeps']}  range {rng(b)}  {desc}")
    print(f"  steps up {ups}, down {downs}; {dict(c)}")
    print(f"  min {min(r[cat] for r in dec):,} ({min(dec, key=lambda r: r[cat])['date']}), "
          f"max {max(r[cat] for r in dec):,} ({max(dec, key=lambda r: r[cat])['date']}), "
          f"last {dec[-1][cat]:,}")
    tally[sid] = c
print()

oc = [r["openclaw"] for r in dec]
last = dec[-1]["openclaw"] - dec[-2]["openclaw"]
print(f"OpenClaw step to 1 December: {last:+,} = {100*last/dec[-2]['openclaw']:.2f}% of {dec[-2]['openclaw']:,}")
steps = [b - a for a, b in zip(oc, oc[1:])]
print("largest absolute OpenClaw step:", max(steps, key=abs), "; is Dec highest point:", dec[-1]["openclaw"] == max(oc))
print("April to June fall:", dec[1]["openclaw"] - [r for r in dec if r["date"] == "2026-06-26"][0]["openclaw"])
ranges = {r["date"]: rng(r) for r in dec if rng(r) is not None}
print("stated within-month ranges of totals:", ranges)
w = max(ranges, key=ranges.get)
print(f"post hoc: widest stated range {ranges[w]:,} ({w}); December step {last:,} larger: {last > ranges[w]}; "
      f"ratio {last/ranges[w]:.2f}; excess {last-ranges[w]:,}")
print(f"December total {dec[-1]['total']:,}; December sweeps listed {dec[-1]['sweeps']}")
print()

# counts.csv tallies
cr = list(csv.DictReader(open(os.path.join(D, "counts.csv"), encoding="utf-8")))
adm = [r for r in cr if r["status"] == "admitted"]
pubs = {r["publisher"].split(" (")[0] for r in adm}
ser = defaultdict(set)
for r in adm:
    ser[r["series"]].add(r["date_end"])
multi = sorted(s for s, ds in ser.items() if len(ds) >= 2)
print("admitted counts:", len(adm), "; publishers (name before any parenthesis):", len(pubs), "; series:", len(ser))
print("series with two or more dates:", len(multi), multi)
print("earliest date_start:", min(r["date_start"] for r in adm), "; latest date_end:", max(r["date_end"] for r in adm))
# index values in counts.csv agree with the December body
cmap = {"S42": "openclaw", "S43": "llm", "S44": "mcp"}
bad = 0
for r in adm:
    if r["series"] in cmap:
        row = [x for x in dec if x["date"] == r["date_end"]]
        if not row or row[0][cmap[r["series"]]] != int(r["count"]):
            bad += 1; print("  mismatch", r["id"], r["date_end"], r["count"])
print("S42-S44 counts disagreeing with the December body:", bad)
print()

# Rapid7 arithmetic (C96, C97), from figures in the retained body
t7 = text(os.path.join(D, "research-2026-12-07T1418Z", "001.body"))
for k in ["20,354", "8,193 flagged 7,675 hold up", "54.8% (4,209)", "58% of the 20,354",
          "not a census", "11,676 hosts in 115 countries", "14,064 findings across 11,891 IP addresses",
          "429 hosts", "Nov 18, 2026", "10 November 2026"]:
    print(f"  Rapid7 body contains {k!r}: {k in t7}")
print(f"  4,209 / 7,675 = {100*4209/7675:.2f}%; 58% of 20,354 = {0.58*20354:,.0f}; "
      f"11,891 - 429 = {11891-429:,} (page's filtered sample: 11,676)")
