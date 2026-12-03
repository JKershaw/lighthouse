#!/usr/bin/env python3
"""R-0219: independent reproduction of LH057 record 0.1's consequential figures.

Written by the evidence reviewer on 3 December 2026 without importing or re-running studies/LH057/scripts/tabulate.py.
Reads only studies/LH057/data/read-*/derived.json.gz and studies/LH057/fetchlog.csv (offline).
Replay: python3 -I studies/LH057/review/r0219_reproduce.py > studies/LH057/review/r0219_output.txt
"""
import csv, gzip, json, re, statistics
from datetime import date, datetime, timedelta
from pathlib import Path

S = Path(__file__).resolve().parents[1]
reads = []
for p in sorted((S / 'data').glob('read-*/derived.json.gz')):
    reads.append(json.loads(gzip.open(p).read()))
reads.sort(key=lambda r: r['read_utc'])
print('reads:', len(reads), [r['label'] for r in reads])

# --- fetch log against derived files
log = [r for r in csv.DictReader(open(S / 'fetchlog.csv')) if r['purpose'].startswith('outcome read')]
print('\n## Fetch log: outcome rows', len(log))
for r, l in zip(reads, log):
    print(r['label'], l['utc_time'], 'status', l['status'], 'bytes', l['bytes'],
          'time match', r['read_utc'] == l['utc_time'], 'hash match', r['sha256_received'] == l['sha256'],
          'same UTC day as label', l['utc_time'][:10] == r['label'][:10], 'attempt', l['purpose'][-9:])

# --- measure 1
K = ['sessions', 'attempts', 'reconnaissance', 'successes_summary', 'successes_stats',
     'success_addresses_summary', 'success_addresses_stats', 'addresses_total', 'new_addresses', 'new_addresses_hours']
print('\n## Measure 1 by read')
for r in reads:
    print(r['label'], r['last_updated'], [r.get(k) for k in K], r.get('addresses_as_of'), r.get('sensors_since'))
    # internal consistency of GreyNoise's split
    if None not in (r['sessions'], r['attempts'], r['reconnaissance']):
        assert r['attempts'] + r['reconnaissance'] == r['sessions'], r['label']
print('attempts + reconnaissance == sessions at every read: True')

def t(s): return datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ')
print('\n## Measure 1 changes (later minus earlier)')
diffs = {k: [] for k in K}
for a, b in zip(reads, reads[1:]):
    h = round((t(b['last_updated']) - t(a['last_updated'])).total_seconds() / 3600, 2)
    row = []
    for k in ['sessions', 'attempts', 'reconnaissance', 'successes_summary', 'success_addresses_summary', 'addresses_total']:
        x, y = a.get(k), b.get(k)
        d = None if x is None or y is None else y - x
        diffs[k].append(d)
        row.append(d)
    print(a['label'][:10], '->', b['label'][:10], h, row)
a, b = reads[0], reads[-1]
print('first to last: sessions %+d attempts %+d recon %+d addresses %+d hours %.2f' % (
    b['sessions'] - a['sessions'], b['attempts'] - a['attempts'], b['reconnaissance'] - a['reconnaissance'],
    b['addresses_total'] - a['addresses_total'], (t(b['last_updated']) - t(a['last_updated'])).total_seconds() / 3600))
# post hoc claim: 30 Nov->1 Dec change inside range of nine earlier changes for sessions/attempts; recon/addresses lowest
for k in ['sessions', 'attempts', 'reconnaissance', 'addresses_total']:
    early, x = diffs[k][:9], diffs[k][9]
    print(k, 'earlier nine range', min(early), max(early), '30Nov->1Dec', x,
          'inside' if min(early) <= x <= max(early) else ('below all' if x < min(early) else 'above all'))
print('addresses_total rose at every read:', all(d > 0 for d in diffs['addresses_total']))
for k in ['sessions', 'attempts', 'reconnaissance']:
    print(k, 'rose at every read:', all(d > 0 for d in diffs[k]))

# --- measures 2 and 3: earliest read holding each UTC day complete
def series(bykey, compkey):
    avail = [r for r in reads if r.get(bykey) is not None and r.get(compkey) is True]
    print('available reads:', [r['label'][:10] for r in avail])
    first = min(min(r[bykey]) for r in avail)
    d = date.fromisoformat(first); end = date.fromisoformat(reads[-1]['read_utc'][:10])
    out, revs = {}, []
    while d <= end:
        ds = d.isoformat()
        holders = [r for r in avail if datetime.fromisoformat(r['read_utc'][:-1]) >= datetime.combine(d + timedelta(days=1), datetime.min.time())]
        if not holders:
            out[ds] = 'unavailable'
        else:
            vals = [(r['label'][:10], r[bykey].get(ds, 0)) for r in holders]
            out[ds] = vals[0][1]
            if any(v != vals[0][1] for _, v in vals):
                revs.append((ds, vals))
        d += timedelta(days=1)
    return avail, out, revs

for name, bk, ck in (('Measure 2 successes', 'successes_by_day', 'success_table_complete'),
                     ('Measure 3 entries', 'entries_by_day', 'entry_table_complete')):
    print('\n##', name)
    avail, out, revs = series(bk, ck)
    for r in avail:
        print(' read', r['label'][:10], 'rows', sum(r[bk].values()), 'first', min(r[bk]), 'last', max(r[bk]),
              'unparsed', r.get(bk.replace('_by_day', '_unparsed')),
              'tables rows', r['tables'].get('t_success_det' if bk.startswith('succ') else 't_all'))
    for k, v in out.items():
        print(' ', k, v if v != 0 else 'no row listed (0)')
    print(' revisions:')
    for ds, vals in revs:
        v0 = vals[0][1]; mx = max(abs(v - v0) for _, v in vals)
        print('  ', ds, vals, 'max change', mx, 'over a tenth', mx > 0.1 * v0)
    if bk.startswith('succ'):
        sx = [r['success_distinct_addresses'] for r in avail]
        print(' distinct success addresses per read:', sx)
        ser2 = out

# --- measure 4
print('\n## Measure 4')
for r in reads:
    tb = r['tables']
    sd, ta = tb.get('t_success_det'), tb.get('t_all')
    print(r['label'][:10],
          'succ rows', sd and sd['rows_with_cells'], 'summary', r['successes_summary'], 'stats', r['successes_stats'],
          '| distinct', r.get('success_distinct_addresses'), 'vs', r['success_addresses_summary'], r['success_addresses_stats'],
          '| infra rows', ta and ta['rows_with_cells'], 'vs total', r['addresses_total'],
          'gap', (r['addresses_total'] - ta['rows_with_cells']) if ta else None)
    pairs = {'Technical Similarity Clustering': 't_groups', 'Fingerprints with inconsistent GreyNoise counts': 't_incons'}
    for s in r['sections']:
        if s['heading'] in pairs and pairs[s['heading']] in tb:
            print('     ', s['heading'], 'heading', s['count'], 'rows', tb[pairs[s['heading']]]['rows_with_cells'])

# --- measure 5
print('\n## Measure 5')
prev = None
for r in reads:
    tl = [(e['label'], e['datetime']) for e in r['timeline']]
    print(r['label'][:10], r['summary_cves'], r['summary_names_tracker_cves'], r['mentions_8_5_13_or_8_4_28'],
          r['chart_section_reached'], r['truncated_at_ceiling'], sorted(r['tables']))
    if prev and tl != prev:
        print('   timeline changed:', [x for x in tl if x not in prev], 'from', [x for x in prev if x not in tl])
    prev = tl
    if r['label'] >= '2026-12':
        print('   sections:', [(s['heading'][:60], s['count']) for s in r['sections']])

# --- the comparison (brief): window 21 Nov to 2 Dec, held complete; earlier days first success to 20 Nov at read of 21 Nov
print('\n## Comparison conditions and the two medians')
win = [(date(2026, 11, 21) + timedelta(days=i)).isoformat() for i in range(12)]
held = [d for d in win if ser2.get(d) != 'unavailable']
print('window days held complete:', len(held), held)
print('window days not held:', [d for d in win if d not in held])
r21 = reads[0]
d = date.fromisoformat(min(r21['successes_by_day'])); early = []
while d <= date(2026, 11, 20):
    early.append(r21['successes_by_day'].get(d.isoformat(), 0)); d += timedelta(days=1)
late = [ser2[x] for x in held]
print('earlier: days', len(early), 'median', statistics.median(early), 'range', min(early), max(early), 'sum', sum(early))
print('window (held days only): days', len(late), 'median', statistics.median(late), 'range', min(late), max(late))
print('(computed by the reviewer for checking only; the record, applying the brief\'s stop condition, does not make the comparison)')
print('success list rows == headline at some available read:',
      any(sum(r['successes_by_day'].values()) == r['successes_summary'] for r in reads if r.get('success_table_complete')))
print('reads with no individual success list:', [r['label'][:10] for r in reads if r.get('successes_by_day') is None])
