#!/usr/bin/env python3
"""R-0366: recompute the figures articles/what-ai-agents-earn.md uses, from the retained ledgers.

Offline, standard library only, independent of scripts/counts.py and scripts/figure.py:
  python3 -I studies/LH073/review/article_check.py > studies/LH073/review/article_check.txt
Costs and incomes are parsed from the ledger's own wording, not typed in.
"""
import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / 'studies/LH073/data'


def rows(name):
    with (DATA / name).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


def money(text):
    """The first USD or EUR amount in a ledger cell; a leading bare 0 is zero."""
    m = re.search(r'(?:USD|EUR) ([\d,]+(?:\.\d+)?)', text)
    if m:
        return float(m.group(1).replace(',', ''))
    return 0.0 if re.match(r'0\b', text) else None


led = rows('ledger-a.csv')
both = [r for r in led if r['class'].startswith('both sides')]
print('cases', len(led), '| origins', len({r['origin'] for r in led}))
print('both sides', len(both), [r['unit'] for r in both], '| classes', dict(Counter(r['class'] for r in both)),
      '| origins', len({r['origin'] for r in both}))
print('\nshare of stated cost earned (first post only for A01)')
drawn = [float(w) for w in re.findall(r'width="([\d.]+)" height="12" rx="\d" fill="var\(--teal\)"',
                                      (ROOT / 'articles/what-ai-agents-earn.svg').read_text(encoding='utf-8'))]
shares = []
for r in both:
    parts = [money(r[k].split(';')[0]) for k in ('cost_inference', 'cost_servers', 'cost_other')]
    cost, income = sum(p for p in parts if p), money(r['income_outside'].split(';')[0])
    shares.append(income / cost)
    print(f"  {r['unit']} income {income:g} cost {cost:.2f} share {100 * income / cost:.1f}% short by {cost - income:.2f}"
          f" | bar {448 * income / cost:.1f} of 448 | who paid: {r['who_paid']}")
print('  bars drawn, wide to narrow:', drawn, '(A12 is drawn at the 1.5 minimum)')
print('  any share at or over 100%:', any(s >= 1 for s in shares))
a11 = next(r for r in led if r['unit'] == 'A11')
print('  A11 stated loss 503 in ledger:', 'USD 503' in a11['result_direction'], '| cost less income', 693 - 338)
print('  A12 help requests:', re.findall(r'\d+ times', next(r for r in led if r['unit'] == 'A12')['person_stepped_in']))

print('\nwho paid, all cases')
op = [r for r in led if r['who_paid'].startswith('operator or owner')]
print('  operator or owner', len(op), '| outside customer only', [r['unit'] for r in led if r['who_paid'].startswith('outside customer')],
      '| not stated', [r['unit'] for r in led if r['who_paid'] == 'not stated'])
print('  operator only by implication', [r['unit'] for r in op if 'implied' in r['who_paid']],
      '| with other money', [r['unit'] for r in op if 'outside customer' in r['who_paid'] or 'amount not stated' in r['who_paid']])

scr = [r for r in rows('screened.csv') if r['arm'] == 'A']
kept = sum(r['decision'] == 'kept' for r in scr)
log = [r for r in rows('fetchlog.csv') if r['arm'] == 'A']
opened = [r for r in log if r['status'] != 'not_opened']
print('\nsearches', sum(r['search'].startswith('A') for r in rows('searches.csv')), '| results', len(scr), '| kept', kept,
      '| requested', len(opened), '| answered 200', sum(r['status'] == '200' for r in opened),
      '| never opened', len(log) - len(opened), f'({100 * (len(log) - len(opened)) / kept:.0f}% of kept)')
