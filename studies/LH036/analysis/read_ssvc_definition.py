#!/usr/bin/env python3
"""One-off read, 28 December 2026: how SSVC's published pages define "Exploitation: none" (record 0.5).

Not a panel read: it touches no measure of the brief, only the meaning of a value CISA gave.
Usage: LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH036/analysis/read_ssvc_definition.py
Writes data/context-ssvc-<UTC label>/log.json and, where save_body allows, the bodies.
"""
import datetime, hashlib, json, sys, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts'))
from lh_fetch import urlopen, save_body, UA  # noqa: E402
URLS = {'certcc_exploitation': 'https://certcc.github.io/SSVC/reference/decision_points/exploitation/',
        'cisa_ssvc': 'https://www.cisa.gov/stakeholder-specific-vulnerability-categorization-ssvc'}
now = lambda: datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
out = ROOT / 'studies/LH036/data' / ('context-ssvc-' + datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H%MZ'))
out.mkdir()
log = []
for name, url in URLS.items():
    row = {'name': name, 'url': url, 'started': now()}
    try:
        with urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60, access='oneoff', check_redirects=True) as r:
            b = r.read(4 << 20)
            row.update(status=r.status, bytes=len(b), sha256=hashlib.sha256(b).hexdigest(), last_modified=r.headers.get('Last-Modified'))
            kept, why = save_body(out / (name + '.html.gz'), b, url, r.headers, access='oneoff', gzip_body=True)
            row.update(body_kept=kept, reason=why)
    except Exception as e:
        row['error'] = f'{type(e).__name__}: {e}'
    log.append(row)
(out / 'log.json').write_text(json.dumps(log, indent=1) + '\n')
print(json.dumps(log, indent=1))
