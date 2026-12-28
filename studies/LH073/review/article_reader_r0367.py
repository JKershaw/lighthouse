#!/usr/bin/env python3
"""R-0367: who paid, by case and by source, and A01's two posts side by side.
Offline: python3 -I studies/LH073/review/article_reader_r0367.py"""
import csv
from collections import Counter
from pathlib import Path
R = list(csv.DictReader((Path(__file__).resolve().parents[1] / 'data/ledger-a.csv').open()))
kind = lambda r: 'operator' if r['who_paid'].startswith('operator') else 'not stated' if r['who_paid'].startswith('not') else 'customer only'
print('cases', len(R), dict(Counter(map(kind, R))))
by = {}
for r in R: by.setdefault(r['origin'], set()).add(kind(r))
print('sources', len(by), dict(Counter('/'.join(sorted(v)) for v in by.values())))
two = [r['unit'] for r in R if r['origin'] in ('O-A08', 'O-A09')]
print('cases from the two company experiments', len(two), two)
a = next(r for r in R if r['unit'] == 'A01')
for k in ('page_ids', 'pub_dates', 'income_outside', 'period_cost'): print('A01', k, ':', a[k])
print('A01 share of stated cost: first post %.1f%%' % (100 * 205 / 302.93))
a = next(r for r in R if r['unit'] == 'A11')
print('A11 cost_inference:', a['cost_inference'], '| cost_other:', a['cost_other'])
