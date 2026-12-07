"""R-0265 (reader-and-inference review of LH046 0.4): two checks from retained counts.
1. PushEvents per minute in minutes that held any push, by period (is "fewer pushes"
   only shorter push spells, or also a lower rate while present?).
2. All events and control types per file, push-free vs with pushes, against the
   January-August references, by period (how far the 'other kinds' thinned).
Replay: python3 -I studies/LH046/review/recheck/r0265_rates.py (from repo root)."""
import csv, statistics as st, sys
from collections import defaultdict
R = 'studies/LH046/'
def period(label, s):
    if s == 'reference': return 'ref Jan-Aug'
    if s == 'recheck': return 'recheck 8 Nov-6 Dec'
    if s != 'panel': return None
    d = label.rsplit('-', 1)[0]
    return 'panel 1 Sep-14 Oct' if d < '2026-10-15' else 'panel 15 Oct-7 Nov'
def rates(path):
    per = defaultdict(list)
    for r in csv.DictReader(open(path)):
        p = period(r['label'], r['set'])
        if p and int(r['push_events']) > 0:
            per[p].append(int(r['push_events']))
    return per
per = rates(R+'data/minutes.csv')
for k, v in rates(R+'data/recheck-2026-12-07T1414Z/minutes.csv').items(): per[k] += v
print('PushEvents per minute, minutes holding any push (median, n minutes):')
for k in ['ref Jan-Aug', 'panel 1 Sep-14 Oct', 'panel 15 Oct-7 Nov', 'recheck 8 Nov-6 Dec']:
    print(f'  {k:22s} median {st.median(per[k]):7.0f}  n={len(per[k])}')
fl = defaultdict(lambda: defaultdict(list))
for path in [R+'data/files.csv', R+'data/recheck-2026-12-07T1414Z/files.csv']:
    for r in csv.DictReader(open(path)):
        p = period(r['label'], r['set'])
        if not p: continue
        cls = 'no push' if int(r['PushEvent']) == 0 else 'push'
        fl[(p, cls)]['events'].append(int(r['events'])); fl[(p, cls)]['control'].append(int(r['control']))
ref_ev = st.median(fl[('ref Jan-Aug', 'push')]['events'])
print(f'Reference (Jan-Aug, hour 12) median events per file {ref_ev:.0f}')
for k in sorted(fl):
    e, c = fl[k]['events'], fl[k]['control']
    print(f'  {k[0]:22s} {k[1]:8s} n={len(e):3d} events median {st.median(e):8.0f} ({st.median(e)/ref_ev:.3f} of ref)  control median {st.median(c):6.0f}')
