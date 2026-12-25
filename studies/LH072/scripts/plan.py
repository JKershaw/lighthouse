#!/usr/bin/env python3
"""LH072: what is read, from LH011's retained files only. No network.

    python3 -I studies/LH072/scripts/plan.py > studies/LH072/plan.txt

For each of LH011's 37 libraries, the "flip point" is the fraction of a day's rows that would have to be
metadata requests before the library's majority outcome could change, whatever those requests were for.
A release's published share is S, the larger of days 1 and 2. If a fraction m of the rows were metadata
requests, its share of package files lies between (S-m)/(1-m) and S/(1-m). So a release at or above half can
fall below it only if m > 2S-1, and one below half can reach it only if m >= 1-2S. The library's point is that
of the release whose change would turn its majority. "assumed" is the library's own fall from 18-20 to 25-27
August 2026 (as R-0323's bounds took it). No share is compared across 24 August."""
import csv, datetime, os
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
L11 = os.path.join(ROOT, 'studies', 'LH011', 'data')
D = datetime.date.fromisoformat
UNDECIDED = ['aiohttp', 'click', 'cryptography', 'filelock', 'litellm', 'platformdirs', 'pydantic', 'pydantic-core',
             'pyjwt', 'python-dotenv', 'requests', 'rpds-py', 'starlette', 'typing-inspection', 'urllib3', 'uvicorn']
SETTLED = ['anyio', 'cffi', 'numpy', 's3transfer']   # the two smallest margins on each side of half
FIXES = {'cryptography': '48.0.1', 'pyjwt': '2.13.0', 'starlette': '1.1.0', 'urllib3': '2.7.0'}
FIX_DAYS = (1, 2, 7, 14, 30)


def rd(*p):
    with open(os.path.join(L11, *p), newline='') as f:
        return list(csv.DictReader(f))


def add(day, k):
    return (D(day) + datetime.timedelta(days=k)).isoformat()


def releases():
    out = defaultdict(list)
    for r in rd('releases.csv'):
        out[r['project']].append(r)
    return out


def totals():
    return {(r['project'], r['date']): int(r['downloads'])
            for h in 'ab' for r in rd(f'daily_totals_{h}.csv')}


def days_for(p, rel):
    """The days whose shares the study uses: days 1 and 2 of every release, and the four fixes' five days."""
    ds = {add(r['day0'], k) for r in rel[p] for k in (1, 2)}
    ds |= {add(r['day0'], k) for r in rel[p] if FIXES.get(p) == r['version'] for k in FIX_DAYS}
    return sorted(ds)


def margins():
    rel, tot, by = releases(), totals(), defaultdict(list)
    for r in rd('analysis', 'release_outcomes.csv'):
        by[r['project']].append(max(float(r['share_day1']), float(r['share_day2'])))
    rows = []
    for p, s in by.items():
        need = len(s) // 2 + 1
        most = sum(x >= .5 for x in s) >= need
        turn = sorted(s, reverse=True)[need - 1]
        flip = 2 * turn - 1 if most else 1 - 2 * turn
        assumed = 1 - (sum(tot[p, f'2026-08-{d}'] for d in (25, 26, 27)) / sum(tot[p, f'2026-08-{d}'] for d in (18, 19, 20)))
        ds = days_for(p, rel)
        rows.append(dict(project=p, releases=len(s), passed=sum(x >= .5 for x in s), most=most, flip=flip,
                         assumed=assumed, margin=flip - assumed, days=len(ds), rows=sum(tot[p, d] for d in ds)))
    return sorted(rows, key=lambda r: r['margin'])


if __name__ == '__main__':
    print('library, releases, passed half, most, flip point, assumed, margin, days read, rows (millions), group')
    ms = margins()
    for r in ms:
        g = 'undecided' if r['project'] in UNDECIDED else 'settled, read' if r['project'] in SETTLED else 'settled, not read unless widened'
        print(f"{r['project']}, {r['releases']}, {r['passed']}, {'yes' if r['most'] else 'no'}, {r['flip']:.3f}, "
              f"{r['assumed']:.3f}, {r['margin']:+.3f}, {r['days']}, {r['rows'] / 1e6:.0f}, {g}")
    assert {r['project'] for r in ms if r['margin'] < 0} == set(UNDECIDED)
    for want in (True, False):
        two = [r['project'] for r in ms if r['margin'] >= 0 and r['most'] == want][:2]
        assert set(two) <= set(SETTLED), two
    first = sum(r['rows'] for r in ms if r['project'] in UNDECIDED + SETTLED)
    print(f'\nrows in the twenty: {first / 1e9:.2f} billion; in all but boto3: '
          f"{sum(r['rows'] for r in ms if r['project'] != 'boto3') / 1e9:.2f} billion")
