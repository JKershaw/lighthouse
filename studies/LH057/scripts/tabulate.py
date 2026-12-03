#!/usr/bin/env python3
"""LH057 tabulator, written for record 0.1 on 3 December 2026, after every read had been taken and seen.

It implements the brief's measures 1 to 5, the earliest-read rule for each UTC day, the brief's missing-evidence
rules (unavailable is never zero) and the brief's comparison, as studies/LH057/brief.md (protocol 0.1) writes them.
It adds no rule of its own except where its output says so (the pairing of section headings with tables in
measure 4, and how "the page stops listing successes individually" is read from the derived files).

Input: only studies/LH057/data/read-*/derived.json.gz (offline; nothing is fetched).
Output: studies/LH057/analysis/tabulation.json and studies/LH057/analysis/tables.md.

Replay:  python3 -I studies/LH057/scripts/tabulate.py

Every count is GreyNoise's, as its page stated it for its own sensors: not victims, not compromised systems,
not an internet-wide rate.
"""
from datetime import datetime, date, timedelta
from pathlib import Path
from statistics import median
import gzip
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
OUT = ROOT / 'analysis'
TRACKER_CVES = ['CVE-2026-109618', 'CVE-2026-109619']
U = 'unavailable'

# Measure 1: GreyNoise's running totals, as the collector named them.
TOTALS = ['sessions', 'attempts', 'reconnaissance', 'successes_summary', 'successes_stats',
          'success_addresses_summary', 'success_addresses_stats', 'addresses_total', 'new_addresses',
          'new_addresses_hours']
TEXT_FIELDS = ['addresses_as_of', 'last_updated', 'sensors_since']

# Measure 4: section heading -> table id. The derived files do not link a heading to its table (tables are stored
# by id, sorted); this pairing by name was written by the tabulator's author after the files were seen.
SECTION_TABLE = {
    'Successful Exploitation': 't_success_det',
    'Indicators Associated with Successful Exploitation': 't_success',
    'Block candidates': 't_block',
    'Newly Observed Attack Infrastructure': 't_new',
    'Technical Similarity Clustering': 't_groups',
    'Observed User-Agents': 't_ua',
    'Observed Infrastructure': 't_all',
    'Fingerprints with inconsistent GreyNoise counts': 't_incons',
    'IP Addresses': 't_u_ips',
    'Domains': 't_u_domains',
    'URLs': 't_u_urls',
    'Files': 't_u_files',
    'Process Command Lines': 't_u_cmds',
    'Files Created or Modified by Attackers': 't_files',
}


def load():
    reads = []
    for f in sorted(DATA.glob('read-*/derived.json.gz')):
        with gzip.open(f) as fh:
            d = json.load(fh)
        d['_path'] = str(f.relative_to(ROOT))
        reads.append(d)
    reads.sort(key=lambda d: d['read_utc'])
    return reads


def ts(s):
    return datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ')


def v(x):
    return U if x is None else x


def complete_at(day, read):
    """A UTC day is complete at a read made after 23:59:59 UTC that day."""
    return ts(read['read_utc']).date() > date.fromisoformat(day)


def daterange(a, b):
    d = date.fromisoformat(a)
    e = date.fromisoformat(b)
    while d <= e:
        yield d.isoformat()
        d += timedelta(days=1)


def measure1(reads):
    rows = []
    for r in reads:
        row = {'label': r['label'], 'read_utc': r['read_utc']}
        for k in TOTALS + TEXT_FIELDS:
            row[k] = v(r.get(k))
        rows.append(row)
    changes = []
    enough = len(reads) >= 7  # brief: fewer than seven available reads -> no changes between them
    if enough:
        for a, b in zip(reads, reads[1:]):
            c = {'from': a['label'], 'to': b['label']}
            if a.get('last_updated') and b.get('last_updated'):
                c['hours_between_last_updated'] = round(
                    (ts(b['last_updated']) - ts(a['last_updated'])).total_seconds() / 3600, 2)
            else:
                c['hours_between_last_updated'] = U
            for k in TOTALS:
                x, y = a.get(k), b.get(k)
                if x is None or y is None:
                    c[k] = U
                else:
                    c[k] = y - x
                    if y < x:
                        c[k + '_note'] = "fell: GreyNoise's revision, not a negative count"
            changes.append(c)
    return {'available_reads': len(reads), 'changes_reported': enough, 'by_read': rows, 'changes': changes}


def dated_series(reads, by_key, complete_key):
    """Measures 2 and 3: per read, rows by UTC day; then the earliest-read value for each completed day."""
    per_read = []
    for r in reads:
        bd = r.get(by_key)
        comp = r.get(complete_key)
        if bd is None or comp is not True:
            per_read.append({'label': r['label'], 'status': U,
                             'reason': 'table not found by the parser' if bd is None else
                             'table cut by the 4 MiB ceiling'})
            continue
        per_read.append({'label': r['label'], 'status': 'available', 'by_day': bd,
                         'rows': sum(bd.values()),
                         'first_day': min(bd) if bd else None, 'last_day': max(bd) if bd else None})
    avail = [(r, p) for r, p in zip(reads, per_read) if p['status'] == 'available']
    if not avail:
        return {'per_read': per_read, 'series': [], 'revisions': [], 'span': None}
    first = min(p['first_day'] for _, p in avail if p['first_day'])
    # the last day any available read holds complete
    last = max((date.fromisoformat(r['read_utc'][:10]) - timedelta(days=1)).isoformat() for r, _ in avail)
    # the series also lists days up to the last read's day, so that days never held complete are shown
    final = max(r['read_utc'][:10] for r in reads)
    series, revisions = [], []
    for day in daterange(first, final):
        holders = [(r, p) for r, p in avail if complete_at(day, r)]
        if not holders:
            partial = [(r['label'], p['by_day'].get(day, 0)) for r, p in avail if day <= r['read_utc'][:10]]
            series.append({'day': day, 'value': U, 'status': 'not held complete by any available read',
                           'partial_reads': partial})
            continue
        r0, p0 = holders[0]
        val = p0['by_day'].get(day, 0)
        entry = {'day': day, 'value': val, 'earliest_complete_read': r0['label'],
                 'status': 'rows listed' if val else 'no row listed'}
        if r0 is not avail[0][0] and day < avail[0][0]['read_utc'][:10]:
            entry['first_held_by_later_read'] = True
        later = [(r['label'], p['by_day'].get(day, 0)) for r, p in holders[1:]]
        diffs = [(lab, x) for lab, x in later if x != val]
        if diffs:
            entry['later_values'] = later
            maxdev = max(abs(x - val) for _, x in diffs)
            rev = {'day': day, 'earliest_value': val, 'earliest_read': r0['label'], 'later_values': later,
                   'max_abs_change': maxdev,
                   'over_a_tenth': (maxdev > 0.1 * val) if val else True}
            revisions.append(rev)
        series.append(entry)
    return {'per_read': per_read, 'series': series, 'revisions': revisions,
            'span': {'first_day_held': first, 'last_day_held_complete': last}}


def measure4(reads):
    out = []
    for r in reads:
        row = {'label': r['label']}
        tabs = r.get('tables') or {}
        sd = tabs.get('t_success_det')
        ta = tabs.get('t_all')

        def cmp(a, b):
            if a is None or b is None:
                return U
            return 'agree' if a == b else 'differ (%s vs %s)' % (a, b)
        srows = sd['rows_with_cells'] if sd and sd['complete'] else None
        row['success_rows_vs_summary_total'] = cmp(srows, r.get('successes_summary'))
        row['success_rows_vs_stats_total'] = cmp(srows, r.get('successes_stats'))
        sda = r.get('success_distinct_addresses') if r.get('success_table_complete') else None
        row['success_distinct_addresses_vs_summary'] = cmp(sda, r.get('success_addresses_summary'))
        row['success_distinct_addresses_vs_stats'] = cmp(sda, r.get('success_addresses_stats'))
        arows = ta['rows_with_cells'] if ta and ta['complete'] else None
        row['infrastructure_rows_vs_address_total'] = cmp(arows, r.get('addresses_total'))
        secs = []
        for s in r.get('sections', []):
            if s.get('count') is None:
                continue
            tid = SECTION_TABLE.get(s['heading'])
            t = tabs.get(tid) if tid else None
            if t is None:
                res = U + (' (no table paired by name)' if tid is None else ' (table not found)')
            elif not t['complete']:
                res = U + ' (table cut by the 4 MiB ceiling)'
            else:
                res = cmp(t['rows_with_cells'], s['count'])
                if res.startswith('differ'):
                    res = 'differ (table rows %s, heading %s)' % (t['rows_with_cells'], s['count'])
            secs.append({'heading': s['heading'], 'heading_count': s['count'], 'table': tid, 'result': res})
        row['section_counts'] = secs
        out.append(row)
    return out


def measure5(reads):
    rows, changes = [], []
    prev = None
    for r in reads:
        cur = {
            'label': r['label'],
            'timeline': [(e['label'], e['datetime']) for e in r.get('timeline', [])],
            'summary_cves': r.get('summary_cves'),
            'summary_names_tracker_cves': v(r.get('summary_names_tracker_cves')),
            'mentions_8_5_13_or_8_4_28': v(r.get('mentions_8_5_13_or_8_4_28')),
            'sensors_since': v(r.get('sensors_since')),
            'chart_section_reached': v(r.get('chart_section_reached')),
            'truncated_at_ceiling': v(r.get('truncated_at_ceiling')),
            'tables': {k: {'rows': t['rows_with_cells'], 'complete': t['complete']}
                       for k, t in sorted((r.get('tables') or {}).items())},
            'sections': [(s['heading'], s['count'], s.get('rest')) for s in r.get('sections', [])],
        }
        rows.append(cur)
        if prev:
            for k in ('timeline', 'summary_cves', 'summary_names_tracker_cves', 'mentions_8_5_13_or_8_4_28',
                      'sensors_since', 'chart_section_reached'):
                if cur[k] != prev[k]:
                    changes.append({'field': k, 'after_read': prev['label'], 'at_or_before_read': cur['label'],
                                    'before': prev[k], 'after': cur[k]})
            if set(cur['tables']) != set(prev['tables']):
                changes.append({'field': 'tables present', 'after_read': prev['label'],
                                'at_or_before_read': cur['label'],
                                'removed': sorted(set(prev['tables']) - set(cur['tables'])),
                                'added': sorted(set(cur['tables']) - set(prev['tables']))})
            ph = [s[0] for s in prev['sections']]
            ch = [s[0] for s in cur['sections']]
            if ph != ch:
                changes.append({'field': 'section headings', 'after_read': prev['label'],
                                'at_or_before_read': cur['label'],
                                'removed': [h for h in ph if h not in ch], 'added': [h for h in ch if h not in ph]})
        prev = cur
    return {'by_read': rows, 'changes': changes}


def comparison(reads, m2):
    """Brief, 'The comparison that matters', with its conditions from 'What would leave it inconclusive'."""
    per = m2['per_read']
    avail = [p for p in per if p['status'] == 'available']
    reasons = []
    if len(reads) < 7:
        reasons.append('fewer than seven of the thirteen reads available')
    agree_any = False
    for r, p in zip(reads, per):
        if p['status'] == 'available' and r.get('successes_summary') is not None and \
                p['rows'] == r['successes_summary']:
            agree_any = True
    if avail and not agree_any:
        reasons.append("the success table's rows differ from the headline success total at every available read")
    # "the page stops listing successes individually": read here as an individual list held at earlier reads and
    # not found at any read from some read to the last one (the derived files can show only "not found within the
    # 4 MiB each read held", never why).
    last_avail = max((i for i, p in enumerate(per) if p['status'] == 'available'), default=None)
    stopped_from = None
    if last_avail is not None and last_avail < len(per) - 1:
        stopped_from = per[last_avail + 1]['label']
        reasons.append('the page stops listing successes individually, as far as these reads can see: no read from '
                       '%s to the last (%s) holds an individual list of successes' % (stopped_from, per[-1]['label']))
    window = list(daterange('2026-11-21', '2026-12-02'))
    held = {e['day']: e for e in m2['series']}
    held_days = [d for d in window if d in held and held[d]['value'] != U]
    unheld_days = [d for d in window if d not in held_days]
    big_rev = [x for x in m2['revisions'] if x['over_a_tenth']]
    if big_rev:
        reasons.append('earlier days revised by more than a tenth of a day\'s count: ' +
                       ', '.join(x['day'] for x in big_rev))
    res = {'window_days': window, 'window_days_held_complete': held_days,
           'window_days_not_held_complete': unheld_days, 'conditions_failing': reasons}
    if reasons and any(r.startswith(("the success table's rows differ", 'the page stops listing',
                                     'fewer than seven')) for r in reasons):
        res['made'] = False
        res['note'] = ('Not made, as the brief directs; measure 2 is reported as the page\'s list, explicitly not as '
                       "GreyNoise's full count.")
        return res
    first = held and min(held)
    early = [e['value'] for e in m2['series'] if first <= e['day'] <= '2026-11-20' and e['value'] != U]
    late = [held[d]['value'] for d in held_days]
    res.update({'made': True,
                'earlier': {'median': median(early), 'min': min(early), 'max': max(early), 'days': len(early)},
                'window': {'median': median(late), 'min': min(late), 'max': max(late), 'days': len(late)}})
    return res


def md(t):
    lines = ['# LH057 tabulation', '',
             'Output of `python3 -I studies/LH057/scripts/tabulate.py`, read only from the derived files under '
             'studies/LH057/data/. Every count is GreyNoise\'s, from its own sensors, as its page stated it at the '
             'read: not victims, not compromised systems, not an internet-wide rate. "unavailable" is never zero.', '']
    m1 = t['measure1']
    lines += ['## Measure 1: running totals by read', '',
              'Available reads: %d of 13 (changes between reads %s).' % (
                  m1['available_reads'], 'reported' if m1['changes_reported'] else 'not reported: fewer than seven'),
              '',
              '| Read | Last updated | Sessions | Attempts | Recon | Successes (summary / stats) | Success addresses '
              '(summary / stats) | Addresses total (as of) | New (hours) | Sensors since |',
              '|---|---|---:|---:|---:|---|---|---|---|---|']
    for r in m1['by_read']:
        lines.append('| %s | %s | %s | %s | %s | %s / %s | %s / %s | %s (%s) | %s (%s) | %s |' % (
            r['label'], r['last_updated'], r['sessions'], r['attempts'], r['reconnaissance'],
            r['successes_summary'], r['successes_stats'], r['success_addresses_summary'],
            r['success_addresses_stats'], r['addresses_total'], r['addresses_as_of'], r['new_addresses'],
            r['new_addresses_hours'], r['sensors_since']))
    lines += ['', 'Changes between consecutive reads (later minus earlier; hours between GreyNoise\'s "Last updated" '
              'stamps):', '',
              '| From | To | Hours | Sessions | Attempts | Recon | Successes (summary) | Success addresses (summary) '
              '| Addresses total |', '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for c in m1['changes']:
        def f(k):
            return '%s%s' % (c[k], ' (fell: revision)' if c.get(k + '_note') else '')
        lines.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            c['from'], c['to'], c['hours_between_last_updated'], f('sessions'), f('attempts'),
            f('reconnaissance'), f('successes_summary'), f('success_addresses_summary'), f('addresses_total')))
    s = t['measure1_window']
    lines += ['', 'First to last available read: ' + ', '.join('%s %s' % (k, s[k]) for k in s), '']

    for name, key in (('Measure 2: successes by UTC day (shell-start date)', 'measure2'),
                      ('Measure 3: address entries by UTC day (`entry` date)', 'measure3')):
        m = t[key]
        lines += ['## ' + name, '', 'Per read:', '']
        for p in m['per_read']:
            if p['status'] == 'available':
                lines.append('- %s: available, %d rows, first day %s, last day %s' % (
                    p['label'], p['rows'], p['first_day'], p['last_day']) +
                    (', distinct success addresses %s' % p['distinct_addresses'] if 'distinct_addresses' in p else ''))
            else:
                lines.append('- %s: unavailable (%s)' % (p['label'], p['reason']))
        lines += ['', 'Series, each completed day at the earliest available read holding it complete:', '',
                  '| Day | Value | Status | Earliest complete read | Later reads (listed when any differs) |', '|---|---:|---|---|---|']
        for e in m['series']:
            later = ''
            if e.get('later_values'):
                later = '; '.join('%s: %s' % (a, b) for a, b in e['later_values'])
            if e['value'] == U:
                later = 'partial reads: ' + '; '.join('%s: %s' % (a, b) for a, b in e.get('partial_reads', []))
            lines.append('| %s | %s | %s | %s | %s |' % (e['day'], e['value'], e['status'],
                                                         e.get('earliest_complete_read', ''), later))
        if m['revisions']:
            lines += ['', 'Days revised at a later read (both values kept; "over a tenth" is the brief\'s threshold):', '']
            for x in m['revisions']:
                lines.append('- %s: %s at %s; later %s; largest change %s; over a tenth: %s' % (
                    x['day'], x['earliest_value'], x['earliest_read'],
                    ', '.join('%s %s' % (a, b) for a, b in x['later_values']), x['max_abs_change'], x['over_a_tenth']))
        else:
            lines += ['', 'No day revised at a later read.']
        lines.append('')

    lines += ['## Measure 4: internal agreement by read', '']
    for r in t['measure4']:
        lines.append('- %s: success rows vs summary total %s; vs stats total %s; distinct success addresses vs '
                     'summary %s; vs stats %s; infrastructure rows vs address total %s' % (
                         r['label'], r['success_rows_vs_summary_total'], r['success_rows_vs_stats_total'],
                         r['success_distinct_addresses_vs_summary'], r['success_distinct_addresses_vs_stats'],
                         r['infrastructure_rows_vs_address_total']))
        for s in r['section_counts']:
            lines.append('  - "%s" (%s) vs %s: %s' % (s['heading'], s['heading_count'], s['table'], s['result']))
    lines += ['', '## Measure 5: the page\'s record of itself', '']
    first = t['measure5']['by_read'][0]
    lines += ['At the first read (%s):' % first['label'], '']
    for lab, dt in first['timeline']:
        lines.append('- timeline: %s, %s' % (lab, dt))
    lines += ['- summary CVEs: %s; names the tracker\'s two: %s' % (first['summary_cves'],
                                                                    first['summary_names_tracker_cves']),
              '- mentions 8.5.13 or 8.4.28: %s; sensors since: %s; chart section reached: %s' % (
                  first['mentions_8_5_13_or_8_4_28'], first['sensors_since'], first['chart_section_reached']), '',
              'Changes, each placed after the last read without it and at or before the first read with it:', '']
    for c in t['measure5']['changes']:
        lines.append('- ' + json.dumps(c, ensure_ascii=False))
    lines += ['', 'Section headings and counts at each read whose headings differ from the read before:', '']
    prevh = None
    for r in t['measure5']['by_read']:
        h = [s[0] for s in r['sections']]
        if h != prevh:
            lines.append('- %s: ' % r['label'] + '; '.join('%s%s%s' % (a, ' (%s)' % b if b is not None else '',
                                                                       c or '') for a, b, c in r['sections']))
            lines.append('  tables: ' + ', '.join('%s %s%s' % (k, x['rows'], '' if x['complete'] else ' (cut)')
                                                   for k, x in r['tables'].items()))
        prevh = h
    lines += ['', 'Every read: summary names the tracker\'s two CVEs: %s; truncated at the 4 MiB ceiling: %s' % (
        sorted({str(r['summary_names_tracker_cves']) for r in t['measure5']['by_read']}),
        sorted({str(r['truncated_at_ceiling']) for r in t['measure5']['by_read']})), '']
    c = t['comparison']
    lines += ['## The comparison', '', 'Window days (21 November to 2 December) held complete: %d (%s); not held '
              'complete: %d (%s).' % (len(c['window_days_held_complete']), ', '.join(c['window_days_held_complete']),
                                      len(c['window_days_not_held_complete']),
                                      ', '.join(c['window_days_not_held_complete'])), '']
    if c['made']:
        lines.append('Made: earlier %s; window %s.' % (c['earlier'], c['window']))
    else:
        lines.append(c['note'])
    lines += ['', 'Conditions from the brief that fail:', '']
    lines += ['- ' + x for x in c['conditions_failing']] or ['- none']
    return '\n'.join(lines) + '\n'


def main():
    reads = load()
    m2 = dated_series(reads, 'successes_by_day', 'success_table_complete')
    for r, p in zip(reads, m2['per_read']):
        if p['status'] == 'available':
            p['distinct_addresses'] = v(r.get('success_distinct_addresses'))
    m3 = dated_series(reads, 'entries_by_day', 'entry_table_complete')
    m1 = measure1(reads)
    a, b = reads[0], reads[-1]
    win = {}
    for k in ('sessions', 'attempts', 'reconnaissance', 'addresses_total'):
        if a.get(k) is not None and b.get(k) is not None:
            win[k] = '%s to %s (change %s)' % (a[k], b[k], b[k] - a[k])
    win['hours between first and last "Last updated"'] = round(
        (ts(b['last_updated']) - ts(a['last_updated'])).total_seconds() / 3600, 2)
    t = {'reads': [{'label': r['label'], 'read_utc': r['read_utc'], 'file': r['_path'],
                    'sha256_received': r.get('sha256_received')} for r in reads],
         'measure1': m1, 'measure1_window': win, 'measure2': m2, 'measure3': m3,
         'measure4': measure4(reads), 'measure5': measure5(reads)}
    t['comparison'] = comparison(reads, m2)
    OUT.mkdir(exist_ok=True)
    (OUT / 'tabulation.json').write_text(json.dumps(t, indent=1, ensure_ascii=False) + '\n')
    (OUT / 'tables.md').write_text(md(t))
    print('wrote', OUT / 'tabulation.json', 'and', OUT / 'tables.md')


if __name__ == '__main__':
    main()
