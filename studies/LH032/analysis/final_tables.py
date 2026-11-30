#!/usr/bin/env python3
"""LH032 final tables (record version 1.0, 30 November 2026).

Reads only retained files under studies/LH032/data/ and studies/LH032/review/.
Makes no network request and runs no code from the list. Run from anywhere:

    python3 -I studies/LH032/analysis/final_tables.py > studies/LH032/analysis/final_tables.out

Measures (the brief's derived measures, protocol 0.1, 23 October 2026):
  1. entries by status at each read, per CVE, each instrument version kept apart;
  2. for each entry reaching Fix or Not vuln, the interval from PHP's release
     (21 October 2026 13:30 UTC, CERT-EU) to the first-parent mainline commit
     that recorded it: the list's committer clock, not the vendor's;
  3. entries linking a URL, and with a source-typed securityAdvisory URL;
  4. the advisory-check samples, listed as checks, never merged into counts.
Summary statistics for measure 2 (median, quartiles, counts by day 7/14/30,
split by "recorded at first listing" and "recorded by a later status change")
were chosen on 30 November 2026, after the outcomes had been seen; the
interval itself was fixed by the brief.
Quartiles: statistics.quantiles(n=4, method='inclusive') (linear interpolation
between order statistics). Day k means at most k*24 hours after the release clock.
"""
import gzip
import json
import statistics
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
DATA = STUDY / 'data'
PHP_RELEASE = datetime(2026, 10, 21, 13, 30, tzinfo=timezone.utc)
CVES = ['CVE-2026-109618', 'CVE-2026-109619']
ORDER = ['Fix', 'Vulnerable', 'Investigation', 'Runtime-dependent', 'Workaround', 'Not vuln', '']
FINAL = DATA / 'read-2026-11-30T1417Z'
BASELINE = DATA / 'read-2026-10-23-baseline-audit'


def load(path):
    raw = gzip.decompress(path.read_bytes()) if path.suffix == '.gz' else path.read_bytes()
    return json.loads(raw)


def first_existing(*paths):
    for p in paths:
        if p.exists():
            return p
    return None


def hours(when):
    return (datetime.fromisoformat(when).astimezone(timezone.utc) - PHP_RELEASE).total_seconds() / 3600


def describe(values):
    values = sorted(values)
    out = {'n': len(values)}
    if not values:
        return out
    q = statistics.quantiles(values, n=4, method='inclusive') if len(values) > 1 else [values[0]] * 3
    out.update({'min_h': round(values[0], 1), 'q1_h': round(q[0], 1), 'median_h': round(q[1], 1),
                'q3_h': round(q[2], 1), 'max_h': round(values[-1], 1),
                'median_days': round(q[1] / 24, 2),
                'before_release': sum(v < 0 for v in values),
                'by_day_7': sum(v <= 7 * 24 for v in values),
                'by_day_14': sum(v <= 14 * 24 for v in values),
                'by_day_30': sum(v <= 30 * 24 for v in values),
                'after_day_30': sum(v > 30 * 24 for v in values)})
    return out


def section(title):
    print()
    print('## ' + title)


def main():
    print('# LH032 final tables')
    print('Inputs: retained summaries and entries under studies/LH032/data/; no network.')

    # 1. Status by read
    section('1. Entries by status at each read (list statuses; instrument version per row)')
    rows = []
    for d in sorted(p for p in DATA.iterdir() if p.is_dir() and p.name.startswith('read-')):
        for label, sp in [(d.name, first_existing(d / 'summary.json.gz', d / 'summary.json')),
                          (d.name + '/head-audit', first_existing(d / 'head-audit' / 'summary.json.gz'))]:
            if sp is None:
                continue
            s = load(sp)
            rows.append((label, s))
    header = 'read | instrument | head | head commit time | commits | entries | CVE | ' + ' | '.join(o or 'blank' for o in ORDER) + ' | linking URL | advisory-typed URL | ever changing status'
    print(header)
    for label, s in rows:
        ver = s.get('analysis_version', '0.1 (original, all-branches)')
        for i, cve in enumerate(CVES):
            c = s['status_at_head_cve_10961' + ('8' if i == 0 else '9')]
            unknown = set(c) - set(ORDER)
            assert not unknown, (label, unknown)
            print(' | '.join([label, ver, s['clone_head'][:12], s['head_commit_time'], str(s['commits']),
                              str(s['entries_at_head']), cve] + [str(c.get(o, 0)) for o in ORDER] +
                             [str(s['entries_linking_a_url']), str(s.get('entries_with_advisory_typed_url', 'n/a')),
                              str(s['entries_ever_changing_status'])]))
            assert sum(c.values()) == s['entries_at_head'], label

    # 2. Timing, from the final read's per-entry history (976 surviving identities)
    entries = load(FINAL / 'entries.json.gz')
    fs = load(FINAL / 'summary.json.gz')
    assert len(entries) == fs['entries_at_head'] == 976
    section('2. Interval from PHP release (21 Oct 13:30 UTC) to first mainline commit recording the status')
    print('Population: the %d identities surviving at head %s (read of 30 November, instrument %s).'
          % (len(entries), fs['clone_head'][:12], fs['analysis_version']))
    for i, cve in enumerate(CVES):
        for status in ('Fix', 'Not vuln', 'Fix or Not vuln (earlier of the two)'):
            vals, at_first, later = [], [], []
            for e in entries:
                rec = e['first_recorded_per_cve'][cve]
                if status.startswith('Fix or'):
                    cands = [r for r in (rec['Fix'], rec['Not vuln']) if r]
                    r = min(cands, key=lambda x: datetime.fromisoformat(x['time'])) if cands else None
                else:
                    r = rec[status]
                if not r:
                    continue
                h = hours(r['time'])
                vals.append(h)
                (at_first if r['commit'] == e['first_listed_commit'] else later).append(h)
            print('%s | %s | all: %s' % (cve, status, json.dumps(describe(vals))))
            print('%s | %s | recorded at first listing: %s' % (cve, status, json.dumps(describe(at_first))))
            print('%s | %s | recorded by a later status change: %s' % (cve, status, json.dumps(describe(later))))

    # The analyser's own combined field (either CVE), as v0.2 reported it at the first read
    comb = [e['hours_from_php_release_to_that_commit'] for e in entries if e['first_fix_or_not_vuln']]
    section('2b. Analyser field first_fix_or_not_vuln (either CVE, Fix or Not vuln combined)')
    print(json.dumps(describe(comb)))

    # Entries that once recorded Fix/Not vuln but do not at head
    section('2c. Surviving entries that recorded Fix or Not vuln and later lost it, per CVE')
    for i, cve in enumerate(CVES):
        lost = []
        for e in entries:
            hist = [c['status'][i] for c in e['status_changes']]
            if any(s in ('Fix', 'Not vuln') for s in hist) and e['status_at_head'][i] not in ('Fix', 'Not vuln'):
                lost.append((e['supplier'], e['product'], ' > '.join(hist)))
        print('%s: %d' % (cve, len(lost)))
        for item in lost:
            print('  ' + ' | '.join(item))

    # Batching: distinct commits carrying first Fix/Not vuln records (CVE-2026-109618)
    section('2d. Commits carrying first Fix-or-Not-vuln records, CVE-2026-109618 (batching)')
    per_commit = Counter()
    times = {}
    for e in entries:
        rec = e['first_recorded_per_cve'][CVES[0]]
        cands = [r for r in (rec['Fix'], rec['Not vuln']) if r]
        if cands:
            r = min(cands, key=lambda x: datetime.fromisoformat(x['time']))
            per_commit[r['commit']] += 1
            times[r['commit']] = r['time']
    print('distinct commits: %d' % len(per_commit))
    for sha, n in sorted(per_commit.items(), key=lambda kv: datetime.fromisoformat(times[kv[0]])):
        print('  %s %s day %.2f: %d entries' % (sha[:7], times[sha], hours(times[sha]) / 24, n))

    # Identities seen at earlier reads (instrument 0.2/0.3) but absent at the final head
    section('2e. Identities present at an earlier read (instrument 0.2 or 0.3) but absent at the final head')
    final_keys = {(e['supplier'], e['product']) for e in entries}
    gone = {}
    for d in sorted(p for p in DATA.iterdir() if p.is_dir() and p.name.startswith('read-')):
        for ep in [d / 'entries.json.gz', d / 'head-audit' / 'entries.json.gz']:
            if not ep.exists():
                continue
            for e in load(ep):
                k = (e['supplier'], e['product'])
                if k not in final_keys:
                    gone[k] = (ep.parent.name if ep.parent.name != 'head-audit' else d.name + '/head-audit',
                               e['status_at_head'], bool(e['first_fix_or_not_vuln']))
    print('count: %d' % len(gone))
    for k, v in sorted(gone.items()):
        print('  %s | %s | last seen %s | status there %s | ever Fix/Not vuln %s' % (k[0], k[1], v[0], v[1], v[2]))

    # Baseline Investigation entries: where are they at the stop? (derived view chosen 30 Nov, post hoc)
    section('2f. Entries in Investigation at the audited first read (2fdc314, instrument 0.2): status at the final head (0.3)')
    base = {(e['supplier'], e['product']): e for e in load(BASELINE / 'entries.json.gz')}
    fin = {(e['supplier'], e['product']): e for e in entries}
    for i, cve in enumerate(CVES):
        tab = Counter()
        for k, e in base.items():
            if e['status_at_head'][i] == 'Investigation':
                tab[fin[k]['status_at_head'][i] if k in fin else '(identity absent at final head)'] += 1
        print('%s: %d in Investigation at first read -> %s' % (cve, sum(tab.values()), dict(tab)))

    # 3. Links at the final head
    section('3. Links at the final head')
    src = load(FINAL / 'source_entries.json.gz')
    print('entries linking an HTTP(S) URL (Markdown links column): %d of %d' % (fs['entries_linking_a_url'], len(entries)))
    print('entries with a source-typed securityAdvisory URL: %d of %d' % (fs['entries_with_advisory_typed_url'], len(entries)))
    print('source rows read: %d; with advisory_urls: %d' % (len(src), sum(bool(r.get('advisory_urls')) for r in src)))
    by_status = Counter()
    for r in src:
        if r.get('advisory_urls'):
            by_status[tuple(r.get('status', []))[:1]] += 1
    print('advisory-typed rows by CVE-2026-109618 status:', dict((k[0] if k else '?', v) for k, v in by_status.items()))

    # 4. Advisory checks
    section('4. Advisory-check samples (checks, not counts)')
    checks = [(STUDY / 'review' / 'advisory-check-2026-10-23', 'late check of 23 October (review)')]
    checks += [(d / 'advisory-check', d.name) for d in sorted(DATA.iterdir()) if (d / 'advisory-check').is_dir()]
    for path, label in checks:
        log = json.loads((path / 'read_log.json').read_text())
        sel = json.loads((path / 'selection.json').read_text())
        st = Counter(str(r.get('status')) for r in log)
        print('%s: %d requests, statuses %s; selected entries %d' % (label, len(log), dict(st), len(sel)))
        for s in sel:
            print('   entry: %s | %s | %s' % (s.get('supplier'), s.get('product'), s.get('status')))
        for r in log:
            print('   GET %s -> %s' % (r.get('url'), r.get('status')))

    # CVE-2026-115560 in retained files
    section('5. CVE-2026-115560 in retained list files')
    for d in sorted(p for p in DATA.iterdir() if p.is_dir() and p.name.startswith('read-')):
        for sub in ('list', 'head-list-unanalysed'):
            ld = d / sub
            if not ld.is_dir():
                continue
            hits_header = 0
            hits_any = []
            for f in sorted(ld.glob('*.md')):
                text = f.read_text(errors='replace')
                if '115560' in text:
                    hits_any.append(f.name)
                for line in text.splitlines():
                    if line.startswith('| Supplier') and '115560' in line:
                        hits_header += 1
            print('%s/%s: table headers naming 115560: %d; files mentioning it: %s' % (d.name, sub, hits_header, hits_any or 'none'))

    # 6. The four vendors SOCRadar named before the first read (brief, "already known")
    section('6. Entries at the final head for the vendors SOCRadar named (Palo Alto Networks, Cisco, Fortinet, Splunk)')
    base_keys = set(base)
    for vendor in ('Palo Alto', 'Cisco', 'Fortinet', 'Splunk'):
        hits = [e for e in entries if vendor.lower() in e['supplier'].lower()]
        print('%s: %d entries at final head' % (vendor, len(hits)))
        for e in hits:
            fx = e['first_recorded_per_cve'][CVES[0]]['Fix']
            print('   %s | %s | head %s | at first read %s | first Fix (109618) %s | version: %s' % (
                e['supplier'], e['product'], e['status_at_head'],
                base[(e['supplier'], e['product'])]['status_at_head'] if (e['supplier'], e['product']) in base_keys else 'not listed',
                fx['time'] if fx else None, e['version'][:120]))


if __name__ == '__main__':
    main()
