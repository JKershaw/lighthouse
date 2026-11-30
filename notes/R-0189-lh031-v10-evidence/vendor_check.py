#!/usr/bin/env python3
"""R-0189: independent re-check of LH031's nine vendor reads (amendment 5) from retained bodies. No network.
Run: python3 -I notes/R-0189-lh031-v10-evidence/vendor_check.py"""
import json, hashlib, re, html, difflib
from pathlib import Path
from datetime import datetime, timedelta, timezone
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / 'studies/LH031/data'
BASE = ROOT / 'notes/php-leads-2026-10-30/pages'
reads = sorted(D.glob('vendor-*'))
print('vendor reads:', len(reads))

def text_of(b):
    p = b.decode('utf-8', errors='replace')
    p = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', p, flags=re.S | re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', p))).strip()

adv_base = (BASE / 'panw-advisory.raw').read_bytes()
u42_base = (BASE / 'unit42.raw').read_bytes()
print('baseline advisory sha', hashlib.sha256(adv_base).hexdigest())
print('baseline unit42 sha', hashlib.sha256(u42_base).hexdigest())

def csaf_norm(doc):
    # map product ids to names via product tree
    names = {}
    def walk(n):
        if isinstance(n, dict):
            if isinstance(n.get('product'), dict) and 'product_id' in n['product']:
                names[n['product']['product_id']] = n.get('name')  # the branch name, e.g. the version range
            for v in n.values(): walk(v)
        elif isinstance(n, list):
            for v in n: walk(v)
    walk(doc.get('product_tree', {}))
    s = json.dumps(doc, sort_keys=True)
    # replace ids in quotes by names
    def rep(m):
        pid = m.group(1)
        return json.dumps('<' + names[pid] + '>') if pid in names else m.group(0)
    d2 = json.loads(json.dumps(doc))
    d2['document']['tracking'].pop('current_release_date', None)
    d2['document']['tracking'].pop('generator', None)
    s = json.dumps(d2, sort_keys=True)
    s = re.sub(r'"([A-Za-z0-9_-]+)"', lambda m: rep(m) if m.group(1) in names else m.group(0), s)
    return s, names

sents_adv = ['This issue will be fixed in the upcoming releases of PAN-OS', 'Until PAN-OS fix versions are available',
             'Active exploitation has been observed targeting the Palo Alto Networks management interface exposed to the internet',
             'Exploit Maturity ATTACKED']
sents_u42 = ['the PHP2Shell vulnerabilities are being actively exploited against PAN-OS management interfaces that are exposed to the internet',
             'Unit 42 has independently verified the same attacker', 'Customers who have applied the available patches are not affected',
             'approximately .02%']
prev = None
for p in reads:
    log = {r['source']: r for r in json.loads((p / 'read_log.json').read_text())}
    out = [p.name[7:]]
    bodies = {}
    for s in ('advisory', 'csaf', 'unit42'):
        b = (p / (s + '.raw')).read_bytes(); bodies[s] = b
        out.append('%s %d %s' % (s, log[s]['status'], 'hashok' if hashlib.sha256(b).hexdigest() == log[s]['sha256'] else 'HASHDIFF'))
    out.append('adv==base' if bodies['advisory'] == adv_base else 'ADV DIFFERS FROM BASE')
    at = text_of(bodies['advisory'])
    out.append('adv sentences ' + ''.join('1' if s in at else '0' for s in sents_adv))
    fixed = sorted(set(re.findall(r'>= (\d+\.\d+\.\d+(?:-h\d+)?)', at)))
    out.append('fixed %d' % len(fixed))
    doc = json.loads(bodies['csaf'])
    tr = doc['document']['tracking']
    norm, names = csaf_norm(doc)
    out.append('csaf cur %s revs %d last %s' % (tr['current_release_date'], len(tr['revision_history']), tr['revision_history'][-1]['date']))
    ut = text_of(bodies['unit42'])
    out.append('u42 sentences ' + ''.join('1' if s in ut else '0' for s in sents_u42))
    out.append('u42 has "Update Nov. 19": %s' % ('Update Nov. 19, 2026' in ut or 'Update Nov. 19 , 2026' in ut))
    print(' | '.join(out))
    fixed_ids = sorted({x for v in doc['vulnerabilities'] for x in v['product_status'].get('fixed', [])})
    known = sorted({x for v in doc['vulnerabilities'] for x in v['product_status'].get('known_affected', [])})
    both = sorted(set(fixed_ids) & set(known))
    print('   csaf fixed ids', len(fixed_ids), 'range', min(fixed_ids), max(fixed_ids), 'both fixed&known', len(both), [names.get(x) for x in both])
    print('   remediations', [r for v in doc['vulnerabilities'] for r in v.get('remediations', [])])
    print('   fixed names', sorted(names[x] for x in fixed_ids))
    print('   fixed AND known_affected', sorted(names[x] for x in both))
    if prev:
        pb, pn, pdoc, pt = prev
        print('   adv bytes same as prev:', bodies['advisory'] == pb['advisory'], '| csaf bytes same:', bodies['csaf'] == pb['csaf'],
              '| csaf normalised same:', norm == pn, '| initial release same:', tr['initial_release_date'] == pdoc['document']['tracking']['initial_release_date'],
              '| u42 bytes same:', bodies['unit42'] == pb['unit42'], '| u42 text same:', ut == pt)
        idsprev = sorted({x for v in pdoc['vulnerabilities'] for x in v['product_status'].get('fixed', [])})
        print('   fixed id sets same as prev:', fixed_ids == idsprev, '| id sample', fixed_ids[:2])
        if norm != pn:
            for l in difflib.unified_diff(pn.split(', '), norm.split(', '), lineterm='', n=0):
                print('     ', l[:200])
        if ut != pt:
            sm = difflib.SequenceMatcher(None, pt, ut, autojunk=False)
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag != 'equal':
                    print('     u42', tag, repr(pt[i1:i2][:300]), '->', repr(ut[j1:j2][:600]))
    else:
        u42b = text_of(u42_base)
        print('   first u42 text same as 30 Oct baseline text:', ut == u42b)
        print('   revisions:')
        for r in tr['revision_history']:
            print('     ', r['number'], r['date'], r['summary'][:110])
        print('   initial_release_date', tr['initial_release_date'], '(rev 1 stamped', tr['revision_history'][0]['date'] + ')')
    prev = (bodies, norm, doc, ut)

# advisory timeline vs CSAF revision dates (time-zone check)
at = text_of(adv_base)
tl = at[at.find('Timeline'):]
tl_dates = re.findall(r'(\d{4}-\d{2}-\d{2}) ', tl)
print()
print('advisory timeline dates (newest first):', tl_dates)
revs = json.loads((reads[-1] / 'csaf.raw').read_bytes())['document']['tracking']['revision_history']
print('rev | CSAF stamp | date if stamp is UTC | date if stamp is PDT (UTC-7) -> UTC | advisory timeline date')
for r, td in zip(reversed(revs), tl_dates):
    t = datetime.strptime(r['date'][:19], '%Y-%m-%dT%H:%M:%S')
    print(r['number'], r['date'], t.date(), (t + timedelta(hours=7)).isoformat(), td)
# Unit 42 time conversion: 19 Nov 2026 is after DST ended (1 Nov 2026), so PT = PST = UTC-8
print('2:02 p.m. PT on 19 Nov 2026 -> UTC', (datetime(2026, 11, 19, 14, 2) + timedelta(hours=8)).isoformat())
# bounds for Unit 42 update
for name in ('vendor-2026-11-19T1417Z', 'vendor-2026-11-23T1422Z'):
    r = {x['source']: x for x in json.loads((D / name / 'read_log.json').read_text())}['unit42']
    print(name, 'unit42 start', r['start_utc'], 'finish', r['finish_utc'])
ut = text_of((reads[-1] / 'unit42.raw').read_bytes())
i = ut.find('Nov. 19, 2026')
for m in re.finditer(r'Nov\. 19, 2026', ut):
    print('   ctx:', ut[max(0, m.start() - 120): m.end() + 450])
for q in ['On November 19, PHP released patches for 18 security vulnerabilities across all supported versions, including seven rated Critical severity',
          'The PHP maintainers noted that the critical attack paths generally require non-default configurations or uncommon setups',
          'Updated Nov. 19, 2026 at 2:02 p.m. PT to add information in the Executive Summary about the 18 new PHP vulnerabilities discovered']:
    print('quote present at last read:', q[:60], q in ut)
print('CVE named inside 19 Nov update paragraph?', bool(re.search(r'CVE-\d', ut[ut.find('Update Nov. 19, 2026'):ut.find('Update Nov. 19, 2026') + 800])) if 'Update Nov. 19, 2026' in ut else 'heading not found as one string')
