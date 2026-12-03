#!/usr/bin/env python3
"""R-0222 (reader-and-inference review): tabulate, from the derived files only, the success
headline and the dated activity-section headings at each read, to check what the record's
opening says about successes after 20 November. Offline.
Replay: python3 -I studies/LH057/review/r0222_december_sections.py > studies/LH057/review/r0222_output.txt
"""
import gzip, json
from pathlib import Path
S = Path(__file__).resolve().parents[1]
for p in sorted((S / 'data').glob('read-*/derived.json.gz')):
    r = json.loads(gzip.open(p).read())
    last = max(r['successes_by_day']) if r.get('successes_by_day') else None
    print(r['label'], 'successes', r['successes_summary'], 'last listed day', last)
    if not r.get('success_table_complete'):
        for s in r.get('sections', []):
            name, n = s['heading'], s['count']
            if 'UTC' in name or name.startswith('Full detail'):
                print('   ', name[:70], n)
