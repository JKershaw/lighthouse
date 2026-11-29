#!/usr/bin/env python3
"""LH053 tabulator: measures 1 to 6 of studies/LH053/brief.md (protocol 0.1, fixed 17 November 2026), as written.

Usage (offline; no network request, no key, standard-library Python 3):
  python3 -I studies/LH053/scripts/tabulate.py           prints every figure the record uses, as text
  python3 -I studies/LH053/scripts/tabulate.py --json    prints the same results as JSON

Written on 29 November 2026 for record version 0.1, after every count had been seen (the Watch runs' notes in
schedule/due.csv had reported them). It implements the brief's rules and changes none of them. Where the brief
leaves room, the reading taken is marked "READING:" here and listed under Method in LH053.md. Lines printed under
"Outside the protocol" are observations or post hoc readings that no measure uses.

Rules implemented, by the brief's section:
  Clock rule   A package's per-version window at a read is W(t), days t-6 to t, where t is the end date stated by
               range requests 1 and 3 of that read, if both answered 200 and state the same start and end, seven
               days, and the same value for every day. Otherwise that package's window at that read is unknown,
               and every V and difference that needs it is unknown.
  Sum check    P(t) = sum of the seven daily totals of request 1; S(t) = sum of every per-version total of request
               2; D(t) = S(t) - P(t). D = 0: balanced, V exact. D > 0: V carried as [max(0, V - D), V]; D < 0:
               [V, V + |D|]. Derived figures by interval arithmetic. No tolerance.
  Absent key   Key absent from a 200 per-version answer: balanced window, "none in npm's counts" (with the brief's
               caveat); unbalanced or unknown window, "no record", not zero.
  Day counts   2.4.1: V(16) = d(15) + d(16); d(16) = V(16) - 155 resting on StepSecurity's 155; d(t) = V(t) - V(t-1)
               for t = 17..21; V(28) = d(22..28). 2.10.82: d(16) = V(16); d(t) = V(t) - V(t-1) for 17..21; V(28).
               A difference that needs a window not held is unknown; sums that can still be formed are reported.
  Measures     1 release days and shares; 2 fetches after deprecation; 3 the time-as-latest index and its pre-set
               reading; 4 the server beside 2.10.81; 5 the packages' daily totals; 6 registry state at each read and
               OSV at the closure re-read.
"""
from datetime import date, datetime, timedelta
from hashlib import sha256
from pathlib import Path
import gzip
import json
import statistics
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
TABULATOR = '29 November 2026 (record version 0.1)'

PKG = {'L': '@wppconnect-team/wppconnect', 'S': '@wppconnect/server'}
CASES = {'L': ['2.4.1', '2.4.3'], 'S': ['2.10.82', '2.10.83']}
COMP = {'L': '2.4.0', 'S': '2.10.81'}
# First day each version can have fetches (brief, "Day counts"; 2.4.3 and 2.10.83 as if first published then)
FIRST_DAY = {'2.4.1': date(2026, 11, 15), '2.4.3': date(2026, 11, 15), '2.10.82': date(2026, 11, 16),
             '2.10.83': date(2026, 11, 16), '2.4.0': date(2026, 11, 13), '2.10.81': date(2026, 11, 13)}
STEPSECURITY_155 = 155              # E1: 2.4.1's total in npm's window ending 15 November, as StepSecurity reports it

# Measure 3's clocks, from the brief (registry time entries, and time.modified as StepSecurity's inferred end)
PUB_240 = '2026-11-13T21:24:32.294Z'
PUB_241 = '2026-11-15T23:31:48.103Z'
END_241 = '2026-11-16T04:03:46.148Z'
BRIEF_MIN_241, BRIEF_DEN_241 = 271.97, 2880        # minutes 2.4.1 was latest over 15 and 16 November
BRIEF_MIN_240, BRIEF_DEN_240 = 4203.49, 5760       # minutes 2.4.0 was latest over 13 to 16 November (assumed)

D = date


def iso(s):
    return datetime.strptime(s, '%Y-%m-%dT%H:%M:%S.%fZ')


def body(read_dir, name):
    return json.loads(gzip.decompress((read_dir / (name + '.raw.gz')).read_bytes()))


# ---------------------------------------------------------------- intervals
class Iv:
    """A closed interval [lo, hi]; exact when lo == hi. 'answered' carries npm's value where there is one."""

    def __init__(self, lo, hi=None, answered=None):
        self.lo, self.hi = lo, (lo if hi is None else hi)
        self.answered = answered

    @property
    def exact(self):
        return self.lo == self.hi

    def __add__(self, o):
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o):
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def div(self, o):
        if o.lo <= 0:
            raise ValueError('division by an interval reaching zero')
        c = [self.lo / o.lo, self.lo / o.hi, self.hi / o.lo, self.hi / o.hi]
        return Iv(min(c), max(c))

    def fmt(self, f='%s'):
        return (f % self.lo) if self.exact else '[%s, %s]' % (f % self.lo, f % self.hi)

    def js(self):
        return self.lo if self.exact else [self.lo, self.hi]


# ---------------------------------------------------------------- loading and hash checks
def load_dirs(prefix):
    out = []
    for read_dir in sorted(DATA.glob(prefix + '*')):
        log = {r['name']: r for r in json.loads((read_dir / 'read_log.json').read_text())}
        out.append({'label': read_dir.name.split('-', 1)[1] if prefix == 'read-' else read_dir.name,
                    'dir': read_dir, 'log': log})
    return out


def hash_checks(dirs):
    """Every retained body whose read logged no withheld email must match the SHA-256 of the bytes received.
    Bodies with emails withheld cannot match by design and are counted separately."""
    rows = []
    for r in dirs:
        for name, row in r['log'].items():
            f = row.get('file')
            if not f or not (r['dir'] / f).exists():
                rows.append((r['dir'].name, name, 'no file'))
                continue
            if row.get('emails_withheld', 0):
                rows.append((r['dir'].name, name, 'emails withheld (%d): not comparable by design' % row['emails_withheld']))
                continue
            raw = gzip.decompress((r['dir'] / f).read_bytes())
            ok = sha256(raw).hexdigest() == row['sha256'] and len(raw) == row['bytes']
            rows.append((r['dir'].name, name, 'match' if ok else 'MISMATCH'))
    return rows


def ok200(r, name):
    row = r['log'].get(name)
    return bool(row and row.get('status') == 200 and row.get('file'))


# ---------------------------------------------------------------- clock rule and sum check
def window(r, p):
    """Returns a dict for package p at read r: t (or None), reasons, P, S, Dv, balanced, versions answer."""
    w = {'t': None, 'fails': [], 'P': None, 'S': None, 'D': None, 'balanced': None, 'vs': None, 'days': None}
    if ok200(r, p + '_versions'):
        w['vs'] = body(r['dir'], p + '_versions')['downloads']
        w['S'] = sum(w['vs'].values())
    b_ok, a_ok = ok200(r, p + '_range_before'), ok200(r, p + '_range_after')
    if not b_ok:
        w['fails'].append('range request 1 answered %s' % r['log'][p + '_range_before'].get('status'))
    if not a_ok:
        w['fails'].append('range request 3 answered %s' % r['log'][p + '_range_after'].get('status'))
    if b_ok:
        rb = body(r['dir'], p + '_range_before')
        w['days'] = [(x['day'], x['downloads']) for x in rb['downloads']]
        w['stated'] = (rb['start'], rb['end'])
        w['P'] = sum(n for _, n in w['days'])
    if b_ok and a_ok:
        ra = body(r['dir'], p + '_range_after')
        after_days = [(x['day'], x['downloads']) for x in ra['downloads']]
        if (rb['start'], rb['end']) != (ra['start'], ra['end']):
            w['fails'].append('requests 1 and 3 state different start or end')
        if len(w['days']) != 7 or len(after_days) != 7 or D.fromisoformat(rb['end']) - D.fromisoformat(rb['start']) != timedelta(days=6):
            w['fails'].append('not seven days')
        expect = [str(D.fromisoformat(rb['start']) + timedelta(days=k)) for k in range(7)]
        if [d for d, _ in w['days']] != expect:
            w['fails'].append('days are not the seven stated days in order')
        if w['days'] != after_days:
            w['fails'].append('requests 1 and 3 differ in a day value')
    if w['vs'] is None:
        w['fails'].append('per-version answer unavailable')
    if not w['fails']:
        w['t'] = D.fromisoformat(rb['end'])
        w['D'] = w['S'] - w['P']
        w['balanced'] = w['D'] == 0
    elif w['S'] is not None and w['P'] is not None:
        w['D_as_answered'] = w['S'] - w['P']      # outside the protocol: window unknown, not used
    return w


def V_of(w, version):
    """V for a version in window w, by the sum-check and absent-key rules.
    Returns ('value', Iv), ('none', Iv(0)), ('no record', None) or ('unknown', None)."""
    if w['t'] is None:
        return ('unknown', None)
    if version in w['vs']:
        v, Dv = w['vs'][version], w['D']
        if Dv == 0:
            return ('value', Iv(v, answered=v))
        if Dv > 0:
            return ('value', Iv(max(0, v - Dv), v, answered=v))
        return ('value', Iv(v, v + abs(Dv), answered=v))
    if w['balanced']:
        return ('none', Iv(0))
    return ('no record', None)


def show(kv):
    kind, iv = kv
    if kind == 'value':
        s = iv.fmt()
        return s if iv.exact else '%s (as answered %s, unbalanced window)' % (s, iv.answered)
    if kind == 'none':
        return "none in npm's counts"
    return kind


def main():
    as_json = '--json' in sys.argv
    reads = load_dirs('read-')
    pre = load_dirs('pre-brief-')
    out = {}

    hc = hash_checks(reads + pre)
    out['hash_checks'] = hc

    # ---- windows
    W = {'L': {}, 'S': {}}          # t -> window
    wrows = []
    for r in reads:
        for p in 'LS':
            w = window(r, p)
            row = {'read': r['label'], 'pkg': p, 'stated': w.get('stated'), 'P': w['P'], 'S': w['S'],
                   'held': w['t'] is not None, 't': str(w['t']) if w['t'] else None, 'D': w['D'],
                   'balanced': w['balanced'], 'fails': w['fails'], 'D_as_answered': w.get('D_as_answered')}
            vers = CASES[p] + [COMP[p]]
            row['V'] = {v: show(V_of(w, v)) for v in vers}
            # outside the protocol: the value as npm answered it, whatever the window's status
            row['as_answered'] = {v: (w['vs'] or {}).get(v, 'absent') if w['vs'] is not None else 'unavailable' for v in vers}
            wrows.append(row)
            if w['t'] is not None:
                if w['t'] in W[p]:
                    sys.exit('two held windows end on %s for %s; the brief gives no rule for this' % (w['t'], p))
                W[p][w['t']] = w
            r.setdefault('w', {})[p] = w
    out['windows'] = wrows

    def Vt(p, version, t):
        """V(t) as ('value'|'none'|'no record'|'unknown', Iv). Before the version's first day: 0 by the brief."""
        if t < FIRST_DAY[version]:
            return ('zero before first day', Iv(0))
        w = W[p].get(t)
        if w is None:
            return ('unknown', None)
        return V_of(w, version)

    def num(kv):
        return kv[1] if kv[0] in ('value', 'none', 'zero before first day') else None

    # ---- day counts for 2.4.1 and 2.10.82
    days17_21 = [D(2026, 11, k) for k in range(17, 22)]
    dc = {}
    for p, v in (('L', '2.4.1'), ('S', '2.10.82')):
        e = {}
        v16 = Vt(p, v, D(2026, 11, 16))
        e['V16'] = v16
        for t in days17_21:
            a, b = num(Vt(p, v, t)), num(Vt(p, v, t - timedelta(days=1)))
            e[str(t)] = (a - b) if (a is not None and b is not None) else None
            # d(t-7) is before the first day for t in 17..21 (2.4.1: t-7 <= 14 Nov), so it is zero
        e['V28'] = Vt(p, v, D(2026, 11, 28))
        # sums still formed where a day is unknown: from the nearest held windows either side
        sums = []
        held = sorted(t for t in W[p] if D(2026, 11, 16) <= t <= D(2026, 11, 21))
        for t in days17_21:
            if e[str(t)] is None:
                lo = max((h for h in held if h < t and num(Vt(p, v, h)) is not None), default=None)
                hi = min((h for h in held if h >= t and num(Vt(p, v, h)) is not None), default=None)
                if lo is not None and hi is not None:
                    s = (str(lo + timedelta(days=1)), str(hi), num(Vt(p, v, hi)) - num(Vt(p, v, lo)))
                    if (s[0], s[1]) not in [(a, b) for a, b, _ in sums]:
                        sums.append(s)
        e['sums'] = sums
        e['V21'] = Vt(p, v, D(2026, 11, 21))
        dc[v] = e
    # 2.4.1's d(16) resting on StepSecurity's 155
    v16_241 = num(dc['2.4.1']['V16'])
    d16_on_155 = None if v16_241 is None else v16_241 - Iv(STEPSECURITY_155)
    consistent_155 = None if v16_241 is None else not (v16_241.hi < STEPSECURITY_155)

    # ---- package daily totals by day, from every 200 range answer (both requests)
    by_day = {'L': {}, 'S': {}}
    for r in reads:
        for p in 'LS':
            for nm in ('_range_before', '_range_after'):
                if ok200(r, p + nm):
                    for x in body(r['dir'], p + nm)['downloads']:
                        by_day[p].setdefault(x['day'], []).append((r['label'] + nm, x['downloads']))
    # READING: a day's total is taken from any 200 range answer that holds it (the brief: "a day missing from a
    # range answer is unknown for measure 5"); any disagreement between answers is reported, and the newest used.
    pkg, disagree = {'L': {}, 'S': {}}, {'L': {}, 'S': {}}
    for p in 'LS':
        for day, vals in sorted(by_day[p].items()):
            pkg[p][day] = vals[-1][1]
            if len({n for _, n in vals}) > 1:
                disagree[p][day] = vals

    def P_days(p, read_t, first, last):
        """Sum of package daily totals for days first..last from the held window ending read_t (same read)."""
        w = W[p].get(read_t)
        if w is None:
            return None
        return sum(n for d, n in w['days'] if first <= d <= last)

    # ---- measure 1
    t16 = D(2026, 11, 16)
    PL_15_16 = P_days('L', t16, '2026-11-15', '2026-11-16')
    PS_16 = P_days('S', t16, '2026-11-16', '2026-11-16')
    m1 = {'V16_241': show(dc['2.4.1']['V16']), 'P_L_15_16': PL_15_16,
          'share_241': None if v16_241 is None else v16_241.div(Iv(PL_15_16)),
          'stepsecurity_155': STEPSECURITY_155, 'd16_241_on_155': d16_on_155, 'consistent_with_155': consistent_155}
    v16_82 = num(dc['2.10.82']['V16'])
    m1.update(d16_1082=show(dc['2.10.82']['V16']), P_S_16=PS_16,
              share_1082=None if v16_82 is None else v16_82.div(Iv(PS_16)))
    m1['others'] = {v: show(Vt(p, v, t16)) for p, v in (('L', '2.4.3'), ('S', '2.10.83'))}

    # ---- measure 2
    m2 = {}
    for v in ('2.4.1', '2.10.82'):
        e = dc[v]
        days = {t: e[t] for t in map(str, days17_21)}
        above = [t for t, x in days.items() if x is not None and x.lo > 0]
        v28 = num(e['V28'])
        m2[v] = {'d': days, 'sums': e['sums'], 'V28': show(e['V28']),
                 'days_above_zero': above, 'V28_above_zero': bool(v28 is not None and v28.lo > 0)}
    m2_others = {}
    for p, v in (('L', '2.4.3'), ('S', '2.10.83')):
        m2_others[v] = {str(t): show(Vt(p, v, t)) for t in sorted(set(W[p]) | {D(2026, 11, 20)}) if t >= D(2026, 11, 16)}

    # ---- measure 3
    min241 = (iso(END_241) - iso(PUB_241)).total_seconds() / 60
    d13_end = datetime(2026, 11, 14)
    min240 = ((d13_end - iso(PUB_240)).total_seconds() + 86400 + (iso(PUB_241) - datetime(2026, 11, 15)).total_seconds()
              + (datetime(2026, 11, 17) - iso(END_241)).total_seconds()) / 60
    PL_13_16 = P_days('L', t16, '2026-11-13', '2026-11-16')
    v16_240 = num(Vt('L', '2.4.0', t16))
    m3 = {'minutes_241_computed': min241, 'minutes_240_computed': min240,
          'minutes_241_brief': BRIEF_MIN_241, 'minutes_240_brief': BRIEF_MIN_240,
          'P_L_13_16': PL_13_16, 'V16_240': show(Vt('L', '2.4.0', t16))}
    if v16_241 is not None and v16_240 is not None:
        s241 = v16_241.div(Iv(PL_15_16))
        s240 = v16_240.div(Iv(PL_13_16))
        I241 = s241.div(Iv(BRIEF_MIN_241 / BRIEF_DEN_241))
        I240 = s240.div(Iv(BRIEF_MIN_240 / BRIEF_DEN_240))
        ratio = I241.div(I240)
        if ratio.lo >= 0.5 and ratio.hi <= 2:
            reading = 'as the ordinary release before it was, for its time as latest (ratio within a factor of two)'
        elif ratio.lo > 2:
            reading = 'more (ratio above 2, whole interval)'
        elif ratio.hi < 0.5:
            reading = 'less (ratio below 0.5, whole interval)'
        else:
            reading = 'not made: the ratio interval straddles a boundary of the factor-of-two band'
        m3.update(share_241=s241, share_240=s240, minutes_share_241=BRIEF_MIN_241 / BRIEF_DEN_241,
                  minutes_share_240=BRIEF_MIN_240 / BRIEF_DEN_240, I241=I241, I240=I240, ratio=ratio, reading=reading)
        # Check of the brief's fourth inconclusive condition ("so small that one mirror's fetch moves the index past
        # the band"): the change in the ratio from one fetch more or less of 2.4.1, and the V(16) of 2.4.1 that would
        # put the ratio exactly at 2 with every other figure unchanged. Arithmetic only; no new reading.
        if ratio.exact:
            per_fetch = ratio.lo / v16_241.lo
            m3['ratio_change_per_fetch_of_241'] = per_fetch
            m3['V16_241_for_ratio_2'] = 2 / per_fetch
            m3['ratio_change_per_fetch_of_240'] = ratio.lo - ratio.lo * v16_240.lo / (v16_240.lo + 1)
    else:
        m3['reading'] = 'not made: an index cannot be formed'

    # ---- measure 4
    PS_13_16 = P_days('S', t16, '2026-11-13', '2026-11-16')
    v16_81 = num(Vt('S', '2.10.81', t16))
    m4 = {'d16_1082': show(dc['2.10.82']['V16']), 'share_1082_16': m1['share_1082'], 'P_S_16': PS_16,
          'V16_1081': show(Vt('S', '2.10.81', t16)), 'P_S_13_16': PS_13_16,
          'share_1081': None if v16_81 is None else v16_81.div(Iv(PS_13_16))}

    # ---- measure 5
    m5 = {}
    for p in 'LS':
        held = {d: n for d, n in pkg[p].items() if '2026-11-10' <= d <= '2026-11-28'}
        expect = [str(D(2026, 11, 10) + timedelta(days=k)) for k in range(19)]
        missing = [d for d in expect if d not in held]
        other = [n for d, n in held.items() if d not in ('2026-11-15', '2026-11-16')]
        m5[p] = {'daily': held, 'missing_days': missing, 'd15': held.get('2026-11-15'), 'd16': held.get('2026-11-16'),
                 'other_n': len(other), 'median': statistics.median(other) if other else None,
                 'min': min(other) if other else None, 'max': max(other) if other else None,
                 'min_day': min((d for d in held if d not in ('2026-11-15', '2026-11-16')), key=lambda d: held[d]),
                 'max_day': max((d for d in held if d not in ('2026-11-15', '2026-11-16')), key=lambda d: held[d]),
                 'disagreements': disagree[p]}

    # ---- measure 6: registry state at each read (and at the two event-record reads, labelled)
    def reg_state(r, p, prev):
        if not ok200(r, p + '_packument'):
            return {'registry': 'unavailable'}, prev
        j = body(r['dir'], p + '_packument')
        t, vs = j.get('time', {}), j.get('versions', {})
        listed = set(vs)
        st = {'latest': j.get('dist-tags', {}).get('latest'), 'modified': t.get('modified'),
              'unpublished': 'unpublished' in t, 'n_listed': len(listed),
              'added': sorted(listed - prev) if prev is not None else None,
              'removed': sorted(prev - listed) if prev is not None else None, 'case': {}}
        for v in CASES[p] + [COMP[p]]:
            st['case'][v] = {'listed': v in listed, 'time': t.get(v),
                             'deprecated': (vs.get(v) or {}).get('deprecated')}
        return st, listed

    m6 = {'L': [], 'S': []}
    order = [pre[0]] + reads + [pre[1]] if len(pre) == 2 else reads
    for p in 'LS':
        prev = None
        for r in order:
            st, prev = reg_state(r, p, prev)
            st['label'] = ('event records ' + r['label']) if r in pre else r['label']
            m6[p].append(st)
    osv = {}
    for r in pre:
        for p in 'LS':
            if ok200(r, p + '_osv'):
                osv.setdefault(r['label'], {})[p] = [
                    {'id': x['id'], 'aliases': x.get('aliases'), 'published': x.get('published'),
                     'modified': x.get('modified'), 'withdrawn': x.get('withdrawn'),
                     'affected': [(a['package']['name'], a.get('versions')) for a in x.get('affected', [])]}
                    for x in body(r['dir'], p + '_osv').get('vulns', [])]
            else:
                osv.setdefault(r['label'], {})[p] = 'unavailable'

    # ---- outside the protocol (observation; no measure uses these)
    extra = []
    for r in reads:
        for p in 'LS':
            w = r['w'][p]
            if w['vs'] is None or not ok200(r, p + '_packument'):
                continue
            listed = set(body(r['dir'], p + '_packument').get('versions', {}))
            keys = set(w['vs'])
            extra.append({'read': r['label'], 'pkg': p, 'keys': len(keys), 'listed': len(listed),
                          'zero_values': sum(1 for x in w['vs'].values() if x == 0), 'min_value': min(w['vs'].values()),
                          'listed_without_key': sorted(listed - keys, key=lambda s: [int(x) if x.isdigit() else x for x in s.replace('-', '.').split('.')]),
                          'keys_not_listed': sorted(keys - listed)})
    # post hoc arithmetic on the weekly server window (one comparison, made after the counts were seen)
    w28 = W['S'].get(D(2026, 11, 28))
    posthoc = {}
    if w28 is not None and '2.10.82' in w28['vs']:
        others = w28['S'] - w28['vs']['2.10.82']
        p24 = dict(w28['days']).get('2026-11-24')
        posthoc = {'server_window_28_P': w28['P'], 'V28_1082': w28['vs']['2.10.82'],
                   'share_of_window': w28['vs']['2.10.82'] / w28['P'], 'all_other_versions': others,
                   'pkg_24_nov': p24, 'pkg_other_six_days': w28['P'] - p24,
                   # If the balanced window's per-version table covers the same fetches as its daily package totals
                   # (the sum check's own premise), 2.10.82 can have at most the package total on the other six days,
                   # so its fetches on 24 November are at least V(28) minus that, and at most min(V(28), package 24 Nov).
                   'd24_1082_lower': max(0, w28['vs']['2.10.82'] - (w28['P'] - p24)),
                   'd24_1082_upper': min(w28['vs']['2.10.82'], p24)}

    out.update(day_counts={v: {k: (x.js() if isinstance(x, Iv) else (show(x) if isinstance(x, tuple) and k in ('V16', 'V28', 'V21') else x))
                               for k, x in e.items()} for v, e in dc.items()},
               m1=m1, m2=m2, m2_others=m2_others, m3=m3, m4=m4, m5=m5, m6=m6, osv=osv, extra=extra, posthoc=posthoc)

    if as_json:
        print(json.dumps(out, indent=1, default=lambda o: o.js() if isinstance(o, Iv) else str(o)))
        return

    P = print
    f4 = lambda iv: 'unknown' if iv is None else iv.fmt('%.4f')
    P('LH053 tabulation (brief protocol 0.1; tabulator %s); %d outcome reads, %d event-record reads'
      % (TABULATOR, len(reads), len(pre)))

    P('\nBody hashes (SHA-256 of stored bytes against the read log; bodies with emails withheld differ by design)')
    n_match = sum(1 for *_, s in hc if s == 'match')
    n_mis = sum(1 for *_, s in hc if s == 'MISMATCH')
    n_wh = sum(1 for *_, s in hc if s.startswith('emails withheld'))
    n_nf = sum(1 for *_, s in hc if s == 'no file')
    P('  %d bodies checked: %d match, %d mismatch, %d not comparable (emails withheld), %d with no file'
      % (len(hc), n_match, n_mis, n_wh, n_nf))
    n_out = sum(1 for d_, _, s in hc if d_.startswith('read-') and s == 'match')
    P('  of the matches, %d are outcome-read bodies (including the 429 answer of 21 Nov) and %d event-record bodies'
      % (n_out, n_match - n_out))
    for d_, n_, s in hc:
        if s != 'match':
            P('    %s %s: %s' % (d_, n_, s))

    P('\nClock rule and sum check, per read and package (P = range request 1 days summed; S = per-version sum; D = S - P)')
    for row in wrows:
        st = row['stated'] or ('?', '?')
        status = ('HELD W(%s), %s (D = %+d)' % (row['t'], 'balanced' if row['balanced'] else 'UNBALANCED', row['D'])
                  if row['held'] else 'UNKNOWN: ' + '; '.join(row['fails']))
        P('  %s %s stated %s..%s P %s S %s  %s' % (row['read'], row['pkg'], st[0], st[1], row['P'], row['S'], status))
        P('      V: ' + ', '.join('%s %s' % (k, v) for k, v in row['V'].items()))
        if not row['held']:
            P('      outside the protocol, as answered: ' + ', '.join('%s %s' % (k, v) for k, v in row['as_answered'].items())
              + ('; S - P(request 1) as answered %+d' % row['D_as_answered'] if row['D_as_answered'] is not None else ''))

    P('\nDay counts (derived)')
    for v, e in dc.items():
        P('  %s: V(16) = %s; d(17..21) = %s; V(21) = %s; V(28) = %s' % (
            v, show(e['V16']), ', '.join('%s=%s' % (t[8:], 'unknown' if e[t] is None else e[t].fmt()) for t in map(str, days17_21)),
            show(e['V21']), show(e['V28'])))
        if e['sums']:
            P('      sums still formed: ' + '; '.join('d(%s..%s) = %s' % (a[8:], b[8:], s.fmt()) for a, b, s in e['sums']))

    P('\nMeasure 1: release days')
    P('  2.4.1: V(16) = d(15) + d(16) = %s; library fetches 15 and 16 Nov = %s; share %s'
      % (m1['V16_241'], PL_15_16, f4(m1['share_241'])))
    P("  StepSecurity's 155 (theirs, E1: window ending 15 Nov); d(16) resting on it = %s; V(16) >= 155: %s"
      % ('unknown' if d16_on_155 is None else d16_on_155.fmt(), consistent_155))
    P('  2.10.82: d(16) = %s; server fetches 16 Nov = %s; share %s' % (m1['d16_1082'], PS_16, f4(m1['share_1082'])))
    P('  2.4.3 in W(16): %s; 2.10.83 in W(16): %s' % (m1['others']['2.4.3'], m1['others']['2.10.83']))

    P('\nMeasure 2: after deprecation')
    for v, e in m2.items():
        P('  %s: d(17..21) %s; V(28) = d(22..28) = %s; days 17..21 above zero: %s; V(28) above zero: %s' % (
            v, ', '.join('%s=%s' % (t[8:], 'unknown' if x is None else x.fmt()) for t, x in e['d'].items()),
            e['V28'], ', '.join(t[8:] for t in e['days_above_zero']) or 'none', e['V28_above_zero']))
        if e['sums']:
            P('      sums still formed: ' + '; '.join('d(%s..%s) = %s' % (a[8:], b[8:], s.fmt()) for a, b, s in e['sums']))
    for v, e in m2_others.items():
        P('  %s by window end: %s' % (v, ', '.join('%s %s' % (t[5:], x) for t, x in e.items())))

    P('\nMeasure 3: time as latest (library; a description, not a test)')
    P('  minutes 2.4.1 latest: computed %.4f, brief %.2f; minutes 2.4.0 latest 13..16 Nov: computed %.4f, brief %.2f'
      % (min241, BRIEF_MIN_241, min240, BRIEF_MIN_240))
    if 'I241' in m3:
        P('  share 2.4.1 = %s / %s = %s; minutes share %.6f; I(2.4.1) = %s'
          % (m1['V16_241'], PL_15_16, f4(m3['share_241']), m3['minutes_share_241'], f4(m3['I241'])))
        P('  share 2.4.0 = %s / %s = %s; minutes share %.6f; I(2.4.0) = %s'
          % (m3['V16_240'], PL_13_16, f4(m3['share_240']), m3['minutes_share_240'], f4(m3['I240'])))
        P('  ratio I(2.4.1) / I(2.4.0) = %s; pre-set reading: %s' % (f4(m3['ratio']), m3['reading']))
        if 'ratio_change_per_fetch_of_241' in m3:
            P("  check of the brief's 4th inconclusive condition: one fetch of 2.4.1 moves the ratio by %.4f; "
              'the ratio would be 2 at V(16) of 2.4.1 = %.1f (others unchanged); one more fetch of 2.4.0 moves it by %.4f'
              % (m3['ratio_change_per_fetch_of_241'], m3['V16_241_for_ratio_2'], m3['ratio_change_per_fetch_of_240']))
    else:
        P('  ' + m3['reading'])

    P('\nMeasure 4: server beside 2.10.81 (numbers only)')
    P('  2.10.82 d(16) = %s, share of 16 Nov server fetches (%s) = %s' % (m4['d16_1082'], PS_16, f4(m4['share_1082_16'])))
    P('  2.10.81 V(16) = %s (13..16 Nov), share of 13..16 Nov server fetches (%s) = %s'
      % (m4['V16_1081'], PS_13_16, f4(m4['share_1081'])))

    P('\nMeasure 5: package daily totals 10..28 Nov (no excess attributed to any version)')
    for p in 'LS':
        e = m5[p]
        P('  %s (%s): 15 Nov %s, 16 Nov %s; other days held n=%d, median %s, range %s (%s) to %s (%s); missing days: %s'
          % (p, PKG[p], e['d15'], e['d16'], e['other_n'], e['median'], e['min'], e['min_day'][5:], e['max'],
             e['max_day'][5:], ', '.join(e['missing_days']) or 'none'))
        P('      daily: ' + ', '.join('%s=%s' % (d[5:], n) for d, n in e['daily'].items()))
        P('      disagreements between answers holding a day: %s' % (e['disagreements'] or 'none'))

    P('\nMeasure 6: registry state (first and last rows are the event-record reads of 17 and 29 November)')
    for p in 'LS':
        P('  %s' % PKG[p])
        for st in m6[p]:
            if 'registry' in st:
                P('    %s registry unavailable' % st['label'])
                continue
            cs = '; '.join('%s listed=%s time=%s deprecated=%s' % (v, c['listed'], c['time'],
                                                                   (c['deprecated'][:40] + '...') if c['deprecated'] else None)
                           for v, c in st['case'].items())
            P('    %s latest=%s modified=%s unpublished=%s n_listed=%s added=%s removed=%s'
              % (st['label'], st['latest'], st['modified'], st['unpublished'], st['n_listed'], st['added'], st['removed']))
            P('        ' + cs)
    full = {}
    for p in 'LS':
        for st in m6[p]:
            for v, c in st.get('case', {}).items():
                if c['deprecated']:
                    full.setdefault(c['deprecated'], set()).add(v)
    for msg, vs in full.items():
        P('  deprecation message on %s: "%s"' % (', '.join(sorted(vs)), msg))
    P('  OSV')
    for lab, e in osv.items():
        for p, xs in e.items():
            for x in xs if isinstance(xs, list) else []:
                P('    %s %s %s aliases=%s published=%s modified=%s withdrawn=%s affected=%s'
                  % (lab, p, x['id'], x['aliases'], x['published'], x['modified'], x['withdrawn'], x['affected']))
            if not isinstance(xs, list):
                P('    %s %s unavailable' % (lab, p))

    P('\nOutside the protocol (observation; no measure uses these)')
    for e in extra:
        P('  %s %s per-version keys %d, registry lists %d, zero values %d, smallest value %d; listed without a key %s; keys not listed %s'
          % (e['read'], e['pkg'], e['keys'], e['listed'], e['zero_values'], e['min_value'],
             e['listed_without_key'] if len(e['listed_without_key']) <= 12 else '%d versions' % len(e['listed_without_key']),
             e['keys_not_listed']))
    if posthoc:
        P('\nPost hoc arithmetic (one reading, made after the counts were seen; no measure uses it)')
        P('  server window 22..28 Nov: P %d; 2.10.82 %d (%.4f of P); all other versions %d; package 24 Nov %d; '
          'package on the other six days %d' % (posthoc['server_window_28_P'], posthoc['V28_1082'], posthoc['share_of_window'],
                                                posthoc['all_other_versions'], posthoc['pkg_24_nov'], posthoc['pkg_other_six_days']))
        P('  bound on 2.10.82 fetches on 24 Nov, if the per-version table covers the same fetches as the daily totals: '
          '%d to %d (lower = V(28) minus the package total on the other six days)'
          % (posthoc['d24_1082_lower'], posthoc['d24_1082_upper']))


if __name__ == '__main__':
    main()
