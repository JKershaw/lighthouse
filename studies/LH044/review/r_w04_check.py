"""Independent check of LH044 record 0.1 (week-4 interim) for evidence review R-0253.

Written by the reviewer from the brief's definitions and the retained files only; it does not
import or call interim_w04.py or scripts/compare_reads.py. Offline: makes no request.

Replay from the repository root:
    python3 -I studies/LH044/review/r_w04_check.py > studies/LH044/review/r_w04_check-output.txt
"""
import collections
import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / 'data'
READS = ['2026-11-08T1920Z', '2026-11-15T1413Z', '2026-11-22T1417Z', '2026-11-29T1414Z', '2026-12-06T1413Z']
NAMES = ['baseline', 'read 1', 'read 2', 'read 3', 'read 4']

WALL = {'challenge', 'login', 'rate_limited', 'refused', 'api_closed', 'wall_at_robots'}
UNK3 = {'unreachable', 'unread_proxy', 'robots_unreachable'}          # inconclusive rule's text
UNK_MISSING = UNK3 | {'robots_redirect'}                              # Missing evidence's list
UNK_CAP = {'not_probed_host_cap'}                                     # amendment 3: unknown
DECLARED = {'robots_disallowed'}
TOKENS17 = ['GPTBot', 'ChatGPT-User', 'OAI-SearchBot', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot',
            'anthropic-ai', 'CCBot', 'Google-Extended', 'PerplexityBot', 'Perplexity-User', 'Bytespider',
            'Amazonbot', 'Applebot-Extended', 'meta-externalagent', 'cohere-ai', 'Diffbot']


def rows(p):
    with open(p, newline='') as f:
        return list(csv.DictReader(f))


def pct(a, b):
    return '%d/%d (%.1f%%)' % (a, b, 100.0 * a / b) if b else '%d/0' % a


classes = {r: {x['id']: x for x in rows(D / ('read-' + r) / 'classes.csv')} for r in READS}
ids = list(classes[READS[0]])


def unknown(c):
    return c in UNK_MISSING or c in UNK_CAP or c.startswith('not_probed')


def state(c):
    if c in WALL:
        return 'wall'
    if c == 'open':
        return 'open'
    if unknown(c):
        return 'unknown'
    if c in DECLARED:
        return 'declared'
    return 'other'


print('== Measure 2: tallies by stratum per read ==')
print('read = not unknown and not declared; walled = class in WALL')
for r, n in zip(READS, NAMES):
    C = classes[r]
    out = []
    for s in ('named', 'drawn'):
        S = [x for x in C.values() if x['stratum'] == s]
        unk = [x for x in S if unknown(x['class'])]
        dec = [x for x in S if x['class'] in DECLARED]
        read = [x for x in S if not unknown(x['class']) and x['class'] not in DECLARED]
        war = [x for x in read if x['class'] == 'wall_at_robots']
        walled = [x for x in read if x['class'] in WALL]
        out.append('%s: probe answered %d, wall at robots %d, read %d, walled %s, declared %d, unknown %d' % (
            s, len(read) - len(war), len(war), len(read), pct(len(walled), len(read)), len(dec), len(unk)))
    u3 = sum(1 for x in C.values() if x['class'] in UNK3)
    uw = sum(1 for x in C.values() if unknown(x['class']))
    rr = sum(1 for x in C.values() if x['class'] == 'robots_redirect')
    du3 = sum(1 for x in C.values() if x['stratum'] == 'drawn' and x['class'] in UNK3)
    duw = sum(1 for x in C.values() if x['stratum'] == 'drawn' and unknown(x['class']))
    readall = [x for x in C.values() if not unknown(x['class']) and x['class'] not in DECLARED]
    ou = sum(1 for x in readall if x['class'] in ('open_unconfirmed', 'js_notice'))
    print(n, '|', ' | '.join(out))
    print('   panel unknown: three classes %s; with robots_redirect (%d) %s; drawn alone three %s, wide %s;'
          ' open_unconfirmed/js_notice %d of %d read' % (pct(u3, 161), rr, pct(uw, 161), pct(du3, 60),
                                                         pct(duw, 60), ou, len(readall)))
    print('   over one fifth (>32.2 of 161)? three classes: %s; wide: %s' % (u3 > 161 / 5, uw > 161 / 5))

print()
print('== By class of service, walled/read ==')
groups = sorted({(x['stratum'], x['class_group']) for x in classes[READS[0]].values()})
for g in groups:
    cells = []
    for r in READS:
        S = [x for x in classes[r].values() if (x['stratum'], x['class_group']) == g]
        read = [x for x in S if not unknown(x['class']) and x['class'] not in DECLARED]
        cells.append('%d/%d' % (sum(x['class'] in WALL for x in read), len(read)))
    print(g, ' '.join(cells))

print()
print('== By stratum and route: walled/read of services on route ==')
for s in ('named', 'drawn'):
    for rt in ('egress-proxy', 'direct-http', 'direct'):
        cells = []
        for r in READS:
            S = [x for x in classes[r].values() if x['stratum'] == s and x['route'] == rt]
            read = [x for x in S if not unknown(x['class']) and x['class'] not in DECLARED]
            cells.append('%d/%d of %d' % (sum(x['class'] in WALL for x in read), len(read), len(S)))
        print(s, rt, ' '.join(cells))
print('routes seen:', sorted({x['route'] for r in READS for x in classes[r].values()}))

print()
print('== Class sequences of every service ever walled ==')
ever = [i for i in ids if any(classes[r][i]['class'] in WALL for r in READS)]
for i in ever:
    print(i, classes[READS[0]][i]['stratum'], classes[READS[0]][i]['host'], ' > '.join(classes[r][i]['class'] for r in READS))
for s in ('named', 'drawn'):
    allw = [i for i in ever if classes[READS[0]][i]['stratum'] == s and all(classes[r][i]['class'] in WALL for r in READS[1:])]
    base = [i for i in allw if classes[READS[0]][i]['class'] in WALL]
    print('%s walled at every weekly read: %d %s; also at baseline: %d %s' % (s, len(allw), allw, len(base), base))

print()
print('== Egress: registrant sets per route per read (amendment 9) ==')


def rdap_recs():
    recs = []
    files = sorted(D.glob('read-*/rdap/*.json')) + sorted(D.glob('prebrief-*/p*.body'))
    for f in files:
        try:
            d = json.loads(f.read_text())
        except Exception:
            continue
        if 'startAddress' not in d:
            continue
        reg = None
        for e in d.get('entities', []):
            if 'registrant' in (e.get('roles') or []):
                for v in e.get('vcardArray', [None, []])[1]:
                    if v[0] == 'fn':
                        reg = v[3]
        recs.append((d['startAddress'], d['endAddress'], d.get('handle'), reg, f.relative_to(ROOT)))
    return recs


def ipn(a):
    p = [int(x) for x in a.split('.')]
    return ((p[0] * 256 + p[1]) * 256 + p[2]) * 256 + p[3]


recs = rdap_recs()
for rec in recs:
    print('  kept RDAP:', rec)


def registrant(a):
    best = None
    for s, e, h, reg, f in recs:
        if ':' in s:
            continue
        if ipn(s) <= ipn(a) <= ipn(e) and (best is None or ipn(e) - ipn(s) < best[0]):
            best = (ipn(e) - ipn(s), reg, h)
    return best[1:] if best else (None, None)


eg = {}
for r, n in zip(READS, NAMES):
    E = rows(D / ('read-' + r) / 'echoes.csv')
    by = collections.defaultdict(set)
    svc = collections.defaultdict(set)
    for x in E:
        by[x['route']].add(x['address'])
        svc[x['route']].add(x['service'])
    eg[r] = {rt: {registrant(a)[0] for a in v} for rt, v in by.items()}
    print(n, {rt: (sorted(v), sorted({registrant(a) for a in v}), sorted(svc[rt]),
                   sum(1 for x in E if x['route'] == rt)) for rt, v in by.items()})


def egress_changed(ra, rb, rt):
    a, b = eg[ra].get(rt), eg[rb].get(rt)
    if not a or not b:
        return None  # unread, not a change
    return a != b


for i in range(1, 5):
    print('  %s vs %s:' % (NAMES[i], NAMES[i - 1]),
          {rt: egress_changed(READS[i - 1], READS[i], rt) for rt in ('egress-proxy', 'direct-http', 'direct')})

print()
print('== Measure 3: closings and openings (closing: open -> wall; opening: wall -> open) ==')
changes = []
for k in range(1, 5):
    a, b = READS[k - 1], READS[k]
    for i in ids:
        ca, cb = classes[a][i]['class'], classes[b][i]['class']
        sa, sb = state(ca), state(cb)
        kind = 'closing' if (sa, sb) == ('open', 'wall') else 'opening' if (sa, sb) == ('wall', 'open') else None
        if not kind:
            continue
        rt_a, rt_b = classes[a][i]['route'], classes[b][i]['route']
        ch = egress_changed(a, b, rt_b) if rt_a == rt_b else 'route differs'
        compared = ch is not True and ch != 'route differs'
        hold = 'pending (read 5)'
        if k < 4:
            c = READS[k + 1]
            cc = classes[c][i]['class']
            ch2 = egress_changed(b, c, classes[c][i]['route'])
            if ch2 is True:
                hold = 'not compared (egress changed; next class %s)' % cc
            elif unknown(cc):
                hold = 'unknown (%s)' % cc
            elif kind == 'closing':
                hold = ('held' if cc in WALL else 'did not hold') + ' (%s)' % cc
            else:
                hold = ('held' if cc == 'open' else 'did not hold') + ' (%s; not walled: %s)' % (cc, cc not in WALL)
        changes.append((k, i, classes[b][i]['stratum'], kind, compared, hold))
        print('%s>%s %s %s %s %s>%s route %s egress changed %s compared %s; next: %s; later: %s' % (
            NAMES[k - 1], NAMES[k], i, classes[b][i]['host'], kind, ca, cb, rt_b, ch, compared, hold,
            ' > '.join(classes[r][i]['class'] for r in READS[k + 1:])))
print('-- also: open -> unknown, unknown -> wall etc. (not changes), for transparency:')
for k in range(1, 5):
    a, b = READS[k - 1], READS[k]
    for i in ids:
        sa, sb = state(classes[a][i]['class']), state(classes[b][i]['class'])
        if {sa, sb} & {'unknown'} and {sa, sb} & {'open', 'wall'}:
            print('  %s>%s %s %s>%s' % (NAMES[k - 1], NAMES[k], i, classes[a][i]['class'], classes[b][i]['class']))

print('-- running counts (compared changes only)')
for s in ('named', 'drawn', None):
    sel = [c for c in changes if c[4] and (s is None or c[2] == s)]
    for kind in ('closing', 'opening'):
        K = [c for c in sel if c[3] == kind]
        cnt = collections.Counter(c[5].split(' (')[0] for c in K)
        print(s or 'panel', kind, len(K), dict(cnt))
print('-- set aside (not compared):', [c[:4] for c in changes if not c[4]])

print()
print('== Read 1 under the wider unknown reading ==')
print('If the baseline (36/161 unknown in the wide set) is kept out of measure 3, read 1 vs baseline is'
      ' set aside: closings', [c[1] for c in changes if c[0] == 1 and c[3] == 'closing'],
      'openings', [c[1] for c in changes if c[0] == 1 and c[3] == 'opening'], 'leave the counts.')

print()
print('== Measure 4 ==')
prev = None
for r, n in zip(READS, NAMES):
    R = {x['id']: x for x in rows(D / ('read-' + r) / 'robots.csv')}
    files = set()
    star_root_no = sum(1 for x in R.values() if x['star_root_allowed'] == 'False')
    ai = [x for x in R.values() if x['star_root_allowed'] == 'True' and any(x[t] == 'False' for t in TOKENS17)]
    g = sum(1 for x in ai if x['GPTBot'] == 'False')
    cb = sum(1 for x in ai if x['ClaudeBot'] == 'False')
    am = sum(1 for x in ai if x['Amazonbot'] == 'False')
    C = classes[r]
    wd = [x for x in C.values() if x['class'] == 'robots_disallowed']
    wdn = sum(1 for x in wd if x['stratum'] == 'named')
    by = collections.Counter(R[x['id']].get('obeyed_decided_by', '') for x in wd if x['id'] in R)
    ut = rows(D / ('read-' + r) / 'usage_token.csv') if (D / ('read-' + r) / 'usage_token.csv').exists() else []
    utn = [x['id'] for x in ut if x['usage_token_named'] == 'True']
    utm = [x['id'] for x in ut if x['usage_token_mentioned'] == 'True']
    print('%s: parsed rows %d; star disallows / %d; allow * at / but disallow an AI token %d (GPTBot %d,'
          ' ClaudeBot %d, Amazonbot %d) %s; withheld %d (named %d, drawn %d) decided by %s; usage token named %s'
          ' mentioned %s of %d' % (n, len(R), star_root_no, len(ai), g, cb, am, sorted(x['id'] for x in ai),
                                    len(wd), wdn, len(wd) - wdn, dict(by), utn, utm, len(ut)))
    if prev:
        both = set(R) & set(prev)
        diff = [(i, [c for c in R[i] if c not in ('id', 'host') and c in prev[i] and R[i][c] != prev[i][c]])
                for i in sorted(both)]
        diff = [d for d in diff if d[1]]
        newfiles = sorted(set(R) - set(prev))
        gone = sorted(set(prev) - set(R))
        print('   parsed at both %d; changed %s; new %s; no longer parsed %s' % (len(both), diff, newfiles, gone))
    prev = R

print()
print('== Measure 8 and stratum routes from readlog ==')
for r, n in zip(READS, NAMES):
    L = rows(D / ('read-' + r) / 'readlog.csv')
    S = json.loads((D / ('read-' + r) / 'summary.json').read_text())
    kinds = collections.Counter('hop' if x['kind'].startswith('robots-redirect') else x['kind'] for x in L)
    hosts = collections.Counter(x['url'].split('/')[2] for x in L)
    routes = collections.Counter(x['route'] for x in L)
    st = collections.Counter((classes[r][x['service']]['stratum'], x['route']) for x in L)
    dn = sum(v for (s, _), v in st.items() if s == 'drawn')
    nn = sum(v for (s, _), v in st.items() if s == 'named')
    print('%s: requests %d (summary %d); robots/hops/probes %d/%d/%d; max to one host %d (summary %s); bytes kept'
          ' %s; routes %s; drawn plain HTTP %d of %d; named proxied %d of %d' % (
              n, len(L), S['requests'], kinds['robots'], kinds['hop'], kinds['probe'], max(hosts.values()),
              S['max_requests_to_one_host'], S['bytes_retained'], dict(routes), st[('drawn', 'direct-http')], dn,
              st[('named', 'egress-proxy')], nn))
tot = sum(json.loads((D / ('read-' + r) / 'summary.json').read_text())['requests'] for r in READS)
byt = sum(json.loads((D / ('read-' + r) / 'summary.json').read_text())['bytes_retained'] for r in READS)
print('total requests %d, bytes %d (%.1f MB)' % (tot, byt, byt / 1e6))

print()
print('== Measure 6: HTTP Archive overlap ==')
H = {}
for lab in ('2026-11-08T1920Z', '2026-12-06T1430Z'):
    p = D / ('httparchive-' + lab) / '0002.b'
    data = json.loads(p.read_text())
    H[lab] = {(x['date'], x['technology']): x['adoption'] for x in data}
    months = sorted({k[0] for k in H[lab]})
    print(lab, 'bytes', p.stat().st_size, 'months', len(months), months[0], months[-1], 'techs',
          len({k[1] for k in H[lab]}))
a, b = H['2026-11-08T1920Z'], H['2026-12-06T1430Z']
common = set(a) & set(b)
diff = [k for k in common if a[k] != b[k]]
print('common keys', len(common), 'differing', len(diff), diff[:5], 'only in baseline', sorted(set(a) - set(b))[:5],
      'only in week 4 months', sorted({k[0] for k in set(b) - set(a)}))
for t in sorted({k[1] for k in b}):
    print('  %s mobile: 2024-01 %s, 2026-09 %s, 2026-10 %s' % (
        t, b.get(('2024-01-01', t), {}).get('mobile'), b.get(('2026-09-01', t), {}).get('mobile'),
        b.get(('2026-10-01', t), {}).get('mobile')))

print()
print('== Walled at read 4: prior marks in panel/named.csv ==')
named = {x['id']: x for x in rows(ROOT / 'panel' / 'named.csv')}
w4 = [i for i in ids if classes[READS[4]][i]['class'] in WALL]
for i in w4:
    x = classes[READS[4]][i]
    print(i, x['stratum'], x['host'], x['class'], x['status'], x['detail'][:90], 'prior=%r' % named.get(i, {}).get('prior'))
