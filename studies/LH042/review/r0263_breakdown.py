"""R-0263 (reader-and-inference review of LH042 v0.4): where the index's
Nov->Dec 2026 rise sits in the publisher's own country and organisation
breakdowns, as printed on the two retained index pages; and the sizes of the
steps against the stated ranges. Offline; reads only retained bodies.
Run from the repository root: python3 -I studies/LH042/review/r0263_breakdown.py
Post hoc: chosen by the reviewer after reading the December page (one look,
two breakdowns). The breakdowns are of the index's total, not of the OpenClaw
category; organisation names are left out of this output on purpose."""
import re, html
D = 'studies/LH042/data/'
def text(p):
    t = open(D + p, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
def block(t, start, end):
    s = t[t.index(start) + len(start):t.index(end)]
    return {m.group(1).strip(): int(m.group(2).replace(',', ''))
            for m in re.finditer(r'([^\d,]+?)\s+([\d,]+)', s)}
def head(t):
    g = lambda pat: int(re.search(pat, t).group(1).replace(',', ''))
    return dict(total=g(r'Total exposed ([\d,]+)'), critical=g(r'Critical ([\d,]+)'),
                openclaw=g(r'([\d,]+) OpenClaw gateways As of'))
nov, dec = text('round4-2026-11-08/001.body'), text('index-2026-12-03T1414Z/001.body')
hn, hd = head(nov), head(dec)
print('headline Nov -> Dec:', {k: (hn[k], hd[k], hd[k] - hn[k]) for k in hn})
rise = hd['total'] - hn['total']
for name, a, b in [('countries', 'Top countries', 'Top organizations'),
                   ('organisations', 'Top organizations', 'What this index')]:
    n, d = block(nov, a, b), block(dec, a, b)
    keys = sorted(set(n) | set(d), key=lambda k: -(d.get(k, 0) - n.get(k, 0)))
    print(f'\n{name}: top-10 sum Nov {sum(n.values()):,} Dec {sum(d.values()):,}')
    for i, k in enumerate(keys):
        a_, b_ = n.get(k), d.get(k)
        delta = (b_ or 0) - (a_ or 0) if a_ is not None and b_ is not None else None
        label = k if name == 'countries' else f'org #{i+1}'
        print(f'  {label:28s} Nov {a_ if a_ is not None else "not in top 10":>14} Dec {b_ if b_ is not None else "not in top 10":>14}'
              + (f'  change {delta:+,} ({delta/rise:.0%} of total rise)' if delta is not None else ''))
    both = [k for k in keys if k in n and k in d]
    top2 = sorted(both, key=lambda k: -(d[k] - n[k]))[:2]
    s2 = sum(d[k] - n[k] for k in top2)
    print(f'  two largest {name} changes together: {s2:+,} = {s2/rise:.0%} of the total rise {rise:+,}')
# steps vs ranges, from index_reads.csv (December read)
import csv
rows = [r for r in csv.DictReader(open(D + 'index_reads.csv')) if r['read'].startswith('index-2026-12')]
rows.sort(key=lambda r: r['sweep'])
toi = lambda s: int(s.replace(',', '')) if s else None
ranges = [toi(r['range_high']) - toi(r['range_low']) for r in rows if r['range_low']]
print('\nstated within-month ranges of totals:', ranges, 'widest', max(ranges))
oc = [(r['sweep'], toi(r['openclaw'])) for r in rows]
print('OpenClaw Dec step', oc[-1][1] - oc[-2][1], 'as share of Nov', f"{(oc[-1][1]-oc[-2][1])/oc[-2][1]:.1%}")
print('OpenClaw share of total, by sweep:', [(s, f"{v/toi(r['total']):.0%}") for (s, v), r in zip(oc, rows)])
