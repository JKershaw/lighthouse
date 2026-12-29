#!/usr/bin/env python3
"""LH075: the read made before the brief was fixed. Release metadata and coverage only: no download count is
selected, and the by-version table is not opened. Asks whether ClickPy's pypi.projects can date releases, on
releases earlier studies already dated from PyPI's own JSON (LH011 and LH014, April to August 2026).

  LIGHTHOUSE_PROVIDER=anthropic python3 studies/LH075/scripts/probe.py

Thresholds, written before the read: usable if at least 95 per cent of the known releases are there with the
same UTC upload day, and the table holds uploads on every day from 13 October to 25 November 2026."""
import csv, os
import common as c

rows = c.ask('P1 uploads by day', """SELECT toDate(upload_time) AS day, count() AS files, uniqExact(name) AS projects
    FROM pypi.projects WHERE upload_time >= '2026-04-01' GROUP BY day ORDER BY day""", 'probe/uploads_by_day.csv')
print('last day', rows[-1] if rows else None, 'days', len(rows))
known = []
for s in ('LH011', 'LH014'):
    with open(os.path.join(c.ROOT, 'studies', s, 'data', 'releases.csv'), newline='') as f:
        known += [(s, c.norm(r['project']), r['version'], r['day0']) for r in csv.DictReader(f)]
names = sorted({k[1] for k in known})
rows = c.ask('P2 dates of known releases', f"""SELECT {c.NORM} AS project, version, min(upload_time) AS first_upload
    FROM pypi.projects WHERE {c.NORM} IN ({c.q(names)}) AND upload_time >= '2026-04-01' AND upload_time < '2026-09-01'
    GROUP BY project, version ORDER BY project, version""", 'probe/known_releases.csv')
got = {(r['project'], r['version']): r['first_upload'][:10] for r in rows}
for s in ('LH011', 'LH014'):
    k = [x for x in known if x[0] == s]
    same = sum(got.get(x[1:3]) == x[3] for x in k)
    absent = [x for x in k if x[1:3] not in got]
    print(s, 'known', len(k), 'same day', same, 'absent', len(absent), 'in projects', len({x[1] for x in absent}),
          'of', len({x[1] for x in k}))

# Second look, added after P2 fell short (26 per cent of LH011's releases, 74 of LH014's; whole projects are missing).
# The first UTC day on which ClickPy's log holds any request for a version, tested against the same known releases
# and the same 95 per cent. Only the day is selected; no count is, and no release after August is looked at.
gone = {}
for s, p, v, d in known:
    gone.setdefault(p, []).append((p, v) in got)
print('projects with all, some, none of their known releases in pypi.projects:',
      sum(all(x) for x in gone.values()), sum(any(x) and not all(x) for x in gone.values()), sum(not any(x) for x in gone.values()))
first = {}
for i in range(0, len(names), 25):
    for r in c.ask(f'P3 first logged day {i // 25 + 1}', f"""SELECT project, version, min(date) AS first_day
            FROM pypi.pypi_downloads_per_day_by_version WHERE project IN ({c.q(names[i:i + 25])})
            GROUP BY project, version HAVING first_day BETWEEN '2026-03-25' AND '2026-09-15' ORDER BY project, version""",
                   f'probe/first_day_{i // 25 + 1}.csv'):
        first[r['project'], r['version']] = r['first_day']
import datetime
for s in ('LH011', 'LH014'):
    k = [x for x in known if x[0] == s]
    off = {}
    for x in k:
        f = first.get(x[1:3])
        o = 'absent' if f is None else (datetime.date.fromisoformat(f) - datetime.date.fromisoformat(x[3])).days
        off[o] = off.get(o, 0) + 1
    print(s, 'days from upload day to first logged day:', off, f'same day {off.get(0, 0) / len(k):.1%}')
kv = {(x[1], x[2]) for x in known}
