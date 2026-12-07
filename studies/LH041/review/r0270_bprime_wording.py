"""R-0270 recheck of LH041 1.1's b' wording, from retained read-2 tables only (offline).
Replay from the repository root:
  python3 -I studies/LH041/review/r0270_bprime_wording.py > studies/LH041/review/r0270_bprime_wording-output.txt
Prints counts and wave ids only: no package name, no hash."""
import csv, re
from pathlib import Path
R = Path("studies/LH041")
G = R / "data/2026-12-07T1418Z/tables/amendment2/groupings.csv"
B = R / "review/groupings_b_unknown-read2-output.txt"
NAMES = {"W01": "Shai-Hulud", "W02": "Shai-Hulud 2.0", "W06": "TanStack", "W07": "AntV",
         "W08": "Miasma (post hoc)", "W11": "ChainDrop"}
g = {(r["view"], r["wave"], r["scope"]): r for r in csv.DictReader(G.open())}
bp = {}
lines = B.read_text().splitlines()
hdr = next(i for i, l in enumerate(lines) if l.startswith("view,wave,scope"))
for row in csv.DictReader(lines[hdr:hdr + 48]):
    bp[(row["view"], row["wave"], row["scope"])] = row
print("view,wave,name,scope,npm_packages,known_maint(brief),b_hashes_dropped,"
      "pkgs_all_hashes_dropped,share_of_npm_only_via_dropped,share_of_known_only_via_dropped,"
      "bp_known,bp_share,bp_clusters,bp_later,brief_clusters,b_clusters,bp_reading")
five_drop, five_cl, five_later = [], [], []
for (view, w, scope), r in sorted(g.items()):
    if w not in NAMES or scope != "indicator+window" and w != "W11":
        continue
    b = bp[(view, w, scope)]
    n = int(r["npm_packages"]); k = int(r["npm_known_both"]); d = int(r["b_packages_all_hashes_dropped"])
    if n == 0:
        continue
    print(",".join(map(str, [view, w, NAMES[w], scope, n, k, r["b_hashes_dropped"], d,
          round(d / n, 3), round(d / k, 3) if k else "", b["bp_known_both"], b["bp_share"],
          b["bp_clusters"], b["bp_reach"], r["brief_clusters"], r["b_clusters"], b["bp_reading"]])))
    if w != "W02" and view == "posthoc":
        five_drop.append(int(r["b_hashes_dropped"])); five_cl.append(int(b["bp_clusters"])); five_later.append(int(b["bp_reach"]))
print("five big waves other than W02 (post hoc view, all scopes listed): hashes dropped",
      min(five_drop), "to", max(five_drop), "| b' clusters", min(five_cl), "to", max(five_cl),
      "| after the first", min(five_later), "to", max(five_later))
print("b' reading in all of them unknown, W02 spread:",
      all(bp[k]["bp_reading"] == "unknown" for k in bp if k[1] in NAMES and k[1] != "W02" and int(bp[k]["npm_packages"] or 0) > 0 and k[0] == "posthoc"),
      bp[("posthoc", "W02", "indicator")]["bp_reading"])
