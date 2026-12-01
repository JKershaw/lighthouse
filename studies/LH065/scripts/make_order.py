#!/usr/bin/env python3
"""LH065: the randomised run order for each provider, from a fixed seed (fixed in the brief, 1 December 2026).

  python3 -I studies/LH065/scripts/make_order.py      writes order/order-anthropic.csv and order/order-openai.csv

27 cells per provider: packets A, B, C x framings neutral, concerned, sceptical x replicates 1 to 3.
Python's random.Random(seed).shuffle over the cells in sorted order; rerunning gives the same files.
"""
import csv
import os
import random

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEEDS = {'anthropic': 20261201065, 'openai': 20261201066}
CELLS = [(p, f, r) for p in 'ABC' for f in ('neutral', 'concerned', 'sceptical') for r in (1, 2, 3)]

for provider, seed in SEEDS.items():
    cells = list(CELLS)
    random.Random(seed).shuffle(cells)
    path = os.path.join(HERE, 'order', 'order-%s.csv' % provider)
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['position', 'cell_id', 'provider', 'packet', 'framing', 'replicate', 'seed'])
        for i, (p, fr, r) in enumerate(cells, 1):
            w.writerow([i, '%s-%s-%s-r%d' % (provider[:3], p, fr[:3], r), provider, p, fr, r, seed])
    print(path)
