"""R-0193 (reader review): CSAF revision stamps vs the advisory's timeline, and what
an ETA removal can bound. Reads only retained bodies; no network request.
Run: python3 -I studies/LH031/review/r0193_csaf_bounds.py studies/LH031/data/vendor-2026-11-30T1418Z"""
import json, re, html, sys, datetime as dt
d = sys.argv[1]
csaf = json.load(open(d + '/csaf.raw'))
revs = csaf['document']['tracking']['revision_history']
t = open(d + '/advisory.raw', encoding='utf-8', errors='replace').read()
t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
lines = [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '\n', t)).split('\n') if l.strip()]
i = lines.index('Timeline'); tl = []
j = i + 1
while j + 1 < len(lines) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', lines[j]):
    tl.append((lines[j], lines[j + 1])); j += 2
tl = list(reversed(tl))
print('revisions', len(revs), 'timeline entries', len(tl))
dream_last = dt.datetime(2026, 10, 24, 11, 35, tzinfo=dt.timezone.utc)
dream_first = dt.datetime(2026, 10, 23, 18, 14, tzinfo=dt.timezone.utc)
n_builds = 0
for r, (tdate, tsum) in zip(revs, tl):
    s = dt.datetime.fromisoformat(r['date'].replace('Z', '+00:00'))
    pdt = s + dt.timedelta(hours=7)
    builds = re.findall(r'\d+\.\d+\.\d+-h\d+', r['summary']) if 'released' in r['summary'] else []
    n_builds += len(builds)
    print(r['number'].rjust(2), r['date'][:16], 'tl', tdate,
          'utc-date-match' if s.date().isoformat() == tdate else '-',
          'pdt-date-match' if pdt.date().isoformat() == tdate else '-',
          'released:' + ','.join(builds) if builds else '')
print('builds with ETA removed "as released":', n_builds)
r9 = dt.datetime(2026, 10, 24, 22, 25, tzinfo=dt.timezone.utc)
print('rev 9 as UTC minus Dream last step (h):', (r9 - dream_last).total_seconds() / 3600)
print('rev 9 as PDT minus Dream last step (h):', (r9 + dt.timedelta(hours=7) - dream_last).total_seconds() / 3600)
print('rev 6 (ETAs added) as UTC minus Dream first step (h):',
      (dt.datetime(2026, 10, 22, 20, 45, tzinfo=dt.timezone.utc) - dream_first).total_seconds() / 3600)
print('Logic: "removed the ETA ... as these versions are released" says the build was released'
      ' at or before the revision; it gives no earliest release time. The ETA values were not retained.')
