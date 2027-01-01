"""LH075, post hoc (written after the outcome was seen): do library-day totals from stage 5's table agree with
stage 2's row counts from the log itself, on the days both hold? Offline."""
import csv, glob, os, sys
from collections import defaultdict
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
five, two = defaultdict(int), defaultdict(int)
for x in glob.glob(D + '/counts/*.csv'):
    for r in csv.DictReader(open(x, newline='')):
        five[r['project'], r['date']] += int(r['n'])
for x in glob.glob(D + '/names/*.csv'):
    for r in csv.DictReader(open(x, newline='')):
        two[r['project'], r['date']] += int(r['n'])
for k in sorted(two):
    if k in five:
        print(*k, two[k], five[k], f'{100 * (five[k] / two[k] - 1):+.3f}%')
print('libraries in stage 2:', sorted({p for p, _ in two}), '; of them in stage 5:', sorted({p for p, _ in two} & {p for p, _ in five}))
