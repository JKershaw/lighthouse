#!/usr/bin/env python3
"""R-0198 reader review of LH033 v1.3: does measure 6's own-share comparison at age 2 change if each release is
read as 'at or above' (the release plus every later patch release of its minor listed at that monthly point)?
The emergency release's own share at age 2 is eroded by the 19 November release; ordinary releases' own shares are
eroded by their successors at different ages. Reuses scripts/measure6.py's loaders; offline, retained data only.
Caveat: history pages list the twelve largest releases on the read day, so a successor absent from every page is
counted as 0 here (listed below as 'unlisted successors'); that can only lower an ordinary at-or-above figure.
Usage: python3 -I studies/LH033/review/R-0198/at_or_above_age2.py
"""
import os, sys, statistics
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts'))
import measure6 as m6

cols = m6.columns_seen()
pts, _, _ = m6.monthly_points()
for minor in m6.MINORS:
    dates = m6.phpnet(m6.PHPNET['last'], minor)
    def pn(v): return int(v.split('.')[2])
    rows = []
    for v, rel in sorted(dates.items(), key=lambda kv: kv[1]):
        if v.endswith('.0') or not (m6.WINDOW[0] <= rel <= m6.WINDOW[1] or v == m6.EMERGENCY[minor]):
            continue
        after = [c for c in cols if c > rel]
        if len(after) < 2: continue
        c2 = after[1]
        own = pts.get(minor, {}).get(v, {}).get(c2)
        if own is None:
            rows.append((v, str(c2), (c2 - rel).days, None, None, None)); continue
        succ = [w for w in dates if pn(w) > pn(v)]
        # successors released before the column (php.net date) only
        succ_before = [w for w in succ if dates[w] < c2]
        s = 0.0; unl = []
        for w in succ_before:
            x = pts.get(minor, {}).get(w, {}).get(c2)
            if x is None: unl.append(w)
            else: s += x[0]
        rows.append((v, str(c2), (c2 - rel).days, own[0], round(own[0] + s, 1), unl))
    print(f'{minor}: release, age-2 month, days after, own share, at-or-above share, unlisted successors')
    ords = []
    for r in rows:
        tag = '  EMERGENCY' if r[0] == m6.EMERGENCY[minor] else ''
        print('  ', *r, tag)
        if not tag and r[4] is not None: ords.append(r[4])
    e = [r for r in rows if r[0] == m6.EMERGENCY[minor]][0]
    print(f'   ordinary at-or-above at age 2: n={len(ords)} median={statistics.median(ords):.1f} '
          f'range {min(ords)} to {max(ords)}; emergency {e[4]}; ordinary above emergency: {sum(x > e[4] for x in ords)}')

# Part 2: the regular releases of 19 November 2026 at their first monthly point (1 December, 12 days after),
# beside the emergency release at its first point (1 November, 11 days) and ordinary releases whose first point
# fell 2 to 17 days after release. A later regular release is a same-instrument control for 'the emergency was
# taken up unusually': if it too is far above earlier ordinary releases at a similar gap, the difference may
# belong to the period or the instrument rather than to the emergency.
import datetime as dt
print()
print('Age 1 (first monthly point) by days after release: 19 November releases, emergency, ordinary at 2 to 17 days')
for minor in m6.MINORS:
    dates = m6.phpnet(m6.PHPNET['last'], minor)
    out = []
    for v, rel in sorted(dates.items(), key=lambda kv: kv[1]):
        if v.endswith('.0') or rel < m6.WINDOW[0]: continue
        after = [c for c in cols if c > rel]
        if not after: continue
        c1 = after[0]; gap = (c1 - rel).days
        x = pts.get(minor, {}).get(v, {}).get(c1)
        kind = 'nov19' if rel == dt.date(2026, 11, 19) else ('emergency' if v == m6.EMERGENCY[minor] else 'ordinary')
        if kind != 'ordinary' or gap <= 17:
            out.append(f"{v}({kind},+{gap}d)={x[0] if x else 'missing'}")
    print(f'  {minor}: ' + '; '.join(out))
