#!/usr/bin/env python3
"""LH067: one read of W3Techs's four PHP history pages and php.net's release JSON for the same four minors.

Usage:
  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH067/scripts/collect.py --window early   # 1 to 3 January 2027
  LIGHTHOUSE_PROVIDER=anthropic python3 -I studies/LH067/scripts/collect.py --window late    # 15 to 20 January 2027
  ... collect.py --dry-run     robots.txt decisions only; no page requested; writes nothing in the repository

An outcome read is refused unless today's UTC date is inside the window's dates, no read for that window is held,
and brief.md, collect.py and analyse.py are committed and unchanged. Robots: the strict (recurring) mode, through
scripts/lh_fetch.py. W3Techs's bodies are never kept (its robots.txt refuses a training crawler at these paths):
each page becomes a derived file holding the URL, times, status, size, SHA-256 of the bytes received and the
monthly table, extracted by LH033's w3_history (studies/LH033/scripts/derive_kept.py). php.net's JSON is kept
only where save_body allows it, else a derived file of version and date. No retry; a failure is a missing read.
"""
import argparse, datetime as dt, json, os, subprocess, sys
from hashlib import sha256
from urllib.error import HTTPError
from urllib.request import Request

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = os.path.normpath(os.path.join(HERE, '..'))
ROOT = os.path.normpath(os.path.join(STUDY, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'studies', 'LH033', 'scripts'))
from lh_fetch import urlopen, UA, save_body, write_derived, check  # noqa: E402
from derive_kept import w3_history  # noqa: E402

MINORS = ('8.2', '8.3', '8.4', '8.5')
W3 = 'https://w3techs.com/technologies/history_details/pl-php/{}'
PHP = 'https://www.php.net/releases/index.php?json&version={}&max=40'
WINDOWS = {'early': (dt.date(2027, 1, 1), dt.date(2027, 1, 3)), 'late': (dt.date(2027, 1, 15), dt.date(2027, 1, 20))}
GUARDED = ('studies/LH067/brief.md', 'studies/LH067/scripts/collect.py', 'studies/LH067/scripts/analyse.py')


def committed():
    for r in GUARDED:
        if subprocess.run(['git', '-C', ROOT, 'ls-files', '--error-unmatch', r], capture_output=True).returncode:
            return False
    return subprocess.run(['git', '-C', ROOT, 'diff', '--quiet', 'HEAD', '--'] + list(GUARDED)).returncode == 0


def targets():
    return ([('w3techs-history_details-' + m, W3.format(m)) for m in MINORS] +
            [('phpnet-releases-' + m, PHP.format(m)) for m in MINORS])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--window', choices=sorted(WINDOWS))
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    if a.dry_run:
        for name, url in targets():
            ok, info = check(url)
            print(json.dumps({'source': name, 'allowed': ok, 'keep_body': info.get('keep_body'),
                              'decided_by': info.get('decided_by')}))
        return 0
    if not a.window:
        print('--window early|late is required for a read; nothing requested'); return 2
    now = dt.datetime.now(dt.timezone.utc)
    lo, hi = WINDOWS[a.window]
    if not (lo <= now.date() <= hi):
        print(f'the {a.window} window is {lo} to {hi} (UTC); today is {now.date()}; nothing requested'); return 2
    data = os.path.join(STUDY, 'data')
    held = [d for d in (os.listdir(data) if os.path.isdir(data) else []) if d.endswith('-' + a.window)]
    if held:
        print('a read for this window is held:', held, '; nothing requested'); return 2
    if not committed():
        print('brief.md, collect.py and analyse.py must be committed and unchanged; nothing requested'); return 2
    out = os.path.join(data, 'read-' + now.strftime('%Y-%m-%dT%H%MZ') + '-' + a.window)
    os.makedirs(out)
    log = []
    for name, url in targets():
        row = {'source': name, 'url': url, 'start_utc': dt.datetime.now(dt.timezone.utc).isoformat()}
        try:
            try:
                resp = urlopen(Request(url, headers={'User-Agent': UA}), timeout=60)
            except HTTPError as e:
                resp = e
            with resp:
                body = resp.read(4 * 1024 * 1024)
                row.update(finish_utc=dt.datetime.now(dt.timezone.utc).isoformat(), status=resp.status, bytes=len(body),
                           sha256=sha256(body).hexdigest(), content_type=resp.headers.get('Content-Type', ''))
                if name.startswith('w3techs-'):
                    # never kept, whatever save_body would say: the study's facts are the monthly table
                    write_derived(os.path.join(out, name + '.derived.json'), url,
                                  "W3Techs's robots.txt refuses a training crawler at this path; no body kept (LH067 brief)",
                                  {'history': w3_history(body) if resp.status == 200 else None},
                                  read_utc=row['start_utc'], finish_utc=row['finish_utc'], http_status=row['status'],
                                  content_type=row['content_type'], bytes=row['bytes'], sha256=row['sha256'],
                                  used_for='LH067: the 1 January 2027 and 1 December 2026 monthly cells within the minor')
                    row['body_kept'] = 'no'; row['file'] = name + '.derived.json'
                else:
                    kept, why = save_body(os.path.join(out, name + '.raw.gz'), body, resp.geturl() or url, resp.headers)
                    if kept:
                        row['file'] = name + '.raw.gz'
                    else:
                        try:
                            ext = {v: x.get('date') for v, x in json.loads(body).items()}
                        except Exception:
                            ext = None
                        write_derived(os.path.join(out, name + '.derived.json'), url, why, {'release_dates': ext},
                                      read_utc=row['start_utc'], finish_utc=row['finish_utc'], http_status=row['status'],
                                      bytes=row['bytes'], sha256=row['sha256'], used_for='LH067: release dates')
                        row['body_kept'] = 'no: ' + why; row['file'] = name + '.derived.json'
        except Exception as e:
            row.setdefault('finish_utc', dt.datetime.now(dt.timezone.utc).isoformat())
            row['error'] = type(e).__name__ + ': ' + str(e)[:200]
        log.append(row)
        print(json.dumps({k: row.get(k) for k in ('source', 'status', 'bytes', 'error')}))
    with open(os.path.join(out, 'read_log.json'), 'w') as f:
        f.write(json.dumps(log, indent=2) + '\n')
    print('written', os.path.relpath(out, ROOT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
