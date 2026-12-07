"""R-0270 recheck of LH041 1.1 Answer 3's clock agreement, from retained read-2 tables and
retained vendor pages (parsed as text; nothing run from them). Offline. Replay from repo root:
  python3 -I studies/LH041/review/r0270_clocks.py > studies/LH041/review/r0270_clocks-output.txt
Prints times, the public seed scopes and short vendor-page context only (no byline)."""
import csv, gzip, html, re
from pathlib import Path
R = Path("studies/LH041")
T = R / "data/2026-12-07T1418Z/tables/records.csv"
W = R / "data/prebrief/web"
rs = list(csv.DictReader(T.open()))
def earliest(rows):
    v = [r["earliest_registry_time"] for r in rows if r["earliest_registry_time"]]
    return min(v) if v else None
for w, seed in (("W06", "@tanstack/"), ("W07", "@antv/"), ("W13", "tensorlake")):
    wr = [r for r in rs if r["wave"] == w and r["ecosystem"] == "npm"]
    sr = [r for r in wr if r["package"] == seed or r["package"].startswith(seed)]
    print(w, "npm records", len(wr), "| wave earliest", earliest(wr), "| seed", seed, len(sr), "records, earliest", earliest(sr))
def text(f):
    t = gzip.open(W / f).read().decode("utf-8", "replace")
    t = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
for f, pat in (("w01.html.gz", r"2026-05-11T19:20Z"), ("w12.html.gz", r"19:2\d"), ("w12.html.gz", r"May 11, 2026"),
               ("w10.html.gz", r"01:39"), ("w14.html.gz", r"8 October 2026"), ("w14.html.gz", r"\d\d:\d\d")):
    t = text(f); m = re.search(pat, t)
    print(f, repr(pat), "found" if m else "NOT FOUND", ("| " + t[max(0, m.start()-60):m.end()+40] if f != "w14.html.gz" else t[m.start():m.end()+60]) if m else "")
