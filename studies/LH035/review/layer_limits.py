"""For each of the ten layers: how many of its rows have a page stating some limit of the
instrument's own, and how many rest on the papers or on our reading alone. Written for record
0.5 (schedule row LH035-title), after the title had been questioned, so post hoc.
A row counts as stating no limit under the record's own rule: its cannot_see field begins
"not stated", or it is I06 (RIPE RIS), whose page gives only a deprecation note.
Run from the repository root: python3 -I studies/LH035/review/layer_limits.py
Offline: reads only studies/LH035/data/instruments.json."""
import json
from pathlib import Path

D = Path(__file__).resolve().parent.parent
rows = json.loads((D / "data/instruments.json").read_text())["rows"]
LAYERS = {1: "physical", 2: "routing", 3: "addresses", 4: "names", 5: "certificates",
          6: "running services", 7: "web content", 8: "software supply",
          9: "vulnerability and exploitation", 10: "traffic"}


def silent(r):
    return r["cannot_see"].startswith("not stated") or r["id"] == "I06"


print("rows", len(rows), "stating no limit", sum(map(silent, rows)))
for n, name in LAYERS.items():
    here = [r for r in rows if n in r["layers"]]
    s = [r for r in here if silent(r)]
    lit = [r["id"] for r in s if (r.get("literature") or "").strip()]
    print(f"{n:2} {name}: {len(here)} rows, {len(s)} silent "
          f"({', '.join(r['id'] for r in s) or 'none'}); of the silent, papers noted for {', '.join(lit) or 'none'}")
    prim = [r for r in here if r["primary"] == n]
    print(f"     on this layer first: {len(prim)}, silent {sum(map(silent, prim))}")
