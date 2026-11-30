#!/usr/bin/env python3
"""R-0186: independent reproduction of LH032 version 1.0 figures.

Written by the evidence reviewer, 30 November 2026. Reads only retained files
under studies/LH032/. No network. Does not import final_tables.py.
Intervals are recomputed from each entry's full status_changes history (not
from the analyser's first_recorded_per_cve field), then compared with it.

    python3 -I notes/R-0186-lh032-v10-evidence/check.py > notes/R-0186-lh032-v10-evidence/check.out
"""
import gzip, json, re, statistics, sys
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S = ROOT / 'studies' / 'LH032'
D = S / 'data'
REL = datetime(2026, 10, 21, 13, 30, tzinfo=timezone.utc)
CVES = ['CVE-2026-109618', 'CVE-2026-109619']


def load(p):
    b = p.read_bytes()
    if p.suffix == '.gz':
        b = gzip.decompress(b)
    return json.loads(b)


def h(t):
    return (datetime.fromisoformat(t).astimezone(timezone.utc) - REL).total_seconds() / 3600


def key(e):
    return (e['supplier'], e['product'])


def stats(v, label):
    v = sorted(v)
    if not v:
        print(f'  {label}: n=0'); return
    qi = statistics.quantiles(v, n=4, method='inclusive') if len(v) > 1 else [v[0]] * 3
    qe = statistics.quantiles(v, n=4, method='exclusive') if len(v) > 1 else [v[0]] * 3
    print(f'  {label}: n={len(v)} min={v[0]:.1f} q1={qi[0]:.1f} med={qi[1]:.1f} q3={qi[2]:.1f} max={v[-1]:.1f} '
          f'| exclusive q1={qe[0]:.1f} q3={qe[2]:.1f} | <0={sum(x<0 for x in v)} '
          f'd7={sum(x<=168 for x in v)} d14={sum(x<=336 for x in v)} d30={sum(x<=720 for x in v)} >d30={sum(x>720 for x in v)}')


reads = sorted(p for p in D.iterdir() if p.is_dir() and p.name.startswith('read-'))
print('# 1. Status at head per read, from entries files (recounted) vs summary')
allreads = []
for r in reads:
    for sub in [r, r / 'head-audit']:
        ef = next((sub / n for n in ['entries.json.gz', 'entries.json'] if (sub / n).exists()), None)
        sf = next((sub / n for n in ['summary.json.gz', 'summary.json'] if (sub / n).exists()), None)
        if not ef:
            continue
        ents = load(ef); summ = load(sf) if sf else {}
        allreads.append((sub.relative_to(D), summ.get('analysis_version', '0.1?'), ents))
        for i, c in enumerate(CVES):
            cnt = Counter(e['status_at_head'][i] for e in ents)
            sk = 'status_at_head_cve_' + c.split('-')[-1]
            ok = (dict(cnt) == summ.get(sk)) if sk in summ else 'no summary key'
            print(f'{str(sub.relative_to(D)):45s} v{summ.get("analysis_version","?")} head={str(summ.get("clone_head",""))[:7]} n={len(ents)} {c[-6:]} {dict(sorted(cnt.items()))} matches_summary={ok}')
        print(f'   ever_changing (summary)={summ.get("entries_ever_changing_status")} recount={sum(len(e["status_changes"])>1 for e in ents)} links_url={summ.get("entries_linking_a_url")} adv_typed={summ.get("entries_with_advisory_typed_url")}')

final = load(D / 'read-2026-11-30T1417Z' / 'entries.json.gz')
src = load(D / 'read-2026-11-30T1417Z' / 'source_entries.json.gz')
print('\n# 2. Intervals, recomputed from status_changes (final read, 976 entries)')
first = {}  # (key, cve, label) -> (time, commit, at_first_listing)
mism = 0
for e in final:
    for i, c in enumerate(CVES):
        for lab in ['Fix', 'Not vuln']:
            sc = next((x for x in e['status_changes'] if x['status'][i] == lab), None)
            if sc:
                first[(key(e), c, lab)] = (sc['time'], sc['commit'], sc['commit'] == e['first_listed_commit'])
            # compare with analyser field
            af = e['first_recorded_per_cve'][c][lab]
            mine = sc['commit'] if sc else None
            theirs = (af or {}).get('commit') if isinstance(af, dict) else af
            if (mine is None) != (theirs is None) or (mine and theirs and not str(mine).startswith(str(theirs)[:7]) and not str(theirs).startswith(str(mine)[:7])):
                mism += 1
print('mismatches with analyser first_recorded_per_cve:', mism)
for c in CVES:
    print(c)
    for lab in ['Fix', 'Not vuln']:
        rows = [(k, v) for k, v in first.items() if k[1] == c and k[2] == lab]
        stats([h(v[0]) for k, v in rows], f'{lab} all')
        stats([h(v[0]) for k, v in rows if not v[2]], f'{lab} by change')
        stats([h(v[0]) for k, v in rows if v[2]], f'{lab} at first listing')
    # combined earlier of Fix / Not vuln
    comb = {}
    for (k, cc, lab), v in first.items():
        if cc != c: continue
        if k not in comb or h(v[0]) < h(comb[k][0]):
            comb[k] = v
    stats([h(v[0]) for v in comb.values()], 'Fix-or-Not-vuln earliest')
    cc = Counter(v[1][:7] for v in comb.values())
    print('  distinct commits:', len(cc), 'top:', cc.most_common(3))
    nv_commits = Counter(v[1][:7] for (k, c2, lab), v in first.items() if c2 == c and lab == 'Not vuln')
    print('  Not vuln top commits:', nv_commits.most_common(3))
    fixc = [(k, v) for (k, c2, lab), v in first.items() if c2 == c and lab == 'Fix']
    last = max(fixc, key=lambda kv: h(kv[1][0]))
    print('  last Fix record:', last[1][0], last[1][1][:12], f'{h(last[1][0])/24:.2f} days', 'count at that commit:', sum(v[1] == last[1][1] for k, v in fixc))
    earliest = min(fixc, key=lambda kv: h(kv[1][0]))
    print('  earliest Fix record:', earliest[0], earliest[1][0], f'{h(earliest[1][0]):.2f} h')
# analyser combined field
anyf = [e['hours_from_php_release_to_that_commit'] for e in final if e['hours_from_php_release_to_that_commit'] is not None]
print('analyser combined field: n=', len(anyf), 'median=', round(statistics.median(anyf), 1))
fx = [e for e in final if any(x['status'][0] == 'Fix' for x in e['status_changes'])]
print('ever Fix (109618):', len(fx), 'Fix at head:', sum(e['status_at_head'][0] == 'Fix' for e in final))
for e in fx:
    if e['status_at_head'][0] != 'Fix':
        print('  lost Fix:', key(e), [(x['time'], x['status']) for x in e['status_changes']])
# time of 0ae7abb
for e in final:
    for x in e['status_changes']:
        if x['commit'].startswith('0ae7abb'):
            print('0ae7abb time:', x['time'], datetime.fromisoformat(x['time']).astimezone(timezone.utc)); break
    else: continue
    break
nv0 = [k for (k, c, lab), v in first.items() if c == CVES[0] and lab == 'Not vuln' and v[1].startswith('0ae7abb')]
print('Not vuln (109618) first recorded at 0ae7abb:', len(nv0), Counter(k[0] for k in nv0).most_common(5))

print('\n# 3. First read Investigation -> final (baseline audit, instrument 0.2)')
base = load(D / 'read-2026-10-23-baseline-audit' / 'entries.json.gz')
fk = {key(e): e for e in final}
for i, c in enumerate(CVES):
    inv = [e for e in base if e['status_at_head'][i] == 'Investigation']
    out = Counter(fk[key(e)]['status_at_head'][i] if key(e) in fk else 'ABSENT' for e in inv)
    print(c, len(inv), dict(out))

print('\n# 4. Identities absent at the final head (all reads compared)')
seen = {}
for name, ver, ents in allreads:
    for e in ents:
        seen.setdefault(key(e), (str(name), e['status_at_head']))
        seen[key(e)] = (str(name), e['status_at_head'])  # last seen
gone = {k: v for k, v in seen.items() if k not in fk}
for k, v in sorted(gone.items()):
    print('  ', k, 'last seen', v)
print('lost a resolved status among survivors (109618):')
for e in final:
    ss = [x['status'][0] for x in e['status_changes']]
    if any(s in ('Fix', 'Not vuln') for s in ss) and e['status_at_head'][0] not in ('Fix', 'Not vuln'):
        print('  ', key(e), [(x['time'], x['status'][0]) for x in e['status_changes']])

print('\n# 5. Links at final head')
print('links_vendor True:', sum(bool(e['links_vendor']) for e in final))
print('http(s) in links:', sum(bool(re.search(r'https?://', e['links'] or '')) for e in final))
adv = [x for x in src if x['advisory_urls']]
print('advisory-typed:', len(adv), dict(Counter(x['status'][0] for x in adv)))
bsrc = load(D / 'read-2026-10-23-baseline-audit' / 'source_entries.json.gz')
print('advisory-typed at first read:', sum(bool(x['advisory_urls']) for x in bsrc), 'of', len(bsrc))

print('\n# 6. Advisory checks')
checks = sorted(D.glob('read-*/advisory-check/read_log.json')) + [S / 'review' / 'advisory-check-2026-10-23' / 'read_log.json']
n403 = 0
for p in checks:
    log = json.load(open(p))
    sel = json.load(open(p.parent / 'selection.json'))
    sts = [x.get('status') for x in log]
    n403 += any(x.get('status') == 403 for x in log)
    print(f'  {p.parent.parent.name}: selected={len(sel)} requests={len(log)} statuses={sts} suppliers={[x.get("supplier") for x in sel] if isinstance(sel, list) else "?"}')
print('checks:', len(checks), 'checks with a 403:', n403)

print('\n# 7. CVE-2026-115560 in retained list copies')
hits = defaultdict(list)
for p in D.rglob('*.md'):
    t = p.read_text(errors='replace')
    if '115560' in t:
        hits[p.parent.relative_to(D)].append(p.name)
for k, v in sorted(hits.items()):
    print('  ', k, v)
tables = [p for p in D.rglob('software_list*.md')]
print('software_list tables mentioning 115560:', sum('115560' in p.read_text(errors='replace') for p in tables), 'of', len(tables))
rr = D / 'read-2026-11-02T1526Z' / 'head-list-unanalysed' / 'root-README.md'
t = rr.read_text()
for pat in ['does not track CVE-2026-115560 separately', 'session.upload_progress.enabled=0', 'until the next regular PHP bugfix release']:
    print(f'  root README contains {pat!r}:', pat in t)

print('\n# 8. SOCRadar vendors at the final head and first read')
bk = {key(e): e for e in base}
for e in final:
    if re.search(r'Palo Alto|Expressway|Fortinet|Splunk', e['supplier'] + ' ' + e['product'], re.I):
        fr = next((x for x in e['status_changes'] if x['status'][0] == 'Fix'), None)
        print('  ', key(e), e['status_at_head'], 'ver=', e['version'][:30], '| first Fix:', fr and datetime.fromisoformat(fr['time']).astimezone(timezone.utc).isoformat(), '| at first read:', bk.get(key(e), {}).get('status_at_head'))
print('Splunk entries:', sum('splunk' in (e['supplier'] + e['product']).lower() for e in final))
