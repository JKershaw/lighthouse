"""R-0191 (reader review of LH036 v0.3): did other CVEs' EPSS scores step on 21 November 2026?
Offline; reads only retained EPSS bodies (LH048 read of 23 Nov holds 18 CVEs; LH054 read of 30 Nov holds NoisyTCP).
Step = day-on-day score change by a factor >= 2 (LH036 brief, measure 1). Also prints the 20->21 Nov ratio and
percentile change for every CVE, and all steps per CVE in the returned window. Run: python3 -I <this file>"""
import gzip, json, sys
ROOT = '/home/user/lighthouse/studies/'
files = [ROOT + 'LH048/data/read-2026-11-23T1430Z/epss_0.raw.gz',
         ROOT + 'LH048/data/read-2026-11-30T1416Z/epss_0.raw.gz',
         ROOT + 'LH054/data/read-2026-11-30T1416Z/epss.raw.gz']
series = {}
for f in files:
    d = json.loads(gzip.open(f).read())
    for row in d['data']:
        s = series.setdefault(row['cve'], {})
        pts = row.get('time-series', []) + [{'epss': row['epss'], 'percentile': row['percentile'], 'date': row['date']}]
        for p in pts:
            s.setdefault(p['date'], (float(p['epss']), float(p['percentile'])))
print('CVEs:', len(series))
n_step21 = 0; n_up21 = 0; n_have = 0
for cve in sorted(series):
    s = series[cve]; ds = sorted(s)
    steps = []
    for a, b in zip(ds, ds[1:]):
        r = s[b][0] / s[a][0]
        if r >= 2 or r <= 0.5:
            steps.append(f'{b} x{r:.3f}')
    r21 = s['2026-11-21'][0] / s['2026-11-20'][0] if '2026-11-20' in s and '2026-11-21' in s else None
    if r21 is not None:
        n_have += 1; n_up21 += r21 > 1.0001; n_step21 += (r21 >= 2 or r21 <= 0.5)
        print(f"{cve}: 20Nov {s['2026-11-20'][0]:.5f} (p{s['2026-11-20'][1]:.4f}) -> 21Nov {s['2026-11-21'][0]:.5f} (p{s['2026-11-21'][1]:.4f}) ratio {r21:.3f}; window {ds[0]}..{ds[-1]}; steps: {steps or 'none'}")
    else:
        print(f'{cve}: no 20/21 Nov pair; window {ds[0]}..{ds[-1]}; steps: {steps or "none"}')
print(f'\nWith a 20/21 Nov pair: {n_have}; rose on 21 Nov: {n_up21}; stepped (x2 or /2) on 21 Nov: {n_step21}')
# how common are steps on other dates in the same panel?
from collections import Counter
c = Counter()
for cve, s in series.items():
    ds = sorted(s)
    for a, b in zip(ds, ds[1:]):
        r = s[b][0] / s[a][0]
        if r >= 2 or r <= 0.5: c[b] += 1
print('Steps by date across all CVEs read:', dict(sorted(c.items())))
