"""LH044 amendment 12 (6 December 2026): replay the counts under the counting rules it fixes, and the
named-against-drawn comparison within route and class of service it adds for reads 5 to 13.

Offline: reads only the retained data/read-*/classes.csv and summary.json files and the kept RDAP
records, through scripts/compare_reads.py's definitions and its amendment 9 egress rule. No request.

    python3 -I studies/LH044/review/amend12_replay.py > studies/LH044/review/amend12_replay-output.txt

The same script is meant to be rerun unchanged at the week-8 interim and at the record (version 1.0):
it finds every retained weekly read. Section 5 is the amendment's comparison, and it reads only reads
labelled from 2026-12-07 (read 5 on). Until such a read exists, it prints a dry run on reads 1 to 4,
which the writer and the reviewers had already seen; the dry run checks the code and shows how wide the
interval is on cells of this size, and it is not the test.

Written 6 December 2026 by Research run 2026-12-06T203000Z-anthropic-research (Claude Code, Opus 5.5).
"""
import csv
import hashlib
import importlib.util
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('compare_reads', ROOT / 'scripts' / 'compare_reads.py')
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)

WALLS = cr.WALLS
# Amendment 12 (1): the one-fifth threshold counts the three classes the brief's inconclusive rule
# names, and no others. robots_redirect, not_probed_host_cap and skipped_retry_after stay unknown for
# the service (Missing evidence), so each is out of every comparison it touches, but they are not
# counted toward the threshold.
THRESHOLD = {'unreachable', 'unread_proxy', 'robots_unreachable'}
TEST_FROM = '2026-12-07'   # amendment 12 (3): reads labelled from this date (read 5 on)
SEED = int(hashlib.sha256(b'LH044 amendment 12, fixed 6 December 2026').hexdigest(), 16)
RESAMPLES = 10000
MIN_SERVICES = 5
# Amendment 12 (3): each service's cell route is fixed by its probe URL, not by the request that decided
# its class at a read, so that a wall met at a robots.txt redirect can't move a service between cells.
# Plain-HTTP probes leave directly; the three hosts on the container's no-proxy list (pypi.org,
# registry.npmjs.org, proxy.golang.org) leave directly over HTTPS; every other HTTPS probe goes by the proxy.
NO_PROXY_IDS = {'R01', 'R03', 'R17'}


def probe_routes():
    out = {}
    for f in ('named.csv', 'drawn.csv'):
        for r in csv.DictReader(open(ROOT / 'panel' / f, newline='')):
            out[r['id']] = ('direct-http' if r['url'].startswith('http:') else
                            'direct' if r['id'] in NO_PROXY_IDS else 'egress-proxy')
    return out


def reads():
    labs = sorted(p.name[len('read-'):] for p in (ROOT / 'data').glob('read-*') if (p / 'classes.csv').exists())
    out = []
    for k, lab in enumerate(labs):
        d = ROOT / 'data' / ('read-' + lab)
        cls = {r['id']: r for r in csv.DictReader(open(d / 'classes.csv', newline=''))}
        summ = json.load(open(d / 'summary.json'))
        out.append(dict(k=k, name='baseline' if k == 0 else 'read %d' % k, label=lab, cls=cls, summ=summ))
    return out


def state(c):
    if c in WALLS:
        return 'walled'
    if c in cr.UNKNOWN:
        return 'unknown'
    if c in cr.DECLARED:
        return 'declared'
    return 'read_not_walled'


def section(t):
    print('\n## ' + t)


def main():
    R = reads()
    ids = sorted(R[0]['cls'])
    recs = cr.rdap_records()

    section('1. Unknown share per read: the threshold classes (amendment 12) and the wider unknown set')
    over = {}
    for r in R:
        n = len(r['cls'])
        t = sum(1 for v in r['cls'].values() if v['class'] in THRESHOLD)
        w = sum(1 for v in r['cls'].values() if v['class'] in cr.UNKNOWN)
        over[r['k']] = t * 5 > n
        print('  %-8s threshold classes %3d of %d (%.1f%%) -> %s; wider unknown set %3d (%.1f%%)' % (
            r['name'], t, n, 100.0 * t / n, 'OVER a fifth: out of measure 3' if over[r['k']] else 'enters measure 3',
            w, 100.0 * w / n))

    verdicts = {}
    for k in range(1, len(R)):
        verdicts[k] = cr.egress(R[k - 1]['summ'], R[k]['summ'], recs)

    def egress_ok(k, route):
        v = verdicts[k].get(route)
        return not (v and v['verdict'].startswith('CHANGED'))

    def comparable(k, i):
        """A change between R[k-1] and R[k] for service i: neither read over the threshold, and the
        route's egress unchanged or unread on either side (amendment 9)."""
        a, b = R[k - 1]['cls'][i], R[k]['cls'][i]
        if over[k - 1] or over[k]:
            return False, 'read over the threshold'
        if not (egress_ok(k, a['route']) and egress_ok(k, b['route'])):
            return False, 'route egress changed'
        return True, ''

    section('2. Closings and openings (measure 3) and their holds, under amendment 12 (2)')
    events = []
    last = len(R) - 1
    for k in range(1, len(R)):
        for i in ids:
            x, y = R[k - 1]['cls'][i]['class'], R[k]['cls'][i]['class']
            kind = 'closing' if (x == 'open' and y in WALLS) else 'opening' if (x in WALLS and y == 'open') else None
            if not kind:
                continue
            comp, why = comparable(k, i)
            if not comp:
                hold = 'not compared (%s)' % why
            elif k == last:
                hold = 'pending (next read)' if last < 13 else 'unconfirmed (final read)'
            else:
                z = R[k + 1]['cls'][i]['class']
                c2, why2 = comparable(k + 1, i)
                if state(z) in ('unknown', 'declared'):
                    hold = 'unknown (next read %s)' % z
                elif not c2:
                    hold = 'not compared at next read (%s; next class %s)' % (why2, z)
                elif kind == 'closing':
                    hold = 'holds (%s)' % z if z in WALLS else 'does not hold (%s)' % z
                else:
                    hold = 'holds (%s)' % z if z == 'open' else 'does not hold (%s)' % z
            b = R[k]['cls'][i]
            events.append(dict(k=k, id=i, kind=kind, stratum=b['stratum'], comp=comp, hold=hold))
            print('  %s vs %s: %s %s (%s, %s, %s) %s -> %s; %s; hold: %s' % (
                R[k]['name'], R[k - 1]['name'], kind, i, b['stratum'], b['class_group'], b['route'], x, y,
                'compared' if comp else 'NOT COMPARED', hold))

    section('3. Pre-set readings to date (brief, The comparison that matters), counting events')
    print('  Each held closing and each held opening counts once, in the comparison that found it; a later')
    print('  reversal is its own event. Comparisons ending at weekly reads 1 on; the first is with the baseline.')
    print('  Shown with and without the baseline comparison (amendment 12 (1), sensitivity view).')

    def reading(hc, ho):
        if hc >= 3 and hc - ho >= 3:
            return 'the panel closed'
        if ho >= 3 and ho - hc >= 3:
            return 'the panel opened'
        return 'held'

    for label, kmin in (('with the baseline comparison', 1), ('without it (weekly reads only)', 2)):
        print('  ' + label + ':')
        for scope in ('named', 'drawn', 'panel'):
            es = [e for e in events if e['k'] >= kmin and (scope == 'panel' or e['stratum'] == scope)]
            hc = [e for e in es if e['kind'] == 'closing' and e['hold'].startswith('holds')]
            ho = [e for e in es if e['kind'] == 'opening' and e['hold'].startswith('holds')]
            svc = Counter(e['id'] for e in hc + ho)
            multi = sorted(s for s, n in svc.items() if n > 1)
            print('    %-5s held closings %d [%s], held openings %d [%s]; distinct services %d; more than one held event: %s -> %s%s' % (
                scope, len(hc), ' '.join('%s@%s' % (e['id'], R[e['k']]['name']) for e in hc),
                len(ho), ' '.join('%s@%s' % (e['id'], R[e['k']]['name']) for e in ho),
                len(svc), ' '.join(multi) or 'none', reading(len(hc), len(ho)),
                '' if last >= 13 else ' (to date; the reading is made at read 13)'))

    section('4. Per service, first and last known weekly read (description only, not a reading)')
    for scope in ('named', 'drawn'):
        moved = Counter()
        ex = defaultdict(list)
        for i in ids:
            if R[0]['cls'][i]['stratum'] != scope:
                continue
            seq = [state(R[k]['cls'][i]['class']) for k in range(1, len(R))]
            seq = [s for s in seq if s in ('walled', 'read_not_walled')]
            if len(seq) < 2:
                moved['fewer than two known weekly reads'] += 1
                continue
            key = '%s -> %s' % (seq[0], seq[-1])
            moved[key] += 1
            if seq[0] != seq[-1]:
                ex[key].append(i)
        print('  %s: %s' % (scope, dict(sorted(moved.items()))))
        for key, v in sorted(ex.items()):
            print('    %s: %s' % (key, ' '.join(v)))

    section('5. Named against drawn within route and class of service (amendment 12 (3))')
    test = [r for r in R[1:] if r['label'] >= TEST_FROM]
    if test:
        use, tag = test, 'THE TEST: reads labelled from %s' % TEST_FROM
    else:
        use, tag = R[1:], 'DRY RUN ON READS 1 TO 4, ALREADY SEEN: checks the code and the interval width; NOT THE TEST'
    print('  ' + tag + ' (%s)' % ', '.join(r['name'] for r in use))
    print('  Unit: the service at a read, in the cell given by its stratum, class group and its probe URL\'s')
    print('  route (fixed per service). Known = walled or read and not walled. Share = walled')
    print('  service-reads over known service-reads in the cell. Interval: 95%% percentile, %d resamples of' % RESAMPLES)
    print('  services with replacement within each group (seeded); a group needs at least %d services with a' % MIN_SERVICES)
    print('  known service-read in the cell, else the comparison is unread.')

    pr = probe_routes()
    moved = 0
    for r in use:
        for i, v in r['cls'].items():
            if v['route'] and v['route'] != pr[i] and state(v['class']) in ('walled', 'read_not_walled'):
                moved += 1
    print('  Known service-reads whose deciding request went by another route than the probe URL\'s: %d' % moved)

    def cell(pred):
        g = defaultdict(lambda: [0, 0])
        for r in use:
            for i, v0 in r['cls'].items():
                v = dict(v0, route=pr[i])
                s = state(v['class'])
                if s not in ('walled', 'read_not_walled') or not pred(v):
                    continue
                g[i][1] += 1
                g[i][0] += s == 'walled'
        return g

    comparisons = [
        ('A (primary): proxied route, named archive class against drawn repositories',
         lambda v: v['stratum'] == 'named' and v['class_group'] == 'archive' and v['route'] == 'egress-proxy',
         lambda v: v['stratum'] == 'drawn' and v['class_group'] == 'repository' and v['route'] == 'egress-proxy'),
        ('B (R-0254 reading on new data): proxied route, all named against drawn repositories',
         lambda v: v['stratum'] == 'named' and v['route'] == 'egress-proxy',
         lambda v: v['stratum'] == 'drawn' and v['class_group'] == 'repository' and v['route'] == 'egress-proxy'),
        ('C (route within the drawn stratum): drawn repositories, proxied against plain HTTP',
         lambda v: v['stratum'] == 'drawn' and v['class_group'] == 'repository' and v['route'] == 'egress-proxy',
         lambda v: v['stratum'] == 'drawn' and v['class_group'] == 'repository' and v['route'] == 'direct-http'),
    ]
    rng = random.Random(SEED)
    for name, p1, p2 in comparisons:
        g1, g2 = cell(p1), cell(p2)
        w1, n1 = sum(v[0] for v in g1.values()), sum(v[1] for v in g1.values())
        w2, n2 = sum(v[0] for v in g2.values()), sum(v[1] for v in g2.values())
        print('  ' + name)
        print('    first group : %d services, walled %d of %d service-reads (%s)' % (
            len(g1), w1, n1, '%.1f%%' % (100.0 * w1 / n1) if n1 else 'n/a'))
        print('    second group: %d services, walled %d of %d service-reads (%s)' % (
            len(g2), w2, n2, '%.1f%%' % (100.0 * w2 / n2) if n2 else 'n/a'))
        if len(g1) < MIN_SERVICES or len(g2) < MIN_SERVICES:
            print('    -> unread: too few services')
            continue
        a, b = list(g1.values()), list(g2.values())
        diffs = []
        for _ in range(RESAMPLES):
            sa = [rng.choice(a) for _ in a]
            sb = [rng.choice(b) for _ in b]
            na, nb = sum(x[1] for x in sa), sum(x[1] for x in sb)
            if not na or not nb:
                continue
            diffs.append(sum(x[0] for x in sa) / na - sum(x[0] for x in sb) / nb)
        diffs.sort()
        lo, hi = diffs[int(0.025 * len(diffs))], diffs[int(0.975 * len(diffs)) - 1]
        d = w1 / n1 - w2 / n2
        verdict = ('first group walls more' if lo > 0 else 'second group walls more' if hi < 0
                   else 'no difference found (interval includes zero)')
        print('    difference (first minus second) %+.1f points, 95%% interval %+.1f to %+.1f -> %s' % (
            100 * d, 100 * lo, 100 * hi, verdict))
    print('  Mirrors: named mirrors went by the proxy (and one by plain HTTP), drawn Debian mirrors by plain')
    print('  HTTP, so no within-route mirror comparison exists; mirrors are described, not compared.')
    for r in use:
        nm = [v for v in r['cls'].values() if v['class_group'] == 'mirror' and v['stratum'] == 'named']
        dm = [v for v in r['cls'].values() if v['class_group'] == 'mirror-drawn']
        f = lambda vs: '%d/%d' % (sum(state(v['class']) == 'walled' for v in vs),
                                  sum(state(v['class']) in ('walled', 'read_not_walled') for v in vs))
        print('    %s: named mirrors walled/known %s; drawn Debian mirrors %s' % (r['name'], f(nm), f(dm)))


if __name__ == '__main__':
    main()
