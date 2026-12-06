"""LH044 week-4 interim (record version 0.1): measures 2 to 4, 6 and 8 over the baseline and weekly reads 1 to 4.

Offline. Reads only retained files under studies/LH044/data/ (classes.csv, robots.csv, usage_token.csv,
readlog.csv, summary.json and rdap/ of each read; the two HTTP Archive context reads; the Wayback run
summaries) and reuses scripts/compare_reads.py's definitions and amendment 9 egress rule. Makes no request.

    python3 -I studies/LH044/review/interim_w04.py > studies/LH044/review/interim_w04-output.txt

Written 6 December 2026 for row LH044-checkpoint-w04 by a research subagent (Claude Code, Opus 5.5).

Definitions are the brief's (Measures 2 and 3; Missing evidence) as compare_reads.py implements them:
read = probe answered (any class not unknown or declared) or wall_at_robots; walled = one of the six
wall classes; unknown = unreachable, unread_proxy, robots_unreachable, robots_redirect,
not_probed_host_cap, skipped_retry_after; declared = robots_disallowed.
A closing is `open` at one read and walled at the next; an opening the reverse. It is compared only if
the service's route had an unchanged (or unread) egress between the two reads (amendment 9).
A closing holds if the service is walled at the next read; an opening holds if it is `open` at the next
read. A hold is itself compared only if the route's egress is unchanged between those two reads;
an unknown class at the next read leaves the hold unknown; a change at the last read is pending.
Classes are those in the retained classes.csv files as they now stand: baseline classifier 0.2, read 1
classifier 0.3 (amendment 7's 0.4 replay is noted separately), reads 2 to 4 classifier 0.4, read 2
re-derived under amendment 10.
"""
import csv
import importlib.util
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
D = ROOT / 'data'
spec = importlib.util.spec_from_file_location('compare_reads', ROOT / 'scripts' / 'compare_reads.py')
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)

READS = [('baseline', '2026-11-08T1920Z'), ('read 1', '2026-11-15T1413Z'), ('read 2', '2026-11-22T1417Z'),
         ('read 3', '2026-11-29T1414Z'), ('read 4', '2026-12-06T1413Z')]
WALLS, AI = cr.WALLS, cr.AI


def load_all():
    out = []
    for name, lab in READS:
        cls, rob, usage, log, summ = cr.load(lab)
        out.append(dict(name=name, label=lab, cls=cls, rob=rob, usage=usage, log=log, summ=summ))
    return out


def pct(a, b):
    return '%d/%d = %.1f%%' % (a, b, 100.0 * a / b) if b else '%d/0' % a


def section(t):
    print()
    print('== ' + t + ' ==')


def main():
    R = load_all()
    ids = sorted(R[0]['cls'])
    recs = cr.rdap_records()

    section('Measure 2: tally by stratum at each read')
    keys = ['services', 'probe_answered', 'wall_at_robots', 'state_read', 'walled', 'open',
            'open_unconfirmed_or_js', 'robots_disallowed', 'unknown']
    for r in R:
        t = cr.tally(r['cls'])
        print('%s (%s), classifier %s' % (r['name'], r['label'], r['summ'].get('classifier')))
        for s in ('named', 'drawn'):
            print('  %s: %s' % (s, ', '.join('%s %d' % (k, t[s][k]) for k in keys)))
            unk = sorted(k for k in t[s] if k.startswith('unknown:'))
            print('     unknown by class: ' + ', '.join('%s %d' % (k[8:], t[s][k]) for k in unk))
            print('     unknown share %s; walled of read %s' % (pct(t[s]['unknown'], t[s]['services']),
                                                             pct(t[s]['walled'], t[s]['state_read'])))
        u = t['named']['unknown'] + t['drawn']['unknown']
        print('  panel unknown share %s (inconclusive above a fifth)' % pct(u, 161))
        ou = t['named']['open_unconfirmed_or_js'] + t['drawn']['open_unconfirmed_or_js']
        rd = t['named']['state_read'] + t['drawn']['state_read']
        print('  open_unconfirmed or js_notice among read: %s' % pct(ou, rd))

    section('Measure 2: walled/read by class of service at each read')
    groups = sorted({(v['stratum'], v['class_group']) for v in R[0]['cls'].values()})
    print('  %-22s ' % 'stratum class' + '  '.join('%-9s' % r['name'] for r in R))
    for s, g in groups:
        cells = []
        for r in R:
            c = cr.by_class_group(r['cls'])
            cells.append('%d/%d' % (c[(s, g, 'wall')], c[(s, g, 'read')]))
        print('  %-22s ' % (s + ' ' + g) + '  '.join('%-9s' % x for x in cells))

    section('Measure 2: walled/read by stratum and route of the service (classes.csv route column)')
    combos = sorted({(v['stratum'], r['cls'][i]['route']) for r in R for i, v in r['cls'].items()})
    for s, rt in combos:
        cells = []
        for r in R:
            rows = [v for v in r['cls'].values() if v['stratum'] == s and v['route'] == rt]
            rd = sum(1 for v in rows if cr.state(v['class']) in ('read', 'wall'))
            w = sum(1 for v in rows if v['class'] in WALLS)
            cells.append('%d/%d of %d' % (w, rd, len(rows)))
        print('  %-24s ' % (s + ' ' + rt) + '  '.join('%-12s' % x for x in cells))

    section('Walls at each read (ids)')
    for r in R:
        for s in ('named', 'drawn'):
            w = [i for i in ids if r['cls'][i]['stratum'] == s and r['cls'][i]['class'] in WALLS]
            print('  %s %s (%d): %s' % (r['name'], s, len(w), ' '.join(w)))

    section('Egress by route between consecutive reads (amendment 9, kept RDAP records)')
    verdicts = []
    for k in range(1, len(R)):
        e = cr.egress(R[k - 1]['summ'], R[k]['summ'], recs)
        verdicts.append(e)
        for rt, v in sorted(e.items()):
            print('  %s vs %s, %s: earlier %s; later %s -> %s' % (R[k]['name'], R[k - 1]['name'], rt,
                                                               v['earlier'], v['later'], v['verdict']))
        for rt in ('egress-proxy', 'direct', 'direct-http'):
            if rt not in e:
                print('  %s vs %s, %s: no echo at either read -> unread (not a change)' % (
                    R[k]['name'], R[k - 1]['name'], rt))

    def compared(k, route):
        """Is a change between R[k-1] and R[k] on this route compared under amendment 9?"""
        v = verdicts[k - 1].get(route)
        return not (v and v['verdict'].startswith('CHANGED'))

    section('Measure 3: closings and openings between consecutive reads, and whether each held')
    changes = []
    for k in range(1, len(R)):
        a, b = R[k - 1]['cls'], R[k]['cls']
        for i in ids:
            x, y = a[i]['class'], b[i]['class']
            kind = 'closing' if (x == 'open' and y in WALLS) else 'opening' if (x in WALLS and y == 'open') else None
            if not kind:
                continue
            route_a, route_b = a[i]['route'], b[i]['route']
            comp = compared(k, route_b) and compared(k, route_a)
            if k + 1 < len(R):
                z = R[k + 1]['cls'][i]['class']
                if cr.state(z) == 'unknown':
                    hold = 'unknown (next read %s)' % z
                elif not compared(k + 1, R[k + 1]['cls'][i]['route']):
                    hold = 'not compared (route egress changed at next read; next class %s)' % z
                elif kind == 'closing':
                    hold = 'holds (%s)' % z if z in WALLS else 'does not hold (%s)' % z
                else:
                    hold = 'holds (%s)' % z if z == 'open' else 'does not hold (%s)' % z
            else:
                hold = 'pending (read 5)'
            changes.append(dict(k=k, id=i, kind=kind, stratum=b[i]['stratum'], host=b[i]['host'],
                                route=route_b, x=x, y=y, ys=b[i]['status'], comp=comp, hold=hold,
                                group=b[i]['class_group']))
            print('  %s vs %s: %s %s %s %s (%s, %s) %s -> %s [status %s]; %s; %s' % (
                R[k]['name'], R[k - 1]['name'], kind, i, b[i]['host'], b[i]['stratum'], b[i]['class_group'],
                route_b, x, y, b[i]['status'], 'COMPARED' if comp else 'NOT COMPARED (route egress changed)',
                'hold: ' + hold))

    section('Measure 3: running counts so far (compared changes only; observation, no reading made)')
    for scope in ('named', 'drawn', 'panel'):
        cs = [c for c in changes if c['comp'] and (scope == 'panel' or c['stratum'] == scope)]
        for kind in ('closing', 'opening'):
            ks = [c for c in cs if c['kind'] == kind]
            h = Counter(c['hold'].split(' (')[0] for c in ks)
            print('  %s %ss: %d compared; %s  [%s]' % (scope, kind, len(ks), dict(sorted(h.items())),
                                                     ' '.join('%s@%s' % (c['id'], R[c['k']]['name']) for c in ks)))
    nc = [c for c in changes if not c['comp']]
    print('  not compared (route egress changed): %s' % ' '.join('%s %s@%s' % (c['kind'], c['id'], R[c['k']]['name']) for c in nc))

    section('Class sequences, baseline to read 4, for every service walled at any read')
    for i in ids:
        seq = [r['cls'][i]['class'] for r in R]
        if any(c in WALLS for c in seq):
            v = R[-1]['cls'][i]
            print('  %s %s %s %s: %s' % (i, v['stratum'], v['route'], v['host'], ' | '.join(seq)))

    section('Read 1 under amendment 7 (classifier 0.4 replay, review/amend7_replay-output.txt)')
    print('  P17 and P38 refused -> wall_at_robots; walled and read counts unchanged; drawn probes answered 26 '
          '(28 as read), walls at robots.txt 5 (3 as read). Not recomputed here; see the kept replay output.')

    section('Measure 4: robots.txt declarations at each read')
    for r in R:
        rob, cls, summ = r['rob'], r['cls'], r['summ']
        q = cr.robots_counts(rob)
        html = summ.get('robots_parsed_html', [])
        withheld = [i for i, v in rob.items() if v.get('obeyed_probe_allowed') == 'False']
        by = Counter()
        for i in withheld:
            d = rob[i].get('obeyed_decided_by', '')
            by[(cls[i]['stratum'], 'ClaudeBot' if 'ClaudeBot' in d else d or '?')] += 1
        disallowed_cls = Counter(cls[i]['stratum'] for i in ids if cls[i]['class'] == 'robots_disallowed')
        tok = Counter()
        for v in rob.values():
            if v['star_root_allowed'] == 'True':
                for t in AI:
                    if v[t] == 'False':
                        tok[t] += 1
        print('  %s: parsed rows %d (by stratum %s); robots_parsed_html %s; star root disallowed %d; '
              'probe disallowed to Lighthouse-research or * %d; withheld under amendment 5 %d %s; '
              'robots_disallowed class by stratum %s; * allows / but an AI token disallowed %d; tokens %s' % (
                  r['name'], len(rob), dict(Counter(cls[i]['stratum'] for i in rob)), html or '(not recorded)',
                  q['star_root_disallowed'], q['probe_disallowed_lighthouse_or_star'], len(withheld),
                  dict(sorted(by.items())), dict(disallowed_cls), q['star_allows_root_but_ai_token_disallowed'],
                  dict(sorted(tok.items(), key=lambda kv: (-kv[1], kv[0])))))
        aiids = sorted(i for i, v in rob.items() if v['star_root_allowed'] == 'True' and any(v[t] == 'False' for t in AI))
        print('     files allowing * at / but disallowing an AI token: %s' % ' '.join(aiids))
        if r['usage']:
            u = r['usage']
            nm = sorted(i for i, v in u.items() if v['usage_token_named'] == 'True')
            mt = sorted(i for i, v in u.items() if v['usage_token_mentioned'] == 'True')
            print('     __usage_ai-training: %d rows; named in a group %s; mentioned anywhere %s' % (len(u), nm, mt))
            for i in nm:
                print('       %s rules=%s root_allowed=%s agents=%s' % (i, u[i]['usage_token_rules'][:60],
                                                                     u[i]['usage_token_root_allowed'],
                                                                     u[i]['usage_token_group_agents'][:80]))
    cols = ['lighthouse_probe_allowed', 'star_root_allowed', 'star_probe_allowed'] + AI
    for k in range(1, len(R)):
        a, b = R[k - 1]['rob'], R[k]['rob']
        both = sorted(set(a) & set(b))
        ch = []
        for i in both:
            d = ['%s %s->%s' % (c, a[i][c], b[i][c]) for c in cols if a[i][c] != b[i][c]]
            if 'obeyed_probe_allowed' in a[i] and a[i].get('obeyed_probe_allowed') != b[i].get('obeyed_probe_allowed'):
                d.append('obeyed_probe_allowed %s->%s' % (a[i]['obeyed_probe_allowed'], b[i]['obeyed_probe_allowed']))
            if d:
                ch.append('%s: %s' % (i, '; '.join(d)))
        print('  %s vs %s: parsed at both %d; only earlier %s; only later %s; changes %s' % (
            R[k]['name'], R[k - 1]['name'], len(both), ' '.join(sorted(set(a) - set(b))) or '-',
            ' '.join(sorted(set(b) - set(a))) or '-', ch or 'none'))

    section('Measure 5: Wayback runs')
    for f in sorted(D.glob('wayback-*/summary.json')):
        s = json.load(open(f))
        log = list(csv.DictReader(open(f.parent / 'readlog.csv')))
        print('  %s: requests %s, stopped: %s; walls queued %s, checks %s; first request %s %s' % (
            f.parent.name, s.get('requests'), s.get('stopped'), s.get('walled'), s.get('checks'),
            log[0]['utc'], log[0]['error'] or log[0]['status']))
    print('  no Wayback run at read 3 (no service newly walled); directory absent: %s' % (
        not (D / 'wayback-2026-11-29T1414Z').exists()))

    section('Measure 6: HTTP Archive adoption, baseline vs week 4 (context only)')
    ha = {}
    for lab in ('2026-11-08T1920Z', '2026-12-06T1430Z'):
        rows = json.load(open(D / ('httparchive-' + lab) / '0002.b'))
        t = defaultdict(dict)
        for x in rows:
            t[x['technology']][x['date']] = x['adoption']
        ha[lab] = t
        dates = sorted({x['date'] for x in rows})
        print('  %s: %d rows, %d technologies, months %s to %s (%d)' % (lab, len(rows), len(t), dates[0], dates[-1], len(dates)))
    b0, b1 = ha['2026-11-08T1920Z'], ha['2026-12-06T1430Z']
    techs = sorted(set(b0) | set(b1))
    print('  technology: mobile Jan 2024 | Sep 2026 (baseline file) | Sep 2026 (week-4 file) | Oct 2026 (week-4 file); desktop same')
    for t in techs:
        def g(tab, d, dev):
            v = tab.get(t, {}).get(d)
            return '-' if v is None else str(v.get(dev))
        for dev in ('mobile', 'desktop'):
            print('    %-26s %-7s %s | %s | %s | %s' % (t, dev, g(b1, '2024-01-01', dev), g(b0, '2026-09-01', dev),
                                                   g(b1, '2026-09-01', dev), g(b1, '2026-10-01', dev)))
    diff = []
    for t in techs:
        for d in sorted(set(b0.get(t, {})) & set(b1.get(t, {}))):
            if b0[t][d] != b1[t][d]:
                diff.append('%s %s %s->%s' % (t, d, b0[t][d], b1[t][d]))
    print('  months present in both files whose values differ: %d %s' % (len(diff), diff[:20]))
    missing = {t: sorted(set(b1.get(t, {})) ^ set(b0.get(t, {}))) for t in techs}
    print('  months in one file only, by technology: %s' % {t: v for t, v in missing.items() if v})
    for t in techs:
        m = sorted(b1.get(t, {}))
        print('    %s: week-4 file months %s to %s (%d)' % (t, m[0] if m else '-', m[-1] if m else '-', len(m)))

    section('Measure 8: our own load at each read')
    for r in R:
        s, log, cls = r['summ'], r['log'], r['cls']
        kinds = Counter(x['kind'] for x in log)
        st = Counter()
        for x in log:
            sid = x.get('service', '')
            if sid in cls:
                st[(cls[sid]['stratum'], x['route'])] += 1
        print('  %s: requests %s (rows %d), kinds %s, bytes retained %s, max to one host %s, routes %s' % (
            r['name'], s.get('requests'), len(log), dict(kinds), s.get('bytes_retained'),
            s.get('max_requests_to_one_host'), s.get('routes')))
        print('     by stratum and route: %s; window %s to %s' % (dict(sorted(st.items())), log[0]['utc'], log[-1]['utc']))

    section('Egress echoed per read')
    for r in R:
        print('  %s: %s' % (r['name'], r['summ'].get('egress_ip_echoed')))
        print('     registrants: %s' % {rt: sorted({cr.registrant(a, recs) for a in v})
                                        for rt, v in r['summ'].get('egress_ip_echoed', {}).items()})


if __name__ == '__main__':
    main()
