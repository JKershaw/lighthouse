#!/usr/bin/env python3
"""R-0363: size of the two followed kernel flaws' 21 November steps, and what LH064's counts and
file headers say about that day. Offline; reads committed files only. Run from the repository root:
python3 -I studies/LH036/review/r0363_step_context.py > studies/LH036/review/r0363_step_context.out"""
import json, re
from pathlib import Path
R = Path('studies')
s = [x for x in json.loads((R/'LH036/data/tables.json').read_text())['epss_steps'] if x['date'] == '2026-11-21'][0]
print('CVE-2026-98432 %s -> %s factor %.1f points %.2f' % (s['from'], s['to'], s['to']/s['from'], 100*(s['to']-s['from'])))
for l in (R/'LH036/review/r0191_epss_same_day.out').read_text().splitlines():
    m = re.match(r'CVE-2026-99288: 20Nov (\S+) .*-> 21Nov (\S+) ', l)
    if m:
        a, b = map(float, m.groups())
        print('CVE-2026-99288 %s -> %s factor %.2f points %.2f' % (a, b, b/a, 100*(b-a)))
f = json.loads(next((R/'LH064/data').glob('*/counts.json')).read_text())['files']
print('LH064 files:', len(f), 'model versions:', sorted({x['model_version'] for x in f.values()}))
print('20 and 21 Nov headers:', f['2026-11-20']['model_version'], f['2026-11-21']['model_version'])
for l in (R/'LH064/LH064.md').read_text().splitlines():
    if l.startswith('| **20 to 21 Nov') or l.startswith('| CVE-2026-'): print('LH064 row:', l)
