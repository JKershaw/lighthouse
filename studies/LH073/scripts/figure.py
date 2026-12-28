#!/usr/bin/env python3
"""Draw articles/what-ai-agents-earn.svg from the arm A cases with both sides.

Offline, standard library only: python3 -I studies/LH073/scripts/figure.py
Each number below is checked against the wording in data/ledger-a.csv, so the
figure fails to build if the ledger no longer says it. The share is income
divided by stated cost, a derived measurement made for the article; the cases
differ in length and in which costs they state, so no average is drawn.
"""
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LEDGER = {r['unit']: r for r in csv.DictReader((ROOT / 'studies/LH073/data/ledger-a.csv').open())}

# unit, name, cost, income, label, [(ledger field, text it must hold)]
CASES = [
    ('A01', "One person's agents, 30 days", 302.93, 205, 'about $205 of $303 *',
     [('cost_inference', 'USD 287.43'), ('cost_servers', 'USD 15.50'), ('income_outside', 'about USD 205')]),
    ('A11', 'One small business, 77 hours', 693, 338, '$338 of $693, one cost only',
     [('cost_other', 'USD 693'), ('income_outside', 'USD 338')]),
    ('A12', 'Seven companies together, 12 days', 33648, 96, '$96 of $33,648',
     [('cost_other', 'USD 33,648'), ('income_outside', 'USD 96')]),
    ('A13', 'The biggest spender of those seven', 6714, 0, '$0 of $6,714',
     [('cost_other', 'USD 6,714'), ('income_outside', '0 (no subscribers)')]),
    ('A16', "One person's agent, 30 days", 5, 0, '€0 of about $5, AI model only',
     [('cost_inference', 'about USD 5'), ('income_outside', 'EUR 0')]),
]
for unit, _, _, _, _, checks in CASES:
    for field, text in checks:
        assert text in LEDGER[unit][field], (unit, field, text)
assert abs(287.43 + 15.50 - 302.93) < 0.005

W, X, BAR = 480, 16, 448
TOP, STEP = 98, 68
H = TOP + STEP * len(CASES) + 44
TITLE = 'Stated cost, and how much of it was earned'
DESC = ('Five horizontal bars, one for each published case. Each full bar is that case\'s own stated cost and the filled part '
        'is what it earned from outside: ' + '; '.join(f'{n}, {l.replace(" *", "")}' for _, n, _, _, l, _ in CASES)
        + '. No bar is full. The bars are not on one money scale.')
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="chart-title chart-desc">',
     f'<title id="chart-title">{escape(TITLE)}</title>', f'<desc id="chart-desc">{escape(DESC)}</desc>',
     '''<style>
svg { --bg:#fbfaf7; --ink:#1f1f1f; --muted:#5d5850; --track:#e3ddd1; --teal:#1f6576; color-scheme:light dark; }
@media (prefers-color-scheme: dark) { svg { --bg:#15191b; --ink:#e6e2d9; --muted:#aaa498; --track:#2f3538; --teal:#8ec4d4; } }
text { font-family:"Source Sans 3", "Source Sans Pro", system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-variant-numeric:tabular-nums lining-nums; fill:var(--ink); }
.head { font-size:18px; font-weight:600; }
.sub { font-size:14px; fill:var(--muted); }
.nm { font-size:15px; font-weight:600; }
.val { font-size:14px; }
</style>''',
     f'<rect width="{W}" height="{H}" fill="var(--bg)"/>',
     f'<text class="head" x="{X}" y="28">{escape(TITLE)}</text>',
     f'<text class="sub" x="{X}" y="49">Full bar: what each case says it spent. Filled: what it earned.</text>',
     f'<text class="sub" x="{X}" y="67">Every figure is the operator\'s own claim.</text>']
for i, (_, name, cost, income, label, _) in enumerate(CASES):
    y = TOP + STEP * i
    o.append(f'<text class="nm" x="{X}" y="{y + 6}">{escape(name)}</text>')
    o.append(f'<rect x="{X}" y="{y + 14}" width="{BAR}" height="12" rx="2" fill="var(--track)"/>')
    if income:
        o.append(f'<rect x="{X}" y="{y + 14}" width="{max(BAR * income / cost, 1.5):.1f}" height="12" rx="{2 if income / cost > .05 else 0}" fill="var(--teal)"/>')
    o.append(f'<text class="val" x="{X}" y="{y + 43}">{escape(label)}</text>')
o.append(f'<text class="sub" x="{X}" y="{H - 28}">* Mostly crypto tokens, valued by the operator. Their other post,</text>')
o.append(f'<text class="sub" x="{X}" y="{H - 11}">on about three months: $0 in cash, about $50 at most in tokens.</text>')
o.append('</svg>\n')
(ROOT / 'articles/what-ai-agents-earn.svg').write_text('\n'.join(o))
for unit, name, cost, income, _, _ in CASES:
    print(f'{unit} {name}: {income}/{cost} = {100 * income / cost:.1f} per cent of the stated cost')
