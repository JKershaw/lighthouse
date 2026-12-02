#!/usr/bin/env python3
"""R-0209 (LH055 round 3 evidence review) independent checks, offline, standard library.
Run: python3 -I studies/LH055/review/r3_evidence_checks.py
A. Panel: alternative normalisation (whitespace only, no marker or link-number folding) and a
   sentence-level test: every line of 40+ characters in each endpoint's first copy that is not a
   link card must occur (whitespace-normalised, link numbers dropped) in the 1 December copy, and vice versa.
B. Per-read changed lines under whitespace-only normalisation, to show what normalisation hides.
"""
import os, re, difflib
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
READS = ["baseline-2026-11-17T2030Z", "read-2026-11-18T1417Z", "read-2026-11-19T1417Z", "read-2026-11-20T1416Z",
         "read-2026-11-21T1414Z", "read-2026-11-22T1412Z", "read-2026-11-23T1418Z", "read-2026-11-24T1416Z",
         "read-2026-11-27T1414Z", "read-2026-12-01T1414Z"]
ws = lambda s: re.sub(r"\s+", " ", s).strip()
def nolink(s):
    s = re.sub(r"\s*\[\d+\]", "", s)
    s = re.sub(r"\[[^\]]*withheld[^\]]*\]", "[W]", s)
    s = re.sub(r"(\d{1,3}\.){1,3}\[W\]", "[W]", s); s = re.sub(r"\[W\]/\d{1,2}", "[W]", s)
    return ws(s)
def copies(p):
    out = []
    for lab in READS:
        name = ("S" + p[1:]) if lab.startswith("baseline") else p
        path = os.path.join(D, lab, "text", name + ".txt")
        if os.path.exists(path):
            out.append((lab, open(path, encoding="utf-8").read().split("\n")))
    return out
for p in ["P01", "P02", "P03", "P04", "P05", "P06"]:
    c = copies(p)
    (l0, a), (l1, b) = c[0], c[-1]
    raw = sum(1 for d in difflib.ndiff([ws(x) for x in a if ws(x)], [ws(x) for x in b if ws(x)]) if d[:2] in ("- ", "+ "))
    A = [nolink(x) for x in a if len(nolink(x)) >= 40]
    B = set(nolink(x) for x in b)
    Bl = [nolink(x) for x in b if len(nolink(x)) >= 40]
    As = set(nolink(x) for x in a)
    gone = [x for x in A if x not in B]
    new = [x for x in Bl if x not in As]
    print(f"{p}: first copy {l0}, last {l1}; whitespace-only changed lines {raw}")
    print(f"  long lines (>=40 chars) of first copy missing from last: {len(gone)}")
    for x in gone: print("    - " + x[:150])
    print(f"  long lines of last copy not in first: {len(new)}")
    for x in new: print("    + " + x[:150])
    # per-read whitespace-only
    row = []
    for (la, xa), (lb, xb) in zip(c, c[1:]):
        n = sum(1 for d in difflib.ndiff([ws(x) for x in xa if ws(x)], [ws(x) for x in xb if ws(x)]) if d[:2] in ("- ", "+ "))
        row.append(f"{lb[5:15]}:{n}")
    print("  whitespace-only per read: " + " ".join(row))

# C. Spot checks behind R-0209's findings (text facts, retained copies only)
import gzip
def lines(rel): return open(os.path.join(D, rel), encoding="utf-8").read().split("\n")
p05 = lines("read-2026-11-18T1417Z/text/P05.txt")
rows = [x for x in p05[90:117] if x.strip()]
print(f"\nC1 Check Point prompt table rows, lines 91 to 117: {len(rows)}; line 118 starts: {p05[117][:30]!r}")
r04 = lines("round2-2026-11-17T2124Z/text/R04.txt")
print("C2 Equixly R04 line 60 contains 'about 27 prompts':", "about 27 prompts" in r04[59])
h02 = lines("intake-2026-11-27T1415Z/text/H02.txt")
print("C3 S16 line 159 contains 'AI agents have focused on credentials for AI services':",
      "AI agents have focused on credentials for AI services" in h02[158])
r03 = lines("round2-2026-11-17T2124Z/text/R03.txt")
print("C4 CrowdStrike R03 lines 315 and 323 mention 'ARTEX configuration files':",
      "ARTEX configuration files" in r03[314], "ARTEX configuration files" in r03[322])
h01b = gzip.open(os.path.join(D, "intake-2026-11-18T1419Z/bodies/H01.raw.gz")).read().decode("utf-8", "replace")
i = h01b.find("In November, Mandiant and GTIG")
m = re.search(r'href="([^"]+)"', h01b[i:i + 600])
print("C5 S15 line 148 (Table 3 lead-in) links to:", m.group(1) if m else None)
s04 = lines("baseline-2026-11-17T2030Z/text/S04.txt"); s07 = lines("baseline-2026-11-17T2030Z/text/S07.txt")
s01 = " ".join(lines("baseline-2026-11-17T2030Z/text/S01.txt"))
print("C6 2,900 a minute paired with: Censys S04 l.245 '2,250 tenants':", "2,250 tenants, peaking at 2,900" in s04[244],
      "| StepSecurity S07 l.144 '151,000':", "151,000" in s07[143] and "2,900" in s07[143],
      "| S16 l.153 '151,000':", "151,000" in h02[152] and "2,900" in h02[152],
      "| FBI S01 has '151,000' or '2,900':", "151,000" in s01 or "2,900" in s01,
      "| Equixly R04 l.66 has '2,900':", "2,900" in r04[65])
h03 = lines("intake-2026-12-01T1416Z/text/H03.txt")
print("C7 8 October: FBI 'unavailable on' ... 'October 8':", "October 8, 2026, following" in s01,
      "| Censys statement/closed-source S04 l.222:", "On October 8" in s04[221] and "taken down" in s04[221],
      "| StepSecurity repo down S07 l.134:", "came down the same day" in s07[133],
      "| Wiz closed-source S17 l.25:", "closed-source on October 8" in h03[24],
      "| Check Point deletion Sept 8 l.153 / closed-source Oct 8 l.56:", "September 8" in p05[152], "October 8th" in p05[55])
