"""R-0254 (reader-and-inference review of LH044 record 0.1): two checks, offline.

1. The short form's ranges "over four weekly reads": walled of read, per stratum, over reads 1 to 4
   only, and over the baseline plus reads 1 to 4.
2. Walled of read by stratum x class group x route at each read, to see whether the named-against-drawn
   difference survives within route and within service type.

Reads only the retained classes.csv files; definitions from scripts/compare_reads.py. No request.
    python3 -I studies/LH044/review/r0254_reader_check.py > studies/LH044/review/r0254_reader_check-output.txt
Written 6 December 2026 by the R-0254 reviewer (Claude Code, Opus 5.5).
"""
import csv
import importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('cr', ROOT / 'scripts' / 'compare_reads.py')
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)
READS = [('baseline', '2026-11-08T1920Z'), ('read 1', '2026-11-15T1413Z'), ('read 2', '2026-11-22T1417Z'),
         ('read 3', '2026-11-29T1414Z'), ('read 4', '2026-12-06T1413Z')]


def state(c):
    if c in cr.UNKNOWN:
        return 'unknown'
    if c in cr.DECLARED:
        return 'declared'
    return 'walled' if c in cr.WALLS else 'read_not_walled'


rows = {}
for name, stamp in READS:
    with open(ROOT / 'data' / f'read-{stamp}' / 'classes.csv', newline='') as f:
        rows[name] = list(csv.DictReader(f))

print('1. Walled of read per stratum')
tally = defaultdict(dict)
for name, rs in rows.items():
    for strat in ('named', 'drawn'):
        st = [state(r['class']) for r in rs if r['stratum'] == strat]
        w = st.count('walled'); rd = w + st.count('read_not_walled')
        tally[strat][name] = (w, rd)
        print(f'  {name:8} {strat:5} {w}/{rd}')
for strat in ('named', 'drawn'):
    for label, names in (('reads 1-4', READS[1:]), ('baseline + reads 1-4', READS)):
        ws = [tally[strat][n][0] for n, _ in names]; rds = [tally[strat][n][1] for n, _ in names]
        print(f'  {strat} {label}: walled {min(ws)} to {max(ws)}, read {min(rds)} to {max(rds)}')

print('\n2. Walled/read by stratum, class group, route')
for name, rs in rows.items():
    g = defaultdict(lambda: [0, 0, 0])
    for r in rs:
        s = state(r['class'])
        k = (r['stratum'], r['class_group'], r['route'])
        g[k][2] += 1
        if s == 'walled':
            g[k][0] += 1
        if s in ('walled', 'read_not_walled'):
            g[k][1] += 1
    print(f'  {name}')
    for k in sorted(g):
        w, rd, n = g[k]
        print(f'    {k[0]:5} {k[1]:12} {k[2]:12} walled {w}/{rd} read (of {n})')
