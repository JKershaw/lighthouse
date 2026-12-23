"""R-0331: header-file requests as a share of nodejs.org's counted requests, from retained daily summaries.
Post hoc, reviewer's check. No network. Replay: python3 -I studies/LH034/review/R-0331_headers.py"""
import glob, gzip, json, os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
seen = {}
for p in sorted(glob.glob(os.path.join(root, "read-*", "day-*.raw.gz"))):
    seen.setdefault(os.path.basename(p)[4:12], p)
for d, p in sorted(seen.items()):
    if not "20261021" <= d <= "20261120":
        continue
    j = json.loads(gzip.open(p).read())
    o = j["os"]
    print(d, "total", j["total"], "headers", o.get("headers"), "%.1f%%" % (100 * o.get("headers", 0) / j["total"]), "src %.1f%%" % (100 * o.get("src", 0) / j["total"]))
